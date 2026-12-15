# Tema 1 · Short A · Intuición geométrica 3D: «El dron con 3 botones que NUNCA despega»

Formato 9:16 (1080×1920), 57 s, narración en castellano. Archivos: `manim/t1_short_a_generadores.py` y `webgl/t1_short_a_generadores.html`.

## 1. Concepto 3D y retención

**Subtema del temario.** Tema 1 · sesiones 1.2-1.4: combinación lineal, subespacio generado ⟨S⟩, independencia lineal, rango, base y dimensión.

**Fuente.** Ejemplo cotidiano con cuentas de cabeza (pedido tuyo: nada de números de la práctica). Concepto de los apuntes del Drive («Repàs · Temes 1-2», bloques 2 y 3): ⟨S⟩, independencia, rango = dimensión de lo generado, n vectores l.i. en un espacio de dimensión n = base.

**Metáfora visual 3D.** «Los botones de un dron»: cada botón mueve el dron en una dirección (un vector). Con un botón solo vas adelante y atrás (una recta). Con dos, llegas a todo el suelo (un plano). Un tercer botón «diagonal» parece nuevo, pero es adelante + derecha: no te despega del suelo. Solo un botón «subir», que sale del plano, te da todo el espacio.

**3 variantes de hook (0–2,5 s):**

1. **Choque visual (cotidiano).** Un dron con tres botones da vueltas por el suelo y el rótulo dice «que NUNCA despega».
2. **Error de examen.** «Tres vectores, ninguno múltiplo de otro… y son dependientes. Así se pierden puntos en la P1.»
3. **Curiosidad.** «¿Cuántos botones necesita un dron para llegar a cualquier sitio? Tres no siempre bastan.»

La versión montada en el código es la 1 (choque visual); las otras dos sirven para un test A/B cambiando solo la primera frase de voz y el rótulo.

## 2. Guion de voz en off literal

119 palabras habladas en 57 s (≈ 2.1 palabras/s). Con `es-ES-AlvaroNeural` cuadra a velocidad +8 % a +12 %; si al generar el audio sobra o falta tiempo, ajusta `rate` antes que recortar texto. Las pausas van entre corchetes y **no se leen**.

**[00,0 – 02,5 s]** [CÁMARA: plano 3/4, el dron se mueve por el suelo]  
Un dron con tres botones… [PAUSA 0.3s] que NUNCA despega.

**[02,5 – 07,0 s]** [CÁMARA: órbita lenta 30°]  
Cada botón es un vector: adelante, derecha y diagonal.

**[07,0 – 14,0 s]** [CÁMARA: gira 25° a la derecha]  
Con un solo botón, el dron va adelante o atrás… [PAUSA 0.4s] Solo recorre una recta.

**[14,0 – 23,0 s]** [CÁMARA: fija, el dron barre el suelo]  
Con dos, adelante y derecha, llega a cualquier punto del suelo. [PAUSA 0.4s] Dos vectores independientes: un plano.

**[23,0 – 34,0 s]** [CÁMARA: baja a ras de suelo, phi 90°]  
¿Y la diagonal? Uno adelante, más uno a la derecha… [PAUSA 0.3s] es la diagonal. No aporta nada nuevo. [CÁMARA: a ras de suelo] Mira a ras de suelo: nada sube.

**[34,0 – 42,0 s]** [CÁMARA: órbita inversa 60°]  
Son dependientes: rango dos. Ojo: ningún botón es múltiplo de otro… [PAUSA 0.3s] y aun así sobra uno.

**[42,0 – 51,0 s]** [CÁMARA: órbita rápida, el dron sube]  
Pon un botón de SUBIR. Ese sí sale del suelo: ahora llegas a todo el espacio. Tres independientes: una base de erre tres.

**[51,0 – 57,0 s]** [CÁMARA: órbita lenta, tarjeta fija]  
Para el examen: cuenta el rango, no los vectores.

**Texto limpio para TTS** (sin marcas):

```text
Un dron con tres botones… que NUNCA despega.
Cada botón es un vector: adelante, derecha y diagonal.
Con un solo botón, el dron va adelante o atrás… Solo recorre una recta.
Con dos, adelante y derecha, llega a cualquier punto del suelo. Dos vectores independientes: un plano.
¿Y la diagonal? Uno adelante, más uno a la derecha… es la diagonal. No aporta nada nuevo. Mira a ras de suelo: nada sube.
Son dependientes: rango dos. Ojo: ningún botón es múltiplo de otro… y aun así sobra uno.
Pon un botón de SUBIR. Ese sí sale del suelo: ahora llegas a todo el espacio. Tres independientes: una base de erre tres.
Para el examen: cuenta el rango, no los vectores.
```

## 3. Storyboard 3D y dirección de arte

Estética: fondo oscuro `#0B0F1A` con neón (cian `#22D3EE`, magenta `#F472B6`, amarillo `#FACC15`, verde `#4ADE80`, rojo `#F87171`). Zona segura: textos entre el 5 % y el 30 % superior; el 25 % inferior queda libre para los subtítulos del pipeline y la interfaz de TikTok.

| Tiempo | Objetos 3D | Cámara | Luz / color | HUD fijo | SFX |
|---|---|---|---|---|---|
| 0–2,5 s | Ejes 3D; dron (cuerpo gris, rotores cian) que se mueve adelante, a la derecha y en diagonal sin despegar | Plano 3/4 (phi 66°, theta −50°), órbita lenta | Fondo #0B0F1A, rotores cian | «Un dron con 3 botones… / que NUNCA despega» | Zumbido de dron + golpe grave en «NUNCA» |
| 2,5–7 s | Flechas u (cian), v (magenta), w (amarillo) desde el origen; el dron vuelve al centro | Órbita 30° | Neón por vector | «Cada botón es un vector» + coordenadas + «adelante · derecha · diagonal» | Pop por flecha |
| 7–14 s | Solo u; la recta cian se dibuja; el dron va adelante y atrás por ella | Gira 25° a la derecha | Recta cian brillante | «1 botón → una RECTA» + ⟨u⟩ = {λu} | Zumbido que va y viene |
| 14–23 s | Entra v; la recta se arrastra en la dirección de v y barre el suelo morado; el dron recorre el suelo | Fija | Plano lila translúcido con cuadrícula | «2 botones → un PLANO (el suelo)» + ⟨u,v⟩ | Swoosh largo durante el barrido |
| 23–34 s | Entra w; construcción u y luego v en la punta de u: el dron acaba en la punta de w | Baja a ras de suelo (phi 90°): todo se ve como una línea; vuelve a 3/4 | Amarillo para w | «¿Y la diagonal? = adelante + derecha» + (1,0,0)+(0,1,0)=(1,1,0) + «A ras de suelo: nada sube» | Tic en cada flecha, “clac” al encajar |
| 34–42 s | Cruz naranja sobre w | Órbita inversa 60° | Naranja de aviso | «DEPENDIENTES · rango 2» + ⟨u,v,w⟩ = suelo: z = 0 + nota «Ninguno es múltiplo de otro… y sobra uno» | Buzzer corto |
| 42–51 s | Sale w, entra e₃ (verde, hacia arriba); el dron despega; copias verdes del suelo apiladas | Órbita rápida, se aleja | Verde neón | «Botón SUBIR → todo ℝ³» + e₃ ∉ suelo + base de ℝ³ | Riser ascendente + despegue |
| 51–57 s | Escena girando, dron en el aire | Órbita lenta | Tarjeta con borde amarillo | Tarjeta «PARA EL EXAMEN» | Ding final |

## 4. Desarrollo matemático en LaTeX

**Botones como vectores**

```latex
\vec u=(1,0,0),\qquad \vec v=(0,1,0),\qquad \vec w=(1,1,0)
```

**Un vector genera una recta**

```latex
\langle \vec u\rangle=\{\lambda\vec u:\ \lambda\in\mathbb R\}=\{(\lambda,0,0)\}
```

**Dos vectores no proporcionales generan un plano**

```latex
\langle \vec u,\vec v\rangle=\{\lambda\vec u+\mu\vec v\}=\{(\lambda,\mu,0)\}=\{z=0\}
```

**El tercero es suma de los otros dos (de cabeza)**

```latex
(1,0,0)+(0,1,0)=(1,1,0)\ \Rightarrow\ \vec w=\vec u+\vec v
```

**Dependencia: combinación nula no trivial**

```latex
1\cdot\vec u+1\cdot\vec v-1\cdot\vec w=\vec 0\quad(\text{coeficientes no todos nulos})
```

**Conclusión**

```latex
\operatorname{rang}\{\vec u,\vec v,\vec w\}=2,\qquad \langle\vec u,\vec v,\vec w\rangle=\{z=0\},\qquad \dim=2
```

**Un vector fuera del plano**

```latex
\vec e_3=(0,0,1):\ z=1\neq0\Rightarrow \vec e_3\notin\langle\vec u,\vec v\rangle\Rightarrow \{\vec u,\vec v,\vec e_3\}\ \text{l.i.}
```

**Base de ℝ³**

```latex
\lambda\vec u+\mu\vec v+\nu\vec e_3=(\lambda,\mu,\nu)\ \Rightarrow\ \text{cualquier }(x,y,z)\text{ se alcanza de una sola forma}
```

**Regla para el examen**

```latex
\dim\langle S\rangle=\operatorname{rang}(S)\le \#S,\qquad \text{en }\mathbb R^n:\ n\ \text{vectores l.i.}\iff\text{base}
```

## 5. Código 3D completo (Manim `ThreeDScene`)

Render final: `manim t1_short_a_generadores.py ShortA_Generadores` (1080×1920, 30 fps; el archivo ya fija la resolución). Borrador rápido: `manim -ql t1_short_a_generadores.py ShortA_Generadores`.

```python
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
<title>Tema 1 · Short A · El dron con 3 botones que nunca despega</title>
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

const K = 1.7;                                        // escala visual (1 unidad = 1,7)
const U = V(1, 0, 0), Vv = V(0, 1, 0), W = V(1, 1, 0), E3 = V(0, 0, 1), O = V(0, 0, 0);
const S = (v) => v.clone().multiplyScalar(K);
const aU = arrow(COL.cian), aV = arrow(COL.magenta), aW = arrow(COL.groc), aE = arrow(COL.verd);
const cU = arrow(COL.cian, 0.045), cV = arrow(COL.magenta, 0.045);
const line = bar(COL.cian, 0.03);
const floorP = planeAB(COL.lila, 0.3); floorP.userData.set(S(U), S(Vv), 2.6, 2.6, V(0, 0, 0.01));
const copies = [0.6, 1.2, 1.8, 2.4].map((k) => { const p = planeAB(COL.verd, 0.1); p.userData.set(S(U), S(Vv), 2.2, 2.2, V(0, 0, k * K)); return p; });
// Dron: cuerpo + brazos + 4 rotores que giran
const drone = new THREE.Group();
const body = new THREE.Mesh(new THREE.BoxGeometry(0.8, 0.8, 0.26), mat(COL.gris, 1, 0.15)); drone.add(body);
for (const ang of [Math.PI / 4, -Math.PI / 4]) { const arm = new THREE.Mesh(new THREE.BoxGeometry(1.9, 0.1, 0.06), mat(COL.gris, 1, 0.1)); arm.rotation.z = ang; drone.add(arm); }
const rotors = [];
for (const sx of [-1, 1]) for (const sy of [-1, 1]) {
  const r = new THREE.Mesh(new THREE.CylinderGeometry(0.38, 0.38, 0.03, 24), mat(COL.cian, 0.55, 0.6));
  r.rotation.x = Math.PI / 2; r.position.set(sx * 0.67, sy * 0.67, 0.12); drone.add(r); rotors.push(r);
}
const ledF = new THREE.Mesh(new THREE.SphereGeometry(0.07, 12, 12), mat(COL.verd, 1, 1)); ledF.position.set(0.42, 0, 0); drone.add(ledF);
scene.add(drone);
const PATH = [[0, 0, 0, 0], [0.5, 0, 0, 0], [1.0, 1.5, 0, 0], [1.5, 1.5, 1.5, 0], [2.2, -1, -1, 0], [3.2, 0, 0, 0],
  [8.8, 0, 0, 0], [9.8, 2.2, 0, 0], [11.4, -2.2, 0, 0], [12.2, 0, 0, 0], [14.8, 0, 0, 0], [16.0, 0, 2.4, 0],
  [17.6, 0, -2.4, 0], [19.0, 1.5, -1, 0], [20.2, -1.2, 1.6, 0], [21.0, 0, 0, 0], [23.8, 0, 0, 0], [24.8, 1, 0, 0],
  [25.8, 1, 1, 0], [42.6, 1, 1, 0], [43.8, 0, 0, 2.2], [45.8, 1.5, -1.2, 1.4], [99, 1.5, -1.2, 1.4]];
function dronePos(t) {
  let i = 0; while (i < PATH.length - 2 && t > PATH[i + 1][0]) i++;
  const a = PATH[i], b = PATH[i + 1], k = smooth((t - a[0]) / (b[0] - a[0]));
  return V(lerp(a[1], b[1], k), lerp(a[2], b[2], k), lerp(a[3], b[3], k));
}
const lU = label("u⃗", "#22D3EE"), lV = label("v⃗", "#F472B6"), lW = label("w⃗", "#FACC15"), lE = label("e⃗₃", "#4ADE80");
const cross = label("✕", "#FB923C"); cross.el.style.fontSize = "calc(var(--u) * 6)";

function update(t) {
  const p = dronePos(t);
  drone.position.copy(S(p).add(V(0, 0, 0.2)));
  rotors.forEach((r, i) => r.rotation.y = t * 40 * (i % 2 ? 1 : -1));
  const g = ramp(t, 3.4, 4.6);
  aU.userData.set(O, S(U), g);
  aV.userData.set(O, S(Vv), t < 14 ? g * (1 - ramp(t, 7.0, 7.5)) : ramp(t, 14, 14.8));
  aW.userData.set(O, S(W), t < 14 ? g * (1 - ramp(t, 7.0, 7.5)) : ramp(t, 23, 23.8) * (1 - ramp(t, 42, 42.6)));
  aE.userData.set(O, S(E3).multiplyScalar(1.4), ramp(t, 42.6, 43.6));
  cU.userData.set(O, S(U), ramp(t, 23.8, 24.8) * (1 - ramp(t, 33.1, 33.6)));
  cV.userData.set(S(U), S(Vv), ramp(t, 24.8, 25.8) * (1 - ramp(t, 33.1, 33.6)));
  const L = 2.8 * K * ramp(t, 7.6, 8.8);
  const sh = S(Vv).multiplyScalar(2.4 * (ramp(t, 14.8, 16.0) - 2 * ramp(t, 16.0, 17.6)));
  if (t > 7.6 && t < 19.0) line.userData.set(S(U).multiplyScalar(-L / K).add(sh), S(U).multiplyScalar(L / K).add(sh)); else line.visible = false;
  floorP.userData.opacity(ramp(t, 17.6, 19.0));
  copies.forEach((c, i) => c.userData.opacity(ramp(t, 44.6 + i * 0.5, 45.4 + i * 0.5)));
  lU.pos.copy(S(U).multiplyScalar(1.25).add(V(0, 0, 0.3))); lU.visible = t > 4;
  lV.pos.copy(S(Vv).multiplyScalar(1.25).add(V(0, 0, 0.3))); lV.visible = (t > 4 && t < 7) || t > 14.6;
  lW.pos.copy(S(W).multiplyScalar(1.2).add(V(0, 0, 0.4))); lW.visible = (t > 4 && t < 7) || (t > 23.6 && t < 42);
  lE.pos.copy(S(E3).multiplyScalar(1.6).add(V(-0.4, 0, 0))); lE.visible = t > 43.4;
  cross.pos.copy(lW.pos); cross.visible = t > 35 && t < 42;
}
const CAM = [
  { t: 0, phi: 64, theta: -50, r: 15 }, { t: 2.5, phi: 64, theta: -38, r: 15 },
  { t: 7, phi: 64, theta: -20, r: 15 }, { t: 12.8, phi: 66, theta: -20, r: 15 },
  { t: 14, phi: 66, theta: -25, r: 15 }, { t: 23, phi: 62, theta: -30, r: 15.5 },
  { t: 27.5, phi: 90, theta: -90, r: 14 }, { t: 31.5, phi: 90, theta: -90, r: 14 },
  { t: 33.1, phi: 64, theta: -40, r: 15 }, { t: 34, phi: 64, theta: -40, r: 15 },
  { t: 42, phi: 64, theta: -100, r: 15 }, { t: 46, phi: 60, theta: -70, r: 17 },
  { t: 51, phi: 60, theta: -40, r: 17 }, { t: 57, phi: 60, theta: -10, r: 17 },
];

const TITLES = [{"t0": 0.0, "t1": 2.5, "text": "Un dron con 3 botones…<br><span style=\"color:#F472B6;font-size:1.2em\">que NUNCA despega</span>", "color": "#F8FAFC"}, {"t0": 2.5, "t1": 7.0, "text": "Cada botón es un vector", "color": "#F8FAFC"}, {"t0": 7.0, "t1": 14.0, "text": "1 botón → una RECTA", "color": "#22D3EE"}, {"t0": 14.0, "t1": 23.0, "text": "2 botones → un PLANO (el suelo)", "color": "#F472B6"}, {"t0": 23.0, "t1": 34.0, "text": "¿Y la diagonal? = adelante + derecha", "color": "#FACC15"}, {"t0": 34.0, "t1": 42.0, "text": "DEPENDIENTES · rango 2", "color": "#FB923C"}, {"t0": 42.0, "t1": 51.0, "text": "Botón SUBIR → todo ℝ³", "color": "#4ADE80"}];
const FORMULAS = [{"t0": 3.2, "t1": 7.0, "text": "\\color{#22D3EE}\\vec u=(1,0,0)\\quad\\color{#F472B6}\\vec v=(0,1,0)\\quad\\color{#FACC15}\\vec w=(1,1,0)", "color": "#F8FAFC"}, {"t0": 8.0, "t1": 14.0, "text": "\\langle\\vec u\\rangle=\\{\\lambda\\vec u:\\lambda\\in\\mathbb R\\}", "color": "#22D3EE"}, {"t0": 19.5, "t1": 23.0, "text": "\\langle\\vec u,\\vec v\\rangle=\\{\\lambda\\vec u+\\mu\\vec v\\}", "color": "#F472B6"}, {"t0": 26.0, "t1": 34.0, "text": "\\begin{gathered}(1,0,0)+(0,1,0)=(1,1,0)\\\\ \\vec w=\\vec u+\\vec v\\end{gathered}", "color": "#FACC15"}, {"t0": 34.4, "t1": 42.0, "text": "\\langle\\vec u,\\vec v,\\vec w\\rangle=\\text{suelo}:\\ z=0", "color": "#F8FAFC"}, {"t0": 42.8, "t1": 51.0, "text": "\\begin{gathered}\\vec e_3=(0,0,1)\\notin\\text{suelo}\\\\ \\{\\vec u,\\vec v,\\vec e_3\\}\\ \\text{l.i.}\\Rightarrow\\text{base de }\\mathbb R^3\\end{gathered}", "color": "#4ADE80"}];
const NOTES = [{"t0": 3.8, "t1": 7.0, "text": "adelante · derecha · diagonal", "color": "#94A3B8"}, {"t0": 29.5, "t1": 32.5, "text": "A ras de suelo: nada sube", "color": "#F8FAFC"}, {"t0": 36.0, "t1": 42.0, "text": "Ninguno es múltiplo de otro… y sobra uno", "color": "#94A3B8"}];
const CARDS = [{"t0": 51.0, "t1": 57.1, "text": "<b class=\"t\">PARA EL EXAMEN</b><span style=\"color:#22D3EE\">1 vector l.i. → recta</span><br><span style=\"color:#F472B6\">2 vectores l.i. → plano</span><br><span style=\"color:#4ADE80\">3 vectores l.i. → todo ℝ³ (base)</span><br><b>dim ⟨S⟩ = rango S, no nº de vectores</b>"}];
const VOICE = [{"t0": 0.0, "t1": 2.5, "text": "Un dron con tres botones… que NUNCA despega."}, {"t0": 2.5, "t1": 7.0, "text": "Cada botón es un vector: adelante, derecha y diagonal."}, {"t0": 7.0, "t1": 14.0, "text": "Con un solo botón, el dron va adelante o atrás… Solo recorre una recta."}, {"t0": 14.0, "t1": 23.0, "text": "Con dos, adelante y derecha, llega a cualquier punto del suelo. Dos vectores independientes: un plano."}, {"t0": 23.0, "t1": 34.0, "text": "¿Y la diagonal? Uno adelante, más uno a la derecha… es la diagonal. No aporta nada nuevo. Mira a ras de suelo: nada sube."}, {"t0": 34.0, "t1": 42.0, "text": "Son dependientes: rango dos. Ojo: ningún botón es múltiplo de otro… y aun así sobra uno."}, {"t0": 42.0, "t1": 51.0, "text": "Pon un botón de SUBIR. Ese sí sale del suelo: ahora llegas a todo el espacio. Tres independientes: una base de erre tres."}, {"t0": 51.0, "t1": 57.0, "text": "Para el examen: cuenta el rango, no los vectores."}];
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

1. Un dron con 3 botones que NUNCA despega 🚁 (álgebra lineal)
2. Ninguno es múltiplo de otro… y SON DEPENDIENTES
3. Recta, plano y espacio con un dron, en 60 segundos

**Descripción:** Independencia lineal, rango y base explicados con los botones de un dron. Un botón te da una recta, dos te dan el suelo… y el tercero solo cuenta si te hace despegar. Cuentas de cabeza, todo en 3D. Guárdalo para la P1. 📌

**Hashtags:** #algebralineal #matematicas #universidad #ingenieria #independencialineal #espaciosvectoriales #examen #estudiar #3blue1brown #matesfaciles #upc #fyp

**Comentario fijado:** 📌 PREGUNTA TRAMPA: un dron tiene 3 botones y NINGUNO es múltiplo de otro. ¿Seguro que puede llegar a cualquier punto del espacio? SÍ o NO y por qué 👇 (pista: segundo 25)
