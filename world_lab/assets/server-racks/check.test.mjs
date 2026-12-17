#!/usr/bin/env node
// check.test.mjs — server-racks family (World A, wave-3 row w3-01) GLB validation.
// stdlib only: parses each .glb's JSON chunk (12-byte glTF header, then 8-byte
// chunk headers: length + type; 0x4E4F534A is 'JSON') and checks the triangle
// budget (index accessor counts / 3, at most 1,500 per model), the world-space
// bounds' min y >= -0.001 (ground at 0, metres, +Y up as glTF wants — node
// transforms are applied so the check reads bounds in glTF space, not local
// accessor space), and the material names (only the palette:
// pal_slate, pal_brass, pal_teal, pal_glass, live_load).
import { strictEqual, ok } from 'node:assert';
import { test } from 'node:test';
import { readdirSync, readFileSync, statSync } from 'node:fs';
import { join } from 'node:path';

const FOLDER = new URL('.', import.meta.url).pathname;
const MODELS = ['server-rack-42u', 'server-rack-24u', 'gpu-cabinet', 'blade-chassis'];
const MAX_TRIANGLES = 1500;
const ALLOWED_MATERIALS = new Set(['pal_slate', 'pal_brass', 'pal_teal', 'pal_glass', 'live_load']);
const GLTF_JSON = 0x4E4F534A; // 'JSON'
const PNG_MAGIC = Buffer.from([0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a]);

function readGlbJson(path) {
  const buf = readFileSync(path);
  ok(buf.length >= 12, `${path}: too small for a glTF header`);
  strictEqual(buf.subarray(0, 4).toString('ascii'), 'glTF', `${path}: bad glTF magic`);
  const length = buf.readUInt32LE(8);
  ok(length <= buf.length, `${path}: glTF length ${length} exceeds file size ${buf.length}`);
  let pos = 12;
  while (pos + 8 <= length) {
    const chunkLen = buf.readUInt32LE(pos);
    const chunkType = buf.readUInt32LE(pos + 4);
    if (chunkType === GLTF_JSON) {
      return JSON.parse(buf.subarray(pos + 8, pos + 8 + chunkLen).toString('utf-8'));
    }
    pos += 8 + chunkLen;
  }
  throw new Error(`${path}: no JSON chunk in glTF`);
}

/** glTF node local transform (T * R * S) as a 4x4, column-major like glTF. */
function nodeTransform(n) {
  const m = new Float64Array([1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1]);
  if (n.matrix) return new Float64Array(n.matrix);
  const t = n.translation || [0, 0, 0];
  const r = n.rotation || [0, 0, 0, 1];
  const s = n.scale || [1, 1, 1];
  // rotation quaternion -> matrix
  const [x, y, z, w] = r;
  const xx = x * x, yy = y * y, zz = z * z;
  const xy = x * y, xz = x * z, xw = x * w;
  const yz = y * z, yw = y * w, zw = z * w;
  const rot = new Float64Array([
    1 - 2 * (yy + zz), 2 * (xy + zw), 2 * (xz - yw), 0,
    2 * (xy - zw), 1 - 2 * (xx + zz), 2 * (yz + xw), 0,
    2 * (xz + yw), 2 * (yz - xw), 1 - 2 * (xx + yy), 0,
    0, 0, 0, 1,
  ]);
  const out = new Float64Array(16);
  for (let i = 0; i < 3; i++) {
    out[i * 4] = rot[i * 4] * s[0];
    out[i * 4 + 1] = rot[i * 4 + 1] * s[1];
    out[i * 4 + 2] = rot[i * 4 + 2] * s[2];
    out[i * 4 + 3] = 0;
  }
  out[12] = t[0]; out[13] = t[1]; out[14] = t[2];
  return out;
}
function mul(a, b) {
  const out = new Float64Array(16);
  for (let i = 0; i < 4; i++) {
    for (let j = 0; j < 4; j++) {
      let v = 0;
      for (let k = 0; k < 4; k++) v += a[i * 4 + k] * b[k * 4 + j];
      out[i * 4 + j] = v;
    }
  }
  return out;
}
function transformPoint(m, p) {
  return [
    m[0] * p[0] + m[4] * p[1] + m[8] * p[2] + m[12],
    m[1] * p[0] + m[5] * p[1] + m[9] * p[2] + m[13],
    m[2] * p[0] + m[6] * p[1] + m[10] * p[2] + m[14],
  ];
}

/** World-space min y of one mesh's position accessor under a node transform. */
function meshWorldMinY(gltf, nodeIdx, world) {
  const node = gltf.nodes[nodeIdx];
  const mesh = node.mesh === undefined ? null : gltf.meshes[node.mesh];
  let lo = Infinity;
  if (mesh) {
    for (const prim of mesh.primitives) {
      const acc = gltf.accessors[prim.attributes.POSITION];
      if (!acc || !Array.isArray(acc.min) || acc.min.length < 3) continue;
      const min = acc.min;
      const max = acc.max || [min[0], min[1], min[2]];
      for (let cx = 0; cx <= 1; cx++) {
        for (let cy = 0; cy <= 1; cy++) {
          for (let cz = 0; cz <= 1; cz++) {
            const p = transformPoint(world, [cx ? max[0] : min[0], cy ? max[1] : min[1], cz ? max[2] : min[2]]);
            if (p[1] < lo) lo = p[1];
          }
        }
      }
    }
  }
  for (const child of node.children || []) {
    const c = meshWorldMinY(gltf, child, mul(world, nodeTransform(gltf.nodes[child])));
    if (c < lo) lo = c;
  }
  return lo;
}

function worldBoundsMinY(gltf) {
  const roots = gltf.scene === undefined ? gltf.nodes || [] : (gltf.scenes || []).find((s) => s.nodes).nodes;
  let lo = Infinity;
  for (const root of roots) {
    const c = meshWorldMinY(gltf, root, nodeTransform(gltf.nodes[root]));
    if (c < lo) lo = c;
  }
  return lo;
}

function triangleCount(gltf) {
  let tris = 0;
  for (const mesh of gltf.meshes || []) {
    for (const prim of mesh.primitives || []) {
      if (prim.indices === undefined) continue;
      const acc = gltf.accessors[prim.indices];
      ok(Number.isInteger(acc.count), 'index accessor count');
      strictEqual(acc.count % 3, 0, 'index accessor count divisible by 3');
      tris += acc.count / 3;
    }
  }
  return tris;
}

function materialNames(gltf) {
  return (gltf.materials || []).map((m) => m.name);
}

for (const file of readdirSync(FOLDER).filter((f) => f.endsWith('.glb')).sort()) {
  test(`glb: ${file}`, () => {
    const gltf = readGlbJson(join(FOLDER, file));
    const tris = triangleCount(gltf);
    const my = worldBoundsMinY(gltf);
    const names = materialNames(gltf);
    ok(tris <= MAX_TRIANGLES, `${file}: ${tris} triangles over budget ${MAX_TRIANGLES}`);
    ok(my >= -0.001, `${file}: world min y ${my.toFixed(3)} is below ground (0)`);
    ok(names.length > 0, `${file}: declares no materials`);
    for (const name of names) {
      ok(ALLOWED_MATERIALS.has(name), `${file}: material ${name} is not in the palette`);
    }
    console.log(`${file}: ${tris} triangles, world min y ${my.toFixed(3)}, materials: ${names.join(', ')}`);
  });
}

test('server-racks: every model has a raw GLB, a Draco copy and two 512 px previews', () => {
  for (const model of MODELS) {
    ok(statSync(join(FOLDER, `${model}.glb`)).isFile(), `${model}.glb missing`);
    ok(statSync(join(FOLDER, `${model}_draco.glb`)).isFile(), `${model}_draco.glb missing`);
    for (const angle of ['front', 'rear']) {
      const p = join(FOLDER, 'previews', `${model}_${angle}.png`);
      ok(statSync(p).isFile(), `${p} missing`);
      const buf = readFileSync(p);
      ok(buf.subarray(0, 8).equals(PNG_MAGIC), `${p}: not a PNG`);
      strictEqual(buf.readUInt32BE(16), 512, `${p}: width is not 512`);
      strictEqual(buf.readUInt32BE(20), 512, `${p}: height is not 512`);
    }
  }
});
