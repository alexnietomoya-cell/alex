"""Música de fondo con ducking (baja sola cuando habla la voz) y normalización de volumen.

Pon una pista libre de derechos (Pixabay Music, YouTube Audio Library...) en
assets/music/: se usa la primera por orden alfabético, en bucle. Sin pista, se
sintetiza un fondo animado (124 BPM; o lo-fi con --musica lofi) para que el vídeo no quede en silencio.
"""
from __future__ import annotations

import subprocess
from pathlib import Path

import numpy as np

from .audio import SR, ffmpeg_exe, load_audio, save_wav

MUSIC_DIR = Path(__file__).resolve().parents[2] / "assets" / "music"


def synth_lofi(seconds: float, bpm: int = 92) -> np.ndarray:
    """Acordes suaves (Am-F-C-G) + bombo y hi-hat discretos."""
    n = int(seconds * SR)
    t = np.arange(n) / SR
    beat = 60 / bpm
    bar = beat * 4
    chords = [(220.0, 261.63, 329.63), (174.61, 220.0, 261.63), (261.63, 329.63, 392.0), (196.0, 246.94, 293.66)]
    out = np.zeros(n, dtype=np.float32)
    for k in range(int(seconds / bar) + 1):
        s, e = int(k * bar * SR), min(n, int((k + 1) * bar * SR))
        if s >= n:
            break
        tt = t[s:e] - k * bar
        env = np.minimum(1, tt / 0.3) * np.exp(-tt * 0.35)
        for f in chords[k % 4]:
            out[s:e] += (0.10 * np.sin(2 * np.pi * f * tt) + 0.03 * np.sin(4 * np.pi * f * tt)) * env
    rng = np.random.default_rng(3)
    for k in range(int(seconds / beat) + 1):
        s = int(k * beat * SR)
        if s >= n:
            break
        m = min(n - s, int(0.25 * SR))
        tk = np.arange(m) / SR
        if k % 2 == 0:  # bombo
            out[s : s + m] += 0.35 * np.sin(2 * np.pi * (50 + 60 * np.exp(-tk * 25)) * tk) * np.exp(-tk * 14)
        h = int(beat / 2 * SR) + s  # hi-hat a contratiempo
        if h + 2000 < n:
            out[h : h + 2000] += 0.04 * rng.standard_normal(2000) * np.exp(-np.arange(2000) / 300)
    return out / (np.abs(out).max() + 1e-9) * 0.7


def _saw(f, t, harm=8):
    return sum(np.sin(2 * np.pi * f * h * t) / h for h in range(1, harm + 1))


def synth_upbeat(seconds: float, bpm: int = 124) -> np.ndarray:
    """Fondo animado: bombo a negras, palmada en 2 y 4, hi-hats a semicorcheas,
    bajo a contratiempo y arpegio pluck sobre Am-F-C-G. Con bombeo (sidechain)."""
    n = int(seconds * SR)
    beat = 60 / bpm
    six = beat / 4
    bar = beat * 4
    roots = [110.0, 87.31, 130.81, 98.0]  # A2 F2 C3 G2
    triads = [(440.0, 523.25, 659.25), (349.23, 440.0, 523.25), (523.25, 659.25, 783.99), (392.0, 493.88, 587.33)]
    out = np.zeros(n + SR, dtype=np.float32)
    pump = np.ones(n + SR, dtype=np.float32)
    rng = np.random.default_rng(7)

    def add(sig, start):
        s = int(start * SR)
        if s < n:
            out[s : s + len(sig)] += sig[: len(out) - s]

    nb = int(seconds / beat) + 1
    for k in range(nb):
        t0 = k * beat
        m = int(0.30 * SR); tk = np.arange(m) / SR
        add(0.9 * np.sin(2 * np.pi * (45 + 90 * np.exp(-tk * 30)) * tk) * np.exp(-tk * 9), t0)  # bombo
        s = int(t0 * SR); m2 = int(0.22 * SR)
        if s < n:
            pump[s : s + m2] = np.minimum(pump[s : s + m2], 0.35 + 0.65 * (np.arange(m2) / m2) ** 0.8)
        if k % 4 in (1, 3):  # palmada
            m = int(0.18 * SR); tk = np.arange(m) / SR
            add(0.30 * rng.standard_normal(m) * np.exp(-tk * 22), t0)
        bar_i = int(t0 / bar) % 4
        m = int(beat / 2 * SR); tk = np.arange(m) / SR  # bajo a contratiempo
        add(0.22 * _saw(roots[bar_i], tk, 5) * np.exp(-tk * 6), t0 + beat / 2)
    for k in range(int(seconds / six) + 1):  # hi-hats y arpegio
        t0 = k * six
        m = int(0.05 * SR); tk = np.arange(m) / SR
        add((0.10 if k % 2 else 0.05) * rng.standard_normal(m) * np.exp(-tk * 90), t0)
        bar_i = int(t0 / bar) % 4
        notes = triads[bar_i] + (triads[bar_i][0] * 2,)
        f = notes[[0, 1, 2, 3, 2, 1, 2, 3][k % 8]]
        m = int(six * 1.8 * SR); tk = np.arange(m) / SR
        add(0.07 * _saw(f, tk, 4) * np.exp(-tk * 14), t0)
    out = out[:n] * pump[:n]
    return out / (np.abs(out).max() + 1e-9) * 0.7


def background(seconds: float, style: str = "animada") -> np.ndarray:
    tracks = sorted(p for p in MUSIC_DIR.glob("*") if p.suffix.lower() in (".mp3", ".wav", ".ogg", ".m4a")) if MUSIC_DIR.exists() else []
    if tracks:
        print(f"[música] {tracks[0].name}")
        m = load_audio(tracks[0])
        m = m / (np.abs(m).max() + 1e-9) * 0.7
        reps = int(np.ceil(seconds * SR / len(m)))
        m = np.tile(m, reps)[: int(seconds * SR)]
    else:
        print("[música] sin pista en assets/music/: uso un fondo sintetizado")
        m = synth_upbeat(seconds) if style == "animada" else synth_lofi(seconds)
    fade = int(1.5 * SR)  # fundido final
    m[-fade:] *= np.linspace(1, 0, fade)
    return m.astype(np.float32)


def duck_gain(voice: np.ndarray, base: float, ducked: float, attack: float = 0.05, release: float = 0.35) -> np.ndarray:
    """Ganancia de la música: `base` en silencios, `ducked` cuando hay voz (sidechain simple)."""
    hop = SR // 100  # 10 ms
    n = int(np.ceil(len(voice) / hop))
    pad = np.zeros(n * hop, dtype=np.float32)
    pad[: len(voice)] = voice
    rms = np.sqrt((pad.reshape(n, hop) ** 2).mean(axis=1))
    active = rms > (np.percentile(rms[rms > 0], 30) * 0.5 if (rms > 0).any() else 1)
    target = np.where(active, ducked, base)
    g = np.empty(n, dtype=np.float32)
    a, r = 1 - np.exp(-0.01 / attack), 1 - np.exp(-0.01 / release)
    cur = base
    for i in range(n):
        k = a if target[i] < cur else r
        cur += (target[i] - cur) * k
        g[i] = cur
    return np.repeat(g, hop)[: len(voice)]


def loudnorm(src: Path, dst: Path, lufs: float = -14.0) -> Path:
    """Normaliza a la sonoridad de TikTok/Reels con el filtro loudnorm de FFmpeg (2 pasadas)."""
    import json
    import re

    probe = subprocess.run(
        [ffmpeg_exe(), "-hide_banner", "-i", str(src), "-af", f"loudnorm=I={lufs}:TP=-1.5:LRA=11:print_format=json", "-f", "null", "-"],
        capture_output=True, text=True,
    ).stderr
    m = re.search(r"\{[^{}]*\"input_i\"[^{}]*\}", probe, re.S)
    if m:
        st = json.loads(m.group(0))
        af = (f"loudnorm=I={lufs}:TP=-1.5:LRA=11:measured_I={st['input_i']}:measured_TP={st['input_tp']}:"
              f"measured_LRA={st['input_lra']}:measured_thresh={st['input_thresh']}:offset={st['target_offset']}:linear=true")
    else:
        af = f"loudnorm=I={lufs}:TP=-1.5:LRA=11"
    subprocess.run([ffmpeg_exe(), "-y", "-v", "error", "-i", str(src), "-af", af, "-ar", str(SR), str(dst)], check=True)
    return dst
