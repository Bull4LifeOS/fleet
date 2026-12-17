# L18 — the Plan monument (seat b)

Standalone three.js r186 (WebGL2) module for the world look: a code-built spiral
monument on the planet surface whose lit steps show the plan's done share, whose next
step glows, and whose plaque shows the next short words. Demo: the piece alone on a
plain sphere at a three-quarter angle, with buttons that change the goal data.

## STUDY note (FIRST-GO, written before the first code edit)

- **ASKS:** Build the L18 Plan monument piece as a standalone three.js r186 WebGL2
  module with API `addPiece(scene, camera, opts) -> { setData(data), update(dt) -> bool,
  dispose() }`, data `{ done: n, total: n, next: 'short words' }`, sized for a planet of
  radius 1 (about 0.05-0.12 across, placed at `opts.lat`/`opts.lon` with `opts.scale`),
  with a demo `index.html` on a plain sphere and buttons changing the data, a headless
  Chromium `check.mjs` at 1707x960, a committed `still.png`, and a README with measured
  numbers, triangles/draw calls, rest frames, and the study recipes with credits.
- **BEST:** Build the spiral from code-first r186 primitives (one `LatheGeometry` plinth,
  one `LatheGeometry` obelisk, one `InstancedMesh` of 40 box steps, one `InstancedMesh`
  of 40 base ticks, one progress `RingGeometry`, two `Sprite`s) with a self-lit
  view-space key/rim `ShaderMaterial` (warm golden key light, no post-processing render
  targets), placed on the sphere by `normal * radius` with a quaternion that aligns
  local +Y to the surface normal, and driven by an on-demand render loop that returns
  `false` from `update(dt)` once the reveal transition and optional motion stop.
- **DATA:** Read first (2026-12-17): `studies/world-a-a8-landmarks-code-r1.md` (code-first
  landmarks, sphere placement recipe #2, TRAPS), `studies/world-a-a8-landmarks-code-r2.md`
  (InstancedMesh recipe #1, instanceColor/needsUpdate trap), `studies/world-a-a9-showcase-refs-r1.md`
  and `-r2.md` (golden key-art light, warm fresnel rim, bloom/rest traps),
  `studies/world-a-a7-perf-lite-r1.md` (render-on-demand dirty-flag loop, 0 frames at
  rest), `studies/hunt-world-a1-runner.md` (three.js 0.186.x WebGL2 target),
  `world_lab/pieces/rest/README.md`, `world_lab/pieces/terrain/README.md`,
  `world_lab/package.json` (three 0.186.1). Existing first-wave `world_look/L1..L7`
  conventions were read from their committed branches (never edited). three.js r186
  CDN asset checked HTTP 200 on 2026-12-17. No spiral/staircase code exists in the
  studies or `world_lab/`, so the helix step math and canvas-text plaque are original.
- **PLAN:** (1) write this STUDY note; (2) write `plan-monument.js` with `addPiece`,
  `createOnDemandLoop`, pure helpers (`normalizeGoal`, `stepStates`, `latLonToUnit`),
  a 40-step spiral of instanced boxes, progress ring, base ticks, obelisk, crown,
  glowing next-step halo, canvas plaque, reveal transition and `setMotion` benchmark
  hook; (3) write `index.html` with the three.js r186 CDN importmap, plain sphere,
  close three-quarter camera, three data buttons, HUD, and `window.__worldLook` test
  hooks; (4) write `check.mjs` with Playwright headless Chromium at 1707x960 checking
  no page error, still.png after 5 s, two data changes with >0.5% pixel diff each,
  0 frames over 10 s at rest, and 300 moving frames timed; (5) measure and write README
  numbers; (6) run `node check.mjs` and `python3 -m pytest -q`.
- **DONE-10/10:** (1) `node world_look/L18-plan-monument-b/check.mjs` exits 0 with no
  page error, still.png after 5 s, two data changes each differing >0.5%, 0 frames over
  10 s at rest, and ms/frame over 300 moving frames; (2) still.png is 1707x960 and
  committed; (3) README gives API, data shape, what each number looks like, measured
  ms/frame and GL, triangles and draw calls, rest frames, study recipe file+section and
  credits; (4) only `world_look/L18-plan-monument-b/` changed; (5) `python3 -m pytest -q`
  passes.
