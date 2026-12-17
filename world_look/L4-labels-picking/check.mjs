#!/usr/bin/env node
import http from 'node:http';
import { readFile } from 'node:fs/promises';
import { existsSync } from 'node:fs';
import path from 'node:path';
import { fileURLToPath, pathToFileURL } from 'node:url';
import { createRequire } from 'node:module';

const HERE = path.dirname(fileURLToPath(import.meta.url));
const REPO = path.resolve(HERE, '..', '..');
const STILL = path.join(HERE, 'still.png');
const VIEW_WIDTH = 1707;
const VIEW_HEIGHT = 960;
const EXPECTED_LABELS = [
  'engine', 'bot', 'app', 'free fleet', 'phones',
  'runners', 'machines', 'plan', 'models', 'HQ',
  'rocket 1', 'rocket 2', 'rocket 3', 'rocket 4',
];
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

function boxOverlaps(a, b) {
  return a.x < b.x + b.w - 0.01
    && b.x < a.x + a.w - 0.01
    && a.y < b.y + b.h - 0.01
    && b.y < a.y + a.h - 0.01;
}

function pointBoxDistance(cx, cy, box) {
  const dx = Math.max(box.x - cx, 0, cx - (box.x + box.w));
  const dy = Math.max(box.y - cy, 0, cy - (box.y + box.h));
  return Math.hypot(dx, dy);
}

function farthestCornerDistance(cx, cy, box) {
  const xs = [box.x, box.x + box.w];
  const ys = [box.y, box.y + box.h];
  let max = 0;
  for (const x of xs) for (const y of ys) max = Math.max(max, Math.hypot(x - cx, y - cy));
  return max;
}

// The lead FIX (03:36Z): every label must be whole, inside the viewport, never overlap
// another label, and never cross the planet silhouette edge. Labels that cannot fit as
// a full on-globe pill become a small edge chip outside the rim with an arrow.
function verifyLabelLayout(layout) {
  const { labels, disc, width, height } = layout;
  if (!Array.isArray(labels)) fail('window.__worldLook.getLabels() must return the label layout array');
  if (!disc || !Number.isFinite(disc.x) || !Number.isFinite(disc.y) || !(disc.r > 0)) {
    fail(`window.__worldLook.getPlanetCircle() must return {x, y, r}, got ${JSON.stringify(disc)}`);
  }
  if (labels.length !== EXPECTED_LABELS.length) {
    fail(`expected ${EXPECTED_LABELS.length} labels, got ${labels.length}`);
  }
  const seenText = new Set();
  let fullCount = 0;
  let chipCount = 0;
  for (const lab of labels) {
    if (!lab || typeof lab.text !== 'string') fail(`bad label record: ${JSON.stringify(lab)}`);
    if (seenText.has(lab.text)) fail(`duplicate label text "${lab.text}"`);
    seenText.add(lab.text);
    if (!EXPECTED_LABELS.includes(lab.text)) fail(`unexpected label text "${lab.text}"`);
    if (lab.mode !== 'full' && lab.mode !== 'chip') fail(`label "${lab.text}" has bad mode "${lab.mode}"`);
    const rect = lab.domRect;
    if (!rect || !(rect.w > 0) || !(rect.h > 0)) fail(`label "${lab.text}" has no rendered box: ${JSON.stringify(rect)}`);
    if (lab.display === 'none' || lab.visibility === 'hidden' || !(lab.opacity >= 0.99)) {
      fail(`label "${lab.text}" is not fully visible (display=${lab.display}, visibility=${lab.visibility}, opacity=${lab.opacity})`);
    }
    if (lab.textContent !== lab.text) fail(`label "${lab.text}" DOM text is "${lab.textContent}"`);
    if (lab.clipped) fail(`label "${lab.text}" is clipped inside its own box`);

    // Whole: fully inside the viewport, not cut by any screen edge.
    if (rect.x < -0.01 || rect.y < -0.01 || rect.x + rect.w > width + 0.01 || rect.y + rect.h > height + 0.01) {
      fail(`label "${lab.text}" is cut by the viewport edge: ${JSON.stringify(rect)} in ${width}x${height}`);
    }

    // Whole vs the planet's edge: the box must lie wholly inside the silhouette or
    // wholly outside it; never straddle the rim (which is what used to cut labels).
    const minDist = pointBoxDistance(disc.x, disc.y, rect);
    const maxDist = farthestCornerDistance(disc.x, disc.y, rect);
    const tol = 0.5;
    if (minDist < disc.r - tol && maxDist > disc.r + tol) {
      fail(`label "${lab.text}" crosses the planet edge (minDist=${minDist.toFixed(1)}, maxDist=${maxDist.toFixed(1)}, R=${disc.r.toFixed(1)})`);
    }
    if (lab.mode === 'full') {
      fullCount += 1;
      if (maxDist > disc.r + tol) fail(`full label "${lab.text}" overlaps the planet edge (maxDist=${maxDist.toFixed(1)}, R=${disc.r.toFixed(1)})`);
    } else {
      chipCount += 1;
      if (minDist < disc.r - tol) fail(`edge chip "${lab.text}" overlaps the planet edge (minDist=${minDist.toFixed(1)}, R=${disc.r.toFixed(1)})`);
      if (!lab.hasArrow) fail(`edge chip "${lab.text}" must show an arrow`);
    }
  }
  if (fullCount + chipCount !== labels.length) fail('label mode count mismatch');
  if (chipCount < 1) fail('expected at least one edge chip for labels that cannot fit on the globe');

  for (let i = 0; i < labels.length; i += 1) {
    for (let j = i + 1; j < labels.length; j += 1) {
      if (boxOverlaps(labels[i].domRect, labels[j].domRect)) {
        fail(`labels "${labels[i].text}" and "${labels[j].text}" overlap: ${JSON.stringify(labels[i].domRect)} vs ${JSON.stringify(labels[j].domRect)}`);
      }
    }
  }
  return { fullCount, chipCount, overlaps: 0 };
}

function verifyPicking(picking) {
  if (!picking) fail('window.__worldLook.verifyPicking() hook is required');
  if (!Array.isArray(picking.direct) || picking.direct.length !== 10) fail(`direct Voronoi pick must cover 10 seeds, got ${JSON.stringify(picking.direct)}`);
  for (const row of picking.direct) {
    if (row.id !== row.seed) fail(`regionIdAt(seed ${row.seed}) returned ${row.id}`);
  }
  const front = (picking.rays || []).filter((r) => r.facing);
  if (front.length < 3) fail(`expected at least 3 visible seeds for ray picking, got ${front.length}`);
  for (const row of (picking.rays || [])) {
    if (!row.facing) continue;
    if (row.id !== row.seed) fail(`ray pick at visible seed ${row.seed} (${row.px.toFixed(1)},${row.py.toFixed(1)}) returned ${row.id}`);
  }
  if (!picking.outside || picking.outside.id !== null) fail(`pick outside the planet must be null, got ${JSON.stringify(picking.outside)}`);
  if (!picking.shader || picking.shader.regions !== 10 || picking.shader.usesSameSeeds !== true) {
    fail(`shader must paint 10 Voronoi regions from the same seeds: ${JSON.stringify(picking.shader)}`);
  }
  return { direct: picking.direct.length, rays: front.length };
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
    const page = await browser.newPage({ viewport: { width: VIEW_WIDTH, height: VIEW_HEIGHT }, deviceScaleFactor: 1 });
    page.on('pageerror', (err) => errors.push(String((err && err.stack) || err)));
    page.on('console', (msg) => { if (msg.type() === 'error') consoleErrors.push(msg.text()); });

    const response = await page.goto(url, { waitUntil: 'load', timeout: 60000 });
    if (!response || !response.ok()) fail(`index.html failed to load (status ${response ? response.status() : 'none'})`);
    await page.waitForFunction(() => window.__worldLook && window.__worldLook.ready === true, null, { timeout: 60000 });

    const gl = await page.evaluate(() => {
      const gl = document.querySelector('canvas').getContext('webgl2');
      if (!gl) return null;
      const dbg = gl.getExtension('WEBGL_debug_renderer_info');
      return { webgl2: true, version: gl.getParameter(gl.VERSION), renderer: dbg ? gl.getParameter(dbg.UNMASKED_RENDERER_WEBGL) : gl.getParameter(gl.RENDERER) };
    });
    if (!gl || !gl.webgl2) fail('WebGL2 context is required');

    await sleep(5000);

    // Read the label DOM itself (not the module's claim) at the moment of the still.
    const layout = await page.evaluate(() => {
      const base = typeof window.__worldLook.getLabels === 'function' ? window.__worldLook.getLabels() : null;
      const disc = typeof window.__worldLook.getPlanetCircle === 'function' ? window.__worldLook.getPlanetCircle() : null;
      const labels = Array.isArray(base) ? base.map((lab) => {
        const el = document.querySelector(`.l4-label[data-label-id="${CSS.escape(lab.id)}"]`);
        if (!el) return { ...lab, domRect: null };
        const r = el.getBoundingClientRect();
        const cs = getComputedStyle(el);
        const svg = el.querySelector('svg.l4-chip-arrow');
        const arrowStyle = svg ? getComputedStyle(svg) : null;
        return {
          ...lab,
          domRect: { x: r.x, y: r.y, w: r.width, h: r.height },
          opacity: parseFloat(cs.opacity),
          visibility: cs.visibility,
          display: cs.display,
          textContent: el.textContent.trim(),
          clipped: el.scrollWidth > el.clientWidth + 1 || el.scrollHeight > el.clientHeight + 1,
          hasArrow: Boolean(svg && arrowStyle && arrowStyle.display !== 'none' && arrowStyle.visibility !== 'hidden'),
        };
      }) : base;
      return { labels, disc, width: window.innerWidth, height: window.innerHeight };
    });
    const labelCheck = verifyLabelLayout(layout);

    await page.screenshot({ path: STILL, fullPage: false });
    const stillBytes = await readFile(STILL);
    const size = pngSize(stillBytes);
    if (!size || size.width !== VIEW_WIDTH || size.height !== VIEW_HEIGHT) fail(`still.png must be 1707x960, got ${JSON.stringify(size)}`);

    const moving = await page.evaluate(() => window.__worldLook.benchmarkMoving(300));
    if (!moving || moving.frames !== 300) fail(`benchmark did not run 300 frames (got ${moving && moving.frames})`);
    if (!Number.isFinite(moving.msPerFrame) || !(moving.msPerFrame > 0)) fail(`bad msPerFrame: ${JSON.stringify(moving.msPerFrame)}`);
    const piece = moving.stats;
    if (!piece || !(piece.triangles > 0)) fail(`piece triangles must be > 0: ${JSON.stringify(piece)}`);
    if (!(piece.drawCalls > 0)) fail(`piece draw calls must be > 0: ${JSON.stringify(piece.drawCalls)}`);

    await page.evaluate(() => window.__worldLook.setMotion(false));
    await page.waitForFunction(() => { const s = window.__worldLook.getStats(); return !s.motion && (s.motionLeft || 0) <= 0; }, null, { timeout: 5000 });
    await sleep(100);
    const restBefore = await page.evaluate(() => window.__worldLook.getFrames());
    await sleep(10000);
    const restAfter = await page.evaluate(() => window.__worldLook.getFrames());
    const restFrames = restAfter - restBefore;
    if (restFrames !== 0) fail(`expected 0 frames over 10 s at rest, got ${restFrames}`);

    const pickCheck = verifyPicking(await page.evaluate(() => (typeof window.__worldLook.verifyPicking === 'function' ? window.__worldLook.verifyPicking() : null)));
    // A real pointer click on a visible seed must pick the same region id.
    const clickTarget = await page.evaluate(() => window.__worldLook.verifyPicking().rays.find((r) => r.facing));
    if (clickTarget) {
      await page.mouse.click(Math.round(clickTarget.px), Math.round(clickTarget.py));
      await sleep(100);
      const clicked = await page.evaluate(() => window.__worldLook.getPicked());
      if (clicked !== clickTarget.seed) fail(`pointer click at seed ${clickTarget.seed} picked ${clicked}`);
    }

    if (errors.length) fail(`page error(s): ${errors.join(' | ')}`);
    if (consoleErrors.length) fail(`console error(s): ${consoleErrors.join(' | ')}`);

    console.log('L4 check — 1707x960 headless Chromium');
    console.log(`GL: ${gl.version} | ${gl.renderer}`);
    console.log(`page errors: ${errors.length}`);
    console.log(`labels: ${layout.labels.length} (full=${labelCheck.fullCount}, chips=${labelCheck.chipCount}, overlaps=${labelCheck.overlaps})`);
    console.log(`picking: direct=${pickCheck.direct}/10, visible ray picks=${pickCheck.rays}/${pickCheck.rays}, click=ok`);
    console.log(`still.png: ${size.width}x${size.height}, ${stillBytes.length} bytes`);
    console.log(`moving frames: ${moving.frames}, ${moving.msPerFrame.toFixed(3)} ms/frame (${moving.totalMs.toFixed(1)} ms total)`);
    console.log(`piece: labels=${piece.labelCount} chips=${piece.chipCount ?? '?'} faded=${piece.fadedCount} drawCalls=${piece.drawCalls} triangles=${piece.triangles}`);
    console.log(`frames at rest over 10 s: ${restFrames}`);
    console.log('PASS world_look/L4-labels-picking');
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
