"""Recorta la mascota de la hoja de personaje y quita el fondo gris claro.

Uso: python tools/extract_mascot.py [ruta_hoja.png]
Genera assets/mascot/*.png con transparencia.

Limitación: la hoja es 1344x756, así que cada cabeza mide ~150 px. Sirve para un
MVP, pero se verá blanda a 1080x1920. Lo ideal es exportar cada pose/expresión
en PNG transparente a >=1000 px y ponerlos en assets/mascot/ con estos mismos nombres.
"""
import sys
from collections import deque
from pathlib import Path

import numpy as np
from PIL import Image, ImageFilter

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "assets" / "mascot"

# (nombre, caja x0, y0, x1, y1) en coordenadas de la hoja original 1344x756
CROPS = {
    "body_front": (45, 135, 250, 458),
    "head_neutral": (48, 548, 205, 700),
    "head_smiling": (218, 548, 375, 700),
    "head_focused": (388, 548, 545, 700),
    "head_surprised": (558, 548, 715, 700),
    "head_closeup": (770, 535, 1000, 738),
}


def remove_bg(img: Image.Image, tol: float = 20.0, holes_below: float | None = None) -> Image.Image:
    """Flood-fill desde los bordes: quita solo el fondo claro conectado al borde,
    así no se come la camiseta blanca del interior."""
    rgb = np.asarray(img.convert("RGB")).astype(np.int16)
    h, w, _ = rgb.shape
    # color de fondo = mediana de los bordes
    border = np.concatenate([rgb[0], rgb[-1], rgb[:, 0], rgb[:, -1]])
    bg = np.median(border, axis=0)
    dist = np.sqrt(((rgb - bg) ** 2).sum(axis=2))
    # además de parecerse al fondo, debe ser poco saturado y claro
    sat = rgb.max(axis=2) - rgb.min(axis=2)
    # las líneas guía grises de la hoja también son "fondo" (si no, cortan el relleno)
    candidate = (dist < tol) | ((rgb.min(axis=2) > 185) & (sat < 12) & (dist < tol * 2.6))
    mask = np.zeros((h, w), bool)
    q = deque()
    for x in range(w):
        for y in (0, h - 1):
            if candidate[y, x] and not mask[y, x]:
                mask[y, x] = True; q.append((y, x))
    for y in range(h):
        for x in (0, w - 1):
            if candidate[y, x] and not mask[y, x]:
                mask[y, x] = True; q.append((y, x))
    while q:
        y, x = q.popleft()
        for dy, dx in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            ny, nx = y + dy, x + dx
            if 0 <= ny < h and 0 <= nx < w and candidate[ny, nx] and not mask[ny, nx]:
                mask[ny, nx] = True; q.append((ny, nx))
    if holes_below is not None:
        # huecos cerrados (entre brazos y cuerpo, entre piernas) que no tocan el borde:
        # se quitan solo por debajo de cierta altura para no borrar la camiseta blanca.
        y0 = int(h * holes_below)
        seen = mask.copy()
        for sy in range(y0, h):
            for sx in range(w):
                if candidate[sy, sx] and not seen[sy, sx]:
                    comp = [(sy, sx)]; seen[sy, sx] = True; i = 0
                    while i < len(comp):
                        y, x = comp[i]; i += 1
                        for dy, dx in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                            ny, nx = y + dy, x + dx
                            if 0 <= ny < h and 0 <= nx < w and candidate[ny, nx] and not seen[ny, nx]:
                                seen[ny, nx] = True; comp.append((ny, nx))
                    if len(comp) > 25 and min(c[0] for c in comp) >= y0 - 5:
                        for y, x in comp:
                            mask[y, x] = True
    alpha = Image.fromarray(((~mask) * 255).astype(np.uint8))
    # erosiona 1 px el borde (halo gris) y suaviza
    alpha = alpha.filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(0.8))
    out = img.convert("RGBA")
    out.putalpha(alpha)
    return out.crop(out.getbbox())


def main(sheet: str):
    OUT.mkdir(parents=True, exist_ok=True)
    src = Image.open(sheet).convert("RGB")
    for name, box in CROPS.items():
        piece = remove_bg(src.crop(box), holes_below=0.45 if name.startswith("body") else None)
        piece.save(OUT / f"{name}.png")
        print(f"{name}: {piece.size}")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else str(ROOT / "assets/mascot/source/character_sheet.png"))
