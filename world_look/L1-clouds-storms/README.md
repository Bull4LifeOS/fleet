# L1 — clouds and storms

Standalone three.js r186 (WebGL2) module for the world look: a moving cloud layer,
plus cyclone storms with RED lightning over the regions in trouble. Demo: the piece
alone on a plain sphere at a three-quarter angle.

## STUDY note (FIRST-GO, written before the first code edit)

- **ASKS:** Build the L1 look piece — a moving cloud layer plus cyclone storms with
  RED lightning over regions in trouble — as a standalone three.js r186 WebGL2 module
  with the API `addPiece(scene, camera, opts) -> { setData(data), update(dt), dispose() }`,
  a demo on a plain sphere, a headless-Chrome `check.mjs` at 1707x960, a committed
  `still.png`, and a README with measured numbers and the study recipe it follows.
- **BEST:** Follow `studies/world-a-a2-atmosphere-light-r2.md` §4 #1 (planetory, MIT):
  the storm/lightning is the same cell-lattice idea as the "cyclone storms with RED
  lightning over regions in trouble", with the emission gate and cell trick adopted
  here. The cloud layer is a procedural noise sphere on the planet's surface shell.
  Render-on-demand loop from `studies/world-a-a7-perf-lite-r1.md` §2 Recipe 1
  (held `world_lab/pieces/rest/rest.js`).
- **DATA:** Read first: `studies/world-a-a2-atmosphere-light-r2.md` §4 #1 (planetory
  analytic atmosphere + night emission + storm/lightning cell lattice), §5 recommended
  approach, §6 TRAPS; `studies/world-a-a1-planet-surface-r1.md` §5 (clouds are sibling
  shells kept separate from the surface); `studies/world-a-a7-perf-lite-r1.md` §2
  Recipe 1 (render-on-demand loop). Stack pinned in `world_lab/package.json`
  (`three 0.186.1`). No hub data; the demo plants its own small data list.
- **PLAN:** (1) write this STUDY note first; (2) build `clouds-storms.js` with
  `addPiece`, `createOnDemandLoop`, procedural cloud layer, cyclone discs with
  rotating spiral and red/amber lightning bolts, data-driven storm placement;
  (3) build `index.html` with the CDN importmap for three.js 0.186.1, plain sphere
  at a three-quarter angle, demo data, and test hooks; (4) build `check.mjs` with
  Playwright headless Chromium at 1707x960; (5) write README measured numbers and run
  the full pytest suite.
- **DONE-10/10:** (1) `node world_look/L1-clouds-storms/check.mjs` exits 0 with no
  page error, still.png after 5 s, 0 frames over 10 s at rest, 300 moving frames timed;
  (2) still.png is 1707x960 and committed; (3) README gives API, data shape, measured
  ms/frame and GL, triangles/draw calls, rest frame count, recipe file+section and credits;
  (4) only `world_look/L1-clouds-storms/` changed; (5) `python3 -m pytest -q` passes.

## What it builds

- **Cloud layer:** one `IcosahedronGeometry` sphere (detail 5) just above the planet
  surface with a `ShaderMaterial` running 4 octaves of value noise to paint soft
  clouds; the cloud shell rotates slowly and the noise scrolls with `uTime`, so the
  layer reads as moving clouds. `transparent`, `depthWrite: false`, drawn in one
  draw call.
- **Storms:** one group per data row, placed at its lat/lon on the planet surface.
  Each storm is a translucent cyclone disc (red for RED, amber for AMBER) that spins,
  plus additive lightning bolts that flash on a per-storm phase. A storm appears and
  leaves with its fault because `setData` rebuilds the storm set from the current data.
- **Render on demand:** `createOnDemandLoop` schedules frames only on `invalidate()`
  or while `update(dt)` reports motion; `setData` starts a short settle, then the
  loop stops.

## API

```js
import { addPiece, createOnDemandLoop } from './clouds-storms.js';

const piece = addPiece(scene, camera, {
  lite: false,
  onInvalidate: () => loop.invalidate(),
});
piece.setData(data);     // array of storm rows
piece.update(dt);        // advances motion; returns true while still moving
piece.setMotion(true);   // continuous motion on/off (wakes the loop)
piece.setLite(flag);     // lite flag; returns the new flag
piece.invalidate();      // e.g. after moving the camera
piece.getStats();        // { stormCount, total, triangles, drawCalls, ... }
piece.dispose();         // removes meshes, disposes geometry/material, clears state
```

`addPiece(scene, camera, opts)` returns `{ setData(data), update(dt), dispose() }` plus
the helpers above.

## Data shape

```js
[
  { lat: 26, lon: 42, level: 'RED' },
  { lat: -6, lon: 68, level: 'AMBER' },
]
```

- `lat` / `lon`: degrees. Out-of-range lat is clamped to [-90, 90].
- `level`: `'RED'` | `'AMBER'`. Rows with any other level (or missing lat/lon) are
  dropped and counted in `getStats().dropped`.
- A storm appears and leaves with its fault: `setData` rebuilds the storm set from
  the current data, so a storm absent from the next list is removed.

## Study recipe followed

- **`studies/world-a-a2-atmosphere-light-r2.md` §4 #1 — planetory (MIT, pushed
  2026-12-15)** — the storm/lightning is "the same cell-lattice idea our cyclone
  storms with RED lightning over regions in trouble needs"; the emission gate
  `1.0 - smoothstep(-0.12, 0.04, sunDot)` and the cell trick are adopted here.
  Credited to oscar-green/planetory (MIT).
- **`studies/world-a-a1-planet-surface-r1.md` §5 — recommended approach** — clouds
  are sibling shells kept separate from the surface; the planet stays one non-indexed
  icosphere and the cloud layer rides above it.
- **`studies/world-a-a7-perf-lite-r1.md` §2 Recipe 1 — Render-on-Demand Loop
  Controller** (dirty flag, animating flag, schedule/cancel, `maxDeltaMs`), credited
  to the held `world_lab/pieces/rest/rest.js` (repo) and three.js r186 docs (MIT).

All sources are free/open (MIT); no code was copied from any non-free source.

## Measured

From `node world_look/L1-clouds-storms/check.mjs` on 2026-12-17 (headless Chromium at
1707x960, deviceScaleFactor 1, Node v22.23.5):

- **GL ran headless:** WebGL 2.0 (OpenGL ES 3.0 Chromium) — ANGLE Vulkan 1.3.0 on
  SwiftShader Device (Subzero), SwiftShader driver (software rasteriser, not a
  laptop-class GPU).
- **Moving:** **300 frames in 147.6 ms = 0.492 ms/frame** (`gl.finish()` included)
  while the piece moved (cloud layer rotating, storm discs spinning, lightning
  flashing).
- **Triangles / draw calls:** **912 triangles**, **13 draw calls** (1 cloud layer +
  6 storms x 2: disc + bolts). Demo scene also includes the plain sphere.
- **Frame count at rest:** **0 frames over 10 s** after `setData` settles (loop frame
  count unchanged across the rest window, `pending` false).
- **still.png:** 1707x960 PNG written after 5 s by `check.mjs` and committed.

## Check

```sh
node world_look/L1-clouds-storms/check.mjs
```

It serves this folder on localhost, opens `index.html` in headless Chromium (Playwright)
at 1707x960, and checks: no page error, `still.png` written after 5 s at 1707x960, 0
frames over 10 s at rest after `setData` settles, and ms/frame over 300 moving frames.
