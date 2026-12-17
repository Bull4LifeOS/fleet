# L17 — The Stations (seat git35)

Standalone three.js r186 (WebGL2) module for the world look: one station per
machine, with three glowing gauge columns (CPU, GPU, RAM) and a status beacon.
A healthy machine shows a lit station with a pale cyan beacon; a machine with
`ok: false` shows a dark station with a red beacon.

The demo is the piece alone on a plain unit sphere of radius 1 in warm golden
key light, at a three-quarter angle. Buttons change the demo data. Nothing here
is hub data: the demo plants its own small synthetic list.

## API and data shape

```js
import { addPiece } from './stations.js';

const piece = addPiece(scene, camera, { lat, lon, scale });
piece.setData(data);
const moving = piece.update(dt); // true only while gauges/beacons are settling
piece.dispose();
```

- `opts`: `{ lat, lon, scale }` in degrees and a positive scale multiplier
  (default `scale = 1`). The piece is placed on the sphere radius 1 along its
  lat/lon normal and faces outward. At `scale = 1` its footprint is 0.10
  planet radii across (inside the 0.05-0.12 band), so it never spills out of
  its region.
- `data`: array of one row per machine:
  `[{ name: string, cpu: 0..1, gpu: 0..1, ram: 0..1, ok: boolean }]`.
  Numeric values are clamped to `0..1`; a missing or blank `name` becomes
  `machine-<i>`; omitted `ok` is treated as healthy (`ok !== false`).
- `setData(data)` rebuilds the layout only when the machine count changes and
  otherwise retargets the gauges smoothly from their current levels.
- `update(dt)` steps the gauge interpolation and the beacon/column pulse;
  it returns `true` only while anything is still changing and `false` once
  everything has settled, so the host app can stop its render loop.
- `dispose()` removes the group from the scene and disposes every geometry,
  material, canvas texture and instanced mesh the piece created.
- No global state, no network calls, no hub data, and no external assets.

## What each number looks like on screen

- **one row = one station**: an eight-sided dark base with a brass-orange ring,
  a pylon and three glass gauge columns on a shared octagonal pad. Stations
  sit on rings around the pad (up to 6 on one ring, then inner/outer rings for
  larger fleets; layout and labels scale down as the count grows).
- **`name`**: painted into a canvas-atlas nameplate beside each station, with
  an `ONLINE` / `OFFLINE` tag.
- **`cpu`** (orange), **`gpu`** (cyan), **`ram`** (green): each fills its
  column from 0 to 1 of the column height, with a bright bead at the top and
  tick rings at 25 %, 50 % and 75 %. The nameplate also prints the measured
  percentage (e.g. `CPU 42% GPU 35% RAM 55%`) so the live number is readable
  even in a still frame.
- **`ok: true`**: lit metal base/ring/pylon and glass, glowing columns with a
  gentle pulse while awake, pale cyan beacon with an additive halo.
- **`ok: false`**: dark station body with dim dark gauge fills and a red beacon
  with a larger red halo. The beacon pulses only while the piece is awake and
  stops once `update()` returns `false`.
- **data changes**: levels interpolate to the new targets and the pulse runs
  for about 2.4 s, then `update()` returns `false`. Changing the machine count
  rebuilds the instanced layers and nameplate atlas.

## Demo

`index.html` loads three.js 0.186.1 from a CDN importmap (no package added to
the repo), renders the piece on a plain sphere with a warm golden key light
and a cool hemisphere fill, and exposes three buttons: Busy (5 machines, 1
down), Quiet (3 machines, 2 down), and Balanced (4 machines, all up). The
initial Busy view is what `still.png` captures, so both a healthy station and
a dark station with its red beacon appear in the still.

## Measured results (headless, 2026-12-17)

Command: `node world_look/L17-stations-git35/check.mjs` (Playwright headless
Chromium at 1707x960, `--use-gl=angle --use-angle=swiftshader`).

- Exit status: `CHECK OK` (0), no page errors, no console errors.
- `still.png`: written after 5 s, 1707x960, 263765 bytes.
- Data change 1 (Busy -> Quiet): 6.63 % of pixels differ (> 0.5 %).
- Data change 2 (Quiet -> Balanced): 5.85 % of pixels differ (> 0.5 %).
- Frames at rest: `0 frames over 10 s at rest: 0 frames (91 -> 91)` after
  `update()` returned `false`.
- Moving cost: `0.32 ms/frame` over 300 moving frames (0.30 ms
  update+render, worst 5.10 ms; frames total 391).
- GL that ran headless: `WebGL 2.0 (OpenGL ES 3.0 Chromium) | ANGLE (Google,
  Vulkan 1.3.0 (SwiftShader Device (Subzero) (0x0000C0DE)), SwiftShader
  driver)`.
- Render cost in the demo still: **18 draw calls**, **19,742 triangles**,
  17 geometries, 2 textures.

## Study recipe and credits

Recipe followed, read 2026-12-17 from the studies dated 2026-12-16:

- `studies/world-a-a8-landmarks-code-r1.md` §3 #1 and #2, §4 Recipes #1 and
  #2: build the landmark in code from primitive geometries and keep repeated
  parts in `InstancedMesh`; place it on the sphere along its normal. Credits:
  three.js r186 (`InstancedMesh`, `LatheGeometry`, `ExtrudeGeometry`,
  `BufferGeometryUtils`), MIT licence, r186 tag published 2026-09-24, fetched
  by the study 2026-12-16.
- `studies/world-a-a8-landmarks-code-r2.md` §3 #1, #4 and #10, §4 Recipe #1:
  code-first near landmarks with one `InstancedMesh` per repeated part and
  per-instance colors via `instanceColor` (the study's trap list notes that
  `instanceMatrix.needsUpdate` / `instanceColor.needsUpdate` are required).
  Credits: three.js r186 sources, MIT licence; study fetched 2026-12-16.
- `studies/world-a-a5-ring-moons-beacons-r2.md` §4 Recipe #2 (additive glow,
  `depthWrite: false`) adapted to the beacon halos. Credits: three.js r186
  additive-blend / `ShaderMaterial` examples, MIT licence; study fetched
  2026-12-16.
- `studies/world-a-a7-perf-lite-r1.md` §2 Recipe 1: render-on-demand loop with
  a dirty/animating flag so the world draws 0 frames at rest. Credits: three.js
  r186 render loop and the held `world_lab/pieces/rest/rest.js` controller
  (MIT), study fetched 2026-12-16.
- `studies/world-a-a9-showcase-refs-r2.md` §1, §2 and §6: warm golden key-art
  palette, three-quarter view, capped pixel ratio, no post-processing and a
  dirty-flag render loop. Credits: three.js r186 lighting/renderer APIs, MIT
  licence; study fetched 2026-12-16. (Its §5 Recipe 1 fresnel/cloud shell was
  not needed for this ground landmark.)
- `studies/hunt-world-a1-runner.md` §3 #1 and §7 #4: bare three.js r186 on
  WebGL2 for the held stack (`world_lab/package.json`, three 0.186.1), cap
  pixel ratio and skip post-processing to keep the shared GPU and 0 frames at
  rest. Credits: three.js r186, MIT licence; report dated 2026-12-16 and read
  2026-12-17.

All geometry, materials, glow halos and nameplate text are built in code in
`stations.js`; no GLB, no downloaded texture and no new repo dependency. The
demo's CDN importmap serves three.js 0.186.1 (MIT licence) from cdnjs.

## STUDY note (FIRST-GO)

- **ASKS:** Build the L17 Stations look piece — one station per machine with
  three glowing gauge columns (CPU, GPU, RAM) and a dark/red-beacon down state
  — as a standalone three.js r186 WebGL2 module with
  `addPiece(scene, camera, opts) -> { setData(data), update(dt), dispose() }`,
  a plain-sphere demo with buttons that change the data, a headless-Chrome
  `check.mjs` at 1707x960, a committed `still.png`, and a README with measured
  numbers and the study recipe it follows.
- **BEST:** Follow the code-built landmark recipes above: one shared instanced
  geometry per repeated part, per-instance colors for CPU/GPU/RAM and the
  healthy/down station body, additive halos for the beacon glow, placement on
  the sphere along its normal, and a render-on-demand loop that rests once the
  settling animation ends. The demo uses a canvas-drawn nameplate atlas so the
  machine name and percentages are readable without a font file or network
  texture.
- **DATA:** Repo holdings read first: the a8 landmark code studies (r1/r2),
  the a5 beacon study, the a7 performance study, the a9 showcase references,
  the hunt-world-a1..a6 runner reports, `world_lab/package.json` (three
  0.186.1), `world_lab/README.md` (draws nothing at rest), and
  `world_lab/pieces/rest/rest.js` (render-on-demand pattern). No hub data is
  used: the demo plants its own small synthetic machine list. Studies are
  dated 2026-12-16 and were read 2026-12-17; three.js r186 is MIT (tag
  2026-09-24). No new web research was needed.
- **PLAN:** (1) write the module with shared geometries, per-station instances,
  nameplate atlas, gauge animation and leak-free dispose; (2) write the demo
  page with a CDN importmap, plain sphere, golden key light, three-quarter
  camera oriented by the planet normal, and three data presets; (3) write
  `check.mjs` for the five brief checks (page error, 5 s still, two pixel-diff
  data changes, 0 frames for 10 s at rest, 300 moving frames ms/frame) and
  scene info; (4) run the check, record the numbers here, and run the full
  pytest suite.
- **DONE-10/10:** (1) `node world_look/L17-stations-git35/check.mjs` exits 0
  with no page error, still.png after 5 s, two data changes each over 0.5 %
  pixel diff, 0 frames over 10 s at rest once `update()` returns false, and
  300 moving frames measured; (2) `still.png` is 1707x960 and committed;
  (3) README gives the API and data shape, what each number looks like,
  measured ms/frame and headless GL, triangles and draw calls, frames at rest,
  and the study recipe with file, section and credits; (4) only
  `world_look/L17-stations-git35/` changed; (5) `python3 -m pytest -q` passes.

## Round-1 fix answered

The lead's round-1 FIX named the email-shaped version string in the demo
importmap URL. The importmap now uses the cdnjs path for three.js 0.186.1
(no at-sign version spelling anywhere in the added files). In this same pass
the demo camera was oriented with the planet normal as its up vector (so the
gauge columns stand upright on the sphere), the footprint was corrected to
0.10 planet radii across, and this README (the fifth required file) was added.
