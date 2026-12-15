"""Genera SOLO la voz (edge-tts) de los guiones, con tiempos por palabra.

Pensado para la Surface: la voz necesita la red de Microsoft, pero el vídeo se
monta en otra máquina más rápida con `make_video.py --tts pregrabada --voz-dir`.
Solo depende de `edge-tts`.

Uso:
  python tools/tts_only.py textos.json --out voz
  (textos.json = {"slug": [[id, emocion, texto], ...], ...})
  python tools/tts_only.py inputs/serie/*.json --out voz   (guiones completos)
"""
import argparse
import asyncio
import json
import sys
from pathlib import Path

import edge_tts

PROSODY = {
    "entusiasmo": ("+14%", "+6Hz"), "divertido": ("+12%", "+4Hz"), "sorpresa": ("+10%", "+8Hz"),
    "curiosidad": ("+8%", "+2Hz"), "calma": ("+2%", "-2Hz"), "serio": ("+0%", "-5Hz"),
}


async def one(text, emocion, voice, mp3):
    rate, pitch = PROSODY.get(emocion, ("+8%", "+0Hz"))
    comm = edge_tts.Communicate(text, voice, rate=rate, pitch=pitch, boundary="WordBoundary")
    words = []
    with open(mp3, "wb") as f:
        async for ch in comm.stream():
            if ch["type"] == "audio":
                f.write(ch["data"])
            elif ch["type"] == "WordBoundary":
                s = ch["offset"] / 1e7
                words.append([ch["text"], round(s, 3), round(s + ch["duration"] / 1e7, 3)])
    return words


def load(paths):
    jobs = {}
    for p in paths:
        d = json.loads(Path(p).read_text(encoding="utf-8"))
        if "escenas" in d:  # guion completo
            jobs[Path(p).stem] = [[e["id"], e["emocion"], e["texto_narracion"]] for e in d["escenas"]]
        else:
            jobs.update(d)
    return jobs


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("inputs", nargs="+")
    ap.add_argument("--out", default="voz")
    ap.add_argument("--voz", default="es-ES-AlvaroNeural")
    a = ap.parse_args()
    jobs = load(a.inputs)
    ok = fail = 0
    for slug, escenas in jobs.items():
        d = Path(a.out) / slug
        d.mkdir(parents=True, exist_ok=True)
        for sid, emocion, text in escenas:
            mp3, meta = d / f"escena_{sid:02d}.mp3", d / f"escena_{sid:02d}.json"
            if meta.exists() and json.loads(meta.read_text(encoding="utf-8")).get("text") == text and mp3.exists():
                continue
            for intento in range(3):
                try:
                    words = asyncio.run(one(text, emocion, a.voz, mp3))
                    meta.write_text(json.dumps({"text": text, "emocion": emocion, "voice": a.voz, "words": words},
                                               ensure_ascii=False), encoding="utf-8")
                    ok += 1
                    break
                except Exception as e:  # red inestable: reintenta
                    print(f"  reintento {slug}/{sid}: {e}", file=sys.stderr)
            else:
                fail += 1
        print(f"[voz] {slug}: {len(escenas)} escenas")
    print(f"Hecho: {ok} nuevas, {fail} fallidas -> {Path(a.out).resolve()}")


if __name__ == "__main__":
    main()
