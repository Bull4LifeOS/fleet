# L4 — labels and picking

Standalone three.js r186 (WebGL2) module for the world look: region and rocket labels
that never overlap in screen space (the lower-priority label fades on collision), and
click picking of a region by id from a spherical Voronoi of 10 fixed seed points (the
same id usable in the shader paint and on a click). Demo: the piece alone on a plain
sphere at a three-quarter angle.

## STUDY note (FIRST-GO, written before the first code edit)

- **ASKS:** Build the L4 look piece — labels that never overlap plus region picking by
  spherical Voronoi — as a standalone three.js r186 WebGL2 module with the API
  `addPiece(scene, camera, opts) -> { setData(data), update(dt), dispose() }`, a demo on
  a plain sphere, a headless-Chrome `check.mjs` at 1707x960, a committed `still.png`,
  and a README with measured numbers and the study recipe it follows.
- **BEST:** Follow `studies/world-a-a10-camera-labels-pick-r1.md` and
  `studies/world-a-a10-camera-labels-pick-r2.md` (OrbitControls change event, CSS2D/SDF
  label options, InstancedMesh instanceId picking, ray-sphere hit -> lat/long ->
  region id) and `studies/world-a-a1-planet-surface-r1.md` section 4 Recipe #1
  (10-seed spherical territories, `sdist = 1 - dot`, nearest seed = region id, used for
  both paint and pick). Render on demand from `studies/world-a-a7-perf-lite-r1.md`.
- **DATA:** Read first: `studies/world-a-a10-camera-labels-pick-r1.md` sections 3-6;
  `studies/world-a-a10-camera-labels-pick-r2.md` sections 3-6; `studies/world-a-a1-planet-surface-r1.md`
  section 4 Recipe #1; `world_lab/pieces/labels/labels.mjs` and `label-resolver/label-resolver.mjs`
  (rankLabels, boxesOverlap, MAX_LABELS 40); `world_lab/pieces/picking/picking.js`
  (Raycaster vs InstancedMesh, instanceId); `world_lab/pieces/rest/rest.js` (render on
  demand). Stack pinned in `world_lab/package.json` (`three 0.186.1`).
- **PLAN:** (1) write this STUDY note first; (2) build `labels-picking.js` with
  `addPiece`, `createOnDemandLoop`, 10 fixed seeds, screen-space label collision, and
  spherical-Voronoi picking; (3) build `index.html` with the CDN importmap for three.js
  0.186.1, plain sphere, demo data, test hooks; (4) build `check.mjs` with Playwright
  headless Chromium at 1707x960; (5) write README measured numbers and run the suite.
- **DONE-10/10:** (1) `node world_look/L4-labels-picking/check.mjs` exits 0 with no
  page error, still.png after 5 s, 0 frames over 10 s at rest, 300 moving frames timed;
  (2) still.png is 1707x960 and committed; (3) README gives API, data shape, measured
  ms/frame and GL, triangles/draw calls, rest frame count, recipe file+section and
  credits; (4) only `world_look/L4-labels-picking/` changed; (5) `python3 -m pytest -q`
  passes.

## API

```js
import { addPiece, createOnDemandLoop, regionIdAt, pickRegion, SEEDS } from './labels-picking.js';

const piece = addPiece(scene, camera, {
  lite: false,
  onInvalidate: () => loop.invalidate(),
});
piece.setData(data);        // array of label items
piece.update(dt);           // advances motion; returns true while still moving
piece.setMotion(true);      // continuous motion on/off (wakes the loop)
piece.setLite(flag);        // lite flag; returns the new flag
piece.invalidate();         // e.g. after moving the camera
piece.getStats();           // { labelCount, fadedCount, regionCount, triangles, drawCalls, ... }
piece.pickRegion(x, y, opts); // region id (0..9) or null; x,y NDC or pixels with opts.width/height
piece.dispose();            // removes meshes, disposes geometry/material/texture, clears state
```

`addPiece(scene, camera, opts)` returns `{ setData(data), update(dt), dispose() }` plus the
helpers above. Exported helpers: `regionIdAt(point, seeds?)`, `pickRegion(camera, x, y, options?, seeds?)`,
`latLonToUnit`, `parseLatLon`, `parseColor`, `SEEDS`, `REGION_COUNT`.

## Data shape

```js
[
  { id: 'rocket-1', kind: 'rocket', lat: 26, lon: 42, text: 'rocket 1', priority: 5, color: '#ffb347' },
  { id: 'unit-7', kind: 'label', lat: -6, lon: 68, text: 'unit 7', priority: 3 },
]
```

- `kind`: `region` | `rocket` | `label` (default `label`).
- `lat`, `lon`: degrees (lat clamped to [-90, 90]); `at: {lat, lon}` and `pos: {lat, lon}`
  are also accepted.
- `text`: label text (defaults to `id` or `kind`).
- `priority`: higher wins collisions (default: region 10, rocket 5, label 1).
- `color`: 24-bit number or CSS colour string.
- Region labels for the 10 fixed Voronoi seeds are always present; data items are added on top.
- Items without a finite lat/lon are counted as `dropped`.

## Measured performance

- Headless GL (check.mjs, SwiftShader): `WebGL 2.0 (OpenGL ES 3.0 Chromium) | ANGLE (Google, Vulkan 1.3.0 (SwiftShader Device (Subzero) (0x0000C0DE)), SwiftShader driver)`.
- Moving: 300 frames in 497.2 ms = **1.657 ms/frame**.
- Triangles: **828**. Draw calls: **24**.
- Frames at rest over 10 s: **0**.
- still.png: 1707x960, 96751 bytes (committed).

## Study recipe followed

- `studies/world-a-a1-planet-surface-r1.md` section 4 Recipe #1 — 10-seed spherical
  territories: `sdist = 1 - dot`, nearest seed = region id (used for both the shader paint
  concept and the CPU pick). Credit: sphericalvoronoi/sphericalvoronoi (MIT).
- `studies/world-a-a10-camera-labels-pick-r1.md` sections 3-6 — OrbitControls change
  event, CSS2D projection, InstancedMesh instanceId picking, pointer-events pass-through.
- `studies/world-a-a10-camera-labels-pick-r2.md` sections 3-6 — troika SDF text depth test,
  rankLabels/label-resolver declutter, ray-sphere hit -> lat/long -> region id.
- `studies/world-a-a7-perf-lite-r1.md` sections 2-3 — render on demand, 0 frames at rest.
- three.js r186 (MIT) sources: Raycaster.js, Vector3.js, MeshBasicMaterial.js,
  PlaneGeometry.js, SphereGeometry.js, CanvasTexture.

## Credits / licences

- three.js r186 — MIT (https://github.com/mrdoob/three.js).
- sphericalvoronoi/sphericalvoronoi — MIT (nearest-seed partition concept).
- troika-three-text — MIT (label technique reference only; this module uses canvas textures).
- All code in this folder is original, MIT-licensed, no paid or unclear-licence sources.
