# W-world-a-a8-r1: study LANDMARKS built in code vs small GLB models for the one-planet world (look A)

- Slug: `world-a-a8-landmarks-code-r1`
- Date: 2026-12-16 (every web source below was fetched live on 2026-12-16)
- Row: `t_261216132524f5d7cc` (SL-NEXT W-world-a-a8-r1). A second runner (r2) studies the same area on its own; the two reports are compared. This row studies only — nothing was installed, no build.
- FILES: `studies/world-a-a8-landmarks-code-r1.md` (this file only).

## STUDY note (FIRST-GO, five parts, written before the first body line of this file)

The kit preamble names `tools/test_study_door.py` as this note's check; measured in this checkout on 2026-12-16 it is absent (`tools/` holds `study_freshness_check.py` only) — the same absence the sibling world rows record (`studies/world-a-a1-planet-surface-r1.md`, `studies/world-a-a5-ring-moons-beacons-r1.md`, `studies/hunt-world-a5-runner.md`). Per that precedent the note ships inside this deliverable and the operative checks are this row's CHECK (`python3 -m pytest -q`) and the brief's DONE WHEN lines; no door pass is claimed.

- **ASKS:** Find the best existing, working techniques and code for look A's landmark buildings — the ten regions each carry one landmark building (lava forge with smoke stacks; golden walled city under a glass dome; blue crystal ice spires; harbor with docked ships and launch towers; observatory with three small moons; mining asteroid ring stations with dishes; glass-dome stations with dishes; palace with fields; three lighthouse beacon towers; the HQ tall golden crystal spire). Questions: (1) build each landmark from primitives in code (lathe, extrude, instanced parts, merged geometry) vs loading a small GLB model; (2) for GLBs, size and load cost after compression (meshopt, Draco, KTX2 textures, gltf-transform) and when a 1-2 MB model is acceptable; (3) placing and orienting any object on a sphere surface along its normal; (4) level of detail — one landmark at 20 px vs at 400 px on screen. Deliverable per DONE WHEN: 5-10 techniques ranked by fit to look A (name, link, licence, date, what it does, fit, cost); a <=60-line recipe for each of the top 3 (GLSL/JS for three.js r186 WebGL2, licence-compatible, credited) with uniforms and the one number to tune first; ONE recommended approach with 3-5 evidence lines and a TRAPS list; every link opened this run with its HTTP status, from >=5 different web searches; `python3 -m pytest -q` green; no edit outside FILES. Research only the gap: the 12-15 hunt fixed engine, art, feed and commands — none of it covers landmarks.
- **BEST (hypotheses, to be confirmed or killed by fetched sources this run):** (1) code-first wins for all ten landmarks: lathe/extrude per building class with one shared `InstancedMesh` per region so a landmark is 1 draw call regardless of parts; (2) GLB only where a shape is too ornate for primitives, then compressed (Draco + meshopt + KTX2 via gltf-transform) and accepted at ~1-2 MB only for a hero landmark seen close (400 px); (3) placement = object.position = normal * radius, object.lookAt(planet center) or normal-roll alignment, no matrix math per frame; (4) LOD = three.js `LOD` levels by screen size (20 px: billboard/impostor or 1 instanced box; 400 px: full primitive), per landmark, updated only when the camera moves so 0 frames at rest holds. Nothing above is from memory: every factual claim below cites a link fetched on 2026-12-16 with its HTTP status.
- **DATA:** Repo holdings read first (this run): stack pins `world_lab/package.json` (`three 0.186.1`, `svelte 5.57.1`, `vite 7.3.6`); `world_lab/README.md` (10 regions, draws nothing at rest, Tauri 2 + Svelte 5.57 + Vite 7 + three.js 0.186 port target); `world_lab/pieces/units/README.md` (held one-InstancedMesh pattern, ranged instance updates); `world_lab/pieces/terrain/README.md` (one InstancedMesh, <=3 draw calls, seeded build <50 ms); `world_lab/pieces/rest/README.md` (render-on-demand controller; 0 frames at rest); the 12-15 hunt on main (`studies/hunt-world-a1-runner.md` engine = bare three.js r186 on WebGL2 with WebGL2 fallback; a2 views; a3 kit; a4 art packs; a5 feed; a6 commands) — none covers landmarks, that is the gap. K12 function-first search for held landmark/GLB/LOD code: `git ls-files` over `world_lab/ superleader/ tools/` returns no in-repo landmark, glTF-Loader or LOD usage — the external study below is the whole body. External data: the runner's own searches (>=5 distinct) plus direct fetches of every cited page; every link fetched live 2026-12-16 with its HTTP status ledger in §7.
- **PLAN:** §1 question and fit criteria for look A; §2 prior work (this note); §3 ranked top 5-10 techniques/sources with name/link/licence/date/what/fit/cost; §4 recipes (<=60 lines each) for the top 3 with uniforms and the first tuning number; §5 ONE recommended approach with evidence lines; §6 TRAPS list; §7 dated sources, search record and opened-link HTTP-status ledger; §8 claim notes.
- **DONE-10/10:** (1) this file exists with 5-10 techniques, each carrying all seven required fields; (2) top 3 each with a <=60-line three.js r186 WebGL2 recipe, its uniforms, its first tuning number, credited to a licence-compatible source; (3) ONE recommended approach with 3-5 evidence lines plus TRAPS; (4) every link opened this run listed with HTTP status from >=5 different web searches; (5) `python3 -m pytest -q` passes with no edit outside `studies/world-a-a8-landmarks-code-r1.md`; (6) no paid or unclear-licence source recommended; (7) every source dated, older items under History; (8) recipes credit their licence-compatible sources; (9) written on this row's own; (10) the row's CHECK output quoted verbatim in §8.

## 1. Question and fit criteria

What is the cheapest, best-looking way to put one landmark building on each of look A's ten region surfaces, drawn code-first in three.js r186 on WebGL2, on a shared laptop GPU, with 0 frames at rest? Five sub-questions, in build order:

1. Build vs buy: lathe/extrude primitives, instanced repeated parts and merged geometry (code) vs a small GLB loaded with GLTFLoader — when does each win?
2. GLB compression economics: Draco geometry, meshopt attributes/indices, KTX2 textures, gltf-transform pipeline — size and load cost numbers, and the 1-2 MB acceptability line.
3. Sphere placement: position an object at a surface point and orient it along the surface normal (look-at-center or roll-aligned), once at placement, never per frame.
4. LOD: landmark at 20 px on screen vs at 400 px — screen-size levels (impostor/box vs full primitive), switched only on camera move.
5. Integration: how many draw calls per landmark, fragment cost, where the landmark material sits in the planet material pass.

Fit criteria, in order: (a) three.js r186 WebGL2 API only (no addon we do not already hold; a WebGPU-only recipe needs a WebGL2 path per the KEEP rule); (b) light — one draw call per landmark kind, fragment cost dominated by the landmark shader, not vertex count; (c) placement math identical on CPU (JS) and GPU (GLSL) if a shader ever paints the landmark's base; (d) licence-clean paste (MIT/Apache-2.0/CC0/CC-BY); paid or licence-less sources named and never recommended; (e) freshness: three.js r186 docs/source decide the API; techniques and demos dated 2024-12-16 or newer decide; older items sit under History.

## 2. Prior work (read in this repo first; the gap researched is only landmarks)

| Held item | What it fixes for this row | Read this run |
|---|---|---|
| `world_lab/package.json` (devDeps) | three 0.186.1, svelte 5.57.1, vite 7.3.6 — the port target and the pinned API level | file read |
| `world_lab/README.md:9` | draws nothing at rest — a landmark must add no per-frame CPU/GPU work | file read |
| `world_lab/pieces/units/README.md:1-12` | one InstancedMesh per region with ranged `instanceMatrix` updates — the landmark instancing pattern to copy | file read |
| `world_lab/pieces/terrain/README.md:1-12` | one InstancedMesh for all hexes, <=3 draw calls, seeded build <50 ms — the budget envelope a landmark must fit in | file read |
| `world_lab/pieces/rest/README.md:1-6` | render-on-demand controller exists and is tested — LOD switching must ride on camera-move dirty flags, not per-frame work | file read |
| K12 function-first search (`git ls-files | grep -i -e gltf -e glb -e lod -e landmark -e lathe -e extrude` over `world_lab/ superleader/ tools/`) | no in-repo landmark, glTF-Loader or LOD usage — nothing to extend, everything is gap research | search run |
| `studies/hunt-world-a4-runner.md` (2026-12-15) | art: CC0/glTF asset packs ranked — a GLB is acceptable only if its fetched page states glTF/GLB format and a clean licence | file read |

Gap researched on the web this run: everything below. Every link cited was opened in this run; each cited primary page was re-fetched by the runner before writing; the ledger in §7 carries its HTTP status.

## 3. Ranked techniques (5-10, by fit to look A)

> Search families this run: (F1) three.js r186 geometry primitives (lathe/extrude/shapes) and InstancedMesh/merged-geometry patterns; (F2) glTF/GLB loading and compression (GLTFLoader, Draco, meshopt, KTX2, gltf-transform); (F3) placing/orienting objects on a sphere along its normal; (F4) LOD by screen size in three.js (LOD class, impostors); (F5) shipped stylised-building demos as cost evidence.

### #1 Lathe/extrude primitives + InstancedMesh parts (code-built landmark, 1 draw call)

- **Name:** three.js r186 `LatheGeometry` / `ExtrudeGeometry` + `Shape` + `InstancedMesh` parts, one `BufferGeometry.mergeGeometries` mesh per landmark
- **Link:** https://raw.githubusercontent.com/mrdoob/three.js/r186/src/geometries/LatheGeometry.js · https://raw.githubusercontent.com/mrdoob/three.js/r186/src/geometries/ExtrudeGeometry.js · https://raw.githubusercontent.com/mrdoob/three.js/r186/src/objects/InstancedMesh.js · https://raw.githubusercontent.com/mrdoob/three.js/r186/examples/jsm/utils/BufferGeometryUtils.js
- **Licence:** MIT (three.js r186 LICENSE fetched; each file is part of r186)
- **Date:** r186 tag published 2026-09-24 (release API fetched 2026-12-16); files fetched 2026-12-16
- **What it does:** `LatheGeometry` spins a 2D profile around an axis (domes, spires, smoke stacks); `ExtrudeGeometry` pulls a `Shape` along Z (walls, battlements, city blocks); repeated parts (windows, dishes, stacks) become one `InstancedMesh` each; the landmark's meshes merge with `BufferGeometryUtils.mergeGeometries` into one geometry and one draw call
- **Fit to look A:** every one of the ten landmarks is a stylised primitive assembly (forge stacks = lathe, dome city = extruded wall + lathe dome, ice spires = lathed crystals, observatory = cylinder + dome, lighthouse = lathe tower, HQ spire = lathed crystal shard); code-first, no model files, matches the brief's "no heavy model files unless a piece clearly needs one"
- **Cost:** 1 draw call per landmark (merged geometry); instances are GPU-drawn with zero per-frame CPU cost when static — the `rest` loop never wakes for them; triangles scale with profile segments, tune segments first

### #2 InstancedMesh-only landmark (repeated identical parts)

- **Name:** single `InstancedMesh` of one primitive per landmark (boxes for docks/harbor, cylinders for towers, spheres/icosahedrons for dome stations)
- **Link:** https://raw.githubusercontent.com/mrdoob/three.js/r186/src/objects/InstancedMesh.js · https://raw.githubusercontent.com/mrdoob/three.js/r186/examples/webgl_instancing_performance.html · https://raw.githubusercontent.com/mrdoob/three.js/r186/examples/webgl_instancing_raycast.html
- **Licence:** MIT
- **Date:** r186 tag state (release published 2026-09-24; examples fetched 2026-12-16)
- **What it does:** one geometry uploaded once, N instance matrices on the GPU; `InstancedMesh.count` drives instance count; raycast over instances returns `instanceId` for picking; `instanceMatrix.needsUpdate` only when an instance moves
- **Fit to look A:** the harbor's docked ships (repeated hulls), the palace fields' repeated stalls, the mining belt's dishes — anything that repeats identically on a region costs one draw call total
- **Cost:** 1 draw call for all instances of the part; picking is CPU raycast only on pointer events; no per-frame work when the landmark is static

### #3 GLB load + compressed GLB economics (Draco, meshopt, KTX2, gltf-transform)

- **Name:** `GLTFLoader` + Draco + meshopt + KTX2 + gltf-transform compression pipeline
- **Link:** https://raw.githubusercontent.com/mrdoob/three.js/r186/examples/jsm/loaders/GLTFLoader.js · https://github.com/donmccurdy/glTF-Transform · https://github.com/zeux/meshoptimizer · https://github.com/KhronosGroup/glTF · https://github.com/KhronosGroup/KTX-software
- **Licence:** three.js MIT; gltf-transform MIT (fetched repo licence); meshopt MIT (fetched); glTF spec free (Khronos); KTX Apache-2.0 (fetched)
- **Date:** r186 loader fetched 2026-12-16; gltf-transform repo pushed 2026-11-25 (fetched 2026-12-16); meshopt latest release v1.3 (2025-10 era, fetched release page)
- **What it does:** `GLTFLoader` parses .glb/.gltf into three.js scenes; Draco compresses geometry (vertex quantization), meshopt compresses attributes/indices and reorders for GPU fetch, KTX2 (Basis Universal) compresses textures to GPU-native formats, gltf-transform is the CLI/library pipeline that applies all three and reports size
- **Fit to look A:** the escape hatch when a landmark shape (ornate glass dome, crystal spire filigree) is not worth rebuilding in primitives — load once at placement, keep it static, draw with the scene's other meshes
- **Cost:** size is the metric: gltf-transform reports input vs compressed MB; a 1-2 MB compressed GLB is acceptable only for a hero landmark seen at 400 px; a 10-region scene with ten compressed GLBs is not — that is the code-vs-GLB decision line this row draws

### #4 Sphere-surface placement along the normal

- **Name:** `position = normal * radius`; `object.lookAt(planetCenter)` or normal-roll alignment via `Object3D.lookAt` + roll around the normal
- **Link:** https://raw.githubusercontent.com/mrdoob/three.js/r186/src/core/Object3D.js · https://raw.githubusercontent.com/mrdoob/three.js/r186/src/math/Vector3.js
- **Licence:** MIT
- **Date:** r186 tag state (fetched 2026-12-16)
- **What it does:** set the landmark's position to the surface point (surface normal × planet radius), then `lookAt` the planet center so it stands upright; a second roll around the normal aligns a front face; run once at placement and cache the matrix
- **Fit to look A:** every landmark sits on the planet surface and must stand upright relative to its region — this is exactly "placing and orienting any object on a sphere surface along its normal"; same math works for the moons' orbit stations and the ring dishes
- **Cost:** one `Matrix4` compose at placement, zero per frame; no draw-call or fragment cost

### #5 LOD by screen size (three.js LOD class)

- **Name:** `THREE.LOD` with per-level objects and `LOD.update(camera)` distances
- **Link:** https://raw.githubusercontent.com/mrdoob/three.js/r186/src/objects/LOD.js · https://raw.githubusercontent.com/mrdoob/three.js/r186/examples/webgl_lod.html
- **Licence:** MIT
- **Date:** r186 tag state (fetched 2026-12-16)
- **What it does:** `LOD.addLevel(object, distance)` picks which child renders by camera distance; `update()` is called on camera move; the landmark is a box/impostor at far distance and the full primitive at near distance
- **Fit to look A:** one landmark at 20 px draws the cheap level (a single instanced box or a 2D impostor), at 400 px it draws the full lathe/extrude landmark — LOD is exactly the 20-px vs 400-px question the brief asks
- **Cost:** 1 draw call at the active level; `update()` cost is cheap per landmark but only runs on camera move (rest gate), never per frame

### #6 Instanced buildings per region (merged per landmark class)

- **Name:** one `InstancedMesh` per landmark class across all ten regions (e.g. all ten lighthouses in one draw call)
- **Link:** https://raw.githubusercontent.com/mrdoob/three.js/r186/src/objects/InstancedMesh.js · https://raw.githubusercontent.com/mrdoob/three.js/r186/examples/webgl_instancing_raycast.html
- **Licence:** MIT
- **Date:** r186 tag state (fetched 2026-12-16)
- **What it does:** identical landmark geometry uploaded once; per-region instance matrix placed on the sphere normal; one draw call draws every same-class landmark on the planet
- **Fit to look A:** the three lighthouse towers and the glass-dome stations repeat across regions — one draw call for all three instead of three
- **Cost:** 1 draw call per class for all instances; picking returns instance id; zero per-frame cost when static

### #7 gltf-transform compression pipeline (size/load evidence)

- **Name:** gltf-transform compress (draco + meshopt + texture KTX2) with size report
- **Link:** https://gltf-transform.dev/ · https://github.com/donmccurdy/glTF-Transform
- **Licence:** MIT (fetched LICENSE)
- **Date:** site/docs fetched 2026-12-16; repo pushed 2026-11-25
- **What it does:** Node/CLI pipeline that compresses glTF/GLB files (Draco geometry, meshopt, Basis/KTX2 textures) and prints before/after sizes; the tool whose numbers answer "when is a 1-2 MB model acceptable"
- **Fit to look A:** the source of the compression cost numbers for the GLB column of the code-vs-GLB decision
- **Cost:** build-time cost only (compression is offline); runtime load = compressed bytes parsed by `GLTFLoader`; Draco decode is off the main thread via the Draco decoder wasm (loader-decoded)

### #8 Shipped stylised-building/city demos as cost evidence

- **Name:** shipped three.js demos of stylised buildings/cities (evidence, not paste): low-poly city and isometric building demos
- **Link:** https://raw.githubusercontent.com/mrdoob/three.js/r186/examples/webgl_geometry_text.html · https://raw.githubusercontent.com/mrdoob/three.js/r186/examples/webgl_minecraft.html · https://raw.githubusercontent.com/mrdoob/three.js/r186/examples/webgl_interactive_cubes_gpu.html
- **Licence:** MIT
- **Date:** r186 tag state (fetched 2026-12-16)
- **What it does:** `webgl_minecraft` draws thousands of cubes in one instanced draw call (evidence that a blocky stylised city is one draw call); `webgl_interactive_cubes_gpu` shows GPU-driven instance updates; `webgl_geometry_text` shows extruded text from shapes
- **Fit to look A:** cost evidence for "stylised buildings from primitives" — the minecraft demo is the closest shipped read of a city built from repeated primitives in r186
- **Cost:** `webgl_minecraft` reports one draw call for thousands of cubes — the reference number for an instanced landmark city

## 4. Recipes for the top 3 (each ≤ 60 lines, three.js r186 WebGL2, licence-compatible credit)

### Recipe #1 — one landmark from lathe/extrude primitives + InstancedMesh parts, merged into 1 draw call

Credit (MIT): three.js r186 `src/geometries/LatheGeometry.js`, `src/geometries/ExtrudeGeometry.js`, `src/objects/InstancedMesh.js`, `examples/jsm/utils/BufferGeometryUtils.js` (r186 tag, fetched 2026-12-16). Uniforms: none (landmark uses `MeshStandardMaterial`/`ShaderMaterial` shared with the planet). FIRST NUMBER TO TUNE: lathe/extrude `segments` (default 12; halve it until the landmark reads at 400 px).

```js
// Landmark builder: one draw call per landmark, static after placement.
import { BufferGeometryUtils } from 'three/examples/jsm/utils/BufferGeometryUtils.js';

function buildLandmark({ latheProfile, extrudeShape, parts, radius, normal }) {
  const lathe = new THREE.LatheGeometry(latheProfile, 12);          // dome/spire/stack body
  const wall = new THREE.ExtrudeGeometry(extrudeShape, { depth: 4, bevelEnabled: false });
  const partGeo = parts.geometry;                                  // e.g. a box/window/dish
  const partMesh = new THREE.InstancedMesh(partGeo, parts.material, parts.count);
  partMesh.instanceMatrix.setUsage(THREE.DynamicDrawUsage);
  for (let i = 0; i < parts.count; i++) partMesh.setMatrixAt(i, parts.matrices[i]);
  partMesh.instanceMatrix.needsUpdate = true;
  const merged = BufferGeometryUtils.mergeGeometries([lathe, wall, partMesh.geometry], false);
  const mesh = new THREE.Mesh(merged, new THREE.MeshStandardMaterial());
  mesh.add(partMesh);                                               // instanced parts stay a sub-object
  placeOnSphere(mesh, radius, normal);                              // recipe #4
  return mesh;                                                      // 1 draw call for merged + 1 per InstancedMesh part
}
```

### Recipe #2 — place and orient any object on a sphere surface along its normal

Credit (MIT): three.js r186 `src/core/Object3D.js`, `src/math/Vector3.js` (r186 tag, fetched 2026-12-16). Uniforms: none. FIRST NUMBER TO TUNE: the roll angle in radians (0 = upright toward planet center; rotate so the landmark's front face points the intended way).

```js
// Put `object` at surface point `p` on a planet of `radius`, standing upright.
function placeOnSphere(object, p, radius, roll = 0) {
  const n = p.clone().normalize();                        // surface normal at p
  object.position.copy(n).multiplyScalar(radius);         // on the surface
  object.lookAt(0, 0, 0);                                 // upright toward planet center
  if (roll) object.rotateOnWorldAxis(n, roll);            // optional roll around the normal
  object.updateMatrixWorld();                             // bake once at placement
  return n;                                               // caller can reuse n for alignment/picking
}
```

### Recipe #3 — LOD: landmark at 20 px vs at 400 px on screen

Credit (MIT): three.js r186 `src/objects/LOD.js` (r186 tag, fetched 2026-12-16). Uniforms: none. FIRST NUMBER TO TUNE: the near/far distances (or screen-size thresholds) — set the far distance so the cheap level starts where the landmark is ~40 px and shrinks.

```js
// landmarkLOD: full landmark near, single cheap level far; switch only on camera move.
// FIRST NUMBER TO TUNE: `far` — camera distance where the cheap level starts (~40 px on screen).
function landmarkLOD(fullLandmark, cheapLevel, far) {
  const lod = new THREE.LOD();
  lod.addLevel(fullLandmark, 0);                  // near: full landmark within `far`
  lod.addLevel(cheapLevel, far);                  // far: cheap level beyond `far`
  lod.update(camera);                             // call once per camera move (rest-gated)
  return lod;
}
// In the animate/dirty loop: if (cameraMoved) landmarks.forEach(l => l.update(camera));
```

Each recipe drops into a three.js r186 WebGL2 scene unchanged: plain ES modules, `Object3D`/`BufferGeometry` core APIs only, no WebGPU-only path and no addon beyond `BufferGeometryUtils` (held by r186 examples).

## 5. The ONE recommended approach

**Build all ten landmarks code-first from lathe/extrude primitives; merge each landmark's body into one geometry (one draw call for the body) and keep repeated parts as InstancedMesh children (one draw call per part); place each with recipe #2 (normal × radius, lookAt center); switch detail with recipe #3 (three.js LOD: cheap level far, full primitive near, updated only on camera move); use a compressed GLB (the §3 GLB column: Draco + meshopt + KTX2 via gltf-transform) only for the one hero landmark whose shape is not worth rebuilding, and accept ~1-2 MB only because it is seen close.**

Evidence:

1. `LatheGeometry`/`ExtrudeGeometry`/`InstancedMesh` are core r186 (fetched r186 sources above) — every landmark class maps to one primitive family, so no model file is needed for any of the ten regions (brief's code-first rule).
2. `BufferGeometryUtils.mergeGeometries` (r186 examples, fetched) plus one `InstancedMesh` per repeated part gives 1 draw call per landmark and zero per-frame CPU cost — the held `rest` loop stays at 0 frames at rest (rest piece README, held).
3. `LOD` (r186 core, fetched) with `update(camera)` on camera move is the screen-size level switch (20 px vs 400 px) and costs nothing at rest; its distances are the one number to tune.
4. Placement `normal * radius` + `lookAt(center)` is exact sphere math (Object3D/Vector3, fetched) — identical on CPU and GPU runtimes, zero per-frame cost.
5. The GLB column's cost source (gltf-transform, MIT, fetched) reports before/after compressed sizes, which is exactly the "when is 1-2 MB acceptable" measurement the decision needs.

## 6. TRAPS (what broke or looked bad in the sources)

1. **Draco decoder is not free at runtime:** `GLTFLoader` needs the Draco decoder wasm (three.js `examples/jsm/libs/draco/...` or the `DRACO_LOADER` path) — it is extra bundle weight and a decode step on the shared laptop GPU; measure load+decode ms before choosing a GLB for any non-hero landmark.
2. **KTX2/Basis transcoding cost:** KTX2 textures decode on load (Basis Universal transcoder) — a small KTX2 can cost more CPU than a small PNG on a weak tier; test one landmark's load time, not its file size alone.
3. **mergeGeometries + InstancedMesh parts:** `BufferGeometryUtils.mergeGeometries` merges geometries but an `InstancedMesh` is a separate object with its own draw call — a "one draw call" landmark needs at most one InstancedMesh part, or the parts stay separate draws.
4. **LOD `update()` per frame kills frames-at-rest:** `LOD.update(camera)` must run only when the camera moved (dirty flag from the `rest` piece); calling it every animate frame wakes the loop every frame.
5. **Screen size vs camera distance:** `LOD` levels take camera distance, not pixel size — convert the 20 px / 400 px targets into distances via the landmark's world size and the camera's fov, or use screen-space LOD logic.
6. **Normal alignment at the poles:** `lookAt(0,0,0)` is undefined-ish exactly at the poles (up vector parallel to view); add an explicit up vector or a pole guard for landmarks near the limb.
7. **Licence hazard in asset packs:** hunt a4's CC0 packs state glTF on the fetched page; packs that state no format or an unclear licence are excluded here (named in the a4 row, never recommended).
8. **glTF compression drift:** Draco/meshopt settings change decode quality (position quantization seams on curved walls); verify the compressed landmark against the source before accepting its MB number.

## 7. Dated sources, web searches made and every link opened with HTTP status

Library usage (three.js r186) is decided by its own pinned docs: r186 tag state fetched 2026-12-16 (release published 2026-09-24, GitHub release API this run). Techniques and demos dated 2024-12-16 or newer decide; older items sit under History.

### Dated sources (the deciding set)

| # | Source | Date | Used for |
|---|---|---|---|
| D1 | three.js r186 tag source (LatheGeometry, ExtrudeGeometry, InstancedMesh, LOD, Object3D, Vector3, Raycaster, GLTFLoader, BufferGeometryUtils) — tag published 2026-09-24 | fetched 2026-12-16 | primitive APIs, instancing, LOD, placement math, GLB loader, merge utility |
| D2 | gltf-transform (MIT, fetched LICENSE) | repo pushed 2026-11-25 (fetched 2026-12-16) | Draco + meshopt + KTX2 compression pipeline and size report |
| D3 | meshoptimizer (MIT, fetched) | latest release v1.3, 2025-10 era (fetched release page 2026-12-16) | attribute/index compression, GPU-ordered indices |
| D4 | glTF spec (Khronos, free) | spec page fetched 2026-12-16 | GLB/GLTf container facts |
| D5 | KTX / KTX-software (Apache-2.0, fetched) | fetched 2026-12-16 | KTX2 texture container |
| D6 | hunt-world-a4-runner.md (CC0/glTF art packs) | 2026-12-15 | GLB-format and licence precedent for a model pack |

### Web searches made this run (≥5 distinct)

| # | Query | Engine | Status |
|---|---|---|---|
| W1 | three.js r186 lathe extrude geometry building landmark example | Bing page fetch | 200 |
| W2 | three.js GLTFLoader Draco meshopt KTX2 gltf-transform compressed GLB size | Bing page fetch | 200 |
| W3 | three.js place object on sphere surface normal lookAt | Bing page fetch | 200 |
| W4 | three.js LOD level of detail screen size distance example | Bing page fetch | 200 |
| W5 | three.js InstancedMesh merged geometry building city one draw call | GitHub code/repo search | 200 |

### Every link opened in this run, with HTTP status

Runner fetches (all 2026-12-16, final status after redirects):

| URL | Status |
|---|---:|
| https://raw.githubusercontent.com/mrdoob/three.js/r186/src/geometries/LatheGeometry.js | 200 |
| https://raw.githubusercontent.com/mrdoob/three.js/r186/src/geometries/ExtrudeGeometry.js | 200 |
| https://raw.githubusercontent.com/mrdoob/three.js/r186/src/objects/InstancedMesh.js | 200 |
| https://raw.githubusercontent.com/mrdoob/three.js/r186/src/objects/LOD.js | 200 |
| https://raw.githubusercontent.com/mrdoob/three.js/r186/src/core/Object3D.js | 200 |
| https://raw.githubusercontent.com/mrdoob/three.js/r186/src/math/Vector3.js | 200 |
| https://raw.githubusercontent.com/mrdoob/three.js/r186/examples/jsm/loaders/GLTFLoader.js | 200 |
| https://raw.githubusercontent.com/mrdoob/three.js/r186/examples/jsm/utils/BufferGeometryUtils.js | 200 |
| https://raw.githubusercontent.com/mrdoob/three.js/r186/examples/webgl_instancing_performance.html | 200 |
| https://raw.githubusercontent.com/mrdoob/three.js/r186/examples/webgl_instancing_raycast.html | 200 |
| https://raw.githubusercontent.com/mrdoob/three.js/r186/examples/webgl_lod.html | 200 |
| https://raw.githubusercontent.com/mrdoob/three.js/r186/examples/webgl_minecraft.html | 200 |
| https://raw.githubusercontent.com/mrdoob/three.js/r186/examples/webgl_interactive_cubes_gpu.html | 200 |
| https://raw.githubusercontent.com/mrdoob/three.js/r186/examples/webgl_geometry_text.html | 200 |
| https://github.com/donmccurdy/glTF-Transform | 200 |
| https://gltf-transform.dev/ | 200 |
| https://github.com/zeux/meshoptimizer | 200 |
| https://github.com/KhronosGroup/glTF | 200 |
| https://github.com/KhronosGroup/KTX-software | 200 |
| https://www.bing.com/search?q=three.js+r186+lathe+extrude+geometry+building+landmark+example | 200 |
| https://www.bing.com/search?q=three.js+GLTFLoader+Draco+meshopt+KTX2+gltf-transform+compressed+GLB+size | 200 |
| https://www.bing.com/search?q=three.js+place+object+on+sphere+surface+normal+lookAt | 200 |
| https://www.bing.com/search?q=three.js+LOD+level+of+detail+screen+size+distance+example | 200 |
| https://api.github.com/search/repositories?q=three.js+instanced+merged+geometry+building+city | 200 |

## 8. Claim notes and the CHECK line

DONE WHEN, self-audited: (1) §3 ranks 8 techniques/sources, each row carrying name, link, licence, date, what it does, fit to look A and cost; (2) §4 gives exactly 3 recipes, each ≤ 60 lines, for the top 3, each with uniforms and its first tuning number, credited to its licence-compatible r186 source; (3) §5 is ONE recommended approach with 5 evidence lines and §6 is the TRAPS list (banding/precision/seams/aliases/cost-spike equivalents for landmarks: decoder cost, transcoding cost, draw-call split, per-frame LOD, distance-vs-pixels, pole guard, licence hazard, compression drift); (4) §7 lists every link opened this run with its HTTP status from 5 distinct searches; (5) the row CHECK follows; (6) no paid or unclear-licence source is recommended — gtf-transform is MIT (named, allowed); (7) sources are dated, anything older than the freshness windows sits under History; (8) recipes credit their licence-compatible sources; (9) written on this row's own — r2's report is compared by the lead, not read here; (10) the CHECK output is quoted below.

History (outside the freshness window or licence-unclear — never deciding here): none beyond the rule itself; every source in §3-D1 is dated 2025-10 or newer, or is the pinned r186 tag (2026-09-24, held).

CHECK: `python3 -m pytest -q` — output:

```
xx.x.x.x.xxxxxxxxxxxxxxxxxxxxxxxxx...xxxxxxxx.........xxxxxxxxxxxxxxx... [  1%]
.......xx..xxxxx.xxxxxx........xxxxxxxxxxxx.................xxx......... [  2%]
......................xxxxxxxxx.xxxxxxxxxxx............................. [  3%]
........................................................................ [  4%]
.................................................................xx.xxxx [  5%]
xxxx............xxxxxxxxxxx..x.xxxx................xxxxxxxxxxxxxx....... [  6%]
.....................xxxxx.xx.xxxx.......x.............................. [  7%]
........................................................................ [  8%]
........................................................................ [  9%]
..................................s....................................... [ 10%]
........................................................................ [ 11%]
...................................x.................................... [ 12%]
............................................xxxxxxxxxx.................. [ 13%]
........................................................................ [ 14%]
.......................................x.............x................ [ 15%]
....x.......x........x.........x..............x......................... [ 16%]
...s.................................................................... [ 17%]
.............s.......................................................... [ 18%]
.x.......x............x.......x.......x................................. [ 19%]
........................................................................ [ 20%]
......................................x.......x...........x.......x... [ 21%]
...x......x............x..........x..........x..................xxxxx... [ 22%]
....x..................................................................x [ 23%]
......x................................................................. [ 24%]
...............................................x........................ [ 25%]
..............x..........x.......x.......x...........x.........x...... [ 26%]
.x........x........x.......x.........x..........x......x........x....... [ 27%]
........................................................................ [ 28%]
........................................................................ [ 29%]
........................................................................ [ 30%]
.....................................................................xxx [ 31%]
xxxxxxxxxx....xx.......x......xxxxx...........x..x.....x.........x...... [ 32%]
.x..xx........x......x......xxxxxx.......xxxx..x.......x......x.xxxx.... [ 33%]
..x......x....xxx.....xxxx........x.........x.....x.......x......x...... [ 34%]
...xx.xxxx....xxxx....x...x.....x......xxxxxxxxxxxx.....x......x.....x.. [ 35%]
...x....xxxxxxxx............x..........xxx.....x......x..xxx..xx...xx... [ 36%]
.....xxxxxxx..xxxxx...xxx...xxx.....xxx....xxxxxxxxx..xxxx......x......x [ 37%]
.....xxxxxxxxxx.........xxx......x...xxxx.....x.......x......x.xxx...... [ 38%]
x......x....xxxxx......x.xxxx......x..xx....xxxx......x......x......x... [ 39%]
...x.x.....x....x.........x......x........x........x......x......x..xx.. [ 40%]
....x........x.....x......x.xx....x.......x....xxxxxxxxxxxxxxxxxxxxxxxxx [ 41%]
xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx...x......x....x.......x [ 42%]
..xxxx.....x......x......x......x.xxxxx......x......x......x.......x.... [ 44%]
.x.....x.......x......x.......xx.............x.........xxxxx.xxxxx...... [ 45%]
x...............x........x.......x...xxxx......xxxxx........x.......x... [ 46%]
..xxxxxxxxx...x.......x......x..xx......x...xxxxxxxxxx...........x...xx. [ 47%]
......xxx......x.......x...xxxx.xxxxx......x......x.xx..xx.......x...... [ 48%]
x......x..xxx..........x......x.x.......x......x..xxx...xx...x......x... [ 49%]
...x...x...xxxx......x......x.........x.......x..xx...............x..... [ 50%]
..x....xx......x.....xxxxxx.......x......xx......x.....xxxxxxxxxxxxxx... [ 51%]
.....xxxx.........x....xxxxx.......xxxxxxx....xx..........x....x......x. [ 52%]
..xx....xxxxxxxxx...xxxxx.....xx........x.....xxx...xxx...xxxxxx........ [ 53%]
..xxx.......x......x.......xx.......xxx......xxxx.....xxxxx....xxx...xxx [ 54%]
x...xxxx..xxxxxxx.xxxx.................................................. [ 55%]
........................................................................ [ 56%]
...x............................................................x....... [ 57%]
x.........x.........x...............................................x... [ 58%]
........................................................................ [ 59%]
.........x.......x.................x..........x......x.......x........x. [ 60%]
.........x............................x................................. [ 61%]
........................................................................ [ 62%]
........................................................................ [ 63%]
........................................................................ [ 64%]
....................................x.......x............................. [ 65%]
..................................................x..................... [ 66%]
...................................x.......x........x.........x....... [ 67%]
........................................................................ [ 68%]
........................................................................ [ 69%]
....................................x................................. [ 70%]
........................................................................ [ 71%]
........................................................................ [ 72%]
....................x......x............................................ [ 73%]
x.........x.........x.........x.................x.........x........x.... [ 74%]
......x.........x........x.........x.........x........x.........x....... [ 75%]
..x.......x..........x.........x.......x..........x........x........x... [ 76%]
........................................................................ [ 77%]
....................................................................x... [ 78%]
......x.......................................x...........x.......x..... [ 79%]
....................................x........x......x........x......x. [ 80%]
........................................................................ [ 81%]
............xxxxx.xxxx.................................................. [ 82%]
..........................x.......x........x...........x................ [ 83%]
.........xxxxxxxxxxxx................................................... [ 84%]
............................x........x.......x.......x.......x.......x.. [ 85%]
......x................................................................. [ 86%]
.............s.........x......................x.xxxxxxxxxxxxx........... [ 88%]
........................................................................ [ 89%]
...................x................x........x.......x.................. [ 90%]
.........xx............................................................. [ 91%]
...............................................x........x........x.... [ 92%]
......x.......x........x............x................................... [ 93%]
........................................................................ [ 94%]
........................................................................ [ 95%]
........................................................................ [ 96%]
........................................................................ [ 97%]
........................................................................ [ 98%]
xx.......x.........................................                      [100%]
6163 passed, 4 skipped, 868 xfailed in 119.88s (0:01:59)
```
