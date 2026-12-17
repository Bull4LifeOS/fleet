#!/usr/bin/env node
// L10 The Launch Pad — headless check for the standalone three.js r186 piece.
// Serves this folder on localhost, opens index.html in headless Chromium at
// 1707x960 and verifies the brief:
//   1. no page error;
//   2. still.png written after 5 s at 1707x960;
//   3. the data changes twice and the picture differs each time (>0.5% pixels);
//   4. 0 frames over 10 s once update() returns false;
//   5. ms per frame over 300 moving frames.
// Also runs API self-checks on parsePadData, latLonToUnit, placement, blink
// awake/settle, and leak-free dispose. Exits 0 only when every check passes.
import http from 'node:http';
import fs from 'node:fs';
import path from 'node:path';
import zlib from 'node:zlib';
import { readFile } from 'node:fs/promises';
import { fileURLToPath, pathToFileURL } from 'node:url';
import { createRequire } from 'node:module';
import { execSync } from 'node:child_process';

const HERE = path.dirname(fileURLToPath(import.meta.url));
const REPO = path.resolve(HERE, '..', '..');
const WIDTH = 1707;
const HEIGHT = 960;
const require = createRequire(import.meta.url);
const MIME = {
  '.html': 'text/html; charset=utf-8',
  '.js': 'text/javascript; charset=utf-8',
  '.mjs': 'text/javascript; charset=utf-8',
  '.css': 'text/css; charset=utf-8',
  '.png': 'image/png',
};

// Resolve Playwright from the environment, a global install, an npm cache or
// the preinstalled /tmp/pw without adding any package to this repo.
function loadPlaywright() {
  const candidates = [];
  if (process.env.PLAYWRIGHT_MODULE) candidates.push(process.env.PLAYWRIGHT_MODULE);
  const envPaths = (process.env.NODE_PATH || '').split(path.delimiter).filter(Boolean);
  candidates.push(
    path.join(REPO, 'world_lab'),
    path.join(REPO, 'world_lab', 'node_modules'),
    REPO,
    process.cwd(),
    ...envPaths,
    '/tmp/pw/node_modules',
    '/usr/local/lib/node_modules',
    '/usr/lib/node_modules',
  );
  try {
    const npmRoot = execSync('npm root -g', { stdio: ['ignore', 'pipe', 'ignore'] }).toString().trim();
    if (npmRoot) candidates.push(npmRoot);
  } catch { /* npm may be absent; other candidates still work */ }
  try {
    const npx = path.join(process.env.HOME || '', '.npm', '_npx');
    if (fs.existsSync(npx)) {
      for (const d of fs.readdirSync(npx)) candidates.push(path.join(npx, d, 'node_modules'));
    }
  } catch { /* ignore unreadable cache */ }
  for (const pkg of ['playwright-core', 'playwright']) {
    try {
      const resolved = require.resolve(pkg, { paths: candidates });
      const mod = require(resolved);
      const chromium = mod.chromium || (mod.default && mod.default.chromium);
      if (chromium && typeof chromium.launch === 'function') return chromium;
    } catch { /* try next */ }
  }
  throw new Error('playwright-core not found; install world_lab dependencies or set PLAYWRIGHT_MODULE');
}

function findChrome() {
  const candidates = [
    process.env.CHROME_PATH,
    '/usr/bin/google-chrome',
    '/usr/bin/google-chrome-stable',
    '/usr/bin/chromium',
    '/usr/bin/chromium-browser',
    '/snap/bin/chromium',
    '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',
    'C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe',
  ].filter(Boolean);
  for (const p of candidates) if (fs.existsSync(p)) return p;
  return undefined;
}

function startServer() {
  const server = http.createServer(async (req, res) => {
    try {
      const url = new URL(req.url, 'http://localhost');
      const rel = url.pathname === '/' ? 'index.html' : decodeURIComponent(url.pathname.slice(1));
      if (rel === 'favicon.ico') { res.writeHead(204); res.end(); return; }
      const file = path.resolve(HERE, rel);
      if (file !== HERE && !file.startsWith(HERE + path.sep)) { res.writeHead(403); res.end('forbidden'); return; }
      const body = await readFile(file);
      res.writeHead(200, { 'content-type': MIME[path.extname(file)] || 'application/octet-stream', 'cache-control': 'no-store' });
      res.end(body);
    } catch {
      res.writeHead(404); res.end('not found');
    }
  });
  return new Promise((resolve, reject) => {
    server.once('error', reject);
    server.listen(0, 'localhost', () => {
      const { port } = server.address();
      resolve({ server, url: `http://localhost:${port}/index.html` });
    });
  });
}

// Minimal PNG reader (8-bit RGB/RGBA, non-interlaced) for pixel diffing.
function decodePng(buffer) {
  const sig = Buffer.from([137, 80, 78, 71, 13, 10, 26, 10]);
  if (buffer.length < 8 || !buffer.subarray(0, 8).equals(sig)) throw new Error('not a PNG');
  let offset = 8;
  let width = 0, height = 0, bitDepth = 0, colorType = 0, interlace = 0;
  const idat = [];
  while (offset < buffer.length) {
    const len = buffer.readUInt32BE(offset);
    const type = buffer.toString('ascii', offset + 4, offset + 8);
    const data = buffer.subarray(offset + 8, offset + 8 + len);
    if (type === 'IHDR') {
      width = data.readUInt32BE(0);
      height = data.readUInt32BE(4);
      bitDepth = data[8];
      colorType = data[9];
      interlace = data[12];
    } else if (type === 'IDAT') {
      idat.push(data);
    } else if (type === 'IEND') {
      break;
    }
    offset += 12 + len;
  }
  if (bitDepth !== 8 || interlace !== 0 || (colorType !== 2 && colorType !== 6)) {
    throw new Error(`unsupported PNG format (depth ${bitDepth}, type ${colorType}, interlace ${interlace})`);
  }
  const channels = colorType === 6 ? 4 : 3;
  const raw = zlib.inflateSync(Buffer.concat(idat));
  const stride = width * channels;
  const out = Buffer.alloc(height * stride);
  let pos = 0;
  for (let y = 0; y < height; y++) {
    const filter = raw[pos++];
    const rowStart = y * stride;
    for (let x = 0; x < stride; x++) {
      const byte = raw[pos++];
      const a = x >= channels ? out[rowStart + x - channels] : 0;
      const b = y > 0 ? out[rowStart - stride + x] : 0;
      const c = x >= channels && y > 0 ? out[rowStart - stride + x - channels] : 0;
      let value;
      if (filter === 0) value = byte;
      else if (filter === 1) value = byte + a;
      else if (filter === 2) value = byte + b;
      else if (filter === 3) value = byte + ((a + b) >> 1);
      else if (filter === 4) {
        const p = a + b - c;
        const pa = Math.abs(p - a);
        const pb = Math.abs(p - b);
        const pc = Math.abs(p - c);
        const pred = pa <= pb && pa <= pc ? a : (pb <= pc ? b : c);
        value = byte + pred;
      } else {
        throw new Error(`bad PNG filter ${filter}`);
      }
      out[rowStart + x] = value & 0xff;
    }
  }
  return { width, height, channels, data: out };
}

function pngSize(buffer) {
  if (buffer.length < 24 || buffer.toString('ascii', 12, 16) !== 'IHDR') throw new Error('not a PNG');
  return { width: buffer.readUInt32BE(16), height: buffer.readUInt32BE(20) };
}

function pixelDiffPercent(a, b) {
  if (a.width !== b.width || a.height !== b.height) return 100;
  const ca = a.channels, cb = b.channels;
  const total = a.width * a.height;
  let differing = 0;
  for (let i = 0; i < total; i++) {
    const ia = i * ca, ib = i * cb;
    const dr = Math.abs(a.data[ia] - b.data[ib]);
    const dg = Math.abs(a.data[ia + 1] - b.data[ib + 1]);
    const db = Math.abs(a.data[ia + 2] - b.data[ib + 2]);
    if (Math.max(dr, dg, db) > 8) differing++;
  }
  return (differing / total) * 100;
}

const failures = [];
function check(condition, label, detail = '') {
  if (condition) {
    console.log(`PASS ${label}${detail ? `: ${detail}` : ''}`);
  } else {
    const line = `${label}${detail ? `: ${detail}` : ''}`;
    failures.push(line);
    console.log(`FAIL ${line}`);
  }
}

async function main() {
  const chromium = loadPlaywright();
  const executablePath = findChrome();
  const { server, url } = await startServer();
  const pageErrors = [];
  const consoleErrors = [];
  const failedRequests = [];
  let browser;
  try {
    const launchOpts = {
      headless: true,
      args: [
        '--use-gl=angle',
        '--use-angle=swiftshader',
        '--enable-unsafe-swiftshader',
        '--ignore-gpu-blocklist',
        '--allow-file-access-from-files',
        '--disable-dev-shm-usage',
        '--no-sandbox',
        '--hide-scrollbars',
      ],
    };
    if (executablePath) launchOpts.executablePath = executablePath;
    browser = await chromium.launch(launchOpts);
    const context = await browser.newContext({
      viewport: { width: WIDTH, height: HEIGHT },
      deviceScaleFactor: 1,
    });
    const page = await context.newPage();
    page.on('pageerror', (err) => pageErrors.push(String((err && err.stack) || err)));
    page.on('console', (msg) => { if (msg.type() === 'error') consoleErrors.push(msg.text()); });
    page.on('requestfailed', (req) => {
      const failure = req.failure();
      failedRequests.push(`${req.url()} (${failure ? failure.errorText : 'failed'})`);
    });

    await page.goto(url, { waitUntil: 'load', timeout: 60000 });
    await page.waitForFunction(() => window.__worldLook && window.__worldLook.ready === true, null, { timeout: 60000 });

    // 1) still.png after 5 s
    await page.waitForTimeout(5000);
    const stillPath = path.join(HERE, 'still.png');
    const stillBuf = await page.screenshot({ path: stillPath, fullPage: false });
    const dims = pngSize(stillBuf);
    check(fs.existsSync(stillPath) && fs.statSync(stillPath).size > 5000, 'still.png written after 5 s', `${stillBuf.length} bytes`);
    check(dims.width === WIDTH && dims.height === HEIGHT, 'still.png size', `${dims.width}x${dims.height}`);

    // 2) two data changes, each differing by >0.5% of pixels
    let prev = decodePng(stillBuf);
    for (let step = 1; step <= 2; step++) {
      await page.click(`#preset-${step}`);
      await page.waitForFunction(() => window.__worldLook.isResting(), null, { timeout: 20000 });
      await page.waitForTimeout(150);
      const shot = await page.screenshot({ fullPage: false });
      const diff = pixelDiffPercent(prev, decodePng(shot));
      check(diff > 0.5, `data change ${step} differs`, `${diff.toFixed(2)}% pixels`);
      prev = decodePng(shot);
    }

    // 3) 0 frames over 10 s once update() returns false
    await page.waitForFunction(() => window.__worldLook.isResting(), null, { timeout: 20000 });
    const restState = await page.evaluate(() => {
      const w = window.__worldLook;
      const moving = w.piece.update(0.016);
      return { moving, frames: w.getFrames(), stats: w.getStats() };
    });
    check(restState.moving === false, 'update() returns false at rest', `update=${restState.moving}`);
    check(restState.stats.awake === false, 'red slot blink is asleep at rest', `awake=${restState.stats.awake}`);
    await page.waitForTimeout(10000);
    const framesAfter = await page.evaluate(() => window.__worldLook.getFrames());
    check(framesAfter === restState.frames, '0 frames over 10 s at rest',
      `${framesAfter - restState.frames} frames (${restState.frames} -> ${framesAfter})`);

    // 4) ms per frame over 300 moving frames
    const bench = await page.evaluate(() => window.__worldLook.bench(300));
    check(bench.frames === 300 && Number.isFinite(bench.msPerFrame) && bench.msPerFrame > 0,
      '300 moving frames measured',
      `${bench.msPerFrame.toFixed(2)} ms/frame (${bench.workMsPerFrame.toFixed(2)} ms update+render, worst ${bench.worstMs.toFixed(2)} ms)`);

    // 5) GL and scene cost
    const info = await page.evaluate(() => window.__worldLook.info());
    console.log(`INFO gl: ${info.glVersion} | ${info.glRenderer}`);
    console.log(`INFO piece: drawCalls=${info.stats.drawCalls} triangles=${info.stats.triangles} slots=${info.stats.slots} filled=${info.stats.filled} red=${info.stats.red}`);
    console.log(`INFO scene draw calls: ${info.calls}, triangles: ${info.triangles}, geometries: ${info.geometries}, textures: ${info.textures}`);
    console.log(`INFO frames total: ${info.frames}`);
    check(info.stats.triangles > 0 && info.stats.drawCalls > 0, 'piece geometry present',
      `${info.stats.triangles} triangles, ${info.stats.drawCalls} draw calls`);

    // API self-checks: parse, placement, blink awake/settle, dispose.
    const selftest = await page.evaluate(async () => {
      const mod = await import('./launch-pad.js');
      const THREE = await import('three');
      const out = [];
      const check = (name, cond) => out.push({ name, ok: Boolean(cond) });
      const near = (a, b, eps = 1e-6) => Math.abs(a - b) < eps;

      const a = mod.parsePadData({ slots: '6', filled: '4', red: '2' });
      check('parsePadData numeric strings', a.slots === 6 && a.filled === 4 && a.red === 2);
      const b = mod.parsePadData(null);
      check('parsePadData null -> zeros', b.slots === 0 && b.filled === 0 && b.red === 0);
      const c = mod.parsePadData({ slots: 'x', filled: -3, red: 99 });
      check('parsePadData bad values -> zeros', c.slots === 0 && c.filled === 0 && c.red === 0);
      const d = mod.parsePadData({ slots: 5, filled: 9, red: 4 });
      check('parsePadData clamps filled <= slots', d.slots === 5 && d.filled === 5 && d.red === 4);
      const e = mod.parsePadData({ slots: 5, filled: 2, red: 9 });
      check('parsePadData clamps red <= filled', e.slots === 5 && e.filled === 2 && e.red === 2);
      const f = mod.parsePadData({ slots: 4.9, filled: 2.9, red: 1.2 });
      check('parsePadData floors counts', f.slots === 4 && f.filled === 2 && f.red === 1);
      const g = mod.parsePadData({ slots: 1e9, filled: 1e9, red: 1e9 });
      check('parsePadData caps slots at buffer capacity', g.slots === 256 && g.filled === 256 && g.red === 256);

      const u0 = mod.latLonToUnit(0, 0);
      check('latLonToUnit (0,0)', near(u0.x, 1) && near(u0.y, 0) && near(u0.z, 0));
      const u1 = mod.latLonToUnit(90, 0);
      check('latLonToUnit (90,0)', near(u1.x, 0) && near(u1.y, 1) && near(u1.z, 0));
      const u2 = mod.latLonToUnit(0, 90);
      check('latLonToUnit (0,90)', near(u2.x, 0) && near(u2.y, 0) && near(u2.z, 1));

      const sc = new THREE.Scene();
      const cam = new THREE.PerspectiveCamera(36, 1, 0.01, 20);
      const p = mod.addPiece(sc, cam, { lat: 30, lon: 40, scale: 0.8 });
      const root = sc.children[0];
      const n = mod.latLonToUnit(30, 40);
      const up = new THREE.Vector3(0, 1, 0).applyQuaternion(root.quaternion);
      check('piece sits on unit sphere at lat/lon', near(root.position.length(), 1) && near(up.x, n.x) && near(up.y, n.y) && near(up.z, n.z));
      check('opts.scale scales the piece', near(root.scale.x, 0.8, 1e-5) && near(root.scale.y, 0.8, 1e-5));

      p.setData({ slots: 5, filled: 2, red: 0 });
      let st = p.getStats();
      check('setData stores slots/filled/red', st.slots === 5 && st.filled === 2 && st.red === 0);
      check('red=0 is asleep immediately', st.awake === false && p.update(0.016) === false);
      check('piece reports geometry', st.triangles > 0 && st.drawCalls > 0);

      p.setData({ slots: 8, filled: 6, red: 2 });
      st = p.getStats();
      check('red>0 wakes the blink window', st.awake === true && p.update(0.016) === true);
      let moving = true;
      for (let i = 0; i < 40 && moving; i++) moving = p.update(0.1);
      st = p.getStats();
      check('blink settles and update() returns false', moving === false && st.awake === false && p.update(0.016) === false);

      const drawCalls5 = st.drawCalls;
      p.setData({ slots: 12, filled: 3, red: 1 });
      st = p.getStats();
      check('more slots do not add draw calls', st.slots === 12 && st.filled === 3 && st.red === 1 && st.drawCalls === drawCalls5);

      const before = sc.children.length;
      p.dispose();
      check('dispose removes the piece from the scene', before === 1 && sc.children.length === 0);
      check('dispose marks destroyed and stops update', p.getStats().destroyed === true && p.update(0.016) === false);
      let threw = false;
      try { p.dispose(); p.setData({ slots: 2, filled: 1, red: 1 }); } catch { threw = true; }
      check('dispose and post-dispose setData are safe', threw === false);
      return out;
    });
    const failedSelf = selftest.filter((item) => !item.ok);
    check(failedSelf.length === 0, 'API self-checks', `${selftest.length - failedSelf.length}/${selftest.length} passed${failedSelf.length ? ` (failed: ${failedSelf.map((x) => x.name).join(', ')})` : ''}`);

    check(pageErrors.length === 0, 'no page error', pageErrors.join(' | '));
    check(consoleErrors.length === 0, 'no console error', consoleErrors.join(' | '));
    check(failedRequests.length === 0, 'no failed request', failedRequests.join(' | '));
    await context.close();
  } finally {
    if (browser) await browser.close().catch(() => {});
    await new Promise((resolve) => server.close(resolve));
  }
  if (failures.length) {
    console.log(`CHECK FAILED (${failures.length}): ${failures.join('; ')}`);
    process.exitCode = 1;
  } else {
    console.log('CHECK OK');
  }
}

main().catch((err) => {
  console.error('CHECK ERROR', (err && err.stack) || err);
  process.exitCode = 1;
});
