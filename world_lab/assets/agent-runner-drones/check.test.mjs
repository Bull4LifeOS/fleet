import assert from "node:assert/strict";
import { test } from "node:test";
import { readFileSync } from "node:fs";
import { join } from "node:path";

const ROOT = import.meta.dirname;
const MODELS_DIR = join(ROOT, "models");
const PREVIEWS_DIR = join(ROOT, "previews");

// One family member per entry: name, its poses, and the preview tag per pose.
const MODELS = [
  { name: "runner-drone", poses: ["working", "waiting", "stopped"] },
  { name: "runner-pad", poses: [""] },
];

// World A palette: these are the only material names a model may use.
const PALETTE = new Set([
  "pal_slate",
  "pal_brass",
  "pal_teal",
  "live_state",
]);

const TRI_BUDGET = { "runner-drone": 400, "runner-pad": 240 };
const MAX_BYTES = 400 * 1024;
const PREVIEW_PX = 512;
const MESHOPT_EXT = "EXT_meshopt_compression";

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
  const glb = join(MODELS_DIR, `agent-runner-drones-${model.name}.glb`);
  const meshopt = join(
    MODELS_DIR,
    `agent-runner-drones-${model.name}_meshopt.glb`,
  );
  test(`agent-runner-drones/${model.name}: budget, morph targets, bounds, materials`, () => {
    const { gltf, bin } = readGlb(glb);

    // The meshopt copy exists for every model.
    assert.doesNotThrow(() => readFileSync(meshopt), `${meshopt} must exist`);

    // One mesh per model.
    assert.strictEqual(
      gltf.meshes.length,
      1,
      `${model.name}: expected exactly one mesh, got ${gltf.meshes.length}`,
    );

    // Triangle budget: index accessor counts / 3.
    const triangles = countTriangles(gltf);
    assert.ok(
      triangles <= TRI_BUDGET[model.name],
      `${model.name}: ${triangles} triangles > budget ${TRI_BUDGET[model.name]}`,
    );

    // Raw GLB under 400 KB.
    const size = readFileSync(glb).byteLength;
    assert.ok(size <= MAX_BYTES, `${glb}: ${size} bytes > 400 KB`);

    // Morph targets: runner-drone every primitive has exactly 2 targets and
    // extras.targetNames == [pose_waiting, pose_stopped]; runner-pad none.
    const expectedTargets =
      model.name === "runner-drone"
        ? ["pose_waiting", "pose_stopped"]
        : [];
    for (const mesh of gltf.meshes) {
      for (const prim of mesh.primitives) {
        if (expectedTargets.length === 0) {
          assert.ok(
            !prim.targets || prim.targets.length === 0,
            `${model.name}: runner-pad primitives carry no morph targets`,
          );
        } else {
          assert.strictEqual(
            prim.targets.length,
            expectedTargets.length,
            `${model.name}: expected ${expectedTargets.length} morph targets, got ${
              prim.targets ? prim.targets.length : 0
            }`,
          );
          assert.deepStrictEqual(
            prim.extras && prim.extras.targetNames,
            expectedTargets,
            `${model.name}: extras.targetNames != ${JSON.stringify(expectedTargets)}`,
          );
        }
      }
    }

    // Lowest point of every pose (base POSITION min y plus the target's min y)
    // at or above -0.001 (ground at 0, metres). Basis (working) = target -1.
    let globalMinY = Infinity;
    for (const mesh of gltf.meshes) {
      for (const prim of mesh.primitives) {
        const pos = prim.attributes.POSITION;
        if (pos === undefined) continue;
        let baseMin = accessorMinY(gltf, bin, pos);
        globalMinY = Math.min(globalMinY, baseMin);
        if (prim.targets) {
          for (const target of prim.targets) {
            const tMin = accessorMinY(gltf, bin, target.POSITION);
            const poseMin = baseMin + tMin;
            globalMinY = Math.min(globalMinY, poseMin);
            assert.ok(
              poseMin >= -0.001,
              `${model.name}: pose min y ${poseMin} < -0.001`,
            );
          }
        }
      }
    }
    assert.ok(
      globalMinY >= -0.001,
      `${model.name}: global min y ${globalMinY} < -0.001`,
    );

    // Only the World A palette material names.
    const names = materialNames(gltf);
    for (const n of names) {
      assert.ok(PALETTE.has(n), `${model.name}: unknown material ${n}`);
    }
  });

  test(`agent-runner-drones/${model.name}: meshopt copy carries EXT_meshopt_compression`, () => {
    const { gltf } = readGlb(meshopt);
    let found = false;
    for (const mesh of gltf.meshes) {
      for (const prim of mesh.primitives) {
        const exts = prim.extensions || {};
        if (MESHOPT_EXT in exts) {
          found = true;
        }
      }
    }
    assert.ok(found, `${model.name}_meshopt: no primitive uses ${MESHOPT_EXT}`);
  });

  test(`agent-runner-drones/${model.name}: previews are 512 px PNGs for every pose`, () => {
    for (const pose of model.poses) {
      const tag = pose ? `-${pose}` : "";
      const path = join(
        PREVIEWS_DIR,
        `agent-runner-drones-${model.name}${tag}.png`,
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
  });
}

test("agent-runner-drones: lineup preview is a 512 px PNG", () => {
  const path = join(PREVIEWS_DIR, "agent-runner-drones-lineup.png");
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
});

test("agent-runner-drones: every GLB under 400 KB raw", () => {
  for (const model of MODELS) {
    const glb = join(MODELS_DIR, `agent-runner-drones-${model.name}.glb`);
    const size = readFileSync(glb).byteLength;
    assert.ok(size <= MAX_BYTES, `${glb}: ${size} bytes > 400 KB`);
  }
});
