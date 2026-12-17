# L9 — the harbour (seat git14)

Standalone three.js r186 (WebGL2) module for the world look: a low-poly harbour with
instanced ships at two quays and three instanced quay cranes that swing once per landed
row. Demo: the piece alone on a plain sphere in warm golden key light, with buttons that
change the data.

Meaning in the app: the harbour region of the planet. `docked` shows as ships moored at
the quays (`min(docked, 12)`); `landedLastHour` shows as one crane swing per landed row
(one of the three cranes swings once per row), then everything rests. Nothing here is
hub data, global state or network I/O: every visual comes from `setData(data)`.

## STUDY note (FIRST-GO, written before the first code edit)

- **ASKS:** Build the L9 look piece — the harbour: low-poly ships at quays and two to
  four cranes, all built in code and instanced; data `{docked: n, landedLastHour: n}`;
  ships at quay number `min(docked, 12)`; each landed row swings one crane once and then
  everything rests — as a standalone three.js r186 WebGL2 module with the API
  `addPiece(scene, camera, opts) -> { setData(data), update(dt), dispose() }`, a demo on
  a plain sphere, a headless-Chrome `check.mjs` at 1707x960, a committed `still.png`, and
  a README with measured numbers and the study recipe it follows.
- **BEST:** Follow `studies/world-a-a8-landmarks-code-r1.md` §3 #2 (InstancedMesh-only
  landmark: repeated hulls/docks cost one draw call per part), §3 #1 and §4 Recipe #1
  (code-built landmark from primitives, merged static geometry, InstancedMesh parts),
  §4 Recipe #2 (place and orient once along the sphere normal), §5 (code-first, no GLB),
  and `studies/world-a-a8-landmarks-code-r2.md` §3 #1/#4/#10 and §4 Recipe #1
  (InstancedMesh + Lathe/Extrude/primitives, per-instance colour, static geometry at
  0 per-frame CPU). Use the harbour-coast palette `(0.15, 0.33, 0.48)` and ocean/foam
  hints from `studies/world-a-a1-planet-surface-r1.md` §3 (harbour coast line 324,
  ocean recipe lines 342-361), the warm golden key light / ACES look from
  `studies/world-a-a9-showcase-refs-r1.md` §4/§5, and the render-on-demand / pixel-ratio
  cap rules from `studies/hunt-world-a1-runner.md` §2/§5 and
  `studies/world-a-a7-perf-lite-r1.md` §2. No study has a ship or crane recipe
  (measured 2026-12-17: zero matches for `crane|quay` in `studies/`; only the harbour
  mentions at a8-r1 lines 12, 60, 65 and a8-r2 line 153), so the hull, sails, quay,
  warehouse, cranes and crane swing are built fresh from three.js r186 primitives.
- **DATA:** Read first on 2026-12-17: `studies/world-a-a8-landmarks-code-r1.md` §3 #1,
  #2, #4, §4 Recipes #1/#2, §5, §6; `studies/world-a-a8-landmarks-code-r2.md` §3 #1,
  #2, #4, #10, §4 Recipe #1, §5, §6; `studies/world-a-a1-planet-surface-r1.md` §3
  (harbour coast palette, ocean/foam recipe); `studies/world-a-a1-planet-surface-r2.md`
  §3 (harbour region silt, line 471) and §6; `studies/world-a-a2-atmosphere-light-r2.md`
  §3/§4 (warm golden key light, shader colour-space includes);
  `studies/world-a-a9-showcase-refs-r1.md` §4/§5 (ACES exposure, golden rim, budget);
  `studies/world-a-a7-perf-lite-r1.md` §2 (render-on-demand controller, pixel-ratio cap);
  `studies/world-a-a10-camera-labels-pick-r2.md` §3 (docked ships as instanced units);
  `studies/hunt-world-a1-runner.md`..`a6-runner.md` (three.js r186 on WebGL2, cap
  pixel ratio, skip post-processing, 0 frames at rest); `world_lab/package.json` (pinned
  `three 0.186.1`); sibling `world_look/L18-plan-monument-git37/` on commit `d3b11723`
  (same API, demo and check shape). Sources fetched 2026-12-17 (HTTP 200): three.js r186
  `InstancedMesh.js`, `BoxGeometry.js`, `PlaneGeometry.js` on
  `raw.githubusercontent.com/mrdoob/three.js/r186/` and the r186.1 CDN module
  `https://cdnjs.cloudflare.com/ajax/libs/three.js/0.186.1/three.module.min.js`.
  three.js is MIT (tag 2026-09-24). Study reports are dated 2026-12-16 and read
  2026-12-17. Demo data is planted in `index.html`; no hub data.
- **PLAN:** (1) write this STUDY note first; (2) write the module with pure helpers
  `parseHarbour`, `latLonToUnit`, `swingSchedule`, `swingDuration` and `addPiece`;
  build code-only geometry: two stone quays, water basin with a rippling emissive-glint
  shader, a timber warehouse with glowing windows and sign, three instanced lattice
  cranes (tower InstancedMesh, swinging jib InstancedMesh with hanging load, beacon
  InstancedMesh), instanced ships (merged hull+cabin body, mast, sails, flags; up to 12
  slots across two quays), instanced bollards and containers, merged emissive windows
  and lamps; (3) schedule one swing per landed row across the three cranes and settle
  to a parked pose so `update(dt)` returns false at rest; (4) write `index.html` demo
  with the three.js 0.186.1 CDN importmap, plain sphere in warm golden key light,
  demo data buttons, on-demand loop and `window.__worldLook` hooks; (5) write
  `check.mjs` checking no page error, `still.png` after 5 s at 1707x960, two data
  changes each >0.5 % pixel diff, 0 frames over 10 s at rest, 300 moving frames
  ms/frame, module helpers and dispose; (6) run `check.mjs`, tune framing so both data
  changes exceed 0.5 %, record measured numbers here, run `python3 -m pytest -q`.
- **DONE-10/10:** (1) `node world_look/L9-harbour-git14/check.mjs` exits 0 with no page
  error, `still.png` after 5 s, two data changes each differing by over 0.5 % of pixels,
  0 frames over 10 s at rest once `update()` returns false, and ms/frame over 300
  moving frames; (2) `still.png` is 1707x960 and committed; (3) this README gives the
  API and data shape, what each number looks like on screen, measured ms/frame and the
  GL that ran headless, triangles and draw calls, frames at rest, and the study recipe
  with file, section and credits; (4) only `world_look/L9-harbour-git14/` changed;
  (5) `python3 -m pytest -q` passes.
