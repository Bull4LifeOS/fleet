#!/usr/bin/env node
/**
 * Headless check for world_look/L7-belt-moons-beacons.
 *
 * Serves this folder on localhost, opens index.html in headless Chromium at 1707x960
 * and checks: no page error, still.png after 5 s at 1707x960, 0 frames over 10 s at
 * rest after setData settles, ms per frame over 300 moving frames, and the module's
 * API self-checks (parsers, on-demand loop, validation, setData replacement without
 * leaked meshes, lite toggle, dispose).
 */
import http from 'node:http';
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

    // GL identity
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
    if (restScene.meshCount !== 11) fail(`expected 11 scene meshes, got ${restScene.meshCount}`);
    if (restScene.renderInfo.calls !== 11) fail(`expected 11 scene draw calls at rest, got ${restScene.renderInfo.calls}`);
    if (errors.length) fail(`page error(s): ${errors.join(' | ')}`);

    // API self-checks: parsers, on-demand loop, validation, lifecycle.
    const selftest = await page.evaluate(async () => {
      const mod = await import('./piece.js');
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
    if (piece.beltCount !== 1500 || piece.moonCount !== 3 || piece.beaconCount !== 3) {
      fail(`unexpected piece counts: belt=${piece.beltCount} moons=${piece.moonCount} beacons=${piece.beaconCount}`);
    }
    if (piece.drawCalls !== 10) fail(`expected 10 piece draw calls, got ${piece.drawCalls}`);
    if (!(piece.time > beforeTime + 4.5)) fail(`piece did not advance over 300 moving frames (${beforeTime} -> ${piece.time})`);
    if (errors.length) fail(`page error(s): ${errors.join(' | ')}`);

    // rest: 0 frames over 10 s (wait for the settle window to finish first)
    await page.evaluate(() => window.__worldLook.setMotion(false));
    await page.waitForFunction(() => {
      const s = window.__worldLook.getStats();
      return s.motionLeft <= 0 && !window.__worldLook.onDemandStats().pending;
    }, null, { timeout: 10000 });
    await sleep(100);
    const restBefore = await page.evaluate(() => window.__worldLook.getFrames());
    await sleep(10000);
    const restAfter = await page.evaluate(() => window.__worldLook.getFrames());
    const restFrames = restAfter - restBefore;
    if (restFrames !== 0) fail(`expected 0 frames over 10 s at rest, got ${restFrames}`);

    // lifecycle: setData replacement does not leak meshes; lite halves belt; dispose clears.
    const lifecycle = await page.evaluate(() => {
      const w = window.__worldLook;
      const initialMeshes = w.meshCount();
      w.setData(w.demoData());
      const replacedMeshes = w.meshCount();
      const replacedStats = w.getStats();
      w.setData([
        { kind: 'belt', count: 120, seed: 3 },
        { kind: 'moon', lat: 10, lon: 20 },
        { kind: 'beacon', lat: 5, lon: 15 },
        { kind: 'unknown' },
        null,
        { kind: 'beacon', lat: 'bad', lon: 0 },
        { kind: 'moon', orbitRadius: 'abc' },
      ]);
      const customStats = w.getStats();
      const liteOn = w.setLite(true);
      const liteStats = w.getStats();
      const liteOff = w.setLite(false);
      const backStats = w.getStats();
      const disposed = w.disposePiece();
      w.setData(w.demoData());
      const afterDispose = w.getStats();
      return {
        initialMeshes,
        replacedMeshes,
        replacedAccepted: replacedStats.accepted,
        customAccepted: customStats.accepted,
        customIgnored: customStats.ignored,
        customDropped: customStats.dropped,
        customRaw: customStats.raw,
        liteOn,
        liteCount: liteStats.beltCount,
        liteOff,
        backCount: backStats.beltCount,
        disposed,
        afterDisposeDestroyed: afterDispose.destroyed,
        afterDisposeMeshes: w.meshCount(),
      };
    });
    if (lifecycle.initialMeshes !== lifecycle.replacedMeshes) {
      fail(`setData leaked meshes: ${lifecycle.initialMeshes} -> ${lifecycle.replacedMeshes}`);
    }
    if (lifecycle.initialMeshes !== 11) fail(`expected 11 scene meshes (sphere+piece), got ${lifecycle.initialMeshes}`);
    if (lifecycle.replacedAccepted !== 7) fail(`demo setData accepted ${lifecycle.replacedAccepted}, expected 7`);
    if (lifecycle.customAccepted !== 3 || lifecycle.customIgnored !== 2 || lifecycle.customDropped !== 2 || lifecycle.customRaw !== 7) {
      fail(`validation counts wrong: ${JSON.stringify(lifecycle)}`);
    }
    if (!lifecycle.liteOn || lifecycle.liteCount !== 60 || lifecycle.liteOff || lifecycle.backCount !== 120) {
      fail(`lite toggle wrong: ${JSON.stringify(lifecycle)}`);
    }
    if (lifecycle.disposed.before !== 5 || lifecycle.disposed.after !== 1 || lifecycle.afterDisposeMeshes !== 1) {
      fail(`dispose did not remove piece meshes: ${JSON.stringify(lifecycle.disposed)} after=${lifecycle.afterDisposeMeshes}`);
    }
    if (!lifecycle.afterDisposeDestroyed) fail('piece.getStats() should report destroyed after dispose');

    if (errors.length) fail(`page error(s): ${errors.join(' | ')}`);
    if (consoleErrors.length) fail(`console error(s): ${consoleErrors.join(' | ')}`);

    console.log('L7 check — 1707x960 headless Chromium');
    console.log(`GL: ${gl.version} | ${gl.renderer}`);
    console.log(`page errors: ${errors.length}`);
    console.log(`failed requests: ${failedRequests.length}`);
    console.log(`still.png: ${size.width}x${size.height}, ${stillBytes.length} bytes`);
    console.log(`moving frames: ${moving.frames}, ${moving.msPerFrame.toFixed(3)} ms/frame (${moving.totalMs.toFixed(1)} ms total)`);
    console.log(`piece: rocks=${piece.beltCount} moons=${piece.moonCount} beacons=${piece.beaconCount} drawCalls=${piece.drawCalls} triangles=${piece.triangles}`);
    console.log(`scene at rest: drawCalls=${restScene.renderInfo.calls} triangles=${restScene.renderInfo.triangles} (with plain sphere)`);
    console.log(`frames at rest over 10 s: ${restFrames}`);
    console.log(`api self-checks: ${selftest.length} passed, lifecycle passed`);
    console.log('PASS world_look/L7-belt-moons-beacons');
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
