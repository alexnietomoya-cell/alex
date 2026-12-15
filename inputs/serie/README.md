# Sèrie «Álgebra Armada» · Àlgebra Lineal T1–T7 · índex de shorts

28 shorts de ~60 s, narració en castellà. Fonts: apunts del Drive (Q1 > Àlgebra Lineal), «Resum temes 1-4», fitxes d'artilleria T5–T7 i els E2 de 2025 i 2026.
Guions: `inputs/serie/tX_Y_nom.json` al repo (format de `src/shorts/schema.py`).

| # | Títol del short (castellà) | Idea central | Ganxo (primers 3 s) |
|---|---|---|---|
| **T1 · Espais vectorials** ||||
| 1.1 | Independencia lineal | combinació lineal, l.i. ⇔ només la solució trivial, 0⃗ ∈ S ⇒ dependent | «Uno de estos tres vectores es un impostor. Y te lo demuestro sin hacer ni una cuenta.» |
| 1.2 | ¿Qué es un espacio vectorial? | (E,+,·), 8 propietats; ℝⁿ, polinomis, matrius | «Los polinomios son flechas. Las matrices, también. Y tu examen lo sabe.» |
| 1.3 | Generadores, bases y dimensión | ⟨S⟩, base = generador + l.i., dim ℝⁿ = n, dim ℝₙ[x] = n+1 | «Con solo 3 ingredientes puedes cocinar los infinitos puntos del espacio.» |
| 1.4 | Rango y el truco de r y s | rang = màx. l.i.; exemple dels apunts r = 11, s = −4 | «Te dan dos letras misteriosas. Solo hay un valor que hace que todo encaje.» |
| 1.5 | Subespacios, suma, intersección y Grassmann | 0⃗ ∈ F i tanca; F∩G (equacions), F+G (generadors); dim(F+G)=dimF+dimG−dim(F∩G) | «Dos planos que pasan por el origen SIEMPRE comparten una recta. Siempre. Y hay una fórmula que lo grita.» |
| **T2 · Matrius i sistemes** ||||
| 2.1 | Producto de matrices | fila × columna, mides, AB ≠ BA | «A por B no es B por A. Y esa frase ha suspendido a más gente que el lunes.» |
| 2.2 | Gauss y rango de una matriu | operacions elementals, matriu esglaonada, rang = pivots | «Con solo 3 movimientos, cualquier matriz se rinde y se pone en escalera.» |
| 2.3 | Rouché-Frobenius | rang A vs rang (A\|b) vs n: SCD / SCI / SI | «Antes de resolver un sistema, puedes saber si tiene 0, 1 o infinitas soluciones. Sin resolverlo.» |
| 2.4 | Inversa por Gauss-Jordan | (A\|I) ~ (I\|A⁻¹); només si rang = n | «Hay matrices que tienen botón de deshacer. Y otras que no. Te enseño a encontrarlo.» |
| **T3 · Determinants** ||||
| 3.1 | El determinante es un área | det = factor d'àrea/volum; det = 0 ⇒ aixafa; det(AB)=detA·detB | «Si este número da cero, la matriz es un agujero negro: aplasta el espacio y no hay vuelta atrás.» |
| 3.2 | Calcular determinantes sin sufrir | Gauss: canvi files (−), multiplicar fila (×k), sumar (=); Laplace; triangular = producte diagonal | «Un determinante de 4×4 en 20 segundos. Sin trampas.» |
| 3.3 | Vandermonde y matrices por bloques | det V = ∏(aⱼ−aᵢ); det per blocs = detA·detB | «Esta matriz parece un monstruo. Su determinante se escribe en una línea.» |
| 3.4 | Cramer, inversa y rango por menores | xᵢ = det Aᵢ / det A; A⁻¹ = adj(A)ᵀ/detA; rang = ordre del menor no nul més gran | «Resolver un sistema con una sola división. Bueno… con varias. Pero sin Gauss.» |
| **T4 · Aplicacions lineals** ||||
| 4.1 | ¿Es lineal o te engaña? | f(0)=0, f(λu+v)=λf(u)+f(v); trampa: f(x)=x+1 NO és lineal | «Una recta que no es lineal. Sí, has leído bien.» |
| 4.2 | Núcleo, imagen y teorema de la dimensión | Ker, Im, dim Ker + dim Im = dim E; injectiva ⇔ Ker = {0⃗} | «Hay vectores que una aplicación hace desaparecer. Y contarlos te da puntos gratis.» |
| 4.3 | La matriz de una aplicación lineal | columnes = imatges dels vectors de la base | «Toda la aplicación cabe en una tabla. Solo tienes que saber qué hacer con las columnas.» |
| 4.4 | Cambio de base | [Id]_{V→U}; columnes = vectors vells en base nova; inversa per tornar | «El mismo vector, dos DNIs distintos. Y los dos son verdad.» |
| **T5 · Espai euclidià** ||||
| 5.1 | Formas bilineales y su matriz | g(x,y)=xᵀGy; gᵢⱼ = coef. de xᵢyⱼ; q(x): meitat als creuats; canvi de base PᵀGP | «Una máquina que se come dos vectores y escupe un número.» |
| 5.2 | ¿Es un producto escalar? | simètrica + definida positiva; reducció gaussiana fila+columna; classificació | «Tu profe se inventa un producto escalar raro. ¿Cómo sabes si es legal?» |
| 5.3 | Gram-Schmidt | u₂ = v₂ − ⟨v₂\|u₁⟩/⟨u₁\|u₁⟩·u₁; amb la G de l'enunciat | «Así se enderezan vectores torcidos. Y en los dos últimos E2 valía 3 puntos.» |
| 5.4 | Ortogonal de un subespacio y proyección | W⊥ imposant ⟨x\|wᵢ⟩=0; dimW+dimW⊥=n; Pr_W amb base ortogonal | «Cualquier vector se puede partir en dos trozos perpendiculares. Siempre. Y solo de una forma.» |
| **T6 · Reducció d'endomorfismes** ||||
| 6.1 | Valores y vectores propios | Av = λv; det(A−xI)=0; traça = Σλ, det = Πλ | «Hay vectores que una matriz no puede girar. Por mucho que lo intente, solo los estira.» |
| 6.2 | ¿Diagonaliza o no? | arrels al cos + dim Ker(A−λI) = m(λ); n valors diferents ⇒ diagonalitza | «Dos matrices casi idénticas. Una diagonaliza y la otra no. Mira por qué.» |
| 6.3 | Potencias con diagonalización | Aʳ = P Dʳ P⁻¹; exemple E2 2025: A⁴ | «¿A elevado a 100? Sin multiplicar 100 veces. Te lo hago en 3 pasos.» |
| 6.4 | Cayley-Hamilton | P_c(A)=0; A⁻¹ i Aⁿ sense diagonalitzar (E2 2026) | «Toda matriz cumple su propia ecuación. Es como si se supiera la respuesta del examen.» |
| **T7 · Operadors i teoremes espectrals** ||||
| 7.1 | Operador traspuesto y tipos | ᵗT; normal, simètric, antisimètric, ortogonal; en base ortonormal [ᵗT]=Aᵀ | «Un operador ortogonal NO tiene nada que ver con vectores ortogonales. Trampa clásica.» |
| 7.2 | Teorema espectral | simètric ⇔ base ortonormal de vectors propis; P⁻¹ = Pᵀ | «Las matrices simétricas tienen un superpoder: nunca te dan valores propios imaginarios.» |
| 7.3 | El problema de 4 puntos | justificar + vaps + veps + Gram-Schmidt dins de cada subespai + normalitzar (E2 2026) | «Este ejercicio ha caído en los dos últimos exámenes. Vale 4 puntos. Te lo resumo en 60 segundos.» |

**Què porta cada guió:** 6–7 escenes amb `texto_narracion` (150–167 paraules), `texto_pantalla` (al hook, 3–5 paraules), `palabras_clave`, `emocion`, `tarjeta` o `diagrama`, i `graficos`: 2–4 insercions curtes per escena de desenvolupament (fórmula, check, creu, text, matriu o vectors) que salten quan la veu diu `en_palabra`. Format acordat amb el fil del render.

**Fórmules verificades** amb càlcul numèric: r = 11 i s = −4 (T1), A·B ≠ B·A i la inversa 2×2 (T2), Vandermonde = 2 i el det per Gauss = 1 (T3), A⁴ = [29 26; 26 68] (T6, E2 2025), A⁻¹ = ½(−A²+2A+I) i A⁴ = 5A²−4I (T6, E2 2026), Gram-Schmidt, W⊥ i la projecció (T5, E2 2026), i valors propis i base ortonormal del problema III (T7, E2 2026).
