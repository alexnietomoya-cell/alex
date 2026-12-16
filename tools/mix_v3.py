"""Audio y montaje de un short v3 (fotogramas Three.js + música + SFX [+ voz]) a -14 LUFS.

Uso:
    python tools/mix_v3.py --frames out/v3/t3_1_frames --dur 15 --musica synthwave --bpm 128 --loop \
        --sfx "1.0:whoosh,2.8:pop,8.0:riser,9.0:impact" --silencio 8.55:9.0 --out out/v3/T3_1_v3_determinante.mp4

Con --loop la música se toma de la parte estable de una pista el doble de larga, así el final empalma con el inicio.
Escribe también <out>_sin_musica.mp4 (para TikTok/Reels con sonido en tendencia).
"""
from __future__ import annotations

import argparse
import json
import subprocess
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from shorts import music, sfx  # noqa: E402
from shorts.audio import SR, load_audio, mix_at, save_wav  # noqa: E402


def _measure_i(path: Path, af: str = "anull") -> float:
    r = subprocess.run(["ffmpeg", "-hide_banner", "-i", str(path), "-af", f"{af},ebur128", "-f", "null", "-"],
                       capture_output=True, text=True)
    line = [l for l in r.stderr.splitlines() if l.strip().startswith("I:")][-1]
    return float(line.split()[1])


def _true_peak(path: Path) -> float:
    r = subprocess.run(["ffmpeg", "-hide_banner", "-i", str(path), "-af", "ebur128=peak=true", "-f", "null", "-"],
                       capture_output=True, text=True)
    line = [l for l in r.stderr.splitlines() if l.strip().startswith("Peak:")][-1]
    return float(line.split()[1])


def loudnorm(src: Path, dst: Path, target: float = -14.0) -> None:
    """Ganancia + limitador iterando hasta -14 LUFS ±0,3 y pico real <= -1,8 dBTP (margen para el AAC)."""
    limit = 0.68
    for _ in range(4):
        lim = f"alimiter=limit={limit:.3f}:attack=0.5:release=60:level=false"
        gain = target - _measure_i(src)
        for _ in range(4):
            af = f"volume={gain:.2f}dB,{lim}"
            err = target - _measure_i(src, af)
            if abs(err) < 0.3:
                break
            gain += err
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(src), "-af", af, "-ar", "48000", str(dst)], check=True)
        tp = _true_peak(dst); print(f"[loud] limit={limit:.3f} gain={gain:.1f} tp={tp}")
        if tp <= -1.8:
            break
        limit *= 10 ** ((-1.8 - tp - 0.2) / 20)
    else:
        # último recurso: bajar todo hasta el pico seguro (sacrifica algo de sonoridad)
        tmp = dst.with_name(dst.stem + "_tp.wav")
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(dst), "-af", f"volume={-2.0 - tp:.2f}dB", str(tmp)], check=True)
        tmp.replace(dst)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--frames", required=True)
    ap.add_argument("--dur", type=float, required=True)
    ap.add_argument("--fps", type=int, default=30)
    ap.add_argument("--musica", default="synthwave")
    ap.add_argument("--bpm", type=float, default=None)
    ap.add_argument("--loop", action="store_true")
    ap.add_argument("--sfx", default="", help="t:nombre[:vol],...")
    ap.add_argument("--silencio", default="", help="a:b,... tramos con la música en silencio (tensión)")
    ap.add_argument("--voz", default=None, help="wav/mp3 de voz ya montado (opcional)")
    ap.add_argument("--sfx-file", default=None, help="sfx.json de la página: [[t, nombre, vol], ...] o {sfx:[...], silencio:[[a,b]]}")
    ap.add_argument("--music-vol", type=float, default=0.5)
    ap.add_argument("--out", required=True)
    a = ap.parse_args()

    n = int(a.dur * SR)
    if a.loop:
        m = music.synth_preset(a.dur * 2, a.musica, bpm=a.bpm)[n:2 * n]
    else:
        m = music.synth_preset(a.dur, a.musica, bpm=a.bpm)[:n]
    m = np.pad(m, (0, max(0, n - len(m))))[:n]
    gain = np.full(n, a.music_vol, np.float32)
    for tr in filter(None, a.silencio.split(",")):
        s0, s1 = (float(x) for x in tr.split(":"))
        i0, i1 = int(s0 * SR), int(s1 * SR)
        fade = int(0.06 * SR)
        gain[i0:i1] = 0
        gain[max(0, i0 - fade):i0] *= np.linspace(1, 0, min(fade, i0))
    voice = np.zeros(n, np.float32)
    if a.voz:
        v = load_audio(a.voz)[:n]
        voice[:len(v)] = v
        gain *= music.duck_gain(voice, 1.0, 0.3)[:n]
    if a.sfx_file:
        d = json.loads(Path(a.sfx_file).read_text(encoding="utf-8"))
        evs = d["sfx"] if isinstance(d, dict) else d
        a.sfx = ",".join(filter(None, [a.sfx] + [f"{t}:{nm}:{v}" for t, nm, v in evs]))
        if isinstance(d, dict) and d.get("silencio"):
            a.silencio = ",".join(filter(None, [a.silencio] + [f"{x}:{y}" for x, y in d["silencio"]]))
            for tr in d["silencio"]:
                i0, i1 = int(tr[0] * SR), int(tr[1] * SR)
                gain[i0:i1] = 0
    fx = np.zeros(n, np.float32)
    for item in filter(None, a.sfx.split(",")):
        parts = item.split(":")
        t, name = float(parts[0]), parts[1]
        vol = float(parts[2]) if len(parts) > 2 else 0.6
        mix_at(fx, sfx.get(name), t, vol)
    out = Path(a.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    work = out.with_suffix("")
    for tag, mix in (("", m * gain + fx + voice), ("_sin_musica", fx + voice)):
        raw = Path(f"{work}{tag}_raw.wav")
        save_wav(raw, mix / max(1e-6, np.abs(mix).max()) * 0.9)
        norm = Path(f"{work}{tag}.wav")
        loudnorm(raw, norm)
        dst = Path(f"{work}{tag}.mp4")
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-framerate", str(a.fps), "-i", f"{a.frames}/%05d.jpg", "-i", str(norm),
                        "-c:v", "libx264", "-preset", "slow", "-crf", "18", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k",
                        "-shortest", "-movflags", "+faststart", str(dst)], check=True)
        # el AAC puede pasarse del pico (graves de trap/808): comprobar el mp4 y recodificar el audio más bajo si hace falta
        for _ in range(3):
            tp = _true_peak(dst)
            if tp <= -1.0:
                break
            tmp = dst.with_name(dst.stem + "_fix.mp4")
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(dst), "-c:v", "copy", "-af", f"volume={-1.3 - tp:.2f}dB,alimiter=limit=0.7:attack=0.5:release=60:level=false",
                            "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", str(tmp)], check=True)
            tmp.replace(dst)
        raw.unlink()
        norm.unlink()
        print("[v3]", dst)


if __name__ == "__main__":
    main()
