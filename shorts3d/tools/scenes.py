# -*- coding: utf-8 -*-
"""Datos de los 3 shorts del Tema 1: guion de voz (con tiempos), HUD y escena Three.js."""

# ---------------------------------------------------------------------------
# SHORT A
# ---------------------------------------------------------------------------
A = dict(
    slug="t1_short_a_generadores",
    title="Tema 1 · Short A · El dron con 3 botones que nunca despega",
    duration=57,
    voice=[
        (0.0, 2.5, "Un dron con tres botones… [PAUSA 0.3s] que NUNCA despega.",
         "[CÁMARA: plano 3/4, el dron se mueve por el suelo]"),
        (2.5, 7.0, "Cada botón es un vector: adelante, derecha y diagonal.",
         "[CÁMARA: órbita lenta 30°]"),
        (7.0, 14.0, "Con un solo botón, el dron va adelante o atrás… [PAUSA 0.4s] Solo recorre una recta.",
         "[CÁMARA: gira 25° a la derecha]"),
        (14.0, 23.0, "Con dos, adelante y derecha, llega a cualquier punto del suelo. [PAUSA 0.4s] Dos vectores independientes: un plano.",
         "[CÁMARA: fija, el dron barre el suelo]"),
        (23.0, 34.0, "¿Y la diagonal? Uno adelante, más uno a la derecha… [PAUSA 0.3s] es la diagonal. No aporta nada nuevo. [CÁMARA: a ras de suelo] Mira a ras de suelo: nada sube.",
         "[CÁMARA: baja a ras de suelo, phi 90°]"),
        (34.0, 42.0, "Son dependientes: rango dos. Ojo: ningún botón es múltiplo de otro… [PAUSA 0.3s] y aun así sobra uno.",
         "[CÁMARA: órbita inversa 60°]"),
        (42.0, 51.0, "Pon un botón de SUBIR. Ese sí sale del suelo: ahora llegas a todo el espacio. Tres independientes: una base de erre tres.",
         "[CÁMARA: órbita rápida, el dron sube]"),
        (51.0, 57.0, "Para el examen: cuenta el rango, no los vectores.",
         "[CÁMARA: órbita lenta, tarjeta fija]"),
    ],
    titles=[
        (0.0, 2.5, 'Un dron con 3 botones…<br><span style="color:#F472B6;font-size:1.2em">que NUNCA despega</span>', "#F8FAFC"),
        (2.5, 7.0, "Cada botón es un vector", "#F8FAFC"),
        (7.0, 14.0, "1 botón → una RECTA", "#22D3EE"),
        (14.0, 23.0, "2 botones → un PLANO (el suelo)", "#F472B6"),
        (23.0, 34.0, "¿Y la diagonal? = adelante + derecha", "#FACC15"),
        (34.0, 42.0, "DEPENDIENTES · rango 2", "#FB923C"),
        (42.0, 51.0, "Botón SUBIR → todo ℝ³", "#4ADE80"),
    ],
    formulas=[
        (3.2, 7.0, r"\color{#22D3EE}\vec u=(1,0,0)\quad\color{#F472B6}\vec v=(0,1,0)\quad\color{#FACC15}\vec w=(1,1,0)", "#F8FAFC"),
        (8.0, 14.0, r"\langle\vec u\rangle=\{\lambda\vec u:\lambda\in\mathbb R\}", "#22D3EE"),
        (19.5, 23.0, r"\langle\vec u,\vec v\rangle=\{\lambda\vec u+\mu\vec v\}", "#F472B6"),
        (26.0, 34.0, r"\begin{gathered}(1,0,0)+(0,1,0)=(1,1,0)\\ \vec w=\vec u+\vec v\end{gathered}", "#FACC15"),
        (34.4, 42.0, r"\langle\vec u,\vec v,\vec w\rangle=\text{suelo}:\ z=0", "#F8FAFC"),
        (42.8, 51.0, r"\begin{gathered}\vec e_3=(0,0,1)\notin\text{suelo}\\ \{\vec u,\vec v,\vec e_3\}\ \text{l.i.}\Rightarrow\text{base de }\mathbb R^3\end{gathered}", "#4ADE80"),
    ],
    notes=[
        (3.8, 7.0, "adelante · derecha · diagonal", "#94A3B8"),
        (29.5, 32.5, "A ras de suelo: nada sube", "#F8FAFC"),
        (36.0, 42.0, "Ninguno es múltiplo de otro… y sobra uno", "#94A3B8"),
    ],
    cards=[
        (51.0, 57.1, '<b class="t">PARA EL EXAMEN</b><span style="color:#22D3EE">1 vector l.i. → recta</span><br>'
                     '<span style="color:#F472B6">2 vectores l.i. → plano</span><br>'
                     '<span style="color:#4ADE80">3 vectores l.i. → todo ℝ³ (base)</span><br>'
                     '<b>dim ⟨S⟩ = rango S, no nº de vectores</b>'),
    ],
    scene=r"""
const K = 1.7;                                        // escala visual (1 unidad = 1,7)
const U = V(1, 0, 0), Vv = V(0, 1, 0), W = V(1, 1, 0), E3 = V(0, 0, 1), O = V(0, 0, 0);
const S = (v) => v.clone().multiplyScalar(K);
const aU = arrow(COL.cian), aV = arrow(COL.magenta), aW = arrow(COL.groc), aE = arrow(COL.verd);
const cU = arrow(COL.cian, 0.045), cV = arrow(COL.magenta, 0.045);
const line = bar(COL.cian, 0.03);
const floorP = planeAB(COL.lila, 0.3); floorP.userData.set(S(U), S(Vv), 2.6, 2.6, V(0, 0, 0.01));
const copies = [0.6, 1.2, 1.8, 2.4].map((k) => { const p = planeAB(COL.verd, 0.1); p.userData.set(S(U), S(Vv), 2.2, 2.2, V(0, 0, k * K)); return p; });
// Dron: cuerpo + brazos + 4 rotores que giran
const drone = new THREE.Group();
const body = new THREE.Mesh(new THREE.BoxGeometry(0.8, 0.8, 0.26), mat(COL.gris, 1, 0.15)); drone.add(body);
for (const ang of [Math.PI / 4, -Math.PI / 4]) { const arm = new THREE.Mesh(new THREE.BoxGeometry(1.9, 0.1, 0.06), mat(COL.gris, 1, 0.1)); arm.rotation.z = ang; drone.add(arm); }
const rotors = [];
for (const sx of [-1, 1]) for (const sy of [-1, 1]) {
  const r = new THREE.Mesh(new THREE.CylinderGeometry(0.38, 0.38, 0.03, 24), mat(COL.cian, 0.55, 0.6));
  r.rotation.x = Math.PI / 2; r.position.set(sx * 0.67, sy * 0.67, 0.12); drone.add(r); rotors.push(r);
}
const ledF = new THREE.Mesh(new THREE.SphereGeometry(0.07, 12, 12), mat(COL.verd, 1, 1)); ledF.position.set(0.42, 0, 0); drone.add(ledF);
scene.add(drone);
const PATH = [[0, 0, 0, 0], [0.5, 0, 0, 0], [1.0, 1.5, 0, 0], [1.5, 1.5, 1.5, 0], [2.2, -1, -1, 0], [3.2, 0, 0, 0],
  [8.8, 0, 0, 0], [9.8, 2.2, 0, 0], [11.4, -2.2, 0, 0], [12.2, 0, 0, 0], [14.8, 0, 0, 0], [16.0, 0, 2.4, 0],
  [17.6, 0, -2.4, 0], [19.0, 1.5, -1, 0], [20.2, -1.2, 1.6, 0], [21.0, 0, 0, 0], [23.8, 0, 0, 0], [24.8, 1, 0, 0],
  [25.8, 1, 1, 0], [42.6, 1, 1, 0], [43.8, 0, 0, 2.2], [45.8, 1.5, -1.2, 1.4], [99, 1.5, -1.2, 1.4]];
function dronePos(t) {
  let i = 0; while (i < PATH.length - 2 && t > PATH[i + 1][0]) i++;
  const a = PATH[i], b = PATH[i + 1], k = smooth((t - a[0]) / (b[0] - a[0]));
  return V(lerp(a[1], b[1], k), lerp(a[2], b[2], k), lerp(a[3], b[3], k));
}
const lU = label("u⃗", "#22D3EE"), lV = label("v⃗", "#F472B6"), lW = label("w⃗", "#FACC15"), lE = label("e⃗₃", "#4ADE80");
const cross = label("✕", "#FB923C"); cross.el.style.fontSize = "calc(var(--u) * 6)";

function update(t) {
  const p = dronePos(t);
  drone.position.copy(S(p).add(V(0, 0, 0.2)));
  rotors.forEach((r, i) => r.rotation.y = t * 40 * (i % 2 ? 1 : -1));
  const g = ramp(t, 3.4, 4.6);
  aU.userData.set(O, S(U), g);
  aV.userData.set(O, S(Vv), t < 14 ? g * (1 - ramp(t, 7.0, 7.5)) : ramp(t, 14, 14.8));
  aW.userData.set(O, S(W), t < 14 ? g * (1 - ramp(t, 7.0, 7.5)) : ramp(t, 23, 23.8) * (1 - ramp(t, 42, 42.6)));
  aE.userData.set(O, S(E3).multiplyScalar(1.4), ramp(t, 42.6, 43.6));
  cU.userData.set(O, S(U), ramp(t, 23.8, 24.8) * (1 - ramp(t, 33.1, 33.6)));
  cV.userData.set(S(U), S(Vv), ramp(t, 24.8, 25.8) * (1 - ramp(t, 33.1, 33.6)));
  const L = 2.8 * K * ramp(t, 7.6, 8.8);
  const sh = S(Vv).multiplyScalar(2.4 * (ramp(t, 14.8, 16.0) - 2 * ramp(t, 16.0, 17.6)));
  if (t > 7.6 && t < 19.0) line.userData.set(S(U).multiplyScalar(-L / K).add(sh), S(U).multiplyScalar(L / K).add(sh)); else line.visible = false;
  floorP.userData.opacity(ramp(t, 17.6, 19.0));
  copies.forEach((c, i) => c.userData.opacity(ramp(t, 44.6 + i * 0.5, 45.4 + i * 0.5)));
  lU.pos.copy(S(U).multiplyScalar(1.25).add(V(0, 0, 0.3))); lU.visible = t > 4;
  lV.pos.copy(S(Vv).multiplyScalar(1.25).add(V(0, 0, 0.3))); lV.visible = (t > 4 && t < 7) || t > 14.6;
  lW.pos.copy(S(W).multiplyScalar(1.2).add(V(0, 0, 0.4))); lW.visible = (t > 4 && t < 7) || (t > 23.6 && t < 42);
  lE.pos.copy(S(E3).multiplyScalar(1.6).add(V(-0.4, 0, 0))); lE.visible = t > 43.4;
  cross.pos.copy(lW.pos); cross.visible = t > 35 && t < 42;
}
const CAM = [
  { t: 0, phi: 64, theta: -50, r: 15 }, { t: 2.5, phi: 64, theta: -38, r: 15 },
  { t: 7, phi: 64, theta: -20, r: 15 }, { t: 12.8, phi: 66, theta: -20, r: 15 },
  { t: 14, phi: 66, theta: -25, r: 15 }, { t: 23, phi: 62, theta: -30, r: 15.5 },
  { t: 27.5, phi: 90, theta: -90, r: 14 }, { t: 31.5, phi: 90, theta: -90, r: 14 },
  { t: 33.1, phi: 64, theta: -40, r: 15 }, { t: 34, phi: 64, theta: -40, r: 15 },
  { t: 42, phi: 64, theta: -100, r: 15 }, { t: 46, phi: 60, theta: -70, r: 17 },
  { t: 51, phi: 60, theta: -40, r: 17 }, { t: 57, phi: 60, theta: -10, r: 17 },
];
""",
)

# ---------------------------------------------------------------------------
# SHORT B
# ---------------------------------------------------------------------------
B = dict(
    slug="t1_short_b_dos_planos",
    title="Tema 1 · Short B · La puerta que nunca toca el suelo en un solo punto",
    duration=57,
    voice=[
        (0.0, 2.5, "¿Una puerta que toque el suelo en un solo punto? [PAUSA 0.2s] Imposible.",
         "[CÁMARA: la puerta se abre 50° + órbita]"),
        (2.5, 9.0, "El suelo es un plano. La puerta, otro. Y los dos pasan por la bisagra: el origen.",
         "[CÁMARA: órbita 45°]"),
        (9.0, 18.0, "El error es pensar en 2D: dos rectas se cruzan en un punto. Pero abre la puerta como quieras… [CÁMARA: órbita mientras la puerta gira 360°] siempre toca el suelo en una línea.",
         "[CÁMARA: órbita 60° durante el giro]"),
        (18.0, 31.0, "¿Por qué? Grassmann. Suelo más puerta: dos más dos, menos lo que comparten. [PAUSA 0.3s] Pero en erre tres no cabe más de tres. [PAUSA 0.3s] Así que comparten, como mínimo, una recta.",
         "[CÁMARA: fija, la recta amarilla parpadea]"),
        (31.0, 41.0, "Calcularla es de cabeza: suelo, z igual a cero. Puerta, x igual a cero. Solo queda y libre: el eje y. [CÁMARA: se alinea con la recta] Mírala de punta: un punto.",
         "[CÁMARA: se alinea con el eje y]"),
        (41.0, 50.0, "Segunda trampa: la unión. Uno, cero, cero está en el suelo. Cero, cero, uno, en la puerta. Su suma… no está en ninguno. La unión NO es subespacio.",
         "[CÁMARA: órbita lenta 40°]"),
        (50.0, 57.0, "Para el examen: intersección, juntas ecuaciones. Suma, juntas generadores.",
         "[CÁMARA: órbita lenta, tarjeta fija]"),
    ],
    titles=[
        (0.0, 2.5, '¿Una puerta que toque el suelo<br><span style="color:#FACC15;font-size:1.2em">en UN solo punto?</span>', "#F8FAFC"),
        (2.5, 9.0, "El suelo y una puerta", "#F8FAFC"),
        (9.0, 12.5, "El error: pensar en 2D", "#F87171"),
        (12.5, 18.0, "Abro la puerta… y la recta SIGUE ahí", "#FACC15"),
        (18.0, 31.0, "La fórmula que lo grita", "#FACC15"),
        (31.0, 41.0, "E ∩ F: junta las ecuaciones", "#F8FAFC"),
        (41.0, 50.0, "Trampa 2: E ∪ F NO es subespacio", "#F87171"),
    ],
    formulas=[
        (3.0, 9.0, r"\begin{gathered}\color{#60A5FA}E:\ z=0\ \ (\text{suelo})\\ \color{#F472B6}F:\ x=0\ \ (\text{puerta})\end{gathered}", "#F8FAFC"),
        (18.4, 23.0, r"\dim(E+F)=\dim E+\dim F-\dim(E\cap F)", "#F8FAFC"),
        (23.0, 26.5, r"\begin{gathered}\dim(E+F)=\dim E+\dim F-\dim(E\cap F)\\ \dim(E+F)=2+2-\dim(E\cap F)\ \le\ 3\end{gathered}", "#F8FAFC"),
        (26.5, 31.0, r"\begin{gathered}\dim(E+F)=\dim E+\dim F-\dim(E\cap F)\\ \dim(E+F)=2+2-\dim(E\cap F)\ \le\ 3\\ \color{#FACC15}\dim(E\cap F)\ \ge\ 1\end{gathered}", "#F8FAFC"),
        (31.4, 41.0, r"\begin{cases}z=0\\ x=0\end{cases}\Rightarrow (0,y,0)=y\,(0,1,0)", "#F8FAFC"),
        (45.0, 50.0, r"(1,0,0)+(0,0,1)=(1,0,1)\notin E\cup F", "#F8FAFC"),
    ],
    notes=[
        (0.9, 2.5, '<span style="color:#F87171;font-size:1.9em">IMPOSIBLE en ℝ³</span>', "#F87171"),
        (35.5, 39.5, "Vista desde la recta: un punto", "#94A3B8"),
    ],
    cards=[
        (9.3, 12.5, '<svg viewBox="-2 -1.2 4 2.4" width="100%" style="max-height:22vh">'
                    '<line x1="-1.6" y1="0.8" x2="1.6" y2="-0.8" stroke="#22D3EE" stroke-width="0.08"/>'
                    '<line x1="-1.6" y1="-0.8" x2="1.6" y2="0.8" stroke="#F472B6" stroke-width="0.08"/>'
                    '<circle cx="0" cy="0" r="0.1" fill="#FACC15"/></svg>ℝ²: 2 rectas → solo {0}'),
        (50.0, 57.1, '<b class="t">PARA EL EXAMEN</b>2 planos de ℝ³ por 0 → comparten recta<br>'
                     '<span style="color:#FACC15">dim(E+F) = dim E + dim F − dim(E∩F)</span><br>'
                     '<span style="color:#22D3EE">E ∩ F: juntar ecuaciones</span><br>'
                     '<span style="color:#F472B6">E + F: juntar generadores</span><br>'
                     '<b style="color:#F87171">E ∪ F: NO es subespacio</b>'),
    ],
    scene=r"""
const K = 1.8;                                       // escala visual
const NE = V(0, 0, 1), NF = V(1, 0, 0), D = V(0, 1, 0), O = V(0, 0, 0), Z = V(0, 0, 1);
const pE = planeN(COL.blau, 0.34); pE.userData.setN(NE, 3.2); pE.userData.opacity(1);
const pF = planeN(COL.magenta, 0.4);
// pomo y bisagra para que la puerta se lea como puerta
const hinge = bar(COL.blanc, 0.06); hinge.userData.set(V(0, 0, -0.2), V(0, 0, 3.4));
const knob = new THREE.Mesh(new THREE.SphereGeometry(0.16, 16, 16), mat(COL.groc, 1, 0.6)); scene.add(knob);
const line = bar(COL.groc, 0.06);
const aD = arrow(COL.groc, 0.07);
const aU = arrow(COL.blau), aF = arrow(COL.magenta), aF2 = arrow(COL.magenta), aS = arrow(COL.vermell);
const lD = label("eje y", "#FACC15"), lS = label("(1,0,1)", "#F87171");
const lU = label("(1,0,0)", "#60A5FA"), lF = label("(0,0,1)", "#F472B6");
axesGroup.visible = true; grid.visible = false;

function alphaAt(t) {
  if (t < 2.5) return 0.9 * ramp(t, 0, 1.4);
  if (t < 13) return 0.9 * (1 - ramp(t, 2.5, 3.5));
  return 2 * Math.PI * ramp(t, 13, 17.5);
}
function update(t) {
  const a = alphaAt(t);
  const nf = NF.clone().applyAxisAngle(Z, a);
  pF.userData.setN(nf, 3.2); pF.userData.opacity(1);
  const inPlane = V(0, 1, 0).applyAxisAngle(Z, a);               // dirección de la puerta dentro de F
  knob.position.copy(inPlane.clone().multiplyScalar(2.2).add(V(0, 0, 1.6)));
  const d = NE.clone().cross(nf).normalize();
  const pulse = 1 + 0.9 * Math.sin(Math.PI * clamp01((t - 28.6) / 1.0));
  const L = 4.4 * ramp(t, 1.6, 2.4);
  line.scale.x = line.scale.z = pulse;
  line.userData.set(d.clone().multiplyScalar(-L), d.clone().multiplyScalar(L));
  if (L < 0.02) line.visible = false;
  aD.userData.set(O, S(D).multiplyScalar(1.6), ramp(t, 32.6, 33.6) * (1 - ramp(t, 41, 41.5)));
  lD.pos.copy(S(D).multiplyScalar(1.8).add(V(0, 0, 0.45))); lD.visible = t > 33.4 && t < 41;
  const u = V(1, 0, 0), f = V(0, 0, 1);
  aU.userData.set(O, S(u), ramp(t, 41.5, 42.5));
  aF.userData.set(O, S(f), ramp(t, 41.5, 42.5));
  aF2.userData.set(S(u), S(f), ramp(t, 42.5, 43.4));
  aS.userData.set(O, S(u.clone().add(f)), ramp(t, 43.4, 44.3));
  lU.pos.copy(S(u).multiplyScalar(1.3).add(V(0, 0, -0.3))); lU.visible = t > 42 && t < 50;
  lF.pos.copy(S(f).multiplyScalar(1.3).add(V(-0.5, 0, 0))); lF.visible = t > 42 && t < 50;
  lS.pos.copy(S(V(1, 0, 1)).multiplyScalar(1.2)); lS.visible = t > 44 && t < 50;
}
function S(v) { return v.clone().multiplyScalar(K); }
const CAM = [
  { t: 0, phi: 68, theta: -40, r: 17 }, { t: 2.5, phi: 68, theta: -20, r: 16 },
  { t: 3.5, phi: 68, theta: -20, r: 16 }, { t: 9, phi: 66, theta: 25, r: 16 },
  { t: 12.5, phi: 66, theta: 25, r: 16 }, { t: 18, phi: 64, theta: 85, r: 16 },
  { t: 31, phi: 64, theta: 60, r: 16 }, { t: 34, phi: 90, theta: 90, r: 15 },
  { t: 39.5, phi: 90, theta: 90, r: 15 }, { t: 41, phi: 66, theta: -40, r: 16 },
  { t: 50, phi: 66, theta: 0, r: 16 }, { t: 57, phi: 64, theta: 35, r: 17 },
];
""",
)

# ---------------------------------------------------------------------------
# SHORT C
# ---------------------------------------------------------------------------
C = dict(
    slug="t1_short_c_tripode",
    title="Tema 1 · Short C · Por qué el trípode de tu móvil no se cae (y cuándo sí)",
    duration=57,
    voice=[
        (0.0, 2.5, "El trípode de tu móvil… se va a caer. [PAUSA 0.2s] Y el álgebra lo sabía.",
         "[CÁMARA: plano medio, el trípode vuelca]"),
        (2.5, 9.0, "Cada pata es un vector de erre tres. Arriba, el peso: doce.",
         "[CÁMARA: órbita 40° alrededor del trípode]"),
        (9.0, 21.0, "Para aguantar, las patas compensan el peso. [PAUSA 0.3s] En y: b igual a c. En x: a igual a b. Y en z: seis a igual a doce. [PAUSA 0.3s] Valen dos. Son una base: aguantan cualquier carga.",
         "[CÁMARA: sube a phi 60°, zoom suave]"),
        (21.0, 33.0, "Ahora pon los tres pies en fila. [PAUSA 0.4s] Las tres patas quedan en el mismo plano. [CÁMARA: se pone de canto] De canto, son una lámina.",
         "[CÁMARA: de canto, mirando a lo largo de la fila de pies]"),
        (33.0, 45.0, "Truco de cabeza: suma las dos patas de los lados: dos, cero, cuatro. La mitad: uno, cero, dos… ¡es la tercera! Rango dos: el peso no cabe. Sistema incompatible… y se cae.",
         "[CÁMARA: fija, el trípode vuelca]"),
        (45.0, 57.0, "Grúas, torres, estructuras de barras: la misma idea. Para el examen: ¿un vector está en el generado? Mira si el sistema tiene solución.",
         "[CÁMARA: órbita 70°, tarjeta fija]"),
    ],
    titles=[
        (0.0, 2.5, '<span style="color:#F87171">El trípode de tu móvil… se CAE</span><br><span style="font-size:.8em">y el álgebra lo sabía</span>', "#F87171"),
        (2.5, 9.0, "3 patas = 3 vectores de ℝ³", "#F8FAFC"),
        (9.0, 21.0, "Equilibrio = combinación lineal", "#FACC15"),
        (21.0, 27.0, "Ahora alineo los pies…", "#FB923C"),
        (27.0, 33.0, "Las 3 patas en un mismo PLANO", "#FB923C"),
        (33.0, 45.0, "Truco: ¿uno es mezcla de los otros?", "#FACC15"),
        (45.0, 50.0, "Grúas, torres, cerchas: misma idea", "#22D3EE"),
    ],
    formulas=[
        (3.4, 9.0, r"\color{#22D3EE}\vec u_1=(-2,0,2)\ \ \color{#F472B6}\vec u_2=(1,-2,2)\ \ \color{#4ADE80}\vec u_3=(1,2,2)", "#F8FAFC"),
        (9.4, 13.0, r"a\,\vec u_1+b\,\vec u_2+c\,\vec u_3=(0,0,12)", "#F8FAFC"),
        (13.0, 15.6, r"\begin{gathered}a\,\vec u_1+b\,\vec u_2+c\,\vec u_3=(0,0,12)\\ y:\ b=c\qquad x:\ a=b\qquad z:\ 6a=12\end{gathered}", "#F8FAFC"),
        (15.6, 21.0, r"\begin{gathered}a\,\vec u_1+b\,\vec u_2+c\,\vec u_3=(0,0,12)\\ y:\ b=c\qquad x:\ a=b\qquad z:\ 6a=12\\ \color{#FACC15}a=b=c=2\end{gathered}", "#F8FAFC"),
        (33.4, 35.4, r"\vec u_1{}'=(1,0,2)\quad \vec u_2=(1,-2,2)\quad \vec u_3=(1,2,2)", "#F8FAFC"),
        (35.4, 37.5, r"\begin{gathered}\vec u_1{}'=(1,0,2)\quad \vec u_2=(1,-2,2)\quad \vec u_3=(1,2,2)\\ \vec u_2+\vec u_3=(2,0,4)\end{gathered}", "#F8FAFC"),
        (37.5, 39.5, r"\begin{gathered}\vec u_2+\vec u_3=(2,0,4)\\ \color{#FACC15}\tfrac12(2,0,4)=(1,0,2)=\vec u_1{}'\end{gathered}", "#F8FAFC"),
        (39.5, 45.0, r"\begin{gathered}\color{#FACC15}\tfrac12(\vec u_2+\vec u_3)=\vec u_1{}'\\ \color{#F87171}\text{rango}=2\Rightarrow(0,0,12)\notin\langle\vec u_1{}',\vec u_2,\vec u_3\rangle\end{gathered}", "#F8FAFC"),
    ],
    notes=[
        (17.5, 21.0, '<span style="color:#4ADE80">Son BASE de ℝ³ → aguanta cualquier carga</span>', "#4ADE80"),
        (41.0, 45.0, '<span style="color:#F87171;font-size:1.3em">Sistema incompatible → ¡se cae!</span>', "#F87171"),
    ],
    cards=[
        (50.0, 57.1, '<b class="t">PARA EL EXAMEN</b>¿v ∈ ⟨u₁,u₂,u₃⟩? = ¿tiene solución el sistema?<br>'
                     '<span style="color:#22D3EE">Busca si uno es suma/media de otros</span><br>'
                     '<span style="color:#22D3EE">(en el examen: filas + Gauss)</span><br>'
                     '<b style="color:#4ADE80">3 vectores l.i. en ℝ³ = base</b>'),
    ],
    scene=r"""
const SC = 1.6;                                    // escala visual
const P = V(0, 0, 2), FEET = [V(2, 0, 0), V(-1, 2, 0), V(-1, -2, 0)], A_LINE = V(-1, 0, 0);
const legs = [bar(COL.cian, 0.09), bar(COL.magenta, 0.09), bar(COL.verd, 0.09)];
const knot = new THREE.Group(); scene.add(knot);
knot.add(new THREE.Mesh(new THREE.SphereGeometry(0.2, 24, 24), mat(COL.blanc)));
const phone = new THREE.Mesh(new THREE.BoxGeometry(0.16, 0.95, 1.75), mat(0x334155, 1, 0.15)); phone.position.set(0, 0, 1.05); knot.add(phone);
const screen = new THREE.Mesh(new THREE.BoxGeometry(0.03, 0.82, 1.58), mat(COL.cian, 1, 0.7)); screen.position.set(-0.09, 0, 1.05); knot.add(screen);
const screen2 = screen.clone(); screen2.position.x = 0.09; knot.add(screen2);
const footBalls = [0, 1, 2].map((i) => { const m = new THREE.Mesh(new THREE.SphereGeometry(0.13, 16, 16), mat([COL.cian, COL.magenta, COL.verd][i])); scene.add(m); return m; });
const weight = arrow(COL.vermell, 0.08);
const forces = [arrow(COL.cian, 0.05), arrow(COL.magenta, 0.05), arrow(COL.verd, 0.05)];
const legPlane = planeAB(COL.taronja, 0.3);
legPlane.userData.set(V(0, 1, 0).multiplyScalar(SC), V(1, 0, 2).normalize().multiplyScalar(SC), 2.6, 1.118, V(-0.5, 0, 1).multiplyScalar(SC));
const guide = bar(COL.taronja, 0.02, 0.8);
const lW = label("peso: 12", "#F87171");
axesGroup.visible = false;
const S = (v) => v.clone().multiplyScalar(SC);
const AXIS_DIR = V(0, 1, 0);

function fallAngle(t) {   // vuelco (rad) alrededor de la recta x=-1, z=0
  const rush = (x) => x * x;
  if (t < 2.5) return (Math.PI / 3) * rush(clamp01((t - 1.0) / 1.3));
  if (t >= 43 && t < 45.4) return (Math.PI / 3) * rush(clamp01((t - 43) / 1.6));
  return 0;
}
function update(t) {
  let k;                                   // 0: pie A normal, 1: pie A alineado
  if (t < 2.5) k = ramp(t, 0, 1.0);
  else if (t < 23) k = 0;
  else if (t < 45.4) k = ramp(t, 23.6, 25.6);
  else k = 0;
  const footA = FEET[0].clone().lerp(A_LINE, k);
  const feet = [footA, FEET[1], FEET[2]];
  const ang = fallAngle(t);
  const pivot = V(-1, 0, 0);
  const apex = P.clone().sub(pivot).applyAxisAngle(AXIS_DIR, ang).add(pivot);
  const show = !(t >= 2.5 && t < 2.8) && !(t >= 45.4 && t < 45.8);
  legs.forEach((l, i) => { l.userData.set(S(feet[i]), S(apex)); l.visible = show; footBalls[i].position.copy(S(feet[i])); });
  knot.position.copy(S(apex)); knot.visible = show;
  const wOn = t > 6.2 && t < 45.4 ? ramp(t, 6.2, 7.0) : 0;
  weight.userData.set(S(apex).add(V(0, 0, 3.0)), V(0, 0, -1.0), wOn);
  lW.pos.copy(S(apex).add(V(0, 1.4, 2.6))); lW.visible = wOn > 0.5;
  forces.forEach((f, i) => f.userData.set(S(P), S(P.clone().sub(FEET[i]).multiplyScalar(0.7)), ramp(t, 15.4 + i * 0.5, 16.0 + i * 0.5) * (1 - ramp(t, 21, 21.5))));
  guide.userData.set(S(V(-1, -2.8, 0.02)), S(V(-1, 2.8, 0.02))); guide.visible = t > 22.6 && t < 45.4;
  legPlane.userData.opacity(ramp(t, 25.8, 27.0) * (1 - ramp(t, 45, 45.4)));
}
const CAM = [
  { t: 0, phi: 72, theta: -60, r: 21.8, tz: 3.5 }, { t: 2.5, phi: 72, theta: -45, r: 21.8, tz: 3.5 },
  { t: 9, phi: 70, theta: 0, r: 21.8, tz: 3.5 }, { t: 12, phi: 66, theta: 5, r: 21.2, tz: 3.6 },
  { t: 19, phi: 60, theta: 20, r: 19.7, tz: 3.7 }, { t: 21, phi: 62, theta: 10, r: 20.4, tz: 3.6 },
  { t: 26, phi: 70, theta: -40, r: 21.8, tz: 3.5 }, { t: 28, phi: 90, theta: -90, r: 21.8, tz: 3.5 },
  { t: 31, phi: 90, theta: -90, r: 21.8, tz: 3.5 }, { t: 32.6, phi: 70, theta: -55, r: 21.8, tz: 3.5 },
  { t: 45, phi: 70, theta: -55, r: 21.8, tz: 3.5 }, { t: 57, phi: 66, theta: 15, r: 21.8, tz: 3.5 },
];
""",
)

SHORTS = [A, B, C]
