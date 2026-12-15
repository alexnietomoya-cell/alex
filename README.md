# Shorts d'Àlgebra Lineal

Pipeline en Python que convierte un guion (o un tema / apuntes con un LLM) en un vídeo
vertical **1080x1920 a 30 fps** listo para TikTok y Reels: voz, subtítulos palabra a palabra,
diagramas de vectores animados, tarjetas con fórmulas, efectos de sonido y la mascota
(el castor *Armado de Ingenio*).

```
script.json ─► voz por escena (edge-tts) ─► tiempos por palabra ─► línea de tiempo
            ─► fondos + Ken Burns ─► titular, tarjeta/diagrama, mascota, subtítulos ─► MP4
```

## Instalación (Windows, también Surface ARM64)

1. **Python 3.11–3.13** desde python.org. En ARM64 coge el instalador *ARM64*; si alguna
   dependencia no instala, usa el de *x64*: funciona por emulación, solo algo más lento.
2. **FFmpeg**: no hace falta instalarlo aparte. MoviePy usa el que trae `imageio-ffmpeg`.
   Si prefieres el tuyo: `winget install Gyan.FFmpeg`.
3. En una terminal dentro de la carpeta del proyecto:

```powershell
py -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
copy .env.example .env     # opcional: nada es obligatorio
```

## Uso

```powershell
python make_video.py                 # short de ejemplo: independencia lineal (Tema 1)
python make_video.py --draft         # media resolución, para revisar rápido
python make_video.py --script inputs/mi_guion.json
python make_video.py --voz ca-ES-EnricNeural      # narración en catalán (si el guion está en catalán)
python make_video.py --fondo pexels               # fotos de stock (PEXELS_API_KEY gratis)
python make_video.py --tts dummy                  # sin red: comprueba el montaje sin voz real
```

El vídeo sale en `output/`. Junto a él se guardan el guion usado y una carpeta `_work`
con el audio por escena y `timeline.json` (tiempos exactos de cada palabra).

### Generar el guion con un LLM (opcional, de pago)

```powershell
pip install anthropic
python make_video.py --apuntes inputs/tema2.pdf --tema "Aplicaciones lineales"
```

Necesita `ANTHROPIC_API_KEY` (o `ant auth login`). La API de Claude se paga por uso
(céntimos por guion). La alternativa gratuita es pedirle el `script.json` a Claude en el chat
del proyecto y pasarlo con `--script`.

## Formato de `script.json`

Cada escena tiene `texto_narracion`, `texto_pantalla`, `prompt_visual`, `emocion`
(`entusiasmo`, `curiosidad`, `calma`, `serio`, `divertido`, `sorpresa`) y, opcionalmente,
`palabras_clave` (se resaltan en verde), `tarjeta` (título + 1-3 puntos), `diagrama`
(vectores 2D que se dibujan uno tras otro; `desde` encadena punta con cola) y `graficos`:
gráficos cortos (`formula`, `check`, `cruz`, `texto`, `matriz`, `vectores`) que saltan justo
cuando la voz dice `en_palabra`. La escena `hook` lleva zoom de golpe, sacudida e impacto sonoro. Ver
`inputs/algebra_t1_independencia.json` y el modelo completo en `src/shorts/schema.py`.

Consejo: escribe las fórmulas **como se pronuncian** en `texto_narracion` ("erre ene") y con
símbolos en `texto_pantalla` / `tarjeta` ("ℝⁿ").

## Módulos

| Módulo | Qué hace |
|---|---|
| `script_gen.py` | Apuntes `.txt`/`.pdf` o tema → `script.json` validado (Claude, salida estructurada) |
| `tts/` | Proveedores intercambiables: `edge` (gratis, con tiempos por palabra), `openai`, `elevenlabs` (preparados, sin probar), `dummy` |
| `subtitles.py` | Agrupa en bloques de 2-4 palabras; palabra activa en amarillo, clave en verde |
| `graphics.py` | Titulares, subtítulos, tarjetas y diagramas de vectores (Pillow) |
| `backgrounds.py` | Fondo generado, foto de Pexels o vídeo propio; efecto Ken Burns |
| `mascot.py` | Castor: secuencias 3D pre-renderizadas o títere 2D de reserva |
| `sfx.py` | Whoosh, pop y ding sintetizados (o tus `.wav` en `assets/sfx/`) |
| `pipeline.py` | Orquesta todo y renderiza con MoviePy |

## La mascota

- **Castor 3D (por defecto)**: modelado con Blender en `tools/build_mascot3d.py`. Se renderiza
  una vez un atlas de sprites (`assets/mascot/rig3d/`): 5 posiciones de boca, ojos abiertos o
  cerrados y 4 expresiones. En el vídeo, la boca sigue el volumen de la voz fotograma a
  fotograma, parpadea al azar y la expresión cambia con la `emocion` de la escena. Para
  regenerarlo: `pip install bpy` (Python 3.13) y `python tools/build_mascot3d.py`.
- **Secuencias 3D externas**: pon secuencias PNG con transparencia en `assets/mascot/3d/idle/`, `talk/` y
  opcionalmente `surprise/` (0001.png, 0002.png… a 30 fps). Se renderizan una sola vez en
  Blender y se reutilizan en todos los vídeos. Con ellas, `--mascota auto` las usa solas.
- **2D (reserva)**: recortes de la hoja de personaje (`tools/extract_mascot.py`). Cambia de
  expresión según la emoción y abre la boca con el volumen de la voz.

## Limitaciones conocidas

- edge-tts usa un servicio no oficial de Microsoft: puede fallar o cambiar sin aviso.
  Solo ajusta velocidad y tono; no tiene estilos emocionales en español.
- La hoja del castor es de baja resolución (1344x756): el títere 2D se ve algo blando.
- Los proveedores OpenAI y ElevenLabs están preparados pero no probados.
- Usa material con licencia para fondos de vídeo (el gameplay suele tener copyright).

Fuentes incluidas: Inter (OFL) y DejaVu Sans (licencia libre), ver `assets/fonts/`.

## Publicar en TikTok e Instagram

`tools/publicar.py` planifica la serie y deja cada día listo para programar (no publica solo: TikTok deja en privado lo que sube una app no auditada y la API de Instagram pide cuenta profesional y app de Meta).

```bash
python tools/publicar.py calendario --inicio 2026-12-19 --examen 2027-01-18   # fechas + PDF + .ics
python tools/publicar.py renderizar --tema 1 2     # renderiza lo que falte en output/serie/
python tools/publicar.py estado                    # qué está hecho y qué urge
python tools/publicar.py preparar                  # output/publicar/<fecha>_<hora>_<id>/ con vídeo, textos y portada
python tools/publicar.py hoy                       # textos de hoy (copia el de TikTok al portapapeles en Windows)
```

Textos, ganchos y hashtags de cada short: `publicacion/shorts.json`. Programa en TikTok Studio (hasta 30 días antes) y en Meta Business Suite; `publicacion/calendario_publicacion.ics` se importa en Google Calendar con un aviso 30 min antes.
