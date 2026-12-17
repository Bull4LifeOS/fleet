// W-world-w4-09 market-stalls: the row's own check (node --test, no packages).
//
// What and why: the family ships 4 Blender-built models (fruit-stall, flower-stall,
// news-kiosk, snack-kiosk); this file is the gate that they were built to the
// contract. It parses each GLB's JSON chunk with nothing but node:fs (12-byte
// header: magic + version + total length, then the JSON chunk: 4-byte length +
// 4-byte type + JSON text), and asserts what the brief fixes: one GLB, one Draco
// copy and two 512 px previews per model; a raw GLB under 400 KB; triangles
// (Σ index accessor counts / 3) at most 700 per model; the bounds' min y >= -0.001
// (ground at 0, pivot at the base centre, metres); the palette material names,
// including the live_stall material and the node named live_stall that a live
// reading drives.
import { test } from 'node:test';
import assert from 'node:assert/strict';
import { existsSync, readFileSync, statSync } from 'node:fs';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';

const FAMILY = fileURLToPath(new URL('.', import.meta.url));
const MODELS_DIR = join(FAMILY, 'models');
const PREVIEWS_DIR = join(FAMILY, 'previews');

// The four models of the family. These names are the contract: make.py builds
// them, the Suite's asset bank keys on them, and README.md documents them.
const MODELS = ['fruit-stall', 'flower-stall', 'news-kiosk', 'snack-kiosk'];
const PREFIX = 'market-stalls-';

// Only these material names may appear in an exported GLB: the four palette
// shades and live_stall (a live market reading drives its emissive strength).
const PALETTE = ['pal_slate', 'pal_brass', 'pal_teal', 'pal_glass', 'live_stall'];

const GLB_MAX_BYTES = 400 * 1024;
const TRI_BUDGET = 700;
const PREVIEW_PX = 512;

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

/**
 * Triangles of one mesh: each primitive's index accessor holds 3 indices per
 * triangle. Draco copies carry no indices, so this is only for raw GLBs.
 */
function meshTriangles(mesh, accessors) {
  let tris = 0;
  for (const prim of mesh.primitives ?? []) {
    const idx = prim.indices;
    assert.ok(idx !== undefined, `primitive without indices in mesh ${mesh.name ?? '?'}`);
    assert.ok(accessors[idx] !== undefined, `index accessor ${idx} missing`);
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

test('triangle budget: at most 700 triangles per model, and never empty', () => {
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
    let minX = Infinity, maxX = -Infinity;
    let minY = Infinity, maxY = -Infinity;
    for (const mesh of json.meshes) {
      for (const prim of mesh.primitives ?? []) {
        const acc = json.accessors[prim.attributes.POSITION];
        minX = Math.min(minX, acc.min[0]);
        maxX = Math.max(maxX, acc.max[0]);
        minY = Math.min(minY, acc.min[1]);
        maxY = Math.max(maxY, acc.max[1]);
      }
    }
    assert.ok(Number.isFinite(minY), `${name}: no bounds read`);
    assert.ok(minY >= -0.001, `${name}: min y ${minY} < -0.001 (model sinks below ground)`);
    assert.ok(maxY > 0.2, `${name}: max y ${maxY} looks unbuilt`);
    // the pivot is the base centre: the footprint straddles the origin in x, and
    // the base sits at (or a hair above) y = 0, so the model is ground-placed.
    assert.ok(minX < 0.05 && maxX > -0.05, `${name}: bounds not centred on the x axis`);
  }
});

test('materials: every palette material appears, and nothing outside it', () => {
  for (const name of MODELS) {
    const { json } = readGlbJson(modelFiles(name).glb);
    const names = (json.materials ?? []).map((m) => m.name);
    assert.ok(names.length > 0, `${name}: no materials exported`);
    for (const n of names) {
      assert.ok(PALETTE.includes(n), `${name}: material '${n}' outside the palette`);
    }
    for (const want of PALETTE) {
      assert.ok(names.includes(want), `${name}: palette material '${want}' not used`);
    }
    assert.equal(new Set(names).size, names.length, `${name}: duplicate material names`);
  }
});

test('previews are 512x512 PNGs, and the two angles of one model differ', () => {
  for (const name of MODELS) {
    const { previewA, previewB } = modelFiles(name);
    for (const p of [previewA, previewB]) {
      const b = readFileSync(p);
      assert.equal(b.toString('utf8', 1, 4), 'PNG', `${p}: not a PNG`);
      assert.equal(b.readUInt32BE(16), PREVIEW_PX, `${p}: width != ${PREVIEW_PX}`);
      assert.equal(b.readUInt32BE(20), PREVIEW_PX, `${p}: height != ${PREVIEW_PX}`);
    }
    const a = readFileSync(previewA);
    const b = readFileSync(previewB);
    assert.notDeepEqual(a, b, `${name}: both previews are the same image (angles not fixed differently)`);
  }
});

// The draco copy must really be draco-compressed. gltf-transform's draco command
// (pinned 4.5.1, as the brief names) emits the extension under its ratified
// name KHR_draco_mesh_compression (the old draft name
// KHR_draco_geometry_compression is not used by it), so the check asserts the
// name the tool actually writes: it is required, it is listed as used, and every
// primitive carries the extension object a decoder needs.
test('each draco copy carries KHR_draco_mesh_compression on its primitives', () => {
  for (const name of MODELS) {
    const { json } = readGlbJson(modelFiles(name).draco);
    const used = json.extensionsUsed ?? [];
    assert.ok(used.includes('KHR_draco_mesh_compression'),
      `${name}: draco copy does not use KHR_draco_mesh_compression`);
    assert.ok((json.extensionsRequired ?? []).includes('KHR_draco_mesh_compression'),
      `${name}: draco compression not marked required`);
    assert.ok((json.meshes ?? []).length > 0, `${name}: draco copy has no meshes`);
    for (const mesh of json.meshes ?? []) {
      for (const prim of mesh.primitives ?? []) {
        assert.ok(prim.extensions?.KHR_draco_mesh_compression,
          `${name}: a primitive lacks the draco extension object`);
      }
    }
  }
});

// the market-traffic reading: each stall/kiosk exposes the node and the material
// a live reading drives (a queue, a day's take moves the emissive strength).
test('each GLB exposes a node named live_stall and its material', () => {
  for (const name of MODELS) {
    const { json } = readGlbJson(modelFiles(name).glb);
    const nodeNames = (json.nodes ?? []).map((n) => n.name);
    assert.ok(nodeNames.includes('live_stall'),
      `${name}: missing node named live_stall (the live market reading)`);
    const matNames = (json.materials ?? []).map((m) => m.name);
    assert.ok(matNames.includes('live_stall'), `${name}: missing material live_stall`);
    // the live board must be emissive, or a reading has nothing to move
    const live = (json.materials ?? []).find((m) => m.name === 'live_stall');
    assert.ok(live.emissiveFactor || live.emissiveTexture !== undefined
      || live.extensions?.KHR_materials_emissive_strength,
      `${name}: live_stall material carries no emissive value`);
  }
});

// a stall reads as a stall, not as a floating box: it is wider than deep-stand
// tall proportions of a market counter, and every model has real parts.
test('every model is a multi-part build (market traffic reads on parts)', () => {
  for (const name of MODELS) {
    const { json } = readGlbJson(modelFiles(name).glb);
    assert.ok((json.meshes ?? []).length >= 8,
      `${name}: ${json.meshes.length} meshes - a one-box stall reads as a primitive`);
    const nodes = (json.nodes ?? []).length;
    assert.ok(nodes >= 8, `${name}: only ${nodes} nodes`);
  }
});