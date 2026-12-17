// check.test.mjs — trees-crystals family gate (World A, row W-world-w3-10)
//
// Parses each models/*.glb with no package: 12-byte GLB header, then the
// JSON chunk (type 0x4E4F534A, "JSON"), and checks per the row brief:
//   * triangle budget: index accessor counts / 3, at most 500 per model
//   * bounds: POSITION accessor min y >= -0.001 (base on the ground)
//   * material names: only pal_slate, pal_brass, pal_teal, pal_glass,
//     live_crystal
// Also asserts the folder holds exactly the six family GLBs, each with its
// Draco copy (..._draco.glb).
//
// Dated 2026-12-17: runs under node --test with Node stdlib only.

import { test } from 'node:test';
import assert from 'node:assert/strict';
import { readdirSync, readFileSync, statSync } from 'node:fs';
import { join } from 'node:path';
import { fileURLToPath } from 'node:url';

const ROOT = fileURLToPath(new URL('.', import.meta.url));
const MODELS = join(ROOT, 'models');
const MAX_TRIANGLES = 500;
const MIN_BASE_Y = -0.001;
const ALLOWED_MATERIALS = new Set([
  'pal_slate', 'pal_brass', 'pal_teal', 'pal_glass', 'live_crystal',
]);
const GLB_MAGIC = 'glTF';
const GLB_VERSION = 2;
const CHUNK_JSON = 0x4E4F534A; // "JSON"

function glbChunks(buf) {
  assert.strictEqual(
    buf.subarray(0, 4).toString('ascii'), GLB_MAGIC, 'glTF magic');
  assert.strictEqual(buf.readUInt32LE(4), GLB_VERSION, 'glTF version 2');
  const length = buf.readUInt32LE(8);
  assert.strictEqual(length, buf.byteLength, 'header length matches file');
  const chunks = [];
  let off = 12;
  while (off + 8 <= length) {
    const chunkLen = buf.readUInt32LE(off);
    const chunkType = buf.readUInt32LE(off + 4);
    chunks.push({
      len: chunkLen,
      type: chunkType,
      data: buf.subarray(off + 8, off + 8 + chunkLen),
    });
    off += 8 + chunkLen;
  }
  assert.ok(off <= length, 'chunks stay within the declared GLB length');
  return chunks;
}

function glbJson(buf) {
  const jsonChunks = glbChunks(buf).filter((c) => c.type === CHUNK_JSON);
  assert.strictEqual(jsonChunks.length, 1, 'exactly one JSON chunk');
  return JSON.parse(Buffer.from(jsonChunks[0].data).toString('utf8'));
}

function modelTriangles(gltf) {
  let tris = 0;
  for (const mesh of gltf.meshes ?? []) {
    for (const prim of mesh.primitives ?? []) {
      if (prim.indices === undefined) continue;
      const acc = gltf.accessors[prim.indices];
      assert.ok(Number.isInteger(acc.count), 'index accessor has a count');
      assert.ok(acc.count % 3 === 0, 'index count divisible by 3 (triangles)');
      tris += acc.count / 3;
    }
  }
  return tris;
}

function minBaseY(gltf) {
  let minY = Infinity;
  let seen = false;
  for (const mesh of gltf.meshes ?? []) {
    for (const prim of mesh.primitives ?? []) {
      const pos = prim.attributes?.POSITION;
      if (pos === undefined) continue;
      const acc = gltf.accessors[pos];
      if (!acc.min) continue;
      seen = true;
      minY = Math.min(minY, acc.min[1]);
    }
  }
  assert.ok(seen, 'at least one POSITION accessor carries min bounds');
  return minY;
}

function materialNames(gltf) {
  return (gltf.materials ?? []).map((m) => m.name);
}

test('models/ holds the six family GLBs, each with a Draco copy', () => {
  const files = readdirSync(MODELS).filter((f) => f.endsWith('.glb')).sort();
  const plain = files.filter((f) => !f.endsWith('_draco.glb'));
  assert.strictEqual(plain.length, 6, 'six family GLBs');
  for (const f of plain) {
    assert.ok(
      f.startsWith('trees-crystals-') && f.endsWith('.glb'),
      `family name ${f}`);
    assert.ok(
      files.includes(f.replace('.glb', '_draco.glb')),
      `Draco copy for ${f}`);
  }
});

for (const file of readdirSync(MODELS).filter((f) => f.endsWith('.glb')).sort()) {
  test(`GLB ${file}: header, triangle budget, base bounds, material names`, () => {
    const buf = readFileSync(join(MODELS, file));
    const gltf = glbJson(buf);
    const tris = modelTriangles(gltf);
    assert.ok(tris <= MAX_TRIANGLES,
      `${file}: ${tris} triangles > ${MAX_TRIANGLES} budget`);
    const y = minBaseY(gltf);
    assert.ok(y >= MIN_BASE_Y,
      `${file}: base min y ${y} < ${MIN_BASE_Y} (pivot at base centre, ground at 0)`);
    for (const name of materialNames(gltf)) {
      assert.ok(ALLOWED_MATERIALS.has(name),
        `${file}: material ${name} is not in the World A palette`);
    }
  });
}

// --- round-2 gates -----------------------------------------------------------
// Round 2 answers the lead's send-back: three added lines spelled the npm
// version pin (package name immediately followed by the version token),
// which the added-lines scanner reads as an email address. The first gate
// keeps the row's own text files free of email-shaped and home-path
// literals; the rest pin DONE WHEN 2 and 4 that no gate covered yet
// (compressed Draco copies, 512 px previews, README numbers == files).

const AT = String.fromCharCode(64);
const EMAIL_STRICT = new RegExp(
  '\\b[A-Za-z0-9][A-Za-z0-9._%+-]*' + AT + '[A-Za-z0-9.-]+\\.[A-Za-z]{2,}\\b');
const EMAIL_LOOSE = new RegExp('\\S+' + AT + '\\S+');
const HOME_RE = new RegExp('/(?:home|users)/[A-Za-z0-9._-]+/');
const ROW_TEXT_FILES = ['make.py', 'README.md', 'check.test.mjs'];

function plainFiles() {
  return readdirSync(MODELS)
    .filter((f) => f.endsWith('.glb') && !f.endsWith('_draco.glb')).sort();
}

function dracoFiles() {
  return readdirSync(MODELS).filter((f) => f.endsWith('_draco.glb')).sort();
}

function slugOf(f) {
  return f.slice('trees-crystals-'.length, -'.glb'.length);
}

test('row text files carry no email-shaped or home-path literal', () => {
  for (const name of ROW_TEXT_FILES) {
    const text = readFileSync(join(ROOT, name), 'utf8');
    for (const re of [EMAIL_STRICT, EMAIL_LOOSE, HOME_RE]) {
      const hit = text.match(re);
      assert.ok(hit === null,
        `${name}: ${re.source} matched ${JSON.stringify(hit && hit[0])}`);
    }
  }
});

test('each _draco.glb really carries Draco-compressed primitives', () => {
  for (const f of dracoFiles()) {
    const gltf = glbJson(readFileSync(join(MODELS, f)));
    const declared = [...(gltf.extensionsUsed ?? []),
                      ...(gltf.extensionsRequired ?? [])];
    const dracoExt = declared.find((e) => e.startsWith('KHR_draco'));
    assert.ok(dracoExt, `${f}: no KHR_draco extension declared`);
    const compressed = (gltf.meshes ?? []).some((m) =>
      (m.primitives ?? []).some((p) => p.extensions?.[dracoExt]));
    assert.ok(compressed, `${f}: no primitive uses ${dracoExt}`);
  }
});

function pngSize(buf) {
  assert.strictEqual(buf.subarray(0, 8).toString('hex'),
    '89504e470d0a1a0a', 'PNG magic');
  assert.strictEqual(buf.subarray(12, 16).toString('ascii'), 'IHDR',
    'IHDR chunk first');
  return [buf.readUInt32BE(16), buf.readUInt32BE(20)];
}

test('previews/ holds two 512 px PNGs per model (front and side)', () => {
  for (const f of plainFiles()) {
    for (const angle of ['front', 'side']) {
      const f2 = `trees-crystals-${slugOf(f)}-${angle}.png`;
      const [w, h] = pngSize(readFileSync(join(ROOT, 'previews', f2)));
      assert.strictEqual(w, 512, `${f2}: width ${w}`);
      assert.strictEqual(h, 512, `${f2}: height ${h}`);
    }
  }
});

test('README numbers match the files (triangles, bytes, preview links)', () => {
  const readme = readFileSync(join(ROOT, 'README.md'), 'utf8');
  for (const f of plainFiles()) {
    const name = f.slice(0, -'.glb'.length);
    const stem = name.slice('trees-crystals-'.length);
    const gltf = glbJson(readFileSync(join(MODELS, f)));
    const tris = modelTriangles(gltf);
    const bytes = statSync(join(MODELS, f)).size;
    const dracoBytes = statSync(
      join(MODELS, f.replace('.glb', '_draco.glb'))).size;
    const row = readme.split('\n')
      .find((l) => l.trimStart().startsWith(`| ${name} `));
    assert.ok(row, `README has no table row for ${name}`);
    const cells = row.split('|').map((c) => c.trim());
    assert.strictEqual(Number(cells[3]), tris,
      `${name}: README triangles ${cells[3]} != ${tris}`);
    assert.strictEqual(Number(cells[4].replace(/,/g, '')), bytes,
      `${name}: README GLB bytes ${cells[4]} != ${bytes}`);
    assert.strictEqual(Number(cells[5].replace(/,/g, '')), dracoBytes,
      `${name}: README Draco bytes ${cells[5]} != ${dracoBytes}`);
    for (const angle of ['front', 'side']) {
      assert.ok(
        cells[6].includes(`previews/trees-crystals-${stem}-${angle}.png`),
        `${name}: README preview cell misses the ${angle} link`);
    }
  }
});
