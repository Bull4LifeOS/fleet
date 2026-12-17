# L15 — the Vault hologram

Standalone three.js r186 (WebGL2) module for the world look: a code-built vault building on
the surface of a unit planet with a floating cyan hologram above its roof. The hologram is a
candle chart (up to 96 candles) plus a gain line and a live readout of the gain percent and
candle count. Data is `{ candles: [{o, h, l, c}], gainPct }`; the demo plants SYNTHETIC
candles only (a seeded random walk around a synthetic index level), never real prices and
never fund figures.

Meaning in the app: the vault is the value store; the hologram shows the synthetic candle
series and the gain percent so the number is visible on screen instead of being decoration.

## STUDY note (FIRST-GO, written before the first code edit)

- **ASKS:** Build the L15 look piece — a vault building with a floating hologram of a candle
  chart (up to 96 candles) and a gain line — as a standalone three.js r186 WebGL2 module with
  the API `addPiece(scene, camera, opts) -> { setData(data), update(dt), dispose() }`, placed
  at one point on a radius-1 planet (`opts {lat, lon, scale}`, about 0.05–0.12 across), a
  demo alone on a plain sphere with buttons that change the data, a headless-Chromium
  `check.mjs` at 1707x960 (no page error, `still.png` after 5 s, two data changes each with a
  pixel diff over 0.5 %, 0 frames over 10 s at rest once `update()` returns false, ms per
  frame over 300 moving frames), a committed `still.png`, and a README with measured numbers
  and the study recipe it follows. No real prices, no fund figures, no hub data.
- **BEST:** Build the vault in code from three.js r186 primitives (boxes, cylinders, torus,
  instanced spokes/pilasters) following `studies/world-a-a8-landmarks-code-r2.md` §3 rank 1
  and §4 Recipe #1 (InstancedMesh + programmatic geometry, one draw call per repeated part;
  credited to three.js r186, MIT) and place/orient it along the sphere normal per
  `studies/world-a-a8-landmarks-code-r1.md` §4 Recipe #2 (credited to the same MIT study).
  The hologram panel, candles, gain ribbon and beam are additive emissive shaders/lines in
  the warm-gold key-art palette of `studies/world-a-a9-showcase-refs-r1.md` §4 Recipe #2
  (StarKnightt/tiny-planet, MIT) and `studies/world-a-a9-showcase-refs-r2.md` §4 Recipe 1
  (mohnasr137/earth-3d, MIT; `depthWrite: false`, additive blending, golden `0xf5c870` rim,
  cyan/teal hologram contrast). Render-on-demand loop follows
  `studies/world-a-a7-perf-lite-r1.md` §2 Recipe 1 and the held
  `world_lab/pieces/rest/rest.js` so nothing draws once `update()` returns false.
  Candle data is displayed through two `InstancedMesh` batches (bodies, wicks) so 96 candles
  cost two draw calls.
- **DATA:** Read first (2026-12-16 studies): `studies/world-a-a8-landmarks-code-r2.md` §3
  rank 1, §4 Recipe #1, §5 recommended approach, §6 traps; `studies/world-a-a8-landmarks-code-r1.md`
  §4 Recipe #2 (sphere placement along normal), §6 traps; `studies/world-a-a9-showcase-refs-r1.md`
  §4 Recipe #2 (warm golden key light + ACES, MIT credit); `studies/world-a-a9-showcase-refs-r2.md`
  §4 Recipe 1 and §5 (additive/emissive shells, `depthWrite: false`, `0xf5c870` gold);
  `studies/world-a-a7-perf-lite-r1.md` §2 Recipe 1 (render-on-demand controller) and §4
  traps; `studies/world-a-a1-planet-surface-r1.md` §3 (unit-radius planet) and
  `studies/world-a-a1-planet-surface-r2.md` §6 (GLSL1-style ShaderMaterial compiles on r186
  WebGL2, seams/depthWrite pitfalls); `studies/hunt-world-a1-runner.md` §2/§6 (bare three.js
  r186 = 0.186.1 on WebGL2, pinned in `world_lab/package.json`); `world_lab/pieces/rest/rest.js`
  (render-on-demand). No study covers a vault, hologram, candle chart or gain line directly;
  those are built from the landmark/emissive/perf recipes above. All sources free/open
  (three.js MIT, the credited showcase demos MIT). No hub data; the demo generates its own
  seeded synthetic candles.
- **PLAN:** (1) write this STUDY note before any code; (2) write `check.mjs` first as the
  row's executable check (server + Playwright loader + minimal PNG decoder for the 0.5 %
  pixel diff + pure-function and lifecycle self-checks), watch it fail; (3) implement
  `vault-hologram.js`: pure helpers (`parseLatLon`, `latLonToUnit`, `validateVaultData`,
  `computeChartLayout`, `createOnDemandLoop`), code-built vault (plinth, body, cornice, roof
  steps, brass vault door with instanced spokes and glowing seam, pilasters, projector ring
  and emitter), holographic candle chart (instanced bodies/wicks, gain ribbon shader,
  endpoint marker, zero baseline, scanline panel shader, projector beam, canvas readout
  plane showing `SYNTH GAIN ±x.x% · N CANDLES`), tangent-plane placement at `lat/lon/scale`
  oriented to the camera, validation (up to 96 candles, newest kept, bad rows counted),
  reveal settle animation, optional continuous motion via `setMotion`, leak-free `dispose`;
  (4) build `index.html` demo on a plain golden sphere with three data buttons (RALLY,
  SLIDE, CHOP), HUD, and `window.__worldLook` hooks; (5) run `check.mjs`, iterate on still
  quality and numbers, record measured values in this README; (6) run `python3 -m pytest -q`
  and check every DONE WHEN line.
- **DONE-10/10:** (1) `node world_look/L15-vault-hologram-git31/check.mjs` exits 0: no page
  error, `still.png` after 5 s at 1707x960, data changed twice with pixel diff over 0.5 %
  each time, 0 frames over 10 s at rest once `update()` returns false, ms per frame over 300
  moving frames; (2) `still.png` 1707x960 committed; (3) README gives API, data shape, what
  each number looks like, measured ms/frame and which GL ran headless, triangles and draw
  calls, frames at rest, recipe file+section with credits; (4) only
  `world_look/L15-vault-hologram-git31/` changed; (5) `python3 -m pytest -q` passes; (6)
  synthetic candles only, no real prices, no fund figures, no keys or hub data.

## What it builds

- **The vault** (all code-built, lit by the host's warm key light): round plinth and gold base
  ring, body, cornice and trim, two roof steps, a portal frame, a brass vault door (disc, outer
  and inner rings, hub, six instanced spokes, glowing seam), four pilasters with instanced gold
  caps, front steps, instanced octahedron finials, and a roof projector (pedestal, gold ring,
  glowing lens). Nothing is a flat disc or a bare box: the door, rings, steps and pilasters give
  the silhouette real depth from a three-quarter view.
- **The hologram** (additive, unlit, `depthWrite: false`): a striped projection-beam cone from
  the lens up to the panel; a panel shader with grid, moving scanline, sweep band and a bright
  edge; the candle chart in two `InstancedMesh` batches (bodies, wicks — two draw calls for up
  to 96 candles, green up / red down); a gain-ribbon shader whose end height and colour show
  `gainPct`, with an endpoint marker; a zero baseline; and a canvas readout plane reading
  `SYNTH GAIN ±x.x% · N CANDLES` (whole words, never cut).
- **Render on demand** (the demo's `createOnDemandLoop`): `update(dt)` runs only the 0.85 s
  power-on reveal and any opted-in `setMotion(true)`; once nothing moves it returns false and
  the demo stops drawing — 0 frames at rest.

## Files

`index.html` (the demo: the piece alone on a plain sphere, three data buttons, HUD,
`window.__worldLook` hooks), `vault-hologram.js` (the module), `check.mjs` (the headless
check), `still.png` (1707x960), `README.md` (this file).

## API

```js
import { addPiece, createOnDemandLoop, parseLatLon, latLonToUnit,
         validateVaultData, computeChartLayout, MAX_CANDLES } from './vault-hologram.js';

const piece = addPiece(scene, camera, { lat, lon, scale, onInvalidate });
// -> { setData, update, dispose, setMotion, getStats, getLatLon, getScale }
piece.setData({ candles: [{ o, h, l, c }], gainPct });  // restarts the reveal; returns nothing
piece.update(dt);   // true only while the reveal or opted-in motion runs, else false
piece.dispose();    // idempotent; frees every geometry/material the piece owns
```

`opts`: `{ lat, lon }` (degrees; the piece sits on the unit sphere's normal there),
`scale` (clamped to 0.05–0.12, default 0.085; the demo uses 0.1) and `onInvalidate`
(the render-on-demand wake). The demo builds its loop with the module's own
`createOnDemandLoop({ render })` and reschedules only while `update()` returns true.

## Data shape

`{ candles: [{o, h, l, c}], gainPct }` — up to 96 candles. `validateVaultData` keeps the
newest 96 valid rows (overflow counted in `truncated`), ignores non-object rows, drops rows
with a non-finite o/h/l/c, widens h/l to include o/c, and falls back to `gainPct: 0` when
absent. The demo plants SYNTHETIC candles only — three seeded random walks (rally 48 candles
+12.4 %, slide 64 candles -8.7 %, chop 32 candles +1.6 %), each path rescaled so its first-to-last
close is exactly the planted gain. No real prices, no fund figures, no hub data, ever.

## What each number looks like on screen

- each candle's `o` and `c` → the body rectangle (green when `c >= o`, red when `c < o`);
- each candle's `l` and `h` → the thin wick above and below that body;
- `gainPct` → the gain line's end height (up for a positive gain, down for a negative one),
  its colour (green up, red down, ice when flat) and the exact number in the readout
  `SYNTH GAIN ±x.x%`;
- the candle count → `N CANDLES` in the readout (and the demo HUD);
- `triangles`, `draw calls`, `frames` → the demo HUD, so the machine cost is on screen too.

## Study recipe followed

- `studies/world-a-a8-landmarks-code-r2.md` §3 rank 1 and §4 Recipe #1 — a code-built
  landmark from primitives plus `InstancedMesh` repeated parts, one draw call per batch
  (credited there to three.js r186, MIT);
- `studies/world-a-a8-landmarks-code-r1.md` §4 Recipe #2 — placing a landmark along the
  sphere normal and orienting it toward the camera (three.js, MIT);
- `studies/world-a-a9-showcase-refs-r2.md` §4 Recipe 1 — additive emissive shells with
  `depthWrite: false` and the warm golden `0xf5c870` key-art palette (mit-credited showcase
  demos named there);
- `studies/world-a-a5-ring-moons-beacons-r2.md` §4 — additive beam/glow material flags
  (three.js, MIT);
- `studies/world-a-a7-perf-lite-r1.md` §2 Recipe 1 — the render-on-demand controller that
  rests at 0 frames (three.js, MIT).
- three.js r186 = 0.186.1 from the CDN importmap (MIT), WebGL2.

## Measured (headless Chromium 1707x960, `check.mjs`)

- GL: `WebGL 2.0 (OpenGL ES 3.0 Chromium)` on
  `ANGLE (Google, Vulkan 1.3.0 (SwiftShader Device (Subzero)), SwiftShader driver)`;
- ms per frame: **0.163 ms** over 300 moving frames (48.9 ms total, `gl.finish()` before
  reading the clock);
- piece: **4444 triangles, 33 draw calls** with 32 candles active (CHOP preset;
  two of those calls are the candle batches);
- frames at rest: **0 over 10 s** once `update()` returns false;
- pixel diff on the two data changes: 0.84 % and 0.90 % (threshold 0.5 %);
- still.png: 1707x960, 180729 bytes.

## Check

```sh
node world_look/L15-vault-hologram-git31/check.mjs
```

Serves this folder on localhost, opens `index.html` in headless Chromium at 1707x960 and
asserts: no page or console error; `still.png` written after 5 s at exactly 1707x960; the data
changed twice through the RALLY/SLIDE/CHOP buttons with a pixel diff over 0.5 % each time;
0 rendered frames over 10 s at rest once `update()` returns false; ms per frame over 300
moving frames with triangles > 0 and draw calls > 0; plus 25 API self-checks
(`parseLatLon`, `latLonToUnit`, `validateVaultData`, `computeChartLayout`, the on-demand
loop) and the lifecycle checks (no leaked meshes on `setData`, `dispose` removes the piece).
