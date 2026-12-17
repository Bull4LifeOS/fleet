# L18 — the Plan monument

Standalone three.js r186 (WebGL2) module for the world look: a spiral monument whose
lit steps show the goal's done share, with the next step glowing and a holographic
plaque that reads the next short words. Demo: the piece alone on a plain sphere in
warm golden key light, with buttons that change the data.

Meaning in the app: the Plan region's monument. The spiral rises out of the region's
surface; each step is a share of the goal, the lit steps climb from the bottom to
`done / total`, the next step pulses, the central spire fills to the same share, and
the plaque shows the next words. Nothing here is hub data: the demo plants its own
small data list.

## STUDY note (FIRST-GO, written before the first code edit)

- **ASKS:** Build the L18 look piece — the Plan monument: a spiral whose lit steps are
  the goal's done share, with the next step glowing — as a standalone three.js r186
  WebGL2 module with the API `addPiece(scene, camera, opts) -> { setData(data),
  update(dt), dispose() }`, a demo on a plain sphere, a headless-Chrome `check.mjs` at
  1707x960, a committed `still.png`, and a README with measured numbers and the study
  recipe it follows.
- **BEST:** Follow `studies/world-a-a8-landmarks-code-r1.md` §3 #1, #4 and §4 Recipes
  #1/#2 (code-built landmark from LatheGeometry/ExtrudeGeometry primitives, merged
  into one geometry, InstancedMesh for repeated parts, placed on the sphere along its
  normal with `position = normal * radius` and `lookAt(0,0,0)`), plus
  `studies/world-a-a8-landmarks-code-r2.md` §3 #1/#2/#4 (InstancedMesh + Lathe/Extrude
  near landmark; r2's recommended approach of code-first landmarks and no GLB). Use
  `studies/world-a-a5-ring-moons-beacons-r2.md` §4 Recipe #2/#3 (emissive fresnel
  shader, additive blend, `depthWrite: false`) for the glowing next step and crown, and
  `studies/world-a-a7-perf-lite-r1.md` §2 Recipe 1 (render-on-demand loop from the held
  `world_lab/pieces/rest/rest.js`). One extra readable element — the next words — is a
  small Sprite with a CanvasTexture drawn in code (no network, no font file).
- **DATA:** Read first: `studies/world-a-a8-landmarks-code-r1.md` §3 (#1, #2, #4),
  §4 Recipes #1/#2/#3, §5, §6; `studies/world-a-a8-landmarks-code-r2.md` §3 (#1, #2,
  #4, #10), §4 Recipes #1/#2, §5; `studies/world-a-a5-ring-moons-beacons-r2.md` §4
  Recipes #2/#3, §6; `studies/world-a-a9-showcase-refs-r2.md` §5 Recipe 1 (golden
  key-art colour), §7; `studies/world-a-a7-perf-lite-r1.md` §2 Recipe 1, §4;
  `studies/world-a-a1-planet-surface-r1.md` §3 #4 sphere placement; the hunt reports
  `studies/hunt-world-a1-runner.md`..`a6-runner.md` (three.js r186 on WebGL2, cap pixel
  ratio, skip post-processing, 0 frames at rest); `world_lab/pieces/rest/rest.js` (held
  render-on-demand controller); `world_lab/README.md` (ten regions; the board and the
  plan region; draws nothing at rest); the first-wave folders `world_look/L1..L7` on
  main (same API, same `check.mjs`, measured README shape). Stack pinned in
  `world_lab/package.json` (`three 0.186.1`). No hub data; the demo plants its own
  small data list. Study reports are dated 2026-12-16 and were read on 2026-12-17;
  three.js r186 sources are MIT (tag 2026-09-24). No new web research was needed: the
  landmark and emissive recipes already cover this piece.
- **PLAN:** (1) write this STUDY note first; (2) write `check.mjs` with the five
  required checks (page error, 5 s `still.png` at 1707x960, two data changes with PNG
  pixel diff over 0.5 % each, 0 frames over 10 s at rest once update() returns false,
  ms/frame over 300 moving frames) plus in-page module checks; (3) build
  `plan-monument.js` with `addPiece`, `createOnDemandLoop`, `parsePlan`, 20-step
  instanced spiral staircase, central progress spire, base plinth, handrail and trim,
  next-step glow + spark beam, crown orb, CanvasTexture plaque and leak-free dispose;
  (4) build `index.html` with the CDN importmap for three.js 0.186.1, a plain sphere in
  warm golden key light at a three-quarter angle, demo data and buttons that change the
  data, and test hooks; (5) run `check.mjs`, record its measured numbers in this README,
  and run the full pytest suite.
- **DONE-10/10:** (1) `node world_look/L18-plan-monument-git37/check.mjs` exits 0 with
  no page error, `still.png` after 5 s, two data changes each differing by over 0.5 %
  of pixels, 0 frames over 10 s at rest once update() returns false, and ms/frame over
  300 moving frames; (2) `still.png` is 1707x960 and committed; (3) this README gives
  the API and data shape, what each number looks like on screen, measured ms/frame and
  the GL that ran headless, triangles and draw calls, frames at rest, and the study
  recipe with file, section and credits; (4) only
  `world_look/L18-plan-monument-git37/` changed; (5) `python3 -m pytest -q` passes.
