#!/usr/bin/env node
// L18 Plan monument check: opens index.html in headless Chromium (Playwright) at
// 1707x960 and verifies the five required outcomes plus the module's pure helpers.
//  1. no page error (or console error);
//  2. still.png written after 5 s at 1707x960;
//  3. the data changes twice through the demo buttons and the picture differs by
//     over 0.5 % of pixels each time (screenshots decoded and compared pixel by pixel);
//  4. 0 rendered frames over 10 s at rest once update() returns false;
//  5. ms per frame over 300 moving frames while the piece moves.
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
const MIME = {
  '.html': 'text/html; charset=utf-8',
  '.js': 'text/javascript; charset=utf-8',
  '.mjs': 'text/javascript; charset=utf-8',
  '.css': 'text/css; charset=utf-8',
  '.png': 'image/png',
  '.json': 'application/json; charset=utf-8',
};
const PIXEL_CHANNEL_DELTA = 8;
const MIN_CHANGED_FRACTION = 0.005;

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
    const s = window.__worldLook.getStats();
    return !s.motion && (s.motionLeft || 0) <= 0;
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
      args: ['--no-sandbox', '--disable-dev-shm-usage', '--ignore-gpu-blocklist', '--enable-unsafe-swiftshader'],
    };
    if (executablePath) launchOpts.executablePath = executablePath;
    browser = await chromium.launch(launchOpts);
    const page = await browser.newPage({ viewport: { width: 1707, height: 960 }, deviceScaleFactor: 1 });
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
    await sleep(5000);
    await page.screenshot({ path: STILL, fullPage: false });
    const stillBytes = await readFile(STILL);
    const stillSize = pngSize(stillBytes);
    if (!stillSize || stillSize.width !== 1707 || stillSize.height !== 960) {
      fail(`still.png must be 1707x960, got ${JSON.stringify(stillSize)}`);
    }
    const stillImg = decodePng(stillBytes);
    // The initial still must be settled (settle animation already finished by 5 s).
    const initialStats = await page.evaluate(() => window.__worldLook.getStats());
    if (initialStats.motion || initialStats.motionLeft > 0) {
      fail(`piece is still moving at 5 s: ${JSON.stringify({ motion: initialStats.motion, motionLeft: initialStats.motionLeft })}`);
    }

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
    if (!(stats1.litSteps > initialStats.litSteps && stats2.litSteps > stats1.litSteps)) {
      fail(`lit steps did not advance: ${initialStats.litSteps} -> ${stats1.litSteps} -> ${stats2.litSteps}`);
    }

    // Module pure-helper checks (parsePlan + step math).
    const api = await page.evaluate(() => {
      const p = window.__worldLook.api;
      if (!p) return { ok: false, reason: 'api not exposed' };
      const a = p.parsePlan({ done: 5, total: 20, next: ' land the fix ' });
      const b = p.parsePlan({ done: 0, total: 20, next: 'start' });
      const c = p.parsePlan({ done: 20, total: 20, next: 'done' });
      const d = p.parsePlan({ done: 99, total: 20, next: 'overflow' });
      const e = p.parsePlan({ done: 3, total: 0, next: 7 });
      const f = p.parsePlan(null);
      return {
        ok: true,
        stepCount: p.STEP_COUNT,
        a: { share: a.share, lit: a.litSteps, nextIndex: a.nextIndex, complete: a.complete, next: a.next },
        b: { share: b.share, lit: b.litSteps, nextIndex: b.nextIndex, complete: b.complete },
        c: { share: c.share, lit: c.litSteps, nextIndex: c.nextIndex, complete: c.complete },
        d: { share: d.share, lit: d.litSteps, complete: d.complete },
        e: { share: e.share, lit: e.litSteps, complete: e.complete, next: e.next },
        f: { share: f.share, lit: f.litSteps, complete: f.complete, next: f.next },
      };
    });
    if (!api.ok) fail(`module api check: ${api.reason}`);
    if (api.stepCount !== 20) fail(`STEP_COUNT should be 20, got ${api.stepCount}`);
    if (api.a.lit !== 5 || Math.abs(api.a.share - 0.25) > 1e-9 || api.a.nextIndex !== 5 || api.a.next !== 'land the fix') {
      fail(`parsePlan(5/20) wrong: ${JSON.stringify(api.a)}`);
    }
    if (api.b.lit !== 0 || api.b.nextIndex !== 0 || api.b.complete !== false) fail(`parsePlan(0/20) wrong: ${JSON.stringify(api.b)}`);
    if (api.c.lit !== 20 || api.c.complete !== true || api.c.nextIndex !== -1) fail(`parsePlan(20/20) wrong: ${JSON.stringify(api.c)}`);
    if (api.d.share !== 1 || api.d.lit !== 20 || api.d.complete !== true) fail(`parsePlan(overflow) wrong: ${JSON.stringify(api.d)}`);
    if (api.e.share !== 0 || api.e.lit !== 0 || api.e.complete !== false || api.e.next !== '') fail(`parsePlan(total 0) wrong: ${JSON.stringify(api.e)}`);
    if (api.f.lit !== 0 || api.f.next !== '') fail(`parsePlan(null) wrong: ${JSON.stringify(api.f)}`);

    // 5. ms per frame over 300 frames while the piece moves.
    const moving = await page.evaluate(() => window.__worldLook.benchmarkMoving(300));
    if (!moving || moving.frames !== 300) fail(`benchmark did not run 300 frames (got ${moving && moving.frames})`);
    if (!Number.isFinite(moving.msPerFrame) || !(moving.msPerFrame > 0)) fail(`bad msPerFrame: ${JSON.stringify(moving.msPerFrame)}`);
    const piece = moving.stats;
    if (!piece || !(piece.triangles > 0)) fail(`piece triangles must be > 0: ${JSON.stringify(piece)}`);
    if (!(piece.drawCalls > 0)) fail(`piece draw calls must be > 0: ${piece.drawCalls}`);
    if (!(moving.animatedFrames > 0)) fail('update() never reported motion during the moving benchmark');

    // 4. 0 frames over 10 s at rest once update() returns false.
    await page.evaluate(() => window.__worldLook.setMotion(false));
    await waitRest(page);
    const restProbe = await page.evaluate(() => {
      const pieceState = window.__worldLook.updateProbe();
      return pieceState;
    });
    if (restProbe.updateReturnedTrue) fail('update() still returned true after motion was turned off');
    await sleep(100);
    const restBefore = await page.evaluate(() => window.__worldLook.getFrames());
    await sleep(10000);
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

    console.log('L18 check — 1707x960 headless Chromium');
    console.log(`GL: ${gl.version} | ${gl.renderer}`);
    console.log(`page errors: ${errors.length}`);
    console.log(`still.png: ${stillSize.width}x${stillSize.height}, ${stillBytes.length} bytes`);
    console.log(`data change 1 pixel diff: ${(diff1.fraction * 100).toFixed(3)} % (${diff1.changed}/${diff1.total} px)`);
    console.log(`data change 2 pixel diff: ${(diff2.fraction * 100).toFixed(3)} % (${diff2.changed}/${diff2.total} px)`);
    console.log(`lit steps: ${initialStats.litSteps} -> ${stats1.litSteps} -> ${stats2.litSteps}`);
    console.log(`moving frames: ${moving.frames}, ${moving.msPerFrame.toFixed(3)} ms/frame (${moving.totalMs.toFixed(1)} ms total)`);
    console.log(`piece: lit=${piece.litSteps}/${piece.totalSteps} drawCalls=${piece.drawCalls} triangles=${piece.triangles}`);
    console.log(`frames at rest over 10 s: ${restFrames}`);
    console.log('PASS world_look/L18-plan-monument-git37');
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
