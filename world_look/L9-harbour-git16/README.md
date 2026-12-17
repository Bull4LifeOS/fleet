# L9 — the harbour

Standalone three.js r186 (WebGL2) module for the world look: low-poly ships at
quays and two to four cranes, all built in code and instanced. Ships at quay
number `min(docked, 12)`. Each landed row swings one crane once, and then
everything rests. Demo: the piece alone on a plain sphere in warm golden key
light, with buttons that change the data.

Meaning in the app: the harbour region's port. The quay and basin sit on the
planet's surface; the sign and tally pips show `docked` and `landedLastHour`,
ships occupy berths up to twelve, and `setData` schedules one crane swing per
landed row so the port visibly works when rows land. Nothing here is hub data,
global state or network I/O: the demo plants its own small data list.

## STUDY note (FIRST-GO, written before the first code edit)

- **ASKS:** Build the L9 look piece — the harbour: low-poly ships at quays and
  two to four cranes, all built in code and instanced; data
  `{ docked: n, landedLastHour: n }`; ships at quay number `min(docked, 12)`;
  each landed row swings one crane once, then everything rests — as a standalone
  three.js r186 WebGL2 module with API
  `addPiece(scene, camera, opts) -> { setData(data), update(dt) -> bool, dispose() }`,
  a demo on a plain sphere, headless-Chrome `check.mjs` at 1707x960, committed
  `still.png`, and a README with measured numbers and the study recipe.
- **BEST:** Follow `studies/world-a-a8-landmarks-code-r2.md` §3 #1/#4/#10 and §4
  Recipe #1 (code-built near landmarks as one `InstancedMesh` per part, per-instance
  biome/warm tint, merged geometry baked once), `studies/world-a-a8-landmarks-code-r1.md`
  §3 #1/#4 and §4 Recipe #2 (placement `normal * radius`, `lookAt`/quaternion from up,
  pole guard) and §5 (code-first, no GLB, no decode stall). Use
  `studies/world-a-a5-ring-moons-beacons-r2.md` §4 Recipes #2/#3 only as credit for
  emissive/additive glow if needed (the harbour uses lit MeshBasic tally pips and a
  CanvasTexture sign drawn in code). Use `studies/world-a-a7-perf-lite-r1.md` §2
  Recipe 1 and `world_lab/pieces/rest/rest.js` for the render-on-demand loop (0 frames
  at rest), and `studies/world-a-a9-showcase-refs-r1.md` §5 / Recipe #2 (golden
  ACESFilmic key light, warm rim palette) for the demo lighting. No new web research
  was needed: the landmark, beacon and perf studies already cover this piece.
- **DATA:** Read first: `studies/world-a-a8-landmarks-code-r1.md` §3 (#1, #2, #4),
  §4 Recipes #1/#2, §5, §6 TRAPS; `studies/world-a-a8-landmarks-code-r2.md` §3
  (#1, #4, #10), §4 Recipe #1, §5, §6 TRAPS; `studies/world-a-a5-ring-moons-beacons-r2.md`
  §4 Recipes #2/#3, §6; `studies/world-a-a7-perf-lite-r1.md` §2 Recipe 1, §4;
  `studies/world-a-a9-showcase-refs-r1.md` §5, Recipe #2; `studies/world-a-a1-planet-surface-r1.md`
  §3 #4 / §4 Recipe #2 (sphere placement, warm palette); the hunt reports
  `studies/hunt-world-a1-runner.md`..`a6-runner.md` (three.js r186 WebGL2, pixel ratio
  cap, skip post-processing, 0 frames at rest, one InstancedMesh per unit family);
  `world_lab/README.md` and `world_lab/pieces/rest/rest.js` (ten regions, draws
  nothing at rest); the complete first-wave sibling
  `world_look/L18-plan-monument-git37` and `L1-clouds-storms` (same API, same
  `check.mjs` hooks). Stack pinned in `world_lab/package.json` (`three 0.186.1`,
  r186 tag published 2026-09-24). Study reports dated 2026-12-16, read 2026-12-17.
  No hub data, no fund figures, no real prices; the demo plants its own small list.
- **PLAN:** (1) write this STUDY note first; (2) write `check.mjs` with the five
  required checks (no page error; `still.png` after 5 s at 1707x960; two data changes
  each differing by > 0.5 % of pixels; 0 frames over 10 s at rest once `update()`
  returns false; ms/frame over 300 moving frames) plus in-page pure-helper checks
  (`parseHarbour`, `planSwings`, `latLonToUnit`, `orientationAt`,
  `createOnDemandLoop`); run it and watch it fail before the module exists; (3) build
  `harbour.js`: code-built low-poly ships merged into one `InstancedMesh` (12 berths),
  four cranes as static-base `InstancedMesh` + swivelling-jib `InstancedMesh`,
  quay/basin/water/bollards/crates/tally pips/sign, `parseHarbour`, `planSwings`,
  `latLonToUnit`, `orientationAt`, `createOnDemandLoop`, `addPiece`; (4) build
  `index.html` with the CDN importmap for three.js 0.186.1, plain sphere in warm
  golden key light at a three-quarter angle, three demo data states and buttons,
  test hooks; (5) run `check.mjs`, record measured numbers here, commit all five
  files, run `python3 -m pytest -q`.
- **DONE-10/10:** (1) `node world_look/L9-harbour-git16/check.mjs` exits 0 with no
  page error, `still.png` after 5 s, two data changes each differing by over 0.5 %
  of pixels, 0 frames over 10 s at rest once `update()` returns false, and ms/frame
  over 300 moving frames; (2) `still.png` is 1707x960 and committed; (3) this README
  gives the API and data shape, what each number looks like on screen, measured
  ms/frame and the GL that ran headless, triangles and draw calls, frames at rest,
  and the study recipe with file, section and credits; (4) only
  `world_look/L9-harbour-git16/` changed and all five files are in it; (5)
  `python3 -m pytest -q` passes.
