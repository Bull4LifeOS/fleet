#!/usr/bin/env node
/**
 * Headless check for world_look/L19-beacons-a.
 *
 * Serves this folder on localhost, opens index.html in headless Chromium at 1707x960
 * and checks the brief's five DONE WHEN lines:
 *   1. no page error;
 *   2. still.png written after 5 s at 1707x960;
 *   3. the data changed twice through the demo buttons and the picture differs each
 *      time by more than 0.5 % of pixels;
 *   4. 0 frames over 10 s at rest once update() returns false;
 *   5. ms per frame over 300 moving frames.
 * It also runs the module's API self-checks (pure helpers, on-demand loop, one lighthouse
 * per provider, health colour, perHour length, size bound, leak-free setData, dispose).
 */
import http from 'node:http';
import zlib from 'node:zlib';
import { readFile } from 'node:fs/promises';
import { existsSync } from 'node:fs';
import path from 'node:path';
import { fileURLToPath, pathToFileURL } from 'node:url';
import { createRequire } from 'node:module';

const HERE = path.dirname(fileURLToPath(import.meta.url));
const REPO = path.resolve(HERE, '..', '..');
const STILL = path.join(HERE, 'still.png');
const MIME = {
  '.html': 'text/html; charset=utf-8',
  '.js': 'text/javascript; charset=utf-8',
  '.mjs': 'text/javascript; charset=utf-8',
  '.css': 'text/css; charset=utf-8',
  '.png': 'image/png',
  '.json': 'application/json; charset=utf-8',
};

function fail(message) { throw new Error(message); }
function hasChromium(mod) { return Boolean(mod && mod.chromium && typeof mod.chromium.launch === 'function'); }

async function loadPlaywright() {
  const tried = [];
  for (const spec of ['playwright', 'playwright-core']) {
    try {
      const mod = await import(spec);
      if (hasChromium(mod)) return mod;
    } catch (err) { tried.push(`${spec}: ${err.message}`); }
  }
  const bases = [
    path.join(HERE, 'package.json'),
    path.join(REPO, 'package.json'),
    path.join(REPO, 'world_lab', 'package.json'),
    '/tmp/pw/package.json',
  ];
  for (const base of bases) {
    try {
      const req = createRequire(base);
      for (const spec of ['playwright', 'playwright-core']) {
        try {
          const mod = req(spec);
          if (hasChromium(mod)) return mod;
        } catch (err) { tried.push(`${spec} from ${path.dirname(base)}: ${err.message}`); }
      }
    } catch (err) { tried.push(`${base}: ${err.message}`); }
  }
  const files = [
    process.env.PLAYWRIGHT_MODULE,
    process.env.PLAYWRIGHT_CORE_PATH,
    '/tmp/pw/node_modules/playwright/index.mjs',
    '/tmp/pw/node_modules/playwright-core/index.mjs',
    path.join(REPO, 'world_lab', 'node_modules', 'playwright', 'index.mjs'),
    path.join(REPO, 'world_lab', 'node_modules', 'playwright-core', 'index.mjs'),
  ].filter(Boolean);
  for (const file of files) {
    if (!existsSync(file)) continue;
    try {
      const mod = await import(pathToFileURL(file).href);
      if (hasChromium(mod)) return mod;
    } catch (err) { tried.push(`${file}: ${err.message}`); }
  }
  fail(`Playwright not found. Tried: ${tried.slice(0, 4).join(' | ')}`);
}

function findChrome() {
  const candidates = [
    process.env.CHROME_PATH,
    '/usr/bin/google-chrome',
    '/usr/bin/google-chrome-stable',
    '/usr/bin/chromium',
    '/usr/bin/chromium-browser',
  ].filter(Boolean);
  for (const candidate of candidates) if (existsSync(candidate)) return candidate;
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
    } catch { res.writeHead(404); res.end('not found'); }
  });
  return new Promise((resolve, reject) => {
    server.once('error', reject);
    server.listen(0, 'localhost', () => {
      const { port } = server.address();
      resolve({ server, url: `http://localhost:${port}/index.html` });
    });
  });
}

function pngSize(buf) {
  if (buf.length < 24) return null;
  const sig = [137, 80, 78, 71, 13, 10, 26, 10];
  for (let i = 0; i < sig.length; i++) if (buf[i] !== sig[i]) return null;
  if (buf.toString('ascii', 12, 16) !== 'IHDR') return null;
  return { width: buf.readUInt32BE(16), height: buf.readUInt32BE(20) };
}

/** Dependency-free PNG decoder (8-bit, non-interlaced, RGB or RGBA) for pixel diffs. */
function decodePng(buf) {
  const sig = [137, 80, 78, 71, 13, 10, 26, 10];
  for (let i = 0; i < sig.length; i++) if (buf[i] !== sig[i]) throw new Error('not a PNG');
  let off = 8;
  let width = 0;
  let height = 0;
  let bitDepth = 0;
  let colorType = 0;
  let interlace = 0;
  const idat = [];
  while (off + 8 <= buf.length) {
    const len = buf.readUInt32BE(off);
    const type = buf.toString('ascii', off + 4, off + 8);
    const data = buf.subarray(off + 8, off + 8 + len);
    off += 12 + len;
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
  }
  if (bitDepth !== 8 || interlace !== 0) throw new Error(`unsupported PNG (bitDepth=${bitDepth}, interlace=${interlace})`);
  const channels = colorType === 6 ? 4 : colorType === 2 ? 3 : -1;
  if (channels < 0) throw new Error(`unsupported PNG colorType=${colorType}`);
  const raw = zlib.inflateSync(Buffer.concat(idat));
  const stride = width * channels;
  const out = Buffer.alloc(stride * height);
  const paeth = (a, b, c) => {
    const p = a + b - c;
    const pa = Math.abs(p - a);
    const pb = Math.abs(p - b);
    const pc = Math.abs(p - c);
    if (pa <= pb && pa <= pc) return a;
    if (pb <= pc) return b;
    return c;
  };
  let pos = 0;
  for (let y = 0; y < height; y++) {
    const filter = raw[pos++];
    const rowStart = y * stride;
    for (let x = 0; x < stride; x++) {
      const cur = raw[pos++];
      const a = x >= channels ? out[rowStart + x - channels] : 0;
      const b = y > 0 ? out[rowStart - stride + x] : 0;
      const c = x >= channels && y > 0 ? out[rowStart - stride + x - channels] : 0;
      let val;
      if (filter === 0) val = cur;
      else if (filter === 1) val = cur + a;
      else if (filter === 2) val = cur + b;
      else if (filter === 3) val = cur + ((a + b) >> 1);
      else if (filter === 4) val = cur + paeth(a, b, c);
      else throw new Error(`bad PNG filter ${filter}`);
      out[rowStart + x] = val & 0xff;
    }
  }
  return { width, height, channels, data: out };
}

/** Fraction of pixels whose largest RGB channel delta exceeds threshold. */
function pixelDiffPct(imgA, imgB, threshold = 16) {
  if (imgA.width !== imgB.width || imgA.height !== imgB.height) throw new Error('image sizes differ');
  const total = imgA.width * imgA.height;
  let differing = 0;
  for (let i = 0; i < total; i++) {
    const ia = i * imgA.channels;
    const ib = i * imgB.channels;
    const dr = Math.abs(imgA.data[ia] - imgB.data[ib]);
    const dg = Math.abs(imgA.data[ia + 1] - imgB.data[ib + 1]);
    const db = Math.abs(imgA.data[ia + 2] - imgB.data[ib + 2]);
    if (Math.max(dr, dg, db) > threshold) differing++;
  }
  return differing / total;
}

const sleep = (ms) => new Promise((r) => setTimeout(r, ms));

async function main() {
  const { chromium } = await loadPlaywright();
  const executablePath = findChrome();
  const { server, url } = await startServer();
  const errors = [];
  const consoleErrors = [];
  const failedRequests = [];
  let browser;
  try {
    const launchOpts = {
      headless: true,
      args: ['--no-sandbox', '--disable-dev-shm-usage', '--ignore-gpu-blocklist', '--enable-unsafe-swiftshader'],
    };
    if (executablePath) launchOpts.executablePath = executablePath;
    browser = await chromium.launch(launchOpts);
    const page = await browser.newPage({ viewport: { width: 1707, height: 960 }, deviceScaleFactor: 1 });
    page.on('pageerror', (err) => errors.push(String((err && err.stack) || err)));
    page.on('console', (msg) => { if (msg.type() === 'error') consoleErrors.push(msg.text()); });
    page.on('requestfailed', (req) => failedRequests.push(`${req.url()} (${req.failure() ? req.failure().errorText : 'failed'})`));

    const response = await page.goto(url, { waitUntil: 'load', timeout: 60000 });
    if (!response || !response.ok()) fail(`index.html failed to load (status ${response ? response.status() : 'none'})`);
    await page.waitForFunction(() => window.__worldLook && window.__worldLook.ready === true, null, { timeout: 60000 });

    const gl = await page.evaluate(() => {
      const gl = document.querySelector('canvas').getContext('webgl2');
      if (!gl) return null;
      const dbg = gl.getExtension('WEBGL_debug_renderer_info');
      return {
        webgl2: true,
        version: gl.getParameter(gl.VERSION),
        renderer: dbg ? gl.getParameter(dbg.UNMASKED_RENDERER_WEBGL) : gl.getParameter(gl.RENDERER),
      };
    });
    if (!gl || !gl.webgl2) fail('WebGL2 context is required');
    if (errors.length) fail(`page error(s): ${errors.join(' | ')}`);

    // 1) still.png after 5 s at 1707x960 (the initial data has settled by then).
    await sleep(5000);
    await page.screenshot({ path: STILL, fullPage: false });
    const stillBytes = await readFile(STILL);
    const size = pngSize(stillBytes);
    if (!size || size.width !== 1707 || size.height !== 960) fail(`still.png must be 1707x960, got ${JSON.stringify(size)}`);
    if (stillBytes.length < 5000) fail(`still.png looks blank (${stillBytes.length} bytes)`);
    const stillImg = decodePng(stillBytes);
    const initial = await page.evaluate(() => window.__worldLook.getSummary());
    if (initial.accepted !== 5 || initial.lighthouseCount !== 5) fail(`initial demo must have 5 lighthouses, got ${JSON.stringify(initial)}`);
    if (initial.drawCalls !== 8) fail(`expected 8 piece draw calls, got ${initial.drawCalls}`);
    if (!(initial.triangles > 0)) fail(`piece triangles must be > 0: ${JSON.stringify(initial)}`);

    async function changeData(buttonId, label) {
      await page.click(buttonId);
      await page.waitForFunction(() => {
        const s = window.__worldLook.getSummary();
        return s.awakeLeft <= 0 && !s.motion && !window.__worldLook.onDemandStats().pending;
      }, null, { timeout: 15000 });
      await sleep(120);
      const shot = await page.screenshot({ fullPage: false });
      return { img: decodePng(shot), summary: await page.evaluate(() => window.__worldLook.getSummary()) };
    }

    // 2) data changed twice; each picture differs by > 0.5 % of pixels.
    const second = await changeData('#btn-set-b', 'B');
    const diffAB = pixelDiffPct(stillImg, second.img);
    if (JSON.stringify(initial.healthCounts) === JSON.stringify(second.summary.healthCounts) &&
        initial.perHourTotal === second.summary.perHourTotal) {
      fail('first data change did not change the data');
    }
    if (!(diffAB > 0.005)) fail(`first data change pixel diff ${(diffAB * 100).toFixed(3)}% <= 0.5%`);

    const third = await changeData('#btn-set-c', 'C');
    const diffBC = pixelDiffPct(second.img, third.img);
    if (JSON.stringify(second.summary.healthCounts) === JSON.stringify(third.summary.healthCounts) &&
        second.summary.perHourTotal === third.summary.perHourTotal) {
      fail('second data change did not change the data');
    }
    if (!(diffBC > 0.005)) fail(`second data change pixel diff ${(diffBC * 100).toFixed(3)}% <= 0.5%`);
    if (errors.length) fail(`page error(s): ${errors.join(' | ')}`);

    // 3) API self-checks: pure helpers, on-demand loop, scratch piece lifecycle and mapping.
    const selftest = await page.evaluate(async () => {
      const THREE = await import('three');
      const mod = await import('./beacons.js');
      const out = [];
      const check = (name, ok, detail = '') => { out.push({ name, ok: Boolean(ok), detail }); };

      // healthColor: green / amber / red, distinct and ordered by hue.
      const hexR = (hex) => (hex >> 16) & 255;
      const hexG = (hex) => (hex >> 8) & 255;
      const hexB = (hex) => hex & 255;
      const cOk = mod.healthColor('ok');
      const cSlow = mod.healthColor('slow');
      const cDown = mod.healthColor('down');
      check('healthColor ok is green', hexG(cOk) > hexR(cOk) && hexG(cOk) > hexB(cOk));
      check('healthColor slow is amber', hexR(cSlow) > hexB(cSlow) && hexG(cSlow) > hexB(cSlow) && hexR(cSlow) >= hexG(cSlow));
      check('healthColor down is red', hexR(cDown) > hexG(cDown) && hexR(cDown) > hexB(cDown));
      check('health colours are distinct', new Set([cOk, cSlow, cDown]).size === 3);
      check('healthColor unknown falls back to down red', mod.healthColor('nope') === cDown);

      // beamLengthFor: positive, monotonic in perHour, saturated at full scale.
      const l0 = mod.beamLengthFor(0);
      const l100 = mod.beamLengthFor(100);
      const l600 = mod.beamLengthFor(600);
      const lFull = mod.beamLengthFor(1200);
      check('beamLengthFor positive min', l0 > 0 && l0 < l100);
      check('beamLengthFor monotonic', l100 < l600 && l600 < lFull);
      check('beamLengthFor saturates at 1200', Math.abs(lFull - mod.beamLengthFor(5000)) < 1e-12);
      check('beamLengthFor stays inside piece budget', lFull <= 0.06);
      check('beamLengthFor scales with scale opt', Math.abs(mod.beamLengthFor(600, 0.5) - l600 * 0.5) < 1e-12);

      // normalizeRows: validation, ignored, dropped, numeric strings, dedupe by provider.
      const mixed = mod.normalizeRows([
        { provider: 'a', health: 'ok', perHour: 100 },
        { provider: 'b', health: 'slow', perHour: '250' },
        null,
        'x',
        [],
        { provider: '', health: 'ok', perHour: 1 },
        { provider: 'c', health: 'bad', perHour: 1 },
        { provider: 'd', health: 'ok', perHour: -1 },
        { provider: 'e', health: 'ok', perHour: 'x' },
        { provider: 'a', health: 'down', perHour: 50 },
      ]);
      check('normalizeRows raw count', mixed.raw === 10, `raw=${mixed.raw}`);
      check('normalizeRows ignores non-object rows', mixed.ignored === 3, `ignored=${mixed.ignored}`);
      check('normalizeRows drops invalid and duplicate rows', mixed.dropped === 5, `dropped=${mixed.dropped}`);
      check('normalizeRows keeps one row per provider', mixed.rows.length === 2 && mixed.rows[0].provider === 'a' && mixed.rows[1].provider === 'b', JSON.stringify(mixed.rows));
      check('normalizeRows last duplicate wins with parsed number', mixed.rows[0].health === 'down' && mixed.rows[0].perHour === 50 && mixed.rows[1].perHour === 250);
      const notArray = mod.normalizeRows('nope');
      check('normalizeRows non-array is empty', notArray.rows.length === 0 && notArray.raw === 0 && notArray.ignored === 0 && notArray.dropped === 0);

      // latLonToUnit: unit length, equator and pole.
      const a = mod.latLonToUnit(0, 0);
      const p = mod.latLonToUnit(90, 0);
      const q = mod.latLonToUnit(35, 120);
      check('latLonToUnit (0,0)=+X', Math.abs(a.x - 1) < 1e-9 && Math.abs(a.y) < 1e-9 && Math.abs(a.z) < 1e-9);
      check('latLonToUnit (90,0)=+Y', Math.abs(p.y - 1) < 1e-9);
      check('latLonToUnit unit length', Math.abs(q.length() - 1) < 1e-9);

      // createOnDemandLoop: coalesce, render once and stop, continue while render true, hidden, destroy.
      let queued = [];
      let nextId = 1;
      let renders = 0;
      let keep = false;
      const loop = mod.createOnDemandLoop({
        render: () => { renders += 1; return keep; },
        requestFrame: (cb) => { const id = nextId++; queued.push({ id, cb }); return id; },
        cancelFrame: (id) => { queued = queued.filter((x) => x.id !== id); },
      });
      loop.invalidate();
      loop.invalidate();
      const s1 = loop.stats();
      check('loop coalesces invalidations', s1.pending === true && s1.coalesced === 1 && queued.length === 1);
      let q1 = queued.shift();
      q1.cb(1000);
      check('loop renders once and stops at rest', renders === 1 && loop.stats().pending === false && loop.framesRendered === 1);
      keep = true;
      loop.invalidate();
      q1 = queued.shift();
      q1.cb(1016);
      check('loop keeps scheduling while render returns true', renders === 2 && loop.stats().pending === true && queued.length === 1);
      keep = false;
      q1 = queued.shift();
      q1.cb(1032);
      check('loop stops when render returns false', renders === 3 && loop.stats().pending === false && queued.length === 0);
      loop.setHidden(true);
      loop.invalidate();
      check('loop renders 0 while hidden', loop.stats().pending === false && queued.length === 0);
      loop.setHidden(false);
      check('loop catches up once when shown', loop.stats().pending === true && queued.length === 1);
      q1 = queued.shift();
      q1.cb(2000);
      loop.destroy();
      check('loop destroy makes invalidate a no-op', loop.invalidate() === false && queued.length === 0);

      // Scratch piece lifecycle.
      const scene = new THREE.Scene();
      const camera = new THREE.PerspectiveCamera(38, 16 / 9, 0.01, 100);
      const piece = mod.addPiece(scene, camera, { lat: 0, lon: 0, scale: 1 });
      const root = scene.children[0];
      check('addPiece adds one root group', scene.children.length === 1 && root && root.name === 'l19-beacons');
      const posLen = root ? root.position.length() : 0;
      const up = root ? new THREE.Vector3(0, 1, 0).applyQuaternion(root.quaternion) : new THREE.Vector3();
      check('piece sits on the sphere at the normal', Math.abs(posLen - 1.003) < 1e-6 && Math.abs(up.x - 1) < 1e-6 && Math.abs(up.y) < 1e-6 && Math.abs(up.z) < 1e-6);
      const countMeshes = (obj) => { let n = 0; obj.traverse((o) => { if (o.isMesh) n += 1; }); return n; };
      const empty = piece.getStats();
      check('empty piece has islet only', empty.lighthouseCount === 0 && empty.drawCalls === 2 && empty.triangles > 0 && countMeshes(root) === 2);
      check('empty piece update rests', piece.update(0.016) === false);

      const rows = [
        { provider: 'a', health: 'ok', perHour: 100 },
        { provider: 'b', health: 'slow', perHour: 550 },
        { provider: 'c', health: 'down', perHour: 1100 },
      ];
      piece.setData(rows);
      const s3 = piece.getStats();
      check('setData builds one lighthouse per provider', s3.lighthouseCount === 3 && s3.accepted === 3 && s3.raw === 3);
      check('setData has 8 instanced draw calls', s3.drawCalls === 8 && countMeshes(root) === 8, `drawCalls=${s3.drawCalls} meshes=${countMeshes(root)}`);
      check('setData tracks health counts and perHour total', s3.healthCounts.ok === 1 && s3.healthCounts.slow === 1 && s3.healthCounts.down === 1 && s3.perHourTotal === 1750);
      check('setData wakes update()', piece.update(0.016) === true);
      let guard = 0;
      let movingFrames = 0;
      while (pair_update()) { movingFrames++; if (guard++ > 500) break; }
      function pair_update() { return piece.update(0.05); }
      check('update() returns true while settling then false', movingFrames > 1 && movingFrames < 100 && piece.update(0.05) === false, `frames=${movingFrames}`);

      // Mapping: per-instance colour = health colour; pillar length = beamLengthFor(perHour).
      const pillars = root.getObjectByName('l19-pillars');
      const lanterns = root.getObjectByName('l19-lanterns');
      const halo = root.getObjectByName('l19-halos');
      const towerBody = root.getObjectByName('l19-towers');
      check('instanced part meshes exist', pillars && lanterns && halo && towerBody && pillars.isInstancedMesh && pillars.count === 3);
      const colAt = (mesh, i) => new THREE.Color().fromBufferAttribute(mesh.instanceColor, i);
      const close = (ca, cb) => Math.abs(ca.r - cb.r) < 1e-4 && Math.abs(ca.g - cb.g) < 1e-4 && Math.abs(ca.b - cb.b) < 1e-4;
      let coloursOk = true;
      let lengthsOk = true;
      const m = new THREE.Matrix4();
      const sc = new THREE.Vector3();
      const lengths = [];
      for (let i = 0; i < 3; i++) {
        const want = new THREE.Color(mod.healthColor(rows[i].health));
        if (!close(colAt(pillars, i), want) || !close(colAt(lanterns, i), want) || !close(colAt(halo, i), want)) coloursOk = false;
        pillars.getMatrixAt(i, m);
        m.decompose(new THREE.Vector3(), new THREE.Quaternion(), sc);
        lengths.push(sc.y);
        if (Math.abs(sc.y - mod.beamLengthFor(rows[i].perHour)) > 1e-4) lengthsOk = false;
      }
      check('beam, lantern and halo colour follow health', coloursOk);
      check('pillar length follows perHour', lengthsOk && lengths[2] > lengths[1] && lengths[1] > lengths[0], JSON.stringify(lengths));

      // Size bound: horizontal footprint <= 0.12 and height <= 0.125 at scale 1.
      const box = new THREE.Box3().setFromObject(root);
      const span = box.getSize(new THREE.Vector3());
      const across = Math.max(span.y, span.z);
      check('piece fits 0.05-0.12 across on a unit planet', across >= 0.05 && across <= 0.12 + 1e-6, `across=${across.toFixed(4)} height=${span.x.toFixed(4)}`);
      check('piece height stays within region budget', span.x <= 0.125, `height=${span.x.toFixed(4)}`);

      // setData replacement does not leak meshes; dispose clears everything.
      piece.setData([{ provider: 'z', health: 'slow', perHour: 20 }]);
      const s1b = piece.getStats();
      check('setData replaces without leaking meshes', s1b.lighthouseCount === 1 && countMeshes(root) === 8 && s1b.drawCalls === 8);
      piece.setData([]);
      const s0b = piece.getStats();
      check('setData([]) leaves only the islet', s0b.lighthouseCount === 0 && s0b.drawCalls === 2 && countMeshes(root) === 2);
      piece.dispose();
      const sd = piece.getStats();
      check('dispose removes root and clears stats', scene.children.length === 0 && sd.destroyed === true && sd.drawCalls === 0 && sd.triangles === 0);
      check('disposed piece update rests and setData is no-op', piece.update(0.016) === false && (piece.setData(rows), piece.getStats().drawCalls === 0));

      // Placement at non-zero lat/lon and scale option.
      const piece2 = mod.addPiece(scene, camera, { lat: 30, lon: 60, scale: 0.8 });
      const root2 = scene.children[0];
      const want2 = mod.latLonToUnit(30, 60);
      const up2 = new THREE.Vector3(0, 1, 0).applyQuaternion(root2.quaternion);
      check('non-zero lat/lon placement follows its normal', root2.position.clone().normalize().distanceTo(want2) < 1e-9 && up2.distanceTo(want2) < 1e-9);
      check('scale opt scales the root', Math.abs(root2.scale.x - 0.8) < 1e-9);
      piece2.dispose();
      check('second dispose clears scene', scene.children.length === 0);
      return out;
    });
    for (const item of selftest) {
      if (!item.ok) fail(`API self-check failed: ${item.name}${item.detail ? ` (${item.detail})` : ''}`);
    }

    // 4) moving: 300 frames.
    const moving = await page.evaluate(() => window.__worldLook.benchmarkMoving(300));
    if (!moving || moving.frames !== 300) fail(`benchmark did not run 300 frames (got ${moving && moving.frames})`);
    if (!Number.isFinite(moving.msPerFrame) || !(moving.msPerFrame > 0)) fail(`bad msPerFrame: ${JSON.stringify(moving.msPerFrame)}`);
    const pieceStats = moving.stats;
    if (!pieceStats || !(pieceStats.triangles > 0)) fail(`piece triangles must be > 0: ${JSON.stringify(pieceStats)}`);
    if (pieceStats.drawCalls !== 8) fail(`expected 8 piece draw calls while moving, got ${pieceStats.drawCalls}`);
    if (pieceStats.lighthouseCount !== 5) fail(`expected 5 lighthouses while moving, got ${pieceStats.lighthouseCount}`);
    if (!(pieceStats.time > 4.5)) fail(`piece time did not advance over 300 moving frames (${pieceStats.time})`);

    // 5) rest: 0 frames over 10 s once update() returns false.
    await page.evaluate(() => window.__worldLook.setMotion(false));
    await page.waitForFunction(() => {
      const s = window.__worldLook.getSummary();
      return !s.motion && s.awakeLeft <= 0 && !window.__worldLook.onDemandStats().pending;
    }, null, { timeout: 15000 });
    await sleep(150);
    const restBefore = await page.evaluate(() => window.__worldLook.getFrames());
    await sleep(10000);
    const restAfter = await page.evaluate(() => window.__worldLook.getFrames());
    const restFrames = restAfter - restBefore;
    if (restFrames !== 0) fail(`expected 0 frames over 10 s at rest, got ${restFrames}`);
    const restSummary = await page.evaluate(() => window.__worldLook.getSummary());
    if (restSummary.drawCalls !== 8) fail(`expected 8 piece draw calls at rest, got ${restSummary.drawCalls}`);
    if (errors.length) fail(`page error(s): ${errors.join(' | ')}`);
    if (consoleErrors.length) fail(`console error(s): ${consoleErrors.join(' | ')}`);

    console.log('L19 check — 1707x960 headless Chromium');
    console.log(`GL: ${gl.version} | ${gl.renderer}`);
    console.log(`page errors: ${errors.length} | failed requests: ${failedRequests.length}`);
    console.log(`still.png: ${size.width}x${size.height}, ${stillBytes.length} bytes`);
    console.log(`data change A->B pixel diff: ${(diffAB * 100).toFixed(2)}% | B->C: ${(diffBC * 100).toFixed(2)}% (threshold > 0.5%)`);
    console.log(`moving frames: ${moving.frames}, ${moving.msPerFrame.toFixed(3)} ms/frame (${moving.totalMs.toFixed(1)} ms total)`);
    console.log(`piece: lighthouses=${pieceStats.lighthouseCount} triangles=${pieceStats.triangles} drawCalls=${pieceStats.drawCalls}`);
    console.log(`frames at rest over 10 s: ${restFrames}`);
    console.log(`api self-checks: ${selftest.length} passed`);
    console.log('PASS world_look/L19-beacons-a');
    process.exitCode = 0;
  } catch (err) {
    console.error(`FAIL: ${err && err.message ? err.message : err}`);
    if (errors.length) console.error(`page errors: ${errors.join(' | ')}`);
    if (consoleErrors.length) console.error(`console errors: ${consoleErrors.join(' | ')}`);
    if (failedRequests.length) console.error(`failed requests: ${failedRequests.join(' | ')}`);
    process.exitCode = 1;
  } finally {
    if (browser) await browser.close().catch(() => {});
    await new Promise((resolve) => server.close(resolve));
  }
}

main().catch((err) => {
  console.error(`FAIL: ${err && err.message ? err.message : err}`);
  process.exitCode = 1;
});
