# L13 — settlements (seat b)

Standalone three.js r186 (WebGL2) module for engine's one-planet world look (concept A,
warm golden key-art light): a walled town with, around it, one cluster of small houses per
agent of the region, a farm field in each gap, a watchtower on the wall, radial lanes and
a tree ring on the clearing's rim. Every house carries two windows; the windows of a
working agent's cluster come alight warm gold, the rest stay dark glass. Built entirely in
code, drawn instanced: one draw call per part. No hub data, no global state, no network
I/O, no `Math.random` — the demo plants its own small data list.

Meaning in the app: a region's settlement shows the fleet living in it. `agents` is the
population — six houses, one farm, one tower, one tree and a share of the lanes per
agent; `working` is how many agents are at work — their windows glow and the plaza
lantern burns as bright as the awake share.

## API and data shape

```js
import { addPiece, parseSettlement, layoutSettlement } from './settlements.js';
const piece = addPiece(scene, camera, { lat, lon, scale, lite, onInvalidate, seed });
piece.setData({ agents: 10, working: 4 });   // region row
piece.update(dt);                            // -> false at rest (0 frames)
piece.dispose();                             // frees every geometry/material
```

- `addPiece(scene, camera, opts)` returns the required
  `{ setData(data), update(dt), dispose() }` plus helpers
  (`setMotion`, `setLite`, `getLite`, `invalidate`, `getStats` — the HUD reads it).
- Data shape: `{ agents: n, working: n }` (integers, or a fractional `working`: the
  next cluster lights only part of its windows). Constants:
  `HOUSES_PER_AGENT = 6`, `WINDOWS_PER_HOUSE = 2`, `MAX_AGENTS = 28`, `SETTLE_TIME = 0.9`.
- Pure helpers for tests and the check: `parseSettlement(data)` (clamps, counts and
  lit/dark windows) and `layoutSettlement(data, seed, bias)` (the deterministic
  Vogel-spiral scatter — same input, same layout).
- Placement: one point on a planet of radius 1 at `lat/lon`, oriented along the sphere
  normal, about 0.13 across at `scale: 1` (never wider than 0.12 for a single cluster
  ring inside it: the town wall sits at 0.056 + tree ring), sized for the region.

## What each number looks like on screen

| number | on screen |
| --- | --- |
| `agents` | one cluster of 6 houses per agent (12 windows), one farm field in the gap toward the next cluster, one watchtower on the wall and one tree on the clearing's rim; radial lanes grow from 4 to 8, and min(agents, 6) market stalls ring the plaza |
| `working` | the windows of that many clusters alight (a part-lit cluster shows part of its windows lit); the plaza lantern's glow scales with the awake share |

The demo's three buttons grow both numbers (10 agents / 4 working → 18 / 12 → 24 / 20),
so every change is visible: 60 → 108 → 144 houses and 48 → 144 → 240 lit windows.

## Measured (run 2026-12-17, `node world_look/L13-settlements-b/check.mjs`, PASS)

- GL: headless Chromium 158.0.8127.0, WebGL 2.0 (OpenGL ES 3.0 Chromium), ANGLE
  (Google, Vulkan 1.3.0 (SwiftShader Device (Subzero)), SwiftShader driver) — software
  GL, so these ms are a pessimistic lower bound for the app's real GPU.
- ms per frame: **0.272 ms/frame** over 300 moving frames (81.6 ms total) at the full
  demo size (24 agents, 144 houses). The piece rests at 0 frames: 0 rendered frames over
  10 s once `update()` returns false.
- Triangles: **9 188**; draw calls: **26** (one per part, all repeated parts instanced:
  3 wall tints, 2 roof tints, chimneys, windows, glow, farms, towers, beacons, stalls,
  awnings, lanes, trunks, canopies plus the single-plan core).
- still.png 1707x960 at 5 s: taken at agents 10 (60 houses, 120 windows, 48 lit).
- The two data changes each moved 3.3 % / 3.5 % of pixels (over the 0.5 % line).

## Study recipe followed (credits)

Read 2026-12-17; all studies dated 2026-12-16, three.js r186 (0.186.1) MIT.

- Code-built clusters from primitives, instanced repeated parts, one draw call per part,
  sphere-surface placement along the normal: `studies/world-a-a8-landmarks-code-r1.md`
  §3 #1/#2/#4 and §4 Recipe #1 / Recipe #2 (ranked landmark recipes, look A).
- InstancedMesh parts + per-instance colour tint, code-first with no GLB:
  `studies/world-a-a8-landmarks-code-r2.md` §3 #1/#4/#10, §4 Recipe #1.
- Additive/emissive night lights over the same geometry, warm golden key-art colour
  `0xffd489`: `studies/world-a-a9-showcase-refs-r2.md` §4.1 Rank 1
  (mohnasr137/earth-3d, MIT) and §5 Recipe 1 (warm fresnel glow + night lights).
- Warm golden biome palette, toon key + rim light:
  `studies/world-a-a1-planet-surface-r1.md` §3 #2 and §4 Recipe #2.
- Render-on-demand loop that rests at 0 frames, `dt` cleared at rest, and InstancedMesh
  per repeated part: `studies/world-a-a7-perf-lite-r1.md` §2 Recipe 1 and Recipe 2
  (after `world_lab/pieces/rest/rest.js`); the same API and check contract as the first
  build-wave pieces on main (e.g. `world_look/L18-plan-monument-git37/`).
- Engine choice three.js r186 on WebGL2: `studies/hunt-world-a1-runner.md`.
- Seeded scatter (no `Math.random`) follows the repo's held hashing in
  `world_lab/pieces/layout/layout.mjs:171-181`.

Licences: three.js MIT; the demo imports it from the CDN importmap (0.186.1); no other
assets, no GLB, no textures.

## STUDY note (written before the fix work on 2026-12-17)

- **ASKS:** Finish seat b of L13: the five files in this folder (README.md was the
  lander's FIX), `check.mjs` exiting 0, still.png at 1707x960, API per the brief, the
  piece resting at 0 frames, instancing, every number from `setData`.
- **BEST:** Keep the restored module and fix its causes, not its checks: the previous
  session's file had lost a line (`new ShaderMaterial({` for the beacon material) so the
  demo never booted; the demo data presets then disagreed with its own check (a shrinking
  third preset); the layout's `lanes`/`trees` were computed but never drawn. Three fixes,
  each proven by the check that failed before it.
- **DATA:** All study files above read 2026-12-17 (dated 2026-12-16); check.mjs was
  re-read line by line; the README template from L13a
  (`world_look/L13-settlements-git24/README.md`) was followed; still.png regenerated by
  the passing run and kept.
- **PLAN:** (1) restore the folder from the row's pushed branch; (2) fix the module
  syntax; (3) align the demo data with the check's monotonic-growth assertions;
  (4) draw lanes + tree ring so every laid-out number reaches the screen; (5) rerun
  `check.mjs` to PASS; (6) write this README; (7) commit.
- **DONE-10/10:** (1) `check.mjs` PASS — quoted above; (2) still.png committed,
  1707x960; (3) README has API, data shape, on-screen meaning, measured ms/frame and
  GL, triangles, draw calls, rest frames and the study recipe with credits; (4) all five
  files present (`index.html`, `settlements.js`, `check.mjs`, `still.png`, `README.md`);
  (5) no other folder touched.