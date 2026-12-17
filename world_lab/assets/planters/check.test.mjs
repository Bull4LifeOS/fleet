// W-world-w4-11 planters: the row's own check (node --test, no packages).
//
// What and why: the family ships 6 Blender-built planter & shrub models; this
// file is the gate that they were built to the brief. It parses each GLB's JSON
// chunk with nothing but node:fs (12-byte header: magic + version + total
// length, then the JSON chunk: 4-byte length + 4-byte type + JSON text), and
// asserts what the brief fixes: one GLB, one Draco copy and two 512 px previews
// per model; a raw GLB under 400 KB; triangles (index accessor counts / 3) at
// most 500 per model; the bounds' min y >= -0.001 (ground at 0, pivot at the
// base centre); only the four palette material names.
import { test } from 'node:test';
import assert from 'node:assert/strict';
import { existsSync, readFileSync, statSync } from 'node:fs';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';

const FAMILY = fileURLToPath(new URL('.', import.meta.url));
const MODELS_DIR = join(FAMILY, 'models');
const PREVIEWS_DIR = join(FAMILY, 'previews');

// The six models of the family. These names are the contract: make.py builds
// them, the Suite's asset bank keys on them, and README.md documents them.
const MODELS = ['trough', 'urn', 'pot', 'wall-box', 'shrub-clump', 'topiary'];
const PREFIX = 'planters-';

// The brief fixes the material names to the four palette entries; a planter
// carries no live reading, so no live_* material exists in this family.
const PALETTE = /^(pal_slate|pal_brass|pal_teal|pal_glass)$/;

const GLB_MAX_BYTES = 400 * 1024;
const TRI_BUDGET = 500;

/**
 * Parse a GLB file's JSON chunk by hand: 12-byte header (magic 'glTF', uint32
 * version, uint32 total length), then the first chunk must be JSON (uint32
 * length + uint32 type, type bytes 'JSON'). No package is used on purpose: the
 * check must run anywhere node runs.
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
// chain. Matrices are column-major 4x4, as the glTF spec stores them.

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
    assert.ok(statSync(f.draco).size <= GLB_MAX_BYTES,
      `${f.draco}: ${statSync(f.draco).size} bytes > ${GLB_MAX_BYTES}`);
  }
});

test('each GLB parses as a 12-byte header + JSON chunk', () => {
  for (const name of MODELS) {
    const f = modelFiles(name);
    const { json } = readGlbJson(f.glb);
    assert.ok(Array.isArray(json.meshes) && json.meshes.length > 0, `${f.glb}: no meshes`);
    assert.ok(Array.isArray(json.accessors), `${f.glb}: no accessors`);
    // POSITION accessors carry spec-required min/max; the bounds gate reads them.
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
    let tris = 0;
    for (const mesh of json.meshes) tris += meshTriangles(mesh, json.accessors);
    assert.ok(Number.isInteger(tris), `${name}: triangle count ${tris} is not an integer`);
    assert.ok(tris > 0, `${name}: model has no triangles`);
    assert.ok(tris <= TRI_BUDGET, `${name}: ${tris} triangles > budget ${TRI_BUDGET}`);
  }
});

test("bounds: min y >= -0.001 (ground at 0, metres, pivot at the base centre)", () => {
  for (const name of MODELS) {
    const { json } = readGlbJson(modelFiles(name).glb);
    const { min, max } = worldBounds(json);
    assert.ok(Number.isFinite(min[1]), `${name}: no bounds read`);
    assert.ok(min[1] >= -0.001, `${name}: min y ${min[1]} < -0.001 (model sinks below ground)`);
    assert.ok(max[1] > 0.2, `${name}: max y ${max[1]} looks unbuilt`);
    // pivot at the base centre: the footprint is centred on x/z within a millimetre
    assert.ok(Math.abs(0.5 * (min[0] + max[0])) <= 0.001,
      `${name}: x not centred (${0.5 * (min[0] + max[0])})`);
    assert.ok(Math.abs(0.5 * (min[2] + max[2])) <= 0.001,
      `${name}: z not centred (${0.5 * (min[2] + max[2])})`);
  }
});

test('materials: only the four palette names appear in any GLB', () => {
  for (const name of MODELS) {
    const { json } = readGlbJson(modelFiles(name).glb);
    const names = (json.materials ?? []).map((m) => m.name);
    assert.ok(names.length > 0, `${name}: no materials exported`);
    for (const n of names) assert.ok(PALETTE.test(n), `${name}: material '${n}' outside the palette`);
  }
});

test('each draco copy carries KHR_draco_mesh_compression on its primitives', () => {
  for (const name of MODELS) {
    const { json } = readGlbJson(modelFiles(name).draco);
    // The pinned gltf-transform CLI 4.5.1 emits the current Khronos name
    // KHR_draco_mesh_compression (the older KHR_draco_geometry_compression
    // spelling is deprecated); either way every primitive must be compressed.
    const dracoExt = (json.extensionsUsed ?? []).find((e) => e.startsWith('KHR_draco'));
    assert.ok(dracoExt, `${name}: draco copy does not declare a KHR_draco extension`);
    for (const mesh of json.meshes ?? []) {
      for (const prim of mesh.primitives ?? []) {
        const ext = prim.extensions?.[dracoExt];
        assert.ok(ext, `${name}: a primitive is not draco-compressed`);
        assert.ok(Number.isInteger(ext.bufferView), `${name}: draco primitive has no bufferView`);
        assert.ok(ext.attributes && ext.attributes.POSITION !== undefined,
          `${name}: draco primitive compresses no POSITION`);
      }
    }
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