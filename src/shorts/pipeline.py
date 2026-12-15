"""Orquestador: guion -> voz por escena -> línea de tiempo -> audio mezclado -> vídeo."""
from __future__ import annotations

import json
import math
import time
from dataclasses import dataclass
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw

from . import music, sfx
from .audio import SR, envelope, load_audio, mix_at, save_wav
from .backgrounds import KenBurns, VideoBackground, scene_background
from .config import RenderConfig
from .graphics import VectorDiagram, card, ease_out, ease_out_back, formula_strip, headline, popup, subtitle
from .mascot import load_mascot
from .schema import Escena, Guion
from .subtitles import Chunk, estimate_words, make_chunks, norm, whisper_words
from .tts import get_provider
from .tts.base import Word

LEAD_IN = 0.15
TAIL = 0.9


@dataclass
class SceneTiming:
    scene: Escena
    start: float  # inicio de la voz en la línea de tiempo global
    voice_dur: float
    end: float  # fin del bloque de la escena (incluye pausa)
    audio: np.ndarray
    words: list[Word]
    chunks: list[Chunk]


def synthesize(guion: Guion, work: Path, tts_name: str, voice: str | None, gap: float) -> list[SceneTiming]:
    provider = get_provider(tts_name, **({"voice": voice} if voice else {}))
    timings, t = [], LEAD_IN
    for sc in guion.escenas:
        t0 = time.time()
        res = provider.synthesize(sc.texto_narracion, sc.emocion, work / f"escena_{sc.id:02d}")
        audio = load_audio(res.audio_path)
        dur = len(audio) / SR  # duración exacta, medida en muestras
        words = res.words or whisper_words(res.audio_path) or estimate_words(sc.texto_narracion, dur)
        chunks = make_chunks(words, sc.palabras_clave)
        timings.append(SceneTiming(sc, t, dur, t + dur + gap, audio, words, chunks))
        print(f"[voz] escena {sc.id}: {dur:.2f}s, {len(words)} palabras, {len(chunks)} bloques ({time.time()-t0:.1f}s)")
        t += dur + gap
    timings[-1].end += TAIL - gap
    return timings


TENSION_WORDS = {"trampa", "ojo", "impostor", "cuidado", "error", "acabo"}


@dataclass
class Tension:
    t: float  # momento global del golpe
    kind: str  # "trampa" (se frena la música) | "drop" (subida + golpe + silencio)


def tension_points(timings: list[SceneTiming], max_n: int = 2, min_gap: float = 8.0) -> list[Tension]:
    """Momentos para parar la música y meter efectos: palabras de trampa o escenas de sorpresa.
    Nunca en el gancho (ya lleva su golpe) ni en el resumen final."""
    cands = []
    for i, st in enumerate(timings):
        if i == 0 or st.scene.tipo in ("resumen", "cierre"):
            continue
        w = next((w for w in st.words if norm(w.text) in TENSION_WORDS), None)
        if w is not None:
            cands.append((0, Tension(st.start + w.start, "trampa")))
        elif st.scene.emocion == "sorpresa":
            cands.append((1, Tension(st.start, "drop")))
    out: list[Tension] = []
    for _, c in sorted(cands, key=lambda x: (x[0], x[1].t)):
        if len(out) < max_n and all(abs(c.t - o.t) >= min_gap for o in out) and c.t > 4:
            out.append(c)
    return sorted(out, key=lambda x: x.t)


def tension_gain(n: int, points: list[Tension]) -> np.ndarray:
    """Multiplicador de la música: silencio en cada momento de tensión y vuelta suave."""
    g = np.ones(n, dtype=np.float32)
    for p in points:
        a = p.t - (0.12 if p.kind == "trampa" else 0.0)
        b = p.t + (1.3 if p.kind == "trampa" else 1.1)
        ia, ib, ic = int(a * SR), int(b * SR), int((b + 0.4) * SR)
        pre = int(0.35 * SR) if p.kind == "trampa" else int(0.05 * SR)
        if ia - pre > 0:
            g[ia - pre : ia] = np.minimum(g[ia - pre : ia], np.linspace(1, 0, pre))
        g[max(0, ia) : min(n, ib)] = 0
        if ib < n:
            m = min(n, ic) - ib
            g[ib : ib + m] = np.minimum(g[ib : ib + m], np.linspace(0, 1, m))
    return g


def mix_audio(timings: list[SceneTiming], cfg: RenderConfig, out: Path) -> np.ndarray:
    total = timings[-1].end
    track = np.zeros(int(total * SR) + SR, dtype=np.float32)
    voice = np.zeros_like(track)
    for i, st in enumerate(timings):
        mix_at(voice, st.audio, st.start)
        if cfg.sfx:
            if i > 0:
                mix_at(track, sfx.get("whoosh"), max(0, st.start - 0.32), cfg.sfx_volume)
            if i == 0 and st.scene.tipo == "hook":
                mix_at(track, sfx.get("impact"), max(0, st.start - 0.12), cfg.sfx_volume * 1.6)
            if st.scene.tipo == "resumen":
                mix_at(track, sfx.get("ding"), st.start, cfg.sfx_volume * 0.8)
            for when in element_times(st):
                mix_at(track, sfx.get("pop"), when, cfg.sfx_volume * 0.7)
    points = tension_points(timings) if cfg.tension else []
    if cfg.sfx:
        for p in points:
            if p.kind == "trampa":
                mix_at(track, sfx.get("tapestop"), max(0, p.t - 0.45), cfg.sfx_volume * 1.3)
                mix_at(track, sfx.get("impact"), p.t, cfg.sfx_volume * 1.2)
            else:
                mix_at(track, sfx.get("riser"), max(0, p.t - 0.8), cfg.sfx_volume * 1.0)
                mix_at(track, sfx.get("impact"), p.t, cfg.sfx_volume * 1.5)
    if cfg.music:
        bg = music.background(len(track) / SR + 0.1, cfg.music_style)
        if len(bg) < len(track):
            bg = np.pad(bg, (0, len(track) - len(bg)))
        gain = music.duck_gain(voice, cfg.music_volume, cfg.music_ducked)
        track += bg[: len(track)] * gain[: len(track)] * tension_gain(len(track), points)
    track += voice
    peak = np.abs(track).max()
    if peak > 0.98:
        track *= 0.98 / peak
    track = track[: int(total * SR)]
    raw = out.with_name(out.stem + "_raw.wav")
    save_wav(raw, track)
    music.loudnorm(raw, out, cfg.lufs)
    return voice[: int(total * SR)]


def popup_times(st: SceneTiming) -> list[tuple[float, float, object]]:
    """(inicio, fin, grafico) en tiempo local de la escena. Cada gráfico salta cuando la voz
    dice su palabra; si la palabra no aparece, se reparten a lo largo de la escena."""
    out, used = [], set()
    gs = st.scene.graficos
    for k, g in enumerate(gs):
        target = norm(g.en_palabra.split()[0]) if g.en_palabra.strip() else ""
        t0 = None
        for j, w in enumerate(st.words):
            if j not in used and norm(w.text) == target:
                t0 = w.start
                used.add(j)
                break
        if t0 is None:
            t0 = st.voice_dur * (0.15 + 0.7 * k / max(1, len(gs)))
        out.append([t0, t0 + g.duracion, g])
    out.sort(key=lambda x: x[0])
    for a, b in zip(out, out[1:]):  # sin solaparse
        a[1] = min(a[1], b[0] - 0.05)
    return [tuple(x) for x in out]


def word_time(st: SceneTiming, word: str | None, after: float = 0.0) -> float | None:
    """Momento (local) en que la voz dice `word` (primera palabra), a partir de `after`."""
    if not word or not word.strip():
        return None
    target = norm(word.split()[0])
    return next((w.start for w in st.words if w.start >= after - 0.01 and norm(w.text) == target), None)


def times3d(st: SceneTiming) -> tuple[list[float], list[float]]:
    """Cuándo aparece cada vector y cada plano de la escena 3D (tiempo local)."""
    e3 = st.scene.escena3d
    vs, last = [], 0.0
    fallback = _stagger(len(e3.vectores), st.voice_dur)
    for k, v in enumerate(e3.vectores):
        t = word_time(st, v.en_palabra, last)
        if t is None:  # sin palabra: es contexto de la escena anterior, aparece enseguida
            t = 0.05 + 0.25 * k if not v.en_palabra else fallback[k]
        vs.append(t)
        last = t
    ps = []
    for pl in e3.planos:
        t = word_time(st, pl.en_palabra)
        ps.append(t if t is not None else (0.05 if not pl.en_palabra else max(vs[:2] or [0.5]) + 0.8))
    return vs, ps


def export_b3d_jobs(timings: list[SceneTiming], cfg: RenderConfig, out_dir: Path) -> list[Path]:
    """Escribe un job por escena 3D para tools/b3d_render.py (Blender). Devuelve las rutas."""
    from .graphics import COLORS
    jobs = []
    for i, st in enumerate(timings):
        e3 = st.scene.escena3d
        if not e3:
            continue
        block_start = timings[i - 1].end if i > 0 else 0.0
        va, pa = times3d(st)
        tips, segs = {}, []
        for v, t in zip(e3.vectores, va):
            o = tips.get(v.desde, [0.0, 0.0, 0.0]) if v.desde else [0.0, 0.0, 0.0]
            e = [o[0] + v.x, o[1] + v.y, o[2] + v.z]
            tips[v.nombre] = e
            segs.append({"o": o, "e": e, "name": v.nombre, "color": COLORS.get(v.color, (255, 255, 255)),
                         "dashed": v.discontinuo, "appear": t if v.en_palabra else (t if t > 0.3 else None)})
        vec = {v.nombre: [v.x, v.y, v.z] for v in e3.vectores}
        planes = []
        for pl, t in zip(e3.planos, pa):
            if len(pl.generadores) < 2 or any(g not in vec for g in pl.generadores[:2]):
                continue
            planes.append({"a": vec[pl.generadores[0]], "b": vec[pl.generadores[1]], "color": COLORS.get(pl.color, (80, 180, 255)),
                           "label": pl.etiqueta, "appear": t if pl.en_palabra else None})
        lt0, lt1 = block_start - st.start, st.end - st.start
        n = int(math.ceil((lt1 - lt0) * cfg.b3d_fps)) + 1
        d = out_dir / f"escena_{i + 1:02d}"
        job = {"fps": cfg.b3d_fps, "w": cfg.b3d_w, "h": cfg.b3d_h, "samples": 8, "out": str(d),
               "frames": [round(lt0 + k / cfg.b3d_fps, 4) for k in range(n)], "segs": segs, "planes": planes,
               "objeto": e3.objeto, "ejes": list(e3.ejes), "orbita": e3.orbita, "azimut": e3.azimut, "elevacion": e3.elevacion}
        out_dir.mkdir(parents=True, exist_ok=True)
        jp = out_dir / f"job_{i + 1:02d}.json"
        old = json.loads(jp.read_text()) if jp.exists() else None
        if old != job and d.exists():  # el job cambió: fotogramas viejos no sirven
            import shutil
            shutil.rmtree(d)
        jp.write_text(json.dumps(job))
        jobs.append(jp)
    return jobs


class B3DFrames:
    """Fotogramas Blender de una escena, con fundido entre fotogramas para subir a 30 fps."""

    def __init__(self, d: Path, job: dict, w: int, h: int):
        self.d, self.frames, self.fps = d, job["frames"], job["fps"]
        self.w, self.h = w, h
        self._cache: dict = {}
        r = int(40 * w / 994)
        m = Image.new("L", (w, h), 0)
        ImageDraw.Draw(m).rounded_rectangle([0, 0, w - 1, h - 1], radius=r, fill=255)
        self.mask = m

    def _get(self, k: int) -> Image.Image:
        k = max(0, min(len(self.frames) - 1, k))
        if k not in self._cache:
            if len(self._cache) > 6:
                self._cache.pop(next(iter(self._cache)))
            im = Image.open(self.d / f"{k:04d}.png").convert("RGB").resize((self.w, self.h), Image.LANCZOS)
            im.putalpha(self.mask)
            self._cache[k] = im
        return self._cache[k]

    def at(self, lt: float) -> Image.Image:
        x = (lt - self.frames[0]) * self.fps
        k = int(math.floor(x))
        f = x - k
        a = self._get(k)
        if f < 0.2 or k + 1 >= len(self.frames):
            return a
        return Image.blend(a, self._get(k + 1), f) if f < 0.8 else self._get(k + 1)

    @staticmethod
    def complete(d: Path, job: dict) -> bool:
        return d.exists() and all((d / f"{k:04d}.png").exists() for k in range(len(job["frames"])))


def element_times(st: SceneTiming) -> list[float]:
    """Momentos (globales) en que aparece cada punto de tarjeta, vector o gráfico: llevan 'pop'."""
    sc, times = st.scene, [st.start + a for a, _, _ in popup_times(st)]
    if sc.escena3d:
        a, b = times3d(st)
        times += [st.start + t for t in a + b]
    elif sc.diagrama:
        times += [st.start + t for t in _stagger(len(sc.diagrama.vectores), st.voice_dur)]
    elif sc.tarjeta:
        times += [st.start + t for t in _stagger(len(sc.tarjeta.puntos), st.voice_dur)]
    return times


def _stagger(n: int, dur: float) -> list[float]:
    """Reparte n apariciones entre el 10% y el 70% de la escena."""
    if n <= 0:
        return []
    a, b = 0.35, max(0.6, dur * 0.7)
    return [a + (b - a) * i / max(1, n - 1) for i in range(n)] if n > 1 else [a]


class Renderer:
    def __init__(self, guion: Guion, timings: list[SceneTiming], cfg: RenderConfig, voice: np.ndarray,
                 bg_mode: str, mascot_mode: str, cache: Path):
        self.g, self.T, self.cfg = guion, timings, cfg
        self.total = timings[-1].end
        self.env = envelope(voice, cfg.fps)
        self.video_bg = VideoBackground(bg_mode[6:], cfg) if bg_mode.startswith("video:") else None
        self.kb = [] if self.video_bg else [
            KenBurns(scene_background(st.scene, cfg, bg_mode, cache), cfg, i) for i, st in enumerate(timings)
        ]
        accents = [(255, 230, 0), (57, 255, 20), (0, 230, 255), (255, 120, 200)]
        self.heads = [
            headline(st.scene.texto_pantalla, cfg, accents[i % len(accents)], big=(st.scene.tipo == "hook"))
            for i, st in enumerate(timings)
        ]
        self.popups = [[(a, b, popup(g, cfg)) for a, b, g in popup_times(st)] for st in timings]
        W, H = cfg.width, cfg.height
        self.diagrams = [
            VectorDiagram(st.scene.diagrama, cfg, int(W * 0.84), int(H * 0.27)) if st.scene.diagrama else None
            for st in timings
        ]
        from .graphics3d import Scene3D
        self.s3d = [
            (Scene3D(st.scene.escena3d, cfg, int(W * 0.92), int(H * 0.40)), *times3d(st)) if st.scene.escena3d else None
            for st in timings
        ]
        self.b3d = [None] * len(timings)
        if cfg.b3d_dir:
            bd = Path(cfg.b3d_dir)
            for i, st in enumerate(timings):
                jp, d = bd / f"job_{i + 1:02d}.json", bd / f"escena_{i + 1:02d}"
                if st.scene.escena3d and jp.exists():
                    job = json.loads(jp.read_text())
                    if B3DFrames.complete(d, job):
                        self.b3d[i] = B3DFrames(d, job, int(W * 0.92), int(H * 0.40))
                    else:
                        print(f"[b3d] escena {i + 1}: faltan fotogramas Blender, uso la vista 2D")
        self.clips = [_load_clip(st.scene.clip, int(W * 0.9)) if st.scene.clip else None for st in timings]
        self.mascot = load_mascot(cfg, mascot_mode)
        self.tension = tension_points(timings) if cfg.tension else []
        self._sub_cache: dict = {}
        self._card_cache: dict = {}

    def _vignette(self, alpha: int) -> Image.Image:
        a = max(0, min(255, alpha)) // 8 * 8
        key = ("vig", a)
        if key not in self._card_cache:
            W, H = self.cfg.width, self.cfg.height
            yy, xx = np.mgrid[0:H:4, 0:W:4]
            r = np.sqrt(((xx - W / 2) / (W / 2)) ** 2 + ((yy - H / 2) / (H / 2)) ** 2)
            m = (np.clip((r - 0.55) / 0.6, 0, 1) ** 1.5 * a).astype(np.uint8)
            mask = Image.fromarray(m).resize((W, H), Image.BILINEAR)
            v = Image.new("RGBA", (W, H), (220, 0, 30, 0))
            v.putalpha(mask)
            self._card_cache[key] = v
        return self._card_cache[key]

    def scene_at(self, t: float) -> int:
        for i, st in enumerate(self.T):
            if t < st.end:
                return i
        return len(self.T) - 1

    def frame(self, t: float) -> np.ndarray:
        cfg, W, H = self.cfg, self.cfg.width, self.cfg.height
        i = self.scene_at(t)
        st = self.T[i]
        block_start = self.T[i - 1].end if i > 0 else 0.0
        lt = t - st.start  # tiempo local respecto al inicio de la voz
        p = (t - block_start) / max(0.01, st.end - block_start)

        if self.video_bg:
            frame = self.video_bg.frame(t).convert("RGBA")
        else:
            frame = self.kb[i].frame(p).convert("RGBA")

        # titular con "pop" al entrar (en el gancho, cae de golpe desde grande)
        hook = i == 0 and sc_is_hook(st)
        k = 2.2 - 1.2 * ease_out((t - block_start) / 0.28) if hook else ease_out_back((t - block_start) / 0.35)
        hd = self.heads[i]
        if k > 0.02:
            hdk = hd if abs(k - 1) < 0.01 else hd.resize((max(1, int(hd.width * k)), max(1, int(hd.height * k))), Image.BILINEAR)
            if hdk.width > W * 1.6:
                hdk = hdk.crop(((hdk.width - int(W * 1.6)) // 2, 0, (hdk.width + int(W * 1.6)) // 2, hdk.height))
            _paste_clipped(frame, hdk, (W - hdk.width) // 2, int(H * 0.115) - hdk.height // 2)

        # gráfico corto activo (salta con su palabra)
        sc = st.scene
        active_pop = next(((a, b, im) for a, b, im in self.popups[i] if a <= lt < b), None)
        base_frame = frame
        if active_pop is not None:
            frame = Image.new("RGBA", (W, H), (0, 0, 0, 0))  # capa de tarjeta/diagrama, se atenúa

        # diagrama o tarjeta, siempre debajo del titular
        top = max(int(H * 0.19), int(H * 0.115) + self.heads[i].height // 2 + int(H * 0.005))
        if self.clips[i] is not None:
            img = _clip_frame(self.clips[i], max(0.0, t - block_start))
            frame.alpha_composite(img, ((W - img.width) // 2, top))
        elif self.s3d[i] is not None:
            sc3, va, pa = self.s3d[i]
            img = self.b3d[i].at(lt) if self.b3d[i] is not None else sc3.render(lt, va, pa)
            k3 = ease_out_back((t - block_start) / 0.4)
            if k3 < 0.99:
                img = img.resize((max(1, int(img.width * k3)), max(1, int(img.height * k3))), Image.BILINEAR)
            frame.alpha_composite(img, ((W - img.width) // 2, top + (int(H * 0.40) - img.height) // 2))
        elif self.diagrams[i] is not None:
            times = _stagger(len(sc.diagrama.vectores), st.voice_dur)
            prog = [min(1.0, max(0.0, (lt - a) / 0.45)) for a in times]
            img = self.diagrams[i].render(prog)
            frame.alpha_composite(img, ((W - img.width) // 2, top))
            if sc.tarjeta and sc.tarjeta.puntos:
                key = ("strip", i)
                if key not in self._card_cache:
                    self._card_cache[key] = formula_strip("   ".join(sc.tarjeta.puntos), cfg)
                fs = self._card_cache[key]
                if lt > times[-1] + 0.3:
                    frame.alpha_composite(fs, ((W - fs.width) // 2, top + img.height - fs.height // 3))
        elif sc.tarjeta:
            times = _stagger(len(sc.tarjeta.puntos), st.voice_dur)
            visible = sum(1 for a in times if lt >= a)
            ck = (i, visible)
            if ck not in self._card_cache:
                self._card_cache[ck] = card(sc.tarjeta.titulo, sc.tarjeta.puntos, visible, cfg)
            c = self._card_cache[ck]
            kk = ease_out_back((t - block_start) / 0.4)
            if kk > 0.02:
                ci = c if abs(kk - 1) < 0.01 else c.resize((max(1, int(c.width * kk)), max(1, int(c.height * kk))), Image.BILINEAR)
                frame.alpha_composite(ci, ((W - ci.width) // 2, top + (c.height - ci.height) // 2))

        if active_pop is not None:
            a, b, im = active_pop
            layer = frame
            layer.putalpha(layer.getchannel("A").point(lambda v: v * 30 // 100))
            frame = base_frame
            frame.alpha_composite(layer)
            kk = ease_out_back((lt - a) / 0.22)
            fade = min(1.0, (b - lt) / 0.15)
            if kk > 0.02 and fade > 0:
                pim = im if abs(kk - 1) < 0.01 else im.resize((max(1, int(im.width * kk)), max(1, int(im.height * kk))), Image.BILINEAR)
                if fade < 1:
                    pim = pim.copy()
                    pim.putalpha(pim.getchannel("A").point(lambda v: int(v * fade)))
                _paste_clipped(frame, pim, (W - pim.width) // 2, int(H * 0.33) - pim.height // 2)

        # mascota (antes que los subtítulos: los subtítulos siempre encima)
        if self.mascot is not None:
            amp = float(self.env[min(len(self.env) - 1, int(t * cfg.fps))])
            m, (mx, my) = self.mascot.frame(t, sc.emocion, amp)
            frame.alpha_composite(m, (mx, my)) if mx >= 0 and my >= 0 else _paste_clipped(frame, m, mx, my)

        # subtítulos
        for ch in st.chunks:
            if ch.start <= lt < ch.end:
                active = next((j for j, w in enumerate(ch.words) if w.start <= lt < w.end + 0.05), -1)
                pop = 0.86 + 0.14 * ease_out_back((lt - ch.start) / 0.12)
                pop_q = round(pop, 2)
                key = (i, id(ch), active, pop_q)
                if key not in self._sub_cache:
                    if len(self._sub_cache) > 400:
                        self._sub_cache.clear()
                    self._sub_cache[key] = subtitle([w.text for w in ch.words], active, ch.keywords, cfg, pop_q)
                s = self._sub_cache[key]
                frame.alpha_composite(s, ((W - s.width) // 2, int(H * cfg.subtitle_y) - s.height // 2))
                break

        # gancho: zoom de golpe + sacudida + destello en el primer medio segundo
        if hook and t < 0.6:
            z = 1.0 + 0.14 * (1 - ease_out(t / 0.45))
            amp_px = 18 * (W / 1080) * max(0.0, 1 - t / 0.5)
            dx = math.sin(t * 90) * amp_px
            dy = math.cos(t * 77) * amp_px
            cw, ch = W / z, H / z
            x0 = min(max(0.0, (W - cw) / 2 + dx), W - cw)
            y0 = min(max(0.0, (H - ch) / 2 + dy), H - ch)
            frame = frame.resize((W, H), Image.BILINEAR, box=(x0, y0, x0 + cw, y0 + ch))
            if t < 0.12:
                flash = Image.new("RGBA", (W, H), (255, 255, 255, int(200 * (1 - t / 0.12))))
                frame.alpha_composite(flash)

        # momentos de tensión: golpe de zoom + sacudida; viñeta roja en las trampas
        for tp in self.tension:
            dt = t - tp.t
            if 0 <= dt < 1.2:
                if dt < 0.45:
                    frame = _punch(frame, dt, W, H, 0.10, 14)
                if tp.kind == "trampa":
                    frame.alpha_composite(self._vignette(int(170 * (1 - dt / 1.2))))
                elif dt < 0.1:
                    frame.alpha_composite(Image.new("RGBA", (W, H), (255, 255, 255, int(170 * (1 - dt / 0.1)))))
            elif tp.kind == "drop" and -0.8 <= dt < 0:  # subida: la imagen se acerca poco a poco
                frame = frame.resize((W, H), Image.BILINEAR, box=_zoom_box(W, H, 1 + 0.05 * (1 + dt / 0.8)))

        # barra de progreso
        bar = int(W * min(1.0, t / self.total))
        frame.paste((255, 230, 0, 255), (0, 0, max(1, bar), max(4, H // 240)))
        return np.asarray(frame.convert("RGB"))


def _load_clip(path: str, width: int):
    from moviepy import VideoFileClip
    c = VideoFileClip(path, audio=False)
    return c.resized(width=width)


def _clip_frame(clip, t: float) -> Image.Image:
    t = min(t, clip.duration - 1.0 / max(1, clip.fps or 30))  # al acabar se queda en el último fotograma
    return Image.fromarray(clip.get_frame(t)).convert("RGBA")


def _zoom_box(W: int, H: int, z: float, dx: float = 0, dy: float = 0):
    cw, ch = W / z, H / z
    x0 = min(max(0.0, (W - cw) / 2 + dx), W - cw)
    y0 = min(max(0.0, (H - ch) / 2 + dy), H - ch)
    return (x0, y0, x0 + cw, y0 + ch)


def _punch(frame: Image.Image, dt: float, W: int, H: int, strength: float, shake_px: float) -> Image.Image:
    z = 1.0 + strength * (1 - ease_out(dt / 0.4))
    a = shake_px * (W / 1080) * max(0.0, 1 - dt / 0.3)
    return frame.resize((W, H), Image.BILINEAR, box=_zoom_box(W, H, z, math.sin(dt * 90) * a, math.cos(dt * 77) * a))


def sc_is_hook(st: SceneTiming) -> bool:
    return st.scene.tipo == "hook"


def _paste_clipped(frame: Image.Image, img: Image.Image, x: int, y: int) -> None:
    cx, cy = max(0, -x), max(0, -y)
    if cx >= img.width or cy >= img.height:
        return
    frame.alpha_composite(img.crop((cx, cy, img.width, img.height)), (max(0, x), max(0, y)))


def run(guion: Guion, out_mp4: Path, cfg: RenderConfig, tts: str = "edge", voice: str | None = None,
        bg: str = "procedural", mascot: str = "auto", preview_frames: list[float] | None = None,
        solo_3d: bool = False) -> Path:
    from moviepy import AudioFileClip, VideoClip

    work = out_mp4.parent / (out_mp4.stem + "_work")
    work.mkdir(parents=True, exist_ok=True)
    timings = synthesize(guion, work, tts, voice, cfg.scene_gap)
    if cfg.music_style == "auto":
        from dataclasses import replace
        cfg = replace(cfg, music_style=music.pick_preset(guion.titulo))
    wav = work / "audio_final.wav"
    if solo_3d:
        jobs = export_b3d_jobs(timings, cfg, Path(cfg.b3d_dir))
        print(f"[b3d] {len(jobs)} jobs en {cfg.b3d_dir}")
        return out_mp4
    voice_track = mix_audio(timings, cfg, wav)
    (work / "timeline.json").write_text(json.dumps([
        {"id": st.scene.id, "inicio": round(st.start, 3), "duracion_voz": round(st.voice_dur, 3), "fin": round(st.end, 3),
         "palabras": [[w.text, round(w.start, 3), round(w.end, 3)] for w in st.words]} for st in timings
    ], ensure_ascii=False, indent=1), encoding="utf-8")

    r = Renderer(guion, timings, cfg, voice_track, bg, mascot, out_mp4.parent / "cache")
    if preview_frames:
        for tt in preview_frames:
            Image.fromarray(r.frame(tt)).save(work / f"preview_{tt:05.1f}.png")
        print(f"[preview] fotogramas en {work}")
    total = timings[-1].end
    print(f"[render] {total:.1f}s a {cfg.width}x{cfg.height} {cfg.fps}fps -> {out_mp4}")
    clip = VideoClip(frame_function=r.frame, duration=total).with_audio(AudioFileClip(str(wav)))
    clip.write_videofile(
        str(out_mp4), fps=cfg.fps, codec="libx264", audio_codec="aac", audio_bitrate="192k",
        preset="medium", threads=4, ffmpeg_params=["-pix_fmt", "yuv420p", "-crf", "20", "-movflags", "+faststart"],
        logger="bar",
    )
    return out_mp4
