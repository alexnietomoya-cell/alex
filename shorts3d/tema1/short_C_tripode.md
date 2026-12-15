# Tema 1 · Short C · Aplicación real / truco rápido: «Por qué el trípode de tu móvil no se cae (y cuándo sí)»

Formato 9:16 (1080×1920), 57 s, narración en castellano. Archivos: `manim/t1_short_c_tripode.py` y `webgl/t1_short_c_tripode.html`.

## 1. Concepto 3D y retención

**Subtema del temario.** Tema 1: combinación lineal, ¿v ∈ ⟨S⟩?, independencia, base de ℝ³ y rango. Enlaza con Rouché-Frobenius del Tema 2 sin necesitarlo.

**Fuente.** Modelo propio con números enteros comprobados (no sale de los apuntes): vértice P = (0,0,2), pies A = (2,0,0), B = (−1,2,0), C = (−1,−2,0), peso 12 (unidades arbitrarias; en el vídeo no se dan kN para no complicar). Todas las cuentas del vídeo se hacen de cabeza. Simplificación: patas articuladas en los extremos (solo transmiten fuerza a lo largo de su eje), como en una cercha.

**Metáfora visual 3D.** «Cada pata empuja en su dirección»: las patas son tres vectores; aguantar el peso es escribir el peso como combinación lineal de ellos. Si los pies se alinean, las tres patas caen en una misma lámina y ya no pueden empujar fuera de ella: el peso no está en el subespacio generado y el trípode vuelca.

**3 variantes de hook (0–2,5 s):**

1. **Choque visual (cotidiano).** El trípode con el móvil encima: un pie se desliza hasta ponerse en fila con los otros dos y todo vuelca: «El trípode de tu móvil… se CAE».
2. **Error de examen.** «Tres vectores distintos en ℝ³ no son siempre una base. Este trípode lo demuestra a lo bestia.»
3. **Curiosidad.** «¿Por qué todos los trípodes tienen los pies en triángulo y nunca en fila?»

La versión montada en el código es la 1 (choque visual); las otras dos sirven para un test A/B cambiando solo la primera frase de voz y el rótulo.

## 2. Guion de voz en off literal

136 palabras habladas en 57 s (≈ 2.4 palabras/s). Con `es-ES-AlvaroNeural` cuadra a velocidad +8 % a +12 %; si al generar el audio sobra o falta tiempo, ajusta `rate` antes que recortar texto. Las pausas van entre corchetes y **no se leen**.

**[00,0 – 02,5 s]** [CÁMARA: plano medio, el trípode vuelca]  
El trípode de tu móvil… se va a caer. [PAUSA 0.2s] Y el álgebra lo sabía.

**[02,5 – 09,0 s]** [CÁMARA: órbita 40° alrededor del trípode]  
Cada pata es un vector de erre tres. Arriba, el peso: doce.

**[09,0 – 21,0 s]** [CÁMARA: sube a phi 60°, zoom suave]  
Para aguantar, las patas compensan el peso. [PAUSA 0.3s] En y: b igual a c. En x: a igual a b. Y en z: seis a igual a doce. [PAUSA 0.3s] Valen dos. Son una base: aguantan cualquier carga.

**[21,0 – 33,0 s]** [CÁMARA: de canto, mirando a lo largo de la fila de pies]  
Ahora pon los tres pies en fila. [PAUSA 0.4s] Las tres patas quedan en el mismo plano. [CÁMARA: se pone de canto] De canto, son una lámina.

**[33,0 – 45,0 s]** [CÁMARA: fija, el trípode vuelca]  
Truco de cabeza: suma las dos patas de los lados: dos, cero, cuatro. La mitad: uno, cero, dos… ¡es la tercera! Rango dos: el peso no cabe. Sistema incompatible… y se cae.

**[45,0 – 57,0 s]** [CÁMARA: órbita 70°, tarjeta fija]  
Grúas, torres, estructuras de barras: la misma idea. Para el examen: ¿un vector está en el generado? Mira si el sistema tiene solución.

**Texto limpio para TTS** (sin marcas):

```text
El trípode de tu móvil… se va a caer. Y el álgebra lo sabía.
Cada pata es un vector de erre tres. Arriba, el peso: doce.
Para aguantar, las patas compensan el peso. En y: b igual a c. En x: a igual a b. Y en z: seis a igual a doce. Valen dos. Son una base: aguantan cualquier carga.
Ahora pon los tres pies en fila. Las tres patas quedan en el mismo plano. De canto, son una lámina.
Truco de cabeza: suma las dos patas de los lados: dos, cero, cuatro. La mitad: uno, cero, dos… ¡es la tercera! Rango dos: el peso no cabe. Sistema incompatible… y se cae.
Grúas, torres, estructuras de barras: la misma idea. Para el examen: ¿un vector está en el generado? Mira si el sistema tiene solución.
```

## 3. Storyboard 3D y dirección de arte

Estética: fondo oscuro `#0B0F1A` con neón (cian `#22D3EE`, magenta `#F472B6`, amarillo `#FACC15`, verde `#4ADE80`, rojo `#F87171`). Zona segura: textos entre el 5 % y el 30 % superior; el 25 % inferior queda libre para los subtítulos del pipeline y la interfaz de TikTok.

| Tiempo | Objetos 3D | Cámara | Luz / color | HUD fijo | SFX |
|---|---|---|---|---|---|
| 0–2,5 s | Trípode (patas cian, magenta, verde) con un móvil encima; el pie A se alinea y todo vuelca | phi 72°, theta −60°, órbita 15° | Fondo oscuro, suelo con cuadrícula | «El trípode de tu móvil… se CAE / y el álgebra lo sabía» | Crujido + golpe al caer |
| 2,5–9 s | Trípode reconstruido; flecha roja del peso (12) sobre el móvil | Órbita 40° | Rojo para el peso | «3 patas = 3 vectores de ℝ³» + u₁, u₂, u₃ | Clic metálico al aparecer cada pata |
| 9–21 s | Flechas de fuerza de cada pata en el nudo (2·uᵢ, escaladas) | Sube a phi 60°, zoom suave | Fuerzas del color de su pata | a u₁ + b u₂ + c u₃ = (0,0,12); y: b = c, x: a = b, z: 6a = 12 → a = b = c = 2 + «Son BASE de ℝ³ → aguanta cualquier carga» | Pop por fuerza, ding en la solución |
| 21–33 s | Línea guía naranja en x = −1; el pie A se desliza hasta ella; aparece el plano naranja que contiene las tres patas | De canto mirando a lo largo de la línea de pies (phi 90°, theta −90°): las patas son una lámina | Naranja de aviso | «Ahora alineo los pies…» + «Las 3 patas en un mismo PLANO» | Arrastre de metal + tensión creciente |
| 33–45 s | Cuentas de cabeza en pantalla; el trípode vuelca al final | Fija en 3/4 | Amarillo para el «¡es la tercera!», rojo para el rango | «Truco: ¿uno es mezcla de los otros?» + u₂+u₃ = (2,0,4), su mitad (1,0,2) = u₁′ + rango 2 ⇒ (0,0,12) ∉ ⟨…⟩ + «Sistema incompatible → ¡se cae!» | Tic por paso, buzzer + caída |
| 45–50 s | Trípode correcto de nuevo, girando | Órbita rápida 40° | Cian | «Grúas, torres, cerchas: misma idea» | Riser |
| 50–57 s | Trípode girando | Órbita lenta | Tarjeta amarilla | Tarjeta «PARA EL EXAMEN» | Ding final |

## 4. Desarrollo matemático en LaTeX

**Patas como vectores (del pie al vértice)**

```latex
\vec u_1=P-A=(-2,0,2),\quad \vec u_2=P-B=(1,-2,2),\quad \vec u_3=P-C=(1,2,2)
```

**Equilibrio del nudo = combinación lineal**

```latex
a\,\vec u_1+b\,\vec u_2+c\,\vec u_3=(0,0,12)
```

**Sistema**

```latex
\begin{cases}-2a+b+c=0\\ -2b+2c=0\\ 2a+2b+2c=12\end{cases}\Rightarrow b=c,\ a=b,\ 6a=12\Rightarrow a=b=c=2
```

**Sistema resuelto de cabeza (como en el vídeo)**

```latex
y:\ -2b+2c=0\Rightarrow b=c;\quad x:\ -2a+b+c=0\Rightarrow a=b;\quad z:\ 6a=12\Rightarrow a=2
```

**Fuerza real en cada pata (compresión, para quien lo quiera en el post)**

```latex
N_i=\lambda_i\lVert\vec u_i\rVert:\quad N_1=2\sqrt8\approx5{,}66,\quad N_2=N_3=2\cdot3=6
```

**Base de ℝ³ (Gauss por filas)**

```latex
\begin{pmatrix}-2&0&2\\1&-2&2\\1&2&2\end{pmatrix}\sim\begin{pmatrix}1&-2&2\\0&4&0\\0&-4&6\end{pmatrix}\sim\begin{pmatrix}1&-2&2\\0&4&0\\0&0&6\end{pmatrix}\Rightarrow \operatorname{rang}=3
```

**Pies alineados: A' = (−1,0,0)**

```latex
\vec u_1{}'=P-A'=(1,0,2)=\tfrac12(\vec u_2+\vec u_3)
```

**Para el examen: lo mismo con filas + Gauss (no sale en el vídeo)**

```latex
\begin{pmatrix}1&0&2\\1&-2&2\\1&2&2\end{pmatrix}\xrightarrow[f_3-f_1]{f_2-f_1}\begin{pmatrix}1&0&2\\0&-2&0\\0&2&0\end{pmatrix}\xrightarrow{f_3+f_2}\begin{pmatrix}1&0&2\\0&-2&0\\0&0&0\end{pmatrix}\Rightarrow\operatorname{rang}=2
```

**Plano que contiene las tres direcciones**

```latex
\langle\vec u_1{}',\vec u_2,\vec u_3\rangle:\ 2x-z=0
```

**El peso no está en el subespacio**

```latex
(0,0,12):\ 2\cdot0-12=-12\neq0\Rightarrow(0,0,12)\notin\langle\vec u_1{}',\vec u_2,\vec u_3\rangle\Rightarrow\text{sistema incompatible}
```

**Regla para el examen**

```latex
\vec v\in\langle\vec u_1,\dots,\vec u_m\rangle\iff \exists\,\lambda_i:\ \textstyle\sum\lambda_i\vec u_i=\vec v\iff \operatorname{rang}(\vec u_1,\dots,\vec u_m)=\operatorname{rang}(\vec u_1,\dots,\vec u_m,\vec v)
```

## 5. Código 3D completo (Manim `ThreeDScene`)

Render final: `manim t1_short_c_tripode.py ShortC_Tripode` (1080×1920, 30 fps; el archivo ya fija la resolución). Borrador rápido: `manim -ql t1_short_c_tripode.py ShortC_Tripode`.

```python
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
```

## 6. Escena 3D interactiva (HTML + Three.js)

Abre el archivo con doble clic (necesita internet para cargar Three.js y KaTeX desde jsDelivr). Controles: espacio = pausa, R = reiniciar, B = fondo oscuro/croma verde, H = ocultar la interfaz para grabar, C = subtítulos del guion, ratón = órbita (desactiva la cámara automática; el botón 🎥 la recupera). Parámetros de URL: `?bg=chroma`, `?rec=1`, `?t=20`, `?loop=0`.

Para grabar a 60 fps: maximiza la ventana en una pantalla vertical o con la ventana alta, pulsa H y graba con OBS (captura de ventana, 60 fps). El lienzo siempre mantiene 9:16.

```html
<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Tema 1 · Short C · Por qué el trípode de tu móvil no se cae (y cuándo sí)</title>
<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/katex.min.css">
<script src="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/katex.min.js"></script>
<script type="importmap">
{ "imports": {
  "three": "https://cdn.jsdelivr.net/npm/three@0.170.0/build/three.module.js",
  "three/addons/": "https://cdn.jsdelivr.net/npm/three@0.170.0/examples/jsm/"
} }
</script>
<style>
  :root { --bg: #0B0F1A; }
  html, body { margin: 0; height: 100%; background: #05070d; overflow: hidden;
    font-family: "Inter", "DejaVu Sans", "Segoe UI", Arial, sans-serif; }
  #stage { position: absolute; left: 50%; top: 50%; transform: translate(-50%, -50%);
    aspect-ratio: 9 / 16; height: 100vh; max-width: 100vw; background: var(--bg); overflow: hidden; }
  @media (max-aspect-ratio: 9/16) { #stage { width: 100vw; height: auto; } }
  #stage canvas { position: absolute; inset: 0; width: 100% !important; height: 100% !important; display: block; }
  .hud { position: absolute; left: 4%; right: 4%; text-align: center; pointer-events: none;
    color: #F8FAFC; font-weight: 800; text-shadow: 0 0 0.35em #000, 0 0 0.12em #000;
    transition: opacity .35s ease, transform .35s ease; }
  #title { top: 5.5%; font-size: calc(var(--u) * 3.9); line-height: 1.15; white-space: nowrap; }
  #formula { top: 12.5%; font-size: calc(var(--u) * 3.3); white-space: nowrap; }
  #note { top: 24%; font-size: calc(var(--u) * 2.7); color: #94A3B8; white-space: nowrap; }
  #caption { bottom: 17%; font-size: calc(var(--u) * 4.2); color: #fff; font-weight: 900;
    -webkit-text-stroke: calc(var(--u) * .12) #000; display: none; }
  #card { top: 7%; left: 8%; right: 8%; padding: calc(var(--u)*2.4); border: calc(var(--u)*.45) solid #FACC15;
    border-radius: calc(var(--u)*2); background: rgba(11,15,26,.88); font-size: calc(var(--u)*2.8);
    line-height: 1.45; opacity: 0; }
  #card b.t { display: block; color: #FACC15; font-size: 1.25em; margin-bottom: .2em; }
  .hidden { opacity: 0 !important; transform: translateY(-0.6em); }
  #ui { position: fixed; left: 10px; bottom: 10px; display: flex; gap: 6px; flex-wrap: wrap;
    align-items: center; z-index: 10; font-size: 13px; color: #cbd5e1; max-width: 96vw; }
  #ui button { background: #1e293b; color: #f8fafc; border: 1px solid #334155; border-radius: 8px;
    padding: 6px 10px; cursor: pointer; font: inherit; }
  #ui button:hover { background: #334155; }
  #ui input[type=range] { width: 220px; }
  #time { min-width: 64px; font-variant-numeric: tabular-nums; }
  body.rec #ui { display: none; }
  body.chroma #stage { --bg: #00FF00; }
</style>
</head>
<body>
<div id="stage">
  <div id="title" class="hud hidden"></div>
  <div id="formula" class="hud hidden"></div>
  <div id="note" class="hud hidden"></div>
  <div id="card" class="hud"></div>
  <div id="caption" class="hud"></div>
</div>
<div id="ui">
  <button id="bPlay">⏸ Pausa</button>
  <button id="bRestart">⏮ Reiniciar</button>
  <button id="bBg">🟩 Fondo croma</button>
  <button id="bCam">🎥 Cámara auto: ON</button>
  <button id="bCap">💬 Subtítulos guion</button>
  <button id="bHide">🙈 Ocultar UI (H)</button>
  <input id="slider" type="range" min="0" max="57" step="0.01" value="0">
  <span id="time">0.0 s</span>
</div>

<script type="module">
import * as THREE from "three";
import { OrbitControls } from "three/addons/controls/OrbitControls.js";

// =====================================================================
// MOTOR COMÚN (escena 9:16, ejes, vectores, planos, línea de tiempo)
// =====================================================================
const DURATION = 57;
const stage = document.getElementById("stage");
const params = new URLSearchParams(location.search);

const renderer = new THREE.WebGLRenderer({ antialias: true, preserveDrawingBuffer: true });
renderer.setPixelRatio(Math.min(window.devicePixelRatio, 2));
stage.prepend(renderer.domElement);

const scene = new THREE.Scene();
const BG_DARK = new THREE.Color("#0B0F1A"), BG_CHROMA = new THREE.Color("#00FF00");
scene.background = BG_DARK.clone();
scene.fog = new THREE.Fog(0x0B0F1A, 26, 60);

const camera = new THREE.PerspectiveCamera(38, 9 / 16, 0.1, 200);
camera.up.set(0, 0, 1);                       // eje z hacia arriba, como en matemáticas
const controls = new OrbitControls(camera, renderer.domElement);
controls.enableDamping = true;
controls.target.set(0, 0, 0);

// Luces
scene.add(new THREE.AmbientLight(0xffffff, 0.55));
const key = new THREE.DirectionalLight(0xffffff, 1.6); key.position.set(6, -8, 12); scene.add(key);
const neon1 = new THREE.PointLight(0x22d3ee, 40, 40); neon1.position.set(-8, 6, 6); scene.add(neon1);
const neon2 = new THREE.PointLight(0xf472b6, 40, 40); neon2.position.set(8, 6, -4); scene.add(neon2);

// Rejilla del plano z = 0
const grid = new THREE.GridHelper(16, 16, 0x334155, 0x1e293b);
grid.rotation.x = Math.PI / 2; scene.add(grid);

const V = (x, y, z) => new THREE.Vector3(x, y, z);
const COL = { cian: 0x22d3ee, magenta: 0xf472b6, groc: 0xfacc15, verd: 0x4ade80, vermell: 0xf87171,
  taronja: 0xfb923c, blanc: 0xf8fafc, gris: 0x94a3b8, blau: 0x60a5fa, lila: 0x7c3aed };

function mat(color, opacity = 1, emissive = 0.35) {
  return new THREE.MeshStandardMaterial({ color, emissive: color, emissiveIntensity: emissive,
    roughness: 0.35, metalness: 0.1, transparent: opacity < 1, opacity, side: THREE.DoubleSide,
    depthWrite: opacity >= 1 });
}

// Ejes con flecha
function axis(dir, len, color) {
  const g = new THREE.Group();
  const m = new THREE.LineBasicMaterial({ color });
  const geo = new THREE.BufferGeometry().setFromPoints([dir.clone().multiplyScalar(-len), dir.clone().multiplyScalar(len)]);
  g.add(new THREE.Line(geo, m));
  const cone = new THREE.Mesh(new THREE.ConeGeometry(0.09, 0.3, 16), mat(color, 1, 0.2));
  cone.position.copy(dir.clone().multiplyScalar(len));
  cone.quaternion.setFromUnitVectors(V(0, 1, 0), dir.clone().normalize());
  g.add(cone);
  return g;
}
const axesGroup = new THREE.Group();
axesGroup.add(axis(V(1, 0, 0), 5.5, COL.gris), axis(V(0, 1, 0), 5.5, COL.gris), axis(V(0, 0, 1), 4.5, COL.gris));
scene.add(axesGroup);

// Etiquetas 2D que siguen a un punto 3D
const labels = [];
function label(html, color = "#fff") {
  const el = document.createElement("div");
  el.className = "hud"; el.style.left = "0"; el.style.right = "auto"; el.style.top = "0";
  el.style.fontSize = "calc(var(--u) * 3.6)"; el.style.color = color; el.style.transform = "translate(-50%,-50%)";
  el.style.transition = "opacity .3s"; el.innerHTML = html; stage.appendChild(el);
  const o = { el, pos: V(0, 0, 0), visible: false }; labels.push(o); return o;
}
function updateLabels() {
  const w = stage.clientWidth, h = stage.clientHeight;
  for (const l of labels) {
    const p = l.pos.clone().project(camera);
    l.el.style.left = ((p.x + 1) / 2 * w) + "px";
    l.el.style.top = ((1 - p.y) / 2 * h) + "px";
    l.el.style.opacity = (l.visible && p.z < 1) ? 1 : 0;
  }
}

// Vector 3D (cilindro + cono) actualizable
function arrow(color, radius = 0.06) {
  const g = new THREE.Group();
  const shaft = new THREE.Mesh(new THREE.CylinderGeometry(radius, radius, 1, 20), mat(color));
  const head = new THREE.Mesh(new THREE.ConeGeometry(radius * 2.6, 0.34, 24), mat(color));
  g.add(shaft, head); scene.add(g);
  g.userData.set = (from, vec, s = 1) => {
    const v = vec.clone().multiplyScalar(s); const L = v.length();
    g.visible = L > 0.02;
    if (!g.visible) return;
    const dir = v.clone().normalize();
    const hl = Math.min(0.34, L * 0.45);
    shaft.scale.set(1, Math.max(L - hl, 0.001), 1);
    shaft.position.copy(dir.clone().multiplyScalar((L - hl) / 2));
    head.scale.set(1, hl / 0.34, 1);
    head.position.copy(dir.clone().multiplyScalar(L - hl / 2));
    shaft.quaternion.setFromUnitVectors(V(0, 1, 0), dir);
    head.quaternion.copy(shaft.quaternion);
    g.position.copy(from);
  };
  g.visible = false;
  return g;
}

// Barra / recta entre dos puntos
function bar(color, radius = 0.03, opacity = 1) {
  const m = new THREE.Mesh(new THREE.CylinderGeometry(radius, radius, 1, 16), mat(color, opacity));
  scene.add(m); m.visible = false;
  m.userData.set = (a, b) => {
    const d = b.clone().sub(a); const L = d.length();
    m.visible = L > 0.01; if (!m.visible) return;
    m.scale.set(1, L, 1); m.position.copy(a.clone().add(b).multiplyScalar(0.5));
    m.quaternion.setFromUnitVectors(V(0, 1, 0), d.normalize());
  };
  return m;
}

// Plano generado por a y b (paralelogramo s·a + t·b), con malla de líneas
function planeAB(color, opacity = 0.32) {
  const g = new THREE.Group();
  const geo = new THREE.PlaneGeometry(1, 1, 10, 10);
  const mesh = new THREE.Mesh(geo, mat(color, opacity, 0.5));
  const wire = new THREE.LineSegments(new THREE.EdgesGeometry(new THREE.PlaneGeometry(1, 1, 1, 1)),
    new THREE.LineBasicMaterial({ color, transparent: true, opacity: 0.9 }));
  const lines = new THREE.LineSegments(new THREE.WireframeGeometry(new THREE.PlaneGeometry(1, 1, 8, 8)),
    new THREE.LineBasicMaterial({ color, transparent: true, opacity: 0.25 }));
  g.add(mesh, wire, lines); scene.add(g); g.visible = false;
  g.userData.mats = [mesh.material, wire.material, lines.material];
  g.userData.set = (a, b, sa = 2.5, sb = 2.5, center = V(0, 0, 0)) => {
    // matriz afín: columnas = 2·sa·a, 2·sb·b, normal
    const n = a.clone().cross(b).normalize();
    const m4 = new THREE.Matrix4().makeBasis(a.clone().multiplyScalar(2 * sa), b.clone().multiplyScalar(2 * sb), n);
    m4.setPosition(center);
    g.matrixAutoUpdate = false; g.matrix.copy(m4); g.matrixWorldNeedsUpdate = true;
  };
  g.userData.opacity = (k) => { const ms = g.userData.mats; ms[0].opacity = opacity * k; ms[1].opacity = 0.9 * k; ms[2].opacity = 0.25 * k; g.visible = k > 0.01; };
  return g;
}
function planeN(color, opacity = 0.32) {
  const p = planeAB(color, opacity);
  p.userData.setN = (n, R = 3, center = V(0, 0, 0)) => {
    n = n.clone().normalize();
    const aux = Math.abs(n.z) < 0.9 ? V(0, 0, 1) : V(1, 0, 0);
    const a = n.clone().cross(aux).normalize(); const b = n.clone().cross(a);
    p.userData.set(a, b, R, R, center);
  };
  return p;
}

// ---------------- Utilidades de tiempo ----------------
const clamp01 = (x) => Math.max(0, Math.min(1, x));
const smooth = (x) => { x = clamp01(x); return x * x * (3 - 2 * x); };
const ramp = (t, a, b) => smooth((t - a) / (b - a));          // 0 -> 1 entre a y b
const win = (t, a, b, f = 0.35) => Math.min(ramp(t, a, a + f), 1 - ramp(t, b - f, b)); // ventana visible
const lerp = (a, b, k) => a + (b - a) * k;

// Cámara por fotogramas clave (phi = polar desde +z, theta = azimut, r = distancia)
function camAt(keys, t) {
  let i = 0; while (i < keys.length - 1 && t > keys[i + 1].t) i++;
  const A = keys[i], B = keys[Math.min(i + 1, keys.length - 1)];
  const k = B.t === A.t ? 1 : smooth((t - A.t) / (B.t - A.t));
  return { phi: lerp(A.phi, B.phi, k), theta: lerp(A.theta, B.theta, k), r: lerp(A.r, B.r, k),
    target: V(lerp(A.tx || 0, B.tx || 0, k), lerp(A.ty || 0, B.ty || 0, k), lerp(A.tz || 0, B.tz || 0, k)) };
}
function placeCamera(c) {
  const ph = THREE.MathUtils.degToRad(c.phi), th = THREE.MathUtils.degToRad(c.theta);
  camera.position.set(c.target.x + c.r * Math.sin(ph) * Math.cos(th), c.target.y + c.r * Math.sin(ph) * Math.sin(th),
    c.target.z + c.r * Math.cos(ph));
  controls.target.copy(c.target); camera.lookAt(c.target);
}

// ---------------- HUD ----------------
const elTitle = document.getElementById("title"), elFormula = document.getElementById("formula"),
  elNote = document.getElementById("note"), elCard = document.getElementById("card"), elCap = document.getElementById("caption");
const cache = new Map();
function tex(s) { if (!cache.has(s)) cache.set(s, katex.renderToString(s, { throwOnError: false, displayMode: false })); return cache.get(s); }
function setHUD(el, cue, kind) {
  const key = cue ? JSON.stringify(cue) : "";
  if (el.dataset.key === key) return;
  el.dataset.key = key;
  if (!cue) { el.classList.add("hidden"); return; }
  el.innerHTML = kind === "tex" ? tex(cue.text) : cue.text;
  el.style.color = cue.color || "#F8FAFC";
  el.classList.remove("hidden");
  fit(el); setTimeout(() => fit(el), 400);   // segundo ajuste cuando KaTeX ya tiene las fuentes
}
// reduce la letra hasta que el texto quepa en el ancho del 9:16
function fit(el) {
  el.style.fontSize = "";
  let fs = parseFloat(getComputedStyle(el).fontSize);
  while (el.scrollWidth > el.clientWidth + 1 && fs > 6) { fs *= 0.93; el.style.fontSize = fs + "px"; }
}
function activeCue(list, t) { return list.find((c) => t >= c.t0 && t < c.t1) || null; }

// =====================================================================
// ESCENA ESPECÍFICA DEL SHORT
// =====================================================================

const SC = 1.6;                                    // escala visual
const P = V(0, 0, 2), FEET = [V(2, 0, 0), V(-1, 2, 0), V(-1, -2, 0)], A_LINE = V(-1, 0, 0);
const legs = [bar(COL.cian, 0.09), bar(COL.magenta, 0.09), bar(COL.verd, 0.09)];
const knot = new THREE.Group(); scene.add(knot);
knot.add(new THREE.Mesh(new THREE.SphereGeometry(0.2, 24, 24), mat(COL.blanc)));
const phone = new THREE.Mesh(new THREE.BoxGeometry(0.16, 0.95, 1.75), mat(0x334155, 1, 0.15)); phone.position.set(0, 0, 1.05); knot.add(phone);
const screen = new THREE.Mesh(new THREE.BoxGeometry(0.03, 0.82, 1.58), mat(COL.cian, 1, 0.7)); screen.position.set(-0.09, 0, 1.05); knot.add(screen);
const screen2 = screen.clone(); screen2.position.x = 0.09; knot.add(screen2);
const footBalls = [0, 1, 2].map((i) => { const m = new THREE.Mesh(new THREE.SphereGeometry(0.13, 16, 16), mat([COL.cian, COL.magenta, COL.verd][i])); scene.add(m); return m; });
const weight = arrow(COL.vermell, 0.08);
const forces = [arrow(COL.cian, 0.05), arrow(COL.magenta, 0.05), arrow(COL.verd, 0.05)];
const legPlane = planeAB(COL.taronja, 0.3);
legPlane.userData.set(V(0, 1, 0).multiplyScalar(SC), V(1, 0, 2).normalize().multiplyScalar(SC), 2.6, 1.118, V(-0.5, 0, 1).multiplyScalar(SC));
const guide = bar(COL.taronja, 0.02, 0.8);
const lW = label("peso: 12", "#F87171");
axesGroup.visible = false;
const S = (v) => v.clone().multiplyScalar(SC);
const AXIS_DIR = V(0, 1, 0);

function fallAngle(t) {   // vuelco (rad) alrededor de la recta x=-1, z=0
  const rush = (x) => x * x;
  if (t < 2.5) return (Math.PI / 3) * rush(clamp01((t - 1.0) / 1.3));
  if (t >= 43 && t < 45.4) return (Math.PI / 3) * rush(clamp01((t - 43) / 1.6));
  return 0;
}
function update(t) {
  let k;                                   // 0: pie A normal, 1: pie A alineado
  if (t < 2.5) k = ramp(t, 0, 1.0);
  else if (t < 23) k = 0;
  else if (t < 45.4) k = ramp(t, 23.6, 25.6);
  else k = 0;
  const footA = FEET[0].clone().lerp(A_LINE, k);
  const feet = [footA, FEET[1], FEET[2]];
  const ang = fallAngle(t);
  const pivot = V(-1, 0, 0);
  const apex = P.clone().sub(pivot).applyAxisAngle(AXIS_DIR, ang).add(pivot);
  const show = !(t >= 2.5 && t < 2.8) && !(t >= 45.4 && t < 45.8);
  legs.forEach((l, i) => { l.userData.set(S(feet[i]), S(apex)); l.visible = show; footBalls[i].position.copy(S(feet[i])); });
  knot.position.copy(S(apex)); knot.visible = show;
  const wOn = t > 6.2 && t < 45.4 ? ramp(t, 6.2, 7.0) : 0;
  weight.userData.set(S(apex).add(V(0, 0, 3.0)), V(0, 0, -1.0), wOn);
  lW.pos.copy(S(apex).add(V(0, 1.4, 2.6))); lW.visible = wOn > 0.5;
  forces.forEach((f, i) => f.userData.set(S(P), S(P.clone().sub(FEET[i]).multiplyScalar(0.7)), ramp(t, 15.4 + i * 0.5, 16.0 + i * 0.5) * (1 - ramp(t, 21, 21.5))));
  guide.userData.set(S(V(-1, -2.8, 0.02)), S(V(-1, 2.8, 0.02))); guide.visible = t > 22.6 && t < 45.4;
  legPlane.userData.opacity(ramp(t, 25.8, 27.0) * (1 - ramp(t, 45, 45.4)));
}
const CAM = [
  { t: 0, phi: 72, theta: -60, r: 21.8, tz: 3.5 }, { t: 2.5, phi: 72, theta: -45, r: 21.8, tz: 3.5 },
  { t: 9, phi: 70, theta: 0, r: 21.8, tz: 3.5 }, { t: 12, phi: 66, theta: 5, r: 21.2, tz: 3.6 },
  { t: 19, phi: 60, theta: 20, r: 19.7, tz: 3.7 }, { t: 21, phi: 62, theta: 10, r: 20.4, tz: 3.6 },
  { t: 26, phi: 70, theta: -40, r: 21.8, tz: 3.5 }, { t: 28, phi: 90, theta: -90, r: 21.8, tz: 3.5 },
  { t: 31, phi: 90, theta: -90, r: 21.8, tz: 3.5 }, { t: 32.6, phi: 70, theta: -55, r: 21.8, tz: 3.5 },
  { t: 45, phi: 70, theta: -55, r: 21.8, tz: 3.5 }, { t: 57, phi: 66, theta: 15, r: 21.8, tz: 3.5 },
];

const TITLES = [{"t0": 0.0, "t1": 2.5, "text": "<span style=\"color:#F87171\">El trípode de tu móvil… se CAE</span><br><span style=\"font-size:.8em\">y el álgebra lo sabía</span>", "color": "#F87171"}, {"t0": 2.5, "t1": 9.0, "text": "3 patas = 3 vectores de ℝ³", "color": "#F8FAFC"}, {"t0": 9.0, "t1": 21.0, "text": "Equilibrio = combinación lineal", "color": "#FACC15"}, {"t0": 21.0, "t1": 27.0, "text": "Ahora alineo los pies…", "color": "#FB923C"}, {"t0": 27.0, "t1": 33.0, "text": "Las 3 patas en un mismo PLANO", "color": "#FB923C"}, {"t0": 33.0, "t1": 45.0, "text": "Truco: ¿uno es mezcla de los otros?", "color": "#FACC15"}, {"t0": 45.0, "t1": 50.0, "text": "Grúas, torres, cerchas: misma idea", "color": "#22D3EE"}];
const FORMULAS = [{"t0": 3.4, "t1": 9.0, "text": "\\color{#22D3EE}\\vec u_1=(-2,0,2)\\ \\ \\color{#F472B6}\\vec u_2=(1,-2,2)\\ \\ \\color{#4ADE80}\\vec u_3=(1,2,2)", "color": "#F8FAFC"}, {"t0": 9.4, "t1": 13.0, "text": "a\\,\\vec u_1+b\\,\\vec u_2+c\\,\\vec u_3=(0,0,12)", "color": "#F8FAFC"}, {"t0": 13.0, "t1": 15.6, "text": "\\begin{gathered}a\\,\\vec u_1+b\\,\\vec u_2+c\\,\\vec u_3=(0,0,12)\\\\ y:\\ b=c\\qquad x:\\ a=b\\qquad z:\\ 6a=12\\end{gathered}", "color": "#F8FAFC"}, {"t0": 15.6, "t1": 21.0, "text": "\\begin{gathered}a\\,\\vec u_1+b\\,\\vec u_2+c\\,\\vec u_3=(0,0,12)\\\\ y:\\ b=c\\qquad x:\\ a=b\\qquad z:\\ 6a=12\\\\ \\color{#FACC15}a=b=c=2\\end{gathered}", "color": "#F8FAFC"}, {"t0": 33.4, "t1": 35.4, "text": "\\vec u_1{}'=(1,0,2)\\quad \\vec u_2=(1,-2,2)\\quad \\vec u_3=(1,2,2)", "color": "#F8FAFC"}, {"t0": 35.4, "t1": 37.5, "text": "\\begin{gathered}\\vec u_1{}'=(1,0,2)\\quad \\vec u_2=(1,-2,2)\\quad \\vec u_3=(1,2,2)\\\\ \\vec u_2+\\vec u_3=(2,0,4)\\end{gathered}", "color": "#F8FAFC"}, {"t0": 37.5, "t1": 39.5, "text": "\\begin{gathered}\\vec u_2+\\vec u_3=(2,0,4)\\\\ \\color{#FACC15}\\tfrac12(2,0,4)=(1,0,2)=\\vec u_1{}'\\end{gathered}", "color": "#F8FAFC"}, {"t0": 39.5, "t1": 45.0, "text": "\\begin{gathered}\\color{#FACC15}\\tfrac12(\\vec u_2+\\vec u_3)=\\vec u_1{}'\\\\ \\color{#F87171}\\text{rango}=2\\Rightarrow(0,0,12)\\notin\\langle\\vec u_1{}',\\vec u_2,\\vec u_3\\rangle\\end{gathered}", "color": "#F8FAFC"}];
const NOTES = [{"t0": 17.5, "t1": 21.0, "text": "<span style=\"color:#4ADE80\">Son BASE de ℝ³ → aguanta cualquier carga</span>", "color": "#4ADE80"}, {"t0": 41.0, "t1": 45.0, "text": "<span style=\"color:#F87171;font-size:1.3em\">Sistema incompatible → ¡se cae!</span>", "color": "#F87171"}];
const CARDS = [{"t0": 50.0, "t1": 57.1, "text": "<b class=\"t\">PARA EL EXAMEN</b>¿v ∈ ⟨u₁,u₂,u₃⟩? = ¿tiene solución el sistema?<br><span style=\"color:#22D3EE\">Busca si uno es suma/media de otros</span><br><span style=\"color:#22D3EE\">(en el examen: filas + Gauss)</span><br><b style=\"color:#4ADE80\">3 vectores l.i. en ℝ³ = base</b>"}];
const VOICE = [{"t0": 0.0, "t1": 2.5, "text": "El trípode de tu móvil… se va a caer. Y el álgebra lo sabía."}, {"t0": 2.5, "t1": 9.0, "text": "Cada pata es un vector de erre tres. Arriba, el peso: doce."}, {"t0": 9.0, "t1": 21.0, "text": "Para aguantar, las patas compensan el peso. En y: b igual a c. En x: a igual a b. Y en z: seis a igual a doce. Valen dos. Son una base: aguantan cualquier carga."}, {"t0": 21.0, "t1": 33.0, "text": "Ahora pon los tres pies en fila. Las tres patas quedan en el mismo plano. De canto, son una lámina."}, {"t0": 33.0, "t1": 45.0, "text": "Truco de cabeza: suma las dos patas de los lados: dos, cero, cuatro. La mitad: uno, cero, dos… ¡es la tercera! Rango dos: el peso no cabe. Sistema incompatible… y se cae."}, {"t0": 45.0, "t1": 57.0, "text": "Grúas, torres, estructuras de barras: la misma idea. Para el examen: ¿un vector está en el generado? Mira si el sistema tiene solución."}];
// =====================================================================

// ---------------- Bucle, controles y grabación ----------------
let t = parseFloat(params.get("t") || "0"), playing = params.get("paused") !== "1", autoCam = true, last = performance.now();
const slider = document.getElementById("slider"), timeEl = document.getElementById("time");
const bPlay = document.getElementById("bPlay"), bCam = document.getElementById("bCam");
controls.addEventListener("start", () => { autoCam = false; bCam.textContent = "🎥 Cámara auto: OFF"; });
bPlay.onclick = () => { playing = !playing; bPlay.textContent = playing ? "⏸ Pausa" : "▶ Play"; };
document.getElementById("bRestart").onclick = () => { t = 0; playing = true; bPlay.textContent = "⏸ Pausa"; };
document.getElementById("bBg").onclick = toggleBg;
bCam.onclick = () => { autoCam = !autoCam; bCam.textContent = "🎥 Cámara auto: " + (autoCam ? "ON" : "OFF"); };
document.getElementById("bCap").onclick = () => { elCap.style.display = elCap.style.display === "block" ? "none" : "block"; };
document.getElementById("bHide").onclick = () => document.body.classList.toggle("rec");
slider.oninput = () => { t = parseFloat(slider.value); };
function toggleBg() {
  const chroma = !document.body.classList.contains("chroma");
  document.body.classList.toggle("chroma", chroma);
  scene.background = chroma ? BG_CHROMA.clone() : BG_DARK.clone();
  scene.fog = chroma ? null : new THREE.Fog(0x0B0F1A, 26, 60);
  grid.visible = !chroma;
  document.getElementById("bBg").textContent = chroma ? "⬛ Fondo oscuro" : "🟩 Fondo croma";
}
if (params.get("bg") === "chroma") toggleBg();
if (params.get("rec") === "1") document.body.classList.add("rec");
addEventListener("keydown", (e) => {
  if (e.code === "Space") { e.preventDefault(); bPlay.click(); }
  else if (e.key === "r" || e.key === "R") document.getElementById("bRestart").click();
  else if (e.key === "b" || e.key === "B") toggleBg();
  else if (e.key === "h" || e.key === "H") document.body.classList.toggle("rec");
  else if (e.key === "c" || e.key === "C") document.getElementById("bCap").click();
});

function resize() {
  const w = stage.clientWidth, h = stage.clientHeight;
  stage.style.setProperty("--u", (h / 100) + "px");
  renderer.setSize(w, h, false); camera.aspect = w / h; camera.updateProjectionMatrix();
  for (const el of [elTitle, elFormula, elNote]) el.dataset.key = "";   // fuerza re-ajuste
}
addEventListener("resize", resize); resize();

function frame(now) {
  const dt = Math.min(0.1, (now - last) / 1000); last = now;
  if (playing) { t += dt; if (t > DURATION) t = params.get("loop") === "0" ? DURATION : 0; }
  slider.value = t.toFixed(2); timeEl.textContent = t.toFixed(1) + " s";
  update(t);
  if (autoCam) placeCamera(camAt(CAM, t));
  controls.enabled = true; controls.update();
  setHUD(elTitle, activeCue(TITLES, t), "html");
  setHUD(elFormula, activeCue(FORMULAS, t), "tex");
  setHUD(elNote, activeCue(NOTES, t), "html");
  const card = activeCue(CARDS, t);
  if ((card ? card.text : "") !== elCard.dataset.key) { elCard.dataset.key = card ? card.text : ""; elCard.innerHTML = card ? card.text : ""; }
  elCard.style.opacity = card ? 1 : 0;
  const cap = activeCue(VOICE, t); elCap.textContent = cap ? cap.text : "";
  updateLabels();
  renderer.render(scene, camera);
  requestAnimationFrame(frame);
}
window.__setTime = (x) => { t = x; playing = false; };
requestAnimationFrame(frame);
</script>
</body>
</html>
```

## 7. Pack de publicación

**Títulos (alto CTR):**

1. Por qué el trípode de tu móvil no se cae (y cuándo SÍ) 📱
2. El álgebra lineal sabía que esto se iba a caer | Ingeniería
3. Base de ℝ³ explicada con un trípode en 60 segundos

**Descripción:** Combinación lineal y base de ℝ³ con el trípode del móvil: si las patas son una base, cualquier carga se reparte; si los pies se ponen en fila, una pata es la media de las otras dos, el rango baja a 2 y el peso ya no es combinación lineal de las patas. Cuentas de cabeza. Modelo simplificado (patas articuladas). 📌

**Hashtags:** #algebralineal #ingenieriacivil #estructuras #matematicas #universidad #ingenieria #examen #estudiar #3blue1brown #upc #fisica #fyp

**Comentario fijado:** 📌 PREGUNTA TRAMPA: si los 3 pies NO están en fila pero el vértice está a la misma altura que el suelo (z = 0), ¿las patas siguen siendo base de ℝ³? SÍ o NO 👇
