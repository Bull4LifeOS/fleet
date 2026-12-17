import assert from "node:assert/strict";
import { test } from "node:test";
import { readFileSync } from "node:fs";
import { join } from "node:path";

const ROOT = import.meta.dirname;
const MODELS_DIR = join(ROOT, "models");
const PREVIEWS_DIR = join(ROOT, "previews");

// One family member per entry: name, its two fixed preview angles.
const MODELS = [
  { name: "scout-drone", angles: ["high", "side"] },
  { name: "cargo-cart", angles: ["high", "side"] },
  { name: "shuttle-pod", angles: ["high", "side"] },
  { name: "service-cart", angles: ["high", "side"] },
  { name: "hauler-drone", angles: ["high", "side"] },
];

// World A palette: these are the only material names a model may use.
const PALETTE = new Set([
  "pal_slate",
  "pal_brass",
  "pal_teal",
  "pal_glass",
  "live_status",
]);

const MAX_TRIANGLES = 400;
const MAX_BYTES = 400 * 1024;
const PREVIEW_PX = 512;

/** Read a GLB file: 12-byte header, then 8-byte chunk headers + chunk data.
 *  Returns { gltf, bin }. No packages. */
function readGlb(path) {
  const data = readFileSync(path);
  if (data.subarray(0, 4).toString("latin1") !== "glTF") {
    throw new Error(`${path}: not a GLB (bad magic)`);
  }
  const version = data.readUInt32LE(4);
  if (version !== 2) {
    throw new Error(`${path}: unsupported glTF version ${version}`);
  }
  const length = data.readUInt32LE(8);
  let jsonBytes = null;
  let bin = null;
  let offset = 12;
  while (offset < length) {
    const chunkLen = data.readUInt32LE(offset);
    const chunkType = data.readUInt32LE(offset + 4);
    const chunk = data.subarray(offset + 8, offset + 8 + chunkLen);
    if (chunkType === 0x4e4f534a) {
      // "JSON"
      jsonBytes = chunk;
    } else if (chunkType === 0x004e4942) {
      // "BIN"
      bin = chunk;
    }
    offset += 8 + chunkLen;
  }
  if (!jsonBytes) {
    throw new Error(`${path}: no JSON chunk`);
  }
  return { gltf: JSON.parse(Buffer.from(jsonBytes).toString("utf8")), bin };
}

const COMP_SIZE = { 5120: 1, 5121: 1, 5122: 2, 5123: 2, 5125: 4, 5126: 4 };
const TYPE_COUNT = { SCALAR: 1, VEC2: 2, VEC3: 3, VEC4: 4 };

/** Min y of a POSITION accessor, read straight from the BIN chunk. */
function accessorMinY(gltf, bin, accessorIndex) {
  const acc = gltf.accessors[accessorIndex];
  const bv = gltf.bufferViews[acc.bufferView];
  const buffer = gltf.buffers[bv.buffer];
  const byteOffset =
    (buffer.byteOffset || 0) + (bv.byteOffset || 0) + (acc.byteOffset || 0);
  const compSize = COMP_SIZE[acc.componentType];
  const typeCount = TYPE_COUNT[acc.type];
  const stride = bv.byteStride || compSize * typeCount;
  let minY = Infinity;
  for (let i = 0; i < acc.count; i++) {
    const voff = byteOffset + i * stride + compSize; // Y component
    const y = bin.readFloatLE(voff);
    if (y < minY) minY = y;
  }
  return minY;
}

function countTriangles(gltf) {
  let triangles = 0;
  for (const mesh of gltf.meshes) {
    for (const prim of mesh.primitives) {
      if (prim.indices === undefined) continue;
      triangles += gltf.accessors[prim.indices].count / 3;
    }
  }
  return triangles;
}

function materialNames(gltf) {
  return (gltf.materials || []).map((m) => m.name);
}

for (const model of MODELS) {
  const glb = join(MODELS_DIR, `drones-carts-${model.name}.glb`);
  const draco = join(MODELS_DIR, `drones-carts-${model.name}_draco.glb`);
  test(`drones-carts/${model.name}: budget, bounds and materials`, () => {
    const { gltf, bin } = readGlb(glb);

    // Draco copy exists for every model.
    assert.doesNotThrow(() => readFileSync(draco), `${draco} must exist`);

    // Triangle budget: index accessor counts / 3, at most 400.
    const triangles = countTriangles(gltf);
    assert.ok(
      triangles <= MAX_TRIANGLES,
      `${model.name}: ${triangles} triangles > 400`,
    );

    // Bounds: every POSITION accessor's min y >= -0.001 (ground at 0, metres).
    let minY = Infinity;
    for (const mesh of gltf.meshes) {
      for (const prim of mesh.primitives) {
        const pos = prim.attributes.POSITION;
        if (pos === undefined) continue;
        const y = accessorMinY(gltf, bin, pos);
        if (y < minY) minY = y;
      }
    }
    assert.ok(minY >= -0.001, `${model.name}: min y ${minY} < -0.001`);

    // Only the World A palette material names.
    const names = materialNames(gltf);
    for (const n of names) {
      assert.ok(PALETTE.has(n), `${model.name}: unknown material ${n}`);
    }
  });
}

test("drones-carts: previews are 512 px PNGs from two fixed angles", () => {
  for (const model of MODELS) {
    for (const angle of model.angles) {
      const path = join(
        PREVIEWS_DIR,
        `drones-carts-${model.name}-${angle}.png`,
      );
      const head = readFileSync(path).subarray(0, 8);
      assert.deepStrictEqual(
        head.toString("latin1"),
        "\x89PNG\r\n\x1a\n",
        `${path}: not a PNG`,
      );
      const width = readFileSync(path).readUInt32BE(16);
      const height = readFileSync(path).readUInt32BE(20);
      assert.strictEqual(width, PREVIEW_PX, `${path}: width not 512`);
      assert.strictEqual(height, PREVIEW_PX, `${path}: height not 512`);
    }
  }
});

test("drones-carts: every GLB under 400 KB raw", () => {
  for (const model of MODELS) {
    const glb = join(MODELS_DIR, `drones-carts-${model.name}.glb`);
    const size = readFileSync(glb).byteLength;
    assert.ok(size <= MAX_BYTES, `${glb}: ${size} bytes > 400 KB`);
  }
});
