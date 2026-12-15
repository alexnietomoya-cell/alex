"""Utilidades de audio: decodificar con ffmpeg, medir duración exacta, mezclar."""
from __future__ import annotations

import subprocess
import wave
from pathlib import Path

import numpy as np

SR = 44100  # todo el pipeline trabaja en mono 44.1 kHz float32


def ffmpeg_exe() -> str:
    """FFmpeg del sistema si está en el PATH; si no, el que trae imageio-ffmpeg."""
    import shutil

    found = shutil.which("ffmpeg")
    if found:
        return found
    import imageio_ffmpeg

    return imageio_ffmpeg.get_ffmpeg_exe()


def load_audio(path: str | Path) -> np.ndarray:
    """Decodifica cualquier formato (mp3, wav...) a mono float32 a 44.1 kHz.

    La duración exacta de un clip es len(muestras) / SR: es la medida que usamos
    para sincronizar, no la que diga la cabecera del mp3 (que puede mentir con VBR).
    """
    cmd = [ffmpeg_exe(), "-v", "error", "-i", str(path), "-f", "f32le", "-ac", "1", "-ar", str(SR), "-"]
    raw = subprocess.run(cmd, check=True, capture_output=True).stdout
    return np.frombuffer(raw, dtype=np.float32).copy()


def save_wav(path: str | Path, samples: np.ndarray) -> None:
    pcm = (np.clip(samples, -1, 1) * 32767).astype(np.int16)
    with wave.open(str(path), "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes(pcm.tobytes())


def mix_at(track: np.ndarray, clip: np.ndarray, t: float, gain: float = 1.0) -> None:
    """Suma `clip` dentro de `track` empezando en el segundo `t` (in place)."""
    start = int(t * SR)
    if start >= len(track):
        return
    end = min(len(track), start + len(clip))
    track[start:end] += clip[: end - start] * gain


def envelope(samples: np.ndarray, fps: int, smooth: float = 0.5) -> np.ndarray:
    """Amplitud RMS por fotograma, normalizada 0..1. La usa la mascota para 'hablar'."""
    hop = SR // fps
    n = int(np.ceil(len(samples) / hop))
    padded = np.zeros(n * hop, dtype=np.float32)
    padded[: len(samples)] = samples
    rms = np.sqrt((padded.reshape(n, hop) ** 2).mean(axis=1))
    peak = np.percentile(rms, 95) + 1e-9
    env = np.clip(rms / peak, 0, 1)
    out = np.zeros_like(env)
    for i in range(n):  # suavizado exponencial simple
        out[i] = env[i] if i == 0 else smooth * out[i - 1] + (1 - smooth) * env[i]
    return out
