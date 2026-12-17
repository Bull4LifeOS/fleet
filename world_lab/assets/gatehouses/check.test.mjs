// gatehouses - the row's own check (dated 2026-12-17; runs under node --test
// with the Node stdlib only, no network).
//
// DONE WHEN 3: parses each GLB's JSON chunk (a 12-byte header, then the JSON
// chunk), checks the triangle budget, bounds' min y >= -0.001 and the material
// names. Alongside those the house round-2/round-3 gates: a Draco copy per
// model, a node named live_entry (the entry element a live reading drives),
// two differing 512 px previews, README numbers matching the files on disk,
// and no email-shaped or home-path literal in the row's own text files (that
// one is the burst_lander round-3 refusal, red on the bad README, green here).
import { test } from 'node:test';
import assert from 'node:assert/strict';
import { existsSync, readdirSync, readFileSync, statSync } from 'node:fs';
import { join } from 'node:path';
import { fileURLToPath } from 'node:url';

const FAMILY = fileURLToPath(new URL('.', import.meta.url));
const MODELS_DIR = join(FAMILY, 'models');
const PREVIEWS_DIR = join(FAMILY, 'previews');
const MODELS = ['gatehouse', 'guard-post', 'checkpoint', 'watch-tower'];
const PREFIX = 'gatehouses-';
const ANGLES = ['az45el34', 'az215el34'];
const TRI_BUDGET = 900; // the brief: under 900 triangles per model
const GLB_MAX_BYTES = 400 * 1024;
const MIN_BASE_Y = -0.001;
const PREVIEW_PX = 512;
const PALETTE = new Set([
  'pal_slate', 'pal_brass', 'pal_teal', 'pal_glass', 'live_entry',
]);

function modelFiles(name) {
  return {
    glb: join(MODELS_DIR, `${PREFIX}${name}.glb`),
    draco: join(MODELS_DIR, `${PREFIX}${name}_draco.glb`),
  };
}

function previewFiles(name) {
  return ANGLES.map((a) => join(PREVIEWS_DIR, `${PREFIX}${name}-${a}.png`));
}

// The GLB container: a 12-byte header (magic 'glTF', version 2, total length),
// then chunks; the first chunk must be JSON (length, type, padded utf-8 text).
function readGlbJson(path) {
  const buf = readFileSync(path);
  assert.ok(buf.length > 20, `${path}: too short to be a GLB`);
  assert.equal(buf.toString('utf8', 0, 4), 'glTF', `${path}: bad magic`);
  const version = buf.readUInt32LE(4);
  const length = buf.readUInt32LE(8);
  assert.equal(version, 2, `${path}: glTF version 2 expected`);
  assert.equal(length, buf.length, `${path}: header length ${length} != file size ${buf.length}`);
  const jsonLength = buf.readUInt32LE(12);
  const jsonType = buf.toString('utf8', 16, 20);
  assert.equal(jsonType, 'JSON', `${path}: first chunk is not JSON`);
  const json = JSON.parse(buf.toString('utf8', 20, 20 + jsonLength));
  return { json, header: { version, length } };
}

function modelTriangles(json) {
  let tris = 0;
  for (const mesh of json.meshes ?? []) {
    for (const prim of mesh.primitives ?? []) {
      const idx = prim.indices;
      assert.ok(idx !== undefined, `primitive without indices in mesh ${mesh.name ?? '?'}`);
      tris += json.accessors[idx].count / 3;
    }
  }
  return tris;
}

function baseMinY(json) {
  let minY = Infinity;
  let maxY = -Infinity;
  for (const mesh of json.meshes ?? []) {
    for (const prim of mesh.primitives ?? []) {
      const acc = json.accessors[prim.attributes.POSITION];
      minY = Math.min(minY, acc.min[1]);
      maxY = Math.max(maxY, acc.max[1]);
    }
  }
  return { minY, maxY };
}

function materialNames(json) {
  return (json.materials ?? []).map((m) => m.name);
}

function nodeNames(json) {
  return (json.nodes ?? []).map((n) => n.name).filter((n) => n !== undefined);
}

function pngSize(path) {
  const b = readFileSync(path);
  assert.equal(b.subarray(1, 4).toString('latin1'), 'PNG', `${path}: PNG signature`);
  assert.equal(b.subarray(12, 16).toString('latin1'), 'IHDR', `${path}: first chunk is not IHDR`);
  return { width: b.readUInt32BE(16), height: b.readUInt32BE(20) };
}

test('every model ships a GLB, a draco copy and two previews, GLB raw under 400 KB', () => {
  for (const name of MODELS) {
    const { glb, draco } = modelFiles(name);
    assert.ok(existsSync(glb), `${name}: missing ${glb}`);
    assert.ok(existsSync(draco), `${name}: missing ${draco}`);
    assert.ok(statSync(glb).size <= GLB_MAX_BYTES,
      `${name}: ${statSync(glb).size} bytes > ceiling ${GLB_MAX_BYTES}`);
    for (const p of previewFiles(name)) {
      assert.ok(existsSync(p), `${name}: missing ${p}`);
    }
  }
});

test('each GLB parses as a 12-byte header + JSON chunk', () => {
  for (const name of MODELS) {
    const { glb } = modelFiles(name);
    const { header } = readGlbJson(glb);
    assert.equal(header.version, 2, `${name}: version`);
  }
});

test('triangle budget: at most 900 triangles per model, and never empty', () => {
  for (const name of MODELS) {
    const { json } = readGlbJson(modelFiles(name).glb);
    const tris = modelTriangles(json);
    assert.ok(Number.isInteger(tris), `${name}: triangle count ${tris} is not an integer`);
    assert.ok(tris > 0, `${name}: model has no triangles`);
    assert.ok(tris <= TRI_BUDGET, `${name}: ${tris} triangles > budget ${TRI_BUDGET}`);
  }
});

test("bounds: min y >= -0.001 (ground at 0, metres, pivot at the base centre)", () => {
  for (const name of MODELS) {
    const { json } = readGlbJson(modelFiles(name).glb);
    const { minY, maxY } = baseMinY(json);
    assert.ok(Number.isFinite(minY), `${name}: no bounds read`);
    assert.ok(minY >= MIN_BASE_Y, `${name}: min y ${minY} < ${MIN_BASE_Y} (model sinks below ground)`);
    assert.ok(maxY > 0.2, `${name}: max y ${maxY} looks unbuilt`);
  }
});

test('materials: only the palette names appear in any GLB', () => {
  for (const name of MODELS) {
    const { json } = readGlbJson(modelFiles(name).glb);
    const names = materialNames(json);
    assert.ok(names.length > 0, `${name}: no materials exported`);
    for (const n of names) {
      assert.ok(PALETTE.has(n), `${name}: material '${n}' outside the World A palette`);
    }
  }
});

test('each GLB exposes a node named live_entry (the entry element a live reading drives)', () => {
  for (const name of MODELS) {
    const { json } = readGlbJson(modelFiles(name).glb);
    const names = nodeNames(json);
    assert.ok(names.includes('live_entry'), `${name}: no node named live_entry`);
  }
});

test('previews are 512x512 PNGs, and the two angles of one model differ', () => {
  for (const name of MODELS) {
    const files = previewFiles(name);
    for (const p of files) {
      const { width, height } = pngSize(p);
      assert.equal(width, PREVIEW_PX, `${p}: width ${width} != ${PREVIEW_PX}`);
      assert.equal(height, PREVIEW_PX, `${p}: height ${height} != ${PREVIEW_PX}`);
    }
    const a = readFileSync(files[0]);
    const b = readFileSync(files[1]);
    assert.notDeepEqual(a, b, `${name}: the two preview angles render identically`);
  }
});

test('each draco copy carries KHR_draco_mesh_compression on its primitives', () => {
  for (const name of MODELS) {
    const { draco } = modelFiles(name);
    const { json } = readGlbJson(draco);
    const used = json.extensionsUsed ?? [];
    assert.ok(used.includes('KHR_draco_mesh_compression'),
      `${name}: draco copy does not declare KHR_draco_mesh_compression`);
    for (const mesh of json.meshes ?? []) {
      for (const prim of mesh.primitives ?? []) {
        assert.ok(prim.extensions && prim.extensions.KHR_draco_mesh_compression,
          `${name}: primitive without KHR_draco_mesh_compression`);
      }
    }
  }
});

test('row text files carry no email-shaped or home-path literal', () => {
  const shapes = [
    /[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}/, // an email-shaped literal
    /(?:^|[\s'"(`])\/(?:home|Users|root)\//, // an absolute home path
  ];
  for (const file of ['make.py', 'check.test.mjs', 'README.md']) {
    const text = readFileSync(join(FAMILY, file), 'utf8');
    for (const shape of shapes) {
      assert.ok(!shape.test(text), `${file}: carries a private literal matching ${shape}`);
    }
  }
});

test('README numbers match the files (triangles, bytes, preview links)', () => {
  const readme = readFileSync(join(FAMILY, 'README.md'), 'utf8');
  for (const name of MODELS) {
    const { glb, draco } = modelFiles(name);
    const { json } = readGlbJson(glb);
    const tris = modelTriangles(json);
    const glbBytes = statSync(glb).size;
    const dracoBytes = statSync(draco).size;
    const row = readme.split('\n')
      .filter((l) => l.trim().startsWith('|'))
      .find((l) => l.split('|').map((c) => c.trim())[1] === name);
    assert.ok(row, `README.md: no table row for model ${name}`);
    for (const value of [tris, glbBytes, dracoBytes]) {
      assert.ok(new RegExp(`\\b${value}\\b`).test(row),
        `README.md: row for ${name} does not carry the number ${value}`);
    }
    for (const angle of ANGLES) {
      assert.ok(row.includes(`${PREFIX}${name}-${angle}.png`),
        `README.md: row for ${name} does not link the ${angle} preview`);
    }
  }
  assert.ok(readme.includes('gatehouses'), 'README.md: does not name the family');
  const listed = readdirSync(MODELS_DIR).filter((f) => f.endsWith('.glb'));
  assert.equal(listed.length, MODELS.length * 2,
    `models/: expected ${MODELS.length * 2} GLBs (4 plain + 4 draco), found ${listed.length}`);
});