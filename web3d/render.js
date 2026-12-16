// Renderiza una página Three.js fotograma a fotograma con Chromium sin pantalla (tiempo controlado).
// Uso: node web3d/render.js <pagina.html relativa a la raíz del repo> <duración_s> <salida_dir> [fps=30] [desde=0] [hasta=n]
// La página debe exponer window.ready y window.renderAt(t) (async o no).
const { chromium } = require('playwright');
const http = require('http');
const fs = require('fs');
const path = require('path');

const ROOT = path.resolve(__dirname, '..');
const [page_, durS, outDir, fpsS = '30', fromS = '0', toS] = process.argv.slice(2);
const fps = +fpsS, n = Math.round(+durS * fps);
const from = +fromS, to = toS ? +toS : n;
const TYPES = { '.html': 'text/html', '.js': 'text/javascript', '.mjs': 'text/javascript', '.otf': 'font/otf', '.ttf': 'font/ttf',
  '.png': 'image/png', '.jpg': 'image/jpeg', '.glb': 'model/gltf-binary', '.json': 'application/json', '.hdr': 'application/octet-stream' };

const srv = http.createServer((req, res) => {
  const p = path.join(ROOT, decodeURIComponent(req.url.split('?')[0]));
  if (!p.startsWith(ROOT) || !fs.existsSync(p) || fs.statSync(p).isDirectory()) { res.writeHead(404); return res.end(); }
  res.writeHead(200, { 'Content-Type': TYPES[path.extname(p)] || 'application/octet-stream' });
  fs.createReadStream(p).pipe(res);
});

(async () => {
  await new Promise(r => srv.listen(0, r));
  const port = srv.address().port;
  fs.mkdirSync(outDir, { recursive: true });
  const b = await chromium.launch({ args: ['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] });
  const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  p.on('console', m => { if (m.type() === 'error') console.error('[page]', m.text()); });
  p.on('pageerror', e => console.error('[pageerror]', e.message));
  await p.goto(`http://127.0.0.1:${port}/${page_}`);
  await p.waitForFunction('window.ready === true', null, { timeout: 60000 });
  const meta = await p.evaluate(() => window.SFX ? { sfx: window.SFX, silencio: window.SILENCIO || [] } : null);
  if (meta) fs.writeFileSync(path.join(outDir, 'sfx.json'), JSON.stringify(meta));
  const t0 = Date.now();
  let done = 0;
  for (let i = from; i < Math.min(n, to); i++) {
    const f = path.join(outDir, `${String(i).padStart(5, '0')}.jpg`);
    if (fs.existsSync(f)) continue;
    await p.evaluate(t => window.renderAt(t), i / fps + (+process.env.T_EPS || 0));
    await p.screenshot({ path: f, type: 'jpeg', quality: 93 });
    done++;
  }
  console.log(`[web3d] ${done} fotogramas en ${((Date.now() - t0) / 1000).toFixed(0)} s (${done ? ((Date.now() - t0) / done).toFixed(0) : 0} ms/f) -> ${outDir}`);
  await b.close();
  srv.close();
})();
