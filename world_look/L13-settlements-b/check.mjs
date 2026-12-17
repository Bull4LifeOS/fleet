#!/usr/bin/env node
// L13 settlements check: opens index.html in headless Chromium (Playwright) at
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

async function waitRest(page, timeout = 20000) {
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

    const response = await page.goto(url, { waitUntil: 'load', timeout: 90000 });
    if (!response || !response.ok()) fail(`index.html failed to load (status ${response ? response.status() : 'none'})`);
    await page.waitForFunction(() => window.__worldLook && window.__worldLook.ready === true, null, { timeout: 90000 });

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
    if (!(stats1.houses > initialStats.houses)) {
      fail(`agents did not grow the settlement: ${initialStats.houses} -> ${stats1.houses} houses`);
    }
    if (!(stats1.litWindows > initialStats.litWindows)) {
      fail(`working did not light windows: ${initialStats.litWindows} -> ${stats1.litWindows} lit`);
    }
    await page.click('#btn-data-2');
    await waitRest(page);
    const shot2 = decodePng(await page.screenshot({ fullPage: false }));
    const diff2 = diffFraction(shot1, shot2);
    if (!(diff2.fraction > MIN_CHANGED_FRACTION)) {
      fail(`data change 2 pixel diff ${(diff2.fraction * 100).toFixed(3)} % is not over 0.5 %`);
    }
    const stats2 = await page.evaluate(() => window.__worldLook.getStats());
    if (!(stats2.houses > stats1.houses && stats2.litWindows > stats1.litWindows)) {
      fail(`second data change did not grow houses and lit windows: ${stats1.houses}/${stats1.litWindows} -> ${stats2.houses}/${stats2.litWindows}`);
    }
    if (stats2.triangles <= 0 || stats2.drawCalls <= 0) {
      fail(`piece must draw triangles and calls: ${JSON.stringify({ t: stats2.triangles, c: stats2.drawCalls })}`);
    }

    // Module pure-helper checks (parseSettlement + layoutSettlement).
    const api = await page.evaluate(() => {
      const p = window.__worldLook.api;
      if (!p) return { ok: false, reason: 'api not exposed' };
      const a = p.parseSettlement({ agents: 6, working: 2 });
      const b = p.parseSettlement({ agents: 14, working: 9.5 });
      const c = p.parseSettlement({ agents: 0, working: 3 });
      const d = p.parseSettlement({ agents: 99, working: 0 });
      const e = p.parseSettlement({ agents: 8, working: 3 });
      const f = p.parseSettlement(null);
      const l1 = p.layoutSettlement({ agents: 8, working: 3 });
      const l2 = p.layoutSettlement({ agents: 8, working: 3 });
      const litClusters = l1.clusters.filter((cl) => cl.lit > 0.5).length;
      const darkWindows = l1.windows.filter((w) => w.lit <= 0.02).length;
      const allPlaced = l1.houses.every((h) => Number.isFinite(h.x) && Number.isFinite(h.z) && Number.isFinite(h.yaw));
      return {
        ok: true,
        perAgent: p.HOUSES_PER_AGENT,
        perHouse: p.WINDOWS_PER_HOUSE,
        maxAgents: p.MAX_AGENTS,
        a: { agents: a.agents, working: a.working, houses: a.houses, windows: a.windows, litWindows: a.litWindows, share: a.share },
        b: { whole: b.whole, partial: b.partial, litWindows: b.litWindows, share: b.share },
        c: { agents: c.agents, working: c.working, houses: c.houses },
        d: { agents: d.agents, working: d.working, houses: d.houses },
        e: { litWindows: e.litWindows, darkWindows: e.darkWindows },
        f: { agents: f.agents, houses: f.houses, litWindows: f.litWindows },
        layout: {
          clusters: l1.clusters.length, houses: l1.houses.length, windows: l1.windows.length,
          farms: l1.farms.length, towers: l1.towers.length, litClusters, darkWindows, allPlaced,
          deterministic: JSON.stringify(l1) === JSON.stringify(l2),
        },
      };
    });
    if (!api.ok) fail(`module api check: ${api.reason}`);
    if (api.perAgent !== 6 || api.perHouse !== 2) fail(`module constants wrong: ${JSON.stringify({ perAgent: api.perAgent, perHouse: api.perHouse })}`);
    if (api.maxAgents !== 28) fail(`MAX_AGENTS should be 28, got ${api.maxAgents}`);
    if (api.a.houses !== 36 || api.a.windows !== 72 || api.a.litWindows !== 24 || Math.abs(api.a.share - 1 / 3) > 1e-9) {
      fail(`parseSettlement(6,2) wrong: ${JSON.stringify(api.a)}`);
    }
    if (api.b.whole !== 9 || Math.abs(api.b.partial - 0.5) > 1e-9 || api.b.litWindows !== 114) {
      fail(`parseSettlement(14,9.5) wrong: ${JSON.stringify(api.b)}`);
    }
    if (api.c.agents !== 0 || api.c.working !== 0 || api.c.houses !== 0) fail(`parseSettlement(0,3) wrong: ${JSON.stringify(api.c)}`);
    if (api.d.agents !== 28 || api.d.working !== 0) fail(`parseSettlement(99,0) wrong: ${JSON.stringify(api.d)}`);
    if (api.e.litWindows !== 36 || api.e.darkWindows !== 60) fail(`parseSettlement(8,3) wrong: ${JSON.stringify(api.e)}`);
    if (api.f.agents !== 0 || api.f.houses !== 0 || api.f.litWindows !== 0) fail(`parseSettlement(null) wrong: ${JSON.stringify(api.f)}`);
    const L = api.layout;
    if (L.clusters !== 8 || L.houses !== 48 || L.windows !== 96 || L.farms !== 8 || L.towers !== 8) {
      fail(`layoutSettlement(8,3) counts wrong: ${JSON.stringify(L)}`);
    }
    if (L.litClusters !== 3 || L.darkWindows !== 60 || !L.allPlaced || !L.deterministic) {
      fail(`layoutSettlement(8,3) layout wrong: ${JSON.stringify(L)}`);
    }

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
    const restProbe = await page.evaluate(() => window.__worldLook.updateProbe());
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

    console.log('L13 settlements check — 1707x960 headless Chromium');
    console.log(`GL: ${gl.version} | ${gl.renderer}`);
    console.log(`page errors: ${errors.length}`);
    console.log(`still.png: ${stillSize.width}x${stillSize.height}, ${stillBytes.length} bytes`);
    console.log(`data change 1 pixel diff: ${(diff1.fraction * 100).toFixed(3)} % (${diff1.changed}/${diff1.total} px)`);
    console.log(`data change 2 pixel diff: ${(diff2.fraction * 100).toFixed(3)} % (${diff2.changed}/${diff2.total} px)`);
    console.log(`settlement: agents ${initialStats.agents} -> ${stats1.agents} -> ${stats2.agents}, lit windows ${initialStats.litWindows} -> ${stats1.litWindows} -> ${stats2.litWindows}`);
    console.log(`moving frames: ${moving.frames}, ${moving.msPerFrame.toFixed(3)} ms/frame (${moving.totalMs.toFixed(1)} ms total), animated ${moving.animatedFrames}`);
    console.log(`piece: houses=${piece.houses} drawCalls=${piece.drawCalls} triangles=${piece.triangles}`);
    console.log(`frames at rest over 10 s: ${restFrames}`);
    console.log('PASS world_look/L13-settlements-b');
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