"""Capas gráficas: titulares, subtítulos Hormozi, tarjetas y diagramas de vectores.
Todo se dibuja con Pillow en RGBA y se cachea, para que cada fotograma solo componga."""
from __future__ import annotations

import re

import math
from functools import lru_cache
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageFont

from .config import RenderConfig

COLORS = {
    "blanco": (255, 255, 255),
    "amarillo": (255, 230, 0),
    "verde": (57, 255, 20),
    "rojo": (255, 70, 70),
    "azul": (80, 180, 255),
    "gris": (170, 170, 185),
}


@lru_cache(maxsize=64)
def font(path: str, size: int) -> ImageFont.FreeTypeFont:
    return ImageFont.truetype(path, size)


# Símbolos que Inter no tiene: se dibujan con DejaVu Sans Bold (incluida en assets/fonts).
MATH_CHARS = set("ℝℕℤℚℂ∈∉∩∪⊂⊆⊄∀∃∄∑∏∫√∞≈≡⊥∥⟨⟩✓✗✔✘⊕")
FALLBACK = str(Path(__file__).resolve().parents[2] / "assets" / "fonts" / "DejaVuSans-Bold.ttf")


def _runs(text: str):
    run, fb = "", None
    for ch in text:
        f = ch in MATH_CHARS
        if fb is None or f == fb:
            run += ch
        else:
            yield run, fb
            run = ch
        fb = f
    if run:
        yield run, bool(fb)


def text_len(text: str, fnt) -> float:
    return sum(font(FALLBACK, fnt.size).getlength(r) if fb else fnt.getlength(r) for r, fb in _runs(text))


def draw_text(d: ImageDraw.ImageDraw, xy, text: str, fnt, **kw) -> None:
    """Como d.text, pero con fuente de respaldo para símbolos matemáticos."""
    x, y = xy
    for r, fb in _runs(text):
        f = font(FALLBACK, fnt.size) if fb else fnt
        d.text((x, y), r, font=f, **kw)
        x += f.getlength(r)


def ease_out_back(x: float) -> float:
    x = min(max(x, 0.0), 1.0)
    c1, c3 = 1.70158, 2.70158
    return 1 + c3 * (x - 1) ** 3 + c1 * (x - 1) ** 2


def ease_out(x: float) -> float:
    x = min(max(x, 0.0), 1.0)
    return 1 - (1 - x) ** 3


def with_shadow(layer: Image.Image, offset: int = 8, blur: int = 10, alpha: int = 150) -> Image.Image:
    pad = offset + blur * 2
    out = Image.new("RGBA", (layer.width + pad * 2, layer.height + pad * 2), (0, 0, 0, 0))
    sh = Image.new("RGBA", layer.size, (0, 0, 0, 0))
    sh.putalpha(layer.getchannel("A").point(lambda a: a * alpha // 255))
    out.alpha_composite(sh, (pad + offset, pad + offset))
    out = out.filter(ImageFilter.GaussianBlur(blur))
    out.alpha_composite(layer, (pad, pad))
    return out


def wrap(text: str, fnt, max_w: int) -> list[str]:
    words, lines, cur = text.split(), [], ""
    for w in words:
        test = (cur + " " + w).strip()
        if fnt.getlength(test) <= max_w or not cur:
            cur = test
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


_MATHY = re.compile(r"[\[\]()=+\-*/^_∈∩∪⊂⊆ℝℂℕℤ⁰¹²³⁴⁵⁶⁷⁸⁹₀₁₂₃₄₅₆₇₈₉λ·|]|\d")


def smart_upper(text: str) -> str:
    """Mayúsculas para impacto, pero sin romper la notación: ℝ₂[x], v₁, A^-1, dim(V)…"""
    out = []
    for tok in re.split(r"(\s+)", text):
        out.append(tok if (_MATHY.search(tok) or len(tok) == 1) else tok.upper())
    return "".join(out)



def headline(text: str, cfg: RenderConfig, accent=(255, 230, 0), big: bool = False) -> Image.Image:
    """Texto clave de la escena (texto_pantalla) dentro de una píldora de color."""
    s = cfg.width / 1080
    fs = 100 if big else 78
    fnt = font(cfg.font_path, int(fs * s))
    lines = wrap(smart_upper(text), fnt, int(cfg.width * 0.84))
    lh = int(fs * 1.18 * s)
    tw = int(max(text_len(l, fnt) for l in lines))
    padx, pady = int(40 * s), int(26 * s)
    img = Image.new("RGBA", (tw + padx * 2, lh * len(lines) + pady * 2), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    d.rounded_rectangle([0, 0, img.width - 1, img.height - 1], radius=int(34 * s), fill=accent + (255,))
    for i, l in enumerate(lines):
        x = (img.width - text_len(l, fnt)) / 2
        draw_text(d, (x, pady + i * lh - int(4 * s)), l, fnt, fill=(15, 15, 20))
    return with_shadow(img, int(8 * s), int(8 * s))


def subtitle(words: list[str], active: int, keywords: set[int], cfg: RenderConfig, pop: float = 1.0) -> Image.Image:
    """Bloque de 2-4 palabras. Palabra activa en amarillo y más grande; clave en verde."""
    size = cfg.subtitle_size
    fnt = font(cfg.font_path, size)
    big = font(cfg.font_path, int(size * 1.12))
    stroke = max(4, size // 11)
    space = fnt.getlength(" ")
    words = [smart_upper(w).rstrip(".,;:") or smart_upper(w) for w in words]
    fonts = [big if i == active else fnt for i in range(len(words))]
    widths = [f.getlength(w) for f, w in zip(fonts, words)]
    # 2 líneas si no cabe
    max_w = cfg.width * 0.86
    lines, cur, cw = [], [], 0.0
    for i, w in enumerate(widths):
        if cur and cw + space + w > max_w:
            lines.append(cur)
            cur, cw = [], 0.0
        cur.append(i)
        cw += (space if len(cur) > 1 else 0) + w
    lines.append(cur)
    lh = int(size * 1.22)
    W = int(max_w + stroke * 4)
    H = lh * len(lines) + stroke * 4
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    for li, idxs in enumerate(lines):
        total = sum(widths[i] for i in idxs) + space * (len(idxs) - 1)
        x = (W - total) / 2
        for i in idxs:
            col = cfg.color_active if i == active else cfg.color_keyword if i in keywords else cfg.color_text
            yoff = -int(size * 0.06) if i == active else 0
            d.text(
                (x, stroke * 2 + li * lh + yoff), words[i], font=fonts[i], fill=col,
                stroke_width=stroke, stroke_fill=(0, 0, 0),
            )
            x += widths[i] + space
    img = with_shadow(img, int(size * 0.07), int(size * 0.06), 170)
    if pop != 1.0:
        img = img.resize((max(1, int(img.width * pop)), max(1, int(img.height * pop))), Image.BILINEAR)
    return img


def card(title: str, points: list[str], visible: int, cfg: RenderConfig) -> Image.Image:
    """Tarjeta tipo esquema: título en amarillo y puntos que aparecen uno a uno."""
    s = cfg.width / 1080
    tf = font(cfg.font_path, int(60 * s))
    pf = font(cfg.font_path, int(64 * s))
    w = int(cfg.width * 0.84)
    pad = int(44 * s)
    lh = int(92 * s)
    h = pad * 2 + int(76 * s) + lh * max(1, len(points))
    img = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    d.rounded_rectangle([0, 0, w - 1, h - 1], radius=int(40 * s), fill=(12, 12, 22, 215), outline=(255, 230, 0, 255), width=max(3, int(6 * s)))
    d.text((pad, pad - int(6 * s)), smart_upper(title), font=tf, fill=(255, 230, 0))
    for i, p in enumerate(points[:visible]):
        y = pad + int(84 * s) + i * lh
        fnt = pf
        while text_len(p, fnt) > w - pad * 2 and fnt.size > 30:
            fnt = font(cfg.font_path, fnt.size - 4)
        draw_text(d, (pad, y), p, fnt, fill=(255, 255, 255))
    return with_shadow(img, int(10 * s), int(12 * s))


def formula_strip(text: str, cfg: RenderConfig) -> Image.Image:
    s = cfg.width / 1080
    fnt = font(cfg.font_path, int(66 * s))
    w = int(text_len(text, fnt)) + int(60 * s)
    img = Image.new("RGBA", (w, int(110 * s)), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    d.rounded_rectangle([0, 0, w - 1, img.height - 1], radius=int(30 * s), fill=(12, 12, 22, 220))
    draw_text(d, (int(30 * s), int(14 * s)), text, fnt, fill=(255, 255, 255))
    return with_shadow(img, int(6 * s), int(8 * s))


class VectorDiagram:
    """Plano cartesiano con vectores que 'crecen' uno detrás de otro."""

    def __init__(self, diagrama, cfg: RenderConfig, panel_w: int, panel_h: int):
        self.cfg = cfg
        self.vs = diagrama.vectores
        self.W, self.H = panel_w, panel_h
        # origen de cada vector (punta con cola si `desde`)
        tips: dict[str, tuple[float, float]] = {}
        self.segments = []
        for v in self.vs:
            ox, oy = tips.get(v.desde, (0.0, 0.0)) if v.desde else (0.0, 0.0)
            tips[v.nombre] = (ox + v.x, oy + v.y)
            self.segments.append(((ox, oy), (ox + v.x, oy + v.y), v))
        xs = [0.0] + [p for seg in self.segments for p in (seg[0][0], seg[1][0])]
        ys = [0.0] + [p for seg in self.segments for p in (seg[0][1], seg[1][1])]
        minx, maxx, miny, maxy = min(xs) - 0.6, max(xs) + 0.9, min(ys) - 0.6, max(ys) + 0.7
        pad = 60 * cfg.width / 1080
        self.unit = min((self.W - 2 * pad) / (maxx - minx), (self.H - 2 * pad) / (maxy - miny))
        self.ox = pad + (-minx) * self.unit + ((self.W - 2 * pad) - (maxx - minx) * self.unit) / 2
        self.oy = self.H - pad - (-miny) * self.unit - ((self.H - 2 * pad) - (maxy - miny) * self.unit) / 2
        self.base = self._base()

    def to_px(self, x: float, y: float):
        return self.ox + x * self.unit, self.oy - y * self.unit

    def _base(self) -> Image.Image:
        s = self.cfg.width / 1080
        img = Image.new("RGBA", (self.W, self.H), (0, 0, 0, 0))
        d = ImageDraw.Draw(img)
        d.rounded_rectangle([0, 0, self.W - 1, self.H - 1], radius=int(40 * s), fill=(10, 10, 20, 200))
        # rejilla cada unidad
        x0, y0 = self.to_px(0, 0)
        k = -20
        while k <= 20:
            gx = x0 + k * self.unit
            gy = y0 - k * self.unit
            if 0 < gx < self.W:
                d.line([(gx, 10), (gx, self.H - 10)], fill=(255, 255, 255, 28), width=max(1, int(2 * s)))
            if 0 < gy < self.H:
                d.line([(10, gy), (self.W - 10, gy)], fill=(255, 255, 255, 28), width=max(1, int(2 * s)))
            k += 1
        d.line([(10, y0), (self.W - 10, y0)], fill=(255, 255, 255, 110), width=max(2, int(4 * s)))
        d.line([(x0, 10), (x0, self.H - 10)], fill=(255, 255, 255, 110), width=max(2, int(4 * s)))
        return img

    def _arrow(self, d: ImageDraw.ImageDraw, p0, p1, col, width, dashed: bool):
        (x0, y0), (x1, y1) = p0, p1
        L = math.hypot(x1 - x0, y1 - y0)
        if L < 2:
            return
        ux, uy = (x1 - x0) / L, (y1 - y0) / L
        head = min(L * 0.45, width * 3.2)
        bx, by = x1 - ux * head, y1 - uy * head
        if dashed:
            seg, gap, pos = width * 2.2, width * 1.6, 0.0
            while pos < L - head:
                e = min(pos + seg, L - head)
                d.line([(x0 + ux * pos, y0 + uy * pos), (x0 + ux * e, y0 + uy * e)], fill=col, width=width)
                pos = e + gap
        else:
            d.line([(x0, y0), (bx, by)], fill=col, width=width)
        px, py = -uy, ux
        d.polygon([(x1, y1), (bx + px * head * 0.55, by + py * head * 0.55), (bx - px * head * 0.55, by - py * head * 0.55)], fill=col)

    def render(self, progress: list[float]) -> Image.Image:
        """progress[i] en 0..1 = cuánto se ha dibujado el vector i."""
        s = self.cfg.width / 1080
        img = self.base.copy()
        d = ImageDraw.Draw(img)
        lf = font(self.cfg.font_path, int(54 * s))
        width = max(4, int(11 * s))
        for (a, b, v), p in zip(self.segments, progress):
            if p <= 0:
                continue
            p = ease_out(p)
            col = COLORS.get(v.color, (255, 255, 255)) + (255,)
            P0 = self.to_px(*a)
            P1 = self.to_px(a[0] + (b[0] - a[0]) * p, a[1] + (b[1] - a[1]) * p)
            self._arrow(d, P0, P1, col, width, v.discontinuo)
            if p > 0.85:
                label = v.nombre.strip()
                lw, lh = text_len(label, lf), lf.size
                # etiqueta al 60% del vector, desplazada hacia su normal (debajo/derecha)
                (ax, ay), (bx, by) = P0, self.to_px(*b)
                L = max(1e-6, math.hypot(bx - ax, by - ay))
                nx, ny = -(by - ay) / L, (bx - ax) / L
                if ny < -0.2 or (abs(ny) <= 0.2 and nx < 0):
                    nx, ny = -nx, -ny
                cx = ax + (bx - ax) * 0.6 + nx * 46 * s
                cy = ay + (by - ay) * 0.6 + ny * 46 * s
                # la esquina más cercana de la etiqueta toca el punto: nunca tapa la flecha
                lx = cx if nx >= -0.1 else cx - lw
                ly = cy - lh * 0.2 if ny > 0.3 else cy - lh / 2
                lx = min(max(lx, 12 * s), self.W - lw - 12 * s)
                ly = min(max(ly, 8 * s), self.H - lh - 12 * s)
                draw_text(d, (lx, ly), label, lf, fill=col, stroke_width=max(2, int(5 * s)), stroke_fill=(0, 0, 0))
        return img


def popup(g, cfg: RenderConfig) -> Image.Image:
    """Gráfico corto (fórmula, ✓/✗, texto, matriz o vectores) para mostrar unos segundos."""
    s = cfg.width / 1080
    if g.tipo in ("check", "cruz"):
        ok = g.tipo == "check"
        col = (57, 230, 90) if ok else (255, 70, 70)
        r = int(78 * s)
        tf = font(cfg.font_path, int(70 * s))
        txt = smart_upper(g.texto or "")
        tw = int(text_len(txt, tf)) if txt else 0
        w = r * 2 + (tw + int(50 * s) if txt else 0) + int(40 * s)
        img = Image.new("RGBA", (w, r * 2 + int(40 * s)), (0, 0, 0, 0))
        d = ImageDraw.Draw(img)
        d.rounded_rectangle([0, 0, w - 1, img.height - 1], radius=int(40 * s), fill=(12, 12, 22, 225))
        cx, cy = int(20 * s) + r, img.height // 2
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=col)
        lw = max(6, int(16 * s))
        if ok:
            d.line([(cx - r * 0.45, cy), (cx - r * 0.1, cy + r * 0.38), (cx + r * 0.5, cy - r * 0.4)], fill=(255, 255, 255), width=lw, joint="curve")
        else:
            d.line([(cx - r * 0.4, cy - r * 0.4), (cx + r * 0.4, cy + r * 0.4)], fill=(255, 255, 255), width=lw)
            d.line([(cx - r * 0.4, cy + r * 0.4), (cx + r * 0.4, cy - r * 0.4)], fill=(255, 255, 255), width=lw)
        if txt:
            draw_text(d, (cx + r + int(30 * s), cy - tf.size * 0.62), txt, tf, fill=(255, 255, 255))
        return with_shadow(img, int(8 * s), int(10 * s))
    if g.tipo == "texto":
        tf = font(cfg.font_path, int(120 * s))
        txt = smart_upper(g.texto or "")
        lines = wrap(txt, tf, int(cfg.width * 0.86))
        lh = int(tf.size * 1.1)
        w = int(max(text_len(l, tf) for l in lines)) + int(40 * s)
        img = Image.new("RGBA", (w, lh * len(lines) + int(30 * s)), (0, 0, 0, 0))
        d = ImageDraw.Draw(img)
        for i, l in enumerate(lines):
            x = (w - text_len(l, tf)) / 2
            draw_text(d, (x, int(10 * s) + i * lh), l, tf, fill=(255, 230, 0), stroke_width=max(4, int(12 * s)), stroke_fill=(0, 0, 0))
        return with_shadow(img, int(8 * s), int(10 * s))
    if g.tipo == "matriz" and g.filas:
        cf = font(cfg.font_path, int(66 * s))
        rows = g.filas
        ncol = max(len(r) for r in rows)
        colw = [max(text_len(r[j], cf) if j < len(r) else 0 for r in rows) for j in range(ncol)]
        gap, lh = int(44 * s), int(88 * s)
        title = g.texto or ""
        tf = font(cfg.font_path, int(56 * s))
        th = int(76 * s) if title else 0
        mw = int(sum(colw) + gap * (ncol - 1))
        bw = int(30 * s)
        w = mw + bw * 2 + int(80 * s) + (int(text_len(title, tf)) + int(30 * s) if title else 0)
        h = lh * len(rows) + int(60 * s)
        img = Image.new("RGBA", (max(w, 10), h), (0, 0, 0, 0))
        d = ImageDraw.Draw(img)
        d.rounded_rectangle([0, 0, img.width - 1, h - 1], radius=int(36 * s), fill=(12, 12, 22, 225), outline=(0, 230, 255, 255), width=max(3, int(5 * s)))
        x0 = int(30 * s)
        if title:
            draw_text(d, (x0, h / 2 - tf.size * 0.6), title, tf, fill=(0, 230, 255))
            x0 += int(text_len(title, tf)) + int(30 * s)
        top, bot = int(26 * s), h - int(26 * s)
        lw = max(3, int(7 * s))
        for bx, sgn in ((x0, 1), (x0 + bw * 2 + mw, -1)):  # corchetes
            d.line([(bx + sgn * bw * 0.6, top), (bx, top), (bx, bot), (bx + sgn * bw * 0.6, bot)], fill=(255, 255, 255), width=lw)
        y = int(30 * s)
        for r in rows:
            x = x0 + bw
            for j in range(ncol):
                cell = r[j] if j < len(r) else ""
                draw_text(d, (x + (colw[j] - text_len(cell, cf)) / 2, y), cell, cf, fill=(255, 255, 255))
                x += colw[j] + gap
            y += lh
        return with_shadow(img, int(8 * s), int(10 * s))
    if g.tipo == "vectores" and g.vectores:
        from types import SimpleNamespace

        vd = VectorDiagram(SimpleNamespace(vectores=g.vectores), cfg, int(cfg.width * 0.62), int(cfg.height * 0.2))
        return with_shadow(vd.render([1.0] * len(vd.segments)), int(8 * s), int(10 * s))
    # fórmula (por defecto)
    ff = font(cfg.font_path, int(92 * s))
    txt = g.texto or ""
    while text_len(txt, ff) > cfg.width * 0.82 and ff.size > 40:
        ff = font(cfg.font_path, ff.size - 6)
    w = int(text_len(txt, ff)) + int(80 * s)
    img = Image.new("RGBA", (w, int(ff.size * 1.55)), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    d.rounded_rectangle([0, 0, w - 1, img.height - 1], radius=int(36 * s), fill=(12, 12, 22, 230), outline=(255, 230, 0, 255), width=max(3, int(6 * s)))
    draw_text(d, (int(40 * s), int(ff.size * 0.2)), txt, ff, fill=(255, 255, 255))
    return with_shadow(img, int(8 * s), int(10 * s))
