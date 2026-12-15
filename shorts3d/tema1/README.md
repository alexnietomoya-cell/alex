# Álgebra Lineal en 3D · Tema 1 · 3 shorts

## Paso 1 · Temario (Drive, Q1 › Àlgebra Lineal)

No hay un único documento con los 7 temas: el índice sale del «Resum temes 1-4 (PowerPoint)» del profesor (temas 1-4) y de las fichas «artilleria» de los temas 5, 6 y 7.

1. **Espais vectorials**: combinación e independencia lineal, rango, generadores, bases, subespacios, Grassmann.
2. **Matrius i sistemes d'equacions lineals**: operaciones, rango, Gauss, inversa, Rouché-Frobenius.
3. **Determinants**: Gauss, Laplace, Vandermonde, bloques, Cramer, inversa, rango por menores.
4. **Aplicacions lineals**: condiciones de linealidad, núcleo e imagen, matriz asociada, cambio de base.
5. **Espai euclidià**: formas bilineales, producto escalar, Gram-Schmidt, ortogonal y proyección.
6. **Reducció d'endomorfismes**: valores y vectores propios, diagonalización, potencias, Cayley-Hamilton.
7. **Operadors i teoremes espectrals**: operador traspuesto, simétricos y ortogonales, teorema espectral.

## Los 3 shorts del Tema 1 (narración en castellano, 57 s, 9:16)

| Short | Idea cotidiana | Concepto | Producción | Manim | WebGL |
|---|---|---|---|---|---|
| A · Intuición 3D | Un dron con 3 botones que nunca despega | ⟨S⟩, independencia, rango, base | [short_A_dron.md](short_A_dron.md) | `manim/t1_short_a_generadores.py` | `webgl/t1_short_a_generadores.html` |
| B · Error de examen | Una puerta siempre toca el suelo en una línea | Grassmann, F ∩ G, F + G, la unión no es subespacio | [short_B_puerta.md](short_B_puerta.md) | `manim/t1_short_b_dos_planos.py` | `webgl/t1_short_b_dos_planos.html` |
| C · Aplicación | El trípode del móvil se cae con los pies en fila | ¿v ∈ ⟨S⟩?, base de ℝ³, rango | [short_C_tripode.md](short_C_tripode.md) | `manim/t1_short_c_tripode.py` | `webgl/t1_short_c_tripode.html` |

`render/` tiene los MP4 de Manim ya renderizados (1080×1920, 30 fps, sin audio) y `clips/` las versiones sin textos para meterlas dentro de otros vídeos.

## Cómo renderizar en la Surface (Windows)

```bat
pip install manim
REM LaTeX: instala MiKTeX (paquetes bajo demanda) y FFmpeg en el PATH
cd manim
manim -ql t1_short_a_generadores.py ShortA_Generadores     REM borrador rápido
manim t1_short_a_generadores.py ShortA_Generadores         REM final 1080x1920 30 fps
set SIN_HUD=1 && manim t1_short_a_generadores.py ShortA_Generadores   REM solo el 3D
```

En el contenedor, el render final 1080×1920 de cada short tarda unos minutos. En la Surface con Python x64 emulado puede tardar mucho más: haz primero el borrador con `-ql`.

## Cómo grabar la versión WebGL

Abre el `.html` con doble clic (necesita internet: carga Three.js y KaTeX de jsDelivr). Teclas: espacio pausa, R reinicia, B cambia entre fondo oscuro y croma verde, H oculta la interfaz, C muestra el guion como subtítulos. Graba la ventana con OBS a 60 fps.

## Audio

El guion limpio para TTS está en cada documento, sección 2. Voz recomendada: `es-ES-AlvaroNeural`, velocidad entre +0 % y +8 % (los guiones tienen unas 120-145 palabras para 57 s, a propósito más lentos). Si la voz acaba antes o después de 57 s, ajusta `rate` y no los tiempos del vídeo.
