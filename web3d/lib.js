// Utilidades comunes de las escenas Three.js de los shorts (1080x1920, y arriba).
import * as THREE from 'three';
import { RoomEnvironment } from 'three/addons/environments/RoomEnvironment.js';
import { EffectComposer } from 'three/addons/postprocessing/EffectComposer.js';
import { RenderPass } from 'three/addons/postprocessing/RenderPass.js';
import { UnrealBloomPass } from 'three/addons/postprocessing/UnrealBloomPass.js';
import { OutputPass } from 'three/addons/postprocessing/OutputPass.js';

export const W = 1080, H = 1920;
export const COL = { amarillo: 0xffd400, verde: 0x39ff6a, azul: 0x4fb4ff, rojo: 0xff4d5e, blanco: 0xffffff, morado: 0xb26bff, naranja: 0xff8a1f };

export const clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
export const easeInOut = x => { x = clamp(x); return x < 0.5 ? 4 * x * x * x : 1 - Math.pow(-2 * x + 2, 3) / 2; };
export const easeOut = x => 1 - Math.pow(1 - clamp(x), 3);
export const easeOutBack = x => { x = clamp(x); const c1 = 1.70158, c3 = c1 + 1; return 1 + c3 * Math.pow(x - 1, 3) + c1 * Math.pow(x - 1, 2); };
export const seg = (t, a, b) => clamp((t - a) / (b - a));
export const lerp = (a, b, x) => a + (b - a) * x;

export function setup({ bloom = 0.55, fov = 32, bg = [0x0a0c22, 0x2a0f4a] } = {}) {
  const renderer = new THREE.WebGLRenderer({ antialias: true, preserveDrawingBuffer: true });
  renderer.setPixelRatio(1);
  renderer.setSize(W, H);
  renderer.shadowMap.enabled = true;
  renderer.shadowMap.type = THREE.PCFSoftShadowMap;
  renderer.toneMapping = THREE.ACESFilmicToneMapping;
  renderer.toneMappingExposure = 0.9;
  document.getElementById('stage').appendChild(renderer.domElement);
  const scene = new THREE.Scene();
  // fondo degradado (canvas) + niebla del mismo tono para fundir el suelo con el horizonte
  const c = document.createElement('canvas'); c.width = 4; c.height = 256;
  const g = c.getContext('2d'); const gr = g.createLinearGradient(0, 0, 0, 256);
  gr.addColorStop(0, '#' + bg[0].toString(16).padStart(6, '0')); gr.addColorStop(1, '#' + bg[1].toString(16).padStart(6, '0'));
  g.fillStyle = gr; g.fillRect(0, 0, 4, 256);
  const tex = new THREE.CanvasTexture(c); tex.colorSpace = THREE.SRGBColorSpace;
  scene.background = tex;
  scene.fog = new THREE.Fog(bg[1], 12, 30);
  const pm = new THREE.PMREMGenerator(renderer);
  scene.environment = pm.fromScene(new RoomEnvironment(), 0.04).texture;
  scene.environmentIntensity = 0.22;
  const camera = new THREE.PerspectiveCamera(fov, W / H, 0.1, 100);

  const key = new THREE.DirectionalLight(0xfff3e6, 2.6);
  key.position.set(4, 9, 5); key.castShadow = true;
  key.shadow.mapSize.set(2048, 2048); key.shadow.radius = 6; key.shadow.bias = -0.0004;
  Object.assign(key.shadow.camera, { left: -6, right: 6, top: 6, bottom: -6, near: 1, far: 30 });
  scene.add(key);
  const rim = new THREE.DirectionalLight(0xb26bff, 1.4); rim.position.set(-6, 4, -6); scene.add(rim);
  scene.add(new THREE.HemisphereLight(0x8fa8ff, 0x1a0b2a, 0.5));

  const composer = new EffectComposer(renderer);
  composer.addPass(new RenderPass(scene, camera));
  if (bloom > 0) composer.addPass(new UnrealBloomPass(new THREE.Vector2(W / 2, H / 2), bloom, 0.4, 0.85));
  composer.addPass(new OutputPass());
  return { renderer, scene, camera, composer, key };
}

export function floor(scene, { size = 40, color = 0x14122e, grid = 0x6b5cff } = {}) {
  const m = new THREE.Mesh(new THREE.PlaneGeometry(size, size),
    new THREE.MeshStandardMaterial({ color, roughness: 0.85, metalness: 0.0 }));
  m.rotation.x = -Math.PI / 2; m.receiveShadow = true; scene.add(m);
  const gh = new THREE.GridHelper(size, size, grid, grid);
  gh.material.transparent = true; gh.material.opacity = 0.32; gh.position.y = 0.002; scene.add(gh);
  return m;
}

// Flecha con volumen: tallo + punta; set(from, to) la recoloca. Brilla (emissive) para el bloom.
export function arrow(scene, color, { r = 0.055, glow = 0.55 } = {}) {
  const mat = new THREE.MeshStandardMaterial({ color, emissive: color, emissiveIntensity: glow, roughness: 0.3, metalness: 0.1 });
  const g = new THREE.Group();
  const shaft = new THREE.Mesh(new THREE.CylinderGeometry(1, 1, 1, 32), mat);
  const head = new THREE.Mesh(new THREE.ConeGeometry(1, 1, 40), mat);
  shaft.castShadow = head.castShadow = true;
  g.add(shaft, head); scene.add(g);
  const up = new THREE.Vector3(0, 1, 0), q = new THREE.Quaternion();
  return {
    group: g, mat,
    set(from, to, scale = 1) {
      const d = new THREE.Vector3().subVectors(to, from); const L = d.length();
      g.visible = L > 1e-3;
      if (!g.visible) return;
      const hl = Math.min(L * 0.4, r * 4.2 * scale), rr = r * scale;
      g.position.copy(from);
      q.setFromUnitVectors(up, d.clone().normalize()); g.quaternion.copy(q);
      shaft.scale.set(rr, Math.max(1e-3, L - hl), rr); shaft.position.y = (L - hl) / 2;
      head.scale.set(rr * 2.5, hl, rr * 2.5); head.position.y = L - hl / 2;
    },
  };
}

// Tubo grueso entre dos puntos (aristas que se ven a 1080p)
export function tube(scene, color, r = 0.02, opts = {}) {
  const mat = new THREE.MeshStandardMaterial({ color, emissive: color, emissiveIntensity: opts.glow ?? 0.8, roughness: 0.4, transparent: opts.opacity != null, opacity: opts.opacity ?? 1 });
  const m = new THREE.Mesh(new THREE.CylinderGeometry(r, r, 1, 12), mat);
  scene.add(m);
  const up = new THREE.Vector3(0, 1, 0);
  return {
    mesh: m, mat,
    set(a, b) {
      const d = new THREE.Vector3().subVectors(b, a); const L = d.length();
      m.visible = L > 1e-4; if (!m.visible) return;
      m.position.copy(a).addScaledVector(d, 0.5);
      m.quaternion.setFromUnitVectors(up, d.normalize());
      m.scale.set(1, L, 1);
    },
  };
}

export function orbit(camera, target, { radius, az, el }) {
  camera.position.set(target.x + radius * Math.cos(el) * Math.sin(az), target.y + radius * Math.sin(el), target.z + radius * Math.cos(el) * Math.cos(az));
  camera.lookAt(target);
}

// Etiqueta de texto en 3D (sprite siempre de cara a cámara). size = altura en unidades del mundo.
// Lienzo de tamaño fijo (WebGL2 no deja cambiar el tamaño de una textura ya subida); solo se redibuja si cambia.
export function label(scene, text, { color = '#ffffff', size = 0.35, bg = null, weight = 900 } = {}) {
  const CW = 1536, CH = 192;
  const c = document.createElement('canvas'); c.width = CW; c.height = CH; const g = c.getContext('2d');
  const tex = new THREE.CanvasTexture(c); tex.colorSpace = THREE.SRGBColorSpace; tex.anisotropy = 4;
  const mat = new THREE.SpriteMaterial({ map: tex, transparent: true, depthWrite: false, fog: false });
  const sp = new THREE.Sprite(mat); sp.renderOrder = 20; scene.add(sp);
  sp.scale.set(size * CW / CH, size, 1);
  let last = null;
  const draw = (txt, col = color) => {
    if (last === txt + '|' + col) return; last = txt + '|' + col;
    g.clearRect(0, 0, CW, CH);
    g.font = `${weight} 128px Inter`; g.textAlign = 'center'; g.textBaseline = 'middle';
    const wpx = Math.min(CW - 8, g.measureText(txt).width + 70);
    if (bg) { g.fillStyle = bg; g.beginPath(); g.roundRect((CW - wpx) / 2, 4, wpx, CH - 8, 40); g.fill(); }
    g.lineWidth = 14; g.strokeStyle = 'rgba(0,0,0,.55)'; g.strokeText(txt, CW / 2, CH / 2 + 6);
    g.fillStyle = col; g.fillText(txt, CW / 2, CH / 2 + 6);
    tex.needsUpdate = true;
  };
  draw(text);
  return { sprite: sp, mat, set: draw };
}

// Cámara por claves: keys[0] = estado inicial; cada clave siguiente {t, dur, tgt, r, az, el} es un movimiento
// que empieza en t y dura dur (suave). Campos omitidos se mantienen. Devuelve el estado (para derivas extra).
export function camState(t, keys, ease = x => (x < 0.5 ? 4 * x * x * x : 1 - Math.pow(-2 * x + 2, 3) / 2)) {
  let s = { tgt: [...keys[0].tgt], r: keys[0].r, az: keys[0].az, el: keys[0].el };
  for (let i = 1; i < keys.length; i++) {
    const k = keys[i]; if (t < k.t) break;
    const x = ease(Math.min(1, (t - k.t) / (k.dur || 1)));
    const L = (a, b) => (b === undefined ? a : a + (b - a) * x);
    s = { tgt: s.tgt.map((v, j) => L(v, k.tgt ? k.tgt[j] : undefined)), r: L(s.r, k.r), az: L(s.az, k.az), el: L(s.el, k.el) };
  }
  return s;
}
export function camKeys(camera, t, keys, drift = { az: 0, el: 0, r: 0 }) {
  const s = camState(t, keys);
  const tgt = new THREE.Vector3(...s.tgt);
  orbit(camera, tgt, { radius: s.r + (drift.r || 0), az: s.az + (drift.az || 0), el: s.el + (drift.el || 0) });
  return s;
}
