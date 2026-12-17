// W-world-w62-03 agent-phone-masts: the row's own check (node --test, no packages).
//
// What and why: the family ships one phone-mast figure as a GLB plus a
// meshopt-compressed copy, with four 512 px previews. This file is the gate
// that they were built to the contract. It parses each GLB's JSON chunk with
// nothing but node:fs (12-byte header, then the JSON chunk), and asserts what
// the brief fixes: a GLB and a meshopt copy and four 512 px previews per model;
// a raw GLB under 400 KB; one mesh per model; triangles (sum index accessor
// counts / 3) at most 500 per model; exactly two morph targets per primitive
// with extras.targetNames ["pose_waiting", "pose_stopped"]; the lowest point of
// every pose (base POSITION min y plus the target's min y) at or above -0.001
// (ground at 0, pivot at the base centre); only the palette material names;
// and EXT_meshopt_compression on the meshopt copy.
import { test } from 'node:test';
import assert from 'node:assert/strict';
import { existsSync, readFileSync, statSync } from 'node:fs';
import { join } from 'node:path';
import { fileURLToPath } from 'node:url';

const FAMILY = fileURLToPath(new URL('.', import.meta.url));
const MODELS_DIR = join(FAMILY, 'models');
const PREVIEWS_DIR = join(FAMILY, 'previews');

const MODELS = ['phone-mast'];
const PREFIX = 'agent-phone-masts-';
const POSES = ['working', 'waiting', 'stopped'];
const TARGET_NAMES = ['pose_waiting', 'pose_stopped'];

const PALETTE = /^(pal_slate|pal_brass|pal_teal|live_state)$/;

const GLB_MAX_BYTES = 400 * 1024;
const TRI_BUDGET = 500;
const GROUND_TOLERANCE = 0.001;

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
  return { json, buf };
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

function modelFiles(name) {
  return {
    glb: join(MODELS_DIR, `${PREFIX}${name}.glb`),
    meshopt: join(MODELS_DIR, `${PREFIX}${name}_meshopt.glb`),
    previews: POSES.map((pose) => join(PREVIEWS_DIR, `${PREFIX}${name}-${pose}.png`)),
    lineup: join(PREVIEWS_DIR, `${PREFIX}lineup.png`),
  };
}

test('every model ships a GLB, a meshopt copy and four previews, raw GLB under 400 KB', () => {
  for (const name of MODELS) {
    const f = modelFiles(name);
    assert.ok(existsSync(f.glb), `missing glb: ${f.glb}`);
    assert.ok(existsSync(f.meshopt), `missing meshopt copy: ${f.meshopt}`);
    for (const p of [...f.previews, f.lineup]) {
      assert.ok(existsSync(p), `missing preview: ${p}`);
      assert.ok(statSync(p).size > 0, `empty preview: ${p}`);
    }
    assert.ok(statSync(f.glb).size <= GLB_MAX_BYTES,
      `${f.glb}: ${statSync(f.glb).size} bytes > ${GLB_MAX_BYTES}`);
  }
});

test('each GLB parses as a 12-byte header + JSON chunk with one mesh', () => {
  for (const name of MODELS) {
    const { json } = readGlbJson(modelFiles(name).glb);
    assert.ok(Array.isArray(json.meshes) && json.meshes.length === 1,
      `expected exactly one mesh, got ${json.meshes?.length ?? 'none'}`);
    assert.ok(Array.isArray(json.accessors), `${modelFiles(name).glb}: no accessors`);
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

test('two morph targets per primitive with extras.targetNames [pose_waiting, pose_stopped]', () => {
  for (const name of MODELS) {
    const { json } = readGlbJson(modelFiles(name).glb);
    for (const mesh of json.meshes) {
      assert.deepEqual(mesh.extras?.targetNames, TARGET_NAMES,
        `mesh ${mesh.name}: extras.targetNames != [pose_waiting, pose_stopped]`);
      for (const prim of mesh.primitives ?? []) {
        assert.ok(Array.isArray(prim.targets) && prim.targets.length === 2,
          `primitive of ${mesh.name}: expected exactly 2 morph targets, got ${prim.targets?.length ?? 'none'}`);
        assert.deepEqual(prim.extras?.targetNames, TARGET_NAMES,
          `primitive of ${mesh.name}: extras.targetNames != [pose_waiting, pose_stopped]`);
      }
    }
  }
});

test('lowest point of every pose >= -0.001 (ground at 0, metres, pivot at base centre)', () => {
  for (const name of MODELS) {
    const { json } = readGlbJson(modelFiles(name).glb);
    let baseMinY = Infinity;
    for (const mesh of json.meshes) {
      for (const prim of mesh.primitives ?? []) {
        const acc = json.accessors[prim.attributes.POSITION];
        assert.ok(Array.isArray(acc?.min), `${name}: POSITION accessor has no min`);
        baseMinY = Math.min(baseMinY, acc.min[1]);
      }
    }
    assert.ok(Number.isFinite(baseMinY), `${name}: no base POSITION bounds read`);
    assert.ok(baseMinY >= -GROUND_TOLERANCE,
      `${name}: base min y ${baseMinY} < -${GROUND_TOLERANCE} (model sinks below ground)`);
    for (const mesh of json.meshes) {
      for (const prim of mesh.primitives ?? []) {
        for (const target of prim.targets ?? []) {
          const acc = json.accessors[target.POSITION];
          assert.ok(Array.isArray(acc?.min), `${name}: morph target POSITION accessor has no min`);
          const lowest = baseMinY + acc.min[1];
          assert.ok(lowest >= -GROUND_TOLERANCE,
            `${name}: pose lowest point ${lowest} < -${GROUND_TOLERANCE} (base min y ${baseMinY} + target min y ${acc.min[1]})`);
        }
      }
    }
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

test('meshopt copy carries EXT_meshopt_compression', () => {
  for (const name of MODELS) {
    const { json } = readGlbJson(modelFiles(name).meshopt);
    const used = json.extensionsUsed ?? [];
    assert.ok(used.includes('EXT_meshopt_compression'),
      `${name}: meshopt copy does not use EXT_meshopt_compression`);
    for (const bv of json.bufferViews ?? []) {
      assert.ok(bv.extensions?.EXT_meshopt_compression,
        `${name}: a bufferView lacks the EXT_meshopt_compression extension object`);
    }
  }
});

test('previews are 512x512 PNGs', () => {
  for (const name of MODELS) {
    const f = modelFiles(name);
    for (const p of [...f.previews, f.lineup]) {
      const b = readFileSync(p);
      assert.equal(b.toString('utf8', 1, 4), 'PNG', `${p}: not a PNG`);
      assert.equal(b.readUInt32BE(16), 512, `${p}: width != 512`);
      assert.equal(b.readUInt32BE(20), 512, `${p}: height != 512`);
    }
  }
});
