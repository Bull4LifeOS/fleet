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

(to fill after build)
