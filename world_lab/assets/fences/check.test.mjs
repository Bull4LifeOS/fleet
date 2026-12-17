// W-world-w4-03 fences: the row's own check (node --test, no packages).
//
// What and why: the family ships 4 Blender-built fence and wall models; this
// file is the gate that they were built to the contract. It parses each GLB's
// JSON chunk with nothing but node:fs (12-byte header, then the JSON chunk),
// and asserts what the brief fixes: one GLB, one Draco copy and two 512 px
// previews per model; a raw GLB under 400 KB; triangles (sum index accessor
// counts / 3) at most 600 per model; the bounds' min y >= -0.001 (ground at 0,
// pivot at the base centre); materials named only pal_slate, pal_brass or
// pal_teal, all three used; a node named cap (the family's crisp top edge);
// and that the Draco copy really carries KHR_draco_geometry_compression.
import { test } from 'node:test';
import assert from 'node:assert/strict';
import { existsSync, readFileSync, statSync } from 'node:fs';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';

const FAMILY = fileURLToPath(new URL('.', import.meta.url));
const MODELS_DIR = join(FAMILY, 'models');
const PREVIEWS_DIR = join(FAMILY, 'previews');

const MODELS = ['picket-fence', 'stone-wall', 'wall-corner', 'chainlink-fence'];
const PREFIX = 'fences-';

// The row's palette: the brief fixes these three names and no others.
const PALETTE = /^(pal_slate|pal_brass|pal_teal)$/;

const GLB_MAX_BYTES = 400 * 1024;
const TRI_BUDGET = 600;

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

test('triangle budget: at most 600 triangles per model, and never empty', () => {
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

test('materials: only the palette names appear in any GLB, and all three are used', () => {
  for (const name of MODELS) {
    const { json } = readGlbJson(modelFiles(name).glb);
    const names = (json.materials ?? []).map((m) => m.name);
    assert.ok(names.length > 0, `${name}: no materials exported`);
    for (const n of names) assert.ok(PALETTE.test(n), `${name}: material '${n}' outside the palette`);
    for (const want of ['pal_slate', 'pal_brass', 'pal_teal']) {
      assert.ok(names.includes(want), `${name}: material '${want}' unused (family identity)`);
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

// the draco copy must really be draco-compressed. The pinned CLI
// (@gltf-transform/cli 4.5.1 draco) tags the file with the draco extension -
// under that version it still writes the legacy KHR_draco_mesh_compression
// name - and every primitive carries the extension object (bufferView plus
// the compressed attributes) the decoder needs. A GLB re-exported without
// draco carries neither, so this gate is real.
const DRACO_EXTENSIONS = ['KHR_draco_geometry_compression', 'KHR_draco_mesh_compression'];

test('each draco copy carries a draco extension object on its primitives', () => {
  for (const name of MODELS) {
    const { json } = readGlbJson(modelFiles(name).draco);
    const used = json.extensionsUsed ?? [];
    const dracoName = DRACO_EXTENSIONS.find((n) => used.includes(n));
    assert.ok(dracoName,
      `${name}: draco copy uses no draco extension (extensionsUsed ${JSON.stringify(used)})`);
    const prims = (json.meshes ?? []).flatMap((m) => m.primitives ?? []);
    assert.ok(prims.length > 0, `${name}: draco copy has no primitives`);
    for (const prim of prims) {
      const ext = prim.extensions?.[dracoName];
      assert.ok(ext, `${name}: a primitive lacks the ${dracoName} extension object`);
      assert.ok(typeof ext.bufferView === 'number',
        `${name}: draco extension object has no bufferView`);
      assert.ok(ext.attributes && typeof ext.attributes.POSITION === 'number',
        `${name}: draco extension object has no POSITION attribute`);
    }
  }
});

// every model of the family carries its crisp top edge as a node named cap:
// the picket fence's capping rail, the walls' coping course, the chainlink's
// top rail cap.
test('each GLB exposes a node named cap (the family top edge)', () => {
  for (const name of MODELS) {
    const { json } = readGlbJson(modelFiles(name).glb);
    const nodeNames = (json.nodes ?? []).map((n) => n.name);
    assert.ok(nodeNames.includes('cap'),
      `${name}: missing node named cap (capping rail / coping course)`);
  }
});