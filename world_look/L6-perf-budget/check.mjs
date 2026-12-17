#!/usr/bin/env node
/**
 * L6 performance-budget piece check.
 *
 * Serves this folder on 127.0.0.1, opens index.html in headless Chromium (Playwright) at
 * 1707x960 and verifies the brief's DONE WHEN items:
 *   1. no page error and no console error;
 *   2. still.png written after 5 s at 1707x960;
 *   3. 0 rendered frames over 10 s at rest after setData settles;
 *   4. ms per frame over 300 moving frames, plus the instancing/LOD budget, the lite flag,
 *      the on-demand loop semantics and dispose.
 *
 * Why Playwright: the lead reruns this exact script on its laptop before porting the piece,
 * and the piece needs a real WebGL2 context to measure frames, draw calls and triangles.
 *
 * Robustness notes (this is what the lead's 03:38Z FIX asked for):
 *   - Playwright is located through PLAYWRIGHT_MODULE, PLAYWRIGHT_CORE_PATH and CHROME_PATH
 *     (the same three vars the other world_look pieces read), with the repos' own install
 *     paths as fallbacks; the failure message lists every candidate it tried.
 *   - Chromium is launched with --no-proxy-server so a local/corporate proxy can never answer
 *     a 127.0.0.1 request with a 403 and hang the page before it signals ready.
 *   - Every file the page asks for is served from this folder by the local server, and the
 *     three.js r186 importmap target is served by the check itself (fetched once in node, so
 *     the browser's network stack is not involved). Any request that fails is printed.
 *   - A page that never signals ready prints the console log, the page errors and the failed
 *     requests instead of a bare timeout.
 */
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
const MOVING_FRAMES = 300;
const REST_MS = 10000;
const STILL_WAIT_MS = 5000;
const READY_TIMEOUT_MS = 60000;
/** The demo page's importmap target: three.js r186 (0.186.1) from the CDN. */
const THREE_CDN = 'https://cdnjs.cloudflare.com/ajax/libs/three.js/0.186.1/three.module.min.js';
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
const sleep = (ms) => new Promise((resolve) => setTimeout(resolve, ms));

// --- Playwright discovery -------------------------------------------------------
/**
 * Locate a Playwright build. Order: the three env vars the other pieces read
 * (PLAYWRIGHT_MODULE, PLAYWRIGHT_CORE_PATH, CHROME_PATH's sibling), then a bare
 * import, then createRequire from the repos that pin it, then the known install
 * paths. The thrown message names every candidate it tried, so a fresh clone that
 * has not installed anything yet says so instead of timing out on the page.
 */
async function loadPlaywright() {
  const tried = [];
  const envFiles = [
    process.env.PLAYWRIGHT_MODULE,
    process.env.PLAYWRIGHT_CORE_PATH,
    process.env.PLAYWRIGHT_CORE,
  ].filter(Boolean);
  for (const spec of ['playwright', 'playwright-core']) {
    try {
      const mod = await import(spec);
      if (hasChromium(mod)) return mod;
    } catch (err) { tried.push(`${spec}: ${err.message}`); }
  }
  for (const base of [
    path.join(HERE, 'package.json'),
    path.join(process.cwd(), 'package.json'),
    path.join(REPO, 'package.json'),
    path.join(REPO, 'world_lab', 'package.json'),
    '/tmp/pw/package.json',
    '/tmp/opencode/pw/package.json',
  ]) {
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
    ...envFiles,
    '/tmp/pw/node_modules/playwright/index.mjs',
    '/tmp/pw/node_modules/playwright-core/index.mjs',
    '/tmp/opencode/pw/node_modules/playwright-core/index.mjs',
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
  fail(`Playwright not found. Tried: ${tried.slice(0, 6).join(' | ')}`);
}

/** Pick a Chromium binary: CHROME_PATH first, then the usual unix paths. */
function findChrome(pw) {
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

// --- three.js r186 source -------------------------------------------------------
/**
 * The page's importmap asks the CDN for three.js r186. The check answers that request
 * itself: it fetches the file once in node (node's fetch goes direct, so a proxy that
 * would 403 the browser cannot break the run) and hands the bytes to the page. If the
 * CDN is unreachable it falls back to a three build already installed in the repo
 * (world_lab/node_modules, written by `npm ci`) and says which source ran. If neither
 * exists the check fails with the URL and the reason instead of a bare ready timeout.
 */
async function loadThree() {
  const localCandidates = [
    path.join(REPO, 'world_lab', 'node_modules', 'three', 'build', 'three.module.min.js'),
    path.join(REPO, 'world_lab', 'node_modules', 'three', 'build', 'three.module.js'),
  ].filter(existsSync);
  try {
    const response = await fetch(THREE_CDN, { redirect: 'follow' });
    if (!response.ok) throw new Error(`HTTP ${response.status} ${response.statusText}`);
    const body = Buffer.from(await response.arrayBuffer());
    return { source: `CDN ${THREE_CDN}`, status: response.status, body };
  } catch (err) {
    for (const candidate of localCandidates) {
      try {
        const body = await readFile(candidate);
        return { source: `local ${path.relative(REPO, candidate)} (CDN unreachable: ${err.message})`, status: 200, body };
      } catch { /* try the next candidate */ }
    }
    fail(`three.js r186 could not be loaded for the importmap target ${THREE_CDN}: ${err.message}. ` +
      'Connect to the network or run `npm ci` in world_lab and rerun (the check then uses the local build).');
  }
}

// --- local static server --------------------------------------------------------
/**
 * Serve this folder on 127.0.0.1. Every path the page asks for is answered from disk
 * (favicon gets 204, a missing file 404, a path that escapes the folder 403) and every
 * outcome is counted so the summary can print "requests served: N, failed: M" and name
 * each failure.
 */
function startServer() {
  const requests = [];
  const server = http.createServer(async (req, res) => {
    const rawUrl = req.url || '/';
    let status = 200;
    let note = '';
    try {
      const pathname = decodeURIComponent(rawUrl.split('?')[0]);
      if (pathname === '/favicon.ico') {
        requests.push({ url: rawUrl, status: 204, note: 'favicon' });
        res.writeHead(204);
        res.end();
        return;
      }
      const rel = pathname === '/' ? '/index.html' : pathname;
      const filePath = path.resolve(HERE, `.${rel}`);
      if (filePath !== HERE && !filePath.startsWith(HERE + path.sep)) {
        status = 403;
        note = 'path escapes the piece folder';
      } else {
        const body = await readFile(filePath);
        res.writeHead(200, {
          'content-type': MIME[path.extname(filePath)] || 'application/octet-stream',
          'cache-control': 'no-store',
        });
        res.end(body);
      }
    } catch (err) {
      status = 404;
      note = err && err.code === 'ENOENT' ? 'file not found' : String(err && err.message ? err.message : err);
    }
    if (status !== 200 && status !== 204) {
      try { res.writeHead(status); res.end(status === 403 ? 'forbidden' : 'not found'); } catch { /* already sent */ }
    }
    requests.push({ url: rawUrl, status, note });
  });
  return new Promise((resolve, reject) => {
    server.once('error', reject);
    server.listen(0, '127.0.0.1', () => {
      const { port } = server.address();
      resolve({ server, url: `http://127.0.0.1:${port}/index.html`, requests });
    });
  });
}

// --- PNG helpers (still.png size + pixel diff, so a "decorative" still is caught) --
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

async function waitRest(page, timeout = 15000) {
  await page.waitForFunction(() => {
    const s = window.__worldLook && window.__worldLook.getStats ? window.__worldLook.getStats() : null;
    return Boolean(s) && !s.motion && (s.motionLeft || 0) <= 0;
  }, null, { timeout });
  await sleep(150);
}

/** Everything a dead page would have told us, for a ready-timeout diagnosis. */
async function diagnose(page, consoleLog, pageErrors, failedRequests) {
  const state = await page.evaluate(() => {
    const w = window.__worldLook;
    return {
      hasWorldLook: Boolean(w),
      ready: w ? w.ready : null,
      error: w ? w.error || null : null,
      demoRows: w ? w.demoRows : null,
    };
  }).catch((err) => ({ evaluateFailed: String(err && err.message ? err.message : err) }));
  return { state, consoleLog: consoleLog.slice(-25), pageErrors, failedRequests };
}

async function main() {
  const pw = await loadPlaywright();
  const executablePath = findChrome(pw);
  const three = await loadThree();
  const { server, url, requests } = await startServer();
  const errors = [];
  const consoleErrors = [];
  const consoleLog = [];
  const failedRequests = [];
  let cdnServed = 0;
  let browser;
  try {
    const launchOpts = {
      headless: true,
      // --no-proxy-server: a proxy must never answer our 127.0.0.1 request (that is the
      // 403 that hung the page before it signaled ready on the lead's laptop).
      args: [
        '--no-sandbox',
        '--disable-dev-shm-usage',
        '--ignore-gpu-blocklist',
        '--enable-unsafe-swiftshader',
        '--use-gl=angle',
        '--use-angle=swiftshader',
        '--no-proxy-server',
      ],
    };
    if (executablePath) launchOpts.executablePath = executablePath;
    browser = await pw.chromium.launch(launchOpts);
    const page = await browser.newPage({ viewport: VIEWPORT, deviceScaleFactor: 1 });
    page.on('pageerror', (err) => errors.push(String((err && err.stack) || err)));
    page.on('console', (msg) => {
      consoleLog.push(`${msg.type()}: ${msg.text()}`);
      if (msg.type() === 'error') consoleErrors.push(msg.text());
    });
    page.on('requestfailed', (req) => failedRequests.push(`${req.method()} ${req.url()} — ${req.failure() ? req.failure().errorText : 'failed'}`));
    page.on('response', (res) => { if (res.status() >= 400) failedRequests.push(`${res.request().method()} ${res.url()} — HTTP ${res.status()}`); });

    // Serve the importmap target ourselves: every request the page makes is answered.
    await page.route('**/*', async (route) => {
      const req = route.request();
      let parsed = null;
      try { parsed = new URL(req.url()); } catch { parsed = null; }
      if (parsed && parsed.hostname.endsWith('cdnjs.cloudflare.com')) {
        cdnServed += 1;
        if (parsed.pathname.includes('three.module')) {
          await route.fulfill({ status: 200, contentType: 'text/javascript; charset=utf-8', body: three.body });
          return;
        }
      }
      await route.fallback();
    });

    const response = await page.goto(url, { waitUntil: 'load', timeout: READY_TIMEOUT_MS });
    if (!response || !response.ok()) fail(`index.html failed to load (status ${response ? response.status() : 'none'})`);
    try {
      await page.waitForFunction(() => window.__worldLook && window.__worldLook.ready === true, null, { timeout: READY_TIMEOUT_MS });
    } catch (err) {
      const info = await diagnose(page, consoleLog, errors, failedRequests);
      fail(`page never signaled ready within ${READY_TIMEOUT_MS / 1000}s. ` +
        `state=${JSON.stringify(info.state)} pageErrors=${JSON.stringify(info.pageErrors)} ` +
        `failedRequests=${JSON.stringify(info.failedRequests)} consoleTail=${JSON.stringify(info.consoleLog)}`);
    }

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
      fail(`still.png must be ${VIEWPORT.width}x${VIEWPORT.height}, got ${JSON.stringify(stillSize)}`);
    }
    const stillImg = decodePng(stillBytes);
    const initialStats = await page.evaluate(() => window.__worldLook.getStats());
    if (initialStats.motion || initialStats.motionLeft > 0) {
      fail(`piece is still moving at ${STILL_WAIT_MS / 1000}s: ${JSON.stringify({ motion: initialStats.motion, motionLeft: initialStats.motionLeft })}`);
    }

    // 2b. The data must move the picture: a different data list changes pixels.
    await page.evaluate(() => window.__worldLook.setData(window.__worldLook.demoData(2)));
    await waitRest(page);
    const shot2 = decodePng(await page.screenshot({ fullPage: false }));
    const diff2 = diffFraction(stillImg, shot2);
    if (!(diff2.fraction > MIN_CHANGED_FRACTION)) {
      fail(`a second data list changed only ${(diff2.fraction * 100).toFixed(3)} % of pixels, expected over 0.5 %`);
    }
    await page.evaluate(() => window.__worldLook.setData(window.__worldLook.demoData(0)));
    await waitRest(page);

    // 3. 0 rendered frames over 10 s at rest after setData settles.
    const restProbe = await page.evaluate(() => window.__worldLook.updateProbe());
    if (restProbe.updateReturnedTrue) fail('update() still returned true after the piece settled');
    await sleep(100);
    const restBefore = await page.evaluate(() => window.__worldLook.getFrames());
    await sleep(REST_MS);
    const restAfter = await page.evaluate(() => window.__worldLook.getFrames());
    const restFrames = restAfter - restBefore;
    if (restFrames !== 0) fail(`expected 0 frames over ${REST_MS / 1000}s at rest, got ${restFrames}`);

    // 4. ms per frame over 300 moving frames while the piece moves.
    const moving = await page.evaluate(() => window.__worldLook.benchmarkMoving(300));
    if (!moving || moving.frames !== 300) fail(`benchmark did not run 300 frames (got ${moving && moving.frames})`);
    if (!Number.isFinite(moving.msPerFrame) || !(moving.msPerFrame > 0)) fail(`bad msPerFrame: ${JSON.stringify(moving.msPerFrame)}`);
    const piece = moving.stats;
    if (!piece || !(piece.triangles > 0)) fail(`piece triangles must be > 0: ${JSON.stringify(piece)}`);
    if (!(piece.drawCalls > 0)) fail(`piece draw calls must be > 0: ${piece.drawCalls}`);
    if (!(moving.animatedFrames > 0)) fail('update() never reported motion during the moving benchmark');
    if (!piece.withinBudget) fail(`full tier exceeded its draw-call/triangle budget: ${JSON.stringify(piece.budget)}`);
    if (piece.renderInfo.calls > piece.budget.maxDrawCalls) {
      fail(`full render draw calls ${piece.renderInfo.calls} > budget ${piece.budget.maxDrawCalls}`);
    }
    if (piece.renderInfo.triangles > piece.budget.maxTriangles) {
      fail(`full render triangles ${piece.renderInfo.triangles} > budget ${piece.budget.maxTriangles}`);
    }
    if (!(piece.hi > 0 && piece.lo > 0)) fail(`full tier should populate both LOD buckets: hi=${piece.hi} lo=${piece.lo}`);

    // 5. Lite flag: same data, fewer triangles, one LOD bucket, DPR cap respected.
    await page.evaluate(() => window.__worldLook.setLite(true));
    await waitRest(page);
    const lite = await page.evaluate(() => window.__worldLook.getStats());
    if (!lite.lite) fail('lite flag did not stick');
    if (lite.hi !== 0) fail(`lite tier must use one LOD bucket (hi must be 0), got ${lite.hi}`);
    if (!(lite.triangles < initialStats.triangles)) {
      fail(`lite tier should use fewer piece triangles than full (${lite.triangles} vs ${initialStats.triangles})`);
    }
    if (!(lite.renderInfo.triangles < initialStats.renderInfo.triangles)) {
      fail(`lite tier should render fewer triangles than full (${lite.renderInfo.triangles} vs ${initialStats.renderInfo.triangles})`);
    }
    if (lite.renderInfo.calls > initialStats.renderInfo.calls) {
      fail(`lite tier should not use more draw calls than full (${lite.renderInfo.calls} vs ${initialStats.renderInfo.calls})`);
    }
    if (!lite.withinBudget) fail(`lite tier exceeded its budget: ${JSON.stringify(lite.budget)}`);
    if (lite.pixelRatio > lite.budget.pixelRatioCap + 1e-9) fail('lite pixel ratio exceeds its cap');
    if (!(moving.msPerFrame <= 8)) {
      console.log(`NOTE: ${moving.msPerFrame.toFixed(3)} ms/frame is over the 8 ms target on this GL`);
    }

    // 6. Budget enforcement: an oversized data list is capped deterministically.
    const budget = await page.evaluate(() => {
      const make = (kind, n) => Array.from({ length: n }, (_, i) => ({ id: `${kind}-${i}`, kind, lat: (i % 80) - 40, lon: ((i * 37) % 360) - 180 }));
      const rows = [
        ...make('region', 40), ...make('unit', 400), ...make('storm', 40),
        ...make('rocket', 100), ...make('beacon', 40),
        { id: 'bad-kind', kind: 'unknown', lat: 0, lon: 0 },
        null,
      ];
      const plan = window.__worldLook.computeBudget(rows, true);
      window.__worldLook.setData(rows);
      const stats = window.__worldLook.getStats();
      return {
        accepted: plan.accepted.length, dropped: plan.dropped, ignored: plan.ignored,
        statsAccepted: stats.accepted, statsDropped: stats.dropped, statsIgnored: stats.ignored,
        withinBudget: stats.withinBudget, counts: plan.counts,
      };
    });
    if (budget.accepted !== 350) fail(`budget accepted ${budget.accepted}, expected 350`);
    if (budget.dropped !== 270) fail(`budget dropped ${budget.dropped}, expected 270`);
    if (budget.ignored !== 2) fail(`budget ignored ${budget.ignored}, expected 2`);
    if (budget.statsAccepted !== 350 || budget.statsDropped !== 270 || budget.statsIgnored !== 2) {
      fail(`piece stats disagree with computeBudget: ${JSON.stringify(budget)}`);
    }
    if (!budget.withinBudget) fail('oversized data left the scene over budget');

    // 7. On-demand loop controller semantics (coalescing, hidden gate, settle, destroy).
    const loopTest = await page.evaluate(() => {
      let queued = new Map();
      let nextId = 1;
      const requestFrame = (cb) => { const id = nextId++; queued.set(id, cb); return id; };
      const cancelFrame = (id) => { queued.delete(id); };
      const run = (now) => {
        const entries = [...queued.values()];
        queued.clear();
        for (const cb of entries) cb(now);
      };
      const l = window.__worldLook.createOnDemandLoop({ render: ({ frame }) => frame < 2, requestFrame, cancelFrame });
      const idlePending = l.pending;
      l.invalidate();
      const afterInvalidate = l.pending;
      l.invalidate();
      const coalesced = l.stats().coalesced;
      run(1000);
      const afterFrame0 = { frames: l.framesRendered, pending: l.pending };
      l.setHidden(true);
      const hidden = { pending: l.pending, hidden: l.hidden };
      run(1016);
      l.setHidden(false);
      l.invalidate();
      const afterUnhide = { pending: l.pending };
      run(1032);
      run(1048);
      const afterStop = { frames: l.framesRendered, pending: l.pending };
      l.setAnimating(true);
      const animPending = l.pending;
      l.setAnimating(false);
      l.cancelPending();
      const afterCancel = l.pending;
      const once = l.renderOnce(1 / 60);
      l.destroy();
      l.invalidate();
      return {
        idlePending, afterInvalidate, coalesced, afterFrame0, hidden, afterUnhide, afterStop,
        animPending, afterCancel, onceFrame: once.frame, destroyed: l.destroyed,
        framesAfterDestroy: l.framesRendered,
      };
    });
    if (loopTest.idlePending !== false) fail('loop scheduled a frame before any invalidate');
    if (loopTest.afterInvalidate !== true) fail('invalidate did not schedule a frame');
    if (loopTest.coalesced !== 1) fail('invalidate did not coalesce while a frame was pending');
    if (loopTest.afterFrame0.frames !== 1 || loopTest.afterFrame0.pending !== true) fail('loop did not continue while render returned true');
    if (loopTest.hidden.hidden !== true || loopTest.hidden.pending !== false) fail('hidden gate did not cancel pending work');
    if (loopTest.afterUnhide.pending !== true) fail('unhide + invalidate did not reschedule');
    if (loopTest.afterStop.frames !== 3 || loopTest.afterStop.pending !== false) fail('loop did not stop when render returned false');
    if (loopTest.animPending !== true) fail('setAnimating(true) did not schedule');
    if (loopTest.afterCancel !== false) fail('cancelPending did not clear pending');
    if (loopTest.onceFrame !== 3) fail('renderOnce did not use the next frame index');
    if (loopTest.destroyed !== true || loopTest.framesAfterDestroy !== 4) fail('destroy did not stop scheduling');

    // 8. Dispose: removes every piece object and leaves only the plain sphere.
    const dispose = await page.evaluate(() => window.__worldLook.disposePiece());
    if (dispose.after !== 1) fail(`expected only the plain sphere after dispose, got ${dispose.after} scene children`);
    if (dispose.renderInfo.calls !== 1) fail(`expected 1 draw call after dispose, got ${dispose.renderInfo.calls}`);

    if (errors.length) fail(`page error(s): ${errors.join(' | ')}`);
    if (consoleErrors.length) fail(`console error(s): ${consoleErrors.join(' | ')}`);
    const serverFailures = requests.filter((r) => r.status !== 200 && r.status !== 204);
    if (serverFailures.length) {
      fail(`local server failed ${serverFailures.length} request(s): ${serverFailures.map((r) => `${r.url} → ${r.status} ${r.note}`).join(' | ')}`);
    }

    console.log('L6 check — 1707x960 headless Chromium');
    console.log(`GL: ${gl.version} | ${gl.renderer}`);
    console.log(`three.js r186: ${three.source} (HTTP ${three.status}, ${three.body.length} bytes, served ${cdnServed}x to the page)`);
    console.log(`local requests served: ${requests.length}, failed: ${serverFailures.length}`);
    console.log(`page errors: ${errors.length} · console errors: ${consoleErrors.length}`);
    console.log(`still.png: ${stillSize.width}x${stillSize.height}, ${stillBytes.length} bytes after ${STILL_WAIT_MS / 1000}s`);
    console.log(`second data list pixel diff: ${(diff2.fraction * 100).toFixed(3)} % (${diff2.changed}/${diff2.total} px)`);
    console.log(`frames at rest over ${REST_MS / 1000}s: ${restFrames}`);
    console.log(
      `moving: ${moving.frames} frames, ${moving.msPerFrame.toFixed(3)} ms/frame (${moving.totalMs.toFixed(1)} ms total), ` +
      `${piece.renderInfo.triangles} triangles, ${piece.renderInfo.calls} draw calls ` +
      `(instances ${piece.visible}, LOD hi ${piece.hi} / lo ${piece.lo}, culled ${piece.culled})`,
    );
    console.log(
      `lite: triangles ${initialStats.renderInfo.triangles} -> ${lite.renderInfo.triangles}, ` +
      `draw calls ${initialStats.renderInfo.calls} -> ${lite.renderInfo.calls}, ` +
      `piece triangles ${initialStats.triangles} -> ${lite.triangles}, pixel ratio ${lite.pixelRatio}`,
    );
    console.log(`budget: accepted ${budget.accepted}, dropped ${budget.dropped}, ignored ${budget.ignored}, within budget ${budget.withinBudget}`);
    console.log(`dispose: scene children ${dispose.before} -> ${dispose.after}, draw calls ${dispose.renderInfo.calls}`);
    console.log('PASS world_look/L6-perf-budget');
    process.exitCode = 0;
  } catch (err) {
    console.error(`L6 check FAILED: ${err && err.message ? err.message : err}`);
    if (failedRequests.length) console.error(`failed requests: ${failedRequests.join(' | ')}`);
    if (errors.length) console.error(`page errors: ${errors.join(' | ')}`);
    if (consoleLog.length) console.error(`console tail: ${consoleLog.slice(-20).join(' | ')}`);
    process.exitCode = 1;
  } finally {
    if (browser) await browser.close().catch(() => {});
    await new Promise((resolve) => server.close(resolve));
  }
}

main().catch((err) => {
  console.error(`L6 check FAILED: ${err && err.message ? err.message : err}`);
  process.exitCode = 1;
});