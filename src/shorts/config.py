"""Configuración central. Todo lo ajustable sin tocar código vive aquí o en .env."""
from __future__ import annotations

import os
from dataclasses import dataclass, field
from pathlib import Path

from dotenv import load_dotenv

ROOT = Path(__file__).resolve().parents[2]
load_dotenv(ROOT / ".env")

ASSETS = ROOT / "assets"
OUTPUT = ROOT / "output"


def _first_existing(*candidates: str) -> str | None:
    for c in candidates:
        if c and Path(c).expanduser().exists():
            return str(Path(c).expanduser())
    return None


def default_font() -> str:
    """Fuente gruesa sans-serif. Por defecto Inter Black (incluida, licencia OFL, tiene ℝ, →, ∈...)."""
    if (ASSETS / "fonts" / "Inter-Black.otf").exists():
        return str(ASSETS / "fonts" / "Inter-Black.otf")
    local = sorted((ASSETS / "fonts").glob("*.[ot]tf"))
    if local:
        return str(local[0])
    found = _first_existing(
        os.getenv("FONT_PATH", ""),
        "/usr/share/fonts/opentype/inter/Inter-Black.otf",
        "/usr/share/fonts/truetype/montserrat/Montserrat-Black.ttf",
        "/Library/Fonts/Arial Black.ttf",
        "/System/Library/Fonts/Supplemental/Arial Black.ttf",
        "C:/Windows/Fonts/ariblk.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
        "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf",
        "/System/Library/Fonts/Supplemental/Arial Bold.ttf",
        "C:/Windows/Fonts/arialbd.ttf",
    )
    if not found:
        raise FileNotFoundError(
            "No encuentro una fuente en negrita. Copia un .ttf/.otf a assets/fonts/ o define FONT_PATH en .env"
        )
    return found


@dataclass
class RenderConfig:
    width: int = 1080
    height: int = 1920
    fps: int = 30
    # Pausa entre escenas (s): da aire a la voz y deja sitio al whoosh.
    scene_gap: float = 0.5
    font_path: str = field(default_factory=default_font)
    # Colores estilo Hormozi
    color_text: tuple = (255, 255, 255)
    color_active: tuple = (255, 230, 0)  # amarillo: palabra que se está diciendo
    color_keyword: tuple = (57, 255, 20)  # verde neón: palabra clave
    subtitle_size: int = 96
    subtitle_y: float = 0.66  # posición vertical (fracción de la altura)
    sfx: bool = True
    sfx_volume: float = 0.35
    music: bool = True
    music_volume: float = 0.22  # música en silencios
    music_ducked: float = 0.08  # música mientras habla la voz
    music_style: str = "auto"  # auto (una distinta por short) | house | pop | trap | funk | synthwave | dnb | animada | lofi
    tension: bool = True  # parar la música + efectos en trampas y sorpresas
    lufs: float = -14.0  # sonoridad objetivo (TikTok/Reels/YouTube)
    bg_darken: float = 0.45  # 0 = sin oscurecer, 1 = negro
    bg_blur: float = 0.0  # radio de desenfoque para fondos foto (los vídeo usan bg_video_blur)
    bg_video_blur: float = 12.0
    bg_video_opacity: float = 0.55
    b3d_dir: str = ""  # carpeta con fotogramas Blender por escena (escena_NN/0000.png); vacío = vista 3D 2D
    b3d_fps: int = 15
    b3d_w: int = 828
    b3d_h: int = 640

    def scaled(self, factor: float) -> "RenderConfig":
        """Versión reducida para previsualizar rápido (--draft)."""
        c = RenderConfig(**{k: getattr(self, k) for k in self.__dataclass_fields__})
        c.width = int(self.width * factor) // 2 * 2
        c.height = int(self.height * factor) // 2 * 2
        c.subtitle_size = int(self.subtitle_size * factor)
        c.bg_video_blur = self.bg_video_blur * factor
        return c


TTS_PROVIDER = os.getenv("TTS_PROVIDER", "edge")
EDGE_VOICE = os.getenv("EDGE_VOICE", "es-ES-AlvaroNeural")
LLM_MODEL = os.getenv("LLM_MODEL", "claude-opus-5-5")
PEXELS_API_KEY = os.getenv("PEXELS_API_KEY", "")
