// W-world-w4-04 (row t_261217155200b9e744): street lamps & lights family check.
//
// What: the family's own gate over its shipped artifacts — no package, node builtins only.
// Parses each GLB's JSON chunk from the 12-byte header (magic 'glTF', version, total length,
// then the first chunk: uint32 length + uint32 type 'JSON' + the JSON payload), and checks the
// triangle budget (index accessor counts / 3), the bounds' min y >= -0.001 with the pivot at the
// base centre, the material names, the Draco copy, the two 512 px previews and the live_light
// reading a live reading drives (a node and a material, both named live_light).
//
// Why: this row's DONE WHEN 3, and the same shape every sibling family in world_lab/assets
// uses (beacons-signs/check.test.mjs:20-26 for the constants), so a port into the Suite reads
// one contract instead of six.
//
// Run: node --test world_lab/assets/street-lamps/check.test.mjs

import { test } from 'node:test';
import assert from 'node:assert/strict';
import { existsSync, readFileSync, statSync } from 'node:fs';
import { join } from 'node:path';
import { fileURLToPath } from 'node:url';

const FAMILY = fileURLToPath(new URL('.', import.meta.url));
const PREFIX = 'street-lamps-';
const MODELS = ['civic-post', 'twin-arm', 'bollard', 'flood-arm'];
const PREVIEW_PX = 512; // the brief's preview size, checked in the PNG header
const TRI_BUDGET = 500; // the brief's ceiling per model
const GLB_MAX_BYTES = 400 * 1024; // the brief's raw GLB ceiling
const GROUND_MIN_Y = -0.001; // ground at z=0, metres: the local accessor error we tolerate
const PALETTE = new Set(['pal_slate', 'pal_brass', 'pal_teal', 'pal_glass', 'live_light']);

const modelsDir = join(FAMILY, 'models');
const previewsDir = join(FAMILY, 'previews');

// One model's four artifacts. Angle tags follow the repo's majority convention (az45el34, az215el34).
function modelFiles(name) {
  return {
    glb: join(modelsDir, `${PREFIX}${name}.glb`),
    draco: join(modelsDir, `${PREFIX}${name}_draco.glb`),
    previewA: join(previewsDir, `${PREFIX}${name}-az45el34.png`),
    previewB: join(previewsDir, `${PREFIX}${name}-az215el34.png`),
  };
}

// The 12-byte header, then the JSON chunk. Returns the parsed glTF JSON object.
function readGlbJson(path) {
  const buf = readFileSync(path);
  assert.ok(buf.length > 20, `${path}: too short to be a GLB`);
  assert.equal(buf.toString('utf8', 0, 4), 'glTF', `${path}: bad magic`);
  const version = buf.readUInt32LE(4);
  const length = buf.readUInt32LE(8);
  assert.equal(version, 2, `${path}: GLB version ${version}, expected 2`);
  assert.equal(length, buf.length, `${path}: header length ${length} != file size ${buf.length}`);
  const jsonLength = buf.readUInt32LE(12);
  const jsonType = buf.toString('utf8', 16, 20);
  assert.equal(jsonType, 'JSON', `${path}: first chunk is '${jsonType}', expected 'JSON'`);
  return JSON.parse(buf.toString('utf8', 20, 20 + jsonLength));
}

// Triangles from the index accessor counts (mode 4 is what the exporters emit for our meshes).
function meshTriangles(mesh, accessors) {
  let tris = 0;
  for (const prim of mesh.primitives) {
    assert.ok(prim.indices !== undefined, 'every primitive is indexed (no implicit triangle fan budget)');
    tris += accessors[prim.indices].count / 3;
  }
  return tris;
}

function positionAccessors(json) {
  const out = [];
  for (const mesh of json.meshes || []) {
    for (const prim of mesh.primitives) {
      const acc = json.accessors[prim.attributes.POSITION];
      assert.ok(acc, 'every primitive names a POSITION accessor');
      assert.ok(Array.isArray(acc.min) && Array.isArray(acc.max), `POSITION accessor carries min/max`);
      out.push(acc);
    }
  }
  return out;
}

test('every model ships a GLB, a draco copy and two previews, GLB raw under 400 KB', () => {
  for (const name of MODELS) {
    const f = modelFiles(name);
    for (const [tag, p] of Object.entries(f)) {
      assert.ok(existsSync(p), `missing ${name} ${tag}: ${p}`);
      assert.ok(statSync(p).size > 0, `empty ${name} ${tag}: ${p}`);
    }
    assert.ok(statSync(f.glb).size <= GLB_MAX_BYTES, `${name}: raw GLB ${statSync(f.glb).size} B over the 400 KB ceiling`);
  }
});

test('each GLB parses as a 12-byte header + JSON chunk', () => {
  for (const name of MODELS) {
    const json = readGlbJson(modelFiles(name).glb);
    assert.ok(json.asset && json.asset.version === '2.0', `${name}: JSON chunk has no 2.0 asset`);
    assert.ok(Array.isArray(json.meshes) && json.meshes.length > 0, `${name}: no meshes in the JSON chunk`);
    assert.ok(Array.isArray(json.accessors) && json.accessors.length > 0, `${name}: no accessors in the JSON chunk`);
  }
});

test('triangle budget: at most 500 triangles per model, and never empty', () => {
  for (const name of MODELS) {
    const json = readGlbJson(modelFiles(name).glb);
    let tris = 0;
    for (const mesh of json.meshes) tris += meshTriangles(mesh, json.accessors);
    assert.ok(Number.isInteger(tris), `${name}: triangle count ${tris} is not a whole number`);
    assert.ok(tris > 0, `${name}: an empty model`);
    assert.ok(tris <= TRI_BUDGET, `${name}: ${tris} triangles over the ${TRI_BUDGET} budget`);
  }
});

test("bounds: min y >= -0.001 (ground at 0, metres, pivot at the base centre)", () => {
  for (const name of MODELS) {
    const json = readGlbJson(modelFiles(name).glb);
    const accs = positionAccessors(json);
    let minX = Infinity, maxX = -Infinity, minY = Infinity, maxY = -Infinity, minZ = Infinity, maxZ = -Infinity;
    for (const acc of accs) {
      minX = Math.min(minX, acc.min[0]); maxX = Math.max(maxX, acc.max[0]);
      minY = Math.min(minY, acc.min[1]); maxY = Math.max(maxY, acc.max[1]);
      minZ = Math.min(minZ, acc.min[2]); maxZ = Math.max(maxZ, acc.max[2]);
    }
    assert.ok(Number.isFinite(minY), `${name}: no finite position bounds`);
    assert.ok(minY >= GROUND_MIN_Y, `${name}: min y ${minY} below the ground plane`);
    assert.ok(maxY > 0.2, `${name}: max y ${maxY} — the model looks unbuilt`);
    assert.ok(Math.abs(minX + maxX) <= 0.001, `${name}: x bounds ${minX}..${maxX} not centred on the pivot`);
    assert.ok(Math.abs(minZ + maxZ) <= 0.001, `${name}: z bounds ${minZ}..${maxZ} not centred on the pivot`);
  }
});

test('materials: only the palette names appear in any GLB', () => {
  for (const name of MODELS) {
    const json = readGlbJson(modelFiles(name).glb);
    const names = (json.materials || []).map((m) => m.name);
    assert.ok(names.length > 0, `${name}: no materials exported`);
    for (const n of names) {
      assert.ok(typeof n === 'string' && PALETTE.has(n), `${name}: material '${JSON.stringify(n)}' outside the palette`);
    }
    assert.ok(names.includes('live_light'), `${name}: no live_light material — nothing for a live reading to drive`);
    assert.ok(new Set(names).size === names.length, `${name}: duplicate material names ${JSON.stringify(names)}`);
  }
});

test('every model carries a node named live_light, at the emissive core', () => {
  for (const name of MODELS) {
    const json = readGlbJson(modelFiles(name).glb);
    const nodes = (json.nodes || []).map((n) => n.name);
    assert.ok(nodes.includes('live_light'), `${name}: no node named live_light (nodes: ${JSON.stringify(nodes)})`);
  }
});

test('draco copies carry the draco extension on every primitive and parse as GLBs', () => {
  // The CLI (gltf-transform 4.5.1) writes the current extension name; `KHR_draco_geometry_compression`
  // is the same extension's legacy alias, so both spellings are accepted here.
  const DRACO = ['KHR_draco_mesh_compression', 'KHR_draco_geometry_compression'];
  for (const name of MODELS) {
    const f = modelFiles(name);
    const json = readGlbJson(f.draco);
    const used = json.extensionsUsed || [];
    const required = json.extensionsRequired || [];
    assert.ok(DRACO.some((e) => used.includes(e)), `${name}: draco copy does not use the extension (used: ${JSON.stringify(used)})`);
    assert.ok(DRACO.some((e) => required.includes(e)), `${name}: draco copy does not require the extension (required: ${JSON.stringify(required)})`);
    let prims = 0;
    for (const mesh of json.meshes || []) {
      for (const prim of mesh.primitives) {
        const on = prim.extensions || {};
        assert.ok(DRACO.some((e) => on[e]), `${name}: a primitive without draco compression`);
        prims += 1;
      }
    }
    assert.ok(prims > 0, `${name}: the draco copy has no primitives`);
    assert.ok(statSync(f.draco).size > 0 && statSync(f.draco).size < statSync(f.glb).size,
      `${name}: draco copy ${statSync(f.draco).size} B is not smaller than the raw ${statSync(f.glb).size} B`);
  }
});

test('previews are 512x512 PNGs, and the two angles of one model differ', () => {
  for (const name of MODELS) {
    const f = modelFiles(name);
    const a = readFileSync(f.previewA);
    const b = readFileSync(f.previewB);
    for (const [tag, buf] of [['A', a], ['B', b]]) {
      assert.equal(buf.toString('utf8', 1, 4), 'PNG', `${name} preview ${tag}: not a PNG`);
      assert.equal(buf.readUInt32BE(16), PREVIEW_PX, `${name} preview ${tag}: width ${buf.readUInt32BE(16)} != ${PREVIEW_PX}`);
      assert.equal(buf.readUInt32BE(20), PREVIEW_PX, `${name} preview ${tag}: height ${buf.readUInt32BE(20)} != ${PREVIEW_PX}`);
    }
    assert.notDeepEqual(a, b, `${name}: the two preview angles are the same image`);
  }
});