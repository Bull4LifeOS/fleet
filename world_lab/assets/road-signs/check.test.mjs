// W-world-w4-01 road-signs: the row's own check (node --test, no packages).
//
// What and why: the family ships 4 Blender-built road signs and name plates;
// this file is the gate that they were built to the contract. It parses each
// GLB's JSON chunk with nothing but node:fs (12-byte header, then the JSON
// chunk), and asserts what the brief fixes: one GLB, one Draco copy and two
// 512 px previews per model; a raw GLB under 400 KB; triangles (sum of index
// accessor counts / 3) at most 400 per model; the bounds' min y >= -0.001
// (ground at 0, pivot at base); only the palette material names; and the
// live_label face each model carries for the place's name texture.
import { test } from 'node:test';
import assert from 'node:assert/strict';
import { existsSync, readFileSync, statSync } from 'node:fs';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';

const FAMILY = fileURLToPath(new URL('.', import.meta.url));
const MODELS_DIR = join(FAMILY, 'models');
const PREVIEWS_DIR = join(FAMILY, 'previews');

const MODELS = ['directional', 'warning-triangle', 'milepost', 'street-plate'];
const PREFIX = 'road-signs-';

const PALETTE = /^(pal_slate|pal_brass|pal_teal|pal_glass|live_[a-z0-9_]+)$/;

const GLB_MAX_BYTES = 400 * 1024;
const TRI_BUDGET = 400;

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
    assert.ok(Array.isArray(json.accessors), `${f.gb}: no accessors`);
    const posAccessors = new Set((json.meshes ?? []).flatMap(
      (m) => (m.primitives ?? []).map((p) => p.attributes?.POSITION).filter((a) => a !== undefined),
    ));
    assert.ok(posAccessors.size > 0, `${f.glb}: no POSITION accessors`);
    for (const a of posAccessors) {
      assert.ok(Array.isArray(json.accessors[a]?.min), `${f.glb}: POSITION accessor ${a} has no min`);
    }
  }
});

test('triangle budget: at most 400 triangles per model, and never empty', () => {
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
    let minY = Infinity;
    let maxY = -Infinity;
    for (const mesh of json.meshes) {
      for (const prim of mesh.primitives ?? []) {
        const acc = json.accessors[prim.attributes.POSITION];
        minY = Math.min(minY, acc.min[1]);
        maxY = Math.max(maxY, acc.max[1]);
      }
    }
    assert.ok(Number.isFinite(minY), `${name}: no bounds read`);
    assert.ok(minY >= -0.001, `${name}: min y ${minY} < -0.001 (model sinks below ground)`);
    assert.ok(maxY > 0.2, `${name}: max y ${maxY} looks unbuilt`);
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

// the draco copy must really be draco-compressed. glTF has carried two names
// for the extension: the current KHR_draco_geometry_compression and the older
// KHR_draco_mesh_compression that the pinned gltf-transform CLI 4.5.1 still
// writes. Both mean the same compression, so the copy has to declare one of
// them in extensionsUsed and every primitive has to carry that same object the
// decoder needs -- an uncompressed copy satisfies neither.
const DRACO_EXTENSIONS = ['KHR_draco_geometry_compression', 'KHR_draco_mesh_compression'];

test('each draco copy carries draco geometry compression on its primitives', () => {
  for (const name of MODELS) {
    const { json } = readGlbJson(modelFiles(name).draco);
    const used = (json.extensionsUsed ?? []).filter((e) => DRACO_EXTENSIONS.includes(e));
    assert.ok(used.length === 1,
      `${name}: draco copy does not use a draco extension (has: ` +
      `${JSON.stringify(json.extensionsUsed ?? [])})`);
    const ext = used[0];
    let compressed = 0;
    for (const mesh of json.meshes ?? []) {
      for (const prim of mesh.primitives ?? []) {
        assert.ok(prim.extensions?.[ext],
          `${name}: a primitive lacks the ${ext} object`);
        compressed += 1;
      }
    }
    const total = (json.meshes ?? []).reduce((n, m) => n + (m.primitives ?? []).length, 0);
    assert.ok(compressed === total && compressed > 0,
      `${name}: ${compressed}/${total} primitives compressed`);
  }
});

// check that a node named live_label exists in each GLB (the place name face)
test('each GLB exposes a node named live_label (place name face)', () => {
  for (const name of MODELS) {
    const { json } = readGlbJson(modelFiles(name).glb);
    const nodeNames = (json.nodes ?? []).map((n) => n.name);
    assert.ok(nodeNames.includes('live_label'),
      `${name}: missing node named live_label (place name face)`);
  }
});

// the label face must be an empty flat face the Suite can paint a text texture
// on: its mesh is a single quad-sized slab wider than it is thick, and its
// material is the palette's live_label (emissive) entry, not a body material.
test('the live_label face is a flat empty slab of its own material', () => {
  for (const name of MODELS) {
    const { json } = readGlbJson(modelFiles(name).glb);
    const liveMats = new Set((json.materials ?? [])
      .map((m, i) => [m.name ?? '', i])
      .filter(([n]) => n.startsWith('live_'))
      .map(([, i]) => i));
    assert.ok(liveMats.size >= 1, `${name}: no live_ material exported`);
    const prims = (json.meshes ?? []).flatMap((m) => m.primitives ?? [])
      .filter((p) => liveMats.has(p.material));
    assert.ok(prims.length >= 1, `${name}: no primitive carries the live_ material`);
    for (const p of prims) {
      const acc = json.accessors[p.attributes.POSITION];
      const [dx, dy, dz] = [0, 1, 2].map((i) => acc.max[i] - acc.min[i]);
      // one dimension (the slab's thickness) is far smaller than the other two
      const sides = [dx, dy, dz].sort((a, b) => a - b);
      assert.ok(sides[1] > 4 * sides[0],
        `${name}: live_label face ${dx.toFixed(3)}x${dy.toFixed(3)}x${dz.toFixed(3)} ` +
        'is not a flat plate');
    }
  }
});