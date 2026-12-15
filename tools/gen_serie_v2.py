"""Genera los guiones v2 (ejemplo cotidiano + 3D + cuentas de cabeza) en inputs/v2/.

Cada short: ~110-125 palabras (~60 s con la voz más pausada), 6 escenas:
hook cotidiano -> idea -> concepto -> trampa ("ojo") -> remate -> "Para el examen".
"""
import json
from pathlib import Path

OUT = Path(__file__).resolve().parents[1] / "inputs" / "v2"


def V(n, x, y, z=0, c="blanco", desde=None, dash=False, w=None):
    d = {"nombre": n, "x": x, "y": y, "z": z, "color": c}
    if desde:
        d["desde"] = desde
    if dash:
        d["discontinuo"] = True
    if w:
        d["en_palabra"] = w
    return d


def P(a, b, c="azul", w=None, lab=None):
    d = {"generadores": [a, b], "color": c}
    if w:
        d["en_palabra"] = w
    if lab:
        d["etiqueta"] = lab
    return d


def E3(vs, planos=(), obj=None, ejes=None, orbita=6, el=26, az=-35):
    d = {"vectores": vs, "planos": list(planos), "orbita": orbita, "elevacion": el, "azimut": az}
    if obj:
        d["objeto"] = obj
    if ejes:
        d["ejes"] = ejes
    return d


def G(w, tipo, texto=None, dur=2.6, filas=None):
    d = {"en_palabra": w, "tipo": tipo, "duracion": dur}
    if texto:
        d["texto"] = texto
    if filas:
        d["filas"] = filas
    return d


def S(i, tipo, emo, txt, pant, claves=(), e3=None, tarjeta=None, graf=()):
    d = {"id": i, "tipo": tipo, "emocion": emo, "texto_narracion": txt, "texto_pantalla": pant,
         "prompt_visual": "abstract", "palabras_clave": list(claves), "graficos": list(graf)}
    if e3:
        d["escena3d"] = e3
    if tarjeta:
        d["tarjeta"] = {"titulo": tarjeta[0], "puntos": tarjeta[1]}
    return d


def T(titulo, tema, escenas):
    return {"titulo": titulo, "tema": tema, "escenas": escenas}


A, D, U = "adelante", "derecha", "arriba"
SH = {}

# ---------------- TEMA 1: espacios vectoriales ----------------
SH["t1_1_dron_independencia"] = T("El botón que sobra en tu dron", "Independencia lineal", [
    S(1, "hook", "sorpresa", "Este dron tiene cuatro botones. Adelante, derecha, arriba… y diagonal. Uno de ellos es un timo. ¿Cuál?",
      "¿Qué botón sobra?", ["timo"],
      E3([V(A, 2, 0, 0, "amarillo", w="Adelante"), V(D, 0, 2, 0, "verde", w="derecha"), V(U, 0, 0, 2, "azul", w="arriba"),
          V("diagonal", 2, 2, 0, "rojo", w="diagonal")], obj="dron", orbita=8),
      graf=[G("timo", "texto", "1 SOBRA", 2.0)]),
    S(2, "desarrollo", "curiosidad", "Pulsa adelante. Luego, derecha. Acabas justo donde te deja diagonal. O sea: diagonal es adelante más derecha.",
      "Adelante + derecha", ["diagonal"],
      E3([V(A, 2, 0, 0, "amarillo", w="adelante"), V(D, 0, 2, 0, "verde", desde=A, w="derecha"),
          V("diagonal", 2, 2, 0, "rojo", dash=True, w="Acabas")], obj="dron", orbita=5),
      graf=[G("O", "formula", "diagonal = a + d", 3.0)]),
    S(3, "desarrollo", "entusiasmo", "Eso es una combinación lineal: sumar botones, cada uno las veces que quieras. Dos de adelante y uno de derecha, por ejemplo.",
      "Combinación lineal", ["combinación"],
      E3([V("a", 2, 0, 0, "amarillo", w="Dos"), V("a ", 2, 0, 0, "amarillo", desde="a", w="adelante"),
          V("d", 0, 2, 0, "verde", desde="a ", w="uno")], obj="dron", orbita=5),
      graf=[G("ejemplo", "formula", "2a + 1d", 2.4)]),
    S(4, "ejemplo", "serio", "Pero ojo. Con adelante y derecha solo te mueves por el suelo. Combínalos como quieras: no despegas ni un centímetro.",
      "Atrapado en el suelo", ["suelo"],
      E3([V(A, 2, 0, 0, "amarillo", w="adelante"), V(D, 0, 2, 0, "verde", desde=A, w="derecha")],
         [P(A, D, w="suelo", lab="el suelo")], obj="dron", el=32)),
    S(5, "desarrollo", "entusiasmo", "Para despegar necesitas arriba. Ese no lo fabrica nadie: es independiente. Con estos tres llegas a cualquier punto.",
      "Tres y ninguno sobra", ["independiente"],
      E3([V(A, 2, 0, 0, "amarillo"), V(D, 0, 2, 0, "verde", desde=A), V(U, 0, 0, 2, "azul", desde=D, w="arriba")],
         [P(A, D)], obj="dron", orbita=7),
      graf=[G("independiente", "check", "INDEPENDIENTE", 2.4)]),
    S(6, "resumen", "calma", "Para el examen: dependientes, uno se fabrica con los demás. Independientes, ninguno sobra.",
      "Para el examen", ["dependientes", "Independientes"],
      tarjeta=("Para el examen", ["Dependientes: uno sobra", "Independientes: ninguno", "En ℝ³: máximo 3"])),
])

SH["t1_2_batidos_espacio_vectorial"] = T("Tus batidos son vectores", "Espacio vectorial", [
    S(1, "hook", "sorpresa", "Tu batido de fresa y plátano es un vector. En serio.",
      "Un batido = un vector", ["vector"],
      E3([V("batido", 2, 1, 0, "rojo", w="batido")], ejes=["fresa", "plátano", "leche"], obj="taza", orbita=8)),
    S(2, "desarrollo", "curiosidad", "Apunta cuánto lleva de cada cosa: dos de fresa, uno de plátano, cero de leche. Tres números. Un vector.",
      "(fresa, plátano, leche)", ["Tres"],
      E3([V("fresa", 2, 0, 0, "rojo", w="dos"), V("plátano", 0, 1, 0, "amarillo", desde="fresa", w="uno"),
          V("batido", 2, 1, 0, "blanco", dash=True, w="Tres")], ejes=["fresa", "plátano", "leche"], obj="taza"),
      graf=[G("vector", "formula", "(2, 1, 0)", 2.6)]),
    S(3, "desarrollo", "entusiasmo", "Mezcla dos batidos: otro batido. Doble de receta: sigue siendo batido. Sumar y escalar sin salirte: espacio vectorial.",
      "Sumar y escalar", ["espacio"],
      E3([V("A", 2, 1, 0, "rojo", w="Mezcla"), V("B", 0, 0, 1, "azul", desde="A", w="batidos"),
          V("A+B", 2, 1, 1, "verde", dash=True, w="otro")], ejes=["fresa", "plátano", "leche"], obj="taza"),
      graf=[G("espacio", "check", "ESPACIO VECTORIAL", 2.6)]),
    S(4, "ejemplo", "serio", "Pero ojo, trampa de examen. Los batidos con exactamente dos plátanos no son espacio vectorial. Suma dos de ellos: cuatro plátanos. Te has salido.",
      "Trampa: te sales", ["exactamente"],
      graf=[G("exactamente", "texto", "2 + 2 = 4", 2.4), G("salido", "cruz", "NO ES ESPACIO", 2.4)]),
    S(5, "desarrollo", "divertido", "Igual con polinomios de grado exactamente dos: x cuadrado menos x cuadrado da cero. Ya no es de grado dos.",
      "Polinomios: igual", ["cero"],
      graf=[G("cuadrado", "formula", "x² + (−x²) = 0", 3.0), G("Ya", "cruz", "GRADO 2", 2.2)]),
    S(6, "resumen", "calma", "Para el examen: si sumas o escalas y te sales del conjunto, no es espacio vectorial.",
      "Para el examen", ["sales"],
      tarjeta=("Para el examen", ["Sumar: sigue dentro", "Escalar: sigue dentro", "Si te sales: NO"])),
])

SH["t1_3_habitacion_bases"] = T("Tres números para cualquier punto", "Generadores y bases", [
    S(1, "hook", "sorpresa", "Con solo tres números puedo decirte dónde está cualquier mosca de tu habitación. Cualquiera.",
      "Tres números bastan", ["tres"],
      E3([V("mosca", 2, 1, 2, "rojo", w="mosca")], obj="pelota", ejes=["largo", "ancho", "alto"], orbita=8)),
    S(2, "desarrollo", "curiosidad", "Dos pasos de largo, uno de ancho y dos de alto. Esos tres botones generan toda la habitación: son un sistema generador.",
      "Sistema generador", ["generador"],
      E3([V("largo", 2, 0, 0, "amarillo", w="Dos"), V("ancho", 0, 1, 0, "verde", desde="largo", w="uno"),
          V("alto", 0, 0, 2, "azul", desde="ancho", w="dos")], obj="pelota", ejes=["largo", "ancho", "alto"]),
      graf=[G("generador", "formula", "(2, 1, 2)", 2.6)]),
    S(3, "desarrollo", "entusiasmo", "Y como ninguno sobra, además son una base. En una base, cada punto tiene una única dirección. Sin dudas.",
      "Generador sin sobras", ["base"],
      E3([V("largo", 1, 0, 0, "amarillo", w="ninguno"), V("ancho", 0, 1, 0, "verde"), V("alto", 0, 0, 1, "azul")],
         ejes=["largo", "ancho", "alto"], orbita=8),
      graf=[G("base", "check", "BASE", 2.4)]),
    S(4, "ejemplo", "serio", "Pero ojo. Si añades un cuarto botón, por ejemplo largo más ancho, sigues generando la habitación, pero ya no es base: sobra uno.",
      "4 botones: sobra uno", ["sobra"],
      E3([V("largo", 1, 0, 0, "amarillo"), V("ancho", 0, 1, 0, "verde"), V("alto", 0, 0, 1, "azul"),
          V("largo+ancho", 1, 1, 0, "rojo", w="cuarto")], ejes=["largo", "ancho", "alto"]),
      graf=[G("sobra", "cruz", "NO ES BASE", 2.4)]),
    S(5, "desarrollo", "entusiasmo", "El número de botones de una base es la dimensión. Tu habitación tiene dimensión tres. Una hoja de papel, dos.",
      "Dimensión = nº de botones", ["dimensión"],
      graf=[G("tres", "formula", "dim ℝ³ = 3", 2.4), G("hoja", "formula", "dim ℝ² = 2", 2.4)]),
    S(6, "resumen", "calma", "Para el examen: base es generar sin que nada sobre. Y la dimensión cuenta sus vectores.",
      "Para el examen", ["base", "dimensión"],
      tarjeta=("Para el examen", ["Generador: llega a todo", "Base: y nada sobra", "Dimensión: cuántos"])),
])

SH["t1_5_puerta_suelo_grassmann"] = T("La puerta siempre toca el suelo", "Subespacios e intersección (Grassmann)", [
    S(1, "hook", "sorpresa", "Abre una puerta como quieras. Hay una línea que siempre, siempre, toca el suelo.",
      "Siempre se tocan", ["siempre"],
      E3([V("_s1", 2, 0, 0, "amarillo"), V("_s2", 0, 2, 0, "amarillo"), V("borde", 0, 2, 0, "rojo", w="línea"),
          V("_p", 0, 0, 2, "azul", w="puerta")], [P("_s1", "_s2", "verde", lab="suelo"), P("borde", "_p", "azul", w="puerta", lab="puerta")],
         ejes=["", "", ""], orbita=10)),
    S(2, "desarrollo", "curiosidad", "El suelo es un plano. La puerta, otro. Los dos pasan por la esquina: son subespacios.",
      "Dos subespacios", ["subespacios"],
      E3([V("_s1", 2, 0, 0, "amarillo"), V("_s2", 0, 2, 0, "amarillo"), V("_p", 0, 0, 2, "azul")],
         [P("_s1", "_s2", "verde", w="suelo", lab="suelo"), P("_s2", "_p", "azul", w="puerta", lab="puerta")], ejes=["", "", ""])),
    S(3, "desarrollo", "entusiasmo", "Lo que tienen en común es la intersección. Aquí, el borde de abajo de la puerta: una recta, dimensión uno.",
      "Intersección = el borde", ["intersección"],
      E3([V("_s1", 2, 0, 0, "gris"), V("borde", 0, 2, 0, "rojo", w="borde"), V("_p", 0, 0, 2, "gris")],
         [P("_s1", "borde", "verde"), P("borde", "_p", "azul")], ejes=["", "", ""], orbita=8)),
    S(4, "ejemplo", "serio", "Y ahora, Grassmann: dimensión de la suma igual a dos más dos menos la intersección. La suma vive en el espacio, como mucho tres.",
      "2 + 2 − 1 = 3", ["Grassmann"],
      graf=[G("Grassmann", "formula", "dim(F+G)=2+2−dim∩", 3.2), G("tres", "formula", "≤ 3", 2.0)]),
    S(5, "desarrollo", "sorpresa", "Así que la intersección es al menos uno. Dos planos por el origen nunca se esquivan.",
      "Nunca se esquivan", ["nunca"],
      graf=[G("uno", "formula", "dim ∩ ≥ 1", 2.4), G("nunca", "check", "SIEMPRE UNA RECTA", 2.4)]),
    S(6, "resumen", "calma", "Para el examen: intersección, juntas ecuaciones. Suma, juntas generadores. Y Grassmann para cuadrar.",
      "Para el examen", ["Grassmann"],
      tarjeta=("Para el examen", ["∩: juntas ecuaciones", "+: juntas generadores", "Grassmann cuadra"])),
])

# ---------------- TEMA 2: matrices y sistemas ----------------
SH["t2_1_calcetines_producto"] = T("Calcetines y zapatos", "Producto de matrices", [
    S(1, "hook", "sorpresa", "Ponerte los calcetines y luego los zapatos no es lo mismo que al revés. Con las matrices pasa exactamente igual.",
      "El orden importa", ["revés"],
      e3=E3([V("v", 1, 0, 0, "amarillo"), V("A", 0, 1, 0, "verde", w="calcetines"), V("B", 0, 2, 0, "rojo", w="revés")], ejes=["", "", ""], el=80, orbita=0, az=0),
      graf=[G("calcetines", "texto", "CALCETÍN → ZAPATO", 2.4), G("revés", "cruz", "ZAPATO → CALCETÍN", 2.2)]),
    S(2, "desarrollo", "curiosidad", "Una matriz es un movimiento. Por ejemplo, girar noventa grados. U otro: estirar al doble hacia la derecha.",
      "Matriz = movimiento", ["movimiento"],
      E3([V("v", 1, 0, 0, "amarillo", w="girar"), V("girado", 0, 1, 0, "verde", w="noventa"), V("estirado", 2, 0, 0, "rojo", w="estirar")],
         ejes=["", "", ""], el=80, orbita=0, az=0)),
    S(3, "desarrollo", "entusiasmo", "Primero giro y luego estiro: la flecha acaba apuntando arriba, de largo uno. Estirar hacia la derecha no le afecta.",
      "Girar y luego estirar", ["arriba"],
      E3([V("v", 1, 0, 0, "amarillo", w="Primero"), V("girar", 0, 1, 0, "verde", w="giro"), V("resultado", 0, 1, 0, "blanco", dash=True, w="estiro")],
         ejes=["", "", ""], el=80, orbita=0, az=0),
      graf=[G("arriba", "formula", "(0, 1)", 2.4)]),
    S(4, "ejemplo", "serio", "Pero ojo: estiro primero y luego giro. La flecha se hace el doble de larga y después sube. Acaba en cero, dos. Otro sitio.",
      "Estirar y luego girar", ["Otro"],
      E3([V("v", 1, 0, 0, "amarillo", w="estiro"), V("estirar", 2, 0, 0, "rojo", w="doble"), V("resultado", 0, 2, 0, "blanco", dash=True, w="sube")],
         ejes=["", "", ""], el=80, orbita=0, az=0),
      graf=[G("cero", "formula", "(0, 2) ≠ (0, 1)", 2.8)]),
    S(5, "desarrollo", "entusiasmo", "Por eso A por B no es B por A. Multiplicar matrices es encadenar movimientos, y el orden importa.",
      "AB ≠ BA", ["orden"],
      graf=[G("A", "formula", "AB ≠ BA", 2.8)]),
    S(6, "resumen", "calma", "Para el examen: fila por columna, revisa las medidas, y nunca cambies el orden.",
      "Para el examen", ["orden"],
      tarjeta=("Para el examen", ["Fila × columna", "(m×n)(n×p) = m×p", "AB ≠ BA"])),
])

SH["t2_2_cafes_rango"] = T("La cuenta que no te dice nada", "Gauss y rango", [
    S(1, "hook", "sorpresa", "Tu amigo te da dos pistas para adivinar un precio. Y resulta que una no vale nada. Te lo demuestro con Gauss.",
      "Una pista no vale nada", ["nada"],
      E3([V("pista 1", 1, 1, 0, "amarillo", w="dos"), V("pista 2", 2, 2, 0, "rojo", dash=True, w="nada")], obj="taza", ejes=["café", "cruasán", ""], el=60, orbita=4)),
    S(2, "desarrollo", "curiosidad", "Pista uno: un café y un cruasán cuestan tres euros. Pista dos: dos cafés y dos cruasanes, seis euros.",
      "Dos pistas", ["café"],
      graf=[G("uno", "matriz", filas=[["1", "1", "|", "3"]], dur=3.0), G("dos", "matriz", filas=[["1", "1", "|", "3"], ["2", "2", "|", "6"]], dur=3.4)]),
    S(3, "desarrollo", "entusiasmo", "Gauss: a la segunda fila le restas dos veces la primera. Dos menos dos, cero. Seis menos seis, cero. Fila entera de ceros.",
      "Fila 2 − 2·Fila 1", ["ceros"],
      graf=[G("restas", "formula", "F2 − 2·F1", 2.4), G("Fila", "matriz", filas=[["1", "1", "|", "3"], ["0", "0", "|", "0"]], dur=3.0)]),
    S(4, "ejemplo", "serio", "Ojo: la segunda pista era la primera repetida, pero por dos. No aportaba información nueva.",
      "Era la misma pista", ["repetida"],
      graf=[G("repetida", "cruz", "PISTA REPETIDA", 2.4)]),
    S(5, "desarrollo", "entusiasmo", "Eso es el rango: cuántas filas no nulas quedan. Aquí, una. El rango cuenta la información de verdad.",
      "Rango = info real", ["rango"],
      graf=[G("rango", "formula", "rango = 1", 2.6)]),
    S(6, "resumen", "calma", "Para el examen: escalona con Gauss y cuenta filas no nulas. Ese número es el rango.",
      "Para el examen", ["rango"],
      tarjeta=("Para el examen", ["Escalona con Gauss", "Cuenta filas no nulas", "Eso es el rango"])),
])

SH["t2_3_cafes_rouche"] = T("¿Te están mintiendo con el precio?", "Rouché-Frobenius", [
    S(1, "hook", "sorpresa", "Un café y un cruasán, tres euros. Dos cafés y dos cruasanes, siete euros. Alguien te está mintiendo. Y las matemáticas lo saben.",
      "Alguien miente", ["mintiendo"],
      e3=E3([V("1 y 1", 1, 1, 0, "amarillo", w="cruasán"), V("2 y 2", 2, 2, 0, "rojo", dash=True, w="Dos")], obj="taza", ejes=["café", "cruasán", ""], el=60, orbita=4),
      graf=[G("tres", "texto", "1 café + 1 cruasán = 3 €", 2.2), G("siete", "texto", "2 + 2 = 7 €", 2.4)]),
    S(2, "desarrollo", "curiosidad", "Si un café y un cruasán son tres, el doble tendría que ser seis. Siete es imposible. Sistema incompatible: no tiene solución.",
      "Incompatible", ["incompatible"],
      graf=[G("seis", "formula", "2 × 3 = 6 ≠ 7", 2.6), G("incompatible", "cruz", "SIN SOLUCIÓN", 2.4)]),
    S(3, "desarrollo", "entusiasmo", "Si dijera seis, la pista se repite: infinitas soluciones. Compatible indeterminado. Y si fueran pistas distintas, solución única.",
      "Tres casos", ["infinitas", "única"],
      graf=[G("infinitas", "texto", "∞ SOLUCIONES", 2.2), G("única", "check", "SOLUCIÓN ÚNICA", 2.2)]),
    S(4, "ejemplo", "serio", "Ojo, que el truco es comparar rangos. El de la matriz sola, y el de la ampliada, con la columna de precios.",
      "Compara rangos", ["rangos"],
      graf=[G("matriz", "matriz", filas=[["1", "1"], ["2", "2"]], dur=2.4), G("ampliada", "matriz", filas=[["1", "1", "|", "3"], ["2", "2", "|", "7"]], dur=2.8)]),
    S(5, "desarrollo", "entusiasmo", "Rangos distintos: incompatible. Iguales y con todas las incógnitas: única. Iguales pero menos: infinitas.",
      "Rouché-Frobenius", ["distintos", "Iguales"],
      tarjeta=("Rouché-Frobenius", ["rg A ≠ rg A* → SI", "= n → SCD", "< n → SCI"])),
    S(6, "resumen", "calma", "Para el examen: antes de resolver, compara rangos. Te dice el final antes de empezar.",
      "Para el examen", ["rangos"]),
])

SH["t2_4_deshacer_inversa"] = T("El botón de deshacer", "Matriz inversa", [
    S(1, "hook", "sorpresa", "Hay movimientos que tienen control zeta. Y otros que, si los haces, ya no hay vuelta atrás. Las matrices también.",
      "Ctrl + Z", ["vuelta"],
      e3=E3([V("antes", 2, 1, 0, "amarillo", w="movimientos"), V("girado", -1, 2, 0, "verde", w="control"), V("deshecho", 2, 1, 0, "blanco", dash=True, w="vuelta")], ejes=["", "", ""], el=80, orbita=0, az=0),
      graf=[G("zeta", "texto", "CTRL + Z", 2.2)]),
    S(2, "desarrollo", "curiosidad", "Girar noventa grados tiene deshacer: girar noventa hacia el otro lado. Esa matriz de deshacer es la inversa.",
      "Deshacer = inversa", ["inversa"],
      E3([V("v", 1, 0, 0, "amarillo", w="Girar"), V("girado", 0, 1, 0, "verde", w="noventa"), V("de vuelta", 1, 0, 0, "blanco", dash=True, w="deshacer")],
         ejes=["", "", ""], el=80, orbita=0, az=0),
      graf=[G("inversa", "formula", "A⁻¹·A = I", 2.6)]),
    S(3, "desarrollo", "entusiasmo", "Ahora aplasta el dron contra el suelo: su sombra. Sabes dónde está en el suelo, pero ¿a qué altura volaba?",
      "Aplastar al suelo", ["altura"],
      E3([V("dron", 1, 1, 2, "azul", w="dron"), V("sombra", 1, 1, 0, "gris", dash=True, w="sombra")], obj="dron", ejes=["", "", ""])),
    S(4, "ejemplo", "serio", "Ojo: imposible saberlo. Volando a uno o a tres metros, la sombra es la misma. Se ha perdido información, y no hay inversa.",
      "Sin vuelta atrás", ["inversa"],
      E3([V("a 1 m", 1, 1, 1, "verde", w="uno"), V("a 3 m", 1, 1, 3, "rojo", w="tres"), V("sombra", 1, 1, 0, "gris", dash=True, w="sombra")],
         ejes=["", "", ""]),
      graf=[G("inversa", "cruz", "NO HAY INVERSA", 2.4)]),
    S(5, "desarrollo", "entusiasmo", "Para calcularla, Gauss-Jordan: pones A y al lado la identidad, y haces filas hasta que la izquierda sea la identidad.",
      "Gauss-Jordan", ["identidad"],
      graf=[G("A", "matriz", filas=[["A", "|", "I"]], dur=2.4), G("hasta", "matriz", filas=[["I", "|", "A⁻¹"]], dur=2.6)]),
    S(6, "resumen", "calma", "Para el examen: si te sale una fila de ceros, aplasta. No hay inversa.",
      "Para el examen", ["ceros"],
      tarjeta=("Para el examen", ["[A | I] → [I | A⁻¹]", "Fila de ceros: no hay", "Comprueba A·A⁻¹ = I"])),
])

# ---------------- TEMA 3: determinantes ----------------
SH["t3_1_caja_determinante"] = T("El número que mide cuánto aplastas", "Determinante como volumen", [
    S(1, "hook", "sorpresa", "Hay un número que te dice si una matriz aplasta tu caja de pizza hasta dejarla plana. Se llama determinante.",
      "¿Aplasta o no?", ["determinante"],
      E3([V("ancho", 2, 0, 0, "amarillo"), V("fondo", 0, 2, 0, "verde"), V("alto", 0, 0, 1, "azul")],
         [P("ancho", "fondo", "rojo", lab="caja")], ejes=["", "", ""], orbita=10)),
    S(2, "desarrollo", "curiosidad", "Una caja de uno por uno por uno tiene volumen uno. Si una matriz la estira al doble de ancho, el volumen pasa a dos.",
      "Volumen × 2", ["doble"],
      E3([V("ancho", 1, 0, 0, "amarillo", w="caja"), V("fondo", 0, 1, 0, "verde"), V("alto", 0, 0, 1, "azul"),
          V("estirado", 2, 0, 0, "rojo", dash=True, w="doble")], [P("ancho", "fondo", "gris")], ejes=["", "", ""])),
    S(3, "desarrollo", "entusiasmo", "Ese factor es el determinante: por cuánto se multiplica el volumen. Aquí, dos.",
      "det = factor de volumen", ["determinante"],
      graf=[G("determinante", "formula", "det A = 2", 2.8)]),
    S(4, "ejemplo", "serio", "Ojo, el caso peligroso: si el alto se va a cero, la caja queda plana. Volumen cero. Determinante cero.",
      "det = 0: plana", ["cero"],
      E3([V("ancho", 2, 0, 0, "amarillo"), V("fondo", 0, 2, 0, "verde"), V("alto", 0, 0, 1, "azul", dash=True, w="alto")],
         [P("ancho", "fondo", "rojo", w="plana", lab="plana")], ejes=["", "", ""]),
      graf=[G("Determinante", "formula", "det A = 0", 2.4)]),
    S(5, "desarrollo", "entusiasmo", "Y una caja plana no se puede desaplastar. Por eso, determinante cero significa que no hay inversa.",
      "Sin inversa", ["inversa"],
      graf=[G("inversa", "cruz", "NO HAY INVERSA", 2.4)]),
    S(6, "resumen", "calma", "Para el examen: determinante cero, aplasta, filas dependientes y sin inversa.",
      "Para el examen", ["cero"],
      tarjeta=("Para el examen", ["det = factor de volumen", "det = 0 → aplasta", "det ≠ 0 → invertible"])),
])

SH["t3_2_libros_gauss_det"] = T("Empuja la pila de libros", "Determinantes con Gauss", [
    S(1, "hook", "sorpresa", "Empuja una pila de libros hacia un lado. Se inclina, pero ocupa exactamente lo mismo. Ese es el truco para calcular determinantes.",
      "Mismo volumen", ["exactamente"],
      E3([V("base", 2, 0, 0, "amarillo"), V("fondo", 0, 1, 0, "verde"), V("recta", 0, 0, 2, "gris", dash=True),
          V("inclinada", 1, 0, 2, "azul", w="inclina")], [P("base", "fondo", "rojo", lab="libros")], ejes=["", "", ""], orbita=8)),
    S(2, "desarrollo", "curiosidad", "Inclinar la pila es sumarle a una fila un múltiplo de otra. Y eso no cambia el determinante. Cero cambios.",
      "Sumar filas: igual", ["determinante"],
      graf=[G("sumarle", "formula", "F2 + k·F1", 2.4), G("Cero", "check", "det NO CAMBIA", 2.4)]),
    S(3, "desarrollo", "entusiasmo", "Así que haces ceros por debajo de la diagonal sin miedo, hasta dejar la matriz triangular.",
      "Hasta triangular", ["triangular"],
      graf=[G("triangular", "matriz", filas=[["2", "5", "7"], ["0", "3", "1"], ["0", "0", "1"]], dur=3.0)]),
    S(4, "ejemplo", "serio", "Y en una triangular el determinante es multiplicar la diagonal. Dos por tres por uno: seis. Sin más cuentas.",
      "Diagonal: 2·3·1 = 6", ["diagonal"],
      graf=[G("Dos", "formula", "2 · 3 · 1 = 6", 2.8)]),
    S(5, "desarrollo", "serio", "Ojo con las otras dos operaciones: cambiar dos filas cambia el signo, y multiplicar una fila por k multiplica el determinante por k.",
      "Las otras dos", ["signo"],
      graf=[G("signo", "formula", "F1 ↔ F2: −det", 2.4), G("multiplica", "formula", "k·F: k·det", 2.4)]),
    S(6, "resumen", "calma", "Para el examen: suma filas sin miedo, deja triangular, y multiplica la diagonal.",
      "Para el examen", ["diagonal"],
      tarjeta=("Para el examen", ["F + k·F: no cambia", "Cambiar filas: −", "Triangular: diagonal"])),
])

SH["t3_4_cramer_cafes"] = T("Los precios con Cramer", "Regla de Cramer", [
    S(1, "hook", "sorpresa", "Adivina el precio del café y del cruasán solo dividiendo dos números. Sin despejar nada.",
      "Solo dividir", ["dividiendo"],
      E3([V("pista 1", 1, 1, 0, "amarillo", w="café"), V("pista 2", 1, 2, 0, "verde", w="cruasán")], obj="taza", ejes=["café", "cruasán", ""], el=60, orbita=4)),
    S(2, "desarrollo", "curiosidad", "Pistas: un café y un cruasán, tres euros. Un café y dos cruasanes, cuatro euros.",
      "Dos pistas", ["tres", "cuatro"],
      graf=[G("Pistas", "matriz", filas=[["1", "1", "|", "3"], ["1", "2", "|", "4"]], dur=3.6)]),
    S(3, "desarrollo", "entusiasmo", "Determinante de la matriz: uno por dos menos uno por uno. Uno. Como no es cero, Cramer funciona.",
      "det A = 1", ["Cramer"],
      graf=[G("Determinante", "formula", "1·2 − 1·1 = 1", 2.8), G("Cramer", "check", "det ≠ 0", 2.0)]),
    S(4, "ejemplo", "curiosidad", "Para el café, cambias su columna por los precios: tres por dos menos uno por cuatro, dos. Dos entre uno: el café vale dos euros.",
      "Café = 2 €", ["café"],
      graf=[G("tres", "matriz", filas=[["3", "1"], ["4", "2"]], dur=2.8), G("Dos", "formula", "café = 2/1 = 2 €", 2.6)]),
    S(5, "desarrollo", "serio", "Ojo: si el determinante da cero, Cramer no sirve. Hay que volver a comparar rangos.",
      "Si det = 0, no", ["cero"],
      graf=[G("cero", "cruz", "det = 0: NO", 2.4)]),
    S(6, "resumen", "calma", "Para el examen: cada incógnita, su columna cambiada, entre el determinante. Solo si no es cero.",
      "Para el examen", ["determinante"],
      tarjeta=("Para el examen", ["xᵢ = det(Aᵢ) / det(A)", "Solo si det A ≠ 0"])),
])

# ---------------- TEMA 4: aplicaciones lineales ----------------
SH["t4_1_taxi_lineal"] = T("El taxi no es lineal", "Aplicación lineal", [
    S(1, "hook", "sorpresa", "Coges un taxi, no recorres ni un metro, y ya te cobran dos euros. Ese taxímetro no es lineal. Y es trampa de examen.",
      "Taxi = no lineal", ["lineal"],
      E3([V("viaje", 2, 0, 0, "amarillo", w="taxi")], obj="coche", ejes=["", "", ""], orbita=8),
      graf=[G("dos", "texto", "0 km → 2 €", 2.4)]),
    S(2, "desarrollo", "curiosidad", "Lineal significa dos cosas: el doble de viaje cuesta el doble, y dos viajes juntos cuestan lo mismo que por separado.",
      "Doble → doble", ["doble"],
      graf=[G("doble", "formula", "f(2v) = 2·f(v)", 2.6), G("juntos", "formula", "f(u+v) = f(u)+f(v)", 2.8)]),
    S(3, "desarrollo", "entusiasmo", "Con bajada de bandera falla. Un kilómetro, tres euros. Dos kilómetros, cuatro. No es el doble.",
      "3 € → 4 €", ["doble"],
      graf=[G("Un", "formula", "f(1) = 3", 2.0), G("Dos", "formula", "f(2) = 4 ≠ 6", 2.6)]),
    S(4, "ejemplo", "serio", "Ojo al truco rápido: una aplicación lineal siempre manda el cero al cero. Si el cero no va al cero, ya está: no es lineal.",
      "f(0) = 0 siempre", ["cero"],
      graf=[G("cero", "formula", "f(0) = 0", 2.4)]),
    S(5, "desarrollo", "divertido", "Por eso x más uno no es lineal aunque su gráfica sea una recta. No pasa por el origen.",
      "x + 1: no lineal", ["recta"],
      graf=[G("recta", "cruz", "f(0) = 1", 2.4)]),
    S(6, "resumen", "calma", "Para el examen: primero mira si el cero va al cero. Si pasa el filtro, comprueba la definición.",
      "Para el examen", ["cero"],
      tarjeta=("Para el examen", ["Filtro: f(0) = 0", "Luego f(λu+v)", "= λf(u) + f(v)"])),
])

SH["t4_2_sombra_nucleo"] = T("Lo que la sombra se come", "Núcleo e imagen", [
    S(1, "hook", "sorpresa", "A mediodía, la sombra de un palo vertical es un punto. El palo entero desaparece. Eso es el núcleo.",
      "El palo desaparece", ["núcleo"],
      E3([V("palo", 0, 0, 2, "azul", w="palo"), V("dron", 2, 1, 2, "amarillo"), V("sombra", 2, 1, 0, "gris", dash=True, w="sombra")],
         obj="dron", ejes=["", "", ""], orbita=8)),
    S(2, "desarrollo", "curiosidad", "La sombra es una aplicación lineal: coge cualquier vector del espacio y lo aplasta contra el suelo.",
      "Sombra = aplicación", ["aplicación"],
      E3([V("v", 2, 1, 2, "amarillo", w="vector"), V("f(v)", 2, 1, 0, "gris", dash=True, w="aplasta")], ejes=["", "", ""])),
    S(3, "desarrollo", "entusiasmo", "El núcleo es lo que va a parar al cero: la dirección vertical. Dimensión uno.",
      "Núcleo: lo vertical", ["núcleo"],
      E3([V("arriba", 0, 0, 2, "rojo", w="vertical")], ejes=["", "", ""]),
      graf=[G("Dimensión", "formula", "dim Ker = 1", 2.4)]),
    S(4, "desarrollo", "entusiasmo", "La imagen es donde caen las sombras: todo el suelo. Dimensión dos.",
      "Imagen: el suelo", ["imagen"],
      E3([V("a", 2, 0, 0, "amarillo"), V("b", 0, 2, 0, "verde")], [P("a", "b", "verde", w="suelo", lab="imagen")], ejes=["", "", ""]),
      graf=[G("Dimensión", "formula", "dim Im = 2", 2.4)]),
    S(5, "ejemplo", "serio", "Ojo al teorema: uno más dos, tres. Núcleo más imagen da siempre la dimensión de salida. Si no cuadra, tienes un error.",
      "1 + 2 = 3", ["teorema"],
      graf=[G("uno", "formula", "dim Ker + dim Im = 3", 3.2)]),
    S(6, "resumen", "calma", "Para el examen: núcleo, resuelve f igual a cero. Imagen, mira el rango. Y el teorema para cuadrar.",
      "Para el examen", ["núcleo", "Imagen"],
      tarjeta=("Para el examen", ["Ker: f(x) = 0", "Im: rango de A", "Ker + Im = dim salida"])),
])

SH["t4_3_movil_matriz"] = T("Girar la pantalla del móvil", "Matriz asociada", [
    S(1, "hook", "sorpresa", "Cuando giras el móvil, la pantalla rota noventa grados. Y toda esa rotación cabe en cuatro números.",
      "4 números", ["cuatro"],
      e3=E3([V("pantalla", 2, 1, 0, "amarillo", w="giras"), V("girada", -1, 2, 0, "verde", w="rota")], ejes=["", "", ""], el=80, orbita=0, az=0),
      graf=[G("cuatro", "matriz", filas=[["0", "−1"], ["1", "0"]], dur=2.4)]),
    S(2, "desarrollo", "curiosidad", "Solo tienes que mirar adónde van los dos vectores básicos. El de la derecha pasa a apuntar arriba.",
      "e₁ → arriba", ["arriba"],
      E3([V("e1", 2, 0, 0, "amarillo", w="derecha"), V("f(e1)", 0, 2, 0, "amarillo", dash=True, w="arriba")], ejes=["", "", ""], el=80, orbita=0, az=0)),
    S(3, "desarrollo", "curiosidad", "Y el de arriba pasa a apuntar a la izquierda.",
      "e₂ → izquierda", ["izquierda"],
      E3([V("e2", 0, 2, 0, "verde", w="arriba"), V("f(e2)", -2, 0, 0, "verde", dash=True, w="izquierda")], ejes=["", "", ""], el=80, orbita=0, az=0)),
    S(4, "ejemplo", "entusiasmo", "Ojo, que aquí está el truco: cada imagen va en una columna. Cero uno en la primera, menos uno cero en la segunda. Columnas, no filas.",
      "Imágenes en columnas", ["columna"],
      graf=[G("columna", "matriz", filas=[["0", "−1"], ["1", "0"]], dur=3.4), G("Columnas", "check", "COLUMNAS", 2.0)]),
    S(5, "desarrollo", "entusiasmo", "Y ya está: para girar cualquier vector, multiplicas por esta matriz. Infinitos vectores, cuatro números.",
      "Multiplica y listo", ["matriz"]),
    S(6, "resumen", "calma", "Para el examen: imágenes de la base, en columnas. Y fíjate en qué base trabajas.",
      "Para el examen", ["columnas"],
      tarjeta=("Para el examen", ["Columna j = f(eⱼ)", "Escrita en la base", "de llegada"])),
])

SH["t4_4_baldosas_cambio_base"] = T("Las baldosas en diagonal", "Cambio de base", [
    S(1, "hook", "sorpresa", "El mismo punto del suelo puede tener dos direcciones distintas. Y las dos son verdad. Depende de cómo cuentes las baldosas.",
      "Dos direcciones", ["verdad"],
      E3([V("punto", 3, 1, 0, "amarillo", w="punto"), V("n1", 1, 1, 0, "rojo", w="dos"), V("n2", 1, -1, 0, "azul", w="baldosas")], ejes=["", "", ""], el=80, orbita=0, az=0)),
    S(2, "desarrollo", "curiosidad", "Con baldosas normales, el punto está en tres, uno. Tres a la derecha, uno arriba.",
      "(3, 1) normal", ["tres"],
      E3([V("x", 3, 0, 0, "amarillo", w="Tres"), V("y", 0, 1, 0, "verde", desde="x", w="uno")], ejes=["", "", ""], el=80, orbita=0, az=0),
      graf=[G("punto", "formula", "(3, 1)", 2.4)]),
    S(3, "desarrollo", "entusiasmo", "Ahora con baldosas en diagonal: uno uno, y uno menos uno. Dos de la primera y una de la segunda te dejan en el mismo sitio.",
      "Baldosas en diagonal", ["mismo"],
      E3([V("2·n1", 2, 2, 0, "rojo", w="Dos"), V("n2", 1, -1, 0, "azul", desde="2·n1", w="una")], ejes=["", "", ""], el=80, orbita=0, az=0),
      graf=[G("sitio", "formula", "2(1,1) + (1,−1) = (3,1)", 3.0)]),
    S(4, "ejemplo", "serio", "Ojo: el punto no se ha movido. Solo cambia la forma de contarlo. Dos, uno en la base nueva. Tres, uno en la normal.",
      "El punto no se mueve", ["movido"],
      graf=[G("Dos", "formula", "(2, 1)_N = (3, 1)", 2.8)]),
    S(5, "desarrollo", "entusiasmo", "La matriz de cambio lleva en columnas las baldosas nuevas. Y para volver, usas su inversa.",
      "Columnas = base nueva", ["columnas"],
      graf=[G("columnas", "matriz", filas=[["1", "1"], ["1", "−1"]], dur=2.8), G("inversa", "formula", "volver: P⁻¹", 2.2)]),
    S(6, "resumen", "calma", "Para el examen: base nueva escrita en la vieja, en columnas. Para volver, inversa.",
      "Para el examen", ["inversa"],
      tarjeta=("Para el examen", ["Columnas: base nueva", "escrita en la vieja", "Volver: inversa"])),
])

# ---------------- TEMA 5: producto escalar ----------------
SH["t5_2_carrito_producto_escalar"] = T("Empujar el carrito en diagonal", "Producto escalar", [
    S(1, "hook", "sorpresa", "Si empujas el carrito del súper desde arriba, en diagonal, parte de tu fuerza se pierde. El producto escalar te dice cuánta.",
      "Fuerza perdida", ["escalar"],
      E3([V("avance", 2, 0, 0, "amarillo"), V("fuerza", 2, 0, 1.5, "rojo", w="diagonal")], obj="coche", ejes=["", "", ""], orbita=6)),
    S(2, "desarrollo", "curiosidad", "Solo cuenta la parte de la fuerza que va en la dirección del movimiento. Es la sombra de un vector sobre el otro.",
      "Solo cuenta la sombra", ["sombra"],
      E3([V("fuerza", 2, 0, 1.5, "rojo"), V("útil", 2, 0, 0, "amarillo", dash=True, w="sombra")], obj="coche", ejes=["", "", ""])),
    S(3, "desarrollo", "entusiasmo", "Producto escalar: multiplicas componente a componente y sumas. Dos, cero, por uno, uno: dos más cero, dos.",
      "u·v = Σ uᵢvᵢ", ["escalar"],
      graf=[G("multiplicas", "formula", "(2,0)·(1,1) = 2+0", 3.0), G("dos", "formula", "= 2", 1.8)]),
    S(4, "ejemplo", "serio", "Ojo al caso clave: si empujas en perpendicular, hacia abajo, no avanza nada. Producto escalar cero. Vectores ortogonales.",
      "Perpendicular = 0", ["ortogonales"],
      E3([V("avance", 2, 0, 0, "amarillo"), V("fuerza", 0, 0, 2, "rojo", w="perpendicular")], obj="coche", ejes=["", "", ""]),
      graf=[G("ortogonales", "formula", "u·v = 0", 2.4)]),
    S(5, "desarrollo", "entusiasmo", "Y un vector consigo mismo da su longitud al cuadrado. Siempre positivo, salvo el cero. Eso se llama definido positivo.",
      "v·v > 0", ["positivo"],
      graf=[G("longitud", "formula", "v·v = ‖v‖²", 2.6)]),
    S(6, "resumen", "calma", "Para el examen: simétrico, definido positivo, y ortogonal significa producto cero.",
      "Para el examen", ["ortogonal"],
      tarjeta=("Para el examen", ["Simétrico", "Definido positivo", "u ⟂ v ⇔ u·v = 0"])),
])

SH["t5_3_escuadra_gram_schmidt"] = T("Enderezar las patas de la mesa", "Gram-Schmidt", [
    S(1, "hook", "sorpresa", "Tienes dos patas de mesa torcidas. Con un solo truco, la segunda queda perfectamente perpendicular. Ese truco vale puntos en el examen.",
      "Enderezar vectores", ["perpendicular"],
      E3([V("u1", 2, 0, 0, "amarillo"), V("v2", 1, 2, 0, "rojo", w="segunda")], ejes=["", "", ""], el=70, orbita=0, az=-10)),
    S(2, "desarrollo", "curiosidad", "La primera la dejas como está. A la segunda le quitas su sombra sobre la primera.",
      "Quita la sombra", ["sombra"],
      E3([V("u1", 2, 0, 0, "amarillo"), V("v2", 1, 2, 0, "rojo"), V("sombra", 1, 0, 0, "gris", dash=True, w="sombra")],
         ejes=["", "", ""], el=70, orbita=0, az=-10)),
    S(3, "desarrollo", "entusiasmo", "Uno, dos menos su sombra, uno, cero. Queda cero, dos: perpendicular a la primera.",
      "(1,2) − (1,0) = (0,2)", ["perpendicular"],
      E3([V("u1", 2, 0, 0, "amarillo"), V("u2", 0, 2, 0, "verde", w="Queda")], ejes=["", "", ""], el=70, orbita=0, az=-10),
      graf=[G("Uno", "formula", "(1,2) − (1,0)", 2.4), G("Queda", "formula", "= (0, 2)", 2.2)]),
    S(4, "ejemplo", "serio", "Ojo: la sombra se calcula con el producto escalar que te den en el enunciado, no siempre el de toda la vida.",
      "Usa su producto", ["enunciado"],
      graf=[G("sombra", "formula", "(v·u)/(u·u) · u", 3.0)]),
    S(5, "desarrollo", "entusiasmo", "Con tres vectores, igual: al tercero le quitas las sombras sobre los dos primeros. Y al final divides por la longitud.",
      "Y normaliza", ["longitud"]),
    S(6, "resumen", "calma", "Para el examen: quita sombras, comprueba que los productos dan cero, y normaliza.",
      "Para el examen", ["cero"],
      tarjeta=("Para el examen", ["Quita las sombras", "Comprueba: producto 0", "Normaliza"])),
])

SH["t5_4_sombra_proyeccion"] = T("La sombra del dron a mediodía", "Proyección ortogonal", [
    S(1, "hook", "sorpresa", "La sombra de un dron a mediodía es la mejor aproximación que existe de ese dron en el suelo. Y eso es una proyección ortogonal.",
      "Sombra = proyección", ["proyección"],
      E3([V("dron", 2, 1, 2, "azul"), V("sombra", 2, 1, 0, "gris", dash=True, w="sombra")], [], obj="dron", ejes=["", "", ""], orbita=8)),
    S(2, "desarrollo", "curiosidad", "El dron está en dos, uno, dos. Su sombra en el suelo: dos, uno, cero.",
      "(2,1,2) → (2,1,0)", ["sombra"],
      E3([V("v", 2, 1, 2, "azul", w="dron"), V("proyección", 2, 1, 0, "amarillo", w="sombra")], obj="dron", ejes=["", "", ""])),
    S(3, "desarrollo", "entusiasmo", "Lo que sobra es la altura: cero, cero, dos. Y ese trozo es perpendicular al suelo.",
      "Resto ⟂ suelo", ["perpendicular"],
      E3([V("proyección", 2, 1, 0, "amarillo"), V("resto", 0, 0, 2, "rojo", desde="proyección", w="altura")],
         obj="dron", ejes=["", "", ""])),
    S(4, "ejemplo", "serio", "Ojo, esto es lo que se comprueba en el examen: lo que sobra al proyectar tiene que caer en el ortogonal. Si no, hay un error.",
      "Comprueba el resto", ["ortogonal"],
      graf=[G("ortogonal", "check", "RESTO ⟂ W", 2.4)]),
    S(5, "desarrollo", "entusiasmo", "Con una base ortogonal del suelo, la proyección es sumar la sombra sobre cada vector de la base.",
      "Suma de sombras", ["sombra"],
      graf=[G("proyección", "formula", "Σ (v·uᵢ)/(uᵢ·uᵢ) uᵢ", 3.0)]),
    S(6, "resumen", "calma", "Para el examen: proyección más resto igual al vector, y el resto perpendicular.",
      "Para el examen", ["perpendicular"],
      tarjeta=("Para el examen", ["v = proy + resto", "resto ⟂ W", "Base ortogonal"])),
])

# ---------------- TEMA 6: valores propios ----------------
SH["t6_1_puerta_vectores_propios"] = T("La bisagra que no se mueve", "Vectores propios", [
    S(1, "hook", "sorpresa", "Cuando giras una puerta, todo se mueve… menos una línea. Esa línea es un vector propio.",
      "Lo que no se mueve", ["propio"],
      E3([V("bisagra", 0, 0, 2, "rojo", w="línea"), V("puerta", 2, 0, 0, "gris"), V("girada", 0, 2, 0, "azul", w="giras")],
         [P("bisagra", "girada", "azul")], ejes=["", "", ""], orbita=10)),
    S(2, "desarrollo", "curiosidad", "Un vector propio es uno que la matriz no tuerce. Como mucho lo estira, lo encoge o le da la vuelta.",
      "No se tuerce", ["tuerce"]),
    S(3, "desarrollo", "entusiasmo", "Ese factor de estirar es el valor propio, lambda. A por v igual a lambda por v. En la bisagra, lambda vale uno.",
      "Av = λv", ["lambda"],
      graf=[G("A", "formula", "A·v = λ·v", 2.8), G("bisagra", "formula", "λ = 1", 2.2)]),
    S(4, "ejemplo", "serio", "Ojo con un ejemplo de cabeza: estirar al doble a lo ancho. Lo horizontal se estira por dos y lo vertical se queda igual.",
      "λ = 2 y λ = 1", ["doble"],
      E3([V("ancho", 1, 0, 0, "amarillo", w="ancho"), V("estirado", 2, 0, 0, "amarillo", dash=True, w="dos"),
          V("vertical", 0, 0, 1.5, "azul", w="vertical")], ejes=["", "", ""])),
    S(5, "desarrollo", "entusiasmo", "Para encontrarlos: determinante de A menos lambda por la identidad, igual a cero. Sus raíces son los valores propios.",
      "det(A − λI) = 0", ["raíces"],
      graf=[G("determinante", "formula", "det(A − λI) = 0", 3.0)]),
    S(6, "resumen", "calma", "Para el examen: la suma de valores propios es la traza, y su producto el determinante.",
      "Para el examen", ["traza"],
      tarjeta=("Para el examen", ["Σλ = traza", "Πλ = det", "Av = λv"])),
])

SH["t6_2_goma_diagonaliza"] = T("Estirar una goma elástica", "Diagonalización", [
    S(1, "hook", "sorpresa", "Estira una goma a lo ancho y a lo alto. Parece complicado, pero en la base correcta solo son dos números. Eso es diagonalizar.",
      "Solo dos números", ["diagonalizar"],
      e3=E3([V("ancho", 1, 0, 0, "amarillo"), V("2·ancho", 2, 0, 0, "amarillo", dash=True, w="ancho"), V("alto", 0, 0, 1, "azul"), V("3·alto", 0, 0, 3, "azul", dash=True, w="alto")], ejes=["", "", ""]),
      graf=[G("dos", "matriz", filas=[["2", "0"], ["0", "3"]], dur=2.6)]),
    S(2, "desarrollo", "curiosidad", "Diagonalizar es encontrar una base de vectores propios. En esa base, la matriz solo estira cada eje.",
      "Base de propios", ["propios"],
      E3([V("e1", 1, 0, 0, "amarillo"), V("2·e1", 2, 0, 0, "amarillo", dash=True, w="estira"), V("e2", 0, 0, 1, "azul"),
          V("3·e2", 0, 0, 3, "azul", dash=True, w="eje")], ejes=["", "", ""])),
    S(3, "ejemplo", "serio", "Ojo con la pila de libros empujada: uno uno, cero uno. Solo hay una dirección que no se tuerce. Le falta otra: no diagonaliza.",
      "Cizalla: no diagonaliza", ["diagonaliza"],
      E3([V("base", 2, 0, 0, "amarillo", w="dirección"), V("inclinada", 1, 0, 2, "rojo", w="pila")], ejes=["", "", ""]),
      graf=[G("uno", "matriz", filas=[["1", "1"], ["0", "1"]], dur=2.6), G("diagonaliza", "cruz", "NO DIAGONALIZA", 2.2)]),
    S(4, "desarrollo", "entusiasmo", "La regla: para cada lambda, la dimensión de su núcleo tiene que igualar su multiplicidad. Aquí, uno contra dos.",
      "dim = multiplicidad", ["multiplicidad"],
      graf=[G("multiplicidad", "formula", "dim Ker(A−λI) = m(λ)", 3.2)]),
    S(5, "desarrollo", "divertido", "Atajo: si todos los valores propios son distintos, diagonaliza seguro.",
      "Distintos → sí", ["distintos"],
      graf=[G("distintos", "check", "SEGURO QUE SÍ", 2.2)]),
    S(6, "resumen", "calma", "Para el examen: con raíces repetidas, compara dimensión y multiplicidad.",
      "Para el examen", ["repetidas"],
      tarjeta=("Para el examen", ["λ distintos: sí", "Repetidos: dim = m", "P⁻¹AP = D"])),
])

SH["t6_3_conejos_potencias"] = T("Los conejos y la potencia diez", "Potencias con diagonalización", [
    S(1, "hook", "sorpresa", "Si cada mes los conejos se duplican, en diez meses no multiplicas diez matrices. Elevas un número. Te enseño el truco.",
      "A¹⁰ sin sufrir", ["truco"],
      E3([V("conejos", 3, 0, 0, "amarillo", w="duplican")], obj="pelota", ejes=["", "", ""], orbita=6),
      graf=[G("diez", "formula", "2¹⁰ = 1024", 2.6)]),
    S(2, "desarrollo", "curiosidad", "Si A diagonaliza, A es P por D por P inversa. Al elevar, las P de en medio se cancelan.",
      "A = PDP⁻¹", ["cancelan"],
      graf=[G("A", "formula", "A = P·D·P⁻¹", 2.8), G("cancelan", "formula", "Aⁿ = P·Dⁿ·P⁻¹", 3.0)]),
    S(3, "desarrollo", "entusiasmo", "Y elevar una diagonal es elevar cada número. Dos a la diez, mil veinticuatro. Uno a la diez, uno.",
      "Dⁿ: cada número", ["elevar"],
      graf=[G("diez", "matriz", filas=[["2¹⁰", "0"], ["0", "1¹⁰"]], dur=2.6), G("mil", "formula", "2¹⁰ = 1024", 2.4)]),
    S(4, "ejemplo", "serio", "Ojo al orden: P, luego D a la n, luego P inversa. Si lo cambias, el resultado está mal.",
      "Orden: P, Dⁿ, P⁻¹", ["orden"],
      graf=[G("orden", "cruz", "P⁻¹ · Dⁿ · P", 2.2)]),
    S(5, "desarrollo", "entusiasmo", "Truco de comprobación: la traza de A a la n es la suma de los valores propios elevados. Mil veinticuatro más uno.",
      "Comprueba con la traza", ["traza"],
      graf=[G("traza", "formula", "tr = 1024 + 1", 2.6)]),
    S(6, "resumen", "calma", "Para el examen: diagonaliza, eleva la diagonal, y vuelve con P y P inversa.",
      "Para el examen", ["diagonal"],
      tarjeta=("Para el examen", ["Aⁿ = P Dⁿ P⁻¹", "Dⁿ: eleva la diagonal", "Comprueba la traza"])),
])

# ---------------- TEMA 7: operadores ----------------
SH["t7_1_espejo_operadores"] = T("Espejos, giros y masa de pizza", "Tipos de operadores", [
    S(1, "hook", "sorpresa", "Un espejo y un giro del móvil tienen algo en común: nunca cambian el tamaño de nada. Son operadores ortogonales.",
      "No cambian tamaños", ["ortogonales"],
      E3([V("v", 2, 1, 0, "amarillo", w="espejo"), V("reflejo", 2, -1, 0, "azul", dash=True, w="giro")], ejes=["", "", ""], el=80, orbita=0, az=0)),
    S(2, "desarrollo", "curiosidad", "Ortogonal: conserva longitudes y ángulos. Su inversa es su traspuesta. Y sus valores propios reales solo pueden ser uno o menos uno.",
      "A⁻¹ = Aᵀ", ["traspuesta"],
      graf=[G("traspuesta", "formula", "A⁻¹ = Aᵀ", 2.6), G("uno", "formula", "λ = ±1", 2.2)]),
    S(3, "desarrollo", "entusiasmo", "Estirar masa de pizza en dos direcciones perpendiculares es otro tipo: simétrico. Su matriz es igual a su traspuesta.",
      "Simétrico: A = Aᵀ", ["simétrico"],
      E3([V("ancho", 2, 0, 0, "amarillo", w="Estirar"), V("fondo", 0, 3, 0, "verde", w="perpendiculares")], [P("ancho", "fondo", "rojo", lab="pizza")], ejes=["", "", ""])),
    S(4, "ejemplo", "serio", "Ojo, trampa: un operador ortogonal no tiene nada que ver con que dos vectores sean ortogonales. Mismo nombre, otra cosa.",
      "Mismo nombre, otra cosa", ["trampa"],
      graf=[G("trampa", "cruz", "NO CONFUNDIR", 2.4)]),
    S(5, "desarrollo", "serio", "Y todo esto solo vale en base ortonormal. En otra base, que la matriz sea simétrica no dice nada.",
      "Solo en ortonormal", ["ortonormal"]),
    S(6, "resumen", "calma", "Para el examen: ortogonal, inversa igual a traspuesta. Simétrico, igual a su traspuesta.",
      "Para el examen", ["traspuesta"],
      tarjeta=("Para el examen", ["Ortogonal: A⁻¹ = Aᵀ", "Simétrico: A = Aᵀ", "Solo en ortonormal"])),
])

SH["t7_2_globo_espectral"] = T("Aplasta un globo", "Teorema espectral", [
    S(1, "hook", "sorpresa", "Aplasta un globo como quieras. Siempre tiene tres ejes perpendiculares: uno largo, uno medio y uno corto. Eso es el teorema espectral.",
      "Tres ejes perpendiculares", ["espectral"],
      E3([V("largo", 3, 0, 0, "amarillo", w="largo"), V("medio", 0, 2, 0, "verde", w="medio"), V("corto", 0, 0, 1, "azul", w="corto")],
         obj="pelota", ejes=["", "", ""], orbita=10)),
    S(2, "desarrollo", "curiosidad", "Teorema espectral: un operador simétrico siempre tiene una base ortonormal de vectores propios.",
      "Simétrico → base ortonormal", ["ortonormal"]),
    S(3, "desarrollo", "entusiasmo", "En esa base, la matriz es diagonal: solo estira cada eje. Tres, dos y uno, como el globo.",
      "Diagonal en esa base", ["diagonal"],
      graf=[G("diagonal", "matriz", filas=[["3", "0", "0"], ["0", "2", "0"], ["0", "0", "1"]], dur=3.0)]),
    S(4, "ejemplo", "serio", "Ojo al regalo: el cambio de base es ortogonal, así que su inversa es su traspuesta. No calculas ninguna inversa.",
      "P⁻¹ = Pᵀ", ["traspuesta"],
      graf=[G("traspuesta", "formula", "P⁻¹ = Pᵀ", 2.6)]),
    S(5, "desarrollo", "entusiasmo", "Y los vectores propios de valores distintos ya salen perpendiculares. Gram-Schmidt solo dentro de cada valor repetido.",
      "Distintos: ya ⟂", ["perpendiculares"],
      graf=[G("perpendiculares", "check", "YA SON ⟂", 2.2)]),
    S(6, "resumen", "calma", "Para el examen: escribe la justificación. Base ortonormal y matriz simétrica, luego diagonaliza en base ortonormal.",
      "Para el examen", ["justificación"],
      tarjeta=("Para el examen", ["Justifica primero", "Simétrico → diagonaliza", "P ortogonal"])),
])


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    for slug, g in SH.items():
        (OUT / f"{slug}.json").write_text(json.dumps(g, ensure_ascii=False, indent=1), encoding="utf-8")
    print(len(SH), "guiones en", OUT)


if __name__ == "__main__":
    main()
