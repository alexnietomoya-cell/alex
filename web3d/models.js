// Modelos procedurales reutilizables (sin descargas): taza de café, cruasán, dron, taxi, carrito...
import * as THREE from 'three';

const std = (color, o = {}) => new THREE.MeshStandardMaterial({ color, roughness: 0.45, metalness: 0.0, ...o });
const shadow = g => { g.traverse(m => { if (m.isMesh) { m.castShadow = true; m.receiveShadow = true; } }); return g; };

export function taza() {
  const g = new THREE.Group();
  const cer = new THREE.MeshPhysicalMaterial({ color: 0xf4f1ec, roughness: 0.18, clearcoat: 1, clearcoatRoughness: 0.08 });
  const prof = [[0, 0], [0.24, 0], [0.27, 0.03], [0.3, 0.12], [0.33, 0.36], [0.345, 0.5], [0.33, 0.5], [0.31, 0.38], [0.28, 0.14], [0.0, 0.1]]
    .map(([x, y]) => new THREE.Vector2(x, y));
  const cup = new THREE.Mesh(new THREE.LatheGeometry(prof, 64), cer); g.add(cup);
  const coffee = new THREE.Mesh(new THREE.CircleGeometry(0.315, 48), std(0x3b1f0e, { roughness: 0.15 }));
  coffee.rotation.x = -Math.PI / 2; coffee.position.y = 0.44; g.add(coffee);
  const crema = new THREE.Mesh(new THREE.RingGeometry(0.2, 0.3, 48), std(0x9a6a3c, { roughness: 0.3 }));
  crema.rotation.x = -Math.PI / 2; crema.position.y = 0.441; g.add(crema);
  const handle = new THREE.Mesh(new THREE.TorusGeometry(0.12, 0.035, 16, 40, Math.PI * 1.2), cer);
  handle.position.set(0.34, 0.27, 0); handle.rotation.z = -Math.PI * 0.6; g.add(handle);
  const plato = new THREE.Mesh(new THREE.LatheGeometry([[0, 0], [0.5, 0], [0.56, 0.05], [0.54, 0.06], [0.3, 0.03], [0, 0.03]].map(([x, y]) => new THREE.Vector2(x, y)), 64), cer);
  plato.position.y = -0.03; g.add(plato);
  return shadow(g);
}

export function cruasan() {
  const g = new THREE.Group();
  const mat = new THREE.MeshPhysicalMaterial({ color: 0xd9902f, roughness: 0.42, clearcoat: 0.6, clearcoatRoughness: 0.35, sheen: 0.5, sheenColor: new THREE.Color(0xffc56b) });
  const dark = new THREE.MeshPhysicalMaterial({ color: 0xa65a18, roughness: 0.5, clearcoat: 0.4 });
  const N = 7;
  for (let i = 0; i < N; i++) {
    const u = i / (N - 1) - 0.5;                     // -0.5..0.5 a lo largo del arco
    const ang = u * 2.3, R = 0.42;
    const s = 0.2 * (1 - 0.62 * Math.abs(u * 2) ** 1.4);
    const m = new THREE.Mesh(new THREE.SphereGeometry(1, 32, 20), i % 2 ? dark : mat);
    m.scale.set(s * 1.25, s * 0.95, s * 0.9);
    m.position.set(Math.sin(ang) * R, s * 0.8, -Math.cos(ang) * R + R * 0.7);
    m.rotation.y = -ang;
    g.add(m);
  }
  return shadow(g);
}

export function etiqueta(texto, { color = '#1b1033', bg = '#ffd400', w = 0.9 } = {}) {
  // cartelito de precio (plano con textura)
  const c = document.createElement('canvas'); c.width = 512; c.height = 256; const x = c.getContext('2d');
  const tex = new THREE.CanvasTexture(c); tex.colorSpace = THREE.SRGBColorSpace;
  let last = null;
  const draw = t => {
    if (t === last) return; last = t;
    x.clearRect(0, 0, 512, 256); x.fillStyle = bg; x.beginPath(); x.roundRect(8, 8, 496, 240, 60); x.fill();
    x.fillStyle = color; x.font = '900 150px Inter'; x.textAlign = 'center'; x.textBaseline = 'middle'; x.fillText(t, 256, 140); tex.needsUpdate = true;
  };
  draw(texto);
  const m = new THREE.Mesh(new THREE.PlaneGeometry(w, w / 2), new THREE.MeshBasicMaterial({ map: tex, transparent: true, side: THREE.DoubleSide, toneMapped: false }));
  m.renderOrder = 15;
  return { mesh: m, set: draw };
}

export function dron() {
  const g = new THREE.Group();
  const body = std(0x1f2433, { metalness: 0.4, roughness: 0.3 });
  const acc = std(0xff8a1f, { emissive: 0xff8a1f, emissiveIntensity: 0.25 });
  const core = new THREE.Mesh(new THREE.BoxGeometry(0.62, 0.18, 0.62, 4, 2, 4), body); g.add(core);
  const dome = new THREE.Mesh(new THREE.SphereGeometry(0.22, 32, 16, 0, Math.PI * 2, 0, Math.PI / 2), std(0x2a3550, { metalness: 0.6, roughness: 0.15 }));
  dome.position.y = 0.09; g.add(dome);
  const cam = new THREE.Mesh(new THREE.SphereGeometry(0.09, 24, 16), std(0x0a0a10, { roughness: 0.05, metalness: 0.8 }));
  cam.position.set(0, -0.1, 0.3); g.add(cam);
  const props = [];
  for (const [sx, sz] of [[1, 1], [1, -1], [-1, 1], [-1, -1]]) {
    const arm = new THREE.Mesh(new THREE.BoxGeometry(0.62, 0.06, 0.09), body);
    arm.position.set(sx * 0.42, 0.02, sz * 0.42); arm.rotation.y = sx * sz > 0 ? -Math.PI / 4 : Math.PI / 4; g.add(arm);
    const motor = new THREE.Mesh(new THREE.CylinderGeometry(0.08, 0.08, 0.12, 24), acc);
    motor.position.set(sx * 0.66, 0.06, sz * 0.66); g.add(motor);
    const p = new THREE.Group(); p.position.set(sx * 0.66, 0.14, sz * 0.66);
    const blade = new THREE.Mesh(new THREE.BoxGeometry(0.62, 0.012, 0.07), std(0xdfe6f2, { transparent: true, opacity: 0.85 }));
    const b2 = blade.clone(); b2.rotation.y = Math.PI / 2; p.add(blade, b2);
    const disc = new THREE.Mesh(new THREE.CircleGeometry(0.32, 40), new THREE.MeshBasicMaterial({ color: 0xffffff, transparent: true, opacity: 0.08, side: THREE.DoubleSide }));
    disc.rotation.x = -Math.PI / 2; p.add(disc);
    g.add(p); props.push(p);
  }
  shadow(g);
  g.userData.spin = t => props.forEach((p, i) => { p.rotation.y = t * 40 * (i % 2 ? 1 : -1); });
  return g;
}

export function taxi() {
  const g = new THREE.Group();
  const yel = new THREE.MeshPhysicalMaterial({ color: 0xffc400, roughness: 0.25, clearcoat: 1, clearcoatRoughness: 0.05 });
  const glass = new THREE.MeshPhysicalMaterial({ color: 0x1a2440, roughness: 0.05, metalness: 0.3 });
  const blk = std(0x111111, { roughness: 0.8 });
  const base = new THREE.Mesh(new THREE.BoxGeometry(2.0, 0.45, 0.95), yel); base.position.y = 0.42; g.add(base);
  const cab = new THREE.Mesh(new THREE.BoxGeometry(1.05, 0.42, 0.88), yel); cab.position.set(-0.1, 0.84, 0); g.add(cab);
  const win = new THREE.Mesh(new THREE.BoxGeometry(1.08, 0.3, 0.9), glass); win.position.set(-0.1, 0.86, 0); g.add(win);
  const sign = new THREE.Mesh(new THREE.BoxGeometry(0.4, 0.14, 0.2), std(0xffffff, { emissive: 0xffffff, emissiveIntensity: 0.6 })); sign.position.set(-0.1, 1.12, 0); g.add(sign);
  const chk = new THREE.Mesh(new THREE.BoxGeometry(2.01, 0.08, 0.96), std(0x111111)); chk.position.y = 0.5; g.add(chk);
  for (const [x, z] of [[0.62, 0.48], [0.62, -0.48], [-0.62, 0.48], [-0.62, -0.48]]) {
    const w = new THREE.Mesh(new THREE.CylinderGeometry(0.22, 0.22, 0.16, 28), blk); w.rotation.x = Math.PI / 2; w.position.set(x, 0.22, z); g.add(w);
    const hub = new THREE.Mesh(new THREE.CylinderGeometry(0.1, 0.1, 0.17, 20), std(0xcccccc, { metalness: 0.8, roughness: 0.2 })); hub.rotation.x = Math.PI / 2; hub.position.set(x, 0.22, z); g.add(hub);
  }
  for (const z of [0.3, -0.3]) {
    const l = new THREE.Mesh(new THREE.BoxGeometry(0.04, 0.1, 0.18), std(0xffffff, { emissive: 0xfff2c0, emissiveIntensity: 1.5 })); l.position.set(1.01, 0.48, z); g.add(l);
  }
  return shadow(g);
}

export function carrito() {
  const g = new THREE.Group();
  const met = std(0xc9d2e3, { metalness: 0.9, roughness: 0.25 });
  const red = std(0xff4d5e, { roughness: 0.4 });
  const bar = (a, b, r = 0.025, m = met) => {
    const d = new THREE.Vector3().subVectors(b, a); const c = new THREE.Mesh(new THREE.CylinderGeometry(r, r, d.length(), 10), m);
    c.position.copy(a).addScaledVector(d, 0.5); c.quaternion.setFromUnitVectors(new THREE.Vector3(0, 1, 0), d.normalize()); g.add(c);
  };
  const V = (x, y, z) => new THREE.Vector3(x, y, z);
  // cesta de alambre
  const x0 = -0.55, x1 = 0.55, z0 = -0.38, z1 = 0.38, y0 = 0.45, y1 = 1.0;
  for (let i = 0; i <= 8; i++) { const x = x0 + (x1 - x0) * i / 8; bar(V(x, y0, z0), V(x, y1, z0), 0.012); bar(V(x, y0, z1), V(x, y1, z1), 0.012); bar(V(x, y0, z0), V(x, y0, z1), 0.012); }
  for (let i = 0; i <= 5; i++) { const z = z0 + (z1 - z0) * i / 5; bar(V(x0, y0, z), V(x0, y1, z), 0.012); bar(V(x1, y0, z), V(x1, y1, z), 0.012); }
  for (const y of [y0, (y0 + y1) / 2, y1]) { bar(V(x0, y, z0), V(x1, y, z0), 0.018); bar(V(x0, y, z1), V(x1, y, z1), 0.018); bar(V(x0, y, z0), V(x0, y, z1), 0.018); bar(V(x1, y, z0), V(x1, y, z1), 0.018); }
  // asa
  bar(V(x0 - 0.25, 1.15, z0), V(x0 - 0.25, 1.15, z1), 0.035, red);
  bar(V(x0, y1, z0), V(x0 - 0.25, 1.15, z0), 0.02); bar(V(x0, y1, z1), V(x0 - 0.25, 1.15, z1), 0.02);
  // chasis y ruedas
  for (const z of [z0, z1]) { bar(V(x0, y0, z), V(x0 + 0.05, 0.1, z), 0.02); bar(V(x1, y0, z), V(x1 - 0.05, 0.1, z), 0.02); }
  for (const [x, z] of [[x0 + 0.05, z0], [x0 + 0.05, z1], [x1 - 0.05, z0], [x1 - 0.05, z1]]) {
    const w = new THREE.Mesh(new THREE.CylinderGeometry(0.08, 0.08, 0.05, 20), std(0x222222)); w.rotation.x = Math.PI / 2; w.position.set(x, 0.08, z); g.add(w);
  }
  return shadow(g);
}
