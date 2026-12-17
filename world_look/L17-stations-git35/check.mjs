#!/usr/bin/env node
// L17 The Stations — headless check for the standalone three.js r186 piece.
// Opens index.html in headless Chrome at 1707x960 and verifies the brief:
//   no page error; still.png after 5 s; two data changes each move >0.5% of
//   pixels; 0 frames over 10 s once update() returns false; 300-frame moving
//   ms/frame. Exits 0 only when every check passes.
import fs from 'node:fs';
import path from 'node:path';
import zlib from 'node:zlib';
import { fileURLToPath, pathToFileURL } from 'node:url';
import { createRequire } from 'node:module';
import { execSync } from 'node:child_process';

const HERE = path.dirname(fileURLToPath(import.meta.url));
const WIDTH = 1707;
const HEIGHT = 960;
const require = createRequire(import.meta.url);

// Resolve Playwright from the repo's held devDependency, a global install or
// an npm cache without adding a package to this repo.
function loadPlaywright() {
  const candidates = [];
  if (process.env.PLAYWRIGHT_MODULE) candidates.push(process.env.PLAYWRIGHT_MODULE);
  const envPaths = (process.env.NODE_PATH || '').split(path.delimiter).filter(Boolean);
  const repoRoot = path.resolve(HERE, '..', '..');
  candidates.push(
    path.join(repoRoot, 'world_lab'),
    path.join(repoRoot, 'world_lab', 'node_modules'),
    repoRoot,
    process.cwd(),
    ...envPaths,
    '/usr/local/lib/node_modules',
    '/usr/lib/node_modules',
  );
  try {
    const npmRoot = execSync('npm root -g', { stdio: ['ignore', 'pipe', 'ignore'] }).toString().trim();
    if (npmRoot) candidates.push(npmRoot);
  } catch { /* npm may be absent; other candidates still work */ }
  // An npx cache copy is a last-resort local fallback.
  try {
    const npx = path.join(process.env.HOME || '', '.npm', '_npx');
    if (fs.existsSync(npx)) {
      for (const d of fs.readdirSync(npx)) {
        candidates.push(path.join(npx, d, 'node_modules'));
      }
    }
  } catch { /* ignore unreadable cache */ }
  for (const pkg of ['playwright-core', 'playwright']) {
    try {
      const resolved = require.resolve(pkg, { paths: candidates });
      return require(resolved);
    } catch { /* try next package */ }
  }
  throw new Error('playwright-core not found; install world_lab dependencies or set PLAYWRIGHT_MODULE');
}

function loadChromium() {
  const pw = loadPlaywright();
  const chromium = pw.chromium || (pw.default && pw.default.chromium);
  if (!chromium) throw new Error('Playwright module exposes no chromium launcher');
  return chromium;
}

function findChrome(chromium) {
  const candidates = [];
  if (process.env.CHROME_PATH) candidates.push(process.env.CHROME_PATH);
  try {
    const bundled = chromium.executablePath();
    if (bundled) candidates.push(bundled);
  } catch { /* no bundled browser */ }
  candidates.push(
    '/usr/bin/google-chrome',
    '/usr/bin/google-chrome-stable',
    '/usr/bin/chromium',
    '/usr/bin/chromium-browser',
    '/snap/bin/chromium',
    '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',
    'C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe',
  );
  for (const p of candidates) {
    if (p && fs.existsSync(p)) return p;
  }
  throw new Error('no Chrome/Chromium executable found; set CHROME_PATH');
}

// Minimal PNG reader (8-bit RGB/RGBA, non-interlaced) for pixel diffing.
function decodePng(buffer) {
  const sig = Buffer.from([137, 80, 78, 71, 13, 10, 26, 10]);
  if (buffer.length < 8 || !buffer.subarray(0, 8).equals(sig)) {
    throw new Error('not a PNG');
  }
  let offset = 8;
  let width = 0, height = 0, bitDepth = 0, colorType = 0, interlace = 0;
  const idat = [];
  while (offset < buffer.length) {
    const len = buffer.readUInt32BE(offset);
    const type = buffer.toString('ascii', offset + 4, offset + 8);
    const data = buffer.subarray(offset + 8, offset + 8 + len);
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
    offset += 12 + len;
  }
  if (bitDepth !== 8 || interlace !== 0 || (colorType !== 2 && colorType !== 6)) {
    throw new Error(`unsupported PNG format (depth ${bitDepth}, type ${colorType}, interlace ${interlace})`);
  }
  const channels = colorType === 6 ? 4 : 3;
  const raw = zlib.inflateSync(Buffer.concat(idat));
  const stride = width * channels;
  const out = Buffer.alloc(height * stride);
  let pos = 0;
  for (let y = 0; y < height; y++) {
    const filter = raw[pos++];
    const rowStart = y * stride;
    for (let x = 0; x < stride; x++) {
      const byte = raw[pos++];
      const a = x >= channels ? out[rowStart + x - channels] : 0;
      const b = y > 0 ? out[rowStart - stride + x] : 0;
      const c = x >= channels && y > 0 ? out[rowStart - stride + x - channels] : 0;
      let value;
      if (filter === 0) value = byte;
      else if (filter === 1) value = byte + a;
      else if (filter === 2) value = byte + b;
      else if (filter === 3) value = byte + ((a + b) >> 1);
      else if (filter === 4) {
        const p = a + b - c;
        const pa = Math.abs(p - a);
        const pb = Math.abs(p - b);
        const pc = Math.abs(p - c);
        const pred = pa <= pb && pa <= pc ? a : (pb <= pc ? b : c);
        value = byte + pred;
      } else {
        throw new Error(`bad PNG filter ${filter}`);
      }
      out[rowStart + x] = value & 0xff;
    }
  }
  return { width, height, channels, data: out };
}

function pngSize(buffer) {
  if (buffer.length < 24 || buffer.toString('ascii', 12, 16) !== 'IHDR') {
    throw new Error('not a PNG');
  }
  return { width: buffer.readUInt32BE(16), height: buffer.readUInt32BE(20) };
}

function pixelDiffPercent(a, b) {
  if (a.width !== b.width || a.height !== b.height) return 100;
  const ca = a.channels, cb = b.channels;
  const total = a.width * a.height;
  let differing = 0;
  for (let i = 0; i < total; i++) {
    const ia = i * ca, ib = i * cb;
    const dr = Math.abs(a.data[ia] - b.data[ib]);
    const dg = Math.abs(a.data[ia + 1] - b.data[ib + 1]);
    const db = Math.abs(a.data[ia + 2] - b.data[ib + 2]);
    if (Math.max(dr, dg, db) > 8) differing++;
  }
  return (differing / total) * 100;
}

const failures = [];
function check(condition, label, detail = '') {
  if (condition) {
    console.log(`PASS ${label}${detail ? `: ${detail}` : ''}`);
  } else {
    const line = `${label}${detail ? `: ${detail}` : ''}`;
    failures.push(line);
    console.log(`FAIL ${line}`);
  }
}

async function main() {
  const url = pathToFileURL(path.join(HERE, 'index.html')).href;
  const chromium = loadChromium();
  const executablePath = findChrome(chromium);
  const browser = await chromium.launch({
    headless: true,
    executablePath,
    args: [
      '--use-gl=angle',
      '--use-angle=swiftshader',
      '--enable-unsafe-swiftshader',
      '--ignore-gpu-blocklist',
      '--allow-file-access-from-files',
      '--disable-dev-shm-usage',
      '--no-sandbox',
      '--hide-scrollbars',
    ],
  });
  const pageErrors = [];
  const consoleErrors = [];
  try {
    const context = await browser.newContext({
      viewport: { width: WIDTH, height: HEIGHT },
      deviceScaleFactor: 1,
    });
    const page = await context.newPage();
    page.on('pageerror', (err) => pageErrors.push(String(err && err.stack || err)));
    page.on('console', (msg) => {
      if (msg.type() === 'error') consoleErrors.push(msg.text());
    });
    await page.goto(url, { waitUntil: 'load', timeout: 60000 });
    await page.waitForFunction(() => window.__worldLook && window.__worldLook.ready === true, null, { timeout: 60000 });

    // 1) still.png after 5 s
    await page.waitForTimeout(5000);
    const stillPath = path.join(HERE, 'still.png');
    const stillBuf = await page.screenshot({ path: stillPath, fullPage: false });
    const dims = pngSize(stillBuf);
    check(fs.existsSync(stillPath) && fs.statSync(stillPath).size > 1000, 'still.png written', `${stillBuf.length} bytes`);
    check(dims.width === WIDTH && dims.height === HEIGHT, 'still.png size', `${dims.width}x${dims.height}`);

    // 2) data changes twice; picture differs each time by >0.5%
    let prev = decodePng(stillBuf);
    for (let step = 1; step <= 2; step++) {
      await page.click(`#preset-${step}`);
      await page.waitForFunction(() => window.__worldLook.isResting(), null, { timeout: 20000 });
      await page.waitForTimeout(150); // let the wake render present and the compositor settle
      const shot = await page.screenshot({ fullPage: false });
      const diff = pixelDiffPercent(prev, decodePng(shot));
      check(diff > 0.5, `data change ${step} differs`, `${diff.toFixed(2)}% pixels`);
      prev = decodePng(shot);
    }

    // 3) 0 frames over 10 s once update() returns false
    await page.waitForFunction(() => window.__worldLook.isResting(), null, { timeout: 20000 });
    const restState = await page.evaluate(() => {
      const w = window.__worldLook;
      const moving = w.piece.update(0.016);
      return { moving, frames: w.getFrames() };
    });
    check(restState.moving === false, 'update() returns false at rest', `update=${restState.moving}`);
    await page.waitForTimeout(10000);
    const framesAfter = await page.evaluate(() => window.__worldLook.getFrames());
    check(framesAfter === restState.frames, '0 frames over 10 s at rest', `${framesAfter - restState.frames} frames (${restState.frames} -> ${framesAfter})`);

    // 4) ms per frame over 300 moving frames
    const bench = await page.evaluate(() => window.__worldLook.bench(300));
    check(bench.frames === 300 && Number.isFinite(bench.msPerFrame) && bench.msPerFrame > 0,
      '300 moving frames measured',
      `${bench.msPerFrame.toFixed(2)} ms/frame (${bench.workMsPerFrame.toFixed(2)} ms update+render, worst ${bench.worstMs.toFixed(2)} ms)`);

    // 5) report GL and scene cost
    const info = await page.evaluate(() => window.__worldLook.info());
    console.log(`INFO gl: ${info.glVersion} | ${info.glRenderer}`);
    console.log(`INFO draw calls: ${info.calls}, triangles: ${info.triangles}, geometries: ${info.geometries}, textures: ${info.textures}`);
    console.log(`INFO frames total: ${info.frames}`);

    check(pageErrors.length === 0, 'no page error', pageErrors.join(' | '));
    check(consoleErrors.length === 0, 'no console error', consoleErrors.join(' | '));
    await context.close();
  } finally {
    await browser.close();
  }
  if (failures.length) {
    console.log(`CHECK FAILED (${failures.length}): ${failures.join('; ')}`);
    process.exitCode = 1;
  } else {
    console.log('CHECK OK');
  }
}

main().catch((err) => {
  console.error('CHECK ERROR', err && err.stack || err);
  process.exitCode = 1;
});
