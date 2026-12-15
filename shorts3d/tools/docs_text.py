# -*- coding: utf-8 -*-
"""Textos de producción (secciones 1, 3, 4 y 7) de los 3 shorts del Tema 1."""

A = dict(
    nombre="Short A · Intuición geométrica 3D",
    titulo="El dron con 3 botones que NUNCA despega",
    subtema="Tema 1 · sesiones 1.2-1.4: combinación lineal, subespacio generado ⟨S⟩, independencia lineal, rango, base y dimensión.",
    fuente="Ejemplo cotidiano con cuentas de cabeza (pedido tuyo: nada de números de la práctica). Concepto de los apuntes del Drive («Repàs · Temes 1-2», bloques 2 y 3): ⟨S⟩, independencia, rango = dimensión de lo generado, n vectores l.i. en un espacio de dimensión n = base.",
    metafora="«Los botones de un dron»: cada botón mueve el dron en una dirección (un vector). Con un botón solo vas adelante y atrás (una recta). Con dos, llegas a todo el suelo (un plano). Un tercer botón «diagonal» parece nuevo, pero es adelante + derecha: no te despega del suelo. Solo un botón «subir», que sale del plano, te da todo el espacio.",
    hooks=[
        ("Choque visual (cotidiano)", "Un dron con tres botones da vueltas por el suelo y el rótulo dice «que NUNCA despega»."),
        ("Error de examen", "«Tres vectores, ninguno múltiplo de otro… y son dependientes. Así se pierden puntos en la P1.»"),
        ("Curiosidad", "«¿Cuántos botones necesita un dron para llegar a cualquier sitio? Tres no siempre bastan.»"),
    ],
    storyboard=[
        ("0–2,5 s", "Ejes 3D; dron (cuerpo gris, rotores cian) que se mueve adelante, a la derecha y en diagonal sin despegar", "Plano 3/4 (phi 66°, theta −50°), órbita lenta", "Fondo #0B0F1A, rotores cian", "«Un dron con 3 botones… / que NUNCA despega»", "Zumbido de dron + golpe grave en «NUNCA»"),
        ("2,5–7 s", "Flechas u (cian), v (magenta), w (amarillo) desde el origen; el dron vuelve al centro", "Órbita 30°", "Neón por vector", "«Cada botón es un vector» + coordenadas + «adelante · derecha · diagonal»", "Pop por flecha"),
        ("7–14 s", "Solo u; la recta cian se dibuja; el dron va adelante y atrás por ella", "Gira 25° a la derecha", "Recta cian brillante", "«1 botón → una RECTA» + ⟨u⟩ = {λu}", "Zumbido que va y viene"),
        ("14–23 s", "Entra v; la recta se arrastra en la dirección de v y barre el suelo morado; el dron recorre el suelo", "Fija", "Plano lila translúcido con cuadrícula", "«2 botones → un PLANO (el suelo)» + ⟨u,v⟩", "Swoosh largo durante el barrido"),
        ("23–34 s", "Entra w; construcción u y luego v en la punta de u: el dron acaba en la punta de w", "Baja a ras de suelo (phi 90°): todo se ve como una línea; vuelve a 3/4", "Amarillo para w", "«¿Y la diagonal? = adelante + derecha» + (1,0,0)+(0,1,0)=(1,1,0) + «A ras de suelo: nada sube»", "Tic en cada flecha, “clac” al encajar"),
        ("34–42 s", "Cruz naranja sobre w", "Órbita inversa 60°", "Naranja de aviso", "«DEPENDIENTES · rango 2» + ⟨u,v,w⟩ = suelo: z = 0 + nota «Ninguno es múltiplo de otro… y sobra uno»", "Buzzer corto"),
        ("42–51 s", "Sale w, entra e₃ (verde, hacia arriba); el dron despega; copias verdes del suelo apiladas", "Órbita rápida, se aleja", "Verde neón", "«Botón SUBIR → todo ℝ³» + e₃ ∉ suelo + base de ℝ³", "Riser ascendente + despegue"),
        ("51–57 s", "Escena girando, dron en el aire", "Órbita lenta", "Tarjeta con borde amarillo", "Tarjeta «PARA EL EXAMEN»", "Ding final"),
    ],
    latex=[
        ("Botones como vectores", r"\vec u=(1,0,0),\qquad \vec v=(0,1,0),\qquad \vec w=(1,1,0)"),
        ("Un vector genera una recta", r"\langle \vec u\rangle=\{\lambda\vec u:\ \lambda\in\mathbb R\}=\{(\lambda,0,0)\}"),
        ("Dos vectores no proporcionales generan un plano", r"\langle \vec u,\vec v\rangle=\{\lambda\vec u+\mu\vec v\}=\{(\lambda,\mu,0)\}=\{z=0\}"),
        ("El tercero es suma de los otros dos (de cabeza)", r"(1,0,0)+(0,1,0)=(1,1,0)\ \Rightarrow\ \vec w=\vec u+\vec v"),
        ("Dependencia: combinación nula no trivial", r"1\cdot\vec u+1\cdot\vec v-1\cdot\vec w=\vec 0\quad(\text{coeficientes no todos nulos})"),
        ("Conclusión", r"\operatorname{rang}\{\vec u,\vec v,\vec w\}=2,\qquad \langle\vec u,\vec v,\vec w\rangle=\{z=0\},\qquad \dim=2"),
        ("Un vector fuera del plano", r"\vec e_3=(0,0,1):\ z=1\neq0\Rightarrow \vec e_3\notin\langle\vec u,\vec v\rangle\Rightarrow \{\vec u,\vec v,\vec e_3\}\ \text{l.i.}"),
        ("Base de ℝ³", r"\lambda\vec u+\mu\vec v+\nu\vec e_3=(\lambda,\mu,\nu)\ \Rightarrow\ \text{cualquier }(x,y,z)\text{ se alcanza de una sola forma}"),
        ("Regla para el examen", r"\dim\langle S\rangle=\operatorname{rang}(S)\le \#S,\qquad \text{en }\mathbb R^n:\ n\ \text{vectores l.i.}\iff\text{base}"),
    ],
    pub=dict(
        titulos=[
            "Un dron con 3 botones que NUNCA despega 🚁 (álgebra lineal)",
            "Ninguno es múltiplo de otro… y SON DEPENDIENTES",
            "Recta, plano y espacio con un dron, en 60 segundos",
        ],
        descripcion="Independencia lineal, rango y base explicados con los botones de un dron. Un botón te da una recta, dos te dan el suelo… y el tercero solo cuenta si te hace despegar. Cuentas de cabeza, todo en 3D. Guárdalo para la P1. 📌",
        hashtags="#algebralineal #matematicas #universidad #ingenieria #independencialineal #espaciosvectoriales #examen #estudiar #3blue1brown #matesfaciles #upc #fyp",
        comentario="📌 PREGUNTA TRAMPA: un dron tiene 3 botones y NINGUNO es múltiplo de otro. ¿Seguro que puede llegar a cualquier punto del espacio? SÍ o NO y por qué 👇 (pista: segundo 25)",
    ),
)

B = dict(
    nombre="Short B · Error típico de examen / paradoja en 3D",
    titulo="La puerta que nunca toca el suelo en un solo punto",
    subtema="Tema 1 · sesión 1.4: subespacios, intersección F ∩ G, suma F + G, suma directa y fórmula de Grassmann. Trampa extra: la unión F ∪ G no es subespacio.",
    fuente="Ejemplo cotidiano con cuentas de cabeza: suelo E: z = 0, puerta F: x = 0 (gira sobre la bisagra, el eje z). Pregunta tipo examen ya anotada en la serie: «dim F = 2, dim G = 2 en ℝ³: ¿puede ser F ∩ G = {0}?» (No). Fórmula de Grassmann y «la unión no es subespacio» en el bloque 4 del resumen del Drive.",
    metafora="«Una puerta y el suelo»: los dos son planos que pasan por la bisagra (el origen). Abras la puerta lo que la abras, su borde inferior siempre toca el suelo en una línea entera, nunca en un solo punto. En 2D dos rectas sí se cortan en un punto: por eso el error.",
    hooks=[
        ("Choque visual (cotidiano)", "Una puerta se abre y se cierra sobre el suelo y la línea amarilla donde se tocan no desaparece nunca: «IMPOSIBLE en ℝ³»."),
        ("Error de examen", "«Si contestas que dos planos pueden ser suma directa en ℝ³, ese apartado es un cero.»"),
        ("Curiosidad", "«¿Puedes colocar una puerta que toque el suelo en un solo punto? Inténtalo.»"),
    ],
    storyboard=[
        ("0–2,5 s", "Suelo azul, puerta magenta con bisagra blanca y pomo amarillo; la puerta se abre 50°; aparece la línea amarilla", "phi 68°, theta −40°, órbita 20°", "Fondo oscuro, planos translúcidos con cuadrícula", "«¿Una puerta que toque el suelo en UN solo punto?» + «IMPOSIBLE en ℝ³»", "Chirrido de puerta + impacto grave"),
        ("2,5–9 s", "La puerta se cierra; suelo y puerta con su línea común", "Órbita 45°", "Azul / magenta", "«El suelo y una puerta» + E: z = 0, F: x = 0", "Pop por ecuación"),
        ("9–12,5 s", "Inserción 2D: dos rectas que se cortan solo en el 0", "Fija", "Tarjeta con borde rojo", "«El error: pensar en 2D» + «ℝ²: 2 rectas → solo {0}»", "Sonido de “error”"),
        ("12,5–18 s", "La puerta da una vuelta entera; la línea amarilla gira con ella pero sigue ahí", "Órbita 60° durante el giro", "Línea amarilla emisiva", "«Abro la puerta… y la recta SIGUE ahí»", "Chirrido largo que sube"),
        ("18–31 s", "Escena fija; la línea parpadea al final", "Fija", "Fórmulas en blanco, conclusión en amarillo", "Grassmann en 3 líneas: dim(E+F)=…, 2+2−dim(E∩F) ≤ 3, dim(E∩F) ≥ 1", "Tic por línea, ding en la conclusión"),
        ("31–41 s", "Flecha sobre el eje y; la cámara se alinea con él y la recta se ve como un punto", "Se alinea con el eje y (phi 90°, theta 90°); vuelve", "Amarillo", "«E ∩ F: junta las ecuaciones» + {z=0, x=0} ⇒ y·(0,1,0) + «Vista desde la recta: un punto»", "Whoosh largo"),
        ("41–50 s", "(1,0,0) en el suelo, (0,0,1) en la puerta, suma roja (1,0,1) fuera de los dos", "Órbita lenta 40°", "Rojo para la suma", "«Trampa 2: E ∪ F NO es subespacio» + (1,0,0)+(0,0,1)=(1,0,1) ∉ E ∪ F", "Buzzer"),
        ("50–57 s", "Escena completa girando", "Órbita lenta", "Tarjeta amarilla", "Tarjeta «PARA EL EXAMEN»", "Ding final"),
    ],
    latex=[
        ("Los dos planos", r"E=\{z=0\}\ (\text{suelo}),\qquad F=\{x=0\}\ (\text{puerta}),\qquad \dim E=\dim F=2"),
        ("Fórmula de Grassmann", r"\dim(E+F)=\dim E+\dim F-\dim(E\cap F)"),
        ("Cota: E + F vive en ℝ³", r"\dim(E+F)=2+2-\dim(E\cap F)\ \le\ 3"),
        ("Despejando", r"\dim(E\cap F)\ \ge\ 1\quad\Rightarrow\quad E\cap F\neq\{\vec 0\}\quad\Rightarrow\quad E\oplus F\ \text{imposible en }\mathbb R^3"),
        ("Intersección: juntar las implícitas (de cabeza)", r"\begin{cases}z=0\\ x=0\end{cases}\Rightarrow (x,y,z)=(0,y,0)=y\,(0,1,0)\Rightarrow E\cap F=\langle(0,1,0)\rangle"),
        ("Suma (con Grassmann)", r"\dim(E+F)=2+2-1=3\Rightarrow E+F=\mathbb R^3"),
        ("Puerta abierta un ángulo α (normal girada)", r"F_\alpha:\ x\cos\alpha+y\sin\alpha=0\ \Rightarrow\ E\cap F_\alpha=\langle(-\sin\alpha,\cos\alpha,0)\rangle\ \ \text{para todo }\alpha"),
        ("La unión no es subespacio", r"(1,0,0)\in E,\ (0,0,1)\in F,\ (1,0,1):\ z=1\neq0,\ x=1\neq0\Rightarrow(1,0,1)\notin E\cup F"),
        ("Generalización útil", r"\text{En }\mathbb R^n:\ \dim F+\dim G>n\ \Rightarrow\ F\cap G\neq\{\vec 0\}"),
    ],
    pub=dict(
        titulos=[
            "Ninguna puerta toca el suelo en un solo punto 🚪 (Grassmann)",
            "La pregunta de la P1 que suspende a medio grupo | Álgebra Lineal",
            "Abre la puerta como quieras: la recta sigue ahí",
        ],
        descripcion="La fórmula de Grassmann con una puerta y el suelo: dos planos de ℝ³ por el origen SIEMPRE comparten una recta. Cómo calcular E ∩ F (juntar ecuaciones), E + F (juntar generadores) y por qué E ∪ F no es subespacio. Cuentas de cabeza. Guárdalo para la P1. 📌",
        hashtags="#algebralineal #grassmann #subespacios #matematicas #universidad #ingenieria #examen #estudiar #3blue1brown #matesfaciles #upc #fyp",
        comentario="📌 PREGUNTA TRAMPA: en ℝ⁴, F y G son dos planos (dim 2) por el origen. ¿Tienen que compartir una recta como el suelo y la puerta? SÍ o NO 👇 (pista: haz Grassmann con 4 en vez de 3)",
    ),
)

C = dict(
    nombre="Short C · Aplicación real / truco rápido",
    titulo="Por qué el trípode de tu móvil no se cae (y cuándo sí)",
    subtema="Tema 1: combinación lineal, ¿v ∈ ⟨S⟩?, independencia, base de ℝ³ y rango. Enlaza con Rouché-Frobenius del Tema 2 sin necesitarlo.",
    fuente="Modelo propio con números enteros comprobados (no sale de los apuntes): vértice P = (0,0,2), pies A = (2,0,0), B = (−1,2,0), C = (−1,−2,0), peso 12 (unidades arbitrarias; en el vídeo no se dan kN para no complicar). Todas las cuentas del vídeo se hacen de cabeza. Simplificación: patas articuladas en los extremos (solo transmiten fuerza a lo largo de su eje), como en una cercha.",
    metafora="«Cada pata empuja en su dirección»: las patas son tres vectores; aguantar el peso es escribir el peso como combinación lineal de ellos. Si los pies se alinean, las tres patas caen en una misma lámina y ya no pueden empujar fuera de ella: el peso no está en el subespacio generado y el trípode vuelca.",
    hooks=[
        ("Choque visual (cotidiano)", "El trípode con el móvil encima: un pie se desliza hasta ponerse en fila con los otros dos y todo vuelca: «El trípode de tu móvil… se CAE»."),
        ("Error de examen", "«Tres vectores distintos en ℝ³ no son siempre una base. Este trípode lo demuestra a lo bestia.»"),
        ("Curiosidad", "«¿Por qué todos los trípodes tienen los pies en triángulo y nunca en fila?»"),
    ],
    storyboard=[
        ("0–2,5 s", "Trípode (patas cian, magenta, verde) con un móvil encima; el pie A se alinea y todo vuelca", "phi 72°, theta −60°, órbita 15°", "Fondo oscuro, suelo con cuadrícula", "«El trípode de tu móvil… se CAE / y el álgebra lo sabía»", "Crujido + golpe al caer"),
        ("2,5–9 s", "Trípode reconstruido; flecha roja del peso (12) sobre el móvil", "Órbita 40°", "Rojo para el peso", "«3 patas = 3 vectores de ℝ³» + u₁, u₂, u₃", "Clic metálico al aparecer cada pata"),
        ("9–21 s", "Flechas de fuerza de cada pata en el nudo (2·uᵢ, escaladas)", "Sube a phi 60°, zoom suave", "Fuerzas del color de su pata", "a u₁ + b u₂ + c u₃ = (0,0,12); y: b = c, x: a = b, z: 6a = 12 → a = b = c = 2 + «Son BASE de ℝ³ → aguanta cualquier carga»", "Pop por fuerza, ding en la solución"),
        ("21–33 s", "Línea guía naranja en x = −1; el pie A se desliza hasta ella; aparece el plano naranja que contiene las tres patas", "De canto mirando a lo largo de la línea de pies (phi 90°, theta −90°): las patas son una lámina", "Naranja de aviso", "«Ahora alineo los pies…» + «Las 3 patas en un mismo PLANO»", "Arrastre de metal + tensión creciente"),
        ("33–45 s", "Cuentas de cabeza en pantalla; el trípode vuelca al final", "Fija en 3/4", "Amarillo para el «¡es la tercera!», rojo para el rango", "«Truco: ¿uno es mezcla de los otros?» + u₂+u₃ = (2,0,4), su mitad (1,0,2) = u₁′ + rango 2 ⇒ (0,0,12) ∉ ⟨…⟩ + «Sistema incompatible → ¡se cae!»", "Tic por paso, buzzer + caída"),
        ("45–50 s", "Trípode correcto de nuevo, girando", "Órbita rápida 40°", "Cian", "«Grúas, torres, cerchas: misma idea»", "Riser"),
        ("50–57 s", "Trípode girando", "Órbita lenta", "Tarjeta amarilla", "Tarjeta «PARA EL EXAMEN»", "Ding final"),
    ],
    latex=[
        ("Patas como vectores (del pie al vértice)", r"\vec u_1=P-A=(-2,0,2),\quad \vec u_2=P-B=(1,-2,2),\quad \vec u_3=P-C=(1,2,2)"),
        ("Equilibrio del nudo = combinación lineal", r"a\,\vec u_1+b\,\vec u_2+c\,\vec u_3=(0,0,12)"),
        ("Sistema", r"\begin{cases}-2a+b+c=0\\ -2b+2c=0\\ 2a+2b+2c=12\end{cases}\Rightarrow b=c,\ a=b,\ 6a=12\Rightarrow a=b=c=2"),
        ("Sistema resuelto de cabeza (como en el vídeo)", r"y:\ -2b+2c=0\Rightarrow b=c;\quad x:\ -2a+b+c=0\Rightarrow a=b;\quad z:\ 6a=12\Rightarrow a=2"),
        ("Fuerza real en cada pata (compresión, para quien lo quiera en el post)", r"N_i=\lambda_i\lVert\vec u_i\rVert:\quad N_1=2\sqrt8\approx5{,}66,\quad N_2=N_3=2\cdot3=6"),
        ("Base de ℝ³ (Gauss por filas)", r"\begin{pmatrix}-2&0&2\\1&-2&2\\1&2&2\end{pmatrix}\sim\begin{pmatrix}1&-2&2\\0&4&0\\0&-4&6\end{pmatrix}\sim\begin{pmatrix}1&-2&2\\0&4&0\\0&0&6\end{pmatrix}\Rightarrow \operatorname{rang}=3"),
        ("Pies alineados: A' = (−1,0,0)", r"\vec u_1{}'=P-A'=(1,0,2)=\tfrac12(\vec u_2+\vec u_3)"),
        ("Para el examen: lo mismo con filas + Gauss (no sale en el vídeo)", r"\begin{pmatrix}1&0&2\\1&-2&2\\1&2&2\end{pmatrix}\xrightarrow[f_3-f_1]{f_2-f_1}\begin{pmatrix}1&0&2\\0&-2&0\\0&2&0\end{pmatrix}\xrightarrow{f_3+f_2}\begin{pmatrix}1&0&2\\0&-2&0\\0&0&0\end{pmatrix}\Rightarrow\operatorname{rang}=2"),
        ("Plano que contiene las tres direcciones", r"\langle\vec u_1{}',\vec u_2,\vec u_3\rangle:\ 2x-z=0"),
        ("El peso no está en el subespacio", r"(0,0,12):\ 2\cdot0-12=-12\neq0\Rightarrow(0,0,12)\notin\langle\vec u_1{}',\vec u_2,\vec u_3\rangle\Rightarrow\text{sistema incompatible}"),
        ("Regla para el examen", r"\vec v\in\langle\vec u_1,\dots,\vec u_m\rangle\iff \exists\,\lambda_i:\ \textstyle\sum\lambda_i\vec u_i=\vec v\iff \operatorname{rang}(\vec u_1,\dots,\vec u_m)=\operatorname{rang}(\vec u_1,\dots,\vec u_m,\vec v)"),
    ],
    pub=dict(
        titulos=[
            "Por qué el trípode de tu móvil no se cae (y cuándo SÍ) 📱",
            "El álgebra lineal sabía que esto se iba a caer | Ingeniería",
            "Base de ℝ³ explicada con un trípode en 60 segundos",
        ],
        descripcion="Combinación lineal y base de ℝ³ con el trípode del móvil: si las patas son una base, cualquier carga se reparte; si los pies se ponen en fila, una pata es la media de las otras dos, el rango baja a 2 y el peso ya no es combinación lineal de las patas. Cuentas de cabeza. Modelo simplificado (patas articuladas). 📌",
        hashtags="#algebralineal #ingenieriacivil #estructuras #matematicas #universidad #ingenieria #examen #estudiar #3blue1brown #upc #fisica #fyp",
        comentario="📌 PREGUNTA TRAMPA: si los 3 pies NO están en fila pero el vértice está a la misma altura que el suelo (z = 0), ¿las patas siguen siendo base de ℝ³? SÍ o NO 👇",
    ),
)

DOCS = [A, B, C]
