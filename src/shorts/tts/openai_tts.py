"""OpenAI TTS (de pago). Estructura preparada, NO probada en este MVP.

OpenAI TTS no devuelve tiempos por palabra: se dejan vacíos y el pipeline los
saca con faster-whisper (pip install faster-whisper) o por estimación.
Revisa modelo y voces en la documentación oficial antes de usarlo.
"""
from __future__ import annotations

import os
from pathlib import Path

from .base import TTSProvider, TTSResult


class OpenAITTS(TTSProvider):
    name = "openai"

    def __init__(self, voice: str | None = None, model: str | None = None, **_):
        self.voice = voice or os.getenv("OPENAI_TTS_VOICE", "alloy")
        self.model = model or os.getenv("OPENAI_TTS_MODEL", "gpt-4o-mini-tts")

    def synthesize(self, text: str, emocion: str, out_path: Path) -> TTSResult:
        try:
            from openai import OpenAI  # pip install openai
        except ImportError as e:
            raise RuntimeError("Instala el SDK: pip install openai") from e
        client = OpenAI()
        out_path = out_path.with_suffix(".mp3")
        with client.audio.speech.with_streaming_response.create(
            model=self.model,
            voice=self.voice,
            input=text,
            instructions=f"Habla en español de España, tono cercano de profe joven. Emoción: {emocion}.",
        ) as resp:
            resp.stream_to_file(out_path)
        return TTSResult(out_path, [])
