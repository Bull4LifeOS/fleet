#!/usr/bin/env node
/**
 * L19 Beacons check.
 *
 * Serves this folder on localhost, opens index.html in headless Chromium (Playwright)
 * at 1707x960 and checks the five brief requirements:
 *   1. no page error;
 *   2. still.png written after 5 s at 1707x960;
 *   3. the data is changed twice (by the demo's buttons) and the picture differs each
 *      time by more than 0.5 % of pixels;
 *   4. 0 frames over 10 s at rest once update() returns false;
 *   5. ms per frame over 300 frames while the piece moves.
 * It also runs the module's pure-helper and on-demand-loop self-checks, and the
 * setData/dispose lifecycle checks (no leaked meshes, validation counts, dispose clears).
 */
import http from 'node:http';
import { readFile } from 'node:fs/promises';
import { existsSync } from 'node:fs';
import path from 'node:path';
import { fileURLToPath, pathToFileURL } from 'node:url';
import { createRequire } from 'node:module';
import { inflateSync } from 'node:zlib';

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

/** Decode a non-interlaced 8-bit RGB/RGBA PNG to raw pixels (zlib only, no package). */
function decodePng(buf) {
  if (buf.length < 33) fail('PNG too short');
  const sig = [137, 80, 78, 71, 13, 10, 26, 10];
  for (let i = 0; i < sig.length; i++) if (buf[i] !== sig[i]) fail('not a PNG');
  let offset = 8;
  let width = 0;
  let height = 0;
  let bitDepth = 0;
  let colorType = 0;
  let interlace = 0;
  const idat = [];
  while (offset + 8 <= buf.length) {
    const length = buf.readUInt32BE(offset);
    const type = buf.toString('ascii', offset + 4, offset + 8);
    const start = offset + 8;
    const end = start + length;
    if (end + 4 > buf.length) fail('truncated PNG chunk');
    if (type === 'IHDR') {
      width = buf.readUInt32BE(start);
      height = buf.readUInt32BE(start + 4);
      bitDepth = buf[start + 8];
      colorType = buf[start + 9];
      interlace = buf[start + 12];
    } else if (type === 'IDAT') {
      idat.push(buf.subarray(start, end));
    } else if (type === 'IEND') {
      break;
    }
    offset = end + 4;
  }
  if (!width || !height) fail('PNG has no IHDR');
  if (bitDepth !== 8) fail(`unsupported PNG bit depth ${bitDepth}`);
  if (interlace !== 0) fail('interlaced PNG is not supported');
  const channels = colorType === 6 ? 4 : colorType === 2 ? 3 : 0;
  if (!channels) fail(`unsupported PNG colour type ${colorType}`);
  const raw = inflateSync(Buffer.concat(idat));
  const stride = width * channels;
  const expected = height * (stride + 1);
  if (raw.length !== expected) fail(`PNG data size ${raw.length}, expected ${expected}`);
  const pixels = Buffer.alloc(height * stride);
  for (let y = 0; y < height; y++) {
    const filter = raw[y * (stride + 1)];
    const line = raw.subarray(y * (stride + 1) + 1, (y + 1) * (stride + 1));
    const out = y * stride;
    const prev = (y - 1) * stride;
    for (let x = 0; x < stride; x++) {
      const a = x >= channels ? pixels[out + x - channels] : 0;
      const b = y > 0 ? pixels[prev + x] : 0;
      const c = x >= channels && y > 0 ? pixels[prev + x - channels] : 0;
      let value = line[x];
      if (filter === 1) value = (value + a) & 0xff;
      else if (filter === 2) value = (value + b) & 0xff;
      else if (filter === 3) value = (value + ((a + b) >> 1)) & 0xff;
      else if (filter === 4) {
        const p = a + b - c;
        const pa = Math.abs(p - a);
        const pb = Math.abs(p - b);
        const pc = Math.abs(p - c);
        const pred = pa <= pb && pa <= pc ? a : pb <= pc ? b : c;
        value = (value + pred) & 0xff;
      } else if (filter !== 0) {
        fail(`unsupported PNG filter ${filter}`);
      }
      pixels[out + x] = value;
    }
  }
  return { width, height, channels, data: pixels };
}

/** Fraction of pixels whose summed RGB delta exceeds threshold. */
function pixelDiffFraction(a, b, threshold = 18) {
  if (a.width !== b.width || a.height !== b.height) fail('pixel diff needs equal sizes');
  const total = a.width * a.height;
  let changed = 0;
  for (let i = 0; i < total; i++) {
    const ia = i * a.channels;
    const ib = i * b.channels;
    const delta = Math.abs(a.data[ia] - b.data[ib])
      + Math.abs(a.data[ia + 1] - b.data[ib + 1])
      + Math.abs(a.data[ia + 2] - b.data[ib + 2]);
    if (delta > threshold) changed += 1;
  }
  return changed / total;
}

const sleep = (ms) => new Promise((r) => setTimeout(r, ms));

async function waitSettled(page) {
  await page.waitForFunction(() => {
    const w = window.__worldLook;
    if (!w) return false;
    const s = w.getStats();
    return s.motionLeft <= 0 && !w.onDemandStats().pending;
  }, null, { timeout: 15000 });
  await sleep(150);
}

async function main() {
  const { chromium } = await loadPlaywright();
  const executablePath = findChrome();
  const { server, url } = await startServer();
  const errors = [];
  const consoleErrors = [];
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

    // 1. still.png after 5 s.
    await sleep(STILL_WAIT_MS);
    await page.screenshot({ path: STILL, fullPage: false });
    const stillBytes = await readFile(STILL);
    const size = pngSize(stillBytes);
    if (!size || size.width !== VIEWPORT.width || size.height !== VIEWPORT.height) {
      fail(`still.png must be 1707x960, got ${JSON.stringify(size)}`);
    }
    if (stillBytes.length < 5000) fail(`still.png looks blank (${stillBytes.length} bytes)`);
    const stillPixels = decodePng(stillBytes);

    // 2. Data changed twice by the demo's buttons; the picture must differ each time.
    const statsA = await page.evaluate(() => window.__worldLook.getStats());
    await page.click('#preset-healthy');
    await waitSettled(page);
    const shotB = await page.screenshot({ type: 'png' });
    const pixelsB = decodePng(shotB);
    const statsB = await page.evaluate(() => window.__worldLook.getStats());
    const diffAB = pixelDiffFraction(stillPixels, pixelsB);
    if (diffAB <= MIN_DIFF_FRACTION) {
      fail(`data change 1 (mixed -> healthy) changed ${(diffAB * 100).toFixed(2)} % of pixels, need > 0.5 %`);
    }
    if (statsB.beaconCount === statsA.beaconCount && statsB.okCount === statsA.okCount
      && statsB.downCount === statsA.downCount) {
      fail('data change 1 did not change the piece stats');
    }

    await page.click('#preset-outage');
    await waitSettled(page);
    const shotC = await page.screenshot({ type: 'png' });
    const pixelsC = decodePng(shotC);
    const statsC = await page.evaluate(() => window.__worldLook.getStats());
    const diffBC = pixelDiffFraction(pixelsB, pixelsC);
    if (diffBC <= MIN_DIFF_FRACTION) {
      fail(`data change 2 (healthy -> outage) changed ${(diffBC * 100).toFixed(2)} % of pixels, need > 0.5 %`);
    }
    if (statsC.beaconCount === statsB.beaconCount && statsC.downCount === statsB.downCount) {
      fail('data change 2 did not change the piece stats');
    }

    // 3. API self-checks: pure helpers and the on-demand loop.
    const selftest = await page.evaluate(async () => {
      const mod = await import('./beacons.js');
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
      const east = mod.latLonToUnit(0, 90);
      check('latLonToUnit (0,90)', Math.abs(east.z - 1) < 1e-9);

      check('beamLengthFor 0 is 0', mod.beamLengthFor(0) === 0 && mod.beamLengthFor(-5) === 0 && mod.beamLengthFor(NaN) === 0);
      const l1 = mod.beamLengthFor(1);
      const l10 = mod.beamLengthFor(10);
      const l100 = mod.beamLengthFor(100);
      const l1000 = mod.beamLengthFor(1000);
      const l10000 = mod.beamLengthFor(10000);
      check('beamLengthFor increases with calls per hour', l1 > 0 && l1 < l10 && l10 < l100 && l100 < l1000 && l1000 < l10000);
      check('beamLengthFor bounded by region budget', l10000 <= mod.BEAM_MAX + 1e-12 && l10000 === mod.BEAM_MAX);

      const hc = mod.HEALTH_COLORS;
      check('health colours distinct', new Set([hc.ok, hc.slow, hc.down]).size === 3);
      const ok = hc.ok, slow = hc.slow, down = hc.down;
      const r = (c) => (c >> 16) & 255, g = (c) => (c >> 8) & 255, b = (c) => c & 255;
      check('ok is green', g(ok) > r(ok) && g(ok) > b(ok));
      check('slow is amber', r(slow) > b(slow) && g(slow) > b(slow));
      check('down is red', r(down) > g(down) && r(down) > b(down));

      const parsed = mod.parseRows([
        { provider: 'a', health: 'ok', perHour: 10 },
        { provider: 'b', health: 'SLOW', perHour: '20' },
        { provider: 'a', health: 'down', perHour: 5 },
        null,
        { provider: '', health: 'ok', perHour: 1 },
        { provider: 'c', health: 'bad', perHour: 1 },
        { provider: 'd', health: 'ok', perHour: -1 },
      ]);
      check('parseRows counts', parsed.raw === 7 && parsed.accepted === 2 && parsed.dropped === 3 && parsed.ignored === 2);
      check('parseRows normalises health', parsed.rows.length === 2 && parsed.rows[1].provider === 'b' && parsed.rows[1].health === 'slow');
      check('parseRows last duplicate wins', parsed.rows[0].provider === 'a' && parsed.rows[0].health === 'down' && parsed.rows[0].perHour === 5);

      for (const count of [0, 1, 2, 5, 8, 12]) {
        const pts = mod.planPositions(count);
        const within = pts.length === count && pts.every((q) => Number.isFinite(q.x) && Number.isFinite(q.z)
          && Math.hypot(q.x, q.z) <= 0.03 + 1e-9);
        check(`planPositions(${count}) within region`, within);
      }
      const ring8 = mod.planPositions(8);
      let minGap = Infinity;
      for (let i = 0; i < ring8.length; i++) {
        for (let j = i + 1; j < ring8.length; j++) {
          minGap = Math.min(minGap, Math.hypot(ring8[i].x - ring8[j].x, ring8[i].z - ring8[j].z));
        }
      }
      check('planPositions(8) towers do not overlap', minGap >= 0.016);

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

      const api = window.__worldLook.api();
      check('addPiece returns setData/update/dispose', typeof api.setData === 'function' && typeof api.update === 'function' && typeof api.dispose === 'function');
      return out;
    });
    for (const item of selftest) if (!item.ok) fail(`API self-check failed: ${item.name}`);
    if (errors.length) fail(`page error(s): ${errors.join(' | ')}`);

    // 4. Moving: 300 frames through the loop's render path, timed with gl.finish().
    const beforeTime = await page.evaluate(() => window.__worldLook.getStats().time);
    const moving = await page.evaluate((count) => window.__worldLook.benchmarkMoving(count), MOVING_FRAMES);
    if (!moving || moving.frames !== MOVING_FRAMES) fail(`benchmark did not run ${MOVING_FRAMES} frames (got ${moving && moving.frames})`);
    if (!Number.isFinite(moving.msPerFrame) || !(moving.msPerFrame > 0)) fail(`bad msPerFrame: ${JSON.stringify(moving.msPerFrame)}`);
    const piece = moving.stats;
    if (!piece || !(piece.triangles > 0)) fail(`piece triangles must be > 0: ${JSON.stringify(piece)}`);
    if (!(piece.drawCalls > 0)) fail(`piece draw calls must be > 0: ${JSON.stringify(piece.drawCalls)}`);
    if (piece.beaconCount !== statsC.beaconCount) fail(`benchmark beacon count ${piece.beaconCount} != data count ${statsC.beaconCount}`);
    if (!(piece.time > beforeTime + 4.5)) fail(`piece did not advance over 300 moving frames (${beforeTime} -> ${piece.time})`);

    // 5. Rest: 0 frames over 10 s once update() returns false.
    await page.evaluate(() => window.__worldLook.setMotion(false));
    await page.evaluate(() => window.__worldLook.getStats());
    await page.waitForFunction(() => {
      const w = window.__worldLook;
      const s = w.getStats();
      return s.motionLeft <= 0 && !w.onDemandStats().pending;
    }, null, { timeout: 10000 });
    await sleep(100);
    const restUpdate = await page.evaluate(() => window.__worldLook.probeUpdate(1 / 60));
    if (restUpdate !== false) fail(`update() should return false at rest, got ${restUpdate}`);
    const restBefore = await page.evaluate(() => window.__worldLook.getFrames());
    await sleep(REST_MS);
    const restAfter = await page.evaluate(() => window.__worldLook.getFrames());
    const restFrames = restAfter - restBefore;
    if (restFrames !== 0) fail(`expected 0 frames over 10 s at rest, got ${restFrames}`);

    // 6. Lifecycle: setData replacement does not leak meshes; validation counts; dispose clears.
    const lifecycle = await page.evaluate(() => {
      const w = window.__worldLook;
      const initialMeshes = w.meshCount();
      w.setData(w.demoData());
      const replacedMeshes = w.meshCount();
      const replacedStats = w.getStats();
      w.setData([
        { provider: 'x', health: 'ok', perHour: 10 },
        { provider: 'y', health: 'slow', perHour: 20 },
        { provider: 'x', health: 'down', perHour: 5 },
        null,
        {},
        { provider: 'z', health: 'bad', perHour: 1 },
      ]);
      const customStats = w.getStats();
      const disposed = w.disposePiece();
      w.setData(w.demoData());
      const afterDispose = w.getStats();
      return {
        initialMeshes,
        replacedMeshes,
        replacedAccepted: replacedStats.accepted,
        customAccepted: customStats.accepted,
        customDropped: customStats.dropped,
        customIgnored: customStats.ignored,
        customRaw: customStats.raw,
        disposed,
        afterDisposeDestroyed: afterDispose.destroyed,
        afterDisposeMeshes: w.meshCount(),
      };
    });
    if (lifecycle.initialMeshes !== lifecycle.replacedMeshes) {
      fail(`setData leaked meshes: ${lifecycle.initialMeshes} -> ${lifecycle.replacedMeshes}`);
    }
    if (lifecycle.replacedAccepted !== 5) fail(`demo setData accepted ${lifecycle.replacedAccepted}, expected 5`);
    if (lifecycle.customAccepted !== 2 || lifecycle.customDropped !== 2 || lifecycle.customIgnored !== 2 || lifecycle.customRaw !== 6) {
      fail(`validation counts wrong: ${JSON.stringify(lifecycle)}`);
    }
    if (!lifecycle.disposed || lifecycle.disposed.after !== 1 || lifecycle.afterDisposeMeshes !== 1) {
      fail(`dispose did not remove piece meshes: ${JSON.stringify(lifecycle.disposed)} after=${lifecycle.afterDisposeMeshes}`);
    }
    if (!lifecycle.afterDisposeDestroyed) fail('piece.getStats() should report destroyed after dispose');

    if (errors.length) fail(`page error(s): ${errors.join(' | ')}`);
    if (consoleErrors.length) fail(`console error(s): ${consoleErrors.join(' | ')}`);

    console.log('L19 check — 1707x960 headless Chromium');
    console.log(`GL: ${gl.version} | ${gl.renderer}`);
    console.log(`page errors: ${errors.length}`);
    console.log(`still.png: ${size.width}x${size.height}, ${stillBytes.length} bytes`);
    console.log(`data change 1 (mixed -> healthy): ${(diffAB * 100).toFixed(2)} % pixels differ (${statsA.beaconCount} -> ${statsB.beaconCount} lighthouses)`);
    console.log(`data change 2 (healthy -> outage): ${(diffBC * 100).toFixed(2)} % pixels differ (${statsB.beaconCount} -> ${statsC.beaconCount} lighthouses)`);
    console.log(`moving frames: ${moving.frames}, ${moving.msPerFrame.toFixed(3)} ms/frame (${moving.totalMs.toFixed(1)} ms total)`);
    console.log(`piece: lighthouses=${piece.beaconCount} ok=${piece.okCount} slow=${piece.slowCount} down=${piece.downCount} drawCalls=${piece.drawCalls} triangles=${piece.triangles}`);
    console.log(`frames at rest over 10 s: ${restFrames}`);
    console.log(`api self-checks: ${selftest.length} passed, lifecycle passed`);
    console.log('PASS world_look/L19-beacons-git40');
    process.exitCode = 0;
  } catch (err) {
    console.error(`FAIL: ${err && err.message ? err.message : err}`);
    if (errors.length) console.error(`page errors: ${errors.join(' | ')}`);
    if (consoleErrors.length) console.error(`console errors: ${consoleErrors.join(' | ')}`);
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
