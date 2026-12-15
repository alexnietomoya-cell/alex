"""Voz ya generada en otra máquina con tools/tts_only.py (mp3 + tiempos por palabra).

Busca en VOZ_DIR (por defecto ./voz) el clip cuyo texto coincide exactamente con
el de la escena, así no importa el nombre de la carpeta.
"""
from __future__ import annotations

import json
import os
import shutil
from pathlib import Path

from .base import TTSProvider, TTSResult, Word


class PregrabadaTTS(TTSProvider):
    name = "pregrabada"

    def __init__(self, voz_dir: str | None = None, **_):
        root = Path(voz_dir or os.environ.get("VOZ_DIR", "voz"))
        self.index = {}
        for meta in root.rglob("escena_*.json"):
            d = json.loads(meta.read_text(encoding="utf-8"))
            self.index[" ".join(d["text"].split())] = (meta.with_suffix(".mp3"), d["words"])
        if not self.index:
            raise FileNotFoundError(f"No hay voz pregrabada en {root.resolve()}")

    def synthesize(self, text: str, emocion: str, out_path: Path) -> TTSResult:
        key = " ".join(text.split())
        if key not in self.index:
            raise KeyError(f"Falta la voz de: {text[:60]}… (genera con tools/tts_only.py)")
        mp3, words = self.index[key]
        dst = out_path.with_suffix(".mp3")
        shutil.copyfile(mp3, dst)
        return TTSResult(dst, [Word(w, s, e) for w, s, e in words])
