// Capa común de los shorts v3 con voz: pregunta fija arriba, subtítulos 2-3 palabras sincronizados,
// tarjetas de cuentas, castor (solo gancho / "ojo" / final), cuenta atrás y registro de SFX para el montaje.
// La página llama: const V = await initVoz({ pregunta, castor, cards, ... }); y en renderAt(t): V.update(t).
import { clamp, seg, easeOut, easeOutBack } from '/web3d/lib.js';

const CSS = `
@font-face { font-family: Inter; src: url('/assets/fonts/Inter-Black.otf'); font-weight: 900; }
html, body { margin: 0; width: 1080px; height: 1920px; overflow: hidden; background: #0a0c22; font-family: Inter, sans-serif; }
#stage { position: absolute; inset: 0; }
.ov { position: absolute; color: #fff; font-weight: 900; text-shadow: 0 6px 0 rgba(0,0,0,.55), 0 0 30px rgba(0,0,0,.65); }
#q { top: 120px; left: 60px; right: 130px; text-align: center; font-size: 82px; line-height: 1.02; letter-spacing: -1px; }
#q em { font-style: normal; color: #ffd400; }
#subs { top: 1290px; left: 60px; right: 130px; text-align: center; font-size: 100px; line-height: 1.02; letter-spacing: -1px; text-transform: uppercase; }
#subs .on { color: #ffd400; }
#subs.side { left: 430px; text-align: left; font-size: 88px; }
.card { position: absolute; left: 50%; top: 400px; transform-origin: 50% 0; padding: 26px 40px; border-radius: 34px;
  background: rgba(14, 12, 40, .62); border: 3px solid rgba(255,255,255,.16); backdrop-filter: blur(6px);
  box-shadow: 0 20px 60px rgba(0,0,0,.45); color: #fff; font-weight: 900; font-size: 72px; white-space: nowrap; text-align: center;
  text-shadow: 0 4px 0 rgba(0,0,0,.4); }
.card .s { font-size: 46px; opacity: .85; display: block; margin-bottom: 6px; }
.yel { color: #ffd400; } .red { color: #ff4d5e; } .blu { color: #4fb4ff; } .grn { color: #39ff6a; } .dim { opacity: .35; }
.m { display: inline-flex; align-items: stretch; vertical-align: middle; margin: 0 10px; }
.m table { border-collapse: collapse; } .m td { padding: 2px 22px; text-align: center; min-width: 54px; }
.m .br { width: 16px; border: 7px solid #fff; } .m .l { border-right: 0; border-radius: 10px 0 0 10px; } .m .r { border-left: 0; border-radius: 0 10px 10px 0; }
#count { top: 640px; left: 0; right: 0; text-align: center; font-size: 330px; }
#bv { position: absolute; image-rendering: auto; filter: drop-shadow(0 14px 18px rgba(0,0,0,.5)); }
#flash { position: absolute; inset: 0; pointer-events: none; opacity: 0; }
#tag { top: 1150px; left: 50%; transform: translateX(-50%); font-size: 64px; color: #ff4d5e; background: rgba(10,8,30,.78); padding: 10px 34px; border-radius: 26px; border: 4px solid currentColor; white-space: nowrap; }
`;

const norm = s => s.toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g, '').replace(/[^a-z0-9ñ]/g, '');

export function mat(rows, cls = {}) {
  const tr = rows.map((r, i) => '<tr>' + r.map((c, j) => `<td class="${cls[i + ',' + j] || ''}">${c}</td>`).join('') + '</tr>').join('');
  return `<span class="m"><span class="br l"></span><table>${tr}</table><span class="br r"></span></span>`;
}

export async function initVoz(slug0) {
  let cfg = {};
  const st = document.createElement('style'); st.textContent = CSS; document.head.appendChild(st);
  const slug = new URLSearchParams(location.search).get('s') || slug0;
  const T = await (await fetch(`/out/v3/voz/${slug}/timing.json`)).json();
  const add = (id, cls = 'ov') => { const d = document.createElement('div'); d.id = id; d.className = cls; document.body.appendChild(d); return d; };
  const q = add('q'), subs = add('subs'), count = add('count'), tag = add('tag'), flash = add('flash', '');
  const bv = document.createElement('img'); bv.id = 'bv'; document.body.appendChild(bv);

  // --- tiempos ---
  const scene = id => T.scenes.find(s => s.id === id);
  const S = id => scene(id).start, E = id => scene(id).end;
  const w = (id, txt, nth = 0, end = false) => {
    const sc = scene(id), k = norm(txt); let n = 0;
    for (const x of sc.words) if (norm(x[0]).startsWith(k)) { if (n++ === nth) return end ? x[2] : x[1]; }
    console.error('palabra no encontrada', id, txt); return sc.start;
  };

  // --- subtítulos: trozos de <=3 palabras, cortando en signos de puntuación ---
  const chunks = [];
  for (const sc of T.scenes) {
    const toks = sc.text.split(/\s+/).filter(Boolean);
    const useTok = toks.length === sc.words.length;
    let cur = [];
    sc.words.forEach((x, i) => {
      const raw = useTok ? toks[i] : x[0];
      cur.push({ t: raw.replace(/[,.:;]+$/, ''), s: x[1], e: x[2] });
      if (cur.length >= 3 || /[,.:;?!]$/.test(raw) || i === sc.words.length - 1) { chunks.push({ s: cur[0].s, e: cur[cur.length - 1].e, ws: cur }); cur = []; }
    });
  }
  chunks.forEach((c, i) => { c.until = Math.min(c.e + 0.45, chunks[i + 1] ? chunks[i + 1].s : c.e + 0.45); });

  // --- SFX y silencios para el montaje ---
  window.SFX = []; window.SILENCIO = [];
  const sfx = (t, name, vol = 0.6) => window.SFX.push([+t.toFixed(3), name, vol]);
  for (const p of T.pausas) {      // cuenta atrás 3-2-1 dentro de la pausa, con la música parada
    const L = p[1] - p[0], c0 = p[0] + Math.max(0, L - 3.0);
    window.SILENCIO.push([p[0], p[1]]);
    for (let k = 0; k < 3; k++) sfx(c0 + k, 'pop', 0.9);
    sfx(p[1], 'impact', 1.0);
  }

  const imgs = {};
  await Promise.all(['feliz', 'neutral', 'serio', 'sorpresa'].flatMap(e => ['o_0', 'o_1', 'o_2', 'o_3', 'o_4', 'c_0', 'c_2', 'c_4'].map(k => new Promise(r => {
    const im = new Image(); im.onload = r; im.onerror = r; im.src = `/assets/mascot/rig3d/${e}_${k}.png`; imgs[`${e}_${k}`] = im.src;
  }))));

  let cardEls = [];
  function set(c) {
    cfg = c; q.innerHTML = cfg.pregunta || '';
    for (const cd of cfg.cards || []) if (cd.sfx !== null) sfx(cd.a, cd.sfx || 'pop', 0.55);
    for (const b of cfg.castor || []) if (b.big) sfx(b.a, 'whoosh', 0.45);
    cardEls = (cfg.cards || []).map(cd => { const d = document.createElement('div'); d.className = 'card'; d.innerHTML = cd.html;
      if (cd.top) d.style.top = cd.top + 'px'; document.body.appendChild(d); return d; });
  }

  function update(t) {
    const fr = Math.min(T.env.length - 1, Math.max(0, Math.round(t * T.fps)));
    // castor
    const b = (cfg.castor || []).find(x => t >= x.a - 0.01 && t < x.b + 0.35);
    let big = false;
    if (b) {
      const inn = easeOutBack(seg(t, b.a, b.a + 0.35)), out = easeOut(seg(t, b.b, b.b + 0.3));
      const e = T.env[fr], m = e < 0.08 ? 0 : e < 0.3 ? 1 : e < 0.5 ? 2 : e < 0.75 ? 3 : 4;
      const blink = (t % 3.7) < 0.12;
      const mm = blink ? [0, 0, 2, 2, 4][m] : m;
      bv.src = imgs[`${b.expr || 'feliz'}_${blink ? 'c' : 'o'}_${mm}`];
      big = !!b.big;
      const size = big ? 400 : 220;
      bv.style.width = size + 'px';
      bv.style.left = (big ? 20 : 30) + 'px';
      bv.style.top = (big ? 1185 : 1420) + (1 - inn) * 520 + out * 520 + 'px';
      bv.style.opacity = 1;
      bv.style.transform = `rotate(${Math.sin(t * 2.2) * 2.5}deg)`;
    } else bv.style.opacity = 0;
    // subtítulos
    const c = chunks.find(x => t >= x.s - 0.04 && t < x.until);
    subs.className = 'ov' + (big ? ' side' : '');
    if (c && !(cfg.sinSubs || []).some(([a, z]) => t >= a && t < z)) {
      subs.innerHTML = c.ws.map(x => `<span class="${t >= x.s - 0.03 && t < x.e + 0.08 ? 'on' : ''}">${x.t}</span>`).join(' ');
      const k = easeOutBack(seg(t, c.s - 0.04, c.s + 0.12));
      subs.style.transform = `scale(${0.82 + 0.18 * k})`; subs.style.opacity = clamp(seg(t, c.s - 0.04, c.s + 0.04));
    } else subs.style.opacity = 0;
    // tarjetas
    (cfg.cards || []).forEach((cd, i) => {
      const el = cardEls[i], k = seg(t, cd.a, cd.a + 0.25), o = seg(t, cd.b, cd.b + 0.2);
      const vis = k > 0 && o < 1;
      el.style.display = vis ? 'block' : 'none';
      if (vis) { el.style.opacity = k * (1 - o); el.style.transform = `translateX(-50%) scale(${0.7 + 0.3 * easeOutBack(k) - 0.1 * o})`; }
      if (vis && cd.live) cd.live(el, t);
    });
    // cuenta atrás
    const p = T.pausas.find(x => t >= x[0] && t < x[1]);
    if (p) {
      const c0 = p[0] + Math.max(0, (p[1] - p[0]) - 3.0);
      const n = 3 - Math.floor(t - c0);
      const f = (t - c0) % 1;
      count.style.opacity = t >= c0 && n >= 1 ? 1 - seg(f, 0.75, 1) : 0;
      count.textContent = n >= 1 ? String(n) : '';
      count.style.transform = `scale(${1.25 - 0.25 * easeOut(seg(f, 0, 0.25))})`;
    } else count.style.opacity = 0;
    // etiqueta roja ("OJO") opcional
    const tg = (cfg.tags || []).find(x => t >= x.a && t < x.b);
    tag.style.opacity = tg ? clamp(seg(t, tg.a, tg.a + 0.15)) : 0; if (tg) { tag.textContent = tg.text; tag.style.color = tg.color || '#ff4d5e'; }
    // destellos
    const fl = (cfg.flashes || []).find(x => t >= x.t && t < x.t + 0.5);
    flash.style.opacity = fl ? 1 - seg(t, fl.t, fl.t + 0.5) : 0;
    if (fl) flash.style.background = `radial-gradient(circle, rgba(0,0,0,0) 40%, ${fl.color || 'rgba(255,212,0,.5)'} 100%)`;
  }
  return { T, S, E, w, sfx, set, update, chunks, dur: T.dur, pausas: T.pausas };
}
