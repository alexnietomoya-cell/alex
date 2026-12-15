import os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, '..', 'tema1')
sys.path.insert(0, HERE)
from scenes import SHORTS
from docs_text import DOCS
MAN = {'t1_short_a_generadores': ('t1_short_a_generadores.py', 'ShortA_Generadores'),
       't1_short_b_dos_planos': ('t1_short_b_dos_planos.py', 'ShortB_DosPlanos'),
       't1_short_c_tripode': ('t1_short_c_tripode.py', 'ShortC_Tripode')}
def clean(s): return re.sub(r'\s*\[[^\]]*\]\s*', ' ', s).strip()
def fmt(t): return f"{t:04.1f}".replace('.', ',')
for letra, sh, d in zip('ABC', SHORTS, DOCS):
    py, cls = MAN[sh['slug']]
    code = open(f'{OUT}/manim/{py}', encoding='utf-8').read()
    html = open(f"{OUT}/webgl/{sh['slug']}.html", encoding='utf-8').read()
    nw = sum(len(clean(v[2]).split()) for v in sh['voice'])
    o = []
    o.append(f"# Tema 1 · {d['nombre']}: «{d['titulo']}»\n")
    o.append(f"Formato 9:16 (1080×1920), {sh['duration']} s, narración en castellano. Archivos: `manim/{py}` y `webgl/{sh['slug']}.html`.\n")
    o.append("## 1. Concepto 3D y retención\n")
    o.append(f"**Subtema del temario.** {d['subtema']}\n\n**Fuente.** {d['fuente']}\n\n**Metáfora visual 3D.** {d['metafora']}\n")
    o.append("**3 variantes de hook (0–2,5 s):**\n")
    for i, (k, h) in enumerate(d['hooks'], 1):
        o.append(f"{i}. **{k}.** {h}")
    o.append("\nLa versión montada en el código es la 1 (choque visual); las otras dos sirven para un test A/B cambiando solo la primera frase de voz y el rótulo.\n")
    o.append("## 2. Guion de voz en off literal\n")
    o.append(f"{nw} palabras habladas en {sh['duration']} s (≈ {nw/sh['duration']:.1f} palabras/s). Con `es-ES-AlvaroNeural` cuadra a velocidad +8 % a +12 %; si al generar el audio sobra o falta tiempo, ajusta `rate` antes que recortar texto. Las pausas van entre corchetes y **no se leen**.\n")
    for a, b, txt, cam in sh['voice']:
        o.append(f"**[{fmt(a)} – {fmt(b)} s]** {cam}  \n{txt}\n")
    o.append("**Texto limpio para TTS** (sin marcas):\n")
    o.append("```text\n" + "\n".join(clean(v[2]) for v in sh['voice']) + "\n```\n")
    o.append("## 3. Storyboard 3D y dirección de arte\n")
    o.append("Estética: fondo oscuro `#0B0F1A` con neón (cian `#22D3EE`, magenta `#F472B6`, amarillo `#FACC15`, verde `#4ADE80`, rojo `#F87171`). Zona segura: textos entre el 5 % y el 30 % superior; el 25 % inferior queda libre para los subtítulos del pipeline y la interfaz de TikTok.\n")
    o.append("| Tiempo | Objetos 3D | Cámara | Luz / color | HUD fijo | SFX |\n|---|---|---|---|---|---|")
    for r in d['storyboard']:
        o.append("| " + " | ".join(r) + " |")
    o.append("\n## 4. Desarrollo matemático en LaTeX\n")
    for k, tex in d['latex']:
        o.append(f"**{k}**\n\n```latex\n{tex}\n```\n")
    o.append("## 5. Código 3D completo (Manim `ThreeDScene`)\n")
    o.append(f"Render final: `manim {py} {cls}` (1080×1920, 30 fps; el archivo ya fija la resolución). Borrador rápido: `manim -ql {py} {cls}`.\n")
    o.append("```python\n" + code.rstrip() + "\n```\n")
    o.append("## 6. Escena 3D interactiva (HTML + Three.js)\n")
    o.append("Abre el archivo con doble clic (necesita internet para cargar Three.js y KaTeX desde jsDelivr). Controles: espacio = pausa, R = reiniciar, B = fondo oscuro/croma verde, H = ocultar la interfaz para grabar, C = subtítulos del guion, ratón = órbita (desactiva la cámara automática; el botón 🎥 la recupera). Parámetros de URL: `?bg=chroma`, `?rec=1`, `?t=20`, `?loop=0`.\n")
    o.append("Para grabar a 60 fps: maximiza la ventana en una pantalla vertical o con la ventana alta, pulsa H y graba con OBS (captura de ventana, 60 fps). El lienzo siempre mantiene 9:16.\n")
    o.append("```html\n" + html.rstrip() + "\n```\n")
    o.append("## 7. Pack de publicación\n")
    p = d['pub']
    o.append("**Títulos (alto CTR):**\n")
    for i, t in enumerate(p['titulos'], 1): o.append(f"{i}. {t}")
    o.append(f"\n**Descripción:** {p['descripcion']}\n\n**Hashtags:** {p['hashtags']}\n\n**Comentario fijado:** {p['comentario']}\n")
    open(f"{OUT}/{ {'A':'short_A_dron','B':'short_B_puerta','C':'short_C_tripode'}[letra] }.md", 'w', encoding='utf-8').write("\n".join(o))
    print(letra, nw, len("\n".join(o)))
