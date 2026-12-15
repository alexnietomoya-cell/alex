# -*- coding: utf-8 -*-
"""
Álgebra Lineal · Tema 1 · Short C — «Por qué el trípode de tu móvil no se cae (y cuándo sí)»
Aplicación real (ingeniería civil / estructuras): las 3 patas de un trípode son
3 vectores de R^3. Si son una BASE, cualquier carga se reparte entre ellas.
Si los pies quedan alineados, las patas son coplanarias (rango 2) y el peso
no es combinación lineal de ellas: el trípode cae.
Truco de cabeza: u2+u3=(2,0,4) y su mitad es u1' -> dependientes (rango 2).

Datos: vértice P=(0,0,2), pies A=(2,0,0), B=(-1,2,0), C=(-1,-2,0).
u1=P-A=(-2,0,2), u2=P-B=(1,-2,2), u3=P-C=(1,2,2);  a u1+b u2+c u3=(0,0,12) -> a=b=c=2.
Pies alineados A'=(-1,0,0): u1'=(1,0,2) = (u2+u3)/2 -> rango 2; (0,0,12) fuera del plano 2x-z=0.

Render (vertical 1080x1920, 30 fps):
    manim -p t1_short_c_tripode.py ShortC_Tripode
Sin textos (solo el 3D, para usarlo como clip): SIN_HUD=1 (Windows cmd: set SIN_HUD=1)
Borrador rápido:
    manim -p -ql t1_short_c_tripode.py ShortC_Tripode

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

P = np.array([0.0, 0.0, 2.0])
PEUS = [np.array([2.0, 0.0, 0.0]), np.array([-1.0, 2.0, 0.0]), np.array([-1.0, -2.0, 0.0])]
PEU_A_ALINEAT = np.array([-1.0, 0.0, 0.0])
COLORS_POTA = [CIAN, MAGENTA, VERD]


class ShortC_Tripode(ThreeDScene):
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

    def fletxa(self, axes, vec, color, origen=ORIGIN, gruix=0.035):
        start = axes.c2p(*origen)
        end = axes.c2p(*(np.array(origen) + vec))
        return Arrow3D(start=start, end=end, color=color, thickness=gruix,
                       height=0.3, base_radius=0.1, resolution=12)

    def mobil(self, axes):
        """Móvil en vertical encima del trípode (caja negra con pantalla)."""
        u = axes.x_axis.get_unit_size()
        caja = Prism(dimensions=[0.12 * u, 0.62 * u, 1.1 * u], fill_opacity=1, stroke_width=0)
        caja.set_color("#111827")
        pantalla = Prism(dimensions=[0.02 * u, 0.54 * u, 0.98 * u], fill_opacity=1, stroke_width=0)
        pantalla.set_color(CIAN).set_opacity(0.8)
        pantalla.next_to(caja, LEFT, buff=0)
        m = VGroup(caja, pantalla)
        m.move_to(axes.c2p(*(P + np.array([0, 0, 0.62]))))
        return m

    def pota(self, axes, peu, color):
        return Line3D(axes.c2p(*peu), axes.c2p(*P), color=color, thickness=0.07, resolution=10)

    def construct(self):
        axes = ThreeDAxes(
            x_range=[-3, 3, 1], y_range=[-3, 3, 1], z_range=[0, 3.5, 1],
            x_length=6.0, y_length=6.0, z_length=3.5,
            axis_config={"color": GRIS, "stroke_width": 1.5, "include_tip": False},
        )
        axes.shift(IN * 3.0)  # baja la escena en pantalla (eje z del mundo)
        terra = Surface(
            lambda s, t: axes.c2p(s, t, 0), u_range=[-3, 3], v_range=[-3, 3],
            resolution=(12, 12), fill_opacity=0.25, stroke_width=0.5, stroke_color="#334155",
            checkerboard_colors=["#1E293B", "#0F172A"],
        )
        self.set_camera_orientation(phi=72 * DEGREES, theta=-60 * DEGREES, zoom=1.15)

        peu_a = ValueTracker(0.0)  # 0 -> peu A normal, 1 -> peu A alineat

        def peu_a_pos():
            return (1 - peu_a.get_value()) * PEUS[0] + peu_a.get_value() * PEU_A_ALINEAT

        pota_a = always_redraw(lambda: self.pota(axes, peu_a_pos(), CIAN))
        pota_b = self.pota(axes, PEUS[1], MAGENTA)
        pota_c = self.pota(axes, PEUS[2], VERD)
        tripode = VGroup(pota_b, pota_c)
        nus = Sphere(center=axes.c2p(*P), radius=0.14, resolution=(12, 12)).set_color(BLANC)
        mobil = self.mobil(axes)
        nus = VGroup(nus, mobil)
        pes = self.fletxa(axes, np.array([0, 0, -0.9]), VERMELL, origen=P + np.array([0, 0, 2.1]),
                          gruix=0.05)
        lab_w = MathTex(r"\vec W", color=VERMELL, font_size=56)
        lab_w.move_to(axes.c2p(0, 1.0, 3.7))
        lab_w.set_stroke("#000000", width=4, background=True)

        # ---------------- 0.0 – 2.5 s · HOOK: el trípode cae ----------------
        h1 = self.hud("El trípode de tu móvil… se CAE", VERMELL, 54, 6.4)
        h2 = self.hud("y el álgebra lo sabía", BLANC, 46, 5.5)
        self.fixa(h1, h2)
        self.add(axes, terra, pota_a, tripode, nus)
        self.play(FadeIn(h1), peu_a.animate.set_value(1.0), run_time=1.0)
        cos_caient = VGroup(pota_b, pota_c, nus)
        self.remove(pota_a)
        pota_a_fixa = self.pota(axes, PEU_A_ALINEAT, CIAN)
        cos_caient.add(pota_a_fixa)
        eix = axes.c2p(-1, 1, 0) - axes.c2p(-1, 0, 0)
        self.play(Rotate(cos_caient, angle=60 * DEGREES, axis=eix, about_point=axes.c2p(-1, 0, 0)),
                  FadeIn(h2), run_time=1.3, rate_func=rush_into)
        self.sync(2.5)

        # ---------------- 2.5 – 9.0 s · Reset: 3 patas = 3 vectores ----------------
        self.play(FadeOut(cos_caient), FadeOut(h1), FadeOut(h2), run_time=0.4)
        peu_a.set_value(0.0)
        pota_b = self.pota(axes, PEUS[1], MAGENTA)
        pota_c = self.pota(axes, PEUS[2], VERD)
        nus = Sphere(center=axes.c2p(*P), radius=0.14, resolution=(12, 12)).set_color(BLANC)
        nus = VGroup(nus, self.mobil(axes))
        t1 = self.hud("3 patas = 3 vectores de ℝ³", BLANC, 50, 6.4)
        vecs = MathTex(r"\vec u_1=(-2,0,2)\quad \vec u_2=(1,-2,2)\quad \vec u_3=(1,2,2)",
                       font_size=40, color=BLANC).move_to(UP * 5.5)
        vecs[0][0:3].set_color(CIAN)
        self.fixa(t1, vecs)
        self.play(FadeIn(pota_a), FadeIn(pota_b), FadeIn(pota_c), FadeIn(nus), FadeIn(t1),
                  run_time=1.0)
        self.play(Write(vecs), run_time=1.6)
        self.play(GrowFromPoint(pes, axes.c2p(*(P + np.array([0, 0, 2.1])))), FadeIn(lab_w),
                  run_time=0.8)
        self.add_fixed_orientation_mobjects(lab_w)
        self.begin_ambient_camera_rotation(rate=0.3)
        self.sync(9.0)
        self.stop_ambient_camera_rotation()

        # ---------------- 9.0 – 21.0 s · Equilibrio = combinación lineal ----------------
        self.play(FadeOut(t1), FadeOut(vecs), run_time=0.4)
        t2 = self.hud("Equilibrio = combinación lineal", GROC, 48, 6.4)
        eq = MathTex(r"a\,\vec u_1+b\,\vec u_2+c\,\vec u_3=(0,0,12)", font_size=52, color=BLANC)
        eq.move_to(UP * 5.5)
        self.fixa(t2, eq)
        self.play(FadeIn(t2), Write(eq), run_time=1.6)
        self.sync(13.0)
        pasos = MathTex(r"y:\ b=c\qquad x:\ a=b\qquad z:\ 6a=12", font_size=48,
                        color=BLANC).move_to(UP * 4.6)
        self.fixa(pasos)
        self.play(Write(pasos), run_time=2.0)
        sol = MathTex(r"a=b=c=2", font_size=72, color=GROC).move_to(UP * 3.7)
        self.fixa(sol)
        self.play(Write(sol), run_time=0.8)
        # fuerzas de cada pata en el nudo (2·u_i escaladas 0.35)
        forces = VGroup(*[
            self.fletxa(axes, 0.35 * 2 * (P - peu), col, origen=P)
            for peu, col in zip(PEUS, COLORS_POTA)
        ])
        self.play(LaggedStart(*[GrowFromPoint(f, axes.c2p(*P)) for f in forces], lag_ratio=0.3),
                  run_time=1.6)
        base_txt = self.hud("Son BASE de ℝ³ → aguanta cualquier carga", VERD, 40, 2.9)
        self.fixa(base_txt)
        self.play(FadeIn(base_txt), run_time=0.6)
        self.move_camera(phi=60 * DEGREES, theta=-20 * DEGREES, zoom=1.2, run_time=2.0)
        self.sync(21.0)

        # ---------------- 21.0 – 33.0 s · Pies alineados ----------------
        self.play(FadeOut(t2), FadeOut(eq), FadeOut(pasos), FadeOut(sol), FadeOut(base_txt), FadeOut(forces),
                  run_time=0.5)
        t3 = self.hud("Ahora alineo los pies…", TARONJA, 52, 6.4)
        self.fixa(t3)
        self.play(FadeIn(t3), run_time=0.4)
        guia = DashedLine(axes.c2p(-1, -2.8, 0), axes.c2p(-1, 2.8, 0), color=TARONJA,
                          dash_length=0.15)
        self.play(Create(guia), run_time=0.6)
        self.play(peu_a.animate.set_value(1.0), run_time=2.0)
        pla_potes = Surface(
            lambda s, t: axes.c2p(-1 + s, t, 2 * s), u_range=[0, 1.2], v_range=[-2.6, 2.6],
            resolution=(6, 10), fill_opacity=0.3, stroke_width=0.5, stroke_color=TARONJA,
            checkerboard_colors=[TARONJA, "#9A3412"],
        )
        self.play(Create(pla_potes), run_time=1.2)
        t4 = self.hud("Las 3 patas en un mismo PLANO", TARONJA, 46, 5.5)
        self.fixa(t4)
        self.play(FadeIn(t4), run_time=0.5)
        # [CÀMARA: de canto al plano de las patas]
        # mirando a lo largo del eje y (que está contenido en el plano 2(x+1)=z)
        self.move_camera(phi=90 * DEGREES, theta=-90 * DEGREES, zoom=1.2, run_time=2.2)
        self.sync(31.0)
        self.move_camera(phi=70 * DEGREES, theta=-55 * DEGREES, zoom=1.15, run_time=1.6)
        self.sync(33.0)

        # ---------------- 33.0 – 45.0 s · Truco de cabeza: ¿uno es la media de otros? ----------------
        self.play(FadeOut(t3), FadeOut(t4), run_time=0.4)
        t5 = self.hud("Truco: ¿uno es mezcla de los otros?", GROC, 46, 6.4)
        nous = MathTex(r"\vec u_1{}'=(1,0,2)\quad \vec u_2=(1,-2,2)\quad \vec u_3=(1,2,2)",
                       font_size=44, color=BLANC).move_to(UP * 5.5)
        self.fixa(t5, nous)
        self.play(FadeIn(t5), Write(nous), run_time=1.4)
        suma = MathTex(r"\vec u_2+\vec u_3=(2,0,4)", font_size=56, color=BLANC).move_to(UP * 4.6)
        self.fixa(suma)
        self.play(Write(suma), run_time=1.2)
        self.sync(37.5)
        mitad = MathTex(r"\tfrac12(2,0,4)=(1,0,2)=\vec u_1{}'", font_size=56, color=GROC).move_to(UP * 3.8)
        self.fixa(mitad)
        self.play(Write(mitad), run_time=1.2)
        self.sync(39.5)
        rang = MathTex(r"\text{rango}=2\ \Rightarrow\ (0,0,12)\notin\langle\vec u_1{}',\vec u_2,\vec u_3\rangle",
                       font_size=44, color=VERMELL).move_to(UP * 3.0)
        self.fixa(rang)
        self.play(Write(rang), run_time=1.4)
        incompat = self.hud("Sistema incompatible → ¡se cae!", VERMELL, 44, 2.3)
        self.fixa(incompat)
        self.play(FadeIn(incompat), run_time=0.4)
        gauss = VGroup(nous, suma, mitad)
        fila0 = VGroup()
        cos = VGroup(pota_b, pota_c, nus, pes, lab_w)
        self.remove(pota_a)
        pota_a_fixa = self.pota(axes, PEU_A_ALINEAT, CIAN)
        cos.add(pota_a_fixa)
        self.play(Rotate(cos, angle=60 * DEGREES, axis=eix, about_point=axes.c2p(-1, 0, 0)),
                  run_time=1.6, rate_func=rush_into)
        self.sync(45.0)

        # ---------------- 45.0 – 57.0 s · Aplicación + PARA EL EXAMEN ----------------
        self.play(FadeOut(t5), FadeOut(gauss), FadeOut(fila0), FadeOut(rang), FadeOut(incompat),
                  FadeOut(cos), FadeOut(pla_potes), FadeOut(guia), run_time=0.6)
        pota_a2 = self.pota(axes, PEUS[0], CIAN)
        pota_b2 = self.pota(axes, PEUS[1], MAGENTA)
        pota_c2 = self.pota(axes, PEUS[2], VERD)
        nus2 = Sphere(center=axes.c2p(*P), radius=0.14, resolution=(12, 12)).set_color(BLANC)
        nus2 = VGroup(nus2, self.mobil(axes))
        self.play(FadeIn(pota_a2), FadeIn(pota_b2), FadeIn(pota_c2), FadeIn(nus2), run_time=0.6)
        app = self.hud("Grúas, torres, cerchas: misma idea", CIAN, 42, 6.4)
        self.fixa(app)
        self.play(FadeIn(app), run_time=0.5)
        self.begin_ambient_camera_rotation(rate=0.4)
        self.sync(50.0)
        self.play(FadeOut(app), run_time=0.3)
        resum = VGroup(
            Text("PARA EL EXAMEN", font=FONT, weight=BOLD, font_size=46, color=GROC),
            Text("¿v ∈ ⟨u₁,u₂,u₃⟩? = ¿tiene solución el sistema?", font=FONT, font_size=30,
                 color=BLANC),
            Text("Busca si uno es suma/media de otros", font=FONT, font_size=32, color=CIAN),
            Text("(en el examen: filas + Gauss)", font=FONT, font_size=30, color=CIAN),
            Text("3 vectores l.i. en ℝ³ = base", font=FONT, weight=BOLD, font_size=32, color=VERD),
        ).arrange(DOWN, buff=0.26)
        targeta = self.caixa(resum, GROC).move_to(UP * 4.8)
        self.fixa(targeta)
        self.play(FadeIn(targeta, shift=UP * 0.4), run_time=0.8)
        self.sync(56.5)
        self.stop_ambient_camera_rotation()
        self.wait(0.5)
