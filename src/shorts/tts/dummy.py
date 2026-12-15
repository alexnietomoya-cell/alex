"""TTS falso para probar el render sin red: genera un 'murmullo' con el ritmo de
las sílabas y tiempos por palabra estimados. NO es una voz; solo sirve para
comprobar que todo el pipeline visual funciona."""
from __future__ import annotations

from pathlib import Path

import numpy as np

from ..audio import SR, save_wav
from .base import TTSProvider, TTSResult, Word

SECONDS_PER_CHAR = 0.062  # ~ ritmo de un locutor rápido en español


class DummyTTS(TTSProvider):
    name = "dummy"

    def __init__(self, **_):
        pass

    def synthesize(self, text: str, emocion: str, out_path: Path) -> TTSResult:
        words, t = [], 0.05
        for raw in text.split():
            d = max(0.14, len(raw) * SECONDS_PER_CHAR)
            words.append(Word(raw, t, t + d))
            t += d + (0.28 if raw[-1] in ".?!" else 0.12 if raw[-1] in ",:;" else 0.03)
        n = int((t + 0.1) * SR)
        audio = np.zeros(n, dtype=np.float32)
        rng = np.random.default_rng(0)
        for w in words:  # una "sílaba" tonal por cada ~3 letras, para que la mascota se mueva
            k = max(1, len(w.text) // 3)
            seg = (w.end - w.start) / k
            for j in range(k):
                s = int((w.start + j * seg) * SR)
                m = int(seg * SR * 0.8)
                tt = np.arange(m) / SR
                f0 = 140 + rng.uniform(-15, 25)
                audio[s : s + m] += (0.18 * np.sin(2 * np.pi * f0 * tt) * np.sin(np.pi * tt / (seg * 0.8)))[: len(audio[s : s + m])]
        out_path = out_path.with_suffix(".wav")
        save_wav(out_path, audio)
        return TTSResult(out_path, words)
