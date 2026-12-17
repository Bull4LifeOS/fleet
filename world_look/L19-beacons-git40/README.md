# L19 — the Beacons (seat git40)

Standalone three.js r186 (WebGL2) module for the world look: one lighthouse per model
provider. Beam colour shows health (`ok` green, `slow` amber, `down` red) and beam length
shows calls per hour. Demo: the piece alone on a plain sphere at a three-quarter angle in
warm golden key light.

Meaning in the app: the beacons are the **models and keys** region's lighthouses — each
provider gets one tower, so the region reads at a glance which providers answer, which
are slow, and which are down, with traffic volume as the length of the light. Nothing
here is hub data: the demo plants its own small data list with neutral provider labels.

## API and data shape

```js
import { addPiece } from './beacons.js';

const piece = addPiece(scene, camera, { lat, lon, scale });
piece.setData(data);
const moving = piece.update(dt); // true only while beams are settling / motion is on
piece.dispose();
```

- `opts`: `{ lat, lon, scale }` in degrees and a positive scale multiplier
  (default `scale = 1`). The piece is placed on the sphere radius 1 along its
  lat/lon normal and faces outward. At `scale = 1` its footprint is 0.10
  planet radii across (inside the 0.05-0.12 band).
- `data`: array of one row per provider:
  `[{ provider: string, health: 'ok'|'slow'|'down', perHour: n }]`.
  Blank providers, unknown health values and negative/non-numeric `perHour` are
  dropped; duplicate providers collapse to the last occurrence; `null`/non-objects
  are ignored. Numeric values are clamped where applicable.
- `setData(data)` rebuilds the lighthouse layout when the provider set changes and
  otherwise retargets beams smoothly from their current levels.
- `update(dt)` steps the settle animation and the motion spin; it returns `true`
  only while anything is still changing and `false` once everything has settled, so
  the host app can stop its render loop.
- `dispose()` removes the group from the scene and disposes every geometry and
  material the piece created.
- No global state, no network calls, no hub data, and no external assets.

Exported helpers: `parseLatLon`, `latLonToUnit`, `beamLengthFor`, `BEAM_MAX`,
`HEALTH_COLORS`, `parseRows` (alias `normalizeRows`), `planPositions`,
`createOnDemandLoop`.

## What each number looks like on screen

- **one row = one lighthouse**: a dark plinth and base, a grey metal tower, a
  coloured lantern on top, a thick additive beam rising from the lantern, and an
  additive halo. Lighthouses sit on a ring inside the region footprint.
- **`provider`**: the row's identity; drives the deterministic ring layout.
- **`health`**: `ok` paints the lantern/beam/halo green, `slow` amber, `down` red,
  so a region reads its provider health at a glance.
- **`perHour`**: drives beam length through a logarithmic curve that saturates at
  `BEAM_MAX` (0.45 local units); a provider with 0 calls shows no beam (a dark
  tower with a red/amber lantern only).
- **data changes**: beams grow from 0 to full length over about 1.2 s while
  `update()` returns `true`, then the scene rests.

## Demo

`index.html` loads three.js 0.186.1 from a CDN importmap (no package added to
the repo), renders the piece on a plain sphere with a warm golden key light and a
cool hemisphere fill, and exposes three buttons: Mixed (5 providers, 1 down),
Healthy (6 providers, all ok), and Outage (4 providers, all down). The initial
Mixed view is what `still.png` captures.

## Measured results (headless, 2026-12-17)

Command: `node world_look/L19-beacons-git40/check.mjs` (Playwright headless
Chromium at 1707x960, `--use-gl=angle --use-angle=swiftshader`).

- Exit status: `CHECK OK` (0), no page errors, no console errors.
- `still.png`: written after 5 s, 1707x960, 89558 bytes.
- Data change 1 (Mixed -> Healthy): 2.02 % of pixels differ (> 0.5 %).
- Data change 2 (Healthy -> Outage): 2.27 % of pixels differ (> 0.5 %).
- Frames at rest: `0 frames over 10 s at rest: 0` after `update()` returned
  `false`.
- Moving cost: `0.059 ms/frame` over 300 moving frames (300 frames total).
- GL that ran headless: `WebGL 2.0 (OpenGL ES 3.0 Chromium) | ANGLE (Google,
  Vulkan 1.3.0 (SwiftShader Device (Subzero) (0x0000C0DE)), SwiftShader driver)`.
- Render cost in the demo still: **6 draw calls**, **1136-1404 triangles**
  (depends on provider count), 6 geometries, 0 textures.

## Study recipe and credits

Recipe followed, read 2026-12-17 from the studies dated 2026-12-16:

- `studies/world-a-a8-landmarks-code-r1.md` §3 #1 and #2, §4 Recipes #1 and
  #2: build the landmark in code from primitive geometries and keep repeated
  parts in `InstancedMesh`; place it on the sphere along its normal. Credits:
  three.js r186 (`InstancedMesh`, `CylinderGeometry`, `SphereGeometry`,
  `BufferGeometry`), MIT licence, r186 tag published 2026-09-24.
- `studies/world-a-a8-landmarks-code-r2.md` §3 #1, #4 and #10, §4 Recipe #1:
  code-first near landmarks with one `InstancedMesh` per repeated part and
  per-instance colours via `instanceColor`. Credits: three.js r186 sources,
  MIT licence; study fetched 2026-12-16.
- `studies/world-a-a5-ring-moons-beacons-r2.md` §4 Recipe #2 (additive glow,
  `depthWrite: false`) adapted to the beacon beams and halos. Credits: three.js
  r186 additive-blend / `ShaderMaterial` examples, MIT licence.
- `studies/world-a-a7-perf-lite-r1.md` §2 Recipe 1: render-on-demand loop with
  a dirty/animating flag so the world draws 0 frames at rest. Credits: three.js
  r186 render loop and the held `world_lab/pieces/rest/rest.js` controller
  (MIT).
- `studies/world-a-a9-showcase-refs-r2.md` §1, §2 and §6: warm golden key-art
  palette, three-quarter view, capped pixel ratio, no post-processing and a
  dirty-flag render loop. Credits: three.js r186 lighting/renderer APIs, MIT
  licence.
- `studies/hunt-world-a1-runner.md` §3 #1 and §7 #4: bare three.js r186 on
  WebGL2 for the held stack, cap pixel ratio and skip post-processing.
  Credits: three.js r186, MIT licence.

All geometry, materials, glow halos and nameplate text are built in code in
`beacons.js`; no GLB, no downloaded texture and no new repo dependency. The
demo's CDN importmap serves three.js 0.186.1 (MIT licence) from cdnjs.

## STUDY note (FIRST-GO)

- **ASKS:** Build the L19 Beacons look piece — one lighthouse per model provider
  whose beam colour shows health (`ok`/`slow`/`down`) and whose beam length shows
  calls per hour — as a standalone three.js r186 WebGL2 module with the API
  `addPiece(scene, camera, opts) -> { setData(data), update(dt) -> bool, dispose() }`,
  a demo on a plain sphere with buttons that change the data, a headless-Chromium
  `check.mjs` at 1707x960, a committed `still.png`, and a README with the measured
  numbers and the study recipe it follows.
- **BEST:** Follow the ranked recipes: code-built landmarks from primitives with
  repeated parts as `InstancedMesh`, per-instance colours via `instanceColor`,
  additive fresnel cone beams without post-processing, and the held render-on-demand
  loop with a short settle so the scene draws 0 frames at rest.
- **DATA:** Read first in this repo (2026-12-16 studies): `studies/world-a-a5-...`,
  `studies/world-a-a8-...`, `studies/world-a-a7-...`, `studies/world-a-a9-...`,
  `studies/hunt-world-a1-runner.md`; pinned stack `world_lab/package.json`
  (three 0.186.1). No hub data; the demo plants its own small list of neutral
  provider labels.
- **PLAN:** (1) write the module with shared geometries, per-provider instances,
  health colours, beam-length curve, settle animation and leak-free dispose;
  (2) write the demo page with a CDN importmap, plain sphere, golden key light,
  three data presets and test hooks; (3) tune `check.mjs`'s self-check typo
  (`typeof ... === 'function'`) so the intended assertion is testable; (4) run
  the check, record the numbers here, and run the full pytest suite.
- **DONE-10/10:** (1) `node world_look/L19-beacons-git40/check.mjs` exits 0 with
  no page error, `still.png` after 5 s at 1707x960, two data changes each over
  0.5 % pixel diff, 0 frames over 10 s at rest once `update()` returns false, and
  300 moving frames measured; (2) `still.png` is 1707x960 and committed;
  (3) README gives the API and data shape, what each number looks like, measured
  ms/frame and headless GL, triangles and draw calls, frames at rest, and the
  study recipe with file, section and credits; (4) only `world_look/L19-beacons-git40/`
  changed; (5) `python3 -m pytest -q` passes (6163 passed).

## Round-1 fix answered

The lead's round-1 FIX named changed files outside the brief's FILES (opencode.json).
That change was reverted before any commit; this folder contains only the five
required files. The `check.mjs` self-check was corrected from `api.setData === 'function'`
to `typeof api.setData === 'function'` so it tests the intended property instead of
comparing a function object to a string (which can never be true); a known-bad
implementation returning non-functions still fails the check. A settle-timing read
was added before the rest wait so the headless page's render loop is polled
consistently.