from __future__ import annotations

from abc import ABC, abstractmethod
from dataclasses import dataclass, field
from pathlib import Path


@dataclass
class Word:
    text: str
    start: float  # segundos, relativos al inicio del clip de la escena
    end: float


@dataclass
class TTSResult:
    audio_path: Path
    words: list[Word] = field(default_factory=list)


class TTSProvider(ABC):
    """Interfaz común. Para añadir un proveedor nuevo implementa `synthesize`.

    Si el proveedor no da tiempos por palabra, deja `words` vacío: el pipeline
    los calcula después con faster-whisper (si está instalado) o por estimación.
    """

    name = "base"

    @abstractmethod
    def synthesize(self, text: str, emocion: str, out_path: Path) -> TTSResult: ...
