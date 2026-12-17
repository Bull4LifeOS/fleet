#!/usr/bin/env node
// L9 harbour check: opens index.html in headless Chromium (Playwright) at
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
const VIEW_W = 1707;
const VIEW_H = 960;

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

async function waitRest(page, timeout = 20000) {
  await page.waitForFunction(() => {
    const s = window.__worldLook.getStats();
    return !s.motion && (s.motionLeft || 0) <= 0;
  }, null, { timeout });
  await page.waitForFunction(() => {
    const st = window.__worldLook.onDemandStats();
    return st && st.pending === false;
  }, null, { timeout }).catch(() => {});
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
    const page = await browser.newPage({ viewport: { width: VIEW_W, height: VIEW_H }, deviceScaleFactor: 1 });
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
    if (!stillSize || stillSize.width !== VIEW_W || stillSize.height !== VIEW_H) {
      fail(`still.png must be ${VIEW_W}x${VIEW_H}, got ${JSON.stringify(stillSize)}`);
    }
    const stillImg = decodePng(stillBytes);
    const initialStats = await page.evaluate(() => window.__worldLook.getStats());
    if (initialStats.motion || initialStats.motionLeft > 0) {
      fail(`piece is still moving at 5 s: ${JSON.stringify({ motion: initialStats.motion, motionLeft: initialStats.motionLeft })}`);
    }
    if (initialStats.shipsShown !== 2 || initialStats.landedLastHour !== 1) {
      fail(`demo state 0 wrong: ${JSON.stringify({ shipsShown: initialStats.shipsShown, landedLastHour: initialStats.landedLastHour })}`);
    }

    // 3. Data changed twice through the demo buttons; picture differs each time.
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
    if (!(stats1.shipsShown === 7 && stats2.shipsShown === 12)) {
      fail(`ships at quay did not follow min(docked,12): ${initialStats.shipsShown} -> ${stats1.shipsShown} -> ${stats2.shipsShown}`);
    }
    if (!(stats1.landedLastHour === 5 && stats2.landedLastHour === 9)) {
      fail(`landedLastHour did not advance: ${initialStats.landedLastHour} -> ${stats1.landedLastHour} -> ${stats2.landedLastHour}`);
    }
    if (!(stats1.swingsScheduled === 5 && stats1.swingsDone === 5 && stats2.swingsScheduled === 9 && stats2.swingsDone === 9)) {
      fail(`one swing per landed row did not complete: ${JSON.stringify({
        s1: [stats1.swingsScheduled, stats1.swingsDone], s2: [stats2.swingsScheduled, stats2.swingsDone],
      })}`);
    }

    // Module pure-helper checks.
    const api = await page.evaluate(() => {
      const p = window.__worldLook.api;
      if (!p) return { ok: false, reason: 'api not exposed' };
      const q = p.orientationAt(0, 0);
      const qS = p.orientationAt(-90, 0);
      const rotate = (quat, v) => {
        const x = v[0], y = v[1], z = v[2];
        const ix = quat.w * x + quat.y * z - quat.z * y;
        const iy = quat.w * y + quat.z * x - quat.x * z;
        const iz = quat.w * z + quat.x * y - quat.y * x;
        const iw = -quat.x * x - quat.y * y - quat.z * z;
        return [
          ix * quat.w + iw * -quat.x + iy * -quat.z - iz * -quat.y,
          iy * quat.w + iw * -quat.y + iz * -quat.x - ix * -quat.z,
          iz * quat.w + iw * -quat.z + ix * -quat.y - iy * -quat.x,
        ];
      };
      const near = (a, b, eps = 1e-6) => Math.hypot(a[0] - b[0], a[1] - b[1], a[2] - b[2]) < eps;
      const v = (vec) => [vec.x, vec.y, vec.z];
      const parse = (d) => {
        const r = p.parseHarbour(d);
        return { docked: r.docked, landedLastHour: r.landedLastHour, ships: r.ships, tallyLit: r.tallyLit };
      };
      const swings9 = p.planSwings(9);
      const byCrane = new Map();
      for (const s of swings9) {
        if (!byCrane.has(s.crane)) byCrane.set(s.crane, []);
        byCrane.get(s.crane).push(s);
      }
      let overlap = false;
      for (const list of byCrane.values()) {
        list.sort((a, b) => a.start - b.start);
        for (let i = 1; i < list.length; i++) {
          if (list[i].start < list[i - 1].end - 1e-9) overlap = true;
        }
      }
      const loopEvents = [];
      const queued = [];
      const loop = p.createOnDemandLoop({
        render: () => loopEvents.shift() === true,
        requestFrame: (cb) => { queued.push(cb); return queued.length; },
        cancelFrame: () => {},
      });
      const inv1 = loop.invalidate();
      const inv2 = loop.invalidate();
      const st1 = loop.stats();
      loopEvents.push(false);
      const cb = queued.shift();
      cb(1000);
      const frames1 = loop.framesRendered;
      loopEvents.push(true);
      const inv3 = loop.invalidate();
      const cb2 = queued.shift();
      loopEvents.push(false);
      cb2(1016);
      const frames2 = loop.framesRendered;
      loop.setHidden(true);
      const stHidden = loop.stats();
      const invHidden = loop.invalidate();
      loop.setHidden(false);
      const stShown = loop.stats();
      queued.shift()(1032);
      loop.destroy();
      const invDestroyed = loop.invalidate();
      return {
        ok: true,
        berthCount: p.BERTH_COUNT,
        craneCount: p.CRANE_COUNT,
        swingDuration: p.SWING_DURATION,
        parse7: parse({ docked: 7, landedLastHour: 5 }),
        parseCap: parse({ docked: 20, landedLastHour: 14 }),
        parseNeg: parse({ docked: -3, landedLastHour: -2 }),
        parseNull: parse(null),
        parseStr: parse({ docked: '4', landedLastHour: '2.9' }),
        swings0: p.planSwings(0).length,
        swings1: p.planSwings(1),
        swings9,
        overlap,
        lat00: v(p.latLonToUnit(0, 0)),
        lat90: v(p.latLonToUnit(90, 0)),
        lat090: v(p.latLonToUnit(0, 90)),
        upQ: rotate(q, [0, 1, 0]),
        upQS: rotate(qS, [0, 1, 0]),
        zQS: rotate(qS, [0, 0, 1]),
        nearChecks: {
          lat00: near(v(p.latLonToUnit(0, 0)), [1, 0, 0]),
          lat90: near(v(p.latLonToUnit(90, 0)), [0, 1, 0]),
          lat090: near(v(p.latLonToUnit(0, 90)), [0, 0, 1]),
          upQ: near(rotate(q, [0, 1, 0]), [1, 0, 0], 1e-5),
          upQS: near(rotate(qS, [0, 1, 0]), [0, -1, 0], 1e-5),
          zQS: near(rotate(qS, [0, 0, 1]), [0, 0, -1], 1e-5),
        },
        loop: {
          inv1, inv2, inv3, invHidden, invDestroyed,
          queuedAfterTwo: queued.length,
          frames1, frames2, framesFinal: loop.framesRendered,
          coalesced: st1.coalesced,
          stHidden, stShown,
        },
      };
    });
    if (!api.ok) fail(`module api check: ${api.reason}`);
    if (api.berthCount !== 12) fail(`BERTH_COUNT should be 12, got ${api.berthCount}`);
    if (!(api.craneCount >= 2 && api.craneCount <= 4)) fail(`CRANE_COUNT must be two to four, got ${api.craneCount}`);
    if (!(api.swingDuration > 0)) fail(`SWING_DURATION must be positive, got ${api.swingDuration}`);
    if (JSON.stringify(api.parse7) !== JSON.stringify({ docked: 7, landedLastHour: 5, ships: 7, tallyLit: 5 })) {
      fail(`parseHarbour(7,5) wrong: ${JSON.stringify(api.parse7)}`);
    }
    if (JSON.stringify(api.parseCap) !== JSON.stringify({ docked: 20, landedLastHour: 14, ships: 12, tallyLit: 12 })) {
      fail(`parseHarbour(20,14) wrong: ${JSON.stringify(api.parseCap)}`);
    }
    if (JSON.stringify(api.parseNeg) !== JSON.stringify({ docked: 0, landedLastHour: 0, ships: 0, tallyLit: 0 })) {
      fail(`parseHarbour(negative) wrong: ${JSON.stringify(api.parseNeg)}`);
    }
    if (JSON.stringify(api.parseNull) !== JSON.stringify({ docked: 0, landedLastHour: 0, ships: 0, tallyLit: 0 })) {
      fail(`parseHarbour(null) wrong: ${JSON.stringify(api.parseNull)}`);
    }
    if (JSON.stringify(api.parseStr) !== JSON.stringify({ docked: 4, landedLastHour: 2, ships: 4, tallyLit: 2 })) {
      fail(`parseHarbour(strings) wrong: ${JSON.stringify(api.parseStr)}`);
    }
    if (api.swings0 !== 0) fail(`planSwings(0) should be empty, got ${api.swings0}`);
    if (api.swings1.length !== 1 || api.swings1[0].crane !== 0 || Math.abs(api.swings1[0].end - api.swingDuration) > 1e-9) {
      fail(`planSwings(1) wrong: ${JSON.stringify(api.swings1)}`);
    }
    if (api.swings9.length !== 9) fail(`planSwings(9) should schedule 9 swings, got ${api.swings9.length}`);
    if (api.swings9.some((s) => s.crane < 0 || s.crane >= api.craneCount || !Number.isFinite(s.start) || !(s.end > s.start))) {
      fail(`planSwings(9) has an invalid swing: ${JSON.stringify(api.swings9)}`);
    }
    if (api.overlap) fail('planSwings(9) overlaps two swings on the same crane');
    const sortedCranes = [...new Set(api.swings9.map((s) => s.crane))].sort((a, b) => a - b);
    if (sortedCranes.length !== api.craneCount) fail(`planSwings(9) did not use every crane: ${JSON.stringify(sortedCranes)}`);
    for (const [k, ok] of Object.entries(api.nearChecks)) {
      if (!ok) fail(`lat/lon or orientation check failed: ${k}`);
    }
    const lp = api.loop;
    if (!(lp.inv1 === true && lp.inv2 === false && lp.coalesced === 1 && lp.stHidden.pending === false && lp.invHidden === false)) {
      fail(`on-demand loop schedule/coalesce/hidden wrong: ${JSON.stringify(lp)}`);
    }
    if (!lp.stShown.pending) fail(`on-demand loop did not resume after un-hiding: ${JSON.stringify(lp.stShown)}`);
    if (lp.framesFinal !== 3 || lp.inv3 !== true) fail(`on-demand loop frame count wrong: ${JSON.stringify(lp)}`);
    if (lp.invDestroyed !== false) fail('on-demand loop invalidate after destroy must return false');

    // 5. ms per frame over 300 frames while the piece moves.
    const beforeTime = stats2.time;
    const moving = await page.evaluate(() => window.__worldLook.benchmarkMoving(300));
    if (!moving || moving.frames !== 300) fail(`benchmark did not run 300 frames (got ${moving && moving.frames})`);
    if (!Number.isFinite(moving.msPerFrame) || !(moving.msPerFrame > 0)) fail(`bad msPerFrame: ${JSON.stringify(moving.msPerFrame)}`);
    const piece = moving.stats;
    if (!piece || !(piece.triangles > 0)) fail(`piece triangles must be > 0: ${JSON.stringify(piece)}`);
    if (!(piece.drawCalls > 0)) fail(`piece draw calls must be > 0: ${JSON.stringify(piece.drawCalls)}`);
    if (!(moving.animatedFrames > 0)) fail('update() never reported motion during the moving benchmark');
    if (!(piece.time > beforeTime + 4.5)) fail(`moving benchmark did not advance time: ${beforeTime} -> ${piece.time}`);
    if (piece.craneCount !== api.craneCount) fail(`piece craneCount mismatch: ${piece.craneCount}`);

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
    if (!disposal.statsDestroyed) fail('dispose did not mark the piece destroyed');

    if (errors.length) fail(`page error(s): ${errors.join(' | ')}`);
    if (consoleErrors.length) fail(`console error(s): ${consoleErrors.join(' | ')}`);

    console.log('L9 check — 1707x960 headless Chromium');
    console.log(`GL: ${gl.version} | ${gl.renderer}`);
    console.log(`page errors: ${errors.length}`);
    console.log(`still.png: ${stillSize.width}x${stillSize.height}, ${stillBytes.length} bytes`);
    console.log(`data change 1 pixel diff: ${(diff1.fraction * 100).toFixed(3)} % (${diff1.changed}/${diff1.total} px)`);
    console.log(`data change 2 pixel diff: ${(diff2.fraction * 100).toFixed(3)} % (${diff2.changed}/${diff2.total} px)`);
    console.log(`ships at quay: ${initialStats.shipsShown} -> ${stats1.shipsShown} -> ${stats2.shipsShown}`);
    console.log(`landed swings: ${initialStats.swingsDone}/${initialStats.swingsScheduled} -> ${stats1.swingsDone}/${stats1.swingsScheduled} -> ${stats2.swingsDone}/${stats2.swingsScheduled}`);
    console.log(`moving frames: ${moving.frames}, ${moving.msPerFrame.toFixed(3)} ms/frame (${moving.totalMs.toFixed(1)} ms total)`);
    console.log(`piece: ships=${piece.shipsShown} cranes=${piece.craneCount} drawCalls=${piece.drawCalls} triangles=${piece.triangles}`);
    console.log(`frames at rest over 10 s: ${restFrames}`);
    console.log('PASS world_look/L9-harbour-git16');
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
