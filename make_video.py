"""Genera un short vertical 1080x1920 con un solo comando.

Ejemplos:
  python make_video.py                                   # short de ejemplo (Álgebra Lineal T1)
  python make_video.py --script inputs/newton_script.json
  python make_video.py --tema "Momento flector en vigas"  # necesita credenciales de Claude
  python make_video.py --apuntes inputs/tema2.pdf --tema "Matrices"
  python make_video.py --draft                           # 540x960, para revisar rápido
"""
from __future__ import annotations

import os
import argparse
import re
import sys
import time
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "src"))

from shorts.config import EDGE_VOICE, OUTPUT, TTS_PROVIDER, RenderConfig  # noqa: E402
from shorts.pipeline import run  # noqa: E402
from shorts.script_gen import build_script, load_script  # noqa: E402

DEFAULT_SCRIPT = ROOT / "inputs" / "algebra_t1_independencia.json"


def slug(s: str) -> str:
    s = unicodedata.normalize("NFD", s.lower())
    s = "".join(c for c in s if unicodedata.category(c) != "Mn")
    return re.sub(r"[^a-z0-9]+", "_", s).strip("_")[:50] or "short"


def main() -> None:
    ap = argparse.ArgumentParser(description="Tema o apuntes -> short educativo vertical")
    src = ap.add_argument_group("entrada (elige una; por defecto el ejemplo de Álgebra Lineal)")
    src.add_argument("--script", type=Path, help="script.json ya escrito (no llama al LLM)")
    src.add_argument("--tema", help="tema del vídeo (usa el LLM)")
    src.add_argument("--apuntes", type=Path, help="apuntes .txt o .pdf (usa el LLM)")
    ap.add_argument("--tts", default=TTS_PROVIDER, help="edge (gratis, por defecto) | openai | elevenlabs | dummy (sin red, sin voz real) | pregrabada (voz hecha con tools/tts_only.py)")
    ap.add_argument("--voz-dir", default=None, help="carpeta con voz pregrabada (tools/tts_only.py), con --tts pregrabada")
    ap.add_argument("--voz", default=EDGE_VOICE, help="voz de edge-tts, ej. es-ES-AlvaroNeural, es-ES-ElviraNeural, ca-ES-EnricNeural")
    ap.add_argument("--fondo", default="procedural", help="procedural | pexels | video:ruta.mp4")
    ap.add_argument("--mascota", default="auto", help="auto | 3d | 2d | none")
    ap.add_argument("--fps", type=int, default=30)
    ap.add_argument("--draft", action="store_true", help="render a media resolución (540x960)")
    ap.add_argument("--sin-sfx", action="store_true")
    ap.add_argument("--musica", default="auto", help="auto | house | pop | trap | funk | synthwave | dnb | animada | lofi")
    ap.add_argument("--sin-tension", action="store_true", help="sin parones de música ni efectos de tensión")
    ap.add_argument("--sin-musica", action="store_true", help="sin música de fondo (pon tu pista en assets/music/)")
    ap.add_argument("--preview", action="store_true", help="guarda también algunos fotogramas PNG")
    ap.add_argument("--b3d", default=None, help="carpeta de fotogramas Blender (tools/b3d_render.py) para las escenas 3D")
    ap.add_argument("--solo-3d", action="store_true", help="solo escribe los jobs Blender en --b3d y termina")
    ap.add_argument("--out", type=Path, help="ruta del .mp4 de salida")
    a = ap.parse_args()
    if a.voz_dir:
        os.environ["VOZ_DIR"] = a.voz_dir

    OUTPUT.mkdir(exist_ok=True)
    t0 = time.time()
    if a.script:
        guion = load_script(a.script)
    elif a.tema or a.apuntes:
        tmp = OUTPUT / f"{slug(a.tema or a.apuntes.stem)}_script.json"
        guion = build_script(a.tema, a.apuntes, tmp)
        print(f"[guion] guardado en {tmp}")
    else:
        guion = load_script(DEFAULT_SCRIPT)
        print(f"[guion] ejemplo: {DEFAULT_SCRIPT.name}")

    cfg = RenderConfig(fps=a.fps, sfx=not a.sin_sfx, music=not a.sin_musica, music_style=a.musica, tension=not a.sin_tension)
    if a.b3d:
        cfg.b3d_dir = str(a.b3d)
    if a.draft:
        cfg = cfg.scaled(0.5)
    out = a.out or OUTPUT / f"{slug(guion.titulo)}{'_draft' if a.draft else ''}.mp4"
    out.parent.mkdir(parents=True, exist_ok=True)
    # guarda el guion usado junto al vídeo, para poder reproducirlo
    (out.parent / f"{out.stem}_script.json").write_text(guion.model_dump_json(indent=2), encoding="utf-8")

    mascot = {"2d": "2d", "3d": "3d", "none": "none"}.get(a.mascota, "auto")
    run(guion, out, cfg, tts=a.tts, voice=a.voz, bg=a.fondo, mascot=mascot,
        preview_frames=[1.0, 8.0, 20.0, 35.0, 50.0] if a.preview else None, solo_3d=a.solo_3d)
    print(f"\nListo en {time.time() - t0:.0f}s: {out}")


if __name__ == "__main__":
    main()
