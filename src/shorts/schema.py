"""Modelo de datos del guion (script.json).

Es el contrato entre módulos: el generador de guion lo escribe y el resto
(TTS, subtítulos, render) solo lo leen. Si cambias un campo, cambia aquí.
"""
from __future__ import annotations

from typing import List, Literal, Optional

from pydantic import BaseModel, Field

Emocion = Literal["entusiasmo", "curiosidad", "calma", "serio", "divertido", "sorpresa"]
TipoEscena = Literal["hook", "desarrollo", "ejemplo", "resumen", "cierre"]


class Tarjeta(BaseModel):
    """Esquema visual simple que aparece cuando se explica un concepto clave."""

    titulo: str = Field(description="Título corto de la tarjeta (máx. 4 palabras)")
    puntos: List[str] = Field(
        default_factory=list,
        description="1-3 puntos muy cortos (máx. 6 palabras cada uno). Puede ser una fórmula como 'F = m · a'",
    )


class Vector2D(BaseModel):
    nombre: str = Field(description="Etiqueta corta, ej. 'u', 'w', '2u', 'v'")
    x: float
    y: float
    desde: Optional[str] = Field(
        default=None, description="Si se indica, el vector empieza en la punta del vector con ese nombre (punta con cola)"
    )
    color: Literal["blanco", "amarillo", "verde", "rojo", "azul", "gris"] = "blanco"
    discontinuo: bool = False


class Diagrama(BaseModel):
    """Plano 2D con vectores que se dibujan uno tras otro. Para álgebra lineal."""

    vectores: List[Vector2D] = Field(description="2-5 vectores con coordenadas pequeñas (entre -3 y 3)")


class Grafico(BaseModel):
    """Gráfico corto que salta en pantalla justo cuando la voz dice `en_palabra`."""

    en_palabra: str = Field(description="Palabra de texto_narracion (literal) en la que aparece")
    tipo: Literal["formula", "check", "cruz", "texto", "matriz", "vectores"]
    texto: Optional[str] = Field(default=None, description="Fórmula o frase corta (máx. 22 caracteres)")
    filas: Optional[List[List[str]]] = Field(default=None, description="Solo para 'matriz': filas de celdas")
    vectores: Optional[List[Vector2D]] = Field(default=None, description="Solo para 'vectores'")
    duracion: float = Field(default=2.0, description="Segundos en pantalla (1.2-3)")


class Escena(BaseModel):
    id: int
    tipo: TipoEscena
    texto_narracion: str = Field(description="Lo que dice la voz. Frases cortas, tono cercano, en español.")
    texto_pantalla: str = Field(description="Frase clave en pantalla, máx. 5 palabras")
    prompt_visual: str = Field(
        description="Búsqueda en INGLÉS para stock (Pexels), concreta y visual, ej. 'astronaut floating space station'"
    )
    emocion: Emocion
    palabras_clave: List[str] = Field(
        default_factory=list,
        description="1-3 palabras de la narración que se resaltan en otro color en los subtítulos",
    )
    tarjeta: Optional[Tarjeta] = Field(
        default=None, description="Solo en escenas que explican un concepto clave o en el resumen"
    )
    diagrama: Optional[Diagrama] = Field(
        default=None, description="Opcional: vectores en el plano para ilustrar la escena (sustituye a la tarjeta)"
    )
    graficos: List[Grafico] = Field(
        default_factory=list, description="2-4 gráficos cortos sincronizados con palabras de la narración"
    )


class Guion(BaseModel):
    titulo: str
    tema: str
    escenas: List[Escena]
