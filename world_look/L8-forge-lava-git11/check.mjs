#!/usr/bin/env node
// L8 Forge lava check: opens index.html in headless Chromium (Playwright) at
// 1707x960 and verifies the five required outcomes plus the module's pure helpers
// and lifecycle.
//  1. no page error (or console error);
//  2. still.png written after 5 s at 1707x960;
//  3. the data changes twice through the demo buttons and the picture differs by
//     over 0.5 % of pixels each time (screenshots decoded and compared pixel by pixel);
//  4. 0 rendered frames over 10 s at rest once update() returns false;
//  5. ms per frame over 300 moving frames while the piece moves.
// It also checks heat -> brightness/flow speed, smoke columns = min(jobs, 8), the
// on-demand loop, and that dispose() removes the piece and makes update() false.
import http from 'node:http';
import { readFile } from 'node:fs/promises';
import { existsSync } from 'node:fs';
import path from 'node:path';
import { fileURLToPath, pathToFileURL } from 'node:url';
import { createRequire } from 'node:module';
import zlib from 'node:zlib';

const HERE = path.dirname(fileURLToPath(import.meta.url));
const REPO = path.resolve(HERE, '..', '..');
const STILL = path.join(HERE, 'still.png');
const VIEWPORT = { width: 1707, height: 960 };
const STILL_WAIT_MS = 5000;
const REST_MS = 10000;
const MOVING_FRAMES = 300;
const PIXEL_CHANNEL_DELTA = 8;
const MIN_CHANGED_FRACTION = 0.005;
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

/** Decode an 8-bit RGB/RGBA non-interlaced PNG into an RGB byte buffer. */
function decodePng(buf) {
  const size = pngSize(buf);
  if (!size) fail('not a PNG');
  let pos = 8;
  let width = 0;
  let height = 0;
  let bitDepth = 0;
  let colorType = 0;
  let interlace = 0;
  const idat = [];
  while (pos + 8 <= buf.length) {
    const length = buf.readUInt32BE(pos);
    const type = buf.toString('ascii', pos + 4, pos + 8);
    const data = buf.subarray(pos + 8, pos + 8 + length);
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
    pos += 12 + length;
  }
  if (bitDepth !== 8 || (colorType !== 2 && colorType !== 6) || interlace !== 0) {
    fail(`unsupported PNG format bitDepth=${bitDepth} colorType=${colorType} interlace=${interlace}`);
  }
  const channels = colorType === 6 ? 4 : 3;
  const stride = width * channels;
  const raw = zlib.inflateSync(Buffer.concat(idat));
  const rgb = Buffer.alloc(width * height * 3);
  let prev = Buffer.alloc(stride);
  let cur = Buffer.alloc(stride);
  let p = 0;
  for (let y = 0; y < height; y++) {
    const filter = raw[p++];
    for (let x = 0; x < stride; x++) {
      const value = raw[p++];
      const left = x >= channels ? cur[x - channels] : 0;
      const up = prev[x];
      const upLeft = x >= channels ? prev[x - channels] : 0;
      let decoded;
      if (filter === 0) decoded = value;
      else if (filter === 1) decoded = value + left;
      else if (filter === 2) decoded = value + up;
      else if (filter === 3) decoded = value + ((left + up) >> 1);
      else if (filter === 4) {
        const pa = Math.abs(up - upLeft);
        const pb = Math.abs(left - upLeft);
        const pc = Math.abs(left + up - 2 * upLeft);
        decoded = value + (pa <= pb && pa <= pc ? left : pb <= pc ? up : upLeft);
      } else {
        fail(`bad PNG filter ${filter} at row ${y}`);
      }
      cur[x] = decoded & 0xff;
      const channel = x % channels;
      if (channel < 3) rgb[(y * width + (x - channel) / channels) * 3 + channel] = cur[x];
    }
    const swap = prev;
    prev = cur;
    cur = swap;
  }
  return { width, height, rgb };
}

/** Fraction of pixels whose largest RGB channel difference exceeds the delta. */
function diffFraction(a, b) {
  if (a.width !== b.width || a.height !== b.height) fail('screenshot dimensions differ');
  const total = a.width * a.height;
  let changed = 0;
  for (let i = 0; i < total; i++) {
    const k = i * 3;
    const dr = Math.abs(a.rgb[k] - b.rgb[k]);
    const dg = Math.abs(a.rgb[k + 1] - b.rgb[k + 1]);
    const db = Math.abs(a.rgb[k + 2] - b.rgb[k + 2]);
    if (Math.max(dr, dg, db) > PIXEL_CHANNEL_DELTA) changed++;
  }
  return { fraction: changed / total, changed, total };
}

const sleep = (ms) => new Promise((r) => setTimeout(r, ms));

async function waitRest(page, timeout = 15000) {
  await page.waitForFunction(() => {
    const w = window.__worldLook;
    if (!w) return false;
    const s = w.getStats();
    return !s.motion && (s.motionLeft || 0) <= 0 && !w.onDemandStats().pending;
  }, null, { timeout });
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
        '--ignore-gpu-blocklist',
        '--enable-unsafe-swiftshader',
        '--use-gl=angle',
        '--use-angle=swiftshader',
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

    // 2. still.png after 5 s at 1707x960.
    await sleep(STILL_WAIT_MS);
    await page.screenshot({ path: STILL, fullPage: false });
    const stillBytes = await readFile(STILL);
    const stillSize = pngSize(stillBytes);
    if (!stillSize || stillSize.width !== VIEWPORT.width || stillSize.height !== VIEWPORT.height) {
      fail(`still.png must be 1707x960, got ${JSON.stringify(stillSize)}`);
    }
    if (stillBytes.length < 5000) fail(`still.png looks blank (${stillBytes.length} bytes)`);
    const stillImg = decodePng(stillBytes);

    // Freeze the animation so each data change settles to a still picture to compare.
    await page.evaluate(() => window.__worldLook.setMotion(false));
    await waitRest(page);
    const initialStats = await page.evaluate(() => window.__worldLook.getStats());

    // 3. Data changed twice through the demo buttons; the picture differs each time.
    await page.click('#btn-data-1');
    await waitRest(page);
    const shot1 = decodePng(await page.screenshot({ fullPage: false }));
    const diff1 = diffFraction(stillImg, shot1);
    if (!(diff1.fraction > MIN_CHANGED_FRACTION)) {
      fail(`data change 1 pixel diff ${(diff1.fraction * 100).toFixed(3)} % is not over 0.5 %`);
    }
    const stats1 = await page.evaluate(() => window.__worldLook.getStats());

    await page.click('#btn-data-2');
    await waitRest(page);
    const shot2 = decodePng(await page.screenshot({ fullPage: false }));
    const diff2 = diffFraction(shot1, shot2);
    if (!(diff2.fraction > MIN_CHANGED_FRACTION)) {
      fail(`data change 2 pixel diff ${(diff2.fraction * 100).toFixed(3)} % is not over 0.5 %`);
    }
    const stats2 = await page.evaluate(() => window.__worldLook.getStats());

    if (!(initialStats.smokeColumns === 2 && stats1.smokeColumns === 5 && stats2.smokeColumns === 8)) {
      fail(`smoke columns did not follow min(jobs,8): ${initialStats.smokeColumns} -> ${stats1.smokeColumns} -> ${stats2.smokeColumns}`);
    }
    if (!(initialStats.heat < stats1.heat && stats1.heat < stats2.heat)) {
      fail(`heat did not rise: ${initialStats.heat} -> ${stats1.heat} -> ${stats2.heat}`);
    }
    if (!(initialStats.flowSpeed < stats1.flowSpeed && stats1.flowSpeed < stats2.flowSpeed)) {
      fail(`heat did not drive flow speed: ${initialStats.flowSpeed} -> ${stats1.flowSpeed} -> ${stats2.flowSpeed}`);
    }
    if (!(initialStats.brightness < stats1.brightness && stats1.brightness < stats2.brightness)) {
      fail(`heat did not drive brightness: ${initialStats.brightness} -> ${stats1.brightness} -> ${stats2.brightness}`);
    }

    // Module pure-helper checks (parseForgeData, flow/brightness, lat/lon, on-demand loop).
    const api = await page.evaluate(async () => {
      const mod = await import('./forge-lava.js');
      const out = [];
      const check = (name, cond) => { out.push({ name, ok: Boolean(cond) }); };
      check('MAX_SMOKE_COLUMNS is 8', mod.MAX_SMOKE_COLUMNS === 8);
      const a = mod.parseForgeData({ heat: 0.5, jobs: 3 });
      check('parseForgeData 0.5/3', a.heat === 0.5 && a.jobs === 3 && a.smokeColumns === 3);
      const b = mod.parseForgeData({ heat: 1.7, jobs: 99 });
      check('parseForgeData clamps', b.heat === 1 && b.jobs === 99 && b.smokeColumns === 8);
      const c = mod.parseForgeData({ heat: -0.4, jobs: -2 });
      check('parseForgeData floors', c.heat === 0 && c.jobs === 0 && c.smokeColumns === 0);
      const d = mod.parseForgeData(null);
      check('parseForgeData null', d.heat === 0 && d.jobs === 0 && d.smokeColumns === 0);
      const e = mod.parseForgeData({ heat: '0.25', jobs: '4' });
      check('parseForgeData numeric strings', e.heat === 0.25 && e.jobs === 4 && e.smokeColumns === 4);
      check('flowSpeedFor rises with heat', mod.flowSpeedFor(0) < mod.flowSpeedFor(0.5)
        && mod.flowSpeedFor(0.5) < mod.flowSpeedFor(1));
      check('brightnessFor rises with heat', mod.brightnessFor(0) < mod.brightnessFor(0.5)
        && mod.brightnessFor(0.5) < mod.brightnessFor(1));
      const u = mod.latLonToUnit(0, 0);
      check('latLonToUnit (0,0)', Math.abs(u.x - 1) < 1e-9 && Math.abs(u.y) < 1e-9 && Math.abs(u.z) < 1e-9);
      const up = mod.latLonToUnit(90, 0);
      check('latLonToUnit (90,0)', Math.abs(up.y - 1) < 1e-9);
      const east = mod.latLonToUnit(0, 90);
      check('latLonToUnit (0,90)', Math.abs(east.z - 1) < 1e-9);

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
    for (const item of api) if (!item.ok) fail(`API self-check failed: ${item.name}`);

    // 5. ms per frame over 300 frames while the piece moves.
    const moving = await page.evaluate((count) => window.__worldLook.benchmarkMoving(count), MOVING_FRAMES);
    if (!moving || moving.frames !== MOVING_FRAMES) fail(`benchmark did not run ${MOVING_FRAMES} frames (got ${moving && moving.frames})`);
    if (!Number.isFinite(moving.msPerFrame) || !(moving.msPerFrame > 0)) fail(`bad msPerFrame: ${JSON.stringify(moving.msPerFrame)}`);
    const piece = moving.stats;
    if (!piece || !(piece.triangles > 0)) fail(`piece triangles must be > 0: ${JSON.stringify(piece)}`);
    if (!(piece.drawCalls > 0)) fail(`piece draw calls must be > 0: ${JSON.stringify(piece.drawCalls)}`);
    if (!(moving.animatedFrames > 0)) fail('update() never reported motion during the moving benchmark');
    if (piece.smokeColumns !== stats2.smokeColumns) fail(`benchmark smoke columns ${piece.smokeColumns} != data count ${stats2.smokeColumns}`);

    // 4. 0 frames over 10 s at rest once update() returns false.
    await page.evaluate(() => window.__worldLook.setMotion(false));
    await waitRest(page);
    const restProbe = await page.evaluate(() => window.__worldLook.updateProbe());
    if (restProbe.updateReturnedTrue) fail('update() still returned true after motion was turned off');
    await sleep(100);
    const restBefore = await page.evaluate(() => window.__worldLook.getFrames());
    await sleep(REST_MS);
    const restAfter = await page.evaluate(() => window.__worldLook.getFrames());
    const restFrames = restAfter - restBefore;
    if (restFrames !== 0) fail(`expected 0 frames over 10 s at rest, got ${restFrames}`);

    // Lifecycle: dispose removes the piece group and makes update() a no-op.
    const disposal = await page.evaluate(() => window.__worldLook.disposePiece());
    if (!(disposal.after === disposal.before - 1)) {
      fail(`dispose did not remove the piece group: before=${disposal.before} after=${disposal.after}`);
    }
    if (!disposal.updateAfterDisposeFalse) fail('update() after dispose did not return false');

    if (errors.length) fail(`page error(s): ${errors.join(' | ')}`);
    if (consoleErrors.length) fail(`console error(s): ${consoleErrors.join(' | ')}`);

    console.log('L8 check — 1707x960 headless Chromium');
    console.log(`GL: ${gl.version} | ${gl.renderer}`);
    console.log(`page errors: ${errors.length}`);
    console.log(`still.png: ${stillSize.width}x${stillSize.height}, ${stillBytes.length} bytes`);
    console.log(`data change 1 pixel diff: ${(diff1.fraction * 100).toFixed(3)} % (${diff1.changed}/${diff1.total} px)`);
    console.log(`data change 2 pixel diff: ${(diff2.fraction * 100).toFixed(3)} % (${diff2.changed}/${diff2.total} px)`);
    console.log(`smoke columns: ${initialStats.smokeColumns} -> ${stats1.smokeColumns} -> ${stats2.smokeColumns}`);
    console.log(`heat: ${initialStats.heat} -> ${stats1.heat} -> ${stats2.heat}; flowSpeed: ${initialStats.flowSpeed} -> ${stats1.flowSpeed} -> ${stats2.flowSpeed}; brightness: ${initialStats.brightness} -> ${stats1.brightness} -> ${stats2.brightness}`);
    console.log(`moving frames: ${moving.frames}, ${moving.msPerFrame.toFixed(3)} ms/frame (${moving.totalMs.toFixed(1)} ms total)`);
    console.log(`piece: smokeColumns=${piece.smokeColumns} drawCalls=${piece.drawCalls} triangles=${piece.triangles}`);
    console.log(`frames at rest over 10 s: ${restFrames}`);
    console.log('PASS world_look/L8-forge-lava-git11');
    process.exitCode = 0;
  } catch (err) {
    console.error(`FAIL: ${err && err.message ? err.message : err}`);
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
