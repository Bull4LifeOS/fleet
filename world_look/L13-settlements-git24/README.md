# L13 — settlements

Standalone three.js r186 (WebGL2) module for the world look: clusters of small houses,
farms and watchtowers around a central city core, scattered by a seeded pattern and
drawn with `InstancedMesh`. Every agent owns a cluster of `HOUSES_PER_AGENT = 6`
houses; a house has four windows, and every window in a working agent's cluster is lit.
Demo: the piece alone on a plain sphere in warm golden key light, with buttons that
change the data.

Meaning in the app: a region's settlement shows the fleet living there. `agents`
builds six houses per agent around the city; `working` lights the windows of that many
agent clusters. Nothing here is hub data: the demo plants its own small data list.

## STUDY note (FIRST-GO, written before the first code edit)

- **ASKS:** Build the L13 look piece — settlements: clusters of small houses, farms and
  towers around a city, scattered with a seeded pattern and instanced — as a standalone
  three.js r186 WebGL2 module with the API `addPiece(scene, camera, opts) ->
  { setData(data), update(dt), dispose() }`, a demo on a plain sphere, a headless-Chrome
  `check.mjs` at 1707x960, a committed `still.png`, and a README with measured numbers
  and the study recipe it follows. Data shape: `{ agents: n, working: n }`; houses
  number about 6 per agent; lit windows show working.
- **BEST:** Follow `studies/world-a-a8-landmarks-code-r1.md` §3 #1, #2, #4 and §4
  Recipes #1/#2 (code-built clusters from primitives, instanced repeated parts, one
  draw call per part, placed on the sphere along its normal with `position = normal *
  radius`), plus `studies/world-a-a8-landmarks-code-r2.md` §3 #1/#2/#4/#10 (InstancedMesh
  + per-instance colour tint; code-first, no GLB) — the ranked recipes for the one-planet
  look. Use `studies/world-a-a9-showcase-refs-r2.md` §4.1/§5 Recipe 1 (additive/emissive
  night lights over the same geometry, warm key-art colour `0xf5c870`) for the lit
  windows and `studies/world-a-a1-planet-surface-r1.md` §4 Recipe #2 (warm golden biome
  palette, toon key + rim light) for the palette. Use `studies/world-a-a7-perf-lite-r1.md`
  §2 Recipe 1 (render-on-demand loop, `dt` cleared at rest) and §2 Recipe 2
  (`InstancedMesh` per repeated part). Follow the first build-wave L18 piece on main
  (`world_look/L18-plan-monument-git37/`, commit d3b11723) for the module API, the
  self-lit r186 ShaderMaterial, the on-demand loop and the `check.mjs` contract; seeded
  integer hashing follows the repo's held `world_lab/pieces/layout/layout.mjs:171-181`
  and `world_lab/pieces/terrain/terrain.mjs:84-95` (no `Math.random`).
- **DATA:** Read first on 2026-12-17: `studies/world-a-a8-landmarks-code-r1.md` §3
  (#1, #2, #4), §4 Recipes #1/#2, §5, §6; `studies/world-a-a8-landmarks-code-r2.md` §3
  (#1, #2, #4, #10), §4 Recipes #1/#2, §5, §6; `studies/world-a-a9-showcase-refs-r2.md`
  §4.1, §5 Recipe 1, §7; `studies/world-a-a1-planet-surface-r1.md` §3 #7, §4 Recipes
  #1/#2, §6; `studies/world-a-a7-perf-lite-r1.md` §2 Recipes 1–2, §4;
  `studies/hunt-world-a1-runner.md` §4/§6 (three.js r186 on WebGL2, render-on-demand
  rest loop, pixel-ratio cap, skip post-processing), `studies/hunt-world-a2-runner.md`,
  `studies/hunt-world-a6-runner.md`; `world_lab/pieces/rest/rest.js:34-225` and
  `world_lab/pieces/layout/layout.mjs:171-181`;
  `world_look/L18-plan-monument-git37/{plan-monument.js,index.html,check.mjs,README.md}`.
  No hub data: the demo plants `{agents: 6, working: 2}`, `{agents: 14, working: 9}`,
  `{agents: 22, working: 18}`. Study reports are dated 2026-12-16 and were read
  2026-12-17; three.js r186 (0.186.1) is MIT. No new web research was needed: the
  landmark, instancing and night-light recipes already cover this piece.
- **PLAN:** (1) write this STUDY note first; (2) write `check.mjs` with the five required
  checks (no page error, 5 s `still.png` at 1707x960, two data changes each differing by
  over 0.5 % of pixels, 0 frames over 10 s at rest once update() returns false, ms per
  frame over 300 moving frames) plus in-page module checks for `parseSettlement` and
  `layoutSettlement`; (3) build `settlements.js` with `addPiece`, `createOnDemandLoop`,
  `parseSettlement`, `layoutSettlement`, seeded mulberry32 scatter of per-agent house
  clusters, farm fields, watchtowers, a central city core (plaza, ring road, hall), one
  merged house geometry, instanced bodies/windows/farms/towers/beacons with per-instance
  colour, lit windows = working clusters, settle pulse that returns false at rest, and
  leak-free dispose; (4) build `index.html` with the CDN importmap for three.js 0.186.1,
  a plain sphere in warm golden key light at a three-quarter angle, demo data and
  buttons that change the data, and test hooks; (5) run `check.mjs`, record its measured
  numbers in this README, and run the full pytest suite.
- **DONE-10/10:** (1) `node world_look/L13-settlements-git24/check.mjs` exits 0 with no
  page error, `still.png` after 5 s, two data changes each differing by over 0.5 % of
  pixels, 0 frames over 10 s at rest once update() returns false, and ms/frame over 300
  moving frames; (2) `still.png` is 1707x960 and committed; (3) this README gives the
  API and data shape, what each number looks like on screen, measured ms/frame and the
  GL that ran headless, triangles and draw calls, frames at rest, and the study recipe
  with file, section and credits; (4) only `world_look/L13-settlements-git24/` changed;
  (5) `python3 -m pytest -q` passes.
