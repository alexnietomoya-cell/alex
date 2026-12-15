"""Vista 3D tipo GeoGebra dibujada con Pillow: ejes, suelo, vectores y planos con la cámara orbitando.

Proyección en perspectiva suave hecha a mano (sin OpenGL), con supermuestreo 2x para bordes limpios.
Cada vector y plano aparece cuando la voz dice su palabra (tiempos que calcula el pipeline).
"""
from __future__ import annotations

import math

import numpy as np
from PIL import Image, ImageDraw

from .config import RenderConfig
from .graphics import COLORS, draw_text, ease_out, ease_out_back, font, text_len

SS = 2  # supermuestreo

# objetos cotidianos hechos de cajas: (centro, medio-tamaño, color)
OBJ = {
    "dron": [((0, 0, 0), (0.22, 0.22, 0.06), (230, 230, 240)), ((0, 0, -0.07), (0.08, 0.08, 0.05), (40, 40, 50))]
    + [((sx * 0.26, sy * 0.26, 0.05), (0.11, 0.11, 0.012), (255, 140, 0)) for sx in (-1, 1) for sy in (-1, 1)],
    "coche": [((0, 0, 0.12), (0.32, 0.16, 0.08), (230, 40, 40)), ((-0.04, 0, 0.26), (0.17, 0.14, 0.07), (200, 230, 255))]
    + [((sx * 0.2, sy * 0.17, 0.05), (0.06, 0.03, 0.06), (25, 25, 30)) for sx in (-1, 1) for sy in (-1, 1)],
    "taza": [((0, 0, 0.14), (0.14, 0.14, 0.14), (250, 250, 250)), ((0, 0, 0.27), (0.11, 0.11, 0.01), (110, 60, 30)),
             ((0.19, 0, 0.15), (0.04, 0.02, 0.07), (250, 250, 250))],
    "pelota": [((0, 0, 0.15), (0.15, 0.15, 0.15), (255, 150, 0))],
}
_FACES = [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)]


class Scene3D:
    def __init__(self, spec, cfg: RenderConfig, panel_w: int, panel_h: int):
        self.spec, self.cfg = spec, cfg
        self.W, self.H = panel_w, panel_h
        # orígenes (punta con cola)
        tips: dict[str, np.ndarray] = {}
        self.segs = []
        for v in spec.vectores:
            o = tips.get(v.desde, np.zeros(3)) if v.desde else np.zeros(3)
            e = o + np.array([v.x, v.y, v.z], float)
            tips[v.nombre] = e
            self.segs.append((o, e, v))
        self.vec = {v.nombre: np.array([v.x, v.y, v.z], float) for v in spec.vectores}
        pts = [np.zeros(3)] + [p for s in self.segs for p in (s[0], s[1])]
        P = np.array(pts)
        self.lo, self.hi = P.min(0), P.max(0)
        self.center = (self.lo + self.hi) / 2
        self.R = max(1.4, float(np.linalg.norm(self.hi - self.lo)) / 2 + 0.5)  # radio del contenido
        s = cfg.width / 1080
        self.fnt = font(cfg.font_path, int(54 * s * SS))
        self.fnt_s = font(cfg.font_path, int(40 * s * SS))

    # --- cámara ---
    def _project(self, P: np.ndarray, az: float, el: float):
        """P: (N,3) en coordenadas matemáticas (z arriba). Devuelve (N,2) en px y profundidad."""
        a, e = math.radians(az), math.radians(el)
        P = P - self.center
        # girar alrededor de z y luego inclinar
        x = P[:, 0] * math.cos(a) - P[:, 1] * math.sin(a)
        y = P[:, 0] * math.sin(a) + P[:, 1] * math.cos(a)
        z = P[:, 2]
        yv = y * math.cos(e) + z * math.sin(e)  # hacia la pantalla (profundidad)
        zv = -y * math.sin(e) + z * math.cos(e)  # arriba en pantalla
        dist = self.R * 4.2
        k = dist / (dist + yv)  # perspectiva suave
        scale = min(self.W, self.H * 1.25) * SS / (2.3 * self.R)
        cx, cy = self.W * SS / 2, self.H * SS * 0.55
        return np.stack([cx + x * k * scale, cy - zv * k * scale], 1), yv

    def render(self, lt: float, appear: list[float], plane_appear: list[float]) -> Image.Image:
        sp = self.spec
        az = sp.azimut + sp.orbita * lt
        el = sp.elevacion
        W, H = self.W * SS, self.H * SS
        s = self.cfg.width / 1080 * SS
        img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        d = ImageDraw.Draw(img, "RGBA")
        d.rounded_rectangle([0, 0, W - 1, H - 1], radius=int(40 * s), fill=(8, 10, 22, 215))

        # suelo z=0 con rejilla
        a0 = int(math.floor(min(self.lo[0], self.lo[1]))) - 1
        a1 = int(math.ceil(max(self.hi[0], self.hi[1]))) + 1
        for k in range(a0, a1 + 1):
            for P in (np.array([[k, a0, 0], [k, a1, 0]], float), np.array([[a0, k, 0], [a1, k, 0]], float)):
                q, _ = self._project(P, az, el)
                d.line([tuple(q[0]), tuple(q[1])], fill=(255, 255, 255, 26), width=max(1, int(1.5 * s)))
        # ejes
        ej = (list(sp.ejes) + ["x", "y", "z"])[:3]
        for axis, col, lab in ((0, (255, 110, 110), ej[0]), (1, (120, 255, 140), ej[1]), (2, (120, 190, 255), ej[2])):
            if not lab:
                continue
            P = np.zeros((2, 3)); P[0, axis] = a0 if axis != 2 else 0; P[1, axis] = (a1 if axis != 2 else max(2.0, self.hi[2] + 1)) + 0.3
            q, _ = self._project(P, az, el)
            d.line([tuple(q[0]), tuple(q[1])], fill=col + (150,), width=max(2, int(3 * s)))
            draw_text(d, (q[1][0] + 8 * s, q[1][1] - 30 * s), lab, self.fnt_s, fill=col + (200,))

        items = []  # (profundidad, tipo, datos)
        # planos (span de dos vectores): paralelogramo grande centrado en el origen
        for pl, t0 in zip(sp.planos, plane_appear):
            p = ease_out((lt - t0) / 0.6) if t0 is not None else 1.0
            if p <= 0 or len(pl.generadores) < 2:
                continue
            a, b = (self.vec.get(g) for g in pl.generadores[:2])
            if a is None or b is None:
                continue
            lo, hi = -0.35 * p, 0.35 + 0.9 * p
            corners = np.array([lo * a + lo * b, hi * a + lo * b, hi * a + hi * b, lo * a + hi * b])
            q, depth = self._project(corners, az, el)
            items.append((float(depth.mean()) + 100, "plane", (q, COLORS.get(pl.color, (80, 180, 255)), p, pl.etiqueta)))
        # vectores
        for (o, e, v), t0 in zip(self.segs, appear):
            p = ease_out((lt - t0) / 0.5) if t0 is not None else 1.0
            if p <= 0:
                continue
            tip = o + (e - o) * p
            q, depth = self._project(np.stack([o, tip]), az, el)
            pulse = 1.0 + 0.25 * max(0.0, 1 - (lt - t0) / 0.6) if t0 is not None else 1.0
            items.append((float(depth.mean()), "vec", (q, v, pulse, p)))
        # objeto cotidiano: viaja a la punta del último vector que ha aparecido
        if sp.objeto:
            pos, last = np.zeros(3), None
            for (o, e, v), t0 in zip(self.segs, appear):
                if t0 is None or lt >= t0:
                    p = ease_out((lt - t0) / 0.9) if t0 is not None else 1.0
                    if not v.discontinuo:
                        pos = o + (e - o) * p
                        last = v
            bob = np.array([0, 0, 0.06 * math.sin(lt * 4)]) if sp.objeto == "dron" else 0
            sc = self.R / 1.9
            if sp.objeto == "pelota":
                q, depth = self._project(np.array([pos + np.array([0, 0, 0.15 * sc]), pos + np.array([0, 0, 0.30 * sc])]), az, el)
                r = float(abs(q[1][1] - q[0][1])) + 1
                items.append((float(depth[0]) - 0.01, "ball", (q[0], r)))
            for c, h, col in ([] if sp.objeto == "pelota" else OBJ[sp.objeto]):
                c = pos + np.array(c) * sc + bob
                h = np.array(h) * sc
                corners = np.array([[c[0] + sx * h[0], c[1] + sy * h[1], c[2] + sz * h[2]]
                                    for sx in (-1, 1) for sy in (-1, 1) for sz in (-1, 1)])
                q, depth = self._project(corners, az, el)
                for fi, f in enumerate(_FACES):
                    shade = (0.65, 1.0, 0.8, 0.8, 0.9, 0.9)[fi]
                    items.append((float(depth[list(f)].mean()) - 0.01, "face",
                                  ([tuple(q[i]) for i in f], tuple(int(x * shade) for x in col))))

        # de atrás hacia delante
        for _, kind, data in sorted(items, key=lambda it: -it[0]):
            if kind == "ball":
                (bx, by), r = data
                for k in range(6, 0, -1):  # sombreado radial sencillo
                    f = k / 6
                    col = (int(255 * (1.05 - 0.35 * f)), int(150 * (1.1 - 0.4 * f)), int(30 * (1.2 - 0.5 * f)))
                    rr = r * f
                    ox, oy = -r * 0.25 * (1 - f), -r * 0.25 * (1 - f)
                    d.ellipse([bx + ox - rr, by + oy - rr, bx + ox + rr, by + oy + rr], fill=col + (255,))
                continue
            if kind == "face":
                pts, col = data
                d.polygon(pts, fill=col + (255,), outline=(0, 0, 0, 90))
                continue
            if kind == "plane":
                q, col, p, lab = data
                layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
                ImageDraw.Draw(layer).polygon([tuple(x) for x in q], fill=col + (int(60 * p),))
                img.alpha_composite(layer)
                d = ImageDraw.Draw(img, "RGBA")
                d.line([tuple(x) for x in q] + [tuple(q[0])], fill=col + (int(200 * p),), width=max(2, int(3 * s)))
                if lab and p > 0.9:
                    c = q.mean(0)
                    draw_text(d, (c[0] - text_len(lab, self.fnt_s) / 2, c[1] + 40 * s), lab, self.fnt_s, fill=col + (230,))
            else:
                q, v, pulse, p = data
                col = COLORS.get(v.color, (255, 255, 255))
                self._arrow(d, q[0], q[1], col + (255,), int(9 * s * pulse), v.discontinuo)
                if p > 0.95 and not v.nombre.startswith("_"):
                    dx, dy = q[1] - q[0]
                    L = math.hypot(dx, dy) or 1
                    lx, ly = q[0] + (q[1] - q[0]) * 0.55
                    tw = text_len(v.nombre, self.fnt)
                    nx, ny = -dy / L, dx / L
                    if ny > 0:  # etiqueta por encima de la flecha
                        nx, ny = -nx, -ny
                    ox, oy = nx * (46 * s + tw * 0.35 * abs(nx)), ny * 46 * s
                    draw_text(d, (lx + ox - tw / 2 + 2 * s, ly + oy - 32 * s + 2 * s), v.nombre, self.fnt, fill=(0, 0, 0, 200))
                    draw_text(d, (lx + ox - tw / 2, ly + oy - 32 * s), v.nombre, self.fnt, fill=col + (255,))
        return img.resize((self.W, self.H), Image.LANCZOS)

    @staticmethod
    def _arrow(d, p0, p1, col, width, dashed):
        (x0, y0), (x1, y1) = p0, p1
        L = math.hypot(x1 - x0, y1 - y0)
        if L < 3:
            return
        ux, uy = (x1 - x0) / L, (y1 - y0) / L
        head = min(L * 0.45, width * 3.4)
        bx, by = x1 - ux * head, y1 - uy * head
        if dashed:
            seg, gap, pos = width * 2.2, width * 1.6, 0.0
            while pos < L - head:
                e = min(pos + seg, L - head)
                d.line([(x0 + ux * pos, y0 + uy * pos), (x0 + ux * e, y0 + uy * e)], fill=col, width=width)
                pos = e + gap
        else:
            d.line([(x0, y0), (bx, by)], fill=col, width=width)
        nx, ny = -uy, ux
        hw = width * 1.7
        d.polygon([(x1, y1), (bx + nx * hw, by + ny * hw), (bx - nx * hw, by - ny * hw)], fill=col)
