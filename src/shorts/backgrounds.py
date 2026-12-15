"""Fondos por escena: foto de Pexels (gratis con API key), vídeo de fondo local o
fondo procedural (sin red). Todos se devuelven a 1.25x el tamaño final para poder
hacer Ken Burns (zoom + desplazamiento) sin bordes negros."""
from __future__ import annotations

import hashlib
import math
from pathlib import Path

import numpy as np
import requests
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter

from .config import PEXELS_API_KEY, RenderConfig

OVERSCAN = 1.25

# Paleta por emoción: (color arriba, color abajo, acento)
PALETTES = {
    "entusiasmo": ((255, 94, 58), (40, 10, 70), (255, 200, 0)),
    "divertido": ((0, 180, 170), (30, 20, 80), (255, 230, 0)),
    "sorpresa": ((120, 40, 255), (10, 10, 40), (0, 255, 200)),
    "curiosidad": ((20, 110, 255), (10, 15, 45), (120, 255, 120)),
    "calma": ((30, 90, 120), (8, 20, 30), (140, 220, 255)),
    "serio": ((180, 20, 40), (15, 5, 10), (255, 180, 0)),
}


def procedural(seed: str, emocion: str, w: int, h: int) -> Image.Image:
    """Degradado + rejilla tipo libreta de mates + manchas de luz desenfocadas."""
    top, bottom, accent = PALETTES.get(emocion, PALETTES["curiosidad"])
    rng = np.random.default_rng(int(hashlib.md5(seed.encode()).hexdigest()[:8], 16))
    y = np.linspace(0, 1, h)[:, None, None]
    grad = (np.array(top) * (1 - y) * 0.55 + np.array(bottom) * (0.45 + y * 0.55)).clip(0, 255)
    img = Image.fromarray(np.repeat(grad, w, axis=1).astype(np.uint8), "RGB")

    glow = Image.new("RGB", (w, h), (0, 0, 0))
    gd = ImageDraw.Draw(glow)
    for _ in range(5):
        r = int(rng.uniform(0.15, 0.35) * w)
        cx, cy = rng.uniform(0, w), rng.uniform(0, h)
        col = tuple(int(c * rng.uniform(0.4, 0.8)) for c in (accent if rng.random() < 0.5 else top))
        gd.ellipse([cx - r, cy - r, cx + r, cy + r], fill=col)
    glow = glow.filter(ImageFilter.GaussianBlur(w // 10))
    img = Image.fromarray(np.clip(np.asarray(img, np.int16) + np.asarray(glow, np.int16) // 2, 0, 255).astype(np.uint8))

    grid = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(grid)
    step = w // 14
    for x in range(0, w, step):
        d.line([(x, 0), (x, h)], fill=(255, 255, 255, 18), width=2)
    for yy in range(0, h, step):
        d.line([(0, yy), (w, yy)], fill=(255, 255, 255, 18), width=2)
    img = img.convert("RGBA")
    img.alpha_composite(grid)
    return img.convert("RGB")


def pexels_photo(query: str, cache_dir: Path) -> Image.Image | None:
    """Busca una foto vertical en Pexels. Devuelve None si no hay key o falla."""
    if not PEXELS_API_KEY:
        return None
    cache_dir.mkdir(parents=True, exist_ok=True)
    path = cache_dir / (hashlib.md5(query.encode()).hexdigest()[:12] + ".jpg")
    if not path.exists():
        try:
            r = requests.get(
                "https://api.pexels.com/v1/search",
                params={"query": query, "orientation": "portrait", "per_page": 1},
                headers={"Authorization": PEXELS_API_KEY},
                timeout=20,
            )
            r.raise_for_status()
            photos = r.json().get("photos", [])
            if not photos:
                return None
            img = requests.get(photos[0]["src"]["large2x"], timeout=60)
            img.raise_for_status()
            path.write_bytes(img.content)
        except requests.RequestException as e:
            print(f"[fondo] Pexels falló para '{query}': {e}. Uso fondo procedural.")
            return None
    return Image.open(path).convert("RGB")


def cover(img: Image.Image, w: int, h: int) -> Image.Image:
    """Escala y recorta para llenar w x h sin deformar."""
    s = max(w / img.width, h / img.height)
    img = img.resize((math.ceil(img.width * s), math.ceil(img.height * s)), Image.LANCZOS)
    x, y = (img.width - w) // 2, (img.height - h) // 2
    return img.crop((x, y, x + w, y + h))


def scene_background(scene, cfg: RenderConfig, mode: str, cache_dir: Path) -> Image.Image:
    W, H = int(cfg.width * OVERSCAN), int(cfg.height * OVERSCAN)
    img = None
    if mode == "pexels":
        img = pexels_photo(scene.prompt_visual, cache_dir)
        if img is not None:
            img = cover(img, W, H)
            if cfg.bg_blur:
                img = img.filter(ImageFilter.GaussianBlur(cfg.bg_blur))
            img = ImageEnhance.Brightness(img).enhance(1 - cfg.bg_darken)
    if img is None:
        img = procedural(f"{scene.id}-{scene.prompt_visual}", scene.emocion, W, H)
    return img


class KenBurns:
    """Zoom suave y desplazamiento. Alterna dirección por escena para que no canse."""

    def __init__(self, img: Image.Image, cfg: RenderConfig, idx: int):
        self.img, self.w, self.h = img, cfg.width, cfg.height
        self.zoom_in = idx % 2 == 0
        self.dx = (-1, 1, 0)[idx % 3]

    def frame(self, p: float) -> Image.Image:
        p = 0.5 - 0.5 * math.cos(math.pi * min(max(p, 0), 1))  # suavizado
        # zf = cuánto de la imagen sobredimensionada recortamos (1.0 = toda; OVERSCAN = tamaño final)
        zf = 1.04 + 0.16 * (p if self.zoom_in else 1 - p)
        cw, ch = self.img.width / zf, self.img.height / zf
        free_x, free_y = self.img.width - cw, self.img.height - ch
        x = free_x / 2 + self.dx * (p - 0.5) * free_x * 0.8
        y = free_y / 2 - (p - 0.5) * free_y * 0.4
        return self.img.resize((self.w, self.h), Image.BILINEAR, box=(x, y, x + cw, y + ch))


class VideoBackground:
    """Vídeo de fondo en bucle (p. ej. un clip propio de gameplay), desenfocado y oscurecido.
    Ojo con el copyright: usa material propio o con licencia."""

    def __init__(self, path: str, cfg: RenderConfig):
        from moviepy import VideoFileClip

        self.clip = VideoFileClip(path, audio=False)
        self.cfg = cfg

    def frame(self, t: float) -> Image.Image:
        f = Image.fromarray(self.clip.get_frame(t % self.clip.duration))
        f = cover(f, self.cfg.width, self.cfg.height)
        if self.cfg.bg_video_blur:
            f = f.filter(ImageFilter.GaussianBlur(self.cfg.bg_video_blur))
        return ImageEnhance.Brightness(f).enhance(self.cfg.bg_video_opacity)
