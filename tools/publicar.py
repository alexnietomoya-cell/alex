#!/usr/bin/env python3
"""Planificación y publicación de la serie en TikTok e Instagram Reels.

No publica solo: las APIs oficiales no lo permiten sin una app auditada
(TikTok deja en privado todo lo que sube una app no auditada) o sin cuenta
profesional + app de Meta. Lo que hace es dejarlo todo listo para programar
en TikTok Studio y Meta Business Suite en pocos minutos.

Uso (desde la raíz del repo):
  python tools/publicar.py calendario            # fechas + PDF + .ics
  python tools/publicar.py calendario --inicio 2026-12-21 --examen 2027-01-14
  python tools/publicar.py renderizar --tema 1 2  # renderiza los shorts que falten
  python tools/publicar.py estado                # qué está renderizado y qué urge
  python tools/publicar.py preparar              # carpeta por día con vídeo, textos y portada
  python tools/publicar.py hoy                   # abre la carpeta de hoy y copia el texto de TikTok
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import os
import re
import shutil
import subprocess
import sys
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PUB = ROOT / "publicacion"
DATOS = PUB / "shorts.json"
CAL = PUB / "calendario.json"
SALIDA_PDF = PUB / "calendario_publicacion.pdf"
SALIDA_ICS = PUB / "calendario_publicacion.ics"
PAQUETES = ROOT / "output" / "publicar"
RENDER = ROOT / "output" / "serie"

# Supuestos por defecto (cámbialos con --inicio / --examen).
INICIO = dt.date(2026, 12, 19)
EXAMEN = dt.date(2027, 1, 18)  # SUPUESTO: fecha del P3 no confirmada
MARGEN_EXAMEN = 2              # el último short sale como tarde 2 días antes
MARGEN_RENDER = 2              # renderizado y programado 2 días antes de salir

HORA_LABORABLE = "19:30"
HORA_FINDE = "12:00"
HORAS_DOBLE = ("13:00", "20:30")
# Días con horario de fin de semana (festivos o noches de cena familiar).
FESTIVOS = {dt.date(2026, 12, 24), dt.date(2026, 12, 25), dt.date(2026, 12, 26),
            dt.date(2026, 12, 31), dt.date(2027, 1, 1), dt.date(2027, 1, 6)}

DIAS = ["dl", "dt", "dc", "dj", "dv", "ds", "dg"]
TEMAS = {
    "1": "Espais vectorials", "2": "Matrius i sistemes", "3": "Determinants",
    "4": "Aplicacions lineals", "5": "Espai euclidià", "6": "Reducció d'endomorfismes",
    "7": "Operadors i teoremes espectrals",
}


def slug(s: str) -> str:
    s = unicodedata.normalize("NFD", s.lower())
    s = "".join(c for c in s if unicodedata.category(c) != "Mn")
    return re.sub(r"[^a-z0-9]+", "_", s).strip("_")[:50] or "short"


def cargar_datos() -> dict:
    return json.loads(DATOS.read_text(encoding="utf-8"))


# ---------------------------------------------------------------- calendario
def calcular(inicio: dt.date, examen: dt.date) -> list[dict]:
    shorts = cargar_datos()["shorts"]
    n = len(shorts)
    ultimo = examen - dt.timedelta(days=MARGEN_EXAMEN)
    dias = (ultimo - inicio).days + 1
    if dias <= 0:
        sys.exit(f"El inicio ({inicio}) es posterior al último día útil ({ultimo}).")
    if dias * 2 < n:
        sys.exit(f"No caben {n} shorts en {dias} días ni publicando 2 al día: adelanta --inicio.")
    dobles = max(0, n - dias)            # días con 2 publicaciones (al final, cerca del examen)
    usados = min(dias, n)
    huecos: list[tuple[dt.date, str]] = []
    for i in range(usados):
        d = inicio + dt.timedelta(days=i)
        if i >= usados - dobles:
            huecos += [(d, HORAS_DOBLE[0]), (d, HORAS_DOBLE[1])]
        else:
            finde = d.weekday() >= 5 or d in FESTIVOS
            huecos.append((d, HORA_FINDE if finde else HORA_LABORABLE))
    cal = []
    for k, (s, (d, h)) in enumerate(zip(shorts, huecos), 1):
        cal.append({
            "n": k, "id": s["id"], "tema": s["id"].split(".")[0], "titulo": s["titulo"],
            "fecha": d.isoformat(), "hora": h,
            "render_antes_de": (d - dt.timedelta(days=MARGEN_RENDER)).isoformat(),
            "script": s["script"],
        })
    return cal


def leer_calendario() -> list[dict]:
    if not CAL.exists():
        sys.exit("Falta publicacion/calendario.json: ejecuta antes `python tools/publicar.py calendario`.")
    return json.loads(CAL.read_text(encoding="utf-8"))["publicaciones"]


# ---------------------------------------------------------------- textos
def textos(s: dict) -> tuple[str, str]:
    c = cargar_datos()["comunes"]
    tags_tt = " ".join(dict.fromkeys(s["tags"] + c["tags_tiktok"]))
    tags_ig = " ".join(dict.fromkeys(s["tags"] + c["tags_instagram"]))
    tiktok = f"{s['gancho']}\n{s['titulo']} en 60 segundos · {s['busqueda']}\n{c['cta_tiktok']}\n{tags_tt}"
    insta = (f"{s['gancho']}\n\n{s['titulo']}, en 60 segundos y pensado para aprobar Álgebra Lineal.\n"
             f"{c['cta_instagram']}\n\n{s['busqueda']}\n\n{tags_ig}")
    return tiktok, insta


# ---------------------------------------------------------------- vídeos
def carpetas_video(extra: Path | None) -> list[Path]:
    home = Path.home()
    cands = [extra] if extra else []
    cands += [RENDER, ROOT / "output"]
    for esc in ("Desktop", "Escritorio", "OneDrive/Desktop", "OneDrive/Escritorio"):
        cands.append(home / esc / "Algebra Armada")
    return [p for p in cands if p and p.is_dir()]


def buscar_video(p: dict, carpetas: list[Path]) -> Path | None:
    stem = Path(p["script"]).stem
    nombres = {stem}
    sp = ROOT / p["script"]
    if sp.exists():
        nombres.add(slug(json.loads(sp.read_text(encoding="utf-8"))["titulo"]))
    for c in carpetas:
        for f in sorted(c.rglob("*.mp4")):
            if f.stem in nombres and "draft" not in f.stem and f.parent.name != "publicar":
                return f
    return None


# ---------------------------------------------------------------- PDF
def _fuentes():
    from reportlab.pdfbase import pdfmetrics
    from reportlab.pdfbase.ttfonts import TTFont
    pares = [
        ("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"),
        ("C:/Windows/Fonts/segoeui.ttf", "C:/Windows/Fonts/segoeuib.ttf"),
        ("C:/Windows/Fonts/arial.ttf", "C:/Windows/Fonts/arialbd.ttf"),
    ]
    for reg, neg in pares:
        if Path(reg).exists() and Path(neg).exists():
            pdfmetrics.registerFont(TTFont("F", reg))
            pdfmetrics.registerFont(TTFont("FB", neg))
            pdfmetrics.registerFontFamily("F", normal="F", bold="FB", italic="F", boldItalic="FB")
            return "F", "FB"
    return "Helvetica", "Helvetica-Bold"


COLORES = {"1": "#2E86DE", "2": "#10AC84", "3": "#EE5253", "4": "#F79F1F",
           "5": "#8854D0", "6": "#0ABDE3", "7": "#5F27CD"}


def generar_pdf(cal: list[dict], inicio: dt.date, examen: dt.date, destino: Path) -> None:
    from reportlab.lib import colors
    from reportlab.lib.pagesizes import A4, landscape
    from reportlab.lib.styles import ParagraphStyle
    from reportlab.lib.units import mm
    from reportlab.platypus import (PageBreak, Paragraph, SimpleDocTemplate, Spacer, Table,
                                    TableStyle)

    F, FB = _fuentes()
    st = {
        "h1": ParagraphStyle("h1", fontName=FB, fontSize=22, leading=26, spaceAfter=4),
        "h2": ParagraphStyle("h2", fontName=FB, fontSize=14, leading=18, spaceBefore=8, spaceAfter=4),
        "p": ParagraphStyle("p", fontName=F, fontSize=10, leading=13.5),
        "s": ParagraphStyle("s", fontName=F, fontSize=8, leading=10),
        "c": ParagraphStyle("c", fontName=F, fontSize=7.5, leading=9),
    }
    P = lambda t, k="p": Paragraph(t, st[k])  # noqa: E731
    doc = SimpleDocTemplate(str(destino), pagesize=landscape(A4), leftMargin=14 * mm,
                            rightMargin=14 * mm, topMargin=12 * mm, bottomMargin=12 * mm,
                            title="Calendari de publicació · Álgebra Armada")
    primero, ultimo = cal[0], cal[-1]
    f = lambda s: dt.date.fromisoformat(s)  # noqa: E731
    el = [P("Calendari de publicació · Álgebra Armada", "h1"),
          P(f"28 shorts d'Àlgebra Lineal (T1–T7) · TikTok i Instagram Reels · "
            f"del {f(primero['fecha']):%d/%m/%Y} al {f(ultimo['fecha']):%d/%m/%Y} · hores de Madrid"),
          Spacer(1, 6)]

    regles = [
        ["Freqüència", "1 short al dia, el mateix fitxer a TikTok i a Reels, en ordre del T1 al T7."
                       + (" Els últims dies, 2 al dia per arribar a l'examen." if len({c['fecha'] for c in cal}) < len(cal) else "")],
        ["Hora", f"Feiners {HORA_LABORABLE}. Caps de setmana i festius {HORA_FINDE}. És una hipòtesi: "
                 "al cap de 2 setmanes, ajusta-la amb les analítiques del compte."],
        ["Supòsits", f"Comences el {inicio:%d/%m} (T1 i T2 ja renderitzats) i el P3 és el {examen:%d/%m/%Y}. "
                     "Si alguna data canvia: python tools/publicar.py calendario --inicio AAAA-MM-DD --examen AAAA-MM-DD"],
        ["Render", f"Cada short ha d'estar renderitzat {MARGEN_RENDER} dies abans de sortir (columna «Render abans de»). "
                   "Amb T1+T2 fets tens 9 dies de coixí per renderitzar la resta."],
        ["Mètriques", "A cada vídeo: % que passa dels 3 primers segons, % que el veu sencer, enviaments i guardats. "
                      "Si no reté, el problema és el ganxo, no l'hora."],
    ]
    t = Table([[P(f"<b>{a}</b>"), P(b)] for a, b in regles], colWidths=[32 * mm, 230 * mm])
    t.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "TOP"), ("LINEBELOW", (0, 0), (-1, -1), 0.3, colors.lightgrey),
                           ("BOTTOMPADDING", (0, 0), (-1, -1), 4)]))
    el += [t, P("Rutina per publicar (uns 10 minuts per tanda)", "h2")]
    passos = [
        "1. <b>python tools/publicar.py renderizar --tema N</b>: renderitza els shorts del tema que faltin.",
        "2. <b>python tools/publicar.py preparar</b>: crea una carpeta per dia a output/publicar/ amb el vídeo, "
        "tiktok.txt, instagram.txt i la portada.",
        "3. <b>TikTok Studio</b> (tiktok.com/tiktokstudio, a l'ordinador): Penja → enganxa tiktok.txt → Programa per a la data i "
        "hora de la carpeta. Deixa programar fins a 30 dies abans; un cop programat no es pot editar, només esborrar i tornar a pujar.",
        "4. <b>Meta Business Suite</b> (business.facebook.com) o l'app d'Instagram amb compte professional: Crea un reel → "
        "enganxa instagram.txt → Programa. Penja sempre el fitxer original, mai el descarregat de TikTok (amb marca d'aigua).",
        "5. El dia de la publicació: <b>python tools/publicar.py hoy</b> obre la carpeta del dia i copia el text de TikTok, "
        "per si prefereixes publicar a mà. Contesta els comentaris de la primera hora.",
    ]
    el += [P(x) for x in passos]
    el += [Spacer(1, 4), P("Llegenda de colors: " + " · ".join(
        f'<font color="{COLORES[k]}"><b>T{k}</b></font> {v}' for k, v in TEMAS.items()), "s")]

    # ---- quadrícules mensuals
    per_dia: dict[dt.date, list[dict]] = {}
    for c in cal:
        per_dia.setdefault(f(c["fecha"]), []).append(c)
    mesos = sorted({(d.year, d.month) for d in per_dia} | {(examen.year, examen.month)})
    noms = ["", "Gener", "Febrer", "Març", "Abril", "Maig", "Juny", "Juliol", "Agost",
            "Setembre", "Octubre", "Novembre", "Desembre"]
    import calendar as _cal
    for (a, m) in mesos:
        el += [PageBreak(), P(f"{noms[m]} {a}", "h1")]
        files = [[P(f"<b>{d}</b>", "s") for d in DIAS]]
        estils = [("GRID", (0, 0), (-1, -1), 0.4, colors.HexColor("#BBBBBB")),
                  ("VALIGN", (0, 0), (-1, -1), "TOP"), ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#F1F2F6"))]
        for r, setmana in enumerate(_cal.Calendar().monthdatescalendar(a, m), 1):
            fila = []
            for ci, d in enumerate(setmana):
                if d.month != m:
                    fila.append("")
                    continue
                txt = f"<b>{d.day}</b>"
                if d in FESTIVOS:
                    txt += ' <font size="6" color="#888888">festiu</font>'
                for c in per_dia.get(d, []):
                    txt += (f'<br/><font color="{COLORES[c["tema"]]}"><b>{c["id"]}</b></font> {c["hora"]}'
                            f'<br/><font size="6.5">{c["titulo"]}</font>')
                if d == examen:
                    txt += '<br/><font color="#C0392B"><b>P3 (suposat)</b></font>'
                    estils.append(("BACKGROUND", (ci, r), (ci, r), colors.HexColor("#FDEDEC")))
                fila.append(P(txt, "c"))
            files.append(fila)
        g = Table(files, colWidths=[38 * mm] * 7, rowHeights=[7 * mm] + [27 * mm] * (len(files) - 1))
        g.setStyle(TableStyle(estils))
        el.append(g)

    # ---- taula detallada
    el += [PageBreak(), P("Llista completa", "h1")]
    cap = ["#", "Data", "Hora", "Short", "Tema", "Render abans de", "TikTok", "Insta"]
    files = [[P(f"<b>{x}</b>", "s") for x in cap]]
    for c in cal:
        d = f(c["fecha"])
        files.append([str(c["n"]), f"{DIAS[d.weekday()]} {d:%d/%m}", c["hora"],
                      P(f'<font color="{COLORES[c["tema"]]}"><b>{c["id"]}</b></font> {c["titulo"]}', "s"),
                      P(TEMAS[c["tema"]], "s"), f"{f(c['render_antes_de']):%d/%m}", "☐", "☐"])
    t = Table(files, repeatRows=1, colWidths=[9 * mm, 24 * mm, 15 * mm, 80 * mm, 55 * mm, 30 * mm, 16 * mm, 16 * mm])
    t.setStyle(TableStyle([("FONTNAME", (0, 0), (-1, -1), F), ("FONTSIZE", (0, 0), (-1, -1), 8),
                           ("GRID", (0, 0), (-1, -1), 0.3, colors.HexColor("#CCCCCC")),
                           ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#F1F2F6")),
                           ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, colors.HexColor("#FAFAFA")]),
                           ("VALIGN", (0, 0), (-1, -1), "MIDDLE"), ("ALIGN", (6, 1), (7, -1), "CENTER")]))
    el.append(t)
    doc.build(el)


def generar_ics(cal: list[dict], destino: Path) -> None:
    lin = ["BEGIN:VCALENDAR", "VERSION:2.0", "PRODID:-//Algebra Armada//publicar//ES", "CALSCALE:GREGORIAN",
           "BEGIN:VTIMEZONE", "TZID:Europe/Madrid",
           "BEGIN:STANDARD", "DTSTART:19701025T030000", "RRULE:FREQ=YEARLY;BYMONTH=10;BYDAY=-1SU",
           "TZOFFSETFROM:+0200", "TZOFFSETTO:+0100", "END:STANDARD",
           "BEGIN:DAYLIGHT", "DTSTART:19700329T020000", "RRULE:FREQ=YEARLY;BYMONTH=3;BYDAY=-1SU",
           "TZOFFSETFROM:+0100", "TZOFFSETTO:+0200", "END:DAYLIGHT", "END:VTIMEZONE"]
    stamp = dt.datetime.now(dt.timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    for c in cal:
        d = dt.date.fromisoformat(c["fecha"])
        h, m = map(int, c["hora"].split(":"))
        ini = dt.datetime(d.year, d.month, d.day, h, m)
        fin = ini + dt.timedelta(minutes=30)
        lin += ["BEGIN:VEVENT", f"UID:algebra-armada-{c['id']}@publicar", f"DTSTAMP:{stamp}",
                f"DTSTART;TZID=Europe/Madrid:{ini:%Y%m%dT%H%M%S}", f"DTEND;TZID=Europe/Madrid:{fin:%Y%m%dT%H%M%S}",
                f"SUMMARY:Short {c['id']} · {c['titulo']}",
                "DESCRIPTION:Sale en TikTok y Reels. Contesta los comentarios de la primera hora.",
                "BEGIN:VALARM", "TRIGGER:-PT30M", "ACTION:DISPLAY", "DESCRIPTION:Short en 30 min", "END:VALARM",
                "END:VEVENT"]
    lin.append("END:VCALENDAR")
    destino.write_text("\r\n".join(lin) + "\r\n", encoding="utf-8")


# ---------------------------------------------------------------- comandos
def cmd_calendario(a) -> None:
    inicio = dt.date.fromisoformat(a.inicio) if a.inicio else INICIO
    examen = dt.date.fromisoformat(a.examen) if a.examen else EXAMEN
    cal = calcular(inicio, examen)
    PUB.mkdir(exist_ok=True)
    CAL.write_text(json.dumps({"inicio": inicio.isoformat(), "examen": examen.isoformat(),
                               "publicaciones": cal}, ensure_ascii=False, indent=2), encoding="utf-8")
    generar_ics(cal, SALIDA_ICS)
    try:
        generar_pdf(cal, inicio, examen, SALIDA_PDF)
        pdf = f" + {SALIDA_PDF.relative_to(ROOT)}"
    except ImportError:
        pdf = " (sin PDF: pip install reportlab)"
    print(f"{len(cal)} shorts del {cal[0]['fecha']} al {cal[-1]['fecha']} → "
          f"{CAL.relative_to(ROOT)} + {SALIDA_ICS.relative_to(ROOT)}{pdf}")


def cmd_estado(a) -> None:
    cal, carpetas, hoy = leer_calendario(), carpetas_video(a.videos), dt.date.today()
    faltan = 0
    for c in cal:
        v = buscar_video(c, carpetas)
        lim = dt.date.fromisoformat(c["render_antes_de"])
        if v:
            marca = "OK     "
        else:
            faltan += 1
            marca = "TARDE! " if lim < hoy else ("URGENTE" if (lim - hoy).days <= 2 else "falta  ")
        print(f"{marca} {c['id']:>4} {c['fecha']} {c['hora']}  render antes de {c['render_antes_de']}  {c['titulo']}")
    print(f"\n{len(cal) - faltan}/{len(cal)} renderizados. Carpetas miradas: " + ", ".join(map(str, carpetas)))


def cmd_renderizar(a) -> None:
    cal, carpetas = leer_calendario(), carpetas_video(a.videos)
    RENDER.mkdir(parents=True, exist_ok=True)
    for c in cal:
        if a.tema and c["tema"] not in a.tema:
            continue
        if buscar_video(c, carpetas):
            print(f"ya existe {c['id']} {c['titulo']}")
            continue
        out = RENDER / f"{Path(c['script']).stem}.mp4"
        cmd = [sys.executable, str(ROOT / "make_video.py"), "--script", str(ROOT / c["script"]), "--out", str(out)]
        cmd += a.extra or []
        print("→", " ".join(cmd), flush=True)
        if subprocess.run(cmd, cwd=ROOT).returncode != 0:
            sys.exit(f"Falló el render de {c['id']}: revisa el error de arriba.")


def portada(video: Path, destino: Path) -> None:
    try:
        import imageio_ffmpeg
        ff = imageio_ffmpeg.get_ffmpeg_exe()
    except Exception:  # noqa: BLE001
        ff = shutil.which("ffmpeg")
    if ff:
        subprocess.run([ff, "-y", "-loglevel", "error", "-ss", "1.5", "-i", str(video), "-frames:v", "1",
                        "-q:v", "2", str(destino)], check=False)


def cmd_preparar(a) -> None:
    cal, carpetas = leer_calendario(), carpetas_video(a.videos)
    datos = {s["id"]: s for s in cargar_datos()["shorts"]}
    desde = dt.date.fromisoformat(a.desde) if a.desde else dt.date.today()
    PAQUETES.mkdir(parents=True, exist_ok=True)
    hechos = sin_video = 0
    for c in cal:
        if dt.date.fromisoformat(c["fecha"]) < desde:
            continue
        carpeta = PAQUETES / f"{c['fecha']}_{c['hora'].replace(':', 'h')}_{c['id'].replace('.', '-')}_{slug(c['titulo'])}"
        carpeta.mkdir(exist_ok=True)
        tt, ig = textos(datos[c["id"]])
        (carpeta / "tiktok.txt").write_text(tt, encoding="utf-8")
        (carpeta / "instagram.txt").write_text(ig, encoding="utf-8")
        (carpeta / "LEEME.txt").write_text(
            f"Short {c['id']} · {c['titulo']}\nPublicar el {c['fecha']} a las {c['hora']} (hora de Madrid)\n"
            "TikTok Studio: subir video.mp4, pegar tiktok.txt, programar.\n"
            "Meta Business Suite: subir video.mp4, pegar instagram.txt, portada.jpg como portada, programar.\n",
            encoding="utf-8")
        v = buscar_video(c, carpetas)
        if v:
            dst = carpeta / "video.mp4"
            if not dst.exists() or dst.stat().st_size != v.stat().st_size:
                shutil.copy2(v, dst)
            if not (carpeta / "portada.jpg").exists():
                portada(dst, carpeta / "portada.jpg")
            hechos += 1
        else:
            sin_video += 1
            print(f"sin vídeo todavía: {c['id']} {c['titulo']} (render antes de {c['render_antes_de']})")
    print(f"\n{hechos} paquetes completos y {sin_video} solo con textos en {PAQUETES}")


def cmd_hoy(a) -> None:
    hoy = dt.date.fromisoformat(a.fecha) if a.fecha else dt.date.today()
    datos = {s["id"]: s for s in cargar_datos()["shorts"]}
    del_dia = [c for c in leer_calendario() if c["fecha"] == hoy.isoformat()]
    if not del_dia:
        print(f"Hoy ({hoy}) no toca publicar.")
        return
    for c in del_dia:
        tt, ig = textos(datos[c["id"]])
        print(f"=== {c['hora']} · Short {c['id']} · {c['titulo']} ===\n\n--- TikTok ---\n{tt}\n\n--- Instagram ---\n{ig}\n")
    tt, _ = textos(datos[del_dia[0]["id"]])
    if os.name == "nt":
        subprocess.run("clip", input=tt.encode("utf-16-le"), shell=True, check=False)
        print("(texto de TikTok copiado al portapapeles)")
        for d in PAQUETES.glob(f"{hoy.isoformat()}_*"):
            os.startfile(d)  # type: ignore[attr-defined]


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("calendario", help="calcula fechas y genera PDF + .ics")
    p.add_argument("--inicio", help="primer día de publicación AAAA-MM-DD (por defecto %s)" % INICIO)
    p.add_argument("--examen", help="fecha del examen AAAA-MM-DD (por defecto %s, supuesto)" % EXAMEN)
    p.set_defaults(f=cmd_calendario)
    for nombre, fn, ayuda in [("estado", cmd_estado, "qué vídeos hay y cuáles urgen"),
                              ("preparar", cmd_preparar, "carpeta por día con vídeo y textos"),
                              ("renderizar", cmd_renderizar, "renderiza los shorts que falten")]:
        p = sub.add_parser(nombre, help=ayuda)
        p.add_argument("--videos", type=Path, help="carpeta extra donde buscar los .mp4 renderizados")
        if nombre == "preparar":
            p.add_argument("--desde", help="solo a partir de esta fecha (por defecto hoy)")
        if nombre == "renderizar":
            p.add_argument("--tema", nargs="*", help="solo estos temas, ej. --tema 1 2")
            p.add_argument("extra", nargs=argparse.REMAINDER, help="opciones para make_video.py tras --")
        p.set_defaults(f=fn)
    p = sub.add_parser("hoy", help="muestra los textos de hoy y abre su carpeta")
    p.add_argument("--fecha", help="otra fecha AAAA-MM-DD")
    p.set_defaults(f=cmd_hoy)
    a = ap.parse_args()
    if getattr(a, "extra", None) and a.extra[:1] == ["--"]:
        a.extra = a.extra[1:]
    a.f(a)


if __name__ == "__main__":
    main()
