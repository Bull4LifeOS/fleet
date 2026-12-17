#!/usr/bin/env node
// L15 check: serves this folder, opens index.html in headless Chromium (Playwright)
// at 1707x960, and verifies the five DONE WHEN checks plus API self-tests:
//   1. no page error
//   2. still.png written after 5 s (1707x960)
//   3. data changed twice via the demo buttons, picture differs > 0.5 % each time
//   4. 0 frames over 10 s at rest once update() returns false
//   5. ms per frame over 300 frames while the piece moves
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

function pngInfo(buf) {
  if (buf.length < 24) return null;
  const sig = [137, 80, 78, 71, 13, 10, 26, 10];
  for (let i = 0; i < sig.length; i++) if (buf[i] !== sig[i]) return null;
  if (buf.toString('ascii', 12, 16) !== 'IHDR') return null;
  return {
    width: buf.readUInt32BE(16),
    height: buf.readUInt32BE(20),
    bitDepth: buf[24],
    colorType: buf[25],
    interlace: buf[28],
  };
}

// Minimal PNG decoder for 8-bit non-interlaced RGB/RGBA (what Chromium screenshots emit),
// used only to measure the pixel diff between two still frames.
function decodePng(buf) {
  const info = pngInfo(buf);
  if (!info) fail('not a PNG');
  if (info.bitDepth !== 8 || info.interlace !== 0) fail(`unsupported PNG (depth ${info.bitDepth}, interlace ${info.interlace})`);
  const channels = { 0: 1, 2: 3, 4: 2, 6: 4 }[info.colorType];
  if (!channels) fail(`unsupported PNG colour type ${info.colorType}`);
  const idat = [];
  let off = 8;
  while (off + 8 <= buf.length) {
    const len = buf.readUInt32BE(off);
    const type = buf.toString('ascii', off + 4, off + 8);
    if (type === 'IDAT') idat.push(buf.subarray(off + 8, off + 8 + len));
    if (type === 'IEND') break;
    off += 12 + len;
  }
  if (!idat.length) fail('PNG has no IDAT chunk');
  const raw = zlib.inflateSync(Buffer.concat(idat));
  const { width, height } = info;
  const stride = width * channels;
  if (raw.length < (stride + 1) * height) fail('PNG image data truncated');
  const out = Buffer.alloc(stride * height);
  for (let y = 0; y < height; y++) {
    const filter = raw[y * (stride + 1)];
    const rowIn = raw.subarray(y * (stride + 1) + 1, (y + 1) * (stride + 1));
    const rowOut = out.subarray(y * stride, (y + 1) * stride);
    const prev = y > 0 ? out.subarray((y - 1) * stride, y * stride) : null;
    for (let x = 0; x < stride; x++) {
      const a = x >= channels ? rowOut[x - channels] : 0;
      const b = prev ? prev[x] : 0;
      const c = prev && x >= channels ? prev[x - channels] : 0;
      let val;
      switch (filter) {
        case 0: val = rowIn[x]; break;
        case 1: val = rowIn[x] + a; break;
        case 2: val = rowIn[x] + b; break;
        case 3: val = rowIn[x] + ((a + b) >> 1); break;
        case 4: {
          const p = a + b - c;
          const pa = Math.abs(p - a), pb = Math.abs(p - b), pc = Math.abs(p - c);
          val = rowIn[x] + (pa <= pb && pa <= pc ? a : pb <= pc ? b : c);
          break;
        }
        default: fail(`unsupported PNG filter ${filter}`);
      }
      rowOut[x] = val & 255;
    }
  }
  return { width, height, channels, data: out };
}

function pixelDiffRatio(a, b) {
  if (a.width !== b.width || a.height !== b.height) fail('image dimensions differ');
  const n = a.width * a.height;
  let diff = 0;
  const ca = a.channels, cb = b.channels;
  for (let i = 0; i < n; i++) {
    const ia = i * ca, ib = i * cb;
    const dr = Math.abs(a.data[ia] - b.data[ib]);
    const dg = Math.abs(a.data[ia + 1] - b.data[ib + 1]);
    const db = Math.abs(a.data[ia + 2] - b.data[ib + 2]);
    if (dr > 12 || dg > 12 || db > 12) diff++;
  }
  return diff / n;
}

const sleep = (ms) => new Promise((r) => setTimeout(r, ms));

async function waitRest(page, timeout = 15000) {
  await page.waitForFunction(() => {
    const w = window.__worldLook;
    if (!w) return false;
    const s = w.getStats();
    return s.motionLeft <= 0 && s.reveal >= 1 && !w.onDemandStats().pending;
  }, null, { timeout });
  await sleep(150);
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
    page.on('pageerror', (err) => errors.push(String((err && err.stack) || err)));
    page.on('console', (msg) => { if (msg.type() === 'error') consoleErrors.push(msg.text()); });
    page.on('requestfailed', (req) => failedRequests.push(`${req.url()} ${req.failure() ? req.failure().errorText : ''}`));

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

    // 1 + 2: wait 5 s, then write still.png and verify its size.
    await sleep(5000);
    await page.screenshot({ path: STILL, fullPage: false });
    const stillBytes = await readFile(STILL);
    const stillInfo = pngInfo(stillBytes);
    if (!stillInfo || stillInfo.width !== 1707 || stillInfo.height !== 960) {
      fail(`still.png must be 1707x960, got ${JSON.stringify(stillInfo)}`);
    }
    if (stillBytes.length < 5000) fail(`still.png too small (${stillBytes.length} bytes)`);
    const baseline = decodePng(stillBytes);

    // The initial reveal must settle and update() must return false at rest.
    await waitRest(page);
    const initial = await page.evaluate(() => {
      const w = window.__worldLook;
      const s = w.getStats();
      return { version: s.version, candles: s.candleCount, gainPct: s.gainPct, updateAtRest: w.updateAtRest() };
    });
    if (initial.updateAtRest !== false) fail('update() must return false once the piece is at rest');
    if (initial.candles !== 48 || Math.abs(initial.gainPct - 12.4) > 1e-6) {
      fail(`unexpected initial demo data: ${JSON.stringify(initial)}`);
    }

    // 3: change the data twice via the demo buttons; each picture must differ > 0.5 %.
    await page.click('#btn-slide');
    await page.waitForFunction((v) => window.__worldLook.getStats().version > v, initial.version, { timeout: 10000 });
    await waitRest(page);
    const afterSlideStats = await page.evaluate(() => {
      const s = window.__worldLook.getStats();
      return { version: s.version, candles: s.candleCount, gainPct: s.gainPct };
    });
    if (afterSlideStats.candles !== 64 || Math.abs(afterSlideStats.gainPct + 8.7) > 1e-6) {
      fail(`SLIDE button did not change data: ${JSON.stringify(afterSlideStats)}`);
    }
    const slidePng = await page.screenshot({ fullPage: false });
    const slideImg = decodePng(slidePng);
    const diff1 = pixelDiffRatio(baseline, slideImg);
    if (!(diff1 > 0.005)) fail(`data change 1 pixel diff ${(diff1 * 100).toFixed(3)} % is not over 0.5 %`);

    await page.click('#btn-chop');
    await page.waitForFunction((v) => window.__worldLook.getStats().version > v, afterSlideStats.version, { timeout: 10000 });
    await waitRest(page);
    const afterChopStats = await page.evaluate(() => {
      const s = window.__worldLook.getStats();
      return { version: s.version, candles: s.candleCount, gainPct: s.gainPct };
    });
    if (afterChopStats.candles !== 32 || Math.abs(afterChopStats.gainPct - 1.6) > 1e-6) {
      fail(`CHOP button did not change data: ${JSON.stringify(afterChopStats)}`);
    }
    const chopPng = await page.screenshot({ fullPage: false });
    const chopImg = decodePng(chopPng);
    const diff2 = pixelDiffRatio(slideImg, chopImg);
    if (!(diff2 > 0.005)) fail(`data change 2 pixel diff ${(diff2 * 100).toFixed(3)} % is not over 0.5 %`);

    // 5: 300 frames while the piece moves.
    const beforeTime = await page.evaluate(() => window.__worldLook.getStats().time);
    const moving = await page.evaluate(() => window.__worldLook.benchmarkMoving(300));
    if (!moving || moving.frames !== 300) fail(`benchmark did not run 300 frames (got ${moving && moving.frames})`);
    if (!Number.isFinite(moving.msPerFrame) || !(moving.msPerFrame > 0)) fail(`bad msPerFrame: ${JSON.stringify(moving.msPerFrame)}`);
    const piece = moving.stats;
    if (!piece || !(piece.triangles > 0)) fail(`piece triangles must be > 0: ${JSON.stringify(piece)}`);
    if (!(piece.drawCalls > 0)) fail(`piece draw calls must be > 0: ${JSON.stringify(piece.drawCalls)}`);
    if (piece.candleCount !== 32) fail(`piece candleCount ${piece.candleCount}, expected 32`);
    if (!(piece.time > beforeTime + 4.5)) fail(`piece did not advance over 300 moving frames (${beforeTime} -> ${piece.time})`);
    if (errors.length) fail(`page error(s): ${errors.join(' | ')}`);

    // 4: at rest, update() returns false and 0 frames are drawn over 10 s.
    await page.evaluate(() => window.__worldLook.setMotion(false));
    await waitRest(page);
    const restCheck = await page.evaluate(() => ({
      updateAtRest: window.__worldLook.updateAtRest(),
      pending: window.__worldLook.onDemandStats().pending,
    }));
    if (restCheck.updateAtRest !== false) fail('update() returned true at rest');
    if (restCheck.pending) fail('render loop still has a pending frame at rest');
    const restBefore = await page.evaluate(() => window.__worldLook.getFrames());
    await sleep(10000);
    const restAfter = await page.evaluate(() => window.__worldLook.getFrames());
    const restFrames = restAfter - restBefore;
    if (restFrames !== 0) fail(`expected 0 frames over 10 s at rest, got ${restFrames}`);

    // API self-tests (pure helpers + loop semantics) run in the page module context.
    const selftest = await page.evaluate(async () => {
      const mod = await import('./vault-hologram.js');
      const out = [];
      const check = (name, ok, detail) => out.push({ name, ok: Boolean(ok), detail: detail || '' });
      const near = (a, b, eps = 1e-6) => Math.abs(a - b) <= eps;

      const ll = mod.parseLatLon(95, 190);
      check('parseLatLon clamps lat and wraps lon', ll.lat === 90 && near(ll.lon, -170), JSON.stringify(ll));
      const ll0 = mod.parseLatLon('bad', undefined);
      check('parseLatLon falls back to 0', ll0.lat === 0 && ll0.lon === 0, JSON.stringify(ll0));
      const u0 = mod.latLonToUnit(0, 0);
      check('latLonToUnit(0,0) is +X unit', near(u0.x, 1) && near(u0.y, 0) && near(u0.z, 0) && near(u0.length(), 1));
      const up = mod.latLonToUnit(90, 0);
      check('latLonToUnit(90,0) is +Y unit', near(up.y, 1) && near(up.length(), 1));
      const u30 = mod.latLonToUnit(30, 60);
      check('latLonToUnit is unit length', near(u30.length(), 1, 1e-9));

      const empty = mod.validateVaultData(null);
      check('validateVaultData(null) is empty', empty.candles.length === 0 && empty.accepted === 0 && empty.gainPct === 0);
      const valid = [];
      for (let i = 0; i < 100; i++) valid.push({ o: 100 + i, h: 102 + i, l: 99 + i, c: 101 + i });
      const mixed = mod.validateVaultData({
        candles: [...valid, null, 'x', { o: 'a', h: 1, l: 1, c: 1 }, { o: 1, h: NaN, l: 1, c: 1 }],
        gainPct: 3.5,
      });
      check('validateVaultData counts rows',
        mixed.raw === 104 && mixed.accepted === 96 && mixed.truncated === 4 && mixed.ignored === 2 && mixed.dropped === 2,
        JSON.stringify({ raw: mixed.raw, accepted: mixed.accepted, truncated: mixed.truncated, ignored: mixed.ignored, dropped: mixed.dropped }));
      check('validateVaultData keeps newest 96', mixed.candles.length === 96 && mixed.candles[0].o === 104 && mixed.candles[95].o === 199);
      const norm = mod.validateVaultData({ candles: [{ o: 10, h: 5, l: 12, c: 8 }], gainPct: 'bad' });
      check('validateVaultData normalises h/l and bad gain',
        norm.candles[0].h === 10 && norm.candles[0].l === 8 && norm.gainPct === 0 && norm.accepted === 1);

      const upCandles = [
        { o: 10, h: 12, l: 9, c: 11 },
        { o: 11, h: 13, l: 10, c: 12 },
        { o: 12, h: 14, l: 11, c: 13 },
        { o: 13, h: 15, l: 12, c: 14 },
      ];
      const lay = mod.computeChartLayout(upCandles, 12.4, 0.84, 0.36);
      check('layout has one body and wick per candle', lay.bodies.length === 4 && lay.wicks.length === 4);
      check('layout bodies are ordered left to right',
        lay.bodies[0].x < lay.bodies[1].x && lay.bodies[1].x < lay.bodies[2].x && lay.bodies[2].x < lay.bodies[3].x);
      check('layout stays inside chart bounds',
        lay.bodies.every((b) => Math.abs(b.x) + b.w / 2 <= 0.42 + 1e-9 && Math.abs(b.y) + b.h / 2 <= 0.18 + 1e-9));
      check('layout marks up candles', lay.bodies.every((b) => b.up === true));
      const layDown = mod.computeChartLayout(
        upCandles.map((c) => ({ o: c.c, h: c.h, l: c.l, c: c.o })), -8.7, 0.84, 0.36);
      check('layout marks down candles', layDown.bodies.every((b) => b.up === false));
      check('gain line starts at zero and ends with the gain sign',
        near(lay.gainPoints[0].y, 0, 1e-6) && lay.gainPoints[lay.gainPoints.length - 1].y > 0 &&
        layDown.gainPoints[layDown.gainPoints.length - 1].y < 0);
      check('gain line spans the chart width',
        near(lay.gainPoints[0].x, -0.42) && near(lay.gainPoints[lay.gainPoints.length - 1].x, 0.42));
      check('gain colour follows sign', lay.gainColor !== layDown.gainColor && lay.gainColor.length > 0);
      const one = mod.computeChartLayout([upCandles[0]], 5, 0.84, 0.36);
      check('one candle still draws a gain line', one.bodies.length === 1 && one.gainPoints.length === 2);
      const none = mod.computeChartLayout([], 5, 0.84, 0.36);
      check('empty data draws nothing', none.bodies.length === 0 && none.gainPoints.length === 0);

      // render-on-demand loop: coalesces invalidations, stops when render returns false.
      const scheduled = [];
      const cancelled = [];
      let renders = 0;
      let moving = true;
      let hidden = false;
      const loop = mod.createOnDemandLoop({
        render: () => { renders++; return moving; },
        requestFrame: (cb) => { scheduled.push(cb); return scheduled.length; },
        cancelFrame: (id) => { cancelled.push(id); },
        isHidden: () => hidden,
      });
      loop.invalidate();
      loop.invalidate();
      check('loop coalesces invalidations', scheduled.length === 1);
      scheduled.shift()(16);
      check('loop renders one frame per tick', renders === 1 && scheduled.length === 1);
      moving = false;
      scheduled.shift()(32);
      check('loop stops when render returns false', renders === 2 && scheduled.length === 0);
      hidden = true;
      loop.invalidate();
      check('loop schedules nothing while hidden', scheduled.length === 0);
      hidden = false;
      loop.invalidate();
      check('loop catches up after hidden', scheduled.length === 1);
      loop.destroy();
      check('loop destroy cancels pending', cancelled.length >= 1 && loop.stats().destroyed === true);
      return out;
    });
    const badTests = selftest.filter((t) => !t.ok);
    if (badTests.length) fail(`API self-tests failed: ${badTests.map((t) => `${t.name} (${t.detail})`).join('; ')}`);

    // Lifecycle: setData replaces without leaking meshes; dispose removes the piece.
    const lifecycle = await page.evaluate(() => {
      const w = window.__worldLook;
      const before = w.meshCount();
      w.setData(w.demoData());
      const afterSet = w.meshCount();
      const s = w.getStats();
      const disposed = w.disposePiece();
      const afterDispose = w.getStats();
      return {
        before, afterSet,
        accepted: s.accepted,
        beforeDispose: disposed.before,
        afterDisposeMeshes: disposed.after,
        destroyed: afterDispose.destroyed,
        sceneMeshes: w.meshCount(),
      };
    });
    if (lifecycle.before !== lifecycle.afterSet) fail(`setData leaked meshes: ${lifecycle.before} -> ${lifecycle.afterSet}`);
    if (lifecycle.accepted !== 32) fail(`setData(demoData) accepted ${lifecycle.accepted}, expected 32`);
    if (!lifecycle.destroyed) fail('getStats() should report destroyed after dispose');
    if (!(lifecycle.beforeDispose > lifecycle.afterDisposeMeshes) || lifecycle.afterDisposeMeshes !== 1 || lifecycle.sceneMeshes !== 1) {
      fail(`dispose did not remove piece meshes: ${JSON.stringify(lifecycle)}`);
    }

    if (errors.length) fail(`page error(s): ${errors.join(' | ')}`);
    if (consoleErrors.length) fail(`console error(s): ${consoleErrors.join(' | ')}`);
    if (failedRequests.length) fail(`failed request(s): ${failedRequests.join(' | ')}`);

    console.log('L15 check — 1707x960 headless Chromium');
    console.log(`GL: ${gl.version} | ${gl.renderer}`);
    console.log(`page errors: ${errors.length}`);
    console.log(`still.png: ${stillInfo.width}x${stillInfo.height}, ${stillBytes.length} bytes`);
    console.log(`data change 1 (RALLY -> SLIDE): pixel diff ${(diff1 * 100).toFixed(2)} %`);
    console.log(`data change 2 (SLIDE -> CHOP): pixel diff ${(diff2 * 100).toFixed(2)} %`);
    console.log(`moving frames: ${moving.frames}, ${moving.msPerFrame.toFixed(3)} ms/frame (${moving.totalMs.toFixed(1)} ms total)`);
    console.log(`piece: candles=${piece.candleCount} triangles=${piece.triangles} drawCalls=${piece.drawCalls} gainPct=${piece.gainPct}`);
    console.log(`frames at rest over 10 s: ${restFrames}`);
    console.log(`api self-checks: ${selftest.length} passed, lifecycle passed`);
    console.log('PASS world_look/L15-vault-hologram-git31');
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
