# -*- coding: utf-8 -*-
"""
Álgebra Lineal · Tema 1 · Short A — «El dron con 3 botones que NUNCA despega»
Intuición geométrica 3D: qué generan 1, 2 y 3 vectores en R^3 (subespacio generado,
independencia lineal, rango, base). Todas las cuentas se hacen de cabeza:
    adelante u=(1,0,0), derecha v=(0,1,0), diagonal w=(1,1,0)=u+v, subir e3=(0,0,1).

Render final (vertical 1080x1920, 30 fps; la resolución ya está fijada aquí):
    manim t1_short_a_generadores.py ShortA_Generadores
Borrador rápido:
    manim -ql t1_short_a_generadores.py ShortA_Generadores
Sin textos (solo el 3D, para usarlo como clip dentro de otro vídeo):
    set SIN_HUD=1 && manim t1_short_a_generadores.py ShortA_Generadores        (Windows cmd)
    SIN_HUD=1 manim t1_short_a_generadores.py ShortA_Generadores               (Linux/macOS)

Requisitos: manim >= 0.18 (probado con 0.22.1), LaTeX (MiKTeX o TeX Live) y FFmpeg.
"""
import os
from manim import *
import numpy as np

# ----------------------------------------------------------------------------
# Configuración vertical 9:16
# ----------------------------------------------------------------------------
config.pixel_width = 1080
config.pixel_height = 1920
config.frame_rate = 30
config.frame_width = 9
config.frame_height = 16
config.background_color = "#0B0F1A"
SIN_HUD = os.environ.get("SIN_HUD", "0") == "1"

CIAN = "#22D3EE"
MAGENTA = "#F472B6"
GROC = "#FACC15"
VERD = "#4ADE80"
TARONJA = "#FB923C"
BLANC = "#F8FAFC"
GRIS = "#94A3B8"
FONT = "DejaVu Sans"

U = np.array([1.0, 0.0, 0.0])      # botón «adelante»
V = np.array([0.0, 1.0, 0.0])      # botón «derecha»
W = np.array([1.0, 1.0, 0.0])      # botón «diagonal» = U + V  -> dependientes
E3 = np.array([0.0, 0.0, 1.0])     # botón «subir»: fuera del suelo


class ShortA_Generadores(ThreeDScene):
    # ------------------------------------------------------------------
    # Utilidades
    # ------------------------------------------------------------------
    def sync(self, t):
        """Espera hasta el segundo absoluto t del guion (sincronía con la voz)."""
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
                       height=0.3, base_radius=0.1, resolution=12)

    def etiqueta(self, axes, tex, pos, color, size=48):
        lab = MathTex(tex, color=color, font_size=size)
        lab.move_to(axes.c2p(*pos))
        lab.set_stroke("#000000", width=4, background=True)
        return lab

    def pla(self, axes, a, b, color, opacitat=0.35, R=2.6, z=0.0):
        return Surface(
            lambda s, t: axes.c2p(*(s * a + t * b + np.array([0, 0, z]))),
            u_range=[-R, R], v_range=[-R, R], resolution=(10, 10),
            fill_opacity=opacitat, stroke_width=0.6, stroke_color=color,
            checkerboard_colors=[color, interpolate_color(ManimColor(color), BLACK, 0.35)],
        )

    def dron(self, axes):
        """Dron sencillo: cuerpo, 2 brazos en X y 4 rotores."""
        u = axes.x_axis.get_unit_size()
        cos = Prism(dimensions=[0.5 * u, 0.5 * u, 0.16 * u], fill_opacity=1, stroke_width=0)
        cos.set_color(GRIS)
        brazos = VGroup(
            Line3D(np.array([-0.55, -0.55, 0]) * u, np.array([0.55, 0.55, 0]) * u, thickness=0.03,
                   color=GRIS),
            Line3D(np.array([-0.55, 0.55, 0]) * u, np.array([0.55, -0.55, 0]) * u, thickness=0.03,
                   color=GRIS),
        )
        rotores = VGroup(*[
            Cylinder(radius=0.24 * u, height=0.03 * u, direction=OUT, resolution=(1, 16),
                     fill_opacity=0.55, stroke_width=0).set_color(CIAN).move_to(
                np.array([sx * 0.55, sy * 0.55, 0.06]) * u)
            for sx in (-1, 1) for sy in (-1, 1)
        ])
        d = VGroup(cos, brazos, rotores)
        d.move_to(axes.c2p(0, 0, 0.12))
        return d

    # ------------------------------------------------------------------
    # Escena
    # ------------------------------------------------------------------
    def construct(self):
        axes = ThreeDAxes(
            x_range=[-3, 3, 1], y_range=[-3, 3, 1], z_range=[-1, 3, 1],
            x_length=6.6, y_length=6.6, z_length=4.4,
            axis_config={"color": GRIS, "stroke_width": 2, "include_tip": True,
                         "tip_width": 0.18, "tip_height": 0.18},
        )
        axes.shift(DOWN * 1.4)
        lx = MathTex("x", color=GRIS, font_size=40).move_to(axes.c2p(3.4, 0, 0))
        ly = MathTex("y", color=GRIS, font_size=40).move_to(axes.c2p(0, 3.4, 0))
        lz = MathTex("z", color=GRIS, font_size=40).move_to(axes.c2p(0, 0, 3.4))
        o = axes.c2p(0, 0, 0)

        self.set_camera_orientation(phi=66 * DEGREES, theta=-50 * DEGREES, zoom=1.5)
        dron = self.dron(axes)

        def dron_a(p):
            return axes.c2p(*(np.array(p, dtype=float) + np.array([0, 0, 0.12])))

        # ---------------- 0.0 – 2.5 s · HOOK: el dron no despega ----------------
        hook1 = self.hud("Un dron con 3 botones…", BLANC, 56, 6.4)
        hook2 = self.hud("que NUNCA despega", MAGENTA, 66, 5.5)
        self.fixa(hook1, hook2)
        self.add(axes, lx, ly, lz)
        self.play(FadeIn(dron), FadeIn(hook1, shift=DOWN * 0.3), run_time=0.5)
        self.play(dron.animate.move_to(dron_a(1.5 * U)), run_time=0.5)
        self.play(dron.animate.move_to(dron_a(1.5 * U + 1.5 * V)), FadeIn(hook2, shift=UP * 0.3),
                  run_time=0.5)
        self.play(dron.animate.move_to(dron_a(-1.0 * W)), run_time=0.7)
        self.begin_ambient_camera_rotation(rate=0.3)
        self.sync(2.5)

        # ---------------- 2.5 – 7.0 s · Botones = vectores ----------------
        preg = self.hud("Cada botón es un vector", BLANC, 50, 6.4)
        dades = MathTex(r"\vec u=(1,0,0)", r"\quad \vec v=(0,1,0)", r"\quad \vec w=(1,1,0)",
                        font_size=48, color=BLANC).move_to(UP * 5.5)
        dades[0].set_color(CIAN)
        dades[1].set_color(MAGENTA)
        dades[2].set_color(GROC)
        noms = Text("adelante · derecha · diagonal", font=FONT, font_size=34, color=GRIS).move_to(UP * 4.8)
        self.fixa(preg, dades, noms)
        fu, fv, fw = self.fletxa(axes, U, CIAN), self.fletxa(axes, V, MAGENTA), self.fletxa(axes, W, GROC)
        self.play(FadeOut(hook1), FadeOut(hook2), dron.animate.move_to(dron_a(ORIGIN)), FadeIn(preg),
                  run_time=0.7)
        self.play(GrowFromPoint(fu, o), GrowFromPoint(fv, o), GrowFromPoint(fw, o), Write(dades),
                  FadeIn(noms), run_time=1.4)
        self.sync(7.0)
        self.stop_ambient_camera_rotation()

        # ---------------- 7.0 – 14.0 s · 1 botón -> una recta ----------------
        t1 = self.hud("1 botón → una RECTA", CIAN, 56, 6.4)
        f1 = MathTex(r"\langle \vec u\rangle=\{\lambda\vec u:\lambda\in\mathbb R\}", font_size=56,
                     color=CIAN).move_to(UP * 5.4)
        self.fixa(t1, f1)
        self.play(FadeOut(preg), FadeOut(dades), FadeOut(noms), FadeOut(fv), FadeOut(fw),
                  FadeIn(t1), run_time=0.6)
        recta = Line3D(axes.c2p(*(-2.8 * U)), axes.c2p(*(2.8 * U)), color=CIAN, thickness=0.02)
        self.play(Create(recta), Write(f1), run_time=1.2)
        # el dron solo puede ir adelante y atrás (λ cualquiera)
        self.play(dron.animate.move_to(dron_a(2.2 * U)), run_time=1.0)
        self.play(dron.animate.move_to(dron_a(-2.2 * U)), run_time=1.6)
        self.play(dron.animate.move_to(dron_a(ORIGIN)), run_time=0.8)
        self.move_camera(phi=68 * DEGREES, theta=-25 * DEGREES, run_time=1.2)
        self.sync(14.0)

        # ---------------- 14.0 – 23.0 s · 2 botones -> todo el suelo ----------------
        t2 = self.hud("2 botones → un PLANO (el suelo)", MAGENTA, 50, 6.4)
        f2 = MathTex(r"\langle \vec u,\vec v\rangle=\{\lambda\vec u+\mu\vec v\}", font_size=56,
                     color=MAGENTA).move_to(UP * 5.4)
        self.fixa(t2, f2)
        self.play(FadeOut(t1), FadeOut(f1), GrowFromPoint(fv, o), FadeIn(t2), run_time=0.8)
        pla = self.pla(axes, U, V, "#7C3AED", 0.32)
        # la recta se arrastra en la dirección de v y barre el suelo
        desp = axes.c2p(*(2.4 * V)) - o
        self.play(recta.animate.shift(desp), dron.animate.move_to(dron_a(2.4 * V)), run_time=1.2)
        self.play(recta.animate.shift(-2 * desp), dron.animate.move_to(dron_a(-2.4 * V)), run_time=1.6)
        self.play(FadeOut(recta), Create(pla), dron.animate.move_to(dron_a(1.5 * U - 1.0 * V)),
                  run_time=1.4)
        self.play(Write(f2), dron.animate.move_to(dron_a(-1.2 * U + 1.6 * V)), run_time=1.2)
        self.play(dron.animate.move_to(dron_a(ORIGIN)), run_time=0.8)
        self.sync(23.0)

        # ---------------- 23.0 – 34.0 s · el 3.º botón no aporta nada ----------------
        t3 = self.hud("¿Y la diagonal? = adelante + derecha", GROC, 44, 6.4)
        self.fixa(t3)
        self.play(FadeOut(t2), FadeOut(f2), GrowFromPoint(fw, o), FadeIn(t3), run_time=0.8)
        cu = self.fletxa(axes, U, CIAN)
        cv = self.fletxa(axes, V, MAGENTA, origen=U)
        self.play(GrowFromPoint(cu, o), dron.animate.move_to(dron_a(U)), run_time=1.0)
        self.play(GrowFromPoint(cv, axes.c2p(*U)), dron.animate.move_to(dron_a(W)), run_time=1.0)
        f3 = MathTex(r"(1,0,0)+(0,1,0)=(1,1,0)", font_size=60, color=GROC).move_to(UP * 5.4)
        f3b = MathTex(r"\vec w=\vec u+\vec v", font_size=66, color=GROC).move_to(UP * 4.5)
        self.fixa(f3, f3b)
        self.play(Write(f3), run_time=1.2)
        self.play(Write(f3b), run_time=0.8)
        # [CÁMARA: de canto, a ras de suelo] -> todo es una línea: nada sube
        self.move_camera(phi=90 * DEGREES, theta=-90 * DEGREES, zoom=1.55, run_time=2.0)
        cantell = self.hud("A ras de suelo: nada sube", BLANC, 44, 3.6)
        self.fixa(cantell)
        self.play(FadeIn(cantell), run_time=0.5)
        self.sync(31.5)
        self.move_camera(phi=64 * DEGREES, theta=-40 * DEGREES, zoom=1.5, run_time=1.6)
        self.play(FadeOut(cantell), FadeOut(cu), FadeOut(cv), run_time=0.5)
        self.sync(34.0)

        # ---------------- 34.0 – 42.0 s · Diagnóstico ----------------
        t4 = self.hud("DEPENDIENTES · rango 2", TARONJA, 54, 6.4)
        eq = MathTex(r"\langle \vec u,\vec v,\vec w\rangle=\text{suelo}:\ z=0", font_size=56,
                     color=BLANC).move_to(UP * 5.4)
        self.fixa(t4, eq)
        self.play(FadeOut(t3), FadeOut(f3), FadeOut(f3b), FadeIn(t4), Write(eq), run_time=1.2)
        lw = self.etiqueta(axes, r"\vec w", W * 1.25 + np.array([0, 0, 0.3]), GROC)
        self.add_fixed_orientation_mobjects(lw)
        creu = Cross(lw, stroke_color=TARONJA, stroke_width=6)
        self.add_fixed_orientation_mobjects(creu)
        self.play(FadeIn(lw), Create(creu), run_time=0.8)
        nota = self.hud("Ninguno es múltiplo de otro… y sobra uno", GRIS, 38, 4.5)
        self.fixa(nota)
        self.play(FadeIn(nota), run_time=0.6)
        self.begin_ambient_camera_rotation(rate=-0.25)
        self.sync(42.0)
        self.stop_ambient_camera_rotation()

        # ---------------- 42.0 – 51.0 s · Botón «subir» -> todo R^3 ----------------
        self.play(FadeOut(creu), FadeOut(fw), FadeOut(lw), FadeOut(nota), FadeOut(eq),
                  FadeOut(t4), run_time=0.6)
        fe = self.fletxa(axes, E3 * 1.4, VERD)
        t5 = self.hud("Botón SUBIR → todo ℝ³", VERD, 58, 6.4)
        f5 = MathTex(r"\vec e_3=(0,0,1)\notin\text{suelo}", font_size=56, color=VERD).move_to(UP * 5.4)
        self.fixa(t5, f5)
        self.play(GrowFromPoint(fe, o), FadeIn(t5), Write(f5), run_time=1.0)
        self.play(dron.animate.move_to(dron_a(np.array([0, 0, 2.2]))), run_time=1.2,
                  rate_func=rush_from)
        copies = VGroup(*[self.pla(axes, U, V, VERD, 0.1, R=2.2, z=k) for k in (0.6, 1.2, 1.8, 2.4)])
        self.play(LaggedStart(*[FadeIn(c) for c in copies], lag_ratio=0.25),
                  dron.animate.move_to(dron_a(np.array([1.5, -1.2, 1.4]))), run_time=2.0)
        f5b = MathTex(r"\{\vec u,\vec v,\vec e_3\}\ \text{l.i.}\Rightarrow\text{base de }\mathbb R^3",
                      font_size=50, color=VERD).move_to(UP * 4.5)
        self.fixa(f5b)
        self.play(Write(f5b), run_time=1.0)
        self.begin_ambient_camera_rotation(rate=0.4)
        self.sync(51.0)

        # ---------------- 51.0 – 57.0 s · PARA EL EXAMEN ----------------
        self.play(FadeOut(t5), FadeOut(f5), FadeOut(f5b), run_time=0.4)
        resum = VGroup(
            Text("PARA EL EXAMEN", font=FONT, weight=BOLD, font_size=46, color=GROC),
            Text("1 vector l.i.  →  recta", font=FONT, font_size=36, color=CIAN),
            Text("2 vectores l.i.  →  plano", font=FONT, font_size=36, color=MAGENTA),
            Text("3 vectores l.i.  →  todo ℝ³ (base)", font=FONT, font_size=36, color=VERD),
            Text("dim ⟨S⟩ = rango S, no nº de vectores", font=FONT, weight=BOLD, font_size=34,
                 color=BLANC),
        ).arrange(DOWN, buff=0.28)
        targeta = self.caixa(resum, GROC).move_to(UP * 4.9)
        self.fixa(targeta)
        self.play(FadeIn(targeta, shift=UP * 0.4), run_time=0.8)
        self.sync(56.5)
        self.stop_ambient_camera_rotation()
        self.wait(0.5)
