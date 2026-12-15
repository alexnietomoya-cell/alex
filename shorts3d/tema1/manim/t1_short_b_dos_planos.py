# -*- coding: utf-8 -*-
"""
Álgebra Lineal · Tema 1 · Short B — «La puerta que nunca toca el suelo en un solo punto»
Error típico de examen: creer que dos planos de R^3 que pasan por el origen
pueden tener intersección {0} (suma directa). Grassmann lo prohíbe.
Ejemplo cotidiano y de cabeza: E = suelo (z=0), F = puerta (x=0) que gira sobre
la bisagra (eje z). E∩F = eje y = <(0,1,0)>: la línea donde la puerta toca el suelo.
Trampa extra: E ∪ F no es subespacio.

Render (vertical 1080x1920, 30 fps):
    manim -p t1_short_b_dos_planos.py ShortB_DosPlanos
Sin textos (solo el 3D, para usarlo como clip): SIN_HUD=1 (Windows cmd: set SIN_HUD=1)
Borrador rápido:
    manim -p -ql t1_short_b_dos_planos.py ShortB_DosPlanos

Requisitos: manim >= 0.18 (probado con 0.22.1), LaTeX y FFmpeg.
"""
import os
from manim import *
import numpy as np

config.pixel_width = 1080
config.pixel_height = 1920
config.frame_rate = 30
config.frame_width = 9
config.frame_height = 16
config.background_color = "#0B0F1A"
SIN_HUD = os.environ.get("SIN_HUD", "0") == "1"   # 1 = solo el 3D, sin textos

CIAN = "#22D3EE"
MAGENTA = "#F472B6"
GROC = "#FACC15"
VERD = "#4ADE80"
VERMELL = "#F87171"
TARONJA = "#FB923C"
BLANC = "#F8FAFC"
GRIS = "#94A3B8"
FONT = "DejaVu Sans"

N_E = np.array([0.0, 0.0, 1.0])    # E: z = 0 (suelo)
N_F = np.array([1.0, 0.0, 0.0])    # F: x = 0 (puerta cerrada)
D_INT = np.array([0.0, 1.0, 0.0])  # E ∩ F = eje y = <(0,1,0)>
U_E = np.array([1.0, 0.0, 0.0])    # vector de E (suelo)
V_F = np.array([0.0, 0.0, 1.0])    # vector de F (puerta)
SUMA = U_E + V_F                   # (1,0,1): ni en E ni en F


def base_del_pla(n):
    """Base ortonormal (a, b) del plano de vector normal n."""
    n = n / np.linalg.norm(n)
    aux = np.array([0.0, 0.0, 1.0]) if abs(n[2]) < 0.9 else np.array([1.0, 0.0, 0.0])
    a = np.cross(n, aux)
    a = a / np.linalg.norm(a)
    b = np.cross(n, a)
    return a, b


def rot_z(alpha):
    c, s = np.cos(alpha), np.sin(alpha)
    return np.array([[c, -s, 0.0], [s, c, 0.0], [0.0, 0.0, 1.0]])


class ShortB_DosPlanos(ThreeDScene):
    def sync(self, t):
        dt = t - self.renderer.time
        if dt > 1 / config.frame_rate:
            self.wait(dt)

    def hud(self, text, color=BLANC, size=40, y=6.2):
        t = Text(text, font=FONT, weight=BOLD, font_size=size, color=color)
        if t.width > 8.4:
            t.scale_to_fit_width(8.4)
        t.move_to(UP * y)
        return t

    def caixa(self, mob, color=CIAN):
        rect = SurroundingRectangle(mob, color=color, buff=0.25, corner_radius=0.15,
                                    stroke_width=3)
        rect.set_fill("#0B0F1A", opacity=0.85)
        return VGroup(rect, mob)

    def fixa(self, *mobs):
        """Texto fijo en pantalla (HUD). Con SIN_HUD=1 se vuelve invisible."""
        for m in mobs:
            if m.width > 8.4:
                m.scale_to_fit_width(8.4)
            if SIN_HUD:
                m.set_opacity(0)
        self.add_fixed_in_frame_mobjects(*mobs)
        for m in mobs:
            self.remove(m)

    def fletxa(self, axes, vec, color, origen=ORIGIN):
        start = axes.c2p(*origen)
        end = axes.c2p(*(np.array(origen) + vec))
        return Arrow3D(start=start, end=end, color=color, thickness=0.035,
                       height=0.32, base_radius=0.11, resolution=12)

    def pla(self, axes, n, color, opacitat=0.4, R=3.0, res=10):
        a, b = base_del_pla(n)
        return Surface(
            lambda s, t: axes.c2p(*(s * a + t * b)),
            u_range=[-R, R], v_range=[-R, R], resolution=(res, res),
            fill_opacity=opacitat, stroke_width=0.5, stroke_color=color,
            checkerboard_colors=[color, interpolate_color(ManimColor(color), BLACK, 0.35)],
        )

    def recta_interseccio(self, axes, n1, n2, L=3.3):
        d = np.cross(n1, n2)
        d = d / np.linalg.norm(d)
        return Line3D(axes.c2p(*(-L * d)), axes.c2p(*(L * d)), color=GROC, thickness=0.04)

    def construct(self):
        axes = ThreeDAxes(
            x_range=[-3, 3, 1], y_range=[-3, 3, 1], z_range=[-3, 3, 1],
            x_length=6.6, y_length=6.6, z_length=6.6,
            axis_config={"color": GRIS, "stroke_width": 2, "include_tip": True,
                         "tip_width": 0.18, "tip_height": 0.18},
        )
        axes.shift(DOWN * 1.4)
        self.set_camera_orientation(phi=70 * DEGREES, theta=-35 * DEGREES, zoom=1.4)

        alpha = ValueTracker(0.0)

        def n_f():
            return rot_z(alpha.get_value()) @ N_F

        pla_e = self.pla(axes, N_E, "#2563EB", 0.38)
        # F se construye una vez y se gira alrededor del eje z siguiendo a alpha
        # (más rápido que reconstruir la superficie en cada fotograma)
        pla_f = self.pla(axes, N_F, "#DB2777", 0.38)
        pla_f.alpha_prev = 0.0

        def gira_f(m):
            a = alpha.get_value()
            if abs(a - m.alpha_prev) > 1e-9:
                m.rotate(a - m.alpha_prev, axis=OUT, about_point=axes.c2p(0, 0, 0))
                m.alpha_prev = a

        pla_f.add_updater(gira_f)
        linia = self.recta_interseccio(axes, N_E, n_f())
        linia.alpha_prev = 0.0

        def segueix_f(m):
            # solo se recalcula cuando F ha girado (ahorra tiempo de render)
            a = alpha.get_value()
            if abs(a - m.alpha_prev) > 1e-9:
                m.become(self.recta_interseccio(axes, N_E, n_f()))
                m.alpha_prev = a

        linia.add_updater(segueix_f)

        # ---------------- 0.0 – 2.5 s · HOOK ----------------
        h1 = self.hud("¿Una puerta que toque el suelo", BLANC, 52, 6.5)
        h2 = self.hud("en UN solo punto?", GROC, 62, 5.6)
        self.fixa(h1, h2)
        self.add(axes, pla_e, pla_f)
        self.play(FadeIn(h1), FadeIn(h2, scale=1.3), alpha.animate.set_value(0.9), run_time=1.4)
        no = self.hud("IMPOSIBLE en ℝ³", VERMELL, 66, 4.6)
        self.fixa(no)
        self.play(FadeIn(no, scale=1.5), Create(linia), run_time=0.8)
        self.sync(2.5)

        # ---------------- 2.5 – 9.0 s · Planteamiento ----------------
        self.play(FadeOut(h1), FadeOut(h2), FadeOut(no), alpha.animate.set_value(0.0),
                  run_time=1.0)
        t1 = self.hud("El suelo y una puerta", BLANC, 50, 6.4)
        eqs = VGroup(
            MathTex(r"E:\ z=0\ \ (\text{suelo})", color="#60A5FA", font_size=60),
            MathTex(r"F:\ x=0\ \ (\text{puerta})", color=MAGENTA, font_size=60),
        ).arrange(DOWN, buff=0.2).move_to(UP * 5.1)
        self.fixa(t1, eqs)
        self.play(FadeIn(t1), Write(eqs), run_time=1.4)
        self.begin_ambient_camera_rotation(rate=0.3)
        self.sync(9.0)
        self.stop_ambient_camera_rotation()

        # ---------------- 9.0 – 18.0 s · El error: pensar como en R^2 ----------------
        self.play(FadeOut(t1), FadeOut(eqs), run_time=0.4)
        t2 = self.hud("El error: pensar en 2D", VERMELL, 52, 6.4)
        rectes2d = VGroup(
            Line(LEFT * 1.6 + DOWN * 0.8, RIGHT * 1.6 + UP * 0.8, color=CIAN, stroke_width=6),
            Line(LEFT * 1.6 + UP * 0.8, RIGHT * 1.6 + DOWN * 0.8, color=MAGENTA, stroke_width=6),
            Dot(ORIGIN, color=GROC, radius=0.1),
        )
        marc = self.caixa(VGroup(rectes2d, Text("ℝ²: 2 rectas → solo {0}", font=FONT,
                                                 font_size=30, color=BLANC)
                                 .next_to(rectes2d, DOWN, buff=0.2)), VERMELL)
        marc.scale(0.9).move_to(UP * 4.3)
        self.fixa(t2, marc)
        self.play(FadeIn(t2), FadeIn(marc, shift=DOWN * 0.3), run_time=0.8)
        self.sync(12.5)
        t3 = self.hud("Abro la puerta… y la recta SIGUE ahí", GROC, 44, 6.4)
        self.fixa(t3)
        self.play(FadeOut(marc), FadeOut(t2), FadeIn(t3), run_time=0.5)
        # [CÀMARA: órbita mientras F gira 360° alrededor del eje z]
        self.play(alpha.animate.set_value(TAU), run_time=4.5, rate_func=smooth)
        self.sync(18.0)

        # ---------------- 18.0 – 31.0 s · Grassmann ----------------
        self.play(FadeOut(t3), run_time=0.4)
        t4 = self.hud("La fórmula que lo grita", GROC, 50, 6.4)
        g = VGroup(
            MathTex(r"\dim(E+F)=\dim E+\dim F-\dim(E\cap F)", font_size=44, color=BLANC),
            MathTex(r"\dim(E+F)=2+2-\dim(E\cap F)\ \le\ 3", font_size=50, color=BLANC),
            MathTex(r"\dim(E\cap F)\ \ge\ 1", font_size=66, color=GROC),
        ).arrange(DOWN, buff=0.3).move_to(UP * 4.6)
        self.fixa(t4, g[0], g[1], g[2])
        self.play(FadeIn(t4), Write(g[0]), run_time=1.6)
        self.sync(23.0)
        self.play(Write(g[1]), run_time=1.4)
        self.sync(26.5)
        self.play(Write(g[2]), run_time=1.2)
        self.play(Indicate(linia, color=GROC, scale_factor=1.0), run_time=1.0)
        self.sync(31.0)

        # ---------------- 31.0 – 41.0 s · Cálculo: juntar ecuaciones ----------------
        self.play(FadeOut(t4), FadeOut(g), run_time=0.4)
        t5 = self.hud("E ∩ F: junta las ecuaciones", BLANC, 48, 6.4)
        sist = MathTex(r"\begin{cases}z=0\\ x=0\end{cases}\Rightarrow (0,y,0)=y\,(0,1,0)",
                       font_size=56, color=BLANC).move_to(UP * 5.2)
        self.fixa(t5, sist)
        self.play(FadeIn(t5), Write(sist), run_time=1.8)
        fd = self.fletxa(axes, D_INT * 2.4, GROC)
        ld = MathTex(r"\text{eje } y", color=GROC, font_size=48).move_to(axes.c2p(*(D_INT * 2.7)) + OUT * 0.4)
        ld.set_stroke("#000000", width=4, background=True)
        self.add_fixed_orientation_mobjects(ld)
        self.play(GrowFromPoint(fd, axes.c2p(0, 0, 0)), FadeIn(ld), run_time=1.0)
        # [CÀMARA: se alinea con la recta: la vemos de punta]
        d = D_INT / np.linalg.norm(D_INT)
        self.move_camera(phi=np.degrees(np.arccos(d[2])) * DEGREES,
                         theta=np.degrees(np.arctan2(d[1], d[0])) * DEGREES, zoom=1.45, run_time=2.5)
        punta = self.hud("Vista desde la recta: un punto", GRIS, 36, 4.0)
        self.fixa(punta)
        self.play(FadeIn(punta), run_time=0.5)
        self.sync(39.5)
        self.move_camera(phi=70 * DEGREES, theta=-35 * DEGREES, zoom=1.4, run_time=1.4)
        self.play(FadeOut(punta), run_time=0.1)
        self.sync(41.0)

        # ---------------- 41.0 – 50.0 s · Trampa 2: la unión ----------------
        self.play(FadeOut(t5), FadeOut(sist), FadeOut(fd), FadeOut(ld), run_time=0.5)
        t6 = self.hud("Trampa 2: E ∪ F NO es subespacio", VERMELL, 46, 6.4)
        self.fixa(t6)
        fu = self.fletxa(axes, U_E, "#60A5FA")
        fv = self.fletxa(axes, V_F, MAGENTA)
        self.play(FadeIn(t6), GrowFromPoint(fu, axes.c2p(0, 0, 0)),
                  GrowFromPoint(fv, axes.c2p(0, 0, 0)), run_time=1.0)
        fv2 = self.fletxa(axes, V_F, MAGENTA, origen=U_E)
        self.play(TransformFromCopy(fv, fv2), run_time=0.9)
        fs = self.fletxa(axes, SUMA, VERMELL)
        self.play(GrowFromPoint(fs, axes.c2p(0, 0, 0)), run_time=0.9)
        uni = MathTex(r"(1,0,0)+(0,0,1)=(1,0,1)\notin E\cup F", font_size=50, color=BLANC)
        uni.move_to(UP * 5.4)
        self.fixa(uni)
        self.play(Write(uni), run_time=1.4)
        self.begin_ambient_camera_rotation(rate=0.35)
        self.sync(50.0)

        # ---------------- 50.0 – 57.0 s · PARA EL EXAMEN ----------------
        self.play(FadeOut(t6), FadeOut(uni), run_time=0.4)
        resum = VGroup(
            Text("PARA EL EXAMEN", font=FONT, weight=BOLD, font_size=46, color=GROC),
            Text("2 planos de ℝ³ por 0 → comparten recta", font=FONT, font_size=32, color=BLANC),
            MathTex(r"\dim(E+F)=\dim E+\dim F-\dim(E\cap F)", font_size=38, color=GROC),
            Text("E ∩ F: juntar ecuaciones", font=FONT, font_size=32, color=CIAN),
            Text("E + F: juntar generadores", font=FONT, font_size=32, color=MAGENTA),
            Text("E ∪ F: NO es subespacio", font=FONT, weight=BOLD, font_size=32, color=VERMELL),
        ).arrange(DOWN, buff=0.24)
        targeta = self.caixa(resum, GROC).move_to(UP * 4.6)
        self.fixa(targeta)
        self.play(FadeIn(targeta, shift=UP * 0.4), run_time=0.8)
        self.sync(56.5)
        self.stop_ambient_camera_rotation()
        self.wait(0.5)
