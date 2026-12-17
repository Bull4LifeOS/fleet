# L19 — the Beacons

Standalone three.js r186 (WebGL2) module for the world look: one lighthouse per model
provider. Beam colour shows health (`ok` green, `slow` amber, `down` red) and beam length
shows calls per hour. Demo: the piece alone on a plain sphere at a three-quarter angle in
warm golden key light.

Meaning in the app: the beacons are the **models and keys** region's lighthouses — each
provider gets one tower, so the region reads at a glance which providers answer, which
are slow, and which are down, with traffic volume as the length of the light. Nothing
here is hub data: the demo plants its own small data list with neutral provider labels.

## STUDY note (FIRST-GO, written before the first code edit)

- **ASKS:** Build the L19 look piece — one lighthouse per model provider whose beam colour
  shows health (`ok`/`slow`/`down`) and whose beam length shows calls per hour — as a
  standalone three.js r186 WebGL2 module with the API
  `addPiece(scene, camera, opts) -> { setData(data), update(dt) -> bool, dispose() }`, a
  demo on a plain sphere with buttons that change the data, a headless-Chromium
  `check.mjs` at 1707x960 that also proves the two data changes change the picture by
  more than 0.5 % of pixels, a committed `still.png`, and a README with the measured
  numbers and the study recipe it follows. The piece sits at `{lat, lon}` with a scale on
  a unit planet and stays within 0.05–0.12 across.
- **BEST:** Follow the ranked recipes already in the repo: code-built landmarks from
  lathe primitives with repeated parts as `InstancedMesh` (one draw call per part class),
  placed on the sphere along its normal (`studies/world-a-a8-landmarks-code-r1.md` §4
  Recipes #1 and #2; `studies/world-a-a8-landmarks-code-r2.md` §4 Recipe #1); additive
  fresnel cone beams without any post-process target
  (`studies/world-a-a5-ring-moons-beacons-r2.md` §4 Recipe #2); and the held
  render-on-demand loop with a short settle so the scene draws 0 frames at rest
  (`studies/world-a-a7-perf-lite-r1.md` §2 Recipe 1, the `rest` piece pattern). Data maps
  one instance per provider row; health picks the additive beam/lantern/halo colour and
  calls per hour picks beam length (vertical pillar + short sweeping scan beam) and halo
  radius. All motion (beam growth, scan sweep) happens only during a settled wake window
  and stops when `update(dt)` returns false.
- **DATA:** Read first in this repo (2026-12-16 studies): `studies/world-a-a5-ring-moons-beacons-r1.md`
  STUDY note and `...-r2.md` §3–§8 (beacon beam recipe, fresnel credit, traps, dated
  MIT sources); `studies/world-a-a8-landmarks-code-r1.md` §3–§6 and
  `...-r2.md` §3–§6 (lathe/extrude + InstancedMesh landmark, sphere-normal placement,
  traps, MIT credits); `studies/world-a-a7-perf-lite-r1.md` §1–§4 (render-on-demand
  loop, instancing, capped pixel ratio); `studies/hunt-world-a1-runner.md` (three.js r186
  on WebGL2 is the pinned engine); pinned stack `world_lab/package.json` (`three 0.186.1`,
  also checked on the CDN importmap URL on 2026-12-17: HTTP 200). No hub data; the demo
  plants its own small list of neutral provider names (`provider-a` … `provider-e`).
- **PLAN:** (1) write this STUDY note; (2) write `check.mjs` with the five DONE WHEN
  checks plus API self-checks and a dependency-free PNG pixel-diff decoder, and watch it
  fail before the module exists; (3) build `beacons.js`: pure helpers (`normalizeRows`,
  `healthColor`, `beamLengthFor`, `latLonToUnit`, `createOnDemandLoop`), code-built
  lathe/cone/islet geometry, instanced towers/lanterns/roofs/beams/halos, deterministic
  spiral layout inside one region footprint, settle animation with `update()` returning
  false at rest, leak-free `setData` replacement and `dispose`; (4) build `index.html`:
  CDN importmap for three.js 0.186.1, plain sphere in warm golden key light, three demo
  data sets behind buttons, HUD, test hooks; (5) run `node check.mjs`, tune the framing
  until both data-change pixel diffs exceed 0.5 % and the piece reads clearly, then fill
  the measured numbers here; (6) run `python3 -m pytest -q`.
- **DONE-10/10:** (1) `node world_look/L19-beacons-a/check.mjs` exits 0 with no page
  error, `still.png` after 5 s at 1707x960, two data changes each differing from the
  previous picture by more than 0.5 % of pixels, 0 frames over 10 s at rest once
  `update()` returns false, and ms/frame over 300 moving frames; (2) `still.png` is
  1707x960 and committed; (3) README gives the API and data shape, what each number looks
  like on screen, measured ms/frame and which GL ran headless, triangles and draw calls,
  the frames at rest, and the study recipe file and section with credits; (4) only
  `world_look/L19-beacons-a/` is added; (5) `python3 -m pytest -q` passes.

*(Measured numbers and the Check section are filled after the build and the check run.)*
