// Node test for the trash-bins model family. Parses every GLB's JSON chunk
// with no package (12-byte glTF header, then the JSON chunk) and checks the
// 400 triangle budget (index accessor counts / 3), the bounds' min y >= -0.001
// (pivot at base centre, ground at 0, metres, +Y up), that only the palette
// material names pal_slate / pal_brass / pal_teal are used, that each GLB stays
// under 400 KB raw, that each model has its Draco copy, and that each model
// has its two fixed-angle 512 px previews.
import { test, describe } from "node:test";
import { readFileSync } from "node:fs";
import { join, dirname } from "node:path";
import { fileURLToPath } from "node:url";

const __dirname = dirname(fileURLToPath(import.meta.url));
const MODELS_DIR = join(__dirname, "models");
const PREVIEWS_DIR = join(__dirname, "previews");

const ALLOWED_MATERIALS = new Set(["pal_slate", "pal_brass", "pal_teal"]);
const MAX_TRIANGLES = 400;
const GROUND_MIN_Y = -0.001;
const GLB_MAX_BYTES = 400 * 1024;
const PREVIEW_PX = 512;

const PREFIX = "trash-bins-";
const FAMILY_MODELS = [
  "park-bin",
  "recycling-station",
  "big-belly",
  "slat-bin",
];
const PREVIEW_ANGLES = ["az45el34", "az215el34"];

// 12-byte glTF header: magic "glTF", version, length; then chunks
// (4-byte length, 4-byte type, payload) padded to 4 bytes.
function readGlbJson(file) {
  const buf = readFileSync(file);
  if (buf.length < 12) throw new Error(`file too small to be a GLB: ${file}`);
  const magic = buf.subarray(0, 4).toString("latin1");
  if (magic !== "glTF") throw new Error(`not a glTF file (magic ${magic}): ${file}`);
  let off = 12;
  let json = null;
  while (off + 8 <= buf.length) {
    const chunkLen = buf.readUInt32LE(off);
    const chunkType = buf.subarray(off + 4, off + 8).toString("latin1");
    if (chunkType === "JSON") {
      json = JSON.parse(buf.subarray(off + 8, off + 8 + chunkLen).toString("utf8"));
      break;
    }
    off += 8 + chunkLen;
    off = (off + 3) & ~3;
  }
  if (!json) throw new Error(`no JSON chunk found in ${file}`);
  return json;
}

// PNG: 8-byte signature, then IHDR chunk with big-endian width/height at 16..24.
function readPngSize(file) {
  const buf = readFileSync(file);
  const sig = buf.subarray(0, 8).toString("latin1");
  if (sig !== "\x89PNG\r\n\x1a\n") throw new Error(`not a PNG file: ${file}`);
  const ihdr = buf.subarray(12, 16).toString("latin1");
  if (ihdr !== "IHDR") throw new Error(`PNG has no IHDR chunk: ${file}`);
  return { width: buf.readUInt32BE(16), height: buf.readUInt32BE(20) };
}

for (const model of FAMILY_MODELS) {
  describe(`${PREFIX}${model}`, () => {
    for (const suffix of [".glb", "_draco.glb"]) {
      test(`${model}${suffix}: parses, meets triangle budget, ground at 0, palette materials, under 400 KB`, () => {
        const file = join(MODELS_DIR, PREFIX + model + suffix);
        const json = readGlbJson(file);

        // Only the palette material names may be used.
        for (const mat of json.materials || []) {
          const name = mat.name;
          if (typeof name !== "string" || !ALLOWED_MATERIALS.has(name)) {
            throw new Error(`disallowed material name ${JSON.stringify(name)} in ${model}${suffix}`);
          }
        }

        let totalTriangles = 0;
        let minY = Infinity;
        for (const mesh of json.meshes || []) {
          for (const prim of mesh.primitives || []) {
            const indexAcc = json.accessors[prim.indices];
            totalTriangles += indexAcc.count / 3;
            if (indexAcc.count / 3 > MAX_TRIANGLES) {
              throw new Error(`primitive exceeds triangle budget in ${model}${suffix}`);
            }
            const posAcc = json.accessors[prim.attributes.POSITION];
            if (posAcc.min && posAcc.min[1] < minY) minY = posAcc.min[1];
          }
        }

        if (totalTriangles > MAX_TRIANGLES) {
          throw new Error(`${model}${suffix}: ${totalTriangles} triangles > budget ${MAX_TRIANGLES}`);
        }
        if (minY < GROUND_MIN_Y) {
          throw new Error(`${model}${suffix}: bounds min y ${minY} < ground ${GROUND_MIN_Y}`);
        }
        if (readFileSync(file).length > GLB_MAX_BYTES) {
          throw new Error(`${model}${suffix}: ${readFileSync(file).length} bytes > ceiling ${GLB_MAX_BYTES}`);
        }
      });
    }

    test(`${model}: two 512 px previews from two fixed angles`, () => {
      const files = PREVIEW_ANGLES.map(
        (angle) => join(PREVIEWS_DIR, `${PREFIX}${model}-${angle}.png`)
      );
      const sizes = new Set();
      for (const file of files) {
        const { width, height } = readPngSize(file);
        if (width !== PREVIEW_PX || height !== PREVIEW_PX) {
          throw new Error(`${file}: ${width}x${height} != ${PREVIEW_PX}x${PREVIEW_PX}`);
        }
        sizes.add(file);
      }
      // The two fixed angles must be two different files.
      if (sizes.size !== PREVIEW_ANGLES.length) {
        throw new Error(`${model}: preview angles are not distinct: ${[...sizes].join(", ")}`);
      }
    });
  });
}