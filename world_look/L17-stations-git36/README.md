# L17 — the Stations

Standalone three.js r186 (WebGL2) module for the world look: one station per
machine, each with three glowing gauge columns (CPU, GPU, RAM) that show live load,
and a dark station with a red beacon when a machine is not ok. Demo: the piece alone
on a plain sphere at a three-quarter angle, with buttons that change the machine list.

## STUDY note (FIRST-GO, written before the first code edit)

- **ASKS:** Build the L17 look piece — one station per machine with CPU, GPU and RAM
  gauge columns — as a standalone three.js r186 WebGL2 module with the API
  `addPiece(scene, camera, opts) -> { setData(data), update(dt), dispose() }`, a demo
  on a plain sphere where buttons change the data, a headless-Chrome `check.mjs` at
  1707x960 (no page error, `still.png` after 5 s, two data changes each with a pixel
  diff over 0.5 %, 0 frames over 10 s at rest, ms/frame over 300 moving frames), a
  committed `still.png`, and a README with measured numbers and the study recipe.
- **BEST:** Build every station code-first from low-poly primitives (lathed/cylinder
  bodies, box manifolds, sphere beacons) merged into a small set of `InstancedMesh`
  draws, following `studies/world-a-a8-landmarks-code-r1.md` §3 #1/#2, §4 Recipes #1
  and #2, and §5 (code-built landmarks beat GLBs at this scale; instancing keeps one
  draw call per part class; placement is normal × radius once at placement). Light the
  demo with the warm golden key-art sun and ACES tone mapping from
  `studies/world-a-a9-showcase-refs-r1.md` §3 (tiny-planet recipe, MIT) and the
  emissive/warm-gold palette of `studies/world-a-a2-atmosphere-light-r2.md`. Run the
  demo on the render-on-demand loop from `studies/world-a-a7-perf-lite-r1.md` §2
  Recipe 1 (held `world_lab/pieces/rest/rest.js`), so after a short settle following
  `setData` the loop stops at 0 frames.
- **DATA:** Read first (2026-12-17): `studies/world-a-a8-landmarks-code-r1.md` §3-§6
  and `world-a-a8-landmarks-code-r2.md` §3-§6 (no gauge-column recipe exists; closest
  are lathe towers, instanced parts, sphere placement and rest gating);
  `studies/world-a-a2-atmosphere-light-r2.md` §4-§6 (warm sun, night emissive, traps);
  `studies/world-a-a7-perf-lite-r1.md` §2-§3 (rest loop, instancing); 
  `studies/world-a-a9-showcase-refs-r1.md` §3 (golden rim/ACES look) and `-r2.md`
  §3-§5; `studies/world-a-a10-camera-labels-pick-r1.md` §3-§6; the six
  `studies/hunt-world-a1..a6-runner.md` studies (held stack: three 0.186.1, WebGL2,
  shared-GPU budget, skip post-processing); and the first-wave `world_look/L1` and
  `world_look/L4` API/check conventions. No hub data: the demo plants its own small
  machine lists.
- **PLAN:** (1) write this STUDY note first; (2) build `stations.js` with
  `addPiece`, `createOnDemandLoop`, `latLonToUnit`, `normalizeStations`, a code-built
  deck and instanced station set, three gauge columns per machine driven by
  `cpu`/`gpu`/`ram`, dark station + red beacon for `ok: false`, smooth settle then
  rest; (3) build `index.html` with the CDN importmap for three.js 0.186.1, plain
  sphere at a three-quarter angle, three demo data sets and buttons, HUD, test hooks;
  (4) build `check.mjs` with Playwright headless Chromium at 1707x960, pixel diffs,
  300-frame benchmark, 10 s rest check and in-page module self-tests; (5) write
  README measured numbers and run the whole pytest suite.
- **DONE-10/10:** (1) `node world_look/L17-stations-git36/check.mjs` exits 0 with no
  page error, `still.png` after 5 s at 1707x960, two data changes each differing by
  >0.5 % pixels, 300 moving frames timed, 0 frames over 10 s at rest; (2) `still.png`
  is 1707x960 and committed; (3) README gives API, data shape, what each number looks
  like on screen, measured ms/frame and GL, triangles and draw calls, rest frame count,
  and recipe file+section with credits; (4) only `world_look/L17-stations-git36/`
  changed; (5) `python3 -m pytest -q` passes.
