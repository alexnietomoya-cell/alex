# Tema 1 · Short B · Error típico de examen / paradoja en 3D: «La puerta que nunca toca el suelo en un solo punto»

Formato 9:16 (1080×1920), 57 s, narración en castellano. Archivos: `manim/t1_short_b_dos_planos.py` y `webgl/t1_short_b_dos_planos.html`.

## 1. Concepto 3D y retención

**Subtema del temario.** Tema 1 · sesión 1.4: subespacios, intersección F ∩ G, suma F + G, suma directa y fórmula de Grassmann. Trampa extra: la unión F ∪ G no es subespacio.

**Fuente.** Ejemplo cotidiano con cuentas de cabeza: suelo E: z = 0, puerta F: x = 0 (gira sobre la bisagra, el eje z). Pregunta tipo examen ya anotada en la serie: «dim F = 2, dim G = 2 en ℝ³: ¿puede ser F ∩ G = {0}?» (No). Fórmula de Grassmann y «la unión no es subespacio» en el bloque 4 del resumen del Drive.

**Metáfora visual 3D.** «Una puerta y el suelo»: los dos son planos que pasan por la bisagra (el origen). Abras la puerta lo que la abras, su borde inferior siempre toca el suelo en una línea entera, nunca en un solo punto. En 2D dos rectas sí se cortan en un punto: por eso el error.

**3 variantes de hook (0–2,5 s):**

1. **Choque visual (cotidiano).** Una puerta se abre y se cierra sobre el suelo y la línea amarilla donde se tocan no desaparece nunca: «IMPOSIBLE en ℝ³».
2. **Error de examen.** «Si contestas que dos planos pueden ser suma directa en ℝ³, ese apartado es un cero.»
3. **Curiosidad.** «¿Puedes colocar una puerta que toque el suelo en un solo punto? Inténtalo.»

La versión montada en el código es la 1 (choque visual); las otras dos sirven para un test A/B cambiando solo la primera frase de voz y el rótulo.

## 2. Guion de voz en off literal

146 palabras habladas en 57 s (≈ 2.6 palabras/s). Con `es-ES-AlvaroNeural` cuadra a velocidad +8 % a +12 %; si al generar el audio sobra o falta tiempo, ajusta `rate` antes que recortar texto. Las pausas van entre corchetes y **no se leen**.

**[00,0 – 02,5 s]** [CÁMARA: la puerta se abre 50° + órbita]  
¿Una puerta que toque el suelo en un solo punto? [PAUSA 0.2s] Imposible.

**[02,5 – 09,0 s]** [CÁMARA: órbita 45°]  
El suelo es un plano. La puerta, otro. Y los dos pasan por la bisagra: el origen.

**[09,0 – 18,0 s]** [CÁMARA: órbita 60° durante el giro]  
El error es pensar en 2D: dos rectas se cruzan en un punto. Pero abre la puerta como quieras… [CÁMARA: órbita mientras la puerta gira 360°] siempre toca el suelo en una línea.

**[18,0 – 31,0 s]** [CÁMARA: fija, la recta amarilla parpadea]  
¿Por qué? Grassmann. Suelo más puerta: dos más dos, menos lo que comparten. [PAUSA 0.3s] Pero en erre tres no cabe más de tres. [PAUSA 0.3s] Así que comparten, como mínimo, una recta.

**[31,0 – 41,0 s]** [CÁMARA: se alinea con el eje y]  
Calcularla es de cabeza: suelo, z igual a cero. Puerta, x igual a cero. Solo queda y libre: el eje y. [CÁMARA: se alinea con la recta] Mírala de punta: un punto.

**[41,0 – 50,0 s]** [CÁMARA: órbita lenta 40°]  
Segunda trampa: la unión. Uno, cero, cero está en el suelo. Cero, cero, uno, en la puerta. Su suma… no está en ninguno. La unión NO es subespacio.

**[50,0 – 57,0 s]** [CÁMARA: órbita lenta, tarjeta fija]  
Para el examen: intersección, juntas ecuaciones. Suma, juntas generadores.

**Texto limpio para TTS** (sin marcas):

```text
¿Una puerta que toque el suelo en un solo punto? Imposible.
El suelo es un plano. La puerta, otro. Y los dos pasan por la bisagra: el origen.
El error es pensar en 2D: dos rectas se cruzan en un punto. Pero abre la puerta como quieras… siempre toca el suelo en una línea.
¿Por qué? Grassmann. Suelo más puerta: dos más dos, menos lo que comparten. Pero en erre tres no cabe más de tres. Así que comparten, como mínimo, una recta.
Calcularla es de cabeza: suelo, z igual a cero. Puerta, x igual a cero. Solo queda y libre: el eje y. Mírala de punta: un punto.
Segunda trampa: la unión. Uno, cero, cero está en el suelo. Cero, cero, uno, en la puerta. Su suma… no está en ninguno. La unión NO es subespacio.
Para el examen: intersección, juntas ecuaciones. Suma, juntas generadores.
```

## 3. Storyboard 3D y dirección de arte

Estética: fondo oscuro `#0B0F1A` con neón (cian `#22D3EE`, magenta `#F472B6`, amarillo `#FACC15`, verde `#4ADE80`, rojo `#F87171`). Zona segura: textos entre el 5 % y el 30 % superior; el 25 % inferior queda libre para los subtítulos del pipeline y la interfaz de TikTok.

| Tiempo | Objetos 3D | Cámara | Luz / color | HUD fijo | SFX |
|---|---|---|---|---|---|
| 0–2,5 s | Suelo azul, puerta magenta con bisagra blanca y pomo amarillo; la puerta se abre 50°; aparece la línea amarilla | phi 68°, theta −40°, órbita 20° | Fondo oscuro, planos translúcidos con cuadrícula | «¿Una puerta que toque el suelo en UN solo punto?» + «IMPOSIBLE en ℝ³» | Chirrido de puerta + impacto grave |
| 2,5–9 s | La puerta se cierra; suelo y puerta con su línea común | Órbita 45° | Azul / magenta | «El suelo y una puerta» + E: z = 0, F: x = 0 | Pop por ecuación |
| 9–12,5 s | Inserción 2D: dos rectas que se cortan solo en el 0 | Fija | Tarjeta con borde rojo | «El error: pensar en 2D» + «ℝ²: 2 rectas → solo {0}» | Sonido de “error” |
| 12,5–18 s | La puerta da una vuelta entera; la línea amarilla gira con ella pero sigue ahí | Órbita 60° durante el giro | Línea amarilla emisiva | «Abro la puerta… y la recta SIGUE ahí» | Chirrido largo que sube |
| 18–31 s | Escena fija; la línea parpadea al final | Fija | Fórmulas en blanco, conclusión en amarillo | Grassmann en 3 líneas: dim(E+F)=…, 2+2−dim(E∩F) ≤ 3, dim(E∩F) ≥ 1 | Tic por línea, ding en la conclusión |
| 31–41 s | Flecha sobre el eje y; la cámara se alinea con él y la recta se ve como un punto | Se alinea con el eje y (phi 90°, theta 90°); vuelve | Amarillo | «E ∩ F: junta las ecuaciones» + {z=0, x=0} ⇒ y·(0,1,0) + «Vista desde la recta: un punto» | Whoosh largo |
| 41–50 s | (1,0,0) en el suelo, (0,0,1) en la puerta, suma roja (1,0,1) fuera de los dos | Órbita lenta 40° | Rojo para la suma | «Trampa 2: E ∪ F NO es subespacio» + (1,0,0)+(0,0,1)=(1,0,1) ∉ E ∪ F | Buzzer |
| 50–57 s | Escena completa girando | Órbita lenta | Tarjeta amarilla | Tarjeta «PARA EL EXAMEN» | Ding final |

## 4. Desarrollo matemático en LaTeX

**Los dos planos**

```latex
E=\{z=0\}\ (\text{suelo}),\qquad F=\{x=0\}\ (\text{puerta}),\qquad \dim E=\dim F=2
```

**Fórmula de Grassmann**

```latex
\dim(E+F)=\dim E+\dim F-\dim(E\cap F)
```

**Cota: E + F vive en ℝ³**

```latex
\dim(E+F)=2+2-\dim(E\cap F)\ \le\ 3
```

**Despejando**

```latex
\dim(E\cap F)\ \ge\ 1\quad\Rightarrow\quad E\cap F\neq\{\vec 0\}\quad\Rightarrow\quad E\oplus F\ \text{imposible en }\mathbb R^3
```

**Intersección: juntar las implícitas (de cabeza)**

```latex
\begin{cases}z=0\\ x=0\end{cases}\Rightarrow (x,y,z)=(0,y,0)=y\,(0,1,0)\Rightarrow E\cap F=\langle(0,1,0)\rangle
```

**Suma (con Grassmann)**

```latex
\dim(E+F)=2+2-1=3\Rightarrow E+F=\mathbb R^3
```

**Puerta abierta un ángulo α (normal girada)**

```latex
F_\alpha:\ x\cos\alpha+y\sin\alpha=0\ \Rightarrow\ E\cap F_\alpha=\langle(-\sin\alpha,\cos\alpha,0)\rangle\ \ \text{para todo }\alpha
```

**La unión no es subespacio**

```latex
(1,0,0)\in E,\ (0,0,1)\in F,\ (1,0,1):\ z=1\neq0,\ x=1\neq0\Rightarrow(1,0,1)\notin E\cup F
```

**Generalización útil**

```latex
\text{En }\mathbb R^n:\ \dim F+\dim G>n\ \Rightarrow\ F\cap G\neq\{\vec 0\}
```

## 5. Código 3D completo (Manim `ThreeDScene`)

Render final: `manim t1_short_b_dos_planos.py ShortB_DosPlanos` (1080×1920, 30 fps; el archivo ya fija la resolución). Borrador rápido: `manim -ql t1_short_b_dos_planos.py ShortB_DosPlanos`.

```python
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
<title>Tema 1 · Short B · La puerta que nunca toca el suelo en un solo punto</title>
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

const K = 1.8;                                       // escala visual
const NE = V(0, 0, 1), NF = V(1, 0, 0), D = V(0, 1, 0), O = V(0, 0, 0), Z = V(0, 0, 1);
const pE = planeN(COL.blau, 0.34); pE.userData.setN(NE, 3.2); pE.userData.opacity(1);
const pF = planeN(COL.magenta, 0.4);
// pomo y bisagra para que la puerta se lea como puerta
const hinge = bar(COL.blanc, 0.06); hinge.userData.set(V(0, 0, -0.2), V(0, 0, 3.4));
const knob = new THREE.Mesh(new THREE.SphereGeometry(0.16, 16, 16), mat(COL.groc, 1, 0.6)); scene.add(knob);
const line = bar(COL.groc, 0.06);
const aD = arrow(COL.groc, 0.07);
const aU = arrow(COL.blau), aF = arrow(COL.magenta), aF2 = arrow(COL.magenta), aS = arrow(COL.vermell);
const lD = label("eje y", "#FACC15"), lS = label("(1,0,1)", "#F87171");
const lU = label("(1,0,0)", "#60A5FA"), lF = label("(0,0,1)", "#F472B6");
axesGroup.visible = true; grid.visible = false;

function alphaAt(t) {
  if (t < 2.5) return 0.9 * ramp(t, 0, 1.4);
  if (t < 13) return 0.9 * (1 - ramp(t, 2.5, 3.5));
  return 2 * Math.PI * ramp(t, 13, 17.5);
}
function update(t) {
  const a = alphaAt(t);
  const nf = NF.clone().applyAxisAngle(Z, a);
  pF.userData.setN(nf, 3.2); pF.userData.opacity(1);
  const inPlane = V(0, 1, 0).applyAxisAngle(Z, a);               // dirección de la puerta dentro de F
  knob.position.copy(inPlane.clone().multiplyScalar(2.2).add(V(0, 0, 1.6)));
  const d = NE.clone().cross(nf).normalize();
  const pulse = 1 + 0.9 * Math.sin(Math.PI * clamp01((t - 28.6) / 1.0));
  const L = 4.4 * ramp(t, 1.6, 2.4);
  line.scale.x = line.scale.z = pulse;
  line.userData.set(d.clone().multiplyScalar(-L), d.clone().multiplyScalar(L));
  if (L < 0.02) line.visible = false;
  aD.userData.set(O, S(D).multiplyScalar(1.6), ramp(t, 32.6, 33.6) * (1 - ramp(t, 41, 41.5)));
  lD.pos.copy(S(D).multiplyScalar(1.8).add(V(0, 0, 0.45))); lD.visible = t > 33.4 && t < 41;
  const u = V(1, 0, 0), f = V(0, 0, 1);
  aU.userData.set(O, S(u), ramp(t, 41.5, 42.5));
  aF.userData.set(O, S(f), ramp(t, 41.5, 42.5));
  aF2.userData.set(S(u), S(f), ramp(t, 42.5, 43.4));
  aS.userData.set(O, S(u.clone().add(f)), ramp(t, 43.4, 44.3));
  lU.pos.copy(S(u).multiplyScalar(1.3).add(V(0, 0, -0.3))); lU.visible = t > 42 && t < 50;
  lF.pos.copy(S(f).multiplyScalar(1.3).add(V(-0.5, 0, 0))); lF.visible = t > 42 && t < 50;
  lS.pos.copy(S(V(1, 0, 1)).multiplyScalar(1.2)); lS.visible = t > 44 && t < 50;
}
function S(v) { return v.clone().multiplyScalar(K); }
const CAM = [
  { t: 0, phi: 68, theta: -40, r: 17 }, { t: 2.5, phi: 68, theta: -20, r: 16 },
  { t: 3.5, phi: 68, theta: -20, r: 16 }, { t: 9, phi: 66, theta: 25, r: 16 },
  { t: 12.5, phi: 66, theta: 25, r: 16 }, { t: 18, phi: 64, theta: 85, r: 16 },
  { t: 31, phi: 64, theta: 60, r: 16 }, { t: 34, phi: 90, theta: 90, r: 15 },
  { t: 39.5, phi: 90, theta: 90, r: 15 }, { t: 41, phi: 66, theta: -40, r: 16 },
  { t: 50, phi: 66, theta: 0, r: 16 }, { t: 57, phi: 64, theta: 35, r: 17 },
];

const TITLES = [{"t0": 0.0, "t1": 2.5, "text": "¿Una puerta que toque el suelo<br><span style=\"color:#FACC15;font-size:1.2em\">en UN solo punto?</span>", "color": "#F8FAFC"}, {"t0": 2.5, "t1": 9.0, "text": "El suelo y una puerta", "color": "#F8FAFC"}, {"t0": 9.0, "t1": 12.5, "text": "El error: pensar en 2D", "color": "#F87171"}, {"t0": 12.5, "t1": 18.0, "text": "Abro la puerta… y la recta SIGUE ahí", "color": "#FACC15"}, {"t0": 18.0, "t1": 31.0, "text": "La fórmula que lo grita", "color": "#FACC15"}, {"t0": 31.0, "t1": 41.0, "text": "E ∩ F: junta las ecuaciones", "color": "#F8FAFC"}, {"t0": 41.0, "t1": 50.0, "text": "Trampa 2: E ∪ F NO es subespacio", "color": "#F87171"}];
const FORMULAS = [{"t0": 3.0, "t1": 9.0, "text": "\\begin{gathered}\\color{#60A5FA}E:\\ z=0\\ \\ (\\text{suelo})\\\\ \\color{#F472B6}F:\\ x=0\\ \\ (\\text{puerta})\\end{gathered}", "color": "#F8FAFC"}, {"t0": 18.4, "t1": 23.0, "text": "\\dim(E+F)=\\dim E+\\dim F-\\dim(E\\cap F)", "color": "#F8FAFC"}, {"t0": 23.0, "t1": 26.5, "text": "\\begin{gathered}\\dim(E+F)=\\dim E+\\dim F-\\dim(E\\cap F)\\\\ \\dim(E+F)=2+2-\\dim(E\\cap F)\\ \\le\\ 3\\end{gathered}", "color": "#F8FAFC"}, {"t0": 26.5, "t1": 31.0, "text": "\\begin{gathered}\\dim(E+F)=\\dim E+\\dim F-\\dim(E\\cap F)\\\\ \\dim(E+F)=2+2-\\dim(E\\cap F)\\ \\le\\ 3\\\\ \\color{#FACC15}\\dim(E\\cap F)\\ \\ge\\ 1\\end{gathered}", "color": "#F8FAFC"}, {"t0": 31.4, "t1": 41.0, "text": "\\begin{cases}z=0\\\\ x=0\\end{cases}\\Rightarrow (0,y,0)=y\\,(0,1,0)", "color": "#F8FAFC"}, {"t0": 45.0, "t1": 50.0, "text": "(1,0,0)+(0,0,1)=(1,0,1)\\notin E\\cup F", "color": "#F8FAFC"}];
const NOTES = [{"t0": 0.9, "t1": 2.5, "text": "<span style=\"color:#F87171;font-size:1.9em\">IMPOSIBLE en ℝ³</span>", "color": "#F87171"}, {"t0": 35.5, "t1": 39.5, "text": "Vista desde la recta: un punto", "color": "#94A3B8"}];
const CARDS = [{"t0": 9.3, "t1": 12.5, "text": "<svg viewBox=\"-2 -1.2 4 2.4\" width=\"100%\" style=\"max-height:22vh\"><line x1=\"-1.6\" y1=\"0.8\" x2=\"1.6\" y2=\"-0.8\" stroke=\"#22D3EE\" stroke-width=\"0.08\"/><line x1=\"-1.6\" y1=\"-0.8\" x2=\"1.6\" y2=\"0.8\" stroke=\"#F472B6\" stroke-width=\"0.08\"/><circle cx=\"0\" cy=\"0\" r=\"0.1\" fill=\"#FACC15\"/></svg>ℝ²: 2 rectas → solo {0}"}, {"t0": 50.0, "t1": 57.1, "text": "<b class=\"t\">PARA EL EXAMEN</b>2 planos de ℝ³ por 0 → comparten recta<br><span style=\"color:#FACC15\">dim(E+F) = dim E + dim F − dim(E∩F)</span><br><span style=\"color:#22D3EE\">E ∩ F: juntar ecuaciones</span><br><span style=\"color:#F472B6\">E + F: juntar generadores</span><br><b style=\"color:#F87171\">E ∪ F: NO es subespacio</b>"}];
const VOICE = [{"t0": 0.0, "t1": 2.5, "text": "¿Una puerta que toque el suelo en un solo punto? Imposible."}, {"t0": 2.5, "t1": 9.0, "text": "El suelo es un plano. La puerta, otro. Y los dos pasan por la bisagra: el origen."}, {"t0": 9.0, "t1": 18.0, "text": "El error es pensar en 2D: dos rectas se cruzan en un punto. Pero abre la puerta como quieras… siempre toca el suelo en una línea."}, {"t0": 18.0, "t1": 31.0, "text": "¿Por qué? Grassmann. Suelo más puerta: dos más dos, menos lo que comparten. Pero en erre tres no cabe más de tres. Así que comparten, como mínimo, una recta."}, {"t0": 31.0, "t1": 41.0, "text": "Calcularla es de cabeza: suelo, z igual a cero. Puerta, x igual a cero. Solo queda y libre: el eje y. Mírala de punta: un punto."}, {"t0": 41.0, "t1": 50.0, "text": "Segunda trampa: la unión. Uno, cero, cero está en el suelo. Cero, cero, uno, en la puerta. Su suma… no está en ninguno. La unión NO es subespacio."}, {"t0": 50.0, "t1": 57.0, "text": "Para el examen: intersección, juntas ecuaciones. Suma, juntas generadores."}];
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

1. Ninguna puerta toca el suelo en un solo punto 🚪 (Grassmann)
2. La pregunta de la P1 que suspende a medio grupo | Álgebra Lineal
3. Abre la puerta como quieras: la recta sigue ahí

**Descripción:** La fórmula de Grassmann con una puerta y el suelo: dos planos de ℝ³ por el origen SIEMPRE comparten una recta. Cómo calcular E ∩ F (juntar ecuaciones), E + F (juntar generadores) y por qué E ∪ F no es subespacio. Cuentas de cabeza. Guárdalo para la P1. 📌

**Hashtags:** #algebralineal #grassmann #subespacios #matematicas #universidad #ingenieria #examen #estudiar #3blue1brown #matesfaciles #upc #fyp

**Comentario fijado:** 📌 PREGUNTA TRAMPA: en ℝ⁴, F y G son dos planos (dim 2) por el origen. ¿Tienen que compartir una recta como el suelo y la puerta? SÍ o NO 👇 (pista: haz Grassmann con 4 en vez de 3)
