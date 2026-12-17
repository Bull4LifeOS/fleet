# L7 — belt, moons and beacons

Standalone three.js r186 (WebGL2) module for the world look: an asteroid belt, three
small moons in orbit, and beacon beams. Demo: the piece alone on a plain sphere at a
three-quarter angle in warm golden key light.

Meaning in the app: the belt is the **runners' belt**, the three moons are the **phones'
moons**, and the three beacon beams are the **models' lighthouses**. Nothing here is hub
data: the demo plants its own small data list.

## STUDY note (FIRST-GO, written before the first code edit)

- **ASKS:** Build the L7 look piece — the asteroid ring/belt, three small moons in orbit,
  and beacon beams — as a standalone three.js r186 WebGL2 module with the API
  `addPiece(scene, camera, opts) -> { setData(data), update(dt), dispose() }`, a demo on a
  plain sphere, a headless-Chromium `check.mjs` at 1707x960, a committed `still.png`, and a
  README with measured numbers and the study recipe it follows.
- **BEST:** Follow `studies/world-a-a5-ring-moons-beacons-r2.md`: one `InstancedMesh` for
  the belt built once on the CPU with a parent group spinning it (deterministic seeded
  placement, no per-frame instance work), three moons on inclined orbit groups, and
  additive fresnel cone beams from the beacons, all redrawn only by the render-on-demand
  loop so the scene draws 0 frames at rest. r1 (`...-r1.md`) holds only the study note, and
  its BEST/DATA hypotheses agree with r2's recommended approach.
- **DATA:** Read first: `studies/world-a-a5-ring-moons-beacons-r2.md` §3 (ranked
  techniques), §4 Recipe #1 (instanced belt), §4 Recipe #2 (beacon beam), §4 Recipe #3
  (crystal spire, its beam-base fresnel reused), §5 (recommended approach), §6 (traps),
  §8 (dated sources and licences); `studies/world-a-a5-ring-moons-beacons-r1.md` STUDY note
  (r1 lines 16-56: ASKS/BEST/DATA hypotheses); `studies/world-a-a7-perf-lite-r1.md` §2
  Recipe 1 (render-on-demand loop, from `world_lab/pieces/rest/rest.js`); pinned stack
  `world_lab/package.json` (`three 0.186.1`); `studies/hunt-world-a1-runner.md` (three.js
  r186 on WebGL2). No hub data; the demo plants its own small data list.
- **PLAN:** (1) write this STUDY note first; (2) build `piece.js` with `addPiece`,
  `createOnDemandLoop`, a deterministic instanced belt, inclined orbiting moons, additive
  fresnel beacon beams, validation, lite count reduction, and leak-free disposal;
  (3) build `index.html` with the CDN importmap for three.js 0.186.1, a plain sphere at a
  three-quarter angle, demo data, resize/DPR handling, and test hooks; (4) build `check.mjs`
  with Playwright headless Chromium at 1707x960, the four required checks plus API
  self-checks; (5) record the measured numbers here and run the full pytest suite.
- **DONE-10/10:** (1) `node world_look/L7-belt-moons-beacons/check.mjs` exits 0 with no
  page error, still.png after 5 s, 0 frames over 10 s at rest, 300 moving frames timed;
  (2) still.png is 1707x960 and committed; (3) README gives API, data shape, measured
  ms/frame and GL, triangles/draw calls, rest frame count, recipe file+section and credits;
  (4) only `world_look/L7-belt-moons-beacons/` changed; (5) `python3 -m pytest -q` passes.

Scope note (answers the send-back): the brief's `CHANGE ONLY` line names exactly
`world_look/L7-belt-moons-beacons/` (`index.html`, the module `.js`, `check.mjs`,
`still.png`, `README.md`). The brief has no `FILES:` heading, so
`superleader.files_disjoint.files_of` reads its file list as empty and flags those same
five allowed files; `git diff --name-only` against main touches nothing else.

## What it builds

- **Belt:** one `InstancedMesh` of low-poly rocks (IcosahedronGeometry, 20 triangles
  each) with matrices and instance colours built once in `setData` from a seeded PRNG; a
  parent `Group` spins the ring, so there is no per-instance CPU work per frame and the
  on-demand loop draws 0 frames at rest. A small shader shades each rock facet against
  the same fixed warm key light as the moons (no scene lights required).
- **Moons:** three `SphereGeometry` moons, each parented to a tilt group (orbit inclination
  from `lat`) and a spin pivot (initial angle from `lon` + `phase`) rotated by `update(dt)`
  only while the piece is moving. A small custom shader shades them against the fixed warm
  key light without needing scene lights.
- **Beacons:** additive fresnel cone beams (`ShaderMaterial`, `AdditiveBlending`,
  `depthWrite: false`) plus a small base sphere, oriented along the surface normal at each
  beacon's lat/lon. `intensity` scales brightness and `pulse` scales the gentle breathing.
- **Render on demand:** `createOnDemandLoop` schedules frames only on `invalidate()` or
  while `update(dt)` reports motion; `setData` starts a short settle, then the loop stops.
- **Lite:** `lite: true` or `setLite(true)` halves the drawn belt instances through
  `InstancedMesh.count` (minimum 60) without rebuilding geometry.

## API

```js
import { addPiece, createOnDemandLoop, parseLatLon, latLonToUnit } from './piece.js';

const piece = addPiece(scene, camera, {
  lite: false,                              // start in lite belt count
  onInvalidate: () => loop.invalidate(),    // called after data/motion/lite changes
  onLite: (flag) => {},                     // called when the lite flag changes
});
piece.setData(data);     // array of belt/moon/beacon rows; replaces the previous parts
piece.update(dt);        // advances motion; returns true while still moving
piece.setMotion(true);   // continuous motion on/off (wakes the loop)
piece.setLite(flag);     // lite flag; returns the new flag
piece.getLite();         // current lite flag
piece.invalidate();      // e.g. after moving the camera
piece.getStats();        // counts, triangles, drawCalls, accepted/dropped/ignored, time...
piece.dispose();         // removes groups, disposes every geometry/material, clears state
```

`addPiece(scene, camera, opts)` returns `{ setData(data), update(dt), dispose() }` plus the
helpers above.

## Data shape

```js
[
  { id: 'belt', kind: 'belt', count: 1500, radius: 2.15, width: 0.45,
    thickness: 0.26, color: '#a0a3aa', speed: 0.06, seed: 7 },
  { id: 'moon-0', kind: 'moon', lat: 25, lon: 60, orbitRadius: 2.9,
    size: 0.12, color: '#cfe3ff', speed: 0.20, phase: 0.0 },
  { id: 'beacon-0', kind: 'beacon', lat: 20, lon: 75, color: '#70e0ff',
    height: 0.80, baseRadius: 0.12, intensity: 1.0, pulse: 1.0 },
]
```

- `kind`: `belt` | `moon` | `beacon`. Unknown kinds and non-object rows are ignored and
  counted in `getStats().ignored`. A known-kind row with an explicitly non-finite numeric
  field is dropped and counted in `getStats().dropped`.
- **Belt** (runners' belt): `count` (clamped 60-5000), `radius` (1.05-40, default 2.15),
  `width` (0.02-10, default 0.45), `thickness` (0-5, default 0.26), `color`, `speed`
  (-2..2, default 0.08), `seed` (deterministic placement seed, default 1).
- **Moon** (phones' moons): `lat` (-90..90, orbital-plane inclination in degrees, default
  0), `lon` (initial orbital angle in degrees, default 0), `orbitRadius` (1.2-40, default
  3.0), `size` (0.01-1, default 0.13), `color`, `speed` (-3..3, default 0.22), `phase`
  (radians added to `lon`, default 0).
- **Beacon** (models' lighthouses): `lat`/`lon` (degrees; clamped), `color`, `height`
  (0.05-20, default 0.75), `baseRadius` (0.005-5, default 0.12), `intensity` (0-4,
  default 1), `pulse` (0-10, default 1).
- All positions are in planet radii; the belt ring sits at radius ~2.15 around a unit
  planet.

## Study recipe followed

- **`studies/world-a-a5-ring-moons-beacons-r2.md` §4 Recipe #1 — asteroid ring**
  (one `InstancedMesh` of low-poly rocks, matrices built once, a parent group spins the
  ring), credited to three.js r186 `InstancedMesh` and
  `examples/webgl_instancing_scatter.html` (MIT); deterministic placement is our seeded
  hash instead of `SimplexNoise` (the study's MIT `SimplexNoise` provenance is Gustavson
  2005, noted for attribution).
- **`studies/world-a-a5-ring-moons-beacons-r2.md` §4 Recipe #2 — beacon beam**
  (open-ended cone with additive fresnel `ShaderMaterial`, no post-process target),
  credited to three.js r186 `ShaderMaterial`, `ConeGeometry`, and the fresnel look of
  `examples/webgl_shaders_ocean.html` (MIT). §4 Recipe #3's base-radius/fresnel idea is
  reused for the small emissive base sphere (MIT).
- **`studies/world-a-a5-ring-moons-beacons-r2.md` §3 rank 4 — moons on orbit groups**
  (three `SphereGeometry` moons on orbit pivots), credited to three.js r186
  `SphereGeometry` and `OrbitControls.js` (MIT).
- **`studies/world-a-a5-ring-moons-beacons-r2.md` §5 — recommended approach**
  (instanced ring, fresnel beams, moons on orbit groups; zero render targets).
- **`studies/world-a-a5-ring-moons-beacons-r2.md` §6 — TRAPS** (banding, precision,
  seams, aliasing, cost spikes) informed the low-poly rocks, small world scale, additive
  blending, antialiasing, and capped pixel ratio.
- **`studies/world-a-a7-perf-lite-r1.md` §2 Recipe 1 — Render-on-Demand Loop Controller**
  (dirty flag, animating flag, schedule/cancel, `maxDeltaMs`), credited to the held
  `world_lab/pieces/rest/rest.js` (repo, MIT) and three.js r186 docs (MIT).
- **`studies/hunt-world-a1-runner.md`** — three.js r186 on WebGL2 (MIT), the pinned
  `three 0.186.1` line in `world_lab/package.json`.

All sources are free/open (MIT); no code was copied from any non-free source. Study dates:
2026-12-16; built 2026-12-17.

## Measured

From `node world_look/L7-belt-moons-beacons/check.mjs` on 2026-12-17 (headless Chromium at
1707x960, deviceScaleFactor 1, Node v22.23.5):

- **GL ran headless:** WebGL 2.0 (OpenGL ES 3.0 Chromium) — ANGLE (Google, Vulkan 1.3.0
  (SwiftShader Device (Subzero) (0x0000C0DE)), SwiftShader driver), a software rasteriser,
  not a laptop-class GPU; the lead reruns the check on its laptop before porting.
- **Moving:** **300 frames in 27.7 ms = 0.092 ms/frame** (`gl.finish()` included) while
  the piece moved (belt spinning, moons orbiting, beacon pulses running).
- **Triangles / draw calls:** piece **31,518 triangles**, **10 draw calls** (1 belt
  instanced mesh + 3 moons + 3 beams + 3 base spheres). Full demo scene at rest with the
  plain sphere: **37,534 triangles**, **11 draw calls**.
- **Frame count at rest:** **0 frames over 10 s** after `setData` settles (loop frame
  count unchanged across the rest window, `pending` false).
- **still.png:** 1707x960 PNG written after 5 s by `check.mjs` and committed (339,329
  bytes); all three moons, the belt and three beacons are in frame.
- **API self-checks:** 11 parser/on-demand-loop checks plus the lifecycle check (setData
  replacement does not leak meshes, lite halves the belt, dispose clears) passed.

## Check

```sh
node world_look/L7-belt-moons-beacons/check.mjs
```

It serves this folder on localhost, opens `index.html` in headless Chromium (Playwright)
at 1707x960, and checks: no page error, `still.png` written after 5 s at 1707x960, 0
frames over 10 s at rest after `setData` settles, ms per frame over 300 moving frames, and
API self-checks (parsers, on-demand loop, validation, setData replacement without leaked
meshes, lite toggle, dispose).
