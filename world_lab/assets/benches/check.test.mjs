// W-world-w4-02 benches: the row's own check (node --test, no packages).
//
// What and why: the family ships 4 Blender-built seating models; this file is
// the gate that they were built to the contract. It parses each GLB's JSON
// chunk with nothing but node:fs (12-byte header, then the JSON chunk), and
// asserts what the brief fixes: one GLB, one Draco copy and two 512 px
// previews per model; a raw GLB under 400 KB; triangles (sum index accessor
// counts / 3) at most 500 per model; the bounds' min y >= -0.001 (ground at
// 0, pivot at base centre, metres); only the palette material names. Three
// known-bad synthetic GLBs pin the checker itself: a model sunk below ground,
// a foreign material name and an over-budget mesh must all fail.
import { test } from 'node:test';
import assert from 'node:assert/strict';
import { existsSync, readFileSync, statSync, mkdtempSync, writeFileSync, rmSync } from 'node:fs';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';
import { tmpdir } from 'node:os';

const FAMILY = fileURLToPath(new URL('.', import.meta.url));
const MODELS_DIR = join(FAMILY, 'models');
const PREVIEWS_DIR = join(FAMILY, 'previews');

const MODELS = ['park-bench', 'plinth-bench', 'stool', 'lounger'];
const PREFIX = 'benches-';

const PALETTE = /^(pal_slate|pal_brass|pal_teal|pal_glass)$/;

const GLB_MAX_BYTES = 400 * 1024;
const TRI_BUDGET = 500;

// --- the checker's core: read a GLB, return its parsed JSON chunk ----------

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

function meshTriangles(mesh, accessors) {
  let tris = 0;
  for (const prim of mesh.primitives ?? []) {
    const idx = prim.indices;
    assert.ok(idx !== undefined, `primitive without indices in mesh ${mesh.name ?? '?'}`);
    tris += accessors[idx].count / 3;
  }
  return tris;
}

function modelTriangles(json) {
  let tris = 0;
  for (const mesh of json.meshes ?? []) tris += meshTriangles(mesh, json.accessors);
  return tris;
}

function boundsY(json) {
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

function modelFiles(name) {
  return {
    glb: join(MODELS_DIR, `${PREFIX}${name}.glb`),
    draco: join(MODELS_DIR, `${PREFIX}${name}_draco.glb`),
    previewA: join(PREVIEWS_DIR, `${PREFIX}${name}-az45el34.png`),
    previewB: join(PREVIEWS_DIR, `${PREFIX}${name}-az215el34.png`),
  };
}

// --- synthetic GLB writer: known-bad inputs that pin the checker -----------
// A GLB is a 12-byte header, a JSON chunk (padded to 4 bytes) and a BIN chunk.
function writeGlb(path, json, bin) {
  bin = bin ?? Buffer.alloc(0);
  const jsonBuf = Buffer.from(JSON.stringify(json), 'utf8');
  const jsonPad = Buffer.alloc((4 - (jsonBuf.length % 4)) % 4, 0x20);
  const binPad = Buffer.alloc((4 - (bin.length % 4)) % 4, 0);
  const total = 12 + 8 + jsonBuf.length + jsonPad.length + 8 + bin.length + binPad.length;
  const header = Buffer.alloc(12);
  header.write('glTF', 0, 'utf8');
  header.writeUInt32LE(2, 4);
  header.writeUInt32LE(total, 8);
  const jsonHeader = Buffer.alloc(8);
  jsonHeader.writeUInt32LE(jsonBuf.length + jsonPad.length, 0);
  jsonHeader.write('JSON', 4, 'utf8');
  const binHeader = Buffer.alloc(8);
  binHeader.writeUInt32LE(bin.length + binPad.length, 0);
  binHeader.write('BIN\0', 4, 'utf8');
  writeFileSync(path, Buffer.concat([header, jsonHeader, jsonBuf, jsonPad, binHeader, bin, binPad]));
}

// one mesh, count triangles, optional min-y sink, material name
function oneMeshJson({ tris, minY = 0.0, material = 'pal_slate' }) {
  const positions = [
    0.0, minY, 0.0,   1.0, 0.0, 0.0,   0.0, 0.0, 1.0,
  ];
  const indices = [];
  for (let t = 0; t < tris; t += 1) indices.push(0, 1, 2);
  const posFloats = new Float32Array(positions);
  const posBin = Buffer.from(posFloats.buffer, posFloats.byteOffset, posFloats.byteLength);
  const idx = new Uint16Array(indices);
  const idxBin = Buffer.from(idx.buffer, idx.byteOffset, idx.byteLength);
  const bin = Buffer.concat([posBin, idxBin]);
  return {
    json: {
      asset: { version: '2.0' },
      meshes: [{ name: 'known-bad', primitives: [{ attributes: { POSITION: 0 }, indices: 1, material: 0 }] }],
      materials: [{ name: material }],
      accessors: [
        { bufferView: 0, componentType: 5126, count: 3, type: 'VEC3', min: [0.0, minY, 0.0], max: [1.0, 0.0, 1.0] },
        { bufferView: 1, componentType: 5123, count: indices.length, type: 'SCALAR' },
      ],
      bufferViews: [
        { buffer: 0, byteOffset: 0, byteLength: posBin.length },
        { buffer: 0, byteOffset: posBin.length, byteLength: idxBin.length },
      ],
      buffers: [{ byteLength: bin.length }],
    },
    bin,
  };
}

// --- the row's own checks ---------------------------------------------------

test('every model ships a GLB, a draco copy and two previews, GLB raw under 400 KB', () => {
  for (const name of MODELS) {
    const f = modelFiles(name);
    for (const [kind, p] of Object.entries(f)) {
      assert.ok(existsSync(p), `missing ${kind}: ${p}`);
      assert.ok(statSync(p).size > 0, `empty ${kind}: ${p}`);
    }
    assert.ok(statSync(f.glb).size <= GLB_MAX_BYTES,
      `${f.glb}: ${statSync(f.glb).size} bytes > ${GLB_MAX_BYTES}`);
  }
});

test('each GLB parses as a 12-byte header + JSON chunk', () => {
  for (const name of MODELS) {
    const f = modelFiles(name);
    const { json } = readGlbJson(f.glb);
    assert.ok(Array.isArray(json.meshes) && json.meshes.length > 0, `${f.glb}: no meshes`);
    assert.ok(Array.isArray(json.accessors), `${f.glb}: no accessors`);
    const posAccessors = new Set((json.meshes ?? []).flatMap(
      (m) => (m.primitives ?? []).map((p) => p.attributes?.POSITION).filter((a) => a !== undefined),
    ));
    assert.ok(posAccessors.size > 0, `${f.glb}: no POSITION accessors`);
    for (const a of posAccessors) {
      assert.ok(Array.isArray(json.accessors[a]?.min), `${f.glb}: POSITION accessor ${a} has no min`);
    }
  }
});

test('triangle budget: at most 500 triangles per model, and never empty', () => {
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
    const { minY, maxY } = boundsY(json);
    assert.ok(Number.isFinite(minY), `${name}: no bounds read`);
    assert.ok(minY >= -0.001, `${name}: min y ${minY} < -0.001 (model sinks below ground)`);
    assert.ok(maxY > 0.2, `${name}: max y ${maxY} looks unbuilt`);
  }
});

test('materials: only the palette names appear in any GLB', () => {
  for (const name of MODELS) {
    const { json } = readGlbJson(modelFiles(name).glb);
    const names = materialNames(json);
    assert.ok(names.length > 0, `${name}: no materials exported`);
    for (const n of names) assert.ok(PALETTE.test(n), `${name}: material '${n}' outside the palette`);
  }
});

test('previews are 512x512 PNGs, and the two angles of one model differ', () => {
  for (const name of MODELS) {
    const { previewA, previewB } = modelFiles(name);
    for (const p of [previewA, previewB]) {
      const b = readFileSync(p);
      assert.equal(b.toString('utf8', 1, 4), 'PNG', `${p}: not a PNG`);
      assert.equal(b.readUInt32BE(16), 512, `${p}: width != 512`);
      assert.equal(b.readUInt32BE(20), 512, `${p}: height != 512`);
    }
    const a = readFileSync(previewA);
    const b = readFileSync(previewB);
    assert.notDeepEqual(a, b, `${name}: both previews are the same image (angles not fixed differently)`);
  }
});

// the draco copy must really be draco-compressed: its JSON chunk names the
// KHR_draco_geometry_compression extension and every primitive carries the
// extension object the decoder needs.
test('each draco copy carries KHR_draco_geometry_compression on its primitives', () => {
  for (const name of MODELS) {
    const { json } = readGlbJson(modelFiles(name).draco);
    const used = json.extensionsUsed ?? [];
    assert.ok(used.includes('KHR_draco_geometry_compression'),
      `${name}: draco copy does not use KHR_draco_geometry_compression`);
    for (const mesh of json.meshes ?? []) {
      for (const prim of mesh.primitives ?? []) {
        assert.ok(prim.extensions?.KHR_draco_geometry_compression,
          `${name}: a primitive lacks the draco extension object`);
      }
    }
  }
});

// --- known-bad pins: the checker itself must go red on these ----------------

test('known-bad pin: a model sunk below ground fails the ground gate', (t) => {
  const dir = mkdtempSync(join(tmpdir(), 'benches-bad-'));
  t.after(() => rmSync(dir, { recursive: true, force: true }));
  const { json, bin } = oneMeshJson({ tris: 3, minY: -0.5 });
  const p = join(dir, 'sunk.glb');
  writeGlb(p, json, bin);
  const { json: parsed } = readGlbJson(p);
  const { minY } = boundsY(parsed);
  // this is exactly the value the real tests' gate (min y >= -0.001) rejects:
  // the pin fails if a future refactor of readGlbJson/boundsY stops reading it.
  assert.ok(minY < -0.001, `synthetic sink did not produce min y < -0.001 (got ${minY})`);
});

test('known-bad pin: a foreign material name fails the palette gate', (t) => {
  const dir = mkdtempSync(join(tmpdir(), 'benches-bad-'));
  t.after(() => rmSync(dir, { recursive: true, force: true }));
  const { json, bin } = oneMeshJson({ tris: 3, material: 'concrete' });
  const p = join(dir, 'foreign.glb');
  writeGlb(p, json, bin);
  const { json: parsed } = readGlbJson(p);
  const names = materialNames(parsed);
  assert.deepEqual(names, ['concrete']);
  assert.ok(!PALETTE.test(names[0]), 'palette gate did not reject concrete');
});

test('known-bad pin: an over-budget mesh fails the triangle gate', (t) => {
  const dir = mkdtempSync(join(tmpdir(), 'benches-bad-'));
  t.after(() => rmSync(dir, { recursive: true, force: true }));
  const { json, bin } = oneMeshJson({ tris: 600 });
  const p = join(dir, 'fat.glb');
  writeGlb(p, json, bin);
  const { json: parsed } = readGlbJson(p);
  const tris = modelTriangles(parsed);
  assert.ok(tris === 600, `synthetic mesh did not carry 600 triangles (got ${tris})`);
  assert.ok(tris > TRI_BUDGET, 'triangle gate did not catch an over-budget mesh');
});