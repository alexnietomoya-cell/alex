"""Monta la pista de voz de un short v3 a partir de las escenas TTS y escribe timing.json para la página 3D.

Uso: python tools/v3_voz.py <voz_dir/slug> --out out/v3/voz/<slug> [--pausa 2:3.5] [--gap 0.28] [--lead 0.35] [--tail 1.4]
  --pausa id:seg  silencio extra DESPUÉS de la escena id (retos: tiempo para pensar + cuenta atrás)
timing.json = {dur, fps, scenes:[{id,start,end,text,words:[[w,s,e],...]}], pausas:[[a,b],...], env:[0..1 por fotograma]}
"""
import argparse
import json
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from shorts.audio import SR, load_audio, save_wav  # noqa: E402


def atempo(au: np.ndarray, k: float) -> np.ndarray:
    import subprocess
    r = subprocess.run(["ffmpeg", "-v", "error", "-f", "f32le", "-ac", "1", "-ar", str(SR), "-i", "-", "-af", f"atempo={k:.4f}",
                        "-f", "f32le", "-ac", "1", "-ar", str(SR), "-"], input=au.astype(np.float32).tobytes(), capture_output=True, check=True)
    return np.frombuffer(r.stdout, np.float32).copy()


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("vozdir")
    ap.add_argument("--out", required=True)
    ap.add_argument("--pausa", action="append", default=[])
    ap.add_argument("--gap", type=float, default=0.28)
    ap.add_argument("--lead", type=float, default=0.35)
    ap.add_argument("--tail", type=float, default=1.4)
    ap.add_argument("--fps", type=int, default=30)
    ap.add_argument("--max-wps", type=float, default=3.0)
    a = ap.parse_args()
    pausas = {int(p.split(":")[0]): float(p.split(":")[1]) for p in a.pausa}
    vd = Path(a.vozdir)
    metas = sorted(vd.glob("escena_*.json"))
    t = a.lead
    chunks, scenes, plist = [], [], []
    for m in metas:
        sid = int(m.stem.split("_")[1])
        meta = json.loads(m.read_text(encoding="utf-8"))
        au = load_audio(m.with_suffix(".mp3"))
        # recorta silencio inicial/final del TTS para un ritmo más prieto
        nz = np.flatnonzero(np.abs(au) > 0.01)
        i0 = max(0, nz[0] - int(0.03 * SR)) if len(nz) else 0
        i1 = min(len(au), nz[-1] + int(0.08 * SR)) if len(nz) else len(au)
        au = au[i0:i1]
        # ritmo máximo ~3 palabras/s (Alex pidió voz lenta): ralentiza sin cambiar el tono
        wps = len(meta["words"]) / max(0.5, len(au) / SR)
        k = 1.0
        if wps > a.max_wps:
            k = max(0.86, a.max_wps / wps)
            au = atempo(au, k)
        off = t - (i0 / SR) / k
        words = [[w, round(s / k + off, 3), round(e / k + off, 3)] for w, s, e in meta["words"]]
        chunks.append((t, au))
        scenes.append({"id": sid, "start": round(t, 3), "end": round(t + len(au) / SR, 3), "text": meta["text"],
                       "emocion": meta.get("emocion", ""), "words": words})
        t += len(au) / SR + a.gap
        if sid in pausas:
            plist.append([round(t, 3), round(t + pausas[sid], 3)])
            t += pausas[sid]
    dur = t - a.gap + a.tail
    voice = np.zeros(int(dur * SR) + 1, np.float32)
    for st, au in chunks:
        i = int(st * SR)
        voice[i:i + len(au)] += au
    hop = SR // a.fps
    nf = int(np.ceil(dur * a.fps))
    pad = np.zeros(nf * hop, np.float32)
    pad[:min(len(voice), nf * hop)] = voice[:nf * hop]
    rms = np.sqrt((pad.reshape(nf, hop) ** 2).mean(axis=1))
    env = np.clip(rms / (np.percentile(rms[rms > 0], 95) + 1e-9), 0, 1)
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    save_wav(out / "voice.wav", voice)
    (out / "timing.json").write_text(json.dumps({"dur": round(dur, 3), "fps": a.fps, "scenes": scenes, "pausas": plist,
                                                  "env": [round(float(x), 3) for x in env]}, ensure_ascii=False), encoding="utf-8")
    print(f"[v3_voz] {vd.name}: {dur:.1f} s, {len(scenes)} escenas -> {out}")


if __name__ == "__main__":
    main()
