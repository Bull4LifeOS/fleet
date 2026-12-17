#!/usr/bin/env node
/**
 * L16 Crystal city check.
 *
 * Serves this folder on localhost, opens index.html in headless Chromium
 * (Playwright) at 1707x960 and checks the five DONE WHEN items:
 *   1. no page error;
 *   2. still.png written after 5 s at 1707x960;
 *   3. the data changes twice through the demo buttons and the picture differs
 *      each time (pixel diff over 0.5 %);
 *   4. 0 frames over 10 s at rest once update() returns false;
 *   5. ms per frame over 300 moving frames, with piece triangles/draw calls.
 * It also runs the module API self-checks (parsers, loop, lifecycle, dispose).
 */
import http from 'node:http';
import { readFile } from 'node:fs/promises';
import { existsSync } from 'node:fs';
import path from 'node:path';
import zlib from 'node:zlib';
import { fileURLToPath, pathToFileURL } from 'node:url';
import { createRequire } from 'node:module';

const HERE = path.dirname(fileURLToPath(import.meta.url));
const REPO = path.resolve(HERE, '..', '..');
const STILL = path.join(HERE, 'still.png');
const VIEWPORT = { width: 1707, height: 960 };
const STILL_WAIT_MS = 5000;
const REST_MS = 10000;
const MOVING_FRAMES = 300;
const MIN_DIFF_FRACTION = 0.005;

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
    '/opt/google/chrome/chrome',
    '/usr/local/share/chromium/chrome-linux/chrome',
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

/** Decode an 8-bit non-interlaced RGB/RGBA PNG into raw channel bytes (zlib only). */
function decodePng(buf) {
  if (!pngSize(buf)) throw new Error('not a PNG');
  let pos = 8;
  let width = 0;
  let height = 0;
  let bitDepth = 0;
  let colorType = 0;
  let interlace = 0;
  const idat = [];
  while (pos + 8 <= buf.length) {
    const len = buf.readUInt32BE(pos);
    const type = buf.toString('ascii', pos + 4, pos + 8);
    const data = buf.subarray(pos + 8, pos + 8 + len);
    pos += 12 + len;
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
  if (bitDepth !== 8 || interlace !== 0 || (colorType !== 2 && colorType !== 6)) {
    throw new Error(`unsupported PNG (depth ${bitDepth}, type ${colorType}, interlace ${interlace})`);
  }
  const channels = colorType === 6 ? 4 : 3;
  const stride = width * channels;
  const inflater = zlib.inflateSync(Buffer.concat(idat));
  const data = Buffer.alloc(stride * height);
  let prev = Buffer.alloc(stride);
  let rp = 0;
  for (let y = 0; y < height; y++) {
    const filter = inflater[rp++];
    const row = Buffer.alloc(stride);
    for (let x = 0; x < stride; x++) {
      const raw = inflater[rp + x];
      const a = x >= channels ? row[x - channels] : 0;
      const b = prev[x];
      const c = x >= channels ? prev[x - channels] : 0;
      let val;
      if (filter === 0) val = raw;
      else if (filter === 1) val = raw + a;
      else if (filter === 2) val = raw + b;
      else if (filter === 3) val = raw + ((a + b) >> 1);
      else if (filter === 4) {
        const p = a + b - c;
        const pa = Math.abs(p - a);
        const pb = Math.abs(p - b);
        const pc = Math.abs(p - c);
        const pr = pa <= pb && pa <= pc ? a : (pb <= pc ? b : c);
        val = raw + pr;
      } else {
        throw new Error(`bad PNG filter ${filter}`);
      }
      row[x] = val & 255;
    }
    row.copy(data, y * stride);
    prev = row;
    rp += stride;
  }
  return { width, height, channels, data };
}

/** Fraction of pixels whose largest RGB channel difference exceeds `threshold`. */
function pixelDiffFraction(aBuf, bBuf, threshold = 10) {
  const a = decodePng(aBuf);
  const b = decodePng(bBuf);
  if (a.width !== b.width || a.height !== b.height) return 1;
  const total = a.width * a.height;
  let changed = 0;
  for (let i = 0; i < total; i++) {
    const ia = i * a.channels;
    const ib = i * b.channels;
    const dr = Math.abs(a.data[ia] - b.data[ib]);
    const dg = Math.abs(a.data[ia + 1] - b.data[ib + 1]);
    const db = Math.abs(a.data[ia + 2] - b.data[ib + 2]);
    if (dr > threshold || dg > threshold || db > threshold) changed++;
  }
  return changed / total;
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
      args: [
        '--no-sandbox',
        '--disable-dev-shm-usage',
        '--use-gl=angle',
        '--use-angle=swiftshader',
        '--enable-unsafe-swiftshader',
        '--ignore-gpu-blocklist',
      ],
    };
    if (executablePath) launchOpts.executablePath = executablePath;
    browser = await chromium.launch(launchOpts);
    const page = await browser.newPage({ viewport: VIEWPORT, deviceScaleFactor: 1 });
    page.on('pageerror', (err) => errors.push(String((err && err.stack) || err)));
    page.on('console', (msg) => { if (msg.type() === 'error') consoleErrors.push(msg.text()); });
    page.on('requestfailed', (req) => failedRequests.push(`${req.url()} (${req.failure() ? req.failure().errorText : 'failed'})`));

    const response = await page.goto(url, { waitUntil: 'load', timeout: 60000 });
    if (!response || !response.ok()) fail(`index.html failed to load (status ${response ? response.status() : 'none'})`);
    await page.waitForFunction(() => window.__worldLook && window.__worldLook.ready === true, null, { timeout: 60000 });

    const gl = await page.evaluate(() => {
      const canvas = document.querySelector('canvas');
      if (!canvas) return null;
      const gl = canvas.getContext('webgl2');
      if (!gl) return null;
      const dbg = gl.getExtension('WEBGL_debug_renderer_info');
      return {
        webgl2: true,
        version: gl.getParameter(gl.VERSION),
        renderer: dbg ? gl.getParameter(dbg.UNMASKED_RENDERER_WEBGL) : gl.getParameter(gl.RENDERER),
      };
    });
    if (!gl || !gl.webgl2) fail('WebGL2 context is required');

    // 1. still.png after 5 s at 1707x960.
    await sleep(STILL_WAIT_MS);
    await page.screenshot({ path: STILL, fullPage: false });
    const stillBytes = await readFile(STILL);
    const size = pngSize(stillBytes);
    if (!size || size.width !== VIEWPORT.width || size.height !== VIEWPORT.height) {
      fail(`still.png must be 1707x960, got ${JSON.stringify(size)}`);
    }
    if (stillBytes.length < 5000) fail(`still.png looks blank (${stillBytes.length} bytes)`);
    const initial = await page.evaluate(() => window.__worldLook.getStats());
    if (initial.motionLeft > 0 || initial.motion) fail(`piece still moving after 5 s: motionLeft=${initial.motionLeft}`);
    if (errors.length) fail(`page error(s): ${errors.join(' | ')}`);

    // API self-checks (parsers, loop, freshness, validation, no cap).
    const selftest = await page.evaluate(async () => {
      const mod = await import('./crystal-city.js');
      const out = [];
      const check = (name, cond) => { out.push({ name, ok: Boolean(cond) }); };

      const freshRow = mod.parsePageRow({ page: 'board', ageMin: 2, limitMin: 10 });
      check('parsePageRow fresh row', freshRow && freshRow.page === 'board' && freshRow.fresh === true && freshRow.remaining === 0.8);
      const staleRow = mod.parsePageRow({ page: 'docs', ageMin: 10, limitMin: 10 });
      check('parsePageRow boundary equal is stale', staleRow && staleRow.fresh === false && staleRow.remaining === 0);
      check('isFresh strict less than', mod.isFresh(9.99, 10) === true && mod.isFresh(10, 10) === false && mod.isFresh(11, 10) === false);
      check('freshnessOf clamps', mod.freshnessOf(15, 10) === 0 && mod.freshnessOf(-5, 10) === 1 && mod.freshnessOf(5, 10) === 0.5);
      const strRow = mod.parsePageRow({ page: 'queue', ageMin: '3', limitMin: '12' });
      check('parsePageRow numeric strings', strRow && strRow.ageMin === 3 && strRow.limitMin === 12 && strRow.fresh === true);
      check('parsePageRow rejects bad rows',
        mod.parsePageRow(null) === null &&
        mod.parsePageRow({ page: '', ageMin: 1, limitMin: 2 }) === null &&
        mod.parsePageRow({ page: 'x', ageMin: 'bad', limitMin: 2 }) === null &&
        mod.parsePageRow({ page: 'x', ageMin: 1, limitMin: 0 }) === null &&
        mod.parsePageRow({ page: 'x', ageMin: 1, limitMin: -4 }) === null &&
        mod.parsePageRow({ page: 'x', ageMin: true, limitMin: 2 }) === null);

      const big = Array.from({ length: 96 }, (_, i) => ({ page: `p${i}`, ageMin: i % 5, limitMin: 10 }));
      const parsedBig = mod.parsePageRows(big);
      check('no invented cap on page rows', parsedBig.accepted === 96 && parsedBig.rows.length === 96);
      const mixed = mod.parsePageRows([big[0], null, { page: 'bad', ageMin: 'x', limitMin: 3 }, { page: 'stale', ageMin: 20, limitMin: 10 }]);
      check('parsePageRows counts', mixed.raw === 4 && mixed.accepted === 2 && mixed.dropped === 1 && mixed.ignored === 1 &&
        mixed.fresh === 1 && mixed.stale === 1);

      const u = mod.latLonToUnit(0, 0);
      check('latLonToUnit (0,0)', Math.abs(u.x - 1) < 1e-9 && Math.abs(u.y) < 1e-9 && Math.abs(u.z) < 1e-9);
      const up = mod.latLonToUnit(90, 0);
      check('latLonToUnit (90,0)', Math.abs(up.y - 1) < 1e-9);

      let queued = [];
      let nextId = 1;
      let renders = 0;
      const loop = mod.createOnDemandLoop({
        render: () => { renders += 1; return false; },
        requestFrame: (cb) => { const id = nextId++; queued.push({ id, cb }); return id; },
        cancelFrame: (id) => { queued = queued.filter((q) => q.id !== id); },
      });
      loop.invalidate();
      loop.invalidate();
      const s1 = loop.stats();
      check('loop coalesces invalidations', s1.pending === true && s1.coalesced === 1 && queued.length === 1);
      const first = queued.shift();
      first.cb(1000);
      check('loop renders once and stops at rest', renders === 1 && loop.stats().pending === false && loop.framesRendered === 1);
      loop.setHidden(true);
      loop.invalidate();
      check('loop renders 0 while hidden', loop.stats().pending === false && queued.length === 0);
      loop.setHidden(false);
      check('loop catches up once when shown', loop.stats().pending === true && queued.length === 1);
      const catchUp = queued.shift();
      catchUp.cb(2000);
      check('loop hidden catch-up frame renders', renders === 2 && loop.stats().pending === false);
      loop.destroy();
      check('loop destroy makes invalidate a no-op', loop.invalidate() === false && queued.length === 0);
      return out;
    });
    for (const item of selftest) if (!item.ok) fail(`API self-check failed: ${item.name}`);

    // 2. Data changed twice through the demo buttons; picture must differ > 0.5 % each time.
    async function clickPreset(id) {
      await page.click(id);
      await page.waitForFunction(() => {
        const s = window.__worldLook.getStats();
        return s.motionLeft <= 0 && !window.__worldLook.onDemandStats().pending;
      }, null, { timeout: 10000 });
      await sleep(200);
      return page.screenshot({ fullPage: false });
    }
    const bytesB = await clickPreset('#preset-b');
    const statsB = await page.evaluate(() => window.__worldLook.getStats());
    const diffAB = pixelDiffFraction(stillBytes, bytesB);
    const bytesC = await clickPreset('#preset-c');
    const statsC = await page.evaluate(() => window.__worldLook.getStats());
    const diffBC = pixelDiffFraction(bytesB, bytesC);
    if (!(diffAB > MIN_DIFF_FRACTION)) fail(`data change 1 pixel diff ${(diffAB * 100).toFixed(3)}% <= 0.5%`);
    if (!(diffBC > MIN_DIFF_FRACTION)) fail(`data change 2 pixel diff ${(diffBC * 100).toFixed(3)}% <= 0.5%`);
    if (!(statsB.fresh < statsB.accepted && statsB.stale > 0)) fail(`preset B did not turn pages stale: ${JSON.stringify(statsB)}`);
    if (!(statsC.stale > statsB.stale && statsC.fresh < statsB.fresh)) fail(`preset C did not add stale pages: ${JSON.stringify(statsC)}`);
    if (errors.length) fail(`page error(s): ${errors.join(' | ')}`);

    // 3. Rest: 0 frames over 10 s once update() returns false.
    await page.evaluate(() => window.__worldLook.setMotion(false));
    await page.waitForFunction(() => {
      const s = window.__worldLook.getStats();
      return !s.motion && s.motionLeft <= 0 && !window.__worldLook.onDemandStats().pending;
    }, null, { timeout: 10000 });
    await sleep(100);
    const restBefore = await page.evaluate(() => ({
      frames: window.__worldLook.getFrames(),
      stats: window.__worldLook.onDemandStats(),
    }));
    await sleep(REST_MS);
    const restAfter = await page.evaluate(() => ({
      frames: window.__worldLook.getFrames(),
      stats: window.__worldLook.onDemandStats(),
    }));
    const restFrames = restAfter.frames - restBefore.frames;
    if (restFrames !== 0) fail(`expected 0 frames over 10 s at rest, got ${restFrames}`);
    if (restAfter.stats.pending !== false) fail('on-demand loop still has a pending frame at rest');

    // 4. Moving: 300 frames timed with gl.finish().
    const beforeTime = await page.evaluate(() => window.__worldLook.getStats().time);
    const moving = await page.evaluate((count) => window.__worldLook.benchmarkMoving(count), MOVING_FRAMES);
    if (!moving || moving.frames !== MOVING_FRAMES) fail(`benchmark did not run 300 frames (got ${moving && moving.frames})`);
    if (!Number.isFinite(moving.msPerFrame) || !(moving.msPerFrame > 0)) fail(`bad msPerFrame: ${JSON.stringify(moving.msPerFrame)}`);
    const piece = moving.stats;
    if (!piece || !(piece.triangles > 0)) fail(`piece triangles must be > 0: ${JSON.stringify(piece)}`);
    if (!(piece.drawCalls > 0)) fail(`piece draw calls must be > 0: ${JSON.stringify(piece.drawCalls)}`);
    if (piece.drawCalls !== 1) fail(`expected 1 piece draw call (one merged crystal cluster), got ${piece.drawCalls}`);
    if (!(piece.time > beforeTime + 4.5)) fail(`piece did not advance over 300 moving frames (${beforeTime} -> ${piece.time})`);

    // 5. Lifecycle: setData replaces without leaking meshes, dispose clears, no inbound data.
    const lifecycle = await page.evaluate(() => {
      const w = window.__worldLook;
      const initialMeshes = w.meshCount();
      w.setData(w.demoData());
      const replacedMeshes = w.meshCount();
      const replaced = w.getStats();
      w.setData([
        { page: 'alpha', ageMin: 1, limitMin: 10 },
        { page: 'beta', ageMin: 30, limitMin: 10 },
        { page: 'gamma', ageMin: 5, limitMin: 5 },
        null,
        { page: '', ageMin: 1, limitMin: 2 },
        { page: 'delta', ageMin: 'nope', limitMin: 2 },
      ]);
      const custom = w.getStats();
      const disposed = w.disposePiece();
      w.setData(w.demoData());
      const afterDispose = w.getStats();
      const afterUpdate = w.updatePiece(0.016);
      return {
        initialMeshes,
        replacedMeshes,
        replacedAccepted: replaced.accepted,
        customRaw: custom.raw,
        customAccepted: custom.accepted,
        customFresh: custom.fresh,
        customStale: custom.stale,
        customDropped: custom.dropped,
        customIgnored: custom.ignored,
        disposed,
        afterDisposeDestroyed: afterDispose.destroyed,
        afterDisposeMeshes: w.meshCount(),
        afterUpdate,
      };
    });
    if (lifecycle.initialMeshes !== lifecycle.replacedMeshes) fail(`setData leaked meshes: ${lifecycle.initialMeshes} -> ${lifecycle.replacedMeshes}`);
    if (lifecycle.initialMeshes !== 2) fail(`expected 2 scene meshes (sphere + piece), got ${lifecycle.initialMeshes}`);
    if (lifecycle.replacedAccepted !== 7) fail(`demo setData accepted ${lifecycle.replacedAccepted}, expected 7`);
    if (lifecycle.customRaw !== 6 || lifecycle.customAccepted !== 3 || lifecycle.customFresh !== 1 || lifecycle.customStale !== 2 ||
        lifecycle.customDropped !== 2 || lifecycle.customIgnored !== 1) {
      fail(`validation counts wrong: ${JSON.stringify(lifecycle)}`);
    }
    if (lifecycle.disposed.before !== 2 || lifecycle.disposed.after !== 1 || lifecycle.afterDisposeMeshes !== 1) {
      fail(`dispose did not remove piece mesh: ${JSON.stringify(lifecycle.disposed)} after=${lifecycle.afterDisposeMeshes}`);
    }
    if (!lifecycle.afterDisposeDestroyed) fail('piece.getStats() should report destroyed after dispose');
    if (lifecycle.afterUpdate !== false) fail('update() after dispose should return false');

    if (errors.length) fail(`page error(s): ${errors.join(' | ')}`);
    if (consoleErrors.length) fail(`console error(s): ${consoleErrors.join(' | ')}`);
    if (failedRequests.length) fail(`failed request(s): ${failedRequests.join(' | ')}`);

    console.log('L16 check — 1707x960 headless Chromium');
    console.log(`GL: ${gl.version} | ${gl.renderer}`);
    console.log(`page errors: ${errors.length}`);
    console.log(`still.png: ${size.width}x${size.height}, ${stillBytes.length} bytes (after ${STILL_WAIT_MS / 1000} s)`);
    console.log(`data change 1 (A->B): ${(diffAB * 100).toFixed(2)}% pixels differ (fresh=${statsB.fresh} stale=${statsB.stale})`);
    console.log(`data change 2 (B->C): ${(diffBC * 100).toFixed(2)}% pixels differ (fresh=${statsC.fresh} stale=${statsC.stale})`);
    console.log(`moving frames: ${moving.frames}, ${moving.msPerFrame.toFixed(3)} ms/frame (${moving.totalMs.toFixed(1)} ms total)`);
    console.log(`piece: pages=${piece.accepted} fresh=${piece.fresh} stale=${piece.stale} drawCalls=${piece.drawCalls} triangles=${piece.triangles}`);
    console.log(`scene at rest: drawCalls=${moving.stats.renderInfo.calls} triangles=${moving.stats.renderInfo.triangles} (with plain sphere)`);
    console.log(`frames at rest over 10 s: ${restFrames}`);
    console.log(`api self-checks: ${selftest.length} passed, lifecycle passed`);
    console.log('PASS world_look/L16-crystal-city-a');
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
