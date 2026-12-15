"""Efectos de sonido sintetizados con numpy (whoosh, pop, ding).

Así el MVP no depende de descargar SFX con licencia. Si pones tus propios
archivos en assets/sfx/whoosh.wav, pop.wav o ding.wav, se usan esos.
"""
from __future__ import annotations

from pathlib import Path

import numpy as np

from .audio import SR, load_audio

SFX_DIR = Path(__file__).resolve().parents[2] / "assets" / "sfx"


def _env(n: int, attack: float, release: float) -> np.ndarray:
    t = np.linspace(0, 1, n)
    a = np.clip(t / max(attack, 1e-3), 0, 1)
    r = np.clip((1 - t) / max(release, 1e-3), 0, 1)
    return a * r


def whoosh(dur: float = 0.45) -> np.ndarray:
    n = int(SR * dur)
    rng = np.random.default_rng(1)
    noise = rng.standard_normal(n)
    # ruido filtrado con un paso-banda que barre de grave a agudo (filtro de 1 polo variable)
    out = np.zeros(n)
    cutoff = np.linspace(0.02, 0.35, n) ** 1.5
    lp = hp = 0.0
    for i in range(n):
        lp += cutoff[i] * (noise[i] - lp)
        hp += 0.02 * (lp - hp)
        out[i] = lp - hp
    out *= _env(n, 0.55, 0.45)
    return (out / (np.abs(out).max() + 1e-9) * 0.8).astype(np.float32)


def pop(dur: float = 0.12) -> np.ndarray:
    n = int(SR * dur)
    t = np.arange(n) / SR
    freq = 900 * np.exp(-t * 30) + 250  # caída rápida de tono: "pop"
    phase = 2 * np.pi * np.cumsum(freq) / SR
    out = np.sin(phase) * np.exp(-t * 40)
    return (out * 0.8).astype(np.float32)


def ding(dur: float = 0.6) -> np.ndarray:
    n = int(SR * dur)
    t = np.arange(n) / SR
    out = (np.sin(2 * np.pi * 1320 * t) + 0.5 * np.sin(2 * np.pi * 1980 * t)) * np.exp(-t * 7)
    return (out / 1.5 * 0.7).astype(np.float32)


def impact(dur: float = 0.9) -> np.ndarray:
    """Golpe grave para el gancho: sub-bombo + ruido de impacto."""
    n = int(SR * dur)
    t = np.arange(n) / SR
    sub = np.sin(2 * np.pi * (38 + 90 * np.exp(-t * 18)) * t) * np.exp(-t * 4.5)
    rng = np.random.default_rng(7)
    crack = rng.standard_normal(n) * np.exp(-t * 28) * 0.5
    out = sub + crack
    return (out / np.abs(out).max() * 0.95).astype(np.float32)


_CACHE: dict[str, np.ndarray] = {}


def get(name: str) -> np.ndarray:
    if name not in _CACHE:
        custom = SFX_DIR / f"{name}.wav"
        if custom.exists():
            _CACHE[name] = load_audio(custom)
        else:
            _CACHE[name] = {"whoosh": whoosh, "pop": pop, "ding": ding, "impact": impact, "riser": riser, "tapestop": tapestop}[name]()
    return _CACHE[name]


def riser(dur: float = 0.8) -> np.ndarray:
    """Subida de tensión: ruido y tono que suben antes de un golpe."""
    n = int(SR * dur)
    t = np.arange(n) / SR
    rng = np.random.default_rng(5)
    noise = rng.standard_normal(n)
    out = np.zeros(n)
    cutoff = np.linspace(0.01, 0.4, n) ** 2
    lp = 0.0
    for i in range(n):
        lp += cutoff[i] * (noise[i] - lp)
        out[i] = lp
    freq = 200 * 2 ** (np.linspace(0, 2, n))
    out = out / (np.abs(out).max() + 1e-9) + 0.4 * np.sin(2 * np.pi * np.cumsum(freq) / SR)
    out *= np.linspace(0, 1, n) ** 2
    return (out / (np.abs(out).max() + 1e-9) * 0.7).astype(np.float32)


def tapestop(dur: float = 0.45) -> np.ndarray:
    """Disco que se frena: tono grave que cae en picado."""
    n = int(SR * dur)
    t = np.arange(n) / SR
    freq = 220 * (1 - t / dur) ** 2 + 25
    ph = 2 * np.pi * np.cumsum(freq) / SR
    out = sum(np.sin(h * ph) / h for h in range(1, 6)) * (1 - t / dur) ** 0.5
    return (out / (np.abs(out).max() + 1e-9) * 0.7).astype(np.float32)
