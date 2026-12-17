// Bus stops & shelters: the gate for this family's outputs.
//
// what: parses each GLB's JSON chunk (12-byte header, then the JSON chunk), checks
// the triangle budget, the ground (bounds min y >= -0.001) and the material names,
// plus the family's other promises: the live_bus face, the Draco copy, the two
// 512 px previews and the raw size cap.
// why: World A reads these GLBs directly; a model over budget, sunk below ground or
// wearing an off-palette material would break the draw and the port into the Suite.
//
// run from the repo root: node --test world_lab/assets/bus-stops/check.test.mjs

import { describe, test } from "node:test";
import assert from "node:assert/strict";
import { existsSync, readFileSync, statSync } from "node:fs";
import { join } from "node:path";
import { fileURLToPath } from "node:url";

const FAMILY_DIR = fileURLToPath(new URL(".", import.meta.url));
const MODELS_DIR = join(FAMILY_DIR, "models");
const PREVIEWS_DIR = join(FAMILY_DIR, "previews");

const PREFIX = "bus-stops-";
const MODELS = ["flag", "shelter", "canopy", "bus"];
const PALETTE = new Set(["pal_slate", "pal_brass", "pal_teal", "pal_glass", "live_bus"]);
const TRI_BUDGET = 800;
const GLB_MAX_BYTES = 400 * 1024;
const GROUND_MIN_Y = -0.001;
const PREVIEW_PX = 512;

const modelFiles = (name) => ({
  glb: join(MODELS_DIR, `${PREFIX}${name}.glb`),
  draco: join(MODELS_DIR, `${PREFIX}${name}_draco.glb`),
  previewA: join(PREVIEWS_DIR, `${PREFIX}${name}-az45el34.png`),
  previewB: join(PREVIEWS_DIR, `${PREFIX}${name}-az215el34.png`),
});

// 12-byte GLB header (magic, version, total length), then the JSON chunk with its
// own 8-byte chunk header (length, type). Bounds are baked into the meshes by
// make.py, so accessor min/max are world bounds and need no node transform.
function readGlbJson(path) {
  const buf = readFileSync(path);
  assert.ok(buf.length > 20, `${path}: too short to be a GLB`);
  assert.equal(buf.toString("utf8", 0, 4), "glTF", `${path}: bad magic`);
  const version = buf.readUInt32LE(4);
  const length = buf.readUInt32LE(8);
  assert.equal(version, 2, `${path}: glTF version 2 expected`);
  assert.equal(length, buf.length, `${path}: header length ${length} != file size ${buf.length}`);
  const jsonLength = buf.readUInt32LE(12);
  const jsonType = buf.toString("utf8", 16, 20);
  assert.equal(jsonType, "JSON", `${path}: first chunk is not JSON`);
  return { json: JSON.parse(buf.toString("utf8", 20, 20 + jsonLength)), buf };
}

function meshTriangles(mesh, accessors) {
  let tris = 0;
  for (const prim of mesh.primitives ?? []) {
    assert.ok(prim.indices !== undefined,
      `primitive without indices in mesh ${mesh.name ?? "?"}`);
    tris += accessors[prim.indices].count / 3;
  }
  return tris;
}

function positionMinY(json) {
  let minY = Infinity;
  for (const mesh of json.meshes ?? []) {
    for (const prim of mesh.primitives ?? []) {
      const pos = json.accessors[prim.attributes.POSITION];
      if (pos.min && pos.min[1] < minY) minY = pos.min[1];
    }
  }
  return minY;
}

function positionMaxY(json) {
  let maxY = -Infinity;
  for (const mesh of json.meshes ?? []) {
    for (const prim of mesh.primitives ?? []) {
      const pos = json.accessors[prim.attributes.POSITION];
      if (pos.max && pos.max[1] > maxY) maxY = pos.max[1];
    }
  }
  return maxY;
}

function pngSize(path) {
  const buf = readFileSync(path);
  const signature = Buffer.from([0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a]);
  assert.ok(buf.subarray(0, 8).equals(signature), `${path}: not a PNG`);
  return { width: buf.readUInt32BE(16), height: buf.readUInt32BE(20), buf };
}

for (const model of MODELS) {
  describe(`${PREFIX}${model}`, () => {
    const files = modelFiles(model);

    test(`files: GLB, Draco copy and both previews exist and are not empty`, () => {
      for (const [kind, path] of Object.entries(files)) {
        assert.ok(existsSync(path), `missing ${kind}: ${path}`);
        assert.ok(statSync(path).size > 0, `empty ${kind}: ${path}`);
      }
    });

    test(`glb: parses the 12-byte header and the JSON chunk`, () => {
      const { json } = readGlbJson(files.glb);
      assert.ok((json.meshes ?? []).length > 0, `${files.glb}: no meshes exported`);
      assert.ok((json.accessors ?? []).length > 0, `${files.glb}: no accessors exported`);
    });

    test(`triangle budget: at most ${TRI_BUDGET} triangles, and never empty`, () => {
      const { json } = readGlbJson(files.glb);
      let tris = 0;
      for (const mesh of json.meshes ?? []) tris += meshTriangles(mesh, json.accessors);
      assert.ok(tris > 0, `${files.glb}: no triangles`);
      assert.ok(Number.isInteger(tris), `${files.glb}: ${tris} triangles is not a whole count`);
      assert.ok(tris <= TRI_BUDGET, `${files.glb}: ${tris} triangles over budget ${TRI_BUDGET}`);
    });

    test(`bounds: min y >= ${GROUND_MIN_Y} (ground at 0, metres, pivot at the base centre)`, () => {
      const { json } = readGlbJson(files.glb);
      const minY = positionMinY(json);
      assert.ok(minY >= GROUND_MIN_Y, `${files.glb}: min y ${minY} below ground`);
      assert.ok(positionMaxY(json) > 0.2, `${files.glb}: max y looks unbuilt`);
    });

    test(`materials: only the palette names appear in the GLB`, () => {
      const { json } = readGlbJson(files.glb);
      const names = (json.materials ?? []).map((m) => m.name);
      assert.ok(names.length > 0, `${files.glb}: no materials exported`);
      for (const name of names) {
        assert.ok(PALETTE.has(name), `${files.glb}: material '${name}' outside the palette`);
      }
    });

    test(`live reading: the model carries a live_bus face a live readout can drive`, () => {
      const { json } = readGlbJson(files.glb);
      const names = (json.materials ?? []).map((m) => m.name);
      assert.ok(names.includes("live_bus"), `${files.glb}: no live_bus material`);
    });

    test(`size: the raw GLB is under ${GLB_MAX_BYTES / 1024} KB`, () => {
      assert.ok(statSync(files.glb).size <= GLB_MAX_BYTES,
        `${files.glb}: ${statSync(files.glb).size} bytes over the cap`);
    });

    test(`previews: two ${PREVIEW_PX} px PNGs from the fixed angles, and they differ`, () => {
      const a = pngSize(files.previewA);
      const b = pngSize(files.previewB);
      for (const shot of [a, b]) {
        assert.equal(shot.width, PREVIEW_PX, `${files.previewA}: width ${shot.width}`);
        assert.equal(shot.height, PREVIEW_PX, `${files.previewA}: height ${shot.height}`);
      }
      assert.ok(!a.buf.equals(b.buf), `${files.previewA}: both angles render the same bytes`);
    });

    test(`draco: the copy carries KHR_draco_mesh_compression on every primitive`, () => {
      const { json } = readGlbJson(files.draco);
      assert.ok((json.extensionsUsed ?? []).includes("KHR_draco_mesh_compression"),
        `${files.draco}: extension not declared as used`);
      const meshes = json.meshes ?? [];
      assert.ok(meshes.length > 0, `${files.draco}: no meshes`);
      for (const mesh of meshes) {
        for (const prim of mesh.primitives ?? []) {
          assert.ok(prim.extensions && prim.extensions.KHR_draco_mesh_compression,
            `${files.draco}: a primitive is not Draco-compressed`);
          const tris = meshTriangles(mesh, json.accessors);
          assert.ok(tris > 0 && tris <= TRI_BUDGET,
            `${files.draco}: ${tris} triangles out of budget`);
        }
      }
    });
  });
}

test(`palette: the family uses every palette material across its four models`, () => {
  const used = new Set();
  for (const model of MODELS) {
    const { json } = readGlbJson(modelFiles(model).glb);
    for (const mat of json.materials ?? []) used.add(mat.name);
  }
  for (const name of PALETTE) {
    assert.ok(used.has(name), `no model uses palette material ${name}`);
  }
});