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


TipoGrafico = Literal["animacion", "ecuacion", "matriz", "esquema", "comparacion", "texto_impacto"]


class GraficoApoyo(BaseModel):
    """Inserto visual corto (1-4 s) que acompaña a la narración en un momento concreto.

    Es una instrucción para el render: si aún no sabe dibujar un tipo, puede ignorarlo.
    """

    tipo: TipoGrafico = Field(
        description="animacion (vectores/planos que se mueven), ecuacion (fórmula que se escribe o transforma), "
        "matriz (matriz con filas/columnas resaltadas), esquema (cajas y flechas), "
        "comparacion (dos columnas: bien vs mal), texto_impacto (palabra gigante tipo meme)"
    )
    descripcion: str = Field(description="Qué se ve, en una o dos frases concretas")
    en_palabra: Optional[str] = Field(
        default=None, description="Palabra de texto_narracion en la que aparece el gráfico (sincronización)"
    )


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
    graficos: List[GraficoApoyo] = Field(
        default_factory=list, description="0-3 insertos visuales cortos de apoyo a la explicación"
    )


class Guion(BaseModel):
    titulo: str
    tema: str
    escenas: List[Escena]
