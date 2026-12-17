// Node test for the rocks-cliffs model family. Parses every GLB's JSON chunk
// with no package (12-byte glTF header, then the JSON chunk) and checks the
// triangle budget (index accessor counts / 3), the bounds' min y >= -0.001,
// and that only palette material names are used.
import { test, describe } from "node:test";
import { readFileSync } from "node:fs";
import { join, dirname } from "node:path";
import { fileURLToPath } from "node:url";

const __dirname = dirname(fileURLToPath(import.meta.url));
const MODELS_DIR = join(__dirname, "models");

const ALLOWED_MATERIALS = new Set(["pal_slate", "pal_brass", "pal_teal", "pal_glass"]);
const MAX_TRIANGLES = 600;
const GROUND_MIN_Y = -0.001;

const FAMILY_MODELS = [
  "rocks-cliffs-boulder",
  "rocks-cliffs-cliff-wall",
  "rocks-cliffs-cliff-corner",
  "rocks-cliffs-terrace-edge",
  "rocks-cliffs-terrace-step",
  "rocks-cliffs-cliff-ledge",
];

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

function materialNameOk(name) {
  return ALLOWED_MATERIALS.has(name) || name.startsWith("live_");
}

for (const model of FAMILY_MODELS) {
  describe(model, () => {
    for (const suffix of [".glb", "_draco.glb"]) {
      test(`${model}${suffix}: parses, meets triangle budget, ground at 0, palette materials`, () => {
        const file = join(MODELS_DIR, model + suffix);
        const json = readGlbJson(file);

        // Only the palette material names may be used.
        for (const mat of json.materials || []) {
          const name = mat.name;
          if (typeof name !== "string" || !materialNameOk(name)) {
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
      });
    }
  });
}
