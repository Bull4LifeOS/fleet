# L10 — the launch pad

Standalone three.js r186 (WebGL2) module for the world look: a raised hex launch pad
with a lit ring, a lattice gantry tower, and N docking slots that light when filled.
Demo: the piece alone on a plain sphere at a three-quarter angle in warm golden key
light. Nothing here is hub data: the demo plants its own small data list.

## STUDY note (FIRST-GO, written before the first code edit)

- **ASKS:** Build the L10 look piece — a raised hex pad with a lit ring, a gantry tower,
  and N docking slots that light when filled, data `{slots, filled, red}`, a red slot
  blinking only while awake — as a standalone three.js r186 WebGL2 module with the API
  `addPiece(scene, camera, opts) -> { setData(data), update(dt), dispose() }`, a demo on
  a plain sphere, a headless-Chrome `check.mjs` at 1707x960, a committed `still.png`,
  and a README with measured numbers and the study recipe it follows.
- **BEST:** Follow `studies/world-a-a8-landmarks-code-r1.md` §5 (recommended approach):
  build the landmark code-first from r186 primitives, merge static parts where it pays,
  keep repeated parts (ring segments, docking slots) as one `InstancedMesh` per part,
  and place the piece once at `normal * radius` with `lookAt`/quaternion alignment, no
  per-frame matrix math. A launch pad maps to r1's primitive families: the hex pad is a
  6-segment `CylinderGeometry` prism, the gantry is one `InstancedMesh` of box struts,
  the lit ring and docking slots are `InstancedMesh` parts coloured by `setColorAt`.
  Use r1 §4 Recipe #2's normal * radius placement. Emissive/glow follows the additive
  fresnel/halo idea of `studies/world-a-a9-showcase-refs-r2.md` §4 (no post-processing).
  Zero frames at rest follows `studies/world-a-a7-perf-lite-r1.md` §2 Recipe 1 (render
  on demand: `update(dt)` returns true only while the red-slot blink window is awake).
- **DATA:** Read first: `studies/world-a-a8-landmarks-code-r1.md` §3 #1/#2/#4/#5, §4
  Recipes #1/#2/#3, §5, §6 TRAPS; `studies/world-a-a8-landmarks-code-r2.md` §3–§6;
  `studies/world-a-a9-showcase-refs-r1.md` and `-r2.md` (warm golden key light, additive
  glow without post, ACES tone mapping); `studies/world-a-a7-perf-lite-r1.md` §2 Recipe
  1 (render-on-demand loop); `studies/hunt-world-a1-runner.md` (three.js r186 on WebGL2,
  pinned `three 0.186.1` in `world_lab/package.json`); `studies/world-a-a2-atmosphere-light-r2.md`
  and `world-a-a5-ring-moons-beacons-r2.md` (sodium/gold emissive palette, additive
  halo, traps); siblings `world_look/L1-clouds-storms/` and `L7-belt-moons-beacons/`
  README/check patterns. No hub data; synthetic presets only.
- **PLAN:** (1) write this STUDY note first; (2) build `launch-pad.js` with `addPiece`,
  `latLonToUnit`, `parsePadData`, raised hex pad, segmented lit ring + additive halo,
  instanced lattice gantry with beacon, instanced docking slots with per-slot state
  (filled gold, red blinking only in the awake window, empty dark), and leak-free
  `dispose()`; (3) build `index.html` with the CDN importmap for three.js 0.186.1, plain
  sphere at a three-quarter angle, three preset buttons, on-demand loop and test hooks;
  (4) build `check.mjs` with Playwright headless Chromium at 1707x960 checking no page
  error, still.png after 5 s, two data changes each >0.5% pixel diff, 0 frames over 10 s
  at rest once update() returns false, 300 moving frames ms/frame, plus API self-checks;
  (5) record measured numbers here and run the full pytest suite.
- **DONE-10/10:** (1) `node world_look/L10-launch-pad-git18/check.mjs` exits 0 with no
  page error, still.png after 5 s, two data changes each >0.5% pixel diff, 0 frames over
  10 s at rest, 300 moving frames timed; (2) still.png is 1707x960 and committed;
  (3) README gives API, data shape, what each number looks like, measured ms/frame and
  GL, triangles/draw calls, rest frame count, recipe file+section and credits; (4) only
  `world_look/L10-launch-pad-git18/` changed (five files); (5) `python3 -m pytest -q`
  passes.

## What it builds

- **Raised hex pad:** two stacked 6-sided prisms (a wider dark base skirt and a lighter
  metal deck) lifted above the sphere surface, with radial deck ribs, a central glowing
  hex landing mark, and an additive ground glow whose strength follows the fill share.
- **Lit ring:** a dark torus track carrying 48 instanced arc segments. Lit segments show
  the fill share (`filled / slots`): gold for healthy filled slots, red for the red
  share; unlit segments stay dark. An additive halo torus glows with the fill share and
  pulses only while awake.
- **Gantry tower:** one `InstancedMesh` of boxes builds four lattice legs, horizontal
  rings, diagonal cross-braces, a top platform, a crane arm over the pad, a hanging
  cable with claw, and an antenna mast; a small beacon sits on top.
- **Docking slots:** N instanced hex socket bases around the pad, N instanced lamps, and
  N additive halo spheres. The first `filled - red` slots light gold, the last `red`
  filled slots are red (blinking only while awake, then steady dim red), and the rest
  stay dark.

## API

```js
import { addPiece, latLonToUnit, parsePadData } from './launch-pad.js';

const piece = addPiece(scene, camera, { lat: 0, lon: 0, scale: 1 });
piece.setData({ slots: 5, filled: 2, red: 0 }); // replaces the shown numbers
piece.update(dt);   // advances blink while awake; true only while still moving
piece.dispose();    // removes meshes and disposes geometries/materials
```

`addPiece(scene, camera, opts)` accepts `{ lat, lon, scale }` (degrees, default 0;
scale default 1) and returns `{ setData(data), update(dt), dispose(), getStats() }`.
The piece sits on a unit-radius planet at `lat`/`lon`, oriented along the surface
normal, and is sized about 0.10 across in local planet radii times `scale`.

## Data shape

```js
{ slots: 5, filled: 2, red: 0 }
```

- `slots`: total docking slots (integer, clamped 0..256 for memory safety). Each slot
  is one hex socket with a lamp around the pad.
- `filled`: occupied/lit slots (integer, clamped 0..`slots`). The first `filled - red`
  slots light gold; these drive the lit share of the ring.
- `red`: red/fault slots among the filled slots (integer, clamped 0..`filled`). Red
  slots blink only while the piece is awake (a 2.4 s window opened by `setData` when
  `red > 0`); after the window they hold a steady dim red and `update(dt)` returns
  false so the app rests at 0 frames.
- Non-finite or missing fields sanitize to 0; `setData` accepts numeric strings.

## Study recipe followed

This piece follows the ranked recipes of the look studies on main:

- **Code-first landmark with instanced repeated parts** —
  `studies/world-a-a8-landmarks-code-r1.md` §5 (THE ONE recommended approach,
  evidence lines 1-2 and 4) with §4 Recipe #2 (place on sphere: `position =
  normal * radius`, orient along the surface normal, baked once at placement,
  never per frame) and the §3 technique #1/#2 columns (primitive families +
  one `InstancedMesh` per repeated part). Credit (MIT): three.js r186
  `src/core/Object3D.js`, `src/math/Vector3.js` (r186 tag, fetched 2026-12-16
  by that study). The pad is a 6-segment `CylinderGeometry` prism pair; the
  gantry is one `InstancedMesh` of box struts; the 48 ring segments and the N
  docking sockets/lamps/halos are `InstancedMesh` parts coloured by
  `setColorAt`, so the piece is 12 draw calls at any slot count.
- **Additive glow without post-processing; warm golden key-art light** —
  `studies/world-a-a9-showcase-refs-r2.md` §4 (ranked showcase sources, ranks
  1-5, all MIT: credited in that file) and
  `studies/world-a-a2-atmosphere-light-r2.md` (warm key + cool fill + rim):
  `MeshBasicMaterial` with `toneMapped: false`, `AdditiveBlending`,
  `depthWrite: false`, and a small radial-falloff `ShaderMaterial` for the
  ground glow, under the demo's ACES tone mapping and golden key light.
- **0 frames at rest (render on demand)** — `studies/world-a-a7-perf-lite-r1.md`
  §2 Recipe 1 (Render-on-Demand Loop Controller, credit in that file):
  `update(dt)` returns true only while the red-slot blink window is awake
  (2.4 s after a `setData` with `red > 0`), so the app's loop stops and the
  world rests at 0 frames.
- Its traps were applied verbatim from §6 of the a8-r1 report (placement baked
  once; parts stay separate draws, no per-frame matrix math; no LOD `update()`
  per frame — this piece has no LOD level switch because it is always seen
  close).

## Measured

From `node world_look/L10-launch-pad-git18/check.mjs` (run 2026-12-17), serving
this folder on localhost and opening `index.html` in headless Chromium
(Playwright) at 1707x960:

- **GL:** WebGL 2.0 (OpenGL ES 3.0 Chromium) — ANGLE (Google, Vulkan 1.3.0
  (SwiftShader Device (Subzero) (0x0000C0DE)), SwiftShader driver). The
  headless run therefore uses the software GL, not a laptop's discrete GPU;
  the lead's laptop rerun may differ.
- **ms per frame while moving:** 0.11 ms/frame over 300 moving frames
  (0.10 ms of update+render per frame, worst single frame 4.20 ms; the worst
  frame is the first slot-rebuild after a data change).
- **Triangles / draw calls:** the piece is 4418 triangles in 12 draw calls
  (scene total 13 calls / 16514 triangles incl. the demo's plain sphere and
  lights); draw calls do not grow with the slot count because every slot part
  is one `InstancedMesh`.
- **Frames at rest:** 0 frames over 10 s once `update()` returned false
  (frame counter 57 -> 57); the red-slot blink settles after its 2.4 s window.
- **still.png:** 1707x960, written after 5 s, committed.
- **Pixel diff:** each of the two data changes moves 8.75 % and 8.83 % of the
  pixels (> 0.5 % required), so every shown number is visibly on screen.

## Check

```sh
node world_look/L10-launch-pad-git18/check.mjs
```

It serves this folder on localhost, opens `index.html` in headless Chromium (Playwright)
at 1707x960, and checks: no page error, `still.png` written after 5 s at 1707x960, two
data changes each differing by more than 0.5% of pixels, 0 frames over 10 s at rest
once `update()` returns false, ms per frame over 300 moving frames, and API self-checks.
