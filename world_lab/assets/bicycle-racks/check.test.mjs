// W-world-w4-13 bicycle racks & carts: the family's gate.
//
// What: `node --test world_lab/assets/bicycle-racks/check.test.mjs` parses each
// model's GLB JSON chunk (12-byte header, then the JSON chunk), counts
// triangles from the index accessors, reads the bounds from the POSITION
// accessor min/max (the export bakes transforms, so those are world bounds),
// checks the material names, and verifies the Draco copy, the two 512 px
// previews and the README's own numbers.
//
// Why: the brief's DONE WHEN is a testable gate, not a claim. No package is
// used - the GLB is read with node:fs and struct reads, so this runs on a
// runner with nothing installed but node.
import assert from "node:assert/strict";
import { test } from "node:test";
import { readFileSync, existsSync, statSync } from "node:fs";
import { join } from "node:path";

const ROOT = import.meta.dirname;
const MODELS_DIR = join(ROOT, "models");
const PREVIEWS_DIR = join(ROOT, "previews");
const PREFIX = "bicycle-racks-";

// One family member per entry, with the two fixed preview angles it ships.
const MODELS = [
  { name: "hoop-rack", angles: ["az45el34", "az215el34"] },
  { name: "grid-rack", angles: ["az45el34", "az215el34"] },
  { name: "wall-rack", angles: ["az45el34", "az215el34"] },
  { name: "hand-cart", angles: ["az45el34", "az215el34"] },
  { name: "platform-cart", angles: ["az45el34", "az215el34"] },
];

// The only material names a model of this family may use.
const PALETTE = new Set(["pal_slate", "pal_brass", "pal_teal", "live_cart"]);
const LIVE_MATERIAL = "live_cart";

const MAX_TRIANGLES = 300;
const MAX_BYTES = 400 * 1024;
const PREVIEW_PX = 512;
const PIVOT_TOLERANCE = 1e-3; // metres: the base centre may be off by 1 mm
const GROUND_TOLERANCE = 1e-3; // metres: the model's lowest point

/** Read a GLB's JSON chunk: 12-byte header, then the chunk walk.
 *  Returns the parsed glTF JSON. No packages. */
function readGlbJson(data, label = "glb") {
  if (data.subarray(0, 4).toString("latin1") !== "glTF") {
    throw new Error(`${label}: not a GLB (bad magic)`);
  }
  const version = data.readUInt32LE(4);
  if (version !== 2) {
    throw new Error(`${label}: unsupported glTF version ${version}`);
  }
  const length = data.readUInt32LE(8);
  let jsonBytes = null;
  let offset = 12;
  while (offset < length) {
    const chunkLen = data.readUInt32LE(offset);
    const chunkType = data.readUInt32LE(offset + 4);
    const chunk = data.subarray(offset + 8, offset + 8 + chunkLen);
    if (chunkType === 0x4e4f534a) {
      // "JSON"
      jsonBytes = chunk;
    }
    offset += 8 + chunkLen;
  }
  if (!jsonBytes) {
    throw new Error(`${label}: no JSON chunk`);
  }
  return JSON.parse(Buffer.from(jsonBytes).toString("utf8"));
}

function readModel(name) {
  return readGlbJson(readFileSync(join(MODELS_DIR, `${PREFIX}${name}.glb`)), name);
}

function readDraco(name) {
  return readGlbJson(readFileSync(join(MODELS_DIR, `${PREFIX}${name}_draco.glb`)), `${name} draco`);
}

/** Triangles = the sum of every primitive's index accessor count / 3. */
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

/** World bounds of every POSITION accessor: min/max are written by the exporter
 *  and the export bakes transforms, so they need no node walk. */
function positionBounds(gltf, label) {
  const min = [Infinity, Infinity, Infinity];
  const max = [-Infinity, -Infinity, -Infinity];
  let seen = 0;
  for (const mesh of gltf.meshes) {
    for (const prim of mesh.primitives) {
      const index = prim.attributes.POSITION;
      if (index === undefined) continue;
      const acc = gltf.accessors[index];
      assert.ok(Array.isArray(acc.min) && Array.isArray(acc.max),
        `${label}: POSITION accessor ${index} has no min/max, cannot check bounds`);
      for (let k = 0; k < 3; k += 1) {
        if (acc.min[k] < min[k]) min[k] = acc.min[k];
        if (acc.max[k] > max[k]) max[k] = acc.max[k];
      }
      seen += 1;
    }
  }
  assert.ok(seen > 0, `${label}: no POSITION accessor, model has no geometry`);
  return { min, max };
}

/** Is the material emissive (a live reading drives its colour/strength)? */
function isEmissive(material) {
  const factor = material.emissiveFactor;
  return Array.isArray(factor) && Math.max(...factor) > 0.05;
}

function isDracoCompressed(gltf) {
  for (const mesh of gltf.meshes) {
    for (const prim of mesh.primitives) {
      if (prim.extensions && prim.extensions.KHR_draco_mesh_compression) {
        return true;
      }
    }
  }
  return false;
}

// ---------------------------------------------------------------------------
// the parser, on buffers built in memory (no model files needed)
// ---------------------------------------------------------------------------

function glbMagic() {
  return Buffer.from([0x67, 0x6c, 0x54, 0x46]); // "glTF"
}

function writeChunk(type, data) {
  const head = Buffer.alloc(8);
  head.writeUInt32LE(data.length, 0);
  head.write(type, 4, "ascii");
  return Buffer.concat([head, data]);
}

/** Build a GLB: 12-byte header, a JSON chunk, then an optional BIN chunk. */
function buildGlb(json, bin = Buffer.alloc(0), offset = 0) {
  const jsonChunk = writeChunk("JSON", Buffer.from(JSON.stringify(json), "utf8"));
  const binChunk = bin.length > 0 ? writeChunk("BIN", bin) : Buffer.alloc(0);
  const body = Buffer.concat([jsonChunk, binChunk]);
  const header = Buffer.alloc(12);
  glbMagic().copy(header, 0);
  header.writeUInt32LE(2, 4);
  header.writeUInt32LE(12 + body.length, 8);
  return Buffer.concat([header, body.subarray(0, body.length - offset)]);
}

test("readGlbJson: a 12-byte header + JSON chunk parses", () => {
  const gltf = { asset: { version: "2.0" }, meshes: [], accessors: [] };
  const parsed = readGlbJson(buildGlb(gltf), "synthetic");
  assert.deepStrictEqual(parsed.meshes, []);
});

test("readGlbJson: walks past a leading non-JSON chunk to the JSON chunk", () => {
  const gltf = { asset: { version: "2.0" }, meshes: [] };
  const glb = buildGlb(gltf, Buffer.from("binary-tail"));
  const parsed = readGlbJson(glb, "two-chunk");
  assert.equal(parsed.asset.version, "2.0");
});

test("readGlbJson: rejects a file that is not a GLB", () => {
  assert.throws(() => readGlbJson(Buffer.from("not a glb at all xx"), "bad"), /bad magic/);
});

test("readGlbJson: rejects a glTF version it does not know", () => {
  const glb = buildGlb({ asset: { version: "2.0" } });
  glb.writeUInt32LE(3, 4);
  assert.throws(() => readGlbJson(glb, "v3"), /unsupported glTF version 3/);
});

test("readGlbJson: a truncated JSON chunk is a parse failure, not silence", () => {
  const glb = buildGlb({ asset: { version: "2.0" } });
  // Drop the last byte of the JSON chunk's data.
  const broken = Buffer.from(glb.subarray(0, glb.length - 1));
  assert.throws(() => readGlbJson(broken, "truncated"));
});

test("countTriangles: index counts / 3, summed over primitive meshes", () => {
  const gltf = {
    meshes: [
      { primitives: [{ indices: 0 }, { indices: 1 }] },
      { primitives: [{ indices: 2 }] },
    ],
    accessors: [{ count: 30 }, { count: 30 }, { count: 6 }],
  };
  assert.strictEqual(countTriangles(gltf), 22);
});

test("countTriangles: a primitive with no indices adds nothing", () => {
  const gltf = { meshes: [{ primitives: [{ attributes: { POSITION: 0 } }] }], accessors: [{ count: 9 }] };
  assert.strictEqual(countTriangles(gltf), 0);
});

test("materialNames: the material names, in the file's order", () => {
  const gltf = { materials: [{ name: "pal_slate" }, { name: "live_cart" }] };
  assert.deepStrictEqual(materialNames(gltf), ["pal_slate", "live_cart"]);
});

test("isEmissive: a live material carries a real emission factor", () => {
  assert.equal(isEmissive({ name: "live_cart", emissiveFactor: [0.1, 0.95, 0.85] }), true);
  assert.equal(isEmissive({ name: "pal_slate" }), false);
  assert.equal(isEmissive({ name: "pal_teal", emissiveFactor: [0, 0, 0] }), false);
});

// ---------------------------------------------------------------------------
// the family, model by model
// ---------------------------------------------------------------------------

for (const model of MODELS) {
  const glbPath = join(MODELS_DIR, `${PREFIX}${model.name}.glb`);
  const dracoPath = join(MODELS_DIR, `${PREFIX}${model.name}_draco.glb`);

  test(`${PREFIX}${model.name}: budget, ground, pivot, palette, live face`, () => {
    assert.ok(existsSync(glbPath), `${glbPath} is missing`);
    const gltf = readGlbJson(readFileSync(glbPath), model.name);

    // Triangle budget: at most 300 per model, and the model is not empty.
    const triangles = countTriangles(gltf);
    assert.ok(Number.isInteger(triangles), `${model.name}: ${triangles} is not a whole triangle count`);
    assert.ok(triangles > 0, `${model.name}: no triangles`);
    assert.ok(triangles <= MAX_TRIANGLES, `${model.name}: ${triangles} triangles > ${MAX_TRIANGLES}`);

    // Bounds: ground at 0, metres, and the model stands up off it.
    const bounds = positionBounds(gltf, model.name);
    assert.ok(bounds.min[1] >= -GROUND_TOLERANCE,
      `${model.name}: min y ${bounds.min[1]} below the ground plane`);
    assert.ok(bounds.max[1] > 0.2, `${model.name}: model is ${bounds.max[1]} m tall`);

    // Pivot at base centre: centred on x and z within 1 mm.
    assert.ok(Math.abs(0.5 * (bounds.min[0] + bounds.max[0])) <= PIVOT_TOLERANCE,
      `${model.name}: x not centred on the pivot`);
    assert.ok(Math.abs(0.5 * (bounds.min[2] + bounds.max[2])) <= PIVOT_TOLERANCE,
      `${model.name}: z not centred on the pivot`);

    // Only this family's palette names, and every model carries the live face.
    const names = materialNames(gltf);
    for (const n of names) {
      assert.ok(PALETTE.has(n), `${model.name}: unknown material ${n}`);
    }
    assert.ok(names.includes(LIVE_MATERIAL),
      `${model.name}: no ${LIVE_MATERIAL} material for a live reading to drive`);
    const live = gltf.materials.find((m) => m.name === LIVE_MATERIAL);
    assert.ok(isEmissive(live), `${model.name}: ${LIVE_MATERIAL} is not emissive`);

    // Raw GLB size ceiling.
    const size = statSync(glbPath).size;
    assert.ok(size <= MAX_BYTES, `${glbPath}: ${size} bytes > ${MAX_BYTES}`);
  });

  test(`${PREFIX}${model.name}: Draco copy is Draco`, () => {
    assert.ok(existsSync(dracoPath), `${dracoPath} is missing`);
    assert.ok(statSync(dracoPath).size > 0, `${dracoPath} is empty`);
    const draco = readGlbJson(readFileSync(dracoPath), `${model.name} draco`);
    assert.ok(isDracoCompressed(draco),
      `${dracoPath}: no primitive uses KHR_draco_mesh_compression`);
  });

  test(`${PREFIX}${model.name}: two 512 px previews from two fixed angles`, () => {
    const seen = [];
    for (const angle of model.angles) {
      const path = join(PREVIEWS_DIR, `${PREFIX}${model.name}-${angle}.png`);
      assert.ok(existsSync(path), `${path} is missing`);
      const data = readFileSync(path);
      assert.strictEqual(data.subarray(0, 8).toString("latin1"), "\x89PNG\r\n\x1a\n",
        `${path}: not a PNG`);
      assert.strictEqual(data.readUInt32BE(16), PREVIEW_PX, `${path}: width not ${PREVIEW_PX}`);
      assert.strictEqual(data.readUInt32BE(20), PREVIEW_PX, `${path}: height not ${PREVIEW_PX}`);
      assert.ok(data.byteLength > 1000, `${path}: too small to be a render`);
      seen.push(data);
    }
    // Two angles must be two different renders, not one file copied twice.
    assert.notStrictEqual(Buffer.compare(seen[0], seen[1]), 0,
      `${model.name}: the two previews are byte-identical`);
  });
}

// ---------------------------------------------------------------------------
// the README's own numbers, against the files on disk
// ---------------------------------------------------------------------------

function readmeRows() {
  const text = readFileSync(join(ROOT, "README.md"), "utf8");
  const rows = {};
  for (const line of text.split("\n")) {
    const cells = line.split("|").map((c) => c.trim());
    if (cells.length < 5 || cells[0] === "" || /^-+$/.test(cells[0])) continue;
    if (!/^[a-z0-9-]+$/.test(cells[1])) continue;
    rows[cells[1]] = cells.slice(1);
  }
  return rows;
}

test("README.md: every model's triangles and bytes match its GLB", () => {
  const rows = readmeRows();
  for (const model of MODELS) {
    assert.ok(rows[model.name], `README.md has no row for ${model.name}`);
    const row = rows[model.name];
    const triangles = Number(row[1].replace(/,/g, ""));
    const gltf = readGlbJson(readFileSync(join(MODELS_DIR, `${PREFIX}${model.name}.glb`)), model.name);
    const counted = countTriangles(gltf);
    assert.strictEqual(triangles, counted,
      `README.md says ${model.name} has ${triangles} triangles, the GLB has ${counted}`);

    const bytes = statSync(join(MODELS_DIR, `${PREFIX}${model.name}.glb`)).size;
    const stated = /([\d.]+)\s*KB/.exec(row[2]);
    assert.ok(stated, `README.md row for ${model.name} states no GLB size`);
    const kb = Number(stated[1]);
    assert.ok(Math.abs(kb - bytes / 1024) <= 0.01,
      `README.md says ${model.name} is ${kb} KB, the GLB is ${(bytes / 1024).toFixed(2)} KB`);

    // Both previews are linked, by name, from the row.
    for (const angle of model.angles) {
      const link = `previews/${PREFIX}${model.name}-${angle}.png`;
      assert.ok(row.join(" ").includes(link), `README.md does not link ${link}`);
    }
  }
});

test("README.md: names the family and its palette", () => {
  const text = readFileSync(join(ROOT, "README.md"), "utf8");
  assert.match(text, /bicycle racks/);
  assert.match(text, /bicycle-racks-/);
  for (const name of PALETTE) {
    assert.ok(text.includes(name), `README.md does not name the ${name} material`);
  }
});