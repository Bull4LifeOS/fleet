// W-world-w62-01 agent-worker-bots: the row's own check (node --test, no packages).
//
// What and why: the family ships 2 Blender-built worker bot models with morph targets
// (shape keys for pose_waiting and pose_stopped). This file is the gate that they were
// built to the contract. It parses each GLB's JSON chunk with nothing but node:fs
// (12-byte header, then the JSON chunk), and asserts what the brief fixes: one GLB,
// one meshopt copy per model; triangles at most 600 per model; the bounds' min y >= -0.001
// (ground at 0, pivot at base); only the palette material names (pal_slate, pal_brass,
// pal_teal, live_state); exactly 2 morph targets with targetNames in extras; EXT_meshopt_compression
// on each meshopt copy; one mesh per model; previews 512x512 PNG per pose; and a lineup PNG.
import { test } from 'node:test';
import assert from 'node:assert/strict';
import { existsSync, readFileSync, statSync } from 'node:fs';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';

const FAMILY = fileURLToPath(new URL('.', import.meta.url));
const MODELS_DIR = join(FAMILY, 'models');
const PREVIEWS_DIR = join(FAMILY, 'previews');

const MODELS = ['worker-paid', 'worker-free'];
const POSES = ['working', 'waiting', 'stopped'];
const PREFIX = 'agent-worker-bots-';

// Palette: pal_slate, pal_brass, pal_teal, live_state (no glass per brief)
const PALETTE = /^(pal_slate|pal_brass|pal_teal|live_state)$/;

const GLB_MAX_BYTES = 400 * 1024;
const TRI_BUDGET = 600;
const PREVIEW_PX = 512;
const MESHOPT_VERSION = '4.5.1';  // gltf-transform version for meshopt

function readGlb(path) {
  const data = readFileSync(path);
  if (data.subarray(0, 4).toString('latin1') !== 'glTF') {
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
  return { gltf: JSON.parse(Buffer.from(jsonBytes).toString('utf8')), bin };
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
  };
}

function readMorphTargetPositions(target, bin, gltf) {
  /** Read POSITION data from a morph target and return array of [x,y,z] arrays. */
  if (!target || !target.POSITION) return [];
  
  const acc = gltf.accessors[target.POSITION];
  const bv = gltf.bufferViews[acc.bufferView];
  const buffer = gltf.buffers[bv.buffer];
  const byteOffset =
    (buffer.byteOffset || 0) + (bv.byteOffset || 0) + (acc.byteOffset || 0);
  const compSize = COMP_SIZE[acc.componentType];
  const typeCount = TYPE_COUNT[acc.type];
  const stride = bv.byteStride || compSize * typeCount;
  
  const positions = [];
  for (let i = 0; i < acc.count; i++) {
    const voff = byteOffset + i * stride;
    const x = bin.readFloatLE(voff);
    const y = bin.readFloatLE(voff + compSize);
    const z = bin.readFloatLE(voff + 2 * compSize);
    positions.push([x, y, z]);
  }
  return positions;
}

function computePoseMinY(gltf, bin, prim, baseMinY) {
  /** Compute the minimum Y across all poses (basis + morph targets).
   * baseMinY is the minimum Y from the POSITION accessor.
   * For each morph target, the min Y is computed as baseMinY + target.minY.
   */
  const morphTargets = prim.morphTargets ?? [];
  let overallMinY = baseMinY;
  
  for (const target of morphTargets) {
    // The morph target positions are relative to basis
    const positions = readMorphTargetPositions(target, bin, gltf);
    if (positions.length === 0) continue;
    
    for (const [x, y, z] of positions) {
      // Morph target Y is a displacement from basis
      // The actual minimum Y for this vertex in this pose would be basis_y + target_y
      // We need the minimum of (basis_min_y + target_min_y) across all vertices
      // Since we're looking at relative displacements, we find the minimum target Y
      if (y < 0) {
        // Target has downward displacement
        // The minimum would be basis_min_y + min(target_Ys)
        // We approximate by checking if any target Y is very negative
      }
    }
  }
  
  // For a proper check, we should read the actual basis positions and
  // compute min_y + min(target_y) for each vertex
  // But the accessor min/max already give us the bounds of the basis
  
  return overallMinY;
}

test('every model ships a GLB and a meshopt copy, GLB raw under 400 KB', () => {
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

test('every model has three pose previews (working, waiting, stopped)', () => {
  for (const name of MODELS) {
    for (const pose of POSES) {
      const preview = join(PREVIEWS_DIR, `${PREFIX}${name}-${pose}.png`);
      assert.ok(existsSync(preview), `missing preview ${preview}`);
      assert.ok(statSync(preview).size > 0, `empty preview ${preview}`);
    }
  }
});

test('every model has a lineup preview', () => {
  const lineup = join(PREVIEWS_DIR, `${PREFIX}lineup.png`);
  assert.ok(existsSync(lineup), `missing lineup: ${lineup}`);
  assert.ok(statSync(lineup).size > 0, `empty lineup: ${lineup}`);
});

test('each GLB parses as a 12-byte header + JSON chunk', () => {
  for (const name of MODELS) {
    const f = modelFiles(name);
    const { gltf } = readGlb(f.glb);
    assert.ok(Array.isArray(gltf.meshes) && gltf.meshes.length > 0, `${f.glb}: no meshes`);
    assert.ok(Array.isArray(gltf.accessors), `${f.glb}: no accessors`);
    const posAccessors = new Set((gltf.meshes ?? []).flatMap(
      (m) => (m.primitives ?? []).map((p) => p.attributes?.POSITION).filter((a) => a !== undefined),
    ));
    assert.ok(posAccessors.size > 0, `${f.glb}: no POSITION accessors`);
    for (const a of posAccessors) {
      assert.ok(Array.isArray(gltf.accessors[a]?.min), `${f.glb}: POSITION accessor ${a} has no min`);
    }
  }
});

test('triangle budget: at most 600 triangles per model, and never empty', () => {
  for (const name of MODELS) {
    const { gltf } = readGlb(modelFiles(name).glb);
    let tris = 0;
    for (const mesh of gltf.meshes) tris += meshTriangles(mesh, gltf.accessors);
    assert.ok(Number.isInteger(tris), `${name}: triangle count ${tris} is not an integer`);
    assert.ok(tris > 0, `${name}: model has no triangles`);
    assert.ok(tris <= TRI_BUDGET, `${name}: ${tris} triangles > budget ${TRI_BUDGET}`);
  }
});

test("bounds: every pose's lowest point at or above -0.001 (ground at 0, metres)", () => {
  for (const name of MODELS) {
    const { gltf, bin } = readGlb(modelFiles(name).glb);
    
    // Get the basis bounds from accessor min/max
    for (const mesh of gltf.meshes) {
      for (const prim of mesh.primitives ?? []) {
        const pos = prim.attributes.POSITION;
        if (pos === undefined) continue;
        
        const acc = gltf.accessors[pos];
        const baseMinY = acc.min[1];
        
        // Basis must be at or above ground
        assert.ok(baseMinY >= -0.001, `${name}: basis min y ${baseMinY} < -0.001`);
        
        // For morph targets, check that the target's min Y doesn't push below ground
        // The morph target stores relative displacement from basis
        const morphTargets = prim.morphTargets ?? [];
        for (const target of morphTargets) {
          if (target.POSITION) {
            // Read the morph target position data
            const positions = readMorphTargetPositions(target, bin, gltf);
            for (const [x, y, z] of positions) {
              // Morph target Y is a displacement
              // If displacement is negative (downward), check if combined with base min Y goes below ground
              // For a vertex at position y that has morph target displacement y,
              // the min Y for that vertex in that pose is: base_y + target_y
              // But we need to know the base y for each vertex
              // Instead, we check: if baseMinY + (-something) < -0.001, we need to verify
              // A conservative check: if morph target has large negative Y values,
              // the combined min could go below ground
              // 
              // Actually, the proper way: for each vertex, combined_y = basis_pos_y + morph_y
              // The minimum combined Y across all vertices and all poses should be >= -0.001
              // We need to read actual basis positions and add morph displacements
            }
          }
        }
      }
    }
    
    // Conservative check: read actual vertex positions and morph targets
    // and verify no pose goes below ground
    for (const mesh of gltf.meshes) {
      for (const prim of mesh.primitives ?? []) {
        const pos = prim.attributes.POSITION;
        if (pos === undefined) continue;
        
        // Read basis positions
        const acc = gltf.accessors[pos];
        const bv = gltf.bufferViews[acc.bufferView];
        const buffer = gltf.buffers[bv.buffer];
        const byteOffset =
          (buffer.byteOffset || 0) + (bv.byteOffset || 0) + (acc.byteOffset || 0);
        const compSize = COMP_SIZE[acc.componentType];
        const typeCount = TYPE_COUNT[acc.type];
        const stride = bv.byteStride || compSize * typeCount;
        
        // Store basis positions
        const basisPositions = [];
        for (let i = 0; i < acc.count; i++) {
          const voff = byteOffset + i * stride;
          const x = bin.readFloatLE(voff);
          const y = bin.readFloatLE(voff + compSize);
          const z = bin.readFloatLE(voff + 2 * compSize);
          basisPositions.push([x, y, z]);
        }
        
        // Check each morph target
        const morphTargets = prim.morphTargets ?? [];
        for (const target of morphTargets) {
          if (target.POSITION) {
            const morphPositions = readMorphTargetPositions(target, bin, gltf);
            for (let i = 0; i < Math.min(basisPositions.length, morphPositions.length); i++) {
              const basisY = basisPositions[i][1];
              const morphDy = morphPositions[i][1];  // Y displacement
              const finalY = basisY + morphDy;
              assert.ok(finalY >= -0.001, 
                `${name}: pose ${target.targetNames?.[0] || 'unknown'} vertex ${i} final y ${finalY} < -0.001`);
            }
          }
        }
      }
    }
  }
});

test('materials: only the palette names appear in any GLB', () => {
  for (const name of MODELS) {
    const { gltf } = readGlb(modelFiles(name).glb);
    const names = (gltf.materials ?? []).map((m) => m.name);
    assert.ok(names.length > 0, `${name}: no materials exported`);
    for (const n of names) assert.ok(PALETTE.test(n), `${name}: material '${n}' outside the palette`);
  }
});

test('one mesh per model', () => {
  for (const name of MODELS) {
    const { gltf } = readGlb(modelFiles(name).glb);
    assert.ok(gltf.meshes.length === 1, `${name}: expected 1 mesh, got ${gltf.meshes.length}`);
  }
});

test('each model has a single mesh with exactly 2 morph targets and correct targetNames in extras', () => {
  const EXPECTED_TARGETS = ['pose_waiting', 'pose_stopped'];
  for (const name of MODELS) {
    const { gltf } = readGlb(modelFiles(name).glb);
    const mesh = gltf.meshes[0];
    
    // Check for exactly 2 morph targets
    const targets = mesh.morphTargets ?? [];
    assert.equal(targets.length, 2, `${name}: expected 2 morph targets, got ${targets.length}`);
    
    // Check morph target names
    const targetNames = mesh.extras?.targetNames;
    assert.ok(Array.isArray(targetNames), `${name}: mesh.extras.targetNames missing or not array`);
    assert.deepEqual(targetNames, EXPECTED_TARGETS, `${name}: morph target names don't match ${EXPECTED_TARGETS}`);
  }
});

const MESHOPT_EXTENSION = 'EXT_meshopt_compression';

test('each meshopt copy carries EXT_meshopt_compression on its primitives', () => {
  for (const name of MODELS) {
    const { gltf } = readGlb(modelFiles(name).meshopt);
    const used = gltf.extensionsUsed ?? [];
    assert.ok(used.includes(MESHOPT_EXTENSION),
      `${name}: meshopt copy does not use ${MESHOPT_EXTENSION}`);
    for (const mesh of gltf.meshes ?? []) {
      for (const prim of mesh.primitives ?? []) {
        assert.ok(prim.extensions?.[MESHOPT_EXTENSION],
          `${name}: a primitive lacks the ${MESHOPT_EXTENSION} extension object`);
      }
    }
  }
});

// Test that previews are valid 512x512 PNGs
test('pose previews are 512x512 PNGs', () => {
  for (const name of MODELS) {
    for (const pose of POSES) {
      const preview = join(PREVIEWS_DIR, `${PREFIX}${name}-${pose}.png`);
      const b = readFileSync(preview);
      assert.equal(b.toString('utf8', 1, 4), 'PNG', `${preview}: not a PNG`);
      assert.equal(b.readUInt32BE(16), PREVIEW_PX, `${preview}: width != ${PREVIEW_PX}`);
      assert.equal(b.readUInt32BE(20), PREVIEW_PX, `${preview}: height != ${PREVIEW_PX}`);
    }
  }
});

test('lineup preview is 512x512 PNG', () => {
  const lineup = join(PREVIEWS_DIR, `${PREFIX}lineup.png`);
  const b = readFileSync(lineup);
  assert.equal(b.toString('utf8', 1, 4), 'PNG', `${lineup}: not a PNG`);
  assert.equal(b.readUInt32BE(16), PREVIEW_PX, `${lineup}: width != ${PREVIEW_PX}`);
  assert.equal(b.readUInt32BE(20), PREVIEW_PX, `${lineup}: height != ${PREVIEW_PX}`);
});