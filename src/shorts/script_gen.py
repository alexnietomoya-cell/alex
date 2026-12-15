"""Módulo 1: tema o apuntes (.txt / .pdf) -> script.json estructurado por escenas."""
from __future__ import annotations

import json
import os
from pathlib import Path

from .config import LLM_MODEL, ROOT
from .schema import Guion

EXAMPLES = {"newton": ROOT / "inputs" / "newton_script.json"}

SYSTEM_PROMPT = """Eres guionista de vídeos cortos educativos (TikTok/Reels, 45-70 s) para estudiantes
de bachillerato y universidad que quieren aprobar un examen. Escribes en español de España.

Estilo:
- Tono cercano, como un compañero que lo explica bien. Frases cortas. Nada de lenguaje académico.
- Analogías cotidianas (bus, móvil, cocina, fútbol...) y humor ligero, sin chistes forzados.
- Rigor: simplificar sí, decir cosas falsas no. Si hay una trampa típica de examen, inclúyela.

Estructura obligatoria:
1. Escena "hook": una pregunta o afirmación que enganche en menos de 3 segundos (máx. 20 palabras).
2. 3-5 escenas "desarrollo"/"ejemplo" con la idea clave y ejemplos.
3. Escena "resumen" que empiece por "Para el examen quédate con esto" y repase los puntos en 1 frase cada uno.

Reglas de cada campo:
- texto_narracion: lo que se lee en voz alta. 15-45 palabras. Escribe fórmulas y símbolos como se
  pronuncian ("efe igual a eme por a"), nunca con símbolos.
- texto_pantalla: máx. 5 palabras; aquí sí puedes usar símbolos ("F = m · a").
- prompt_visual: búsqueda en INGLÉS para un banco de imágenes, 2-5 palabras concretas y fotografiables.
- emocion: una de entusiasmo, curiosidad, calma, serio, divertido, sorpresa. Varíala entre escenas.
- palabras_clave: 1-3 palabras que aparezcan LITERALMENTE en texto_narracion.
- tarjeta: solo en escenas que presentan un concepto clave y en el resumen; máx. 3 puntos muy cortos.
- graficos: 2-3 por escena de desarrollo/ejemplo. Cada uno salta cuando la voz dice `en_palabra`
  (palabra literal de texto_narracion): fórmulas, ✓/✗ con etiqueta, matrices, vectores o un texto gritado.
- El hook debe ser una pregunta o afirmación llamativa, sorprendente o un poco loca, pero 100% correcta
  y conectada con el contenido; texto_pantalla del hook en 3-5 palabras.
Duración total: entre 130 y 190 palabras de narración sumando todas las escenas."""


def read_notes(path: Path) -> str:
    if path.suffix.lower() == ".pdf":
        from pypdf import PdfReader

        text = "\n".join(page.extract_text() or "" for page in PdfReader(str(path)).pages)
    else:
        text = path.read_text(encoding="utf-8")
    text = text.strip()
    if not text:
        raise ValueError(f"No he podido extraer texto de {path} (¿PDF escaneado? necesitaría OCR)")
    return text


def _has_llm_credentials() -> bool:
    if os.getenv("ANTHROPIC_API_KEY") or os.getenv("ANTHROPIC_AUTH_TOKEN"):
        return True
    # `ant auth login` guarda un perfil en ~/.config/anthropic/ que el SDK lee solo
    return (Path.home() / ".config" / "anthropic").exists()


def generate_with_llm(tema: str, notes: str | None = None) -> Guion:
    import anthropic

    client = anthropic.Anthropic()
    user = f"Tema del vídeo: {tema}\n"
    if notes:
        user += (
            "\nBasa el contenido SOLO en estos apuntes del estudiante (no inventes datos que no estén):\n"
            f"<apuntes>\n{notes[:60000]}\n</apuntes>\n"
        )
    user += "\nDevuelve el guion completo."
    response = client.messages.parse(
        model=LLM_MODEL,
        max_tokens=16000,
        system=SYSTEM_PROMPT,
        messages=[{"role": "user", "content": user}],
        output_format=Guion,
    )
    if response.stop_reason == "refusal":
        raise RuntimeError("El modelo ha rechazado generar este guion. Prueba a reformular el tema.")
    if response.stop_reason == "max_tokens" or response.parsed_output is None:
        raise RuntimeError(f"Respuesta incompleta del LLM (stop_reason={response.stop_reason})")
    return response.parsed_output


def build_script(tema: str | None, notes_path: Path | None, out: Path, use_llm: bool | None = None) -> Guion:
    notes = read_notes(notes_path) if notes_path else None
    tema = tema or (notes_path.stem if notes_path else "Leyes de Newton")

    want_llm = _has_llm_credentials() if use_llm is None else use_llm
    if want_llm:
        print(f"[guion] Generando con {LLM_MODEL}...")
        guion = generate_with_llm(tema, notes)
    else:
        key = next((k for k in EXAMPLES if k in tema.lower()), None)
        if not key:
            raise RuntimeError(
                "No hay credenciales del LLM (ANTHROPIC_API_KEY o `ant auth login`) y solo hay guion "
                f"offline para: {', '.join(EXAMPLES)}. Configura el LLM o pasa --script tu_guion.json"
            )
        print(f"[guion] Sin LLM: uso el guion de ejemplo '{EXAMPLES[key].name}'")
        guion = Guion.model_validate_json(EXAMPLES[key].read_text(encoding="utf-8"))

    out.write_text(json.dumps(guion.model_dump(), ensure_ascii=False, indent=2), encoding="utf-8")
    return guion


def load_script(path: Path) -> Guion:
    return Guion.model_validate_json(path.read_text(encoding="utf-8"))
