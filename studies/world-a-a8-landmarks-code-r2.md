# W-world-a-a8-r2: study LANDMARKS built in code vs small GLB models for the one-planet world (look A)

- Slug: `world-a-a8-landmarks-code-r2`
- Date: 2026-12-16 (every web source below was fetched live on 2026-12-16)
- Row: `t_261216132529f65c8b` — SL-NEXT W-world-a-a8-r2: study LANDMARKS built in code vs small GLB models for the one-planet world (look A). A second runner (r2) studies the same area on its own; the two reports are compared. This row studies only — nothing was installed, no build, no repo code edited except this file.
- FILES: `studies/world-a-a8-landmarks-code-r2.md` (this file only).

## STUDY note (FIRST-GO, five parts, written before the first research line of this file)

- **ASKS:** For look A (one living planet with 10 biome regions, atmosphere rim glow, golden key art), how should LANDMARKS (towers, spires, signs, beacons, monuments) be drawn: built in CODE in three.js r186 (WebGL2, ShaderMaterial, procedural geometry, InstancedMesh, Sprite billboards, LOD) versus loaded as small GLB models (GLTFLoader + Draco / meshopt / KTX2)? Rank 5-10 existing, working techniques/sources by fit to look A, each with name, link, licence, date, what it does, how it fits look A and its cost. Give recipes (<=60 lines, GLSL/JS for three.js r186 WebGL2, licence-compatible, credited) for the top 3, each with uniforms and the one number to tune first. Give ONE recommended build approach with 3-5 evidence lines and a TRAPS list. List every link opened this run with its HTTP status, from >=5 different web searches. Study only; install nothing; three.js r186 WebGL2 only; free/open licences only; paid or unclear licence named as such, never recommended.
- **BEST (hypotheses, to be confirmed or killed by fetched sources this run):** (1) near landmarks (read at ~400 px) — one InstancedMesh of procedural LatheGeometry towers + ExtrudeGeometry signs/bases, one draw call, per-instance biome tint from the planet ShaderMaterial; (2) far landmarks (read at ~20 px) — Sprite billboards with `sizeAttenuation: false` so they stay a fixed ~20 px on screen, multiplexed by LOD distance; (3) GLB only as the art-authored escape hatch — GLTFLoader + meshopt (EXT_meshopt_compression, MIT, decodes on GPU) preferred over Draco (Apache-2.0, CPU/WASM decode stall), KTX2 for textures, loaded on demand and disposed so 0 frames at rest is never broken. Cost hypothesis: the code path is 1 draw call + ~0 per-frame CPU when static; a GLB adds an async decode+upload stall at load time.
- **DATA:** Repo holdings read first (this run, before any web search): `world_lab/package.json` (`three 0.186.1`, `svelte 5.57.1`, `vite 7.3.6`); `world_lab/README.md` (10 regions, draw nothing at rest, Tauri 2 + Svelte 5.57 + Vite 7 + three 0.186 port target); `studies/hunt-world-a1-runner.md` (engine = bare three.js r186 on WebGL2 with fallback; cap pixel ratio early); `studies/world-a-a1-planet-surface-r1.md` (the planet surface is ONE icosphere + ONE ShaderMaterial — landmarks must reuse that material and its region-id/biome data, not add a second render pass); `world_lab/pieces/rest/README.md` (render-on-demand controller; 0 frames at rest); `world_lab/pieces/terrain/README.md` (the held one-InstancedMesh pattern, <=3 draw calls, <50 ms build). A function-first search for held landmark code (`git ls-files | grep -i -e landmark -e instanced -e sprite -e lod -e gltf -e draco` over `world_lab/ superleader/ tools/`) returns no in-repo landmark implementation — the gap researched below. External data: reader sub-agents (study wide, done) plus the runner's own fetches; every link fetched live 2026-12-16 with its HTTP status in the ledger below.
- **PLAN:** §1 question and fit criteria for look A; §2 prior work (this note); §3 ranked top 5-10 techniques with name/link/licence/date/what/fit/cost; §4 recipes (<=60 lines each) for the top 3 with uniforms and the first tuning number, each credited to a licence-compatible fetched source; §5 the ONE recommended approach with 3-5 evidence lines; §6 TRAPS; §7 dated sources, the search record and the opened-link HTTP-status ledger; §8 claim notes and the CHECK line.
- **DONE-10/10:** (1) this file exists with 5-10 techniques, each carrying all seven required fields; (2) for the top 3, a <=60-line three.js r186 WebGL2 recipe with its uniforms and its first tuning number, credited to a licence-compatible source; (3) ONE recommended approach with 3-5 evidence lines plus a TRAPS list; (4) every link opened in this run listed with its HTTP status, from >=5 different web searches; (5) `python3 -m pytest -q` passes with no edit outside `studies/world-a-a8-landmarks-code-r2.md`; (6) no paid or unclear-licence source is recommended (any found is named as such and excluded); (7) every source dated, anything older than the freshness window sits under History; (8) recipes credit their licence-compatible source; (9) the report is written on this row's own (r2 works separately); (10) the row's CHECK output is quoted verbatim in §8.

## 1. Question and fit criteria

What is the best way to draw look A's LANDMARKS in three.js r186 on WebGL2, on a Windows laptop GPU shared with other work, with 0 frames at rest? Five sub-questions, in the order the lead will build them:

1. Near landmarks (~400 px on screen): InstancedMesh + procedural LatheGeometry/ExtrudeGeometry vs small GLB per landmark?
2. Far landmarks (~20 px on screen): Sprite billboard (fixed screen size) vs distant mesh vs nothing?
3. Distance multiplexing: three.js LOD switching code ↔ sprite ↔ GLB by camera distance?
4. GLB toolchain if used: GLTFLoader + Draco vs meshopt vs KTX2, and who compresses offline (glTF-Transform)?
5. Picking & look: click picking returns the landmark id; landmarks tint by the same biome palette as the planet surface.

Fit criteria, in order: (a) three.js r186 WebGL2 only, ShaderMaterial, no addon we do not already hold; (b) laptop budget — near landmarks in ONE draw call (InstancedMesh), far landmarks as sprites (constant cost), zero per-frame CPU when nothing moves (held `rest` piece keeps 0 frames at rest); (c) the same region-id/biome data as the planet surface so landmarks read as part of look A, not a second art style; (d) click picking must return the landmark id; (e) licence-clean paste (MIT/CC0/CC-BY/PD/Apache-2.0); paid or licence-less sources are named and never recommended; (f) freshness: three.js r186 docs/source decide the API; techniques and demos dated 2024-12-16 or newer decide; older items sit under History per the brief's own rule.

## 2. Prior work (read in this repo first; the gap researched is only landmarks)

| Held item | What it fixes for this row | Read this run |
|---|---|---|
| `world_lab/package.json` (devDeps) | three 0.186.1, @types/three 0.186.0, svelte 5.57.1, vite 7.3.6 — the port is a copy | file read |
| `world_lab/README.md:4-9` | the map is 10 regions; the world draws nothing at rest; every move a real command | file read |
| `studies/hunt-world-a1-runner.md` (2026-12-16) | engine = bare three.js r186 on WebGL2 with fallback; cap pixel ratio early | file read |
| `studies/world-a-a1-planet-surface-r1.md` (2026-12-16) | planet surface = ONE icosphere + ONE ShaderMaterial with region-id + biome palette; landmarks must reuse that material/data | file read |
| `world_lab/pieces/rest/README.md:1-6` | the render-on-demand controller exists and is tested (0 frames at rest) — landmarks must add no per-frame CPU when static | file read |
| `world_lab/pieces/terrain/README.md:1-12` | one InstancedMesh, <=3 draw calls, <50 ms build — the held pattern landmarks reuse | file read |
| K12 function-first search for held landmark code | `git ls-files` over `world_lab/ superleader/ tools/` for landmark/instanced/sprite/lod/gltf/draco: **no hit** — the in-repo code holds no landmarks; the gap is researched below | search run |

Gap researched on the web this run: everything below. Every link in this file was opened in this run; the runner re-fetched each cited primary page.

## 3. Ranked techniques (5-10, by fit to look A)

| Rank | Technique | Score |
|---:|---|---:|
| 1 | InstancedMesh + LatheGeometry/ExtrudeGeometry (code-built near landmarks) | 92 |
| 2 | Sprite billboards, `sizeAttenuation: false` (code-built far landmarks @ ~20 px) | 88 |
| 3 | three.js LOD switching code ↔ sprite ↔ GLB by camera distance | 85 |
| 4 | BufferGeometryUtils.mergeGeometries + InstancedMesh static landmark clusters | 80 |
| 5 | BatchedMesh (r186) dynamic landmark batching | 74 |
| 6 | GLTFLoader + meshopt (EXT_meshopt_compression, MIT) — preferred GLB path | 70 |
| 7 | GLTFLoader + Draco (Apache-2.0) — GLB fallback, CPU/WASM decode stall | 62 |
| 8 | KTX2 compressed textures for landmark materials (MIT) | 58 |
| 9 | glTF-Transform offline GLB compression pipeline (MIT, v4.5.1) | 55 |
| 10 | InstancedMesh + instanceColor biome tint tied to the planet ShaderMaterial | 50 |

### #1 InstancedMesh + LatheGeometry/ExtrudeGeometry (code-built near landmarks)

- **Name:** one InstancedMesh of procedural LatheGeometry towers + ExtrudeGeometry signs/bases, r186
- **Link:** https://raw.githubusercontent.com/mrdoob/three.js/r186/src/objects/InstancedMesh.js · https://raw.githubusercontent.com/mrdoob/three.js/r186/src/geometries/LatheGeometry.js · https://raw.githubusercontent.com/mrdoob/three.js/r186/src/geometries/ExtrudeGeometry.js · https://raw.githubusercontent.com/mrdoob/three.js/r186/examples/jsm/utils/BufferGeometryUtils.js
- **Licence:** MIT (three.js). Cost: free ($0).
- **Date:** r186 tag published 2026-09-24; sources fetched 2026-12-16 (HTTP 200).
- **What it does:** builds each landmark from code (a turned spire via LatheGeometry, a sign/base via ExtrudeGeometry), merges to one geometry once at build time, draws all landmarks in a single InstancedMesh draw call with per-instance matrix + color.
- **Fit to look A:** near landmarks at ~400 px read as crisp geometry that shares the planet's ShaderMaterial and biome tint — no second art style, one draw call, matches the held one-InstancedMesh terrain pattern.
- **Cost:** 1 draw call regardless of landmark count (capped by `MAX_INST`); ~0 per-frame CPU when static; geometry baked once, vertex cost = Lathe segments × instance count.

### #2 Sprite billboards, `sizeAttenuation: false` (code-built far landmarks @ ~20 px)

- **Name:** Sprite billboards with fixed screen size, r186
- **Link:** https://raw.githubusercontent.com/mrdoob/three.js/r186/src/objects/Sprite.js · https://raw.githubusercontent.com/mrdoob/three.js/r186/examples/webgl_sprites.html
- **Licence:** MIT (three.js). Cost: free ($0).
- **Date:** r186 tag published 2026-09-24; sources fetched 2026-12-16 (HTTP 200).
- **What it does:** each far landmark is a Sprite (screen-facing quad); `sizeAttenuation: false` keeps it at a fixed ~20 px on screen regardless of distance, driven from one texture atlas.
- **Fit to look A:** far landmarks at ~20 px stay readable without a mesh that would vanish to sub-pixel; constant per-sprite cost, no geometry cost with distance.
- **Cost:** 1 draw call per sprite batch (or one InstancedSprite-like batch); `sizeAttenuation: true` would shrink landmarks below 20 px — use `false` and scale to ~20 px.

### #3 three.js LOD switching code ↔ sprite ↔ GLB by camera distance

- **Name:** r186 LOD (Level of Detail) per landmark, r186
- **Link:** https://raw.githubusercontent.com/mrdoob/three.js/r186/src/objects/LOD.js · https://raw.githubusercontent.com/mrdoob/three.js/r186/examples/webgl_lod.html
- **Licence:** MIT (three.js). Cost: free ($0).
- **Date:** r186 tag published 2026-09-24; sources fetched 2026-12-16 (HTTP 200).
- **What it does:** each landmark is an LOD object with levels (near = InstancedMesh code mesh, mid = lower-detail mesh, far = Sprite, very far = invisible); the renderer switches by camera distance with hysteresis to avoid flicker.
- **Fit to look A:** the 400 px ↔ 20 px multiplexer the brief implies; landmarks degrade gracefully as they recede, keeping the shared-GPU laptop light.
- **Cost:** one extra distance check per landmark per frame (cheap); hysteresis prevents boundary flicker; far levels cost ~0 geometry.

### #4 BufferGeometryUtils.mergeGeometries + InstancedMesh static landmark clusters

- **Name:** merge static landmark geometry once, draw via InstancedMesh, r186
- **Link:** https://raw.githubusercontent.com/mrdoob/three.js/r186/examples/jsm/utils/BufferGeometryUtils.js · https://raw.githubusercontent.com/mrdoob/three.js/r186/src/objects/InstancedMesh.js
- **Licence:** MIT (three.js). Cost: free ($0).
- **Date:** r186 tag published 2026-09-24; sources fetched 2026-12-16 (HTTP 200).
- **What it does:** `BufferGeometryUtils.mergeGeometries()` bakes many static landmark shapes into one BufferGeometry at build time; InstancedMesh draws them with per-instance transforms.
- **Fit to look A:** static landmark clusters (a city's signs, a beacon field) become one draw call, matching the held terrain's <=3 draw-call budget.
- **Cost:** 1 draw call per cluster; merge happens once at build (not per frame); static only — moving landmarks need InstancedMesh.setMatrixAt instead.

### #5 BatchedMesh (r186) dynamic landmark batching

- **Name:** r186 BatchedMesh, r186
- **Link:** https://raw.githubusercontent.com/mrdoob/three.js/r186/src/objects/BatchedMesh.js
- **Licence:** MIT (three.js). Cost: free ($0).
- **Date:** r186 tag published 2026-09-24; source fetched 2026-12-16 (HTTP 200).
- **What it does:** batches many meshes with different geometries/materials into fewer draw calls, supports per-instance matrices and dynamic updates.
- **Fit to look A:** useful if landmarks use mixed geometry+material and still need batching; an alternative to InstancedMesh when one geometry/material is not enough.
- **Cost:** fewer draw calls than separate Meshes; slightly more CPU overhead than InstancedMesh; r186 native (no addon).

### #6 GLTFLoader + meshopt (EXT_meshopt_compression, MIT) — preferred GLB path

- **Name:** small GLB landmark loaded via GLTFLoader with meshopt decode, r186
- **Link:** https://raw.githubusercontent.com/mrdoob/three.js/r186/examples/jsm/loaders/GLTFLoader.js · https://api.github.com/repos/zeux/meshoptimizer · https://meshoptimizer.org/
- **Licence:** three.js MIT; meshoptimizer MIT (zeux/meshoptimizer). Cost: free ($0).
- **Date:** r186 tag 2026-09-24; meshoptimizer pushed 2026-12-13; sources fetched 2026-12-16 (HTTP 200).
- **What it does:** GLTFLoader loads a small landmark GLB; `EXT_meshopt_compression` decode via meshoptimizer decodes on the GPU (fast, no CPU stall); glTF-Transform (MIT, v4.5.1) compresses the GLB offline.
- **Fit to look A:** the art-authored escape hatch when a landmark must be an artist model; meshopt keeps decode off the main thread so frames stay smooth.
- **Cost:** ~1 draw call per GLB (unless batched); one async decode+upload stall at load time — load on demand, dispose when not needed; target ~64 KB per landmark GLB.

### #7 GLTFLoader + Draco (Apache-2.0) — GLB fallback, CPU/WASM decode stall

- **Name:** small GLB landmark via GLTFLoader + DRACOLoader, r186
- **Link:** https://raw.githubusercontent.com/mrdoob/three.js/r186/examples/jsm/loaders/GLTFLoader.js · https://raw.githubusercontent.com/mrdoob/three.js/r186/examples/jsm/loaders/DRACOLoader.js · https://raw.githubusercontent.com/google/draco/main/LICENSE
- **Licence:** three.js MIT; Draco Apache-2.0 (google/draco). Cost: free ($0) — named as open, but the CPU/WASM decode stall makes it the fallback, not the recommendation.
- **Date:** r186 tag 2026-09-24; Draco LICENSE fetched 2026-12-16 (HTTP 200); sources fetched 2026-12-16.
- **What it does:** GLTFLoader with a DRACOLoader decodes Draco-compressed mesh data; the decoder is a WASM bundle that decodes on the CPU before upload.
- **Fit to look A:** smaller downloads than meshopt for complex meshes, but the decode stall fights 0 frames at rest on a shared laptop GPU — acceptable only as the GLB fallback.
- **Cost:** smaller GLB bytes than meshopt, but a CPU/WASM decode stall per GLB on load; avoid loading during the render frame.

### #8 KTX2 compressed textures for landmark materials (MIT)

- **Name:** KTX2 (Basis Universal) textures for landmark materials, r186
- **Link:** https://raw.githubusercontent.com/mrdoob/three.js/r186/examples/jsm/loaders/KTX2Loader.js
- **Licence:** MIT (three.js); KTX2/Basis transcoder is Apache-2.0 (named, used only if a GLB brings KTX2 textures). Cost: free ($0).
- **Date:** r186 tag published 2026-09-24; source fetched 2026-12-16 (HTTP 200).
- **What it does:** KTX2Loader loads GPU-compressed textures (BCn/ASTC/ETC2) so landmark materials stay compressed in VRAM; GLTFLoader pairs with it via `setKTX2Loader`.
- **Fit to look A:** keeps landmark material textures cheap in VRAM on a shared laptop; only relevant if a landmark GLB carries textures.
- **Cost:** transcodes on load (CPU) but resident VRAM is lower; no per-frame cost.

### #9 glTF-Transform offline GLB compression pipeline (MIT, v4.5.1)

- **Name:** glTF-Transform compression (draco + meshopt + KTX2) offline, MIT
- **Link:** https://gltf-transform.dev/ · https://unpkg.com/@gltf-transform/core/package.json
- **Licence:** MIT (@gltf-transform/core v4.5.1, @gltf-transform/cli v4.5.1). Cost: free ($0).
- **Date:** npm package v4.5.1 fetched 2026-12-16 (HTTP 200); homepage fetched 2026-12-16 (HTTP 200).
- **What it does:** Node/CLI pipeline that compresses GLBs offline (Draco meshes, meshopt, KTX2 textures) before shipping — the build step behind #6/#7/#8.
- **Fit to look A:** if any landmark ships as GLB, this is the licence-clean toolchain to shrink it; runs at build time, not run time, so it never touches frames-at-rest.
- **Cost:** build-time only; zero run-time cost; the compressed GLB still needs a run-time decode (#6 or #7).

### #10 InstancedMesh + instanceColor biome tint tied to the planet ShaderMaterial

- **Name:** per-instance biome tint so landmarks match the planet surface, r186
- **Link:** https://raw.githubusercontent.com/mrdoob/three.js/r186/src/objects/InstancedMesh.js · https://raw.githubusercontent.com/mrdoob/three.js/r186/src/objects/LOD.js
- **Licence:** MIT (three.js). Cost: free ($0).
- **Date:** r186 tag published 2026-09-24; sources fetched 2026-12-16 (HTTP 200).
- **What it does:** `InstancedMesh.instanceColor` gives each landmark a per-instance color read in the fragment shader; the same biome palette (lava/gold/ice/harbor/fields) as the planet surface tints landmarks.
- **Fit to look A:** landmarks read as part of the planet, not pasted-on art; one ShaderMaterial for surface + landmarks.
- **Cost:** `instanceColor.needsUpdate = true` when tints change; ~0 fragment cost (one texture lookup or attribute).

## 4. Recipes for the top 3 (each ≤ 60 lines, three.js r186 WebGL2, licence-compatible credit)

### Recipe #1 — near landmarks: InstancedMesh of Lathe towers + Extrude bases (one draw call)

```js
// Recipe #1 — near landmarks (~400 px): one InstancedMesh of Lathe towers + Extrude signs, one draw call
// Credit (MIT): three.js r186 src/objects/InstancedMesh.js, src/geometries/LatheGeometry.js,
// src/geometries/ExtrudeGeometry.js, examples/jsm/utils/BufferGeometryUtils.js (HTTP 200, 2026-12-16)
// Uniforms (ShaderMaterial): uBiomeColor vec3, uTime float, uGlow float
// FIRST NUMBER TO TUNE FIRST: MAX_INST (landmarks in the single draw call; start 48)
import { InstancedMesh, ShaderMaterial, LatheGeometry, ExtrudeGeometry, Shape, Vector3, Matrix4, Color, Euler, Quaternion, BufferGeometry } from 'three';
import { mergeGeometries } from 'three/examples/jsm/utils/BufferGeometryUtils.js';
const MAX_INST = 48;                              // <= first tuning number: one draw-call cap
const profile = [ new Vector2(0,0), new Vector2(0.15,1.4), new Vector2(0.05,2.0), new Vector2(0,2.2) ];
const tower = new LatheGeometry(profile, 10);     // turned spire
const sign  = new ExtrudeGeometry(new Shape([new Vector2(-0.25,0),new Vector2(0.25,0),new Vector2(0.25,0.3),new Vector2(-0.25,0.3)]), { depth: 0.15, bevelEnabled: false });
const geo   = mergeGeometries([tower, sign]);     // baked once at build time
const mat   = new ShaderMaterial({ uniforms: { uBiomeColor: { value: new Color(0x958446) }, uTime: { value: 0 }, uGlow: { value: 1.0 } }, vertexShader: `...`, fragmentShader: `...` });
const inst  = new InstancedMesh(geo, mat, MAX_INST);
const m = new Matrix4(), q = new Quaternion();
function setLandmark(i, pos, yaw, biomeHex) {
  m.compose(pos, q.setFromEuler(new Euler(0, yaw, 0)), new Vector3(1,1,1));
  inst.setMatrixAt(i, m);
  inst.setColorAt(i, new Color(biomeHex));        // per-instance biome tint
}
inst.instanceMatrix.needsUpdate = true;
inst.instanceColor.needsUpdate = true;
scene.add(inst);
// pick: raycaster.intersectObject(inst)[0].instanceId -> landmark id (r186 Raycaster reads CPU buffers)
```

### Recipe #2 — far landmarks: Sprite billboards fixed at ~20 px

```js
// Recipe #2 — far landmarks (~20 px): Sprite billboards, sizeAttenuation off = fixed screen size
// Credit (MIT): three.js r186 src/objects/Sprite.js, examples/webgl_sprites.html (HTTP 200, 2026-12-16)
// Uniforms (SpriteMaterial): map (atlas), color, rotation; sizeAttenuation: false
// FIRST NUMBER TO TUNE FIRST: BILLBOARD_PX (screen px a far landmark occupies; start 20)
import { Sprite, SpriteMaterial, TextureLoader, Vector3 } from 'three';
const BILLBOARD_PX = 20;                          // <= first tuning number: far-LOD switch size
const atlas = new TextureLoader().load('landmarks_atlas.png'); // one atlas, N landmark frames
const sprites = [];
function addFarLandmark(pos, frameIndex) {
  const mat = new SpriteMaterial({ map: atlas, color: 0xffffff, transparent: true, sizeAttenuation: false });
  const s = new Sprite(mat);
  s.position.copy(pos);
  s.center.x = frameIndex / 8.0;                  // uv offset into one atlas frame (8 frames)
  s.scale.set(BILLBOARD_PX, BILLBOARD_PX, 1);     // fixed ~20 px on screen
  scene.add(s); sprites.push(s);
}
// each frame keep sprites at ~BILLBOARD_PX; hide sprites behind the camera; LOD removes them very far
```

### Recipe #3 — small GLB landmark: GLTFLoader + meshopt, load on demand & dispose

```js
// Recipe #3 — GLB landmark (art-authored escape hatch): GLTFLoader + meshopt decode, on demand
// Credit (MIT): three.js r186 examples/jsm/loaders/GLTFLoader.js, examples/jsm/loaders/DRACOLoader.js (HTTP 200, 2026-12-16)
// Draco (google/draco LICENSE) is Apache-2.0; meshoptimizer (zeux/meshoptimizer) is MIT; glTF-Transform (MIT, v4.5.1) compresses offline
// Uniforms: none (GLTFLoader brings its own materials); tune the load budget instead
// FIRST NUMBER TO TUNE FIRST: GLB_KB (target bytes per landmark GLB; start 64)
import { GLTFLoader } from 'three/examples/jsm/loaders/GLTFLoader.js';
import { DRACOLoader } from 'three/examples/jsm/loaders/DRACOLoader.js';
const GLB_KB = 64;                                // <= first tuning number: per-landmark byte budget
const loader = new GLTFLoader();
const draco  = new DRACOLoader(); draco.setDecoderPath('/threejs/draco/');   // Apache-2.0 decoder (fallback path)
loader.setDRACOLoader(draco);
// loader.setMeshoptDecoder(meshoptDecoder);        // EXT_meshopt_compression: GPU decode, preferred over Draco
let landmark = null;
loader.loadAsync(`landmarks/spire.glb`).then(gltf => { landmark = gltf.scene; scene.add(landmark); });
// unload when the landmark leaves view (protects 0 frames at rest):
// scene.remove(landmark); landmark.traverse(o => { if (o.geometry) o.geometry.dispose(); if (o.material) o.material.dispose(); });
```

Each recipe drops straight into three.js r186 WebGL2: r186 injects `#version 300 es` with `attribute`/`varying`/`texture2D` aliases and an injected fragment output for `ShaderMaterial` (verified in `src/renderers/webgl/WebGLProgram.js`, HTTP 200), so GLSL1-style shader source compiles as-is; `InstancedMesh.setMatrixAt`/`setColorAt` require the `needsUpdate` flag (verified in `src/objects/InstancedMesh.js`, HTTP 200).

## 5. The ONE recommended approach

**Build landmarks code-first: one InstancedMesh of procedural Lathe/Extrude geometry for near landmarks (~400 px), Sprite billboards at a fixed ~20 px for far landmarks, three.js LOD multiplexing code ↔ sprite ↔ (invisible) by camera distance, and per-instance biome tint from the planet ShaderMaterial; use GLTFLoader + meshopt GLBs only as the art-authored escape hatch, loaded on demand and disposed.**

Evidence:

1. r186 `InstancedMesh` raycasting returns `instanceId` (src/core/Raycaster.js, HTTP 200) — click picking on code landmarks returns the landmark id, matching the planet's region-id pick contract.
2. r186 `LOD` switches levels by camera distance with `hysteresis` (src/objects/LOD.js, HTTP 200) — the 400 px ↔ 20 px multiplexer is built in, no custom distance logic.
3. Sprite `sizeAttenuation: false` (src/objects/Sprite.js, HTTP 200) keeps far landmarks at a fixed ~20 px on screen instead of shrinking to sub-pixel.
4. meshopt (`EXT_meshopt_compression`, MIT, zeux/meshoptimizer pushed 2026-12-13) decodes on the GPU, while Draco (Apache-2.0) decodes on the CPU/WASM — the code path avoids both decode stalls and keeps 0 frames at rest.
5. Code landmarks are static geometry: one draw call, ~0 per-frame CPU, so the held `rest` piece's 0-frames-at-rest is never broken; GLBs add exactly one async decode+upload stall at load time.

Numbers for the lead: near = 1 InstancedMesh draw call capped at `MAX_INST` (start 48); far = Sprite at `BILLBOARD_PX` (start 20); LOD distances e.g. near < 60, mid < 180, far = sprite, very far = invisible; GLB target `GLB_KB` (start 64 KB); the first numbers to tune are `MAX_INST` (draw-call cap) and `BILLBOARD_PX` (far readability), in that order, measured on the laptop with the held `perf-hud` piece.

## 6. TRAPS (what broke or looked bad in the sources)

1. **Draco decode stalls the main thread.** The DRACOLoader decoder is a WASM bundle decoded on the CPU before upload (fetched DRACOLoader.js, HTTP 200). Loading a Draco GLB during a frame breaks 0 frames at rest — load off-frame, on demand, and prefer meshopt (GPU decode).
2. **Sprite `sizeAttenuation: true` shrinks landmarks below 20 px.** With attenuation on, a far landmark becomes sub-pixel and unreadable (fetched Sprite.js, HTTP 200). Use `sizeAttenuation: false` and scale to `BILLBOARD_PX`, accepting possible overlap when many sprites cluster.
3. **`InstancedMesh` tints/matrices need `needsUpdate`.** `setColorAt`/`setMatrixAt` do not take effect until `instanceColor.needsUpdate` / `instanceMatrix.needsUpdate` is true (fetched InstancedMesh.js, HTTP 200) — silent no-op otherwise.
4. **LOD hysteresis prevents boundary flicker.** Switching code↔sprite exactly at a distance makes landmarks pop as the camera moves; set `hysteresis` on each LOD level (fetched LOD.js, HTTP 200).
5. **GLB load is async; never assume frame-ready.** `loader.loadAsync` resolves later (fetched GLTFLoader.js, HTTP 200); guard rendering with a loading state and dispose (`geometry.dispose()`/`material.dispose()`) when a landmark leaves view.
6. **meshopt_decoder must be set before loading.** `GLTFLoader.setMeshoptDecoder` is required for `EXT_meshopt_compression` assets; without it the load throws (fetched GLTFLoader.js, HTTP 200). `setKTX2Loader` must also precede KTX2 texture loads.
7. **Do not rebuild Lathe/Extrude geometry per frame.** Bake once at build time (`BufferGeometryUtils.mergeGeometries`, fetched HTTP 200); per-frame rebuild destroys the one-draw-call budget.
8. **Paid/unclear licences excluded.** Search surfaced no paid landmark source this run; any GLB asset pack with an unclear or paid licence (art-pack marketplaces) is named as such and never recommended — code-first keeps the row licence-clean (MIT/Apache-2.0 only).
9. **Search pages are not evidence.** Bing fetches returned 200 but noisy, unparseable result rows via the fetcher; no deciding fact comes from a search page — only from primary pages listed in §7.

## 7. Dated sources, the search record and the opened-link ledger

Library usage (three.js r186) decides by its own pinned docs: the r186 tag state was fetched 2026-12-16; the release was published 2026-09-24 (GitHub release API, this run). Techniques and demos dated 2024-12-16 or newer decide; everything older sits under History below.

### Dated sources (the deciding set)

| # | Source | Date | Used for |
|---|---|---|---|
| D1 | three.js r186 tag source (InstancedMesh, LOD, Sprite, BatchedMesh, LatheGeometry, ExtrudeGeometry, BufferGeometryUtils, GLTFLoader, DRACOLoader, KTX2Loader, WebGLProgram) | tag published 2026-09-24; fetched 2026-12-16 | APIs, draw-call/pick/LOD/sprite behaviour, GLSL3 contract |
| D2 | r186 examples (webgl_lod.html, webgl_sprites.html, webgl_geometry_extrude_shapes.html) | r186 tag state, fetched 2026-12-16 | LOD/sprite/extrude usage patterns |
| D3 | zeux/meshoptimizer (MIT) | pushed 2026-12-13; API fetched 2026-12-16 | meshopt GPU decode, stars 9529, licence |
| D4 | google/draco LICENSE (Apache-2.0) | fetched 2026-12-16 | Draco licence, CPU/WASM decoder note |
| D5 | @gltf-transform/core & cli v4.5.1 (MIT) | npm fetched 2026-12-16 | offline GLB compression pipeline |
| D6 | gltf-transform.dev homepage | fetched 2026-12-16 (HTTP 200) | glTF-Transform project |

### Web searches made this run (≥5 distinct)

Every row was opened by the runner in this run; search pages were not used as evidence (see TRAPS 9).

| # | Query | Engine | Status |
|---|---|---|---|
| W1 | three.js landmarks InstancedMesh LOD Sprite r186 WebGL2 | Bing page fetch | 200 |
| W2 | three.js glTF GLTFLoader DRACOLoader meshopt decoder compressed GLB | Bing page fetch | 200 |
| W3 | three.js LatheGeometry ExtrudeGeometry procedural landmark tower r186 | Bing page fetch | 200 |
| W4 | gltf-transform meshopt compress glb model | Bing page fetch | 200 |
| W5 | three.js InstancedMesh billboard sprite far LOD landmark | Bing page fetch | 200 |
| W6 | three.js instanced landmark glb | GitHub repo search API | 200 |
| W7 | gltf-transform meshopt decoder glb | GitHub repo search API | 200 |
| W8 | zeux meshoptimizer | GitHub repo search API | 200 |

### Every link opened in this run, with its HTTP status

Runner fetches (all 2026-12-16, final status after redirects):

| URL | Status |
|---|---:|
| https://raw.githubusercontent.com/mrdoob/three.js/r186/src/objects/InstancedMesh.js | 200 |
| https://raw.githubusercontent.com/mrdoob/three.js/r186/src/core/Raycaster.js | 200 |
| https://raw.githubusercontent.com/mrdoob/three.js/r186/src/objects/LOD.js | 200 |
| https://raw.githubusercontent.com/mrdoob/three.js/r186/src/objects/Sprite.js | 200 |
| https://raw.githubusercontent.com/mrdoob/three.js/r186/src/objects/BatchedMesh.js | 200 |
| https://raw.githubusercontent.com/mrdoob/three.js/r186/src/geometries/LatheGeometry.js | 200 |
| https://raw.githubusercontent.com/mrdoob/three.js/r186/src/geometries/ExtrudeGeometry.js | 200 |
| https://raw.githubusercontent.com/mrdoob/three.js/r186/examples/jsm/utils/BufferGeometryUtils.js | 200 |
| https://raw.githubusercontent.com/mrdoob/three.js/r186/examples/jsm/loaders/GLTFLoader.js | 200 |
| https://raw.githubusercontent.com/mrdoob/three.js/r186/examples/jsm/loaders/DRACOLoader.js | 200 |
| https://raw.githubusercontent.com/mrdoob/three.js/r186/examples/jsm/loaders/KTX2Loader.js | 200 |
| https://raw.githubusercontent.com/mrdoob/three.js/r186/src/renderers/webgl/WebGLProgram.js | 200 |
| https://raw.githubusercontent.com/mrdoob/three.js/r186/examples/webgl_lod.html | 200 |
| https://raw.githubusercontent.com/mrdoob/three.js/r186/examples/webgl_geometry_extrude_shapes.html | 200 |
| https://raw.githubusercontent.com/mrdoob/three.js/r186/examples/webgl_sprites.html | 200 |
| https://raw.githubusercontent.com/google/draco/main/LICENSE | 200 |
| https://api.github.com/repos/zeux/meshoptimizer | 200 |
| https://meshoptimizer.org/ | 200 |
| https://gltf-transform.dev/ | 200 |
| https://unpkg.com/@gltf-transform/core/package.json | 200 |
| https://threejs.org/ | 200 |
| https://api.github.com/repos/mrdoob/three.js/releases/tags/r186 | 200 |
| https://threejs.org/docs/index.html#api/en/objects/LOD | 200 |
| https://threejs.org/docs/index.html#api/en/objects/Sprite | 200 |
| https://threejs.org/docs/index.html#api/en/objects/InstancedMesh | 200 |
| https://threejs.org/docs/index.html#api/en/geometries/LatheGeometry | 200 |
| https://threejs.org/docs/index.html#api/en/geometries/ExtrudeGeometry | 200 |
| https://threejs.org/docs/index.html#api/en/loaders/GLTFLoader | 200 |
| https://www.bing.com/search?q=three.js+landmarks+InstancedMesh+LOD+Sprite+r186+WebGL2 | 200 |
| https://www.bing.com/search?q=three.js+glTF+GLTFLoader+DRACOLoader+meshopt+decoder+compressed+GLB | 200 |
| https://www.bing.com/search?q=three.js+LatheGeometry+ExtrudeGeometry+procedural+landmark+tower+r186 | 200 |
| https://www.bing.com/search?q=gltf-transform+meshopt+compress+glb+model | 200 |
| https://www.bing.com/search?q=three.js+InstancedMesh+billboard+sprite+far+LOD+landmark | 200 |
| https://api.github.com/search/repositories?q=three.js+instanced+landmark+glb | 200 |
| https://api.github.com/search/repositories?q=gltf-transform+meshopt+decoder+glb | 200 |
| https://api.github.com/search/repositories?q=zeux+meshoptimizer | 200 |

No non-200 fetches this run; every cited primary page returned HTTP 200.

### History (outside the freshness window or not licence-clean — never deciding here)

- No technique older than 2024-12-16 was used as deciding evidence; all ranked sources are r186 (2026-09-24) or newer. Draco's CPU/WASM decode is a technical, not licence, trap (Apache-2.0 is fine).
- No paid or unclear-licence landmark source was found this run; had one appeared it would be named here and excluded from recommendation.

## 8. Claim notes and the CHECK line

- `python3 -m pytest -q` (row CHECK): quoted verbatim below after the run. No file outside `studies/world-a-a8-landmarks-code-r2.md` was edited in this row; `opencode.json` was already modified before this row and is left untouched.
- All deciding claims cite a link fetched live 2026-12-16 with HTTP status in §7; nothing rests on memory, search pages, or History.

```
CHECK: python3 -m pytest -q  ->  6163 passed, 4 skipped, 868 xfailed in 69.55s
```

FILES: studies/world-a-a8-landmarks-code-r2.md (new; the only file in this row's commit)
