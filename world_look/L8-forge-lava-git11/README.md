# L8 — the Forge's lava (seat git11)

Standalone three.js r186 (WebGL2) module for the world look: the Forge's lava rivers
and pools with an animated emissive shader, a foundry built in code, and smoke columns
whose count is `min(jobs, 8)`. Heat drives the lava's brightness and flow speed. Demo:
the piece alone on a plain sphere in warm golden key light at a three-quarter angle,
with buttons that change the data. Nothing here is hub data: the demo plants its own
small data list.

## STUDY note (FIRST-GO, written before the first code edit, 2026-12-17)

- **ASKS:** Build `world_look/L8-forge-lava-git11/` — the L8 look piece: lava rivers and
  pools with an animated emissive shader, a foundry built in code, and smoke columns
  numbering `min(jobs, 8)` for `{heat: 0..1, jobs: n}`, where heat drives lava brightness
  and flow speed — as a standalone three.js r186 WebGL2 module with the API
  `export function addPiece(scene, camera, opts) -> { setData(data), update(dt) -> bool, dispose() }`,
  sitting at one point on a radius-1 planet (`opts` gives `{lat, lon, scale}`, about
  0.05–0.12 across, never wider than its region), no global state, no network, no hub
  data. Ship `index.html` (plain sphere demo, buttons changing the data), `check.mjs`
  (Playwright headless Chrome 1707x960: no page error; `still.png` after 5 s; data
  changed twice with pixel diff > 0.5 % each time; 0 frames over 10 s at rest once
  update() returns false; ms per frame over 300 moving frames), committed `still.png`,
  and this README with API, data shape, what each number looks like, measured numbers,
  GL, triangles, draw calls, rest frames, and the study recipe with credits. Only this
  folder changes; `python3 -m pytest -q` passes.
- **BEST:** Follow `studies/world-a-a8-landmarks-code-r1.md` §3 #1/#2 and §4 Recipe #1
  (code-built landmark from lathe/extrude primitives, repeated parts in one
  `InstancedMesh` each, no GLB) and `studies/world-a-a8-landmarks-code-r2.md` §3 #1 and
  §4 Recipe #1 (near-landmark `InstancedMesh` parts, one draw call per instanced class);
  `studies/world-a-a4-rockets-trails-r1.md` §4 Recipe #3 (fading instanced billboard
  particles in a custom shader, one draw call, for the smoke puffs);
  `studies/world-a-a7-perf-lite-r1.md` §2 Recipe 1 (render-on-demand loop, from the held
  `world_lab/pieces/rest/rest.js`) so the piece rests at 0 frames;
  `studies/world-a-a9-showcase-refs-r1.md` §4 Recipe #2 (warm golden key light, ACES
  tone mapping, additive glow without post-process) and
  `studies/world-a-a2-atmosphere-light-r2.md` §4 (custom shaders end with
  `#include <tonemapping_fragment>` / `#include <colorspace_fragment>` under ACES + sRGB);
  `studies/world-a-a1-planet-surface-r1.md` §4 Recipe #2 and §6 TRAP 2 (emissive palette
  and the forced `#version 300 es` prefix: keep GLSL1-style source with no own `#version`
  or `out vec4`) for the lava shader. No lava/foundry-specific recipe exists in the
  studies; this row supplies it, code-built with no external assets.
- **DATA:** Read first (all studies dated 2026-12-16, read here 2026-12-17):
  `studies/world-a-a8-landmarks-code-r1.md` and `-r2.md`;
  `studies/world-a-a1-planet-surface-r1.md`; `studies/world-a-a2-atmosphere-light-r2.md`;
  `studies/world-a-a4-rockets-trails-r1.md`; `studies/world-a-a7-perf-lite-r1.md`;
  `studies/world-a-a9-showcase-refs-r1.md`; `studies/world-a-a5-ring-moons-beacons-r2.md`;
  `studies/hunt-world-a1-runner.md`..`a6-runner.md`; `world_lab/pieces/rest/rest.js`;
  `world_lab/pieces/firefx/firefx.mjs` (settle/rest discipline precedent); the landed
  first-wave folders in `world_look/` on the land train (same API and check shape);
  `world_lab/package.json` (three 0.186.1, playwright-core 1.61.0). CDN importmap for
  three.js r186 (0.186.1, MIT): `https://cdnjs.cloudflare.com/ajax/libs/three.js/0.186.1/three.module.min.js`
  fetched 2026-12-17, HTTP 200. Study reports are dated 2026-12-16 and were read on
  2026-12-17; three.js r186 is MIT (tag state 2026-09-24); no other assets or licences
  are used. What the studies leave open for L8, decided here and tested: (a) heat maps
  to flow speed `0.15 + 1.85 * heat` and brightness `0.22 + 1.30 * heat`; (b) smoke
  columns `min(jobs, 8)` rise from 8 code-built chimney stacks, the rest stay cold; (c)
  lat/lon convention `n = (cos lat cos lon, sin lat, cos lat sin lon)`, local +Y outward
  normal, local +Z toward the camera; (d) base footprint about 0.10 across at scale 1,
  scale clamped to 0.5..1.2 so the piece is 0.05..0.12 across; (e) `setMotion(false)`
  freezes the scene and update() returns false so the host loop reaches 0 frames at rest.
- **PLAN:** TDD, tests first. (1) Write this STUDY note. (2) Write `check.mjs` with the
  five required checks, PNG pixel diff, module pure-helper checks and lifecycle checks;
  watch it fail before the module exists. (3) Write `forge-lava.js`: pure exported helpers
  (`parseForgeData`, `flowSpeedFor`, `brightnessFor`, `latLonToUnit`, `createOnDemandLoop`),
  and `addPiece` building an irregular basalt terrace, code-built foundry from instanced
  box/cylinder parts (hall, pitched roof, boiler, pipes, crucible, furnace arch, windows,
  8 chimney stacks with active caps), lava rivers and pools as one custom emissive shader
  mesh, additive pool glow, and 8 columns of instanced shader billboard smoke puffs.
  (4) Write `index.html`: CDN importmap, plain sphere in warm golden key light,
  three-quarter camera, HUD, three data buttons, on-demand loop, `window.__worldLook`
  hooks. (5) Run `node world_look/L8-forge-lava-git11/check.mjs`, fix to green, record
  measured numbers here. (6) Run `python3 -m pytest -q`; independent checker + reviewer
  re-read of the diff against the brief.
- **DONE-10/10:** (1) `node world_look/L8-forge-lava-git11/check.mjs` exits 0 with no page
  error; (2) `still.png` written after 5 s at 1707x960 and committed; (3) data changed
  twice with > 0.5 % pixel diff each time; (4) 0 frames over 10 s at rest once update()
  returns false; (5) ms per frame measured over 300 moving frames; (6) heat drives lava
  brightness and flow speed, smoke columns = `min(jobs, 8)`; (7) only
  `world_look/L8-forge-lava-git11/` changes, five files; (8) README carries API, data
  shape, what each number looks like, measured ms/frame + GL, triangles/draw calls, rest
  frames, recipe file+section with credits; (9) all exported helpers and lifecycle have
  tests run by `check.mjs`; (10) `python3 -m pytest -q` passes and an independent checker
  + reviewer confirm the diff against the brief.

## What it builds

(measured sections follow after the first check run)
