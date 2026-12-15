"""edge-tts: gratis, sin API key, voces neurales de Microsoft y tiempos por palabra.

Ojo: usa un servicio no oficial de Microsoft (el de "Leer en voz alta" de Edge).
Puede cambiar o bloquearse sin aviso; por eso el proveedor es intercambiable.
"""
from __future__ import annotations

import asyncio
from pathlib import Path

import edge_tts

from .base import TTSProvider, TTSResult, Word

# Las voces es-ES de edge-tts no aceptan estilos SSML (cheerful, etc.), así que
# la "emoción" se aproxima con velocidad y tono.
PROSODY = {
    "entusiasmo": ("+6%", "+4Hz"),
    "divertido": ("+5%", "+3Hz"),
    "sorpresa": ("+3%", "+6Hz"),
    "curiosidad": ("+2%", "+2Hz"),
    "calma": ("-3%", "-2Hz"),
    "serio": ("-4%", "-4Hz"),
}


class EdgeTTS(TTSProvider):
    name = "edge"

    def __init__(self, voice: str = "es-ES-AlvaroNeural", **_):
        self.voice = voice

    async def _run(self, text: str, emocion: str, out_path: Path) -> list[Word]:
        rate, pitch = PROSODY.get(emocion, ("+2%", "+0Hz"))
        comm = edge_tts.Communicate(text, self.voice, rate=rate, pitch=pitch, boundary="WordBoundary")
        words: list[Word] = []
        with open(out_path, "wb") as f:
            async for chunk in comm.stream():
                if chunk["type"] == "audio":
                    f.write(chunk["data"])
                elif chunk["type"] == "WordBoundary":
                    start = chunk["offset"] / 1e7  # ticks de 100 ns -> segundos
                    words.append(Word(chunk["text"], start, start + chunk["duration"] / 1e7))
        return words

    def synthesize(self, text: str, emocion: str, out_path: Path) -> TTSResult:
        out_path = out_path.with_suffix(".mp3")
        words = asyncio.run(self._run(text, emocion, out_path))
        return TTSResult(out_path, words)
