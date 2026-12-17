#!/usr/bin/env node
/**
 * Headless check for world_look/L16-crystal-city-b.
 *
 * Serves this folder on localhost, opens index.html in headless Chromium at 1707x960
 * and checks: no page error; still.png after 5 s at 1707x960; the data changed twice
 * through the demo buttons with a pixel diff over 0.5 % each time; 0 frames over 10 s at
 * rest once update() returns false; ms per frame over 300 moving frames; and the module's
 * API self-checks (parsers, on-demand loop, row validation, facet counts, setData
 * replacement without leaked meshes, dispose).
 */
import http from 'node:http';
import { readFile } from 'node:fs/promises';
import { existsSync } from 'node:fs';
import { inflateSync } from 'node:zlib';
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

/** Minimal PNG reader (8-bit RGB/RGBA, non-interlaced) for screenshot pixel diffs. */
function decodePng(buf) {
  const sig = [137, 80, 78, 71, 13, 10, 26, 10];
  if (buf.length < 33) fail('PNG too short');
  for (let i = 0; i < sig.length; i++) if (buf[i] !== sig[i]) fail('bad PNG signature');
  let offset = 8;
  let width = 0;
  let height = 0;
  let bitDepth = 0;
  let colorType = 0;
  let interlace = 0;
  const idat = [];
  while (offset + 12 <= buf.length) {
    const len = buf.readUInt32BE(offset);
    const type = buf.toString('ascii', offset + 4, offset + 8);
    const data = buf.subarray(offset + 8, offset + 8 + len);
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
  if (bitDepth !== 8 || interlace !== 0 || (colorType !== 6 && colorType !== 2)) {
    fail(`unsupported PNG format (depth=${bitDepth} color=${colorType} interlace=${interlace})`);
  }
  const channels = colorType === 6 ? 4 : 3;
  const raw = inflateSync(Buffer.concat(idat));
  const stride = width * channels;
  if (raw.length < (stride + 1) * height) fail('truncated PNG data');
  const out = Buffer.alloc(stride * height);
  let pos = 0;
  for (let y = 0; y < height; y++) {
    const filter = raw[pos++];
    const row = raw.subarray(pos, pos + stride);
    pos += stride;
    const dst = out.subarray(y * stride, (y + 1) * stride);
    const prev = y > 0 ? out.subarray((y - 1) * stride, y * stride) : null;
    for (let x = 0; x < stride; x++) {
      const a = x >= channels ? dst[x - channels] : 0;
      const b = prev ? prev[x] : 0;
      const c = prev && x >= channels ? prev[x - channels] : 0;
      let val = row[x];
      if (filter === 1) val += a;
      else if (filter === 2) val += b;
      else if (filter === 3) val += (a + b) >> 1;
      else if (filter === 4) {
        const p = a + b - c;
        const pa = Math.abs(p - a);
        const pb = Math.abs(p - b);
        const pc = Math.abs(p - c);
        val += pa <= pb && pa <= pc ? a : pb <= pc ? b : c;
      } else if (filter !== 0) {
        fail(`bad PNG filter ${filter}`);
      }
      dst[x] = val & 255;
    }
  }
  return { width, height, channels, data: out };
}

/** Fraction of pixels whose max RGB channel difference exceeds `threshold`. */
function pixelDiffRatio(bufA, bufB, threshold = 12) {
  const a = decodePng(bufA);
  const b = decodePng(bufB);
  if (a.width !== b.width || a.height !== b.height) fail('screenshot sizes differ');
  const total = a.width * a.height;
  let changed = 0;
  for (let y = 0; y < a.height; y++) {
    for (let x = 0; x < a.width; x++) {
      const ia = y * a.width * a.channels + x * a.channels;
      const ib = y * b.width * b.channels + x * b.channels;
      const dr = Math.abs(a.data[ia] - b.data[ib]);
      const dg = Math.abs(a.data[ia + 1] - b.data[ib + 1]);
      const db = Math.abs(a.data[ia + 2] - b.data[ib + 2]);
      if (dr > threshold || dg > threshold || db > threshold) changed++;
    }
  }
  return changed / total;
}

const sleep = (ms) => new Promise((r) => setTimeout(r, ms));

async function waitForSettle(page) {
  await page.waitForFunction(() => {
    const w = window.__worldLook;
    const s = w.getStats();
    return s.motionLeft <= 0 && !w.onDemandStats().pending;
  }, null, { timeout: 15000 });
  await sleep(120);
}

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
    let rejectOnError;
    const pageErrorSignal = new Promise((_, reject) => { rejectOnError = reject; });
    page.on('pageerror', (err) => {
      const text = String((err && err.stack) || err);
      errors.push(text);
      if (rejectOnError) rejectOnError(new Error(`page error: ${text}`));
    });
    page.on('console', (msg) => { if (msg.type() === 'error') consoleErrors.push(msg.text()); });
    page.on('requestfailed', (req) => { failedRequests.push(`${req.url()} (${req.failure() ? req.failure().errorText : 'failed'})`); });

    const response = await page.goto(url, { waitUntil: 'load', timeout: 60000 });
    if (!response || !response.ok()) fail(`index.html failed to load (status ${response ? response.status() : 'none'})`);
    await Promise.race([
      page.waitForFunction(() => window.__worldLook && window.__worldLook.ready === true, null, { timeout: 60000 }),
      pageErrorSignal,
    ]);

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

    // still.png after 5 s (the piece settles, then the on-demand loop stops)
    await sleep(5000);
    await page.screenshot({ path: STILL, fullPage: false });
    const stillBytes = await readFile(STILL);
    const size = pngSize(stillBytes);
    if (!size || size.width !== 1707 || size.height !== 960) fail(`still.png must be 1707x960, got ${JSON.stringify(size)}`);
    if (stillBytes.length < 5000) fail(`still.png looks blank (${stillBytes.length} bytes)`);
    const restScene = await page.evaluate(() => window.__worldLook.getStats());
    if (!(restScene.triangles > 0) || !(restScene.drawCalls > 0)) fail(`piece must draw geometry: ${JSON.stringify(restScene)}`);
    if (errors.length) fail(`page error(s): ${errors.join(' | ')}`);

    // Data changed twice through the demo buttons; the picture must differ each time.
    await page.click('#btn-all-fresh');
    await waitForSettle(page);
    const freshState = await page.evaluate(() => window.__worldLook.getStats());
    if (freshState.pageCount !== 8 || freshState.freshCount !== 8 || freshState.staleCount !== 0) {
      fail(`all-fresh button did not set all pages fresh: ${JSON.stringify(freshState)}`);
    }
    const shotFresh = await page.screenshot({ fullPage: false });
    const diff1 = pixelDiffRatio(stillBytes, shotFresh);
    if (!(diff1 > 0.005)) fail(`first data change changed only ${(diff1 * 100).toFixed(3)}% of pixels (need > 0.5%)`);

    await page.click('#btn-all-stale');
    await waitForSettle(page);
    const staleState = await page.evaluate(() => window.__worldLook.getStats());
    if (staleState.pageCount !== 8 || staleState.freshCount !== 0 || staleState.staleCount !== 8) {
      fail(`all-stale button did not set all pages stale: ${JSON.stringify(staleState)}`);
    }
    const shotStale = await page.screenshot({ fullPage: false });
    const diff2 = pixelDiffRatio(shotFresh, shotStale);
    if (!(diff2 > 0.005)) fail(`second data change changed only ${(diff2 * 100).toFixed(3)}% of pixels (need > 0.5%)`);
    if (errors.length) fail(`page error(s): ${errors.join(' | ')}`);

    // API self-checks: parsers, row validation, on-demand loop.
    const selftest = await page.evaluate(async () => {
      const mod = await import('./crystal-city.js');
      const out = [];
      const check = (name, cond) => { out.push({ name, ok: Boolean(cond) }); };
      const p = mod.parseLatLon({ lat: '10', lon: '20' });
      check('parseLatLon numeric strings', p && p.lat === 10 && p.lon === 20);
      check('parseLatLon rejects bad input', mod.parseLatLon({ lat: 'x', lon: 0 }) === null && mod.parseLatLon(null) === null);
      check('parseLatLon clamps lat', mod.parseLatLon({ lat: 120, lon: 5 }).lat === 90);
      const u = mod.latLonToUnit(0, 0);
      check('latLonToUnit (0,0)', Math.abs(u.x - 1) < 1e-9 && Math.abs(u.y) < 1e-9 && Math.abs(u.z) < 1e-9);
      const up = mod.latLonToUnit(90, 0);
      check('latLonToUnit (90,0)', Math.abs(up.y - 1) < 1e-9);

      const norm = mod.normalizePageRows([
        { page: 'home', ageMin: 2, limitMin: 15 },
        { page: 'limit', ageMin: 15, limitMin: 15 },
        { page: 'over', ageMin: 30, limitMin: 15 },
        { page: 'neg', ageMin: -3, limitMin: 10 },
        { page: 'bad-limit', ageMin: 1, limitMin: 0 },
        { page: '', ageMin: 1, limitMin: 5 },
        { page: 'x', ageMin: 'abc', limitMin: 5 },
        null,
        'nope',
      ]);
      check('normalizePageRows counts', norm.raw === 9 && norm.accepted === 4 && norm.dropped === 3 && norm.ignored === 2);
      check('normalizePageRows boundary stale at limit', norm.rows[1].fresh === false && norm.rows[0].fresh === true);
      check('normalizePageRows clamps negative age', norm.rows[3].ageMin === 0 && norm.rows[3].fresh === true);
      check('normalizePageRows crack scales with staleness', norm.rows[0].crack === 0 && norm.rows[1].crack > 0.5 && norm.rows[1].crack < 1 && norm.rows[2].crack === 1);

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

    // moving: 300 frames
    const beforeTime = await page.evaluate(() => window.__worldLook.getStats().time);
    const moving = await page.evaluate(() => window.__worldLook.benchmarkMoving(300));
    if (!moving || moving.frames !== 300) fail(`benchmark did not run 300 frames (got ${moving && moving.frames})`);
    if (!Number.isFinite(moving.msPerFrame) || !(moving.msPerFrame > 0)) fail(`bad msPerFrame: ${JSON.stringify(moving.msPerFrame)}`);
    const piece = moving.stats && moving.stats;
    if (!piece || !(piece.triangles > 0)) fail(`piece triangles must be > 0: ${JSON.stringify(piece)}`);
    if (!(piece.drawCalls > 0)) fail(`piece draw calls must be > 0: ${JSON.stringify(piece.drawCalls)}`);
    if (piece.pageCount !== 8 || piece.freshCount !== 0 || piece.staleCount !== 8) {
      fail(`unexpected piece counts: pages=${piece.pageCount} fresh=${piece.freshCount} stale=${piece.staleCount}`);
    }
    if (piece.drawCalls !== 3) fail(`expected 3 piece draw calls, got ${piece.drawCalls}`);
    if (!(piece.time > beforeTime + 4.5)) fail(`piece did not advance over 300 moving frames (${beforeTime} -> ${piece.time})`);
    if (errors.length) fail(`page error(s): ${errors.join(' | ')}`);

    // rest: 0 frames over 10 s once update() returns false
    await page.evaluate(() => window.__worldLook.setMotion(false));
    await page.waitForFunction(() => {
      const s = window.__worldLook.getStats();
      return s.motionLeft <= 0 && !window.__worldLook.onDemandStats().pending;
    }, null, { timeout: 10000 });
    const atRest = await page.evaluate(() => window.__worldLook.update(0.016));
    if (atRest !== false) fail(`update() must return false at rest, got ${JSON.stringify(atRest)}`);
    await sleep(100);
    const restBefore = await page.evaluate(() => window.__worldLook.getFrames());
    await sleep(10000);
    const restAfter = await page.evaluate(() => window.__worldLook.getFrames());
    const restFrames = restAfter - restBefore;
    if (restFrames !== 0) fail(`expected 0 frames over 10 s at rest, got ${restFrames}`);

    // lifecycle: setData replacement does not leak meshes; dispose clears the piece.
    const lifecycle = await page.evaluate(() => {
      const w = window.__worldLook;
      const initialMeshes = w.meshCount();
      const demo = w.demoData();
      w.setData(demo);
      const replacedMeshes = w.meshCount();
      const replacedStats = w.getStats();
      w.setData([
        { page: 'one', ageMin: 1, limitMin: 5 },
        { page: 'two', ageMin: 9, limitMin: 5 },
        { page: 'bad', ageMin: 1, limitMin: 0 },
        null,
      ]);
      const customStats = w.getStats();
      const customMeshes = w.meshCount();
      w.setData(demo);
      const restoredStats = w.getStats();
      const disposed = w.disposePiece();
      w.setData(demo);
      const afterDispose = w.getStats();
      return {
        initialMeshes,
        replacedMeshes,
        replacedAccepted: replacedStats.accepted,
        customAccepted: customStats.accepted,
        customDropped: customStats.dropped,
        customIgnored: customStats.ignored,
        customRaw: customStats.raw,
        customFresh: customStats.freshCount,
        customStale: customStats.staleCount,
        customPages: customStats.pageCount,
        customMeshes,
        restoredPages: restoredStats.pageCount,
        disposed,
        afterDisposeDestroyed: afterDispose.destroyed,
        afterDisposeMeshes: w.meshCount(),
      };
    });
    if (lifecycle.initialMeshes !== 4 || lifecycle.replacedMeshes !== 4) {
      fail(`expected 4 scene meshes (plain sphere + 3 piece meshes), got ${lifecycle.initialMeshes} -> ${lifecycle.replacedMeshes}`);
    }
    if (lifecycle.replacedAccepted !== 8) fail(`demo setData accepted ${lifecycle.replacedAccepted}, expected 8`);
    if (lifecycle.customAccepted !== 2 || lifecycle.customDropped !== 1 || lifecycle.customIgnored !== 1 || lifecycle.customRaw !== 4) {
      fail(`validation counts wrong: ${JSON.stringify(lifecycle)}`);
    }
    if (lifecycle.customPages !== 2 || lifecycle.customFresh !== 1 || lifecycle.customStale !== 1) {
      fail(`custom facet counts wrong: ${JSON.stringify(lifecycle)}`);
    }
    if (lifecycle.customMeshes !== 4) fail(`setData with 2 pages leaked meshes: ${lifecycle.customMeshes}`);
    if (lifecycle.restoredPages !== 8) fail(`restoring demo data gave ${lifecycle.restoredPages} pages`);
    if (lifecycle.disposed.before !== 2 || lifecycle.disposed.after !== 1 || lifecycle.afterDisposeMeshes !== 1) {
      fail(`dispose did not remove piece meshes: ${JSON.stringify(lifecycle.disposed)} after=${lifecycle.afterDisposeMeshes}`);
    }
    if (!lifecycle.afterDisposeDestroyed) fail('piece.getStats() should report destroyed after dispose');

    if (errors.length) fail(`page error(s): ${errors.join(' | ')}`);
    if (consoleErrors.length) fail(`console error(s): ${consoleErrors.join(' | ')}`);

    console.log('L16 check — 1707x960 headless Chromium');
    console.log(`GL: ${gl.version} | ${gl.renderer}`);
    console.log(`page errors: ${errors.length}`);
    console.log(`failed requests: ${failedRequests.length}`);
    console.log(`still.png: ${size.width}x${size.height}, ${stillBytes.length} bytes`);
    console.log(`pixel diff 1 (mixed -> all fresh): ${(diff1 * 100).toFixed(2)}% (threshold 0.50%)`);
    console.log(`pixel diff 2 (all fresh -> all stale): ${(diff2 * 100).toFixed(2)}% (threshold 0.50%)`);
    console.log(`moving frames: ${moving.frames}, ${moving.msPerFrame.toFixed(3)} ms/frame (${moving.totalMs.toFixed(1)} ms total)`);
    console.log(`piece: pages=${piece.pageCount} fresh=${piece.freshCount} stale=${piece.staleCount} drawCalls=${piece.drawCalls} triangles=${piece.triangles}`);
    console.log(`scene at rest: drawCalls=${restScene.renderInfo.calls} triangles=${restScene.renderInfo.triangles} (with plain sphere)`);
    console.log(`frames at rest over 10 s: ${restFrames}`);
    console.log(`api self-checks: ${selftest.length} passed, lifecycle passed`);
    console.log('PASS world_look/L16-crystal-city-b');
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
