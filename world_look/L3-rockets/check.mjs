// Headless check for world_look/L3-rockets.
// Serves this folder on localhost, opens index.html in headless Chrome at 1707x960 and checks:
//   1. module self-tests (data parsing, great-circle math, rocket geometry, 60 cap, docked state,
//      flight/landing, progress preservation, dispose) and no page error;
//   2. still.png written after 5 s and 1707x960;
//   3. ms per frame over 300 moving frames (sync frame time with GL finish, plus rAF cadence);
//   4. frame count of 0 over 10 s at rest after setData stops.
// No package is added to the repo: Playwright is resolved from the environment, an existing
// node_modules, or a PLAYWRIGHT_CORE_PATH / PLAYWRIGHT_MODULE path.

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

function fail(message) {
  throw new Error(message);
}

function hasChromium(mod) {
  return Boolean(mod && mod.chromium && typeof mod.chromium.launch === 'function');
}

async function loadPlaywright() {
  const tried = [];
  for (const spec of ['playwright', 'playwright-core']) {
    try {
      const mod = await import(spec);
      if (hasChromium(mod)) return mod;
    } catch (err) {
      tried.push(`${spec}: ${err.message}`);
    }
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
        } catch (err) {
          tried.push(`${spec} from ${path.dirname(base)}: ${err.message}`);
        }
      }
    } catch (err) {
      tried.push(`${base}: ${err.message}`);
    }
  }
  const files = [
    process.env.PLAYWRIGHT_MODULE,
    process.env.PLAYWRIGHT_CORE_PATH,
    '/tmp/pw/node_modules/playwright/index.mjs',
    '/tmp/pw/node_modules/playwright-core/index.mjs',
    path.join(REPO, 'world_lab', 'node_modules', 'playwright', 'index.mjs'),
    path.join(REPO, 'world_lab', 'node_modules', 'playwright-core', 'index.mjs'),
    path.join(REPO, 'node_modules', 'playwright', 'index.mjs'),
    path.join(REPO, 'node_modules', 'playwright-core', 'index.mjs'),
  ].filter(Boolean);
  for (const file of files) {
    if (!existsSync(file)) continue;
    try {
      const mod = await import(pathToFileURL(file).href);
      if (hasChromium(mod)) return mod;
    } catch (err) {
      tried.push(`${file}: ${err.message}`);
    }
  }
  fail(`Playwright not found; set PLAYWRIGHT_CORE_PATH or PLAYWRIGHT_MODULE. Tried: ${tried.slice(0, 4).join(' | ')}`);
}

function findChrome() {
  const candidates = [
    process.env.CHROME_PATH,
    '/usr/bin/google-chrome',
    '/usr/bin/google-chrome-stable',
    '/usr/bin/chromium',
    '/usr/bin/chromium-browser',
    '/snap/bin/chromium',
  ].filter(Boolean);
  for (const candidate of candidates) {
    if (existsSync(candidate)) return candidate;
  }
  return undefined;
}

function startServer() {
  const server = http.createServer(async (req, res) => {
    try {
      const url = new URL(req.url, 'http://localhost');
      const rel = url.pathname === '/' ? 'index.html' : decodeURIComponent(url.pathname.slice(1));
      if (rel === 'favicon.ico') {
        res.writeHead(204);
        res.end();
        return;
      }
      const file = path.resolve(HERE, rel);
      if (file !== HERE && !file.startsWith(HERE + path.sep)) {
        res.writeHead(403);
        res.end('forbidden');
        return;
      }
      const body = await readFile(file);
      res.writeHead(200, {
        'content-type': MIME[path.extname(file)] || 'application/octet-stream',
        'cache-control': 'no-store',
      });
      res.end(body);
    } catch {
      res.writeHead(404);
      res.end('not found');
    }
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
  for (let i = 0; i < sig.length; i += 1) if (buf[i] !== sig[i]) return null;
  if (buf.toString('ascii', 12, 16) !== 'IHDR') return null;
  return { width: buf.readUInt32BE(16), height: buf.readUInt32BE(20) };
}

const sleep = (ms) => new Promise((resolve) => setTimeout(resolve, ms));

// Runs inside the browser page: exercises every exported helper and the addPiece lifecycle.
async function moduleSelfTests() {
  const THREE = await import('three');
  const m = await import('./rockets.js');
  const checks = [];
  const ok = (name, cond) => {
    if (!cond) throw new Error(`self-test failed: ${name}`);
    checks.push(name);
  };
  const near = (a, b, eps = 1e-6) => Math.abs(a - b) <= eps;

  // latLonToUnit
  const u00 = m.latLonToUnit(0, 0);
  ok('latLon 0,0 is +X', near(u00.x, 1) && near(u00.y, 0) && near(u00.z, 0));
  const uN = m.latLonToUnit(90, 0);
  ok('latLon north pole is +Y', near(uN.x, 0) && near(uN.y, 1) && near(uN.z, 0));
  const uE = m.latLonToUnit(0, 90);
  ok('latLon 0,90 is +Z', near(uE.x, 0) && near(uE.y, 0) && near(uE.z, 1));
  ok('latLon unit length', near(m.latLonToUnit(23, -47).length(), 1, 1e-9));

  // parseLatLon
  ok('parseLatLon accepts numbers', m.parseLatLon({ lat: 12, lon: -34 }).lat === 12);
  ok('parseLatLon clamps lat', m.parseLatLon({ lat: 120, lon: 5 }).lat === 90);
  ok('parseLatLon rejects bad lat', m.parseLatLon({ lat: 'x', lon: 0 }) === null);
  ok('parseLatLon rejects null', m.parseLatLon(null) === null);

  // samePoint
  ok('samePoint equal', m.samePoint({ lat: 10, lon: 20 }, { lat: 10, lon: 20 }));
  ok('samePoint wraps 180', m.samePoint({ lat: 0, lon: 180 }, { lat: 0, lon: -180 }));
  ok('samePoint rejects different', !m.samePoint({ lat: 10, lon: 20 }, { lat: 10, lon: 21 }));

  // parseColor
  const cHex = m.parseColor(0x00ff00, m.DEFAULT_COLOR, new THREE.Color());
  ok('parseColor hex', cHex.g > 0.9 && cHex.r < 0.1);
  const cCss = m.parseColor('#ff0000', m.DEFAULT_COLOR, new THREE.Color());
  ok('parseColor css', cCss.r > 0.9 && cCss.g < 0.1);
  const cBad = m.parseColor('not-a-colour', m.DEFAULT_COLOR, new THREE.Color());
  const cDef = new THREE.Color(m.DEFAULT_COLOR);
  ok('parseColor fallback', near(cBad.r, cDef.r) && near(cBad.g, cDef.g) && near(cBad.b, cDef.b));

  // greatCirclePoint: slerp on the sphere, safe at antipodes
  const from = new THREE.Vector3(1, 0, 0);
  const to = new THREE.Vector3(0, 1, 0);
  const mid = m.greatCirclePoint(from, to, 0.5, new THREE.Vector3());
  ok('greatCircle midpoint', near(mid.x, Math.SQRT1_2, 1e-6) && near(mid.y, Math.SQRT1_2, 1e-6) && near(mid.z, 0, 1e-6));
  ok('greatCircle unit length', near(mid.length(), 1, 1e-6));
  const start = m.greatCirclePoint(from, to, 0, new THREE.Vector3());
  ok('greatCircle t=0', near(start.x, 1, 1e-6) && near(start.y, 0, 1e-6));
  const end = m.greatCirclePoint(from, to, 1, new THREE.Vector3());
  ok('greatCircle t=1', near(end.x, 0, 1e-6) && near(end.y, 1, 1e-6));
  const anti = m.greatCirclePoint(new THREE.Vector3(1, 0, 0), new THREE.Vector3(-1, 0, 0), 0.5, new THREE.Vector3());
  ok('greatCircle antipode unit', near(anti.length(), 1, 1e-6) && near(anti.x, 0, 1e-6));

  // buildRocketGeometry: one merged low-poly body + fins, centred on the origin
  const geo = m.buildRocketGeometry(12);
  ok('rocket geometry position attribute', geo.attributes.position && geo.attributes.position.count > 0);
  ok('rocket geometry normal attribute', geo.attributes.normal && geo.attributes.normal.count === geo.attributes.position.count);
  ok('rocket geometry triangles', geo.attributes.position.count % 3 === 0 && geo.attributes.position.count / 3 > 50);
  geo.computeBoundingSphere();
  ok('rocket geometry centred', geo.boundingSphere.radius > 0.2 && geo.boundingSphere.radius < 1.2);
  geo.dispose();

  // addPiece lifecycle
  const scene = new THREE.Scene();
  const camera = new THREE.PerspectiveCamera(42, 16 / 9, 0.1, 200);
  let threw = false;
  try { m.addPiece(null, camera); } catch { threw = true; }
  ok('addPiece refuses missing scene', threw);
  const piece = m.addPiece(scene, camera, { planetRadius: 10 });
  ok('addPiece API', typeof piece.setData === 'function' && typeof piece.update === 'function' && typeof piece.dispose === 'function');
  ok('addPiece adds one group', scene.children.length === 1);
  ok('max rockets is 60', m.MAX_ROCKETS === 60);

  // Cap at 60 and count overflow.
  const many = [];
  for (let i = 0; i < 65; i += 1) {
    many.push({ id: `r${i}`, from: { lat: 0, lon: 0 }, to: { lat: 10 + (i % 60), lon: 60 }, color: 0xffc45c });
  }
  piece.setData(many);
  let s = piece.stats();
  ok('caps data at 60', s.total === 60 && s.overflow === 5 && s.rejected === 0);

  // Malformed input is skipped and counted.
  piece.setData([null, {}, { from: { lat: 'x', lon: 0 }, to: { lat: 1, lon: 1 } }, { docked: true }]);
  s = piece.stats();
  ok('malformed items rejected', s.total === 0 && s.rejected === 4);

  // Docked state: an agent waiting on a region, no frames needed.
  piece.setData([{ id: 'wait', docked: true, at: { lat: 10, lon: 20 }, color: 0xffc45c }]);
  s = piece.stats();
  ok('docked state counted', s.total === 1 && s.docked === 1 && s.flying === 0 && !s.animating);
  ok('docked needs no update', piece.update(0.1) === false && piece.isAnimating() === false);
  ok('docked draws body', s.drawCalls === 1 && s.triangles > 0);

  // Same start and end is a waiting agent, not a flight.
  piece.setData([{ id: 'same', from: { lat: 5, lon: 5 }, to: { lat: 5, lon: 5 } }]);
  s = piece.stats();
  ok('same endpoints dock', s.total === 1 && s.docked === 1 && s.flying === 0);

  // Flight: body + arc + trail (3 draw calls), lands and docks after arrival fade.
  piece.setData([{ id: 'f', from: { lat: 0, lon: 0 }, to: { lat: 0, lon: 90 }, color: '#ffcc66', duration: 2 }]);
  s = piece.stats();
  ok('flight counted', s.total === 1 && s.flying === 1 && s.animating === true);
  ok('flight update returns true', piece.update(0.5) === true);
  s = piece.stats();
  ok('flight draws 3 calls', s.drawCalls === 3 && s.triangles > 0 && s.arcSamples === m.ARC_SAMPLES);
  piece.update(1.6);
  s = piece.stats();
  ok('arrived flight still fading', s.flying === 1 && s.docked === 0);
  piece.update(0.9);
  s = piece.stats();
  ok('landed flight docks', s.flying === 0 && s.docked === 1 && s.animating === false);
  ok('docked after landing needs no update', piece.update(0.1) === false);

  // setData keeps progress by id when endpoints are unchanged.
  piece.setData([{ id: 'p', from: { lat: 0, lon: 0 }, to: { lat: 0, lon: 90 }, duration: 2 }]);
  piece.update(1.0);
  piece.setData([{ id: 'p', from: { lat: 0, lon: 0 }, to: { lat: 0, lon: 90 }, duration: 2 }]);
  piece.update(1.9);
  s = piece.stats();
  ok('progress kept by id', s.docked === 1 && s.flying === 0);

  // dispose removes the group and is idempotent.
  piece.dispose();
  ok('dispose removes group', scene.children.length === 0);
  let disposeAgain = false;
  try { piece.dispose(); piece.setData([]); piece.update(0.1); } catch { disposeAgain = true; }
  ok('dispose is safe to repeat', !disposeAgain);

  return { count: checks.length, names: checks };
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
      ],
    };
    if (executablePath) launchOpts.executablePath = executablePath;
    browser = await chromium.launch(launchOpts);
    const page = await browser.newPage({
      viewport: { width: 1707, height: 960 },
      deviceScaleFactor: 1,
    });
    page.on('pageerror', (err) => errors.push(String((err && err.stack) || err)));
    page.on('console', (msg) => {
      if (msg.type() === 'error') consoleErrors.push(msg.text());
    });

    const response = await page.goto(url, { waitUntil: 'load', timeout: 60000 });
    if (!response || !response.ok()) {
      fail(`index.html failed to load (status ${response ? response.status() : 'none'})`);
    }
    await page.waitForFunction(() => window.__worldLookDemo && window.__worldLookDemo.ready === true, null, { timeout: 60000 });

    console.error('DBG selftest start'); const selftest = await page.evaluate(moduleSelfTests); console.error('DBG selftest done', selftest && selftest.count);

    // Requirement: still.png written after 5 s, 1707x960.
    await sleep(5000);
    console.error('DBG shot start'); await page.screenshot({ path: STILL, fullPage: false }); console.error('DBG shot done');
    const stillBytes = await readFile(STILL);
    const size = pngSize(stillBytes);
    if (!size || size.width !== 1707 || size.height !== 960) {
      fail(`still.png must be 1707x960, got ${JSON.stringify(size)}`);
    }

    // Requirement: ms per frame over 300 frames while the piece moves.
    console.error('DBG bench start'); const bench = await page.evaluate(() => window.__worldLookDemo.benchmarkMoving(300)); console.error('DBG bench done');
    const moving = bench.stats;
    if (moving.state !== 'moving' || moving.movingFrames < 300) {
      fail(`piece stopped moving before 300 frames (movingFrames=${moving.movingFrames}, state=${moving.state})`);
    }
    if (moving.sampleFrames < 300) {
      fail(`expected 300 measured moving frames, got ${moving.sampleFrames}`);
    }
    for (const key of ['frameMs', 'intervalMs']) {
      const t = moving[key];
      if (!t || !Number.isFinite(t.mean) || !(t.mean > 0) || !Number.isFinite(t.p50) || !Number.isFinite(t.p95)) {
        fail(`bad ${key}: ${JSON.stringify(t)}`);
      }
    }
    if (!moving.piece || moving.piece.maxRockets !== 60 || moving.piece.total > 60 || moving.piece.total < 1) {
      fail(`piece stats unexpected: ${JSON.stringify(moving.piece)}`);
    }
    if (!moving.piece.docked || moving.piece.docked < 1) {
      fail(`demo must show the docked state: ${JSON.stringify(moving.piece)}`);
    }
    if (!(moving.piece.drawCalls >= 1 && moving.piece.drawCalls <= 4)) {
      fail(`piece draw calls out of range: ${moving.piece.drawCalls}`);
    }
    if (!(moving.piece.triangles > 0)) fail('piece triangles must be > 0');
    if (!moving.renderer || !moving.renderer.renderer) fail('missing headless GL renderer string');
    if (!moving.sceneInfo || !(moving.sceneInfo.calls >= 1) || !(moving.sceneInfo.triangles > 0)) {
      fail(`missing renderer.info stats: ${JSON.stringify(moving.sceneInfo)}`);
    }

    // Requirement: 0 frames over 10 s at rest after setData stops.
    console.error('DBG settle start'); await page.evaluate(() => window.__worldLookDemo.settle()); console.error('DBG settle done');
    await page.waitForFunction(() => window.__worldLookDemo.stats().state === 'rest', null, { timeout: 10000 });
    await sleep(100);
    const restBefore = await page.evaluate(() => window.__worldLookDemo.frameCount());
    const animatingAtRest = await page.evaluate(() => window.__worldLookDemo.isAnimating());
    const restPiece = await page.evaluate(() => window.__worldLookDemo.stats().piece);
    await sleep(10000);
    const restAfter = await page.evaluate(() => window.__worldLookDemo.frameCount());
    const restFrames = restAfter - restBefore;
    if (animatingAtRest) fail('piece reports animating at rest');
    if (restPiece.flying !== 0 || restPiece.docked !== restPiece.total) {
      fail(`piece not fully docked at rest: ${JSON.stringify(restPiece)}`);
    }
    if (restFrames !== 0) fail(`expected 0 frames over 10 s at rest, got ${restFrames}`);
    if (errors.length) fail(`page error(s): ${errors.join(' | ')}`);
    if (consoleErrors.length) fail(`console error(s): ${consoleErrors.join(' | ')}`);

    const fmt = (n) => Number(n).toFixed(2);
    const lines = [
      `self-tests: ${selftest.count} passed`,
      `GL: ${moving.renderer.renderer} (${moving.renderer.version})`,
      `still.png: ${size.width}x${size.height}, ${stillBytes.length} bytes`,
      `moving frames: ${moving.movingFrames} (measured ${moving.sampleFrames})`,
      `ms/frame (update+render+finish): mean=${fmt(moving.frameMs.mean)} p50=${fmt(moving.frameMs.p50)} p95=${fmt(moving.frameMs.p95)}`,
      `frame interval ms (300-frame moving bench): mean=${fmt(moving.intervalMs.mean)} p50=${fmt(moving.intervalMs.p50)} p95=${fmt(moving.intervalMs.p95)}`,
      `piece: total=${moving.piece.total} flying=${moving.piece.flying} docked=${moving.piece.docked} drawCalls=${moving.piece.drawCalls} triangles=${moving.piece.triangles}`,
      `scene renderer.info: calls=${moving.sceneInfo.calls} triangles=${moving.sceneInfo.triangles}`,
      `frames at rest over 10 s: ${restFrames}`,
    ];
    for (const line of lines) console.log(line);
    console.log('PASS world_look/L3-rockets');
  } finally {
    if (browser) await browser.close().catch(() => {});
    await new Promise((resolve) => server.close(resolve));
  }
}

main().catch((err) => {
  console.error(`FAIL: ${err && err.message ? err.message : err}`);
  process.exitCode = 1;
});
