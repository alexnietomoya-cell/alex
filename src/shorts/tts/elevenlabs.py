"""ElevenLabs (de pago). Estructura preparada, NO probada en este MVP.

Usa el endpoint REST /with-timestamps, que devuelve el audio en base64 y tiempos
por carácter; aquí se agrupan en palabras. Comprueba el endpoint y el modelo en
la documentación de ElevenLabs antes de usarlo.
"""
from __future__ import annotations

import base64
import os
from pathlib import Path

import requests

from .base import TTSProvider, TTSResult, Word


class ElevenLabsTTS(TTSProvider):
    name = "elevenlabs"

    def __init__(self, voice: str | None = None, **_):
        self.api_key = os.getenv("ELEVENLABS_API_KEY", "")
        self.voice = voice or os.getenv("ELEVENLABS_VOICE_ID", "")
        self.model = os.getenv("ELEVENLABS_MODEL", "eleven_multilingual_v2")
        if not self.api_key or not self.voice:
            raise RuntimeError("Define ELEVENLABS_API_KEY y ELEVENLABS_VOICE_ID en .env")

    def synthesize(self, text: str, emocion: str, out_path: Path) -> TTSResult:
        url = f"https://api.elevenlabs.io/v1/text-to-speech/{self.voice}/with-timestamps"
        r = requests.post(
            url,
            headers={"xi-api-key": self.api_key},
            json={"text": text, "model_id": self.model},
            timeout=120,
        )
        r.raise_for_status()
        data = r.json()
        out_path = out_path.with_suffix(".mp3")
        out_path.write_bytes(base64.b64decode(data["audio_base64"]))
        al = data.get("alignment") or {}
        chars, starts, ends = al.get("characters", []), al.get("character_start_times_seconds", []), al.get("character_end_times_seconds", [])
        words, cur, ws = [], "", 0.0
        for c, s, e in zip(chars, starts, ends):
            if c.isspace():
                if cur:
                    words.append(Word(cur, ws, last_e))
                cur = ""
                continue
            if not cur:
                ws = s
            cur += c
            last_e = e
        if cur:
            words.append(Word(cur, ws, last_e))
        return TTSResult(out_path, words)
