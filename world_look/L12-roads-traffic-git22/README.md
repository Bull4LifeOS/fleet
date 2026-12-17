# L12 — roads and traffic between places

Standalone three.js r186 (WebGL2) module for the world look: great-circle roads between
region centres with instanced small vehicles moving along them. Each road's vehicle
density is its `perHour` (capped at 40), and a road with `perHour: 0` is drawn faint.
Demo: the piece alone on a plain sphere at a three-quarter angle in warm golden key
light, with buttons that change the data.

Meaning in the app: the roads are the **links between the ten regions** — every road
shows how much work moved between two places in the last hour as the number of light
pods on it, so a busy corridor reads as a bright stream and a silent link reads as a
faint trace. Nothing here is hub data: the demo plants its own small data list around
one anchor point on the sphere.

## STUDY note (FIRST-GO, written before the first code edit)

- **ASKS:** Build the L12 look piece — great-circle roads between `{lat, lon}` places
  with instanced vehicles whose density is `perHour` (cap 40; `0` drawn faint) — as a
  standalone three.js r186 WebGL2 module with the API
  `addPiece(scene, camera, opts) -> { setData(data), update(dt) -> bool, dispose() }`,
  a demo on a plain sphere with buttons that change the data, a headless-Chromium
  `check.mjs` at 1707x960 that proves the five DONE WHEN items (including two data
  changes that each move more than 0.5 % of pixels), a committed `still.png`, and a
  README with the measured numbers and the study recipe it follows. The piece sits at
  `{lat, lon}` with a scale on a unit planet and stays about 0.05–0.12 across, never
  wider than its region.
- **BEST:** Follow the ranked recipes already in the repo: great-circle arcs built with
  axis-angle rotation (`Quaternion.setFromAxisAngle`) sampled between two lat/lon unit
  vectors (`studies/world-a-a4-rockets-trails-r1.md` §"Great-circle arcs" and §4
  recipe, lines 71–80, 186–204); all moving vehicles in one `InstancedMesh` with
  `setMatrixAt` + `instanceMatrix.needsUpdate` (same file, lines 60–69, 150–182);
  code-built landmark parts as one `InstancedMesh` per part class and instanced hub
  nodes (`studies/world-a-a8-landmarks-code-r1.md` §4 Recipes, lines 48–66); and the
  held render-on-demand loop with a short settle so the scene draws 0 frames at rest
  (`studies/world-a-a7-perf-lite-r1.md` §2 Recipe 1, the `rest` piece pattern). The
  showcase reference `dream-globe` draws 200 arcs in 4 draw calls / 6.1 ms median
  (`studies/world-a-a9-showcase-refs-r1.md` lines 70–72, 202–206), which supports
  merging road ribbons per layer and keeping vehicles instanced. The mapping from
  `perHour` to vehicle count is an explicit gap the studies leave open: this piece
  defines `vehicleCountFor(perHour) = perHour > 0 ? clamp(round(perHour), 1, 40) : 0`
  as a pure exported helper, and road brightness follows the same capped value.
- **DATA:** Read first in this repo (2026-12-16 studies, read 2026-12-17):
  `studies/world-a-a4-rockets-trails-r1.md` §3–§5 and §4 recipe (great-circle arcs,
  `InstancedMesh` vehicles, swept-geometry traps, MIT credits: three.js r186
  `https://github.com/mrdoob/three.js` r186 tree, fetched 2026-12-16, MIT);
  `studies/world-a-a8-landmarks-code-r1.md` §3–§6 and
  `studies/world-a-a8-landmarks-code-r2.md` §3–§6 (code-built instanced landmarks,
  sphere-normal placement, MIT credits); `studies/world-a-a7-perf-lite-r1.md` §1–§4
  (render-on-demand loop, capped pixel ratio, draw calls at rest); and
  `studies/hunt-world-a1-runner.md` (three.js r186 on WebGL2 pinned as the engine).
  Pinned stack `world_lab/package.json` lists `three 0.186.1`; the demo's CDN
  importmap `https://cdnjs.cloudflare.com/ajax/libs/three.js/0.186.1/three.module.min.js`
  answered HTTP 200 on 2026-12-17. No hub data, no real prices, no accounts: the demo
  plants its own small list of neutral places near lat 18, lon 52.
- **PLAN:** (1) write this STUDY note; (2) write `check.mjs` with the five DONE WHEN
  checks plus pure-API self-checks and a dependency-free PNG pixel-diff decoder, and
  watch it fail before the module exists; (3) build `roads-traffic.js`: pure helpers
  (`normalizeRoads`, `vehicleCountFor`, `greatCircleAxis`, `latLonToUnit`,
  `createOnDemandLoop`), merged great-circle road ribbons (casing, surface, dashed
  lane) in local anchor coordinates, instanced hub pads/lights at deduped places,
  instanced vehicles on one `InstancedMesh` with phases spread by density, settle
  animation with `update()` returning false at rest, leak-free `setData` replacement
  and `dispose`; (4) build `index.html`: CDN importmap for three.js 0.186.1, plain
  sphere in warm golden key light, three demo data sets behind buttons, HUD, test
  hooks; (5) run `node check.mjs`, tune framing/contrast until both data-change pixel
  diffs exceed 0.5 % and the piece reads clearly, then fill the measured numbers here;
  (6) run `python3 -m pytest -q`.
- **DONE-10/10:** (1) `node world_look/L12-roads-traffic-git22/check.mjs` exits 0 with
  no page error, `still.png` after 5 s at 1707x960, two data changes each differing
  from the previous picture by more than 0.5 % of pixels, 0 frames over 10 s at rest
  once `update()` returns false, and ms/frame over 300 moving frames; (2) `still.png`
  is 1707x960 and committed; (3) README gives the API and data shape, what each number
  looks like on screen, measured ms/frame and which GL ran headless, triangles and
  draw calls, the frames at rest, and the study recipe file and section with credits;
  (4) only `world_look/L12-roads-traffic-git22/` is added; (5) `python3 -m pytest -q`
  passes.

*(Measured numbers and the Check section are filled after the build and the check run.)*
