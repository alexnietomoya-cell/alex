"""Motor de subtítulos estilo Hormozi: grupos de 2-4 palabras sincronizados por palabra."""
from __future__ import annotations

import re
import unicodedata
from dataclasses import dataclass, field
from pathlib import Path

from .tts.base import Word


def norm(s: str) -> str:
    s = unicodedata.normalize("NFD", s.lower())
    s = "".join(c for c in s if unicodedata.category(c) != "Mn")
    return re.sub(r"[^\w]", "", s)


@dataclass
class Chunk:
    words: list[Word]
    start: float
    end: float
    keywords: set[int] = field(default_factory=set)  # índices de palabras clave dentro del grupo


def estimate_words(text: str, duration: float) -> list[Word]:
    """Último recurso: reparte la duración en proporción al nº de letras."""
    toks = text.split()
    total = sum(len(t) + 2 for t in toks) or 1
    t, out = 0.0, []
    for tok in toks:
        d = duration * (len(tok) + 2) / total
        out.append(Word(tok, t, t + d * 0.92))
        t += d
    return out


def whisper_words(audio_path: Path) -> list[Word] | None:
    """Tiempos por palabra con faster-whisper, si está instalado (pip install faster-whisper)."""
    try:
        from faster_whisper import WhisperModel
    except ImportError:
        return None
    model = WhisperModel("small", device="auto", compute_type="int8")
    segments, _ = model.transcribe(str(audio_path), language="es", word_timestamps=True)
    return [Word(w.word.strip(), w.start, w.end) for seg in segments for w in (seg.words or [])]


def make_chunks(
    words: list[Word],
    keywords: list[str],
    max_words: int = 4,
    max_chars: int = 16,
    pause_break: float = 0.22,
) -> list[Chunk]:
    """Agrupa palabras en bloques cortos. Se corta en pausas (≈ signos de puntuación),
    al llegar a 4 palabras o si el bloque es demasiado ancho para la pantalla."""
    kw = {norm(k) for k in keywords}
    groups: list[list[Word]] = []
    cur: list[Word] = []
    for i, w in enumerate(words):
        if cur:
            gap = w.start - cur[-1].end
            chars = sum(len(x.text) + 1 for x in cur) + len(w.text)
            ends_sentence = cur[-1].text[-1:] in ".,;:?!"
            if (
                cur[-1].text[-1:] in ".?!"
                or len(cur) >= max_words
                or chars > max_chars
                or (len(cur) >= 2 and (gap > pause_break or ends_sentence))
                or gap > 0.6
            ):
                groups.append(cur)
                cur = []
        cur.append(w)
    if cur:
        groups.append(cur)
    # evita un bloque final de 1 palabra suelta si cabe en el anterior
    if len(groups) >= 2 and len(groups[-1]) == 1 and len(groups[-2]) < max_words:
        groups[-2].extend(groups.pop())

    chunks = []
    for gi, g in enumerate(groups):
        end = groups[gi + 1][0].start if gi + 1 < len(groups) else g[-1].end + 0.25
        end = min(end, g[-1].end + 0.6)  # no dejes un bloque colgado durante una pausa larga
        ks = {i for i, w in enumerate(g) if norm(w.text) in kw}
        chunks.append(Chunk(g, g[0].start, end, ks))
    return chunks
