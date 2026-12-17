# L15 — the Vault hologram (seat git32)

Standalone three.js r186 (WebGL2) module for the world look: a code-built vault strongroom
with a floating holographic candle chart (up to 96 candles) and a gain line. Demo: the piece
alone on a plain unit sphere at a three-quarter angle in warm golden key light, with buttons
that change the data.

Meaning in the app: the vault is the fund's strongroom and the floating hologram is its
synthetic candle chart plus the gain line — **synthetic candles only**: the demo plants its own
seeded random-walk candles and no real prices, no fund figures and no hub data ever enter this
module or its demo.

## STUDY note (FIRST-GO, written before the first code edit)

- **ASKS:** Build the L15 look piece — a code-built vault building with a floating hologram
  showing a candle chart of up to 96 candles and a gain line — as a standalone three.js r186
  WebGL2 module with the API `addPiece(scene, camera, opts) -> { setData(data), update(dt), dispose() }`,
  a demo on a plain sphere with buttons that change the data, a headless-Chrome `check.mjs` at
  1707x960, a committed `still.png`, and a README with measured numbers and the study recipe it
  follows. Piece size for a unit planet: sits at `{lat, lon}` with `scale`, about 0.05-0.12 across.
- **BEST:** Follow `studies/world-a-a8-landmarks-code-r2.md` Recipe #1 (code-built landmarks:
  `LatheGeometry`/`ExtrudeGeometry`/primitive geometry merged into one static mesh, `InstancedMesh`
  for repeated parts, one draw call per layer) and `world-a-a8-landmarks-code-r1.md` Recipe #1/#2
  (merged code geometry, placement along the surface normal once, zero per-frame CPU when static),
  with the render-on-demand rule from `studies/world-a-a7-perf-lite-r1.md` §2 Recipe 1 (0 frames at
  rest) and the warm golden ACES look from `studies/world-a-a9-showcase-refs-r1.md` §4/§5 and
  `-r2.md` §4/§5. No study contains a hologram, chart, candle or gain-line recipe (measured
  2026-12-17: 0 matches for `hologram|holographic|vault|gain line` in `studies/`), so the chart,
  hologram shader and gain line are built fresh from three.js r186 primitives and shaders.
- **DATA:** Read first (2026-12-17): `studies/world-a-a8-landmarks-code-r1.md` §3 #1/#2/#4/#5,
  §4 Recipes #1-3, §5, §6; `studies/world-a-a8-landmarks-code-r2.md` §3 #1/#2/#4, §4 Recipes
  #1-3, §5, §6; `studies/world-a-a7-perf-lite-r1.md` §2 (render-on-demand controller, 0 frames
  at rest, pixel-ratio cap 1.5, draw-call budget); `studies/world-a-a7-perf-lite-r2.md` (stub,
  no body); `studies/world-a-a9-showcase-refs-r1.md` §4/§5 (golden ACES pipeline, 6.1 ms
  median budget) and `-r2.md` §4/§5 (warm key light, glow without post-processing);
  `studies/hunt-world-a1-runner.md` §5 (three.js r186 on WebGL2, held 0.186.1); pinned stack
  `world_lab/package.json` (`three 0.186.1`, `playwright-core 1.61.0`); prior-wave API/check
  convention from `world_look/L3-rockets/` and `L7-belt-moons-beacons/` (git branches,
  2026-12-17); three.js r186 docs via Context7 (2026-12-17: `InstancedMesh.setColorAt` +
  `instanceColor.needsUpdate`, `CanvasTexture` + `map.needsUpdate`) and the r186.1 CDN module
  `https://cdnjs.cloudflare.com/ajax/libs/three.js/0.186.1/three.module.min.js` (HTTP 200,
  fetched 2026-12-17). Data shape given by the brief: `{candles: [{o, h, l, c}], gainPct}`.
  All demo candles are synthetic (seeded LCG random walk around a made-up 100 base); no real
  prices and no fund figures.
- **PLAN:** TDD, helpers first with a failing test before each implementation. (1) `parseData`
  validates the shape: finite OHLC candles, last 96 kept (overflow counted), malformed dropped,
  high/low repaired to cover open/close, finite `gainPct`. (2) `gainSeries(candles, gainPct)`
  derives the running gain % from candle closes and scales it so the last point is exactly
  `gainPct` (a straight line 0 -> gainPct when no candles). (3) `buildVaultGeometry()` merges
  code-built stone/brass/dark parts into one vertex-coloured geometry (plinth, drum, cornice,
  lathe dome, vault door ring/hub/spokes/bolts, pilasters, steps, projector emitter) plus an
  emissive trim geometry (door seam, lens, slits). (4) `addPiece(scene, camera, opts)`: sits at
  `lat/lon` on a unit planet along the surface normal, faces the camera projected on the tangent
  plane, scale from `opts.scale` (footprint ~0.088 across at scale 1), no global state; builds
  hologram layers (instanced candle bodies + wicks with per-instance colours, grid/frame lines,
  gain ribbon + area fill + end diamond, scanline shader panel + projector beam, canvas text
  readout). (5) `setData` rebuilds the chart once and starts a finite reveal (1.4 s): candles
  grow from the baseline, gain line draws left to right, scanline sweeps, readout fades in;
  `update(dt)` returns true only during that reveal and false once settled (0 frames at rest);
  `dispose()` removes and disposes everything, idempotent. (6) `index.html` demo: CDN importmap
  for three 0.186.1, plain sphere, warm key/fill/rim lights, ACES, three synthetic preset
  buttons (`#preset-1`, `#preset-2`, `#preset-3`), on-demand loop, `window.__worldLook` hooks.
  (7) `check.mjs`: HTTP server, Playwright headless Chromium 1707x960, module self-tests, no
  page error, `still.png` after 5 s at 1707x960, two data changes each >0.5 % pixel diff, 0
  frames over 10 s at rest once `update()` returns false, 300 moving frames ms/frame, GL string
  and renderer.info report. (8) Record measured numbers here, run `python3 -m pytest -q`.
- **DONE-10/10:** (1) `node world_look/L15-vault-hologram-git32/check.mjs` exits 0 with no page
  error, `still.png` written after 5 s at 1707x960, two data changes each >0.5 % pixel diff, 0
  frames over 10 s at rest, 300 moving frames timed; (2) `still.png` (1707x960) committed;
  (3) README gives API + data shape, what each number looks like on screen, measured ms/frame
  and GL, triangles and draw calls, frames at rest, recipe file/section with credits; (4) only
  `world_look/L15-vault-hologram-git32/` changed; (5) `python3 -m pytest -q` passes.

## API

```js
import { addPiece, MAX_CANDLES } from './vault-hologram.js';

const piece = addPiece(scene, camera, {
  lat: 22,          // degrees, -90..90 (default 0)
  lon: 0,           // degrees (default 0)
  scale: 1,         // piece footprint is ~0.088 * scale planet radii (0.05-0.12 band)
  planetRadius: 1,  // unit planet by default
});
piece.setData({ candles: [{ o, h, l, c }, ...], gainPct: 9.6 });
piece.update(dt);   // advances the reveal; returns true only while something still moves
piece.dispose();    // removes the group, disposes every geometry/material/texture (idempotent)
```

Extras for the host and tests: `piece.isAnimating()`, `piece.stats()` (`candles`, `rejected`,
`overflow`, `gainPct`, `animating`, `reveal`, `triangles`, `drawCalls`), and exported helpers
`parseData`, `gainSeries`, `latLonToUnit`, `buildVaultGeometry`, `MAX_CANDLES`, `REVEAL_SECONDS`.

## Data shape and what each number looks like on screen

```js
{ candles: [{ o, h, l, c }], gainPct }
```

- **`candles`** — up to 96 OHLC bars (the most recent 96 are kept; extras counted as `overflow`).
  Each bar is drawn as a vertical wick (low to high) and a body (open to close) floating on the
  hologram panel; rising bars (c >= o) glow teal-green, falling bars glow coral-amber. The chart
  normalises prices to the bar range, so only the shape is shown — no real price axis. Malformed
  bars (non-finite o/h/l/c) are dropped and counted in `rejected`; high/low are repaired to cover
  open/close. **Candle count = visible bar count** across the hologram; each bar's height and
  colour show its open/high/low/close.
- **`gainPct`** — one signed percentage. It is the readout in the top-left of the hologram
  (`+9.6%` in warm gold/teal for a gain, `-7.5%` in coral for a loss) and the right endpoint of
  the gain line: the line plots the running close-to-close gain across the candles, scaled so its
  final point sits at `gainPct`, with a translucent fill to the 0 % baseline and a diamond marker
  at the end. A positive `gainPct` draws the line upward in gold/teal; a negative one draws it
  downward in coral. With no candles it is a straight line from 0 to `gainPct`.
- The top-right readout shows the candle count; the vault building underneath is code-built
  (stone plinth and drum, brass cornice and lathe dome, front vault door with ring, hub, spokes
  and bolts, glowing door seam and projector lens) and does not encode a number itself.

## Study recipe, credits and dates

- **Recipe:** `studies/world-a-a8-landmarks-code-r2.md` §4 Recipe #1 (code-built near landmark:
  Lathe/Extrude + merged geometry + InstancedMesh, one draw call per layer) and §5 (code-first,
  static geometry, ~0 per-frame CPU at rest); `studies/world-a-a8-landmarks-code-r1.md` §4
  Recipe #1/#2 (merged primitive geometry) and §4 Recipe #2 (placement along the surface normal
  once); `studies/world-a-a7-perf-lite-r1.md` §2 Recipe 1 (render-on-demand loop, 0 frames at
  rest, pixel ratio capped at 1.5); `studies/world-a-a9-showcase-refs-r1.md` §4/§5 (ACES filmic
  tone mapping, exposure, warm golden key light) and `-r2.md` §4/§5 (warm key light + fill).
- **Credits:** three.js r186 / 0.186.1 (MIT, `https://cdnjs.cloudflare.com/ajax/libs/three.js/0.186.1/three.module.min.js`,
  HTTP 200 fetched 2026-12-17) for `InstancedMesh`, `LatheGeometry`, `CylinderGeometry`,
  `TorusGeometry`, `BoxGeometry`, `SphereGeometry`, `OctahedronGeometry`, `PlaneGeometry`,
  `ShaderMaterial`, `LineSegments`, `CanvasTexture`; three.js r186 docs via Context7 (fetched
  2026-12-17) for `InstancedMesh.setColorAt`/`instanceColor.needsUpdate` and `CanvasTexture`.
  Study reports read 2026-12-17 (dated 2026-12-16). The vault, hologram panel, candle chart,
  gain line and projector beam are original code built for this row.
