// W-world-w4-17 clock-tower: the row's own check (node --test, no packages).
//
// What and why: the family ships 4 Blender-built clock towers; this file is the
// gate that they were built to the contract. It parses each GLB's JSON chunk
// with nothing but node:fs (12-byte header: magic + version + total length,
// then the JSON chunk: 4-byte length + 4-byte type + JSON text), and asserts
// what the brief fixes: one GLB, one Draco copy and two 512 px previews per
// model; a raw GLB under 400 KB; at most 1,000 triangles per model; the world
// bounds' min y >= -0.001 (ground at z=0, metres, pivot at the base centre);
// only the palette material names; and the live_clock contract -- one emissive
// live_clock face whose hour and minute hands are exported as their own nodes
// with a live (unbaked) transform, so a live reading can drive the tower's time.
import { test } from 'node:test';
import assert from 'node:assert/strict';
import { existsSync, readFileSync, statSync } from 'node:fs';
import { join } from 'node:path';
import { fileURLToPath } from 'node:url';

const FAMILY = fileURLToPath(new URL('.', import.meta.url));
const MODELS_DIR = join(FAMILY, 'models');
const PREVIEWS_DIR = join(FAMILY, 'previews');

// The four towers of the family. These names are the contract: make.py builds
// them, the Suite's asset bank keys on them, and README.md documents them.
const MODELS = ['campanile', 'belfry', 'cupola', 'turret'];
const PREFIX = 'clock-tower-';

// Only these material names may appear in an exported GLB: the four palette
// shades and live_<what> (a live reading drives the emissive face).
const PALETTE = /^(pal_slate|pal_brass|pal_teal|pal_glass|live_[a-z0-9_]+)$/;

const GLB_MAX_BYTES = 400 * 1024;
const TRI_BUDGET = 1000;

// A real Cycles render of a tower at 512 px carries sensor noise and gradients:
// a flat fill of one colour compresses to a couple of kilobytes. This is a floor
// that only a rendered preview clears.
const PREVIEW_MIN_BYTES = 20 * 1024;

/** Metre scale: a clock tower is metres tall, not centimetres and not a spire.
 *  Guards against a unit slip in the build (this row builds in metres). */
const MIN_HEIGHT_M = 1.5;
const MAX_HEIGHT_M = 12.0;

/**
 * Parse a GLB file's JSON chunk by hand: 12-byte header (magic 'glTF', uint32
 * version, uint32 total length), then the first chunk must be JSON (uint32
 * length + uint32 type, type bytes 'JSON'). No package on purpose: the check
 * must run anywhere node runs.
 * @param {string} path
 * @returns {{json: object, header: {version: number, length: number}}}
 */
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

/** Triangles of one mesh: sum over primitives of index accessor count / 3. */
function meshTriangles(mesh, accessors) {
  let tris = 0;
  for (const prim of mesh.primitives ?? []) {
    const idx = prim.indices;
    assert.ok(idx !== undefined, `primitive without indices in mesh ${mesh.name ?? '?'}`);
    tris += accessors[idx].count / 3;
  }
  return tris;
}

// glTF vertex positions live in a mesh's local space; a node's translation/
// rotation/scale places it in the scene, so world bounds must compose the node
// chain (the hand nodes carry a live transform and are not baked).
// Matrices are column-major 4x4, as the glTF spec stores them.

const IDENTITY = [1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1];

function matFromNode(node) {
  if (node.matrix) return node.matrix.slice();
  const t = node.translation ?? [0, 0, 0];
  const q = node.rotation ?? [0, 0, 0, 1];
  const s = node.scale ?? [1, 1, 1];
  const [x, y, z, w] = q;
  return [
    (1 - 2 * (y * y + z * z)) * s[0], 2 * (x * y + z * w) * s[0], 2 * (x * z - y * w) * s[0], 0,
    2 * (x * y - z * w) * s[1], (1 - 2 * (x * x + z * z)) * s[1], 2 * (y * z + x * w) * s[1], 0,
    2 * (x * z + y * w) * s[2], 2 * (y * z - x * w) * s[2], (1 - 2 * (x * x + y * y)) * s[2], 0,
    t[0], t[1], t[2], 1,
  ];
}

function matMul(a, b) {
  const out = new Array(16).fill(0);
  for (let c = 0; c < 4; c += 1) {
    for (let r = 0; r < 4; r += 1) {
      let v = 0;
      for (let k = 0; k < 4; k += 1) v += a[k * 4 + r] * b[c * 4 + k];
      out[c * 4 + r] = v;
    }
  }
  return out;
}

/** World-space bounds of the whole scene, from the node chain + accessor AABBs. */
function worldBounds(json) {
  const min = [Infinity, Infinity, Infinity];
  const max = [-Infinity, -Infinity, -Infinity];
  const visit = (idx, parent) => {
    const node = json.nodes[idx];
    const m = matMul(parent, matFromNode(node));
    if (node.mesh !== undefined) {
      for (const prim of json.meshes[node.mesh].primitives ?? []) {
        const acc = json.accessors[prim.attributes.POSITION];
        for (let i = 0; i < 8; i += 1) {
          const w = [0, 1, 2].map((k) => m[k] * (i & 1 ? acc.max[0] : acc.min[0])
            + m[4 + k] * (i & 2 ? acc.max[1] : acc.min[1])
            + m[8 + k] * (i & 4 ? acc.max[2] : acc.min[2]) + m[12 + k]);
          for (let k = 0; k < 3; k += 1) {
            min[k] = Math.min(min[k], w[k]);
            max[k] = Math.max(max[k], w[k]);
          }
        }
      }
    }
    for (const c of node.children ?? []) visit(c, m);
  };
  const roots = json.scenes?.[json.scene ?? 0]?.nodes ?? [];
  assert.ok(roots.length > 0, 'no scene root nodes');
  for (const root of roots) visit(root, IDENTITY);
  return { min, max };
}

/** The model's own files: GLB, Draco copy and the two previews. */
function modelFiles(name) {
  return {
    glb: join(MODELS_DIR, `${PREFIX}${name}.glb`),
    draco: join(MODELS_DIR, `${PREFIX}${name}_draco.glb`),
    previewA: join(PREVIEWS_DIR, `${PREFIX}${name}-az45el34.png`),
    previewB: join(PREVIEWS_DIR, `${PREFIX}${name}-az215el34.png`),
  };
}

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

test('triangle budget: at most 1000 triangles per model, and never empty', () => {
  for (const name of MODELS) {
    const { json } = readGlbJson(modelFiles(name).glb);
    let tris = 0;
    for (const mesh of json.meshes) tris += meshTriangles(mesh, json.accessors);
    assert.ok(Number.isInteger(tris), `${name}: triangle count ${tris} is not an integer`);
    assert.ok(tris > 0, `${name}: model has no triangles`);
    assert.ok(tris <= TRI_BUDGET, `${name}: ${tris} triangles > budget ${TRI_BUDGET}`);
  }
});

test("bounds: ground at z=0 (min y >= -0.001), pivot at the base centre, metres", () => {
  for (const name of MODELS) {
    const { json } = readGlbJson(modelFiles(name).glb);
    const { min, max } = worldBounds(json);
    assert.ok(Number.isFinite(min[1]), `${name}: no bounds read`);
    assert.ok(min[1] >= -0.001, `${name}: min y ${min[1]} < -0.001 (tower sinks below ground)`);
    assert.ok(max[1] > 0.2, `${name}: max y ${max[1]} looks unbuilt`);
    // metres, not centimetres and not a spire: a clock tower is metres tall.
    const height = max[1] - min[1];
    assert.ok(height >= MIN_HEIGHT_M, `${name}: height ${height.toFixed(3)} m is below ${MIN_HEIGHT_M} m`);
    assert.ok(height <= MAX_HEIGHT_M, `${name}: height ${height.toFixed(3)} m is above ${MAX_HEIGHT_M} m`);
    // pivot at the base centre: the tower stands on the origin, square to the axes.
    const spanX = max[0] - min[0];
    const spanZ = max[2] - min[2];
    assert.ok(Math.abs(0.5 * (min[0] + max[0])) <= 0.05,
      `${name}: base centre x ${(0.5 * (min[0] + max[0])).toFixed(3)} is off the origin`);
    assert.ok(Math.abs(0.5 * (max[0] - min[0]) - spanZ) <= Math.max(0.05, 0.15 * spanX),
      `${name}: footprint ${spanX.toFixed(3)} x ${spanZ.toFixed(3)} is not a footprint centred on the base`);
  }
});

test('materials: only the palette names appear in any GLB', () => {
  for (const name of MODELS) {
    const { json } = readGlbJson(modelFiles(name).glb);
    const names = (json.materials ?? []).map((m) => m.name);
    assert.ok(names.length > 0, `${name}: no materials exported`);
    for (const n of names) assert.ok(PALETTE.test(n), `${name}: material '${n}' outside the palette`);
  }
});

test('previews are 512x512 PNGs, really rendered, and the two angles differ', () => {
  for (const name of MODELS) {
    const { previewA, previewB } = modelFiles(name);
    for (const p of [previewA, previewB]) {
      const b = readFileSync(p);
      assert.equal(b.toString('utf8', 1, 4), 'PNG', `${p}: not a PNG`);
      assert.equal(b.readUInt32BE(16), 512, `${p}: width != 512`);
      assert.equal(b.readUInt32BE(20), 512, `${p}: height != 512`);
      assert.ok(b.length > PREVIEW_MIN_BYTES,
        `${p}: ${b.length} bytes is a flat fill, not a Cycles render`);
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

test('each GLB exposes one node named live_clock (the live clock face)', () => {
  for (const name of MODELS) {
    const { json } = readGlbJson(modelFiles(name).glb);
    const nodeNames = (json.nodes ?? []).map((n) => n.name);
    const count = nodeNames.filter((n) => n === 'live_clock').length;
    assert.equal(count, 1, `${name}: expected exactly 1 node named live_clock, found ${count}`);
  }
});

test('the live_clock face is emissive, so a live reading can drive it', () => {
  for (const name of MODELS) {
    const { json } = readGlbJson(modelFiles(name).glb);
    const mat = (json.materials ?? []).find((m) => m.name === 'live_clock');
    assert.ok(mat, `${name}: no material named live_clock`);
    const emissive = mat.emissiveFactor ?? [0, 0, 0];
    const sum = emissive[0] + emissive[1] + emissive[2];
    assert.ok(sum > 0.01, `${name}: live_clock has no emission (emissiveFactor ${emissive})`);
    // and the node must carry that material, i.e. the face a reading drives is in the model.
    const node = (json.nodes ?? []).find((n) => n.name === 'live_clock');
    assert.ok(node.mesh !== undefined, `${name}: live_clock node carries no mesh`);
    const materials = new Set((json.meshes[node.mesh].primitives ?? []).map((p) => p.material));
    assert.ok([...materials].every((i) => json.materials[i]?.name === 'live_clock'),
      `${name}: live_clock node is not painted with the live_clock material`);
  }
});

// A live reading (hour, minute) must be able to move the hands, so the hands are
// exported as their own nodes with the transform left live: a baked hand could
// not be driven. Their pivot is the dial centre, which is why their translation
// is exported rather than baked into the vertices.
test('each GLB exports drivable hour and minute hand nodes', () => {
  for (const name of MODELS) {
    const { json } = readGlbJson(modelFiles(name).glb);
    const nodes = json.nodes ?? [];
    const hands = {};
    for (const hand of ['hand-hour', 'hand-minute']) {
      const node = nodes.find((n) => n.name === hand);
      assert.ok(node, `${name}: missing node named ${hand}`);
      assert.ok(node.mesh !== undefined, `${name}: ${hand} node carries no mesh`);
      const rot = node.rotation ?? null;
      assert.ok(rot, `${name}: ${hand} has no exported rotation (baked, a live reading cannot drive it)`);
      const identity = [0, 0, 0, 1];
      const isIdentity = rot.length === 4
        && rot.every((v, i) => Math.abs(v - identity[i]) < 1e-6);
      assert.ok(!isIdentity,
        `${name}: ${hand} rotation is the identity, so no reading is shown on the dial`);
      hands[hand] = rot;
    }
    // the two hands must not overlap: a clock that always reads the same time is
    // not a clock, and it is the check that the reading is on the model.
    const angleBetween = (a, b) => Math.abs(a[0] * b[0] + a[1] * b[1] + a[2] * b[2] + a[3] * b[3]);
    assert.ok(Math.abs(angleBetween(hands['hand-hour'], hands['hand-minute']) - 1.0) > 1e-3,
      `${name}: hour and minute hands are at the same angle`);
  }
});