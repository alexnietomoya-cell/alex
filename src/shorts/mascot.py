"""Mascota: el castor "Armado de Ingenio".

Dos modos, misma interfaz (`frame(t, emocion, amp) -> (RGBA, (x, y))`):

- Sprites3D: secuencias PNG con transparencia pre-renderizadas desde el modelo 3D
  (assets/mascot/3d/<clip>/0001.png ...). Clips esperados: idle, talk; opcionales:
  surprise, point, wave. Se renderizan UNA vez en Blender y se reutilizan en todos los vídeos.
- Puppet2D (reserva): recortes de la hoja de personaje. Cambia la cabeza según la
  emoción, abre la boca alternando neutral/sonrisa con la amplitud de la voz,
  rebota y se balancea.
"""
from __future__ import annotations

import math
from pathlib import Path

from PIL import Image

from .config import ASSETS, RenderConfig

MASCOT_DIR = ASSETS / "mascot"

# emoción -> (cabeza boca cerrada, cabeza boca abierta)
HEADS = {
    "entusiasmo": ("neutral", "smiling"),
    "divertido": ("smiling", "smiling"),
    "curiosidad": ("neutral", "smiling"),
    "calma": ("neutral", "smiling"),
    "serio": ("focused", "focused"),
    "sorpresa": ("surprised", "surprised"),
}


def _ease_out_back(x: float) -> float:
    c1, c3 = 1.70158, 2.70158
    return 1 + c3 * (x - 1) ** 3 + c1 * (x - 1) ** 2


class Puppet2D:
    def __init__(self, cfg: RenderConfig, height_frac: float = 0.30):
        self.cfg = cfg
        body = Image.open(MASCOT_DIR / "body_front.png").convert("RGBA")
        self.scale = cfg.height * height_frac / body.height
        self.body = body.resize((round(body.width * self.scale), round(body.height * self.scale)), Image.LANCZOS)
        head_scale = 0.64 * self.scale  # medido sobre la hoja: la cabeza de primer plano a escala del cuerpo
        self.heads = {}
        for name in ("neutral", "smiling", "focused", "surprised"):
            h = Image.open(MASCOT_DIR / f"head_{name}.png").convert("RGBA")
            self.heads[name] = h.resize((round(h.width * head_scale), round(h.height * head_scale)), Image.LANCZOS)
        self.head_cx = 96 * self.scale  # centro de la cabeza en coordenadas del cuerpo
        self._open = False
        self._hold = 0
        self._cache: dict = {}

    def _compose(self, head: str) -> Image.Image:
        if head not in self._cache:
            c = self.body.copy()
            h = self.heads[head]
            c.alpha_composite(h, (round(self.head_cx - h.width / 2), 0))
            self._cache[head] = c
        return self._cache[head]

    def frame(self, t: float, emocion: str, amp: float):
        closed, opened = HEADS.get(emocion, HEADS["curiosidad"])
        # boca con histéresis: evita parpadeo de un fotograma
        if self._hold > 0:
            self._hold -= 1
        else:
            want = amp > (0.30 if not self._open else 0.18)
            if want != self._open:
                self._open, self._hold = want, 2
        img = self._compose(opened if self._open else closed)

        # rebote: respiración + golpe de voz; balanceo suave
        bob = math.sin(t * 2.2) * 6 * self.scale / 2 + amp * 14 * self.scale / 2
        angle = math.sin(t * 1.3) * 1.5 + (amp - 0.3) * 2.0
        sy = 1 + 0.025 * amp
        w, h = img.size
        img = img.resize((w, round(h * sy)), Image.BILINEAR).rotate(angle, resample=Image.BICUBIC, expand=True)

        # entrada deslizando desde la izquierda en el primer medio segundo
        enter = _ease_out_back(min(1.0, t / 0.55))
        x = round(-0.04 * self.cfg.width - (1 - enter) * w)
        y = round(self.cfg.height - img.height + 0.02 * self.cfg.height - bob)
        return img, (x, y)


class Sprites3D:
    """Reproduce secuencias pre-renderizadas del modelo 3D."""

    def __init__(self, cfg: RenderConfig, root: Path, height_frac: float = 0.34):
        self.cfg = cfg
        self.clips: dict[str, list[Path]] = {
            d.name: sorted(d.glob("*.png")) for d in sorted(root.iterdir()) if d.is_dir() and any(d.glob("*.png"))
        }
        if "idle" not in self.clips:
            raise FileNotFoundError(f"Falta la secuencia 'idle' en {root}")
        first = Image.open(self.clips["idle"][0])
        self.scale = cfg.height * height_frac / first.height
        self.src_fps = 30
        self._cache: dict[Path, Image.Image] = {}
        self._talk = False

    def _load(self, p: Path) -> Image.Image:
        if p not in self._cache:
            im = Image.open(p).convert("RGBA")
            self._cache[p] = im.resize((round(im.width * self.scale), round(im.height * self.scale)), Image.LANCZOS)
        return self._cache[p]

    def frame(self, t: float, emocion: str, amp: float):
        self._talk = amp > (0.25 if not self._talk else 0.12)
        name = "talk" if self._talk and "talk" in self.clips else "idle"
        if emocion == "sorpresa" and "surprise" in self.clips:
            name = "surprise"
        seq = self.clips[name]
        img = self._load(seq[int(t * self.src_fps) % len(seq)])
        enter = _ease_out_back(min(1.0, t / 0.55))
        x = round(-0.02 * self.cfg.width - (1 - enter) * img.width)
        y = round(self.cfg.height - img.height + 0.02 * self.cfg.height)
        return img, (x, y)


def load_mascot(cfg: RenderConfig, mode: str = "auto"):
    if mode == "none":
        return None
    root3d = MASCOT_DIR / "3d"
    if mode in ("auto", "3d") and root3d.exists() and any(root3d.glob("idle/*.png")):
        print("[mascota] Uso las secuencias 3D")
        return Sprites3D(cfg, root3d)
    if mode == "3d":
        print("[mascota] No hay secuencias 3D en assets/mascot/3d/: uso la titella 2D")
    if (MASCOT_DIR / "body_front.png").exists():
        return Puppet2D(cfg)
    return None
