# L10 — the launch pad

Standalone three.js r186 (WebGL2) module for the world look: a raised hexagonal launch
pad with a lit ring, a code-built gantry tower, and `N` docking slots around the apron
that light when filled and blink red only while the piece is awake. Demo: the piece
alone on a plain sphere in warm golden key light, with buttons that change the data.

Meaning in the app: the launch pad shows `{slots, filled, red}` at a glance. The pad's
slot bays ring the apron; filled bays glow warm gold, red bays show an alert and blink
only while the piece is awake, and at rest the whole piece holds a steady still frame.
Nothing here is hub data: the demo plants its own small data list.

## STUDY note (FIRST-GO, written before the first code edit)

- **ASKS:** Build the L10 look piece — the launch pad: a raised hex pad, a lit ring, a
  gantry tower, and N docking slots that light when filled — as a standalone three.js
  r186 WebGL2 module with the API
  `addPiece(scene, camera, opts) -> { setData(data), update(dt) -> bool, dispose() }`,
  placed at one point on a radius-1 planet (`opts {lat, lon, scale}`, about 0.05–0.12
  across, never wider than its region), a demo alone on a plain sphere with buttons
  that change the data, a headless-Chrome `check.mjs` at 1707x960 (no page error,
  `still.png` after 5 s, two data changes each with a pixel diff over 0.5 %, 0 frames
  over 10 s at rest once `update()` returns false, ms per frame over 300 moving
  frames), a committed `still.png`, and a README with measured numbers and the study
  recipe it follows. Data shape `{slots: n, filled: n, red: n}`; a red slot blinks only
  while awake; nothing from the hub, no real prices, no fund figures.
- **BEST:** Build the pad, gantry and docking slots entirely in code from three.js r186
  primitives following `studies/world-a-a8-landmarks-code-r2.md` §3 rank 1 and §4
  Recipe #1 ("near landmarks: InstancedMesh of Lathe towers + Extrude bases (one draw
  call)", lines 159–186; credited to three.js r186 `InstancedMesh.js`,
  `LatheGeometry.js`, `ExtrudeGeometry.js`, `BufferGeometryUtils.js`, MIT):
  repeated parts (hex tiers, gantry beams, lamps, deck marks, trim, slot housings, slot
  glows, slot light bars) are `InstancedMesh` batches with per-instance matrices and
  colours, so the whole landmark stays near a dozen draw calls. Place and orient the
  piece along the sphere normal per `studies/world-a-a8-landmarks-code-r1.md` §4
  Recipe #2 (lines 154–168; credited to three.js r186 `Object3D.js`, `Vector3.js`,
  MIT), with the local +Z tangent facing the camera (same pattern as the landed L15
  piece) so the front slots and gantry read at a three-quarter angle. The lit ring's
  warm additive halo and the red-slot blink follow the golden key-art / additive
  `depthWrite: false` guidance in `studies/world-a-a9-showcase-refs-r1.md` §4 Recipe #2
  (StarKnightt/tiny-planet, MIT, lines 144–171) and the palette in
  `studies/world-a-a1-planet-surface-r1.md` §4 (lava forge gold `(0.85,0.62,0.22)`,
  lighthouse/HQ warm cream `(0.90,0.86,0.70)`). Render-on-demand loop follows
  `studies/world-a-a7-perf-lite-r1.md` §2 Recipe 1 and the held
  `world_lab/pieces/rest/rest.js`: `update()` returns true only while the piece is
  awake (settle after a data change, or `setMotion(true)`), and returns false at rest
  so the app draws 0 frames. No GLB: the a8 studies rank code-built landmarks first
  and the launch pad has no art-authored hero model.
- **DATA:** Read first on 2026-12-17 (studies dated 2026-12-16):
  `studies/world-a-a8-landmarks-code-r2.md` §3 rank 1, §4 Recipe #1, §5, §6 traps;
  `studies/world-a-a8-landmarks-code-r1.md` §3, §4 Recipe #2 (sphere placement along
  normal), §6 traps; `studies/world-a-a9-showcase-refs-r1.md` §4 Recipe #2 (golden
  key-art rim + ACES bloom, MIT credit); `studies/world-a-a9-showcase-refs-r2.md`
  (additive/emissive shells); `studies/world-a-a7-perf-lite-r1.md` §2 Recipe 1
  (render-on-demand) and §4 traps; `studies/world-a-a1-planet-surface-r1.md` §3/§4
  (unit-radius planet, palette, GLSL1-style ShaderMaterial on r186 WebGL2) and
  `studies/world-a-a1-planet-surface-r2.md` §6; `studies/world-a-a2-atmosphere-light-r2.md`
  (warm daylight + ACES/colorspace); `studies/hunt-world-a1-runner.md`..`a6-runner.md`
  (bare three.js r186 = 0.186.1 on WebGL2, cover pass, 0 frames at rest);
  `world_lab/pieces/rest/rest.js` (held render-on-demand controller); the landed
  first-wave sibling folders in `world_look/` on main (same API and check shape).
  No study covers a launch pad, gantry or docking slots specifically, so those are
  built from the landmark, placement, emissive and perf recipes above. Sources are
  free/open: three.js r186 MIT, the credited showcase demos MIT. Demo data is a small
  planted list; no hub data, no network in the module.
- **PLAN:** (1) write this STUDY note before any code edit; (2) write `check.mjs` as
  the row's executable check (local server + Playwright loader with `/tmp/pw` and
  `world_lab/node_modules` fallbacks + minimal PNG decoder, pure-helper checks,
  awake/rest checks, 300-frame moving benchmark, 0-frame 10 s rest, lifecycle); (3)
  implement `launch-pad.js`: pure helpers (`parsePadData`, `slotState`,
  `latLonToUnit`, `createOnDemandLoop`), raised hex pad (instanced bevel tiers +
  painted deck marks + hex trim), lit ring (solid torus + additive halo shader with
  awake pulse/sweep), instanced beam gantry with boom arm, hoist cable, floodlamps and
  top beacon, N instanced docking slots (housings, glow pads, indicator bars) placed
  on the front arc with per-instance colours, red blink only while awake, settle
  window that ends at rest, leak-free `dispose`; (4) build `index.html` on a plain
  sphere in warm golden key light with three data buttons, HUD and `window.__worldLook`
  hooks; (5) run `check.mjs`, iterate on still quality and measured numbers, fill the
  README results; (6) run `python3 -m pytest -q` and hold every DONE WHEN line.
- **DONE-10/10:** (1) `node world_look/L10-launch-pad-git17/check.mjs` exits 0: no
  page error, `still.png` after 5 s at 1707x960, data changed twice with pixel diff
  over 0.5 % each time, 0 frames over 10 s at rest once `update()` returns false, ms
  per frame over 300 moving frames; (2) `still.png` 1707x960 committed; (3) README
  gives API and data shape, what each number looks like on screen, measured ms/frame
  and which GL ran headless, triangles and draw calls, frames at rest, and the study
  recipe with file/section and credits; (4) all five files in the folder and only
  `world_look/L10-launch-pad-git17/` changed; (5) `python3 -m pytest -q` passes; (6)
  no hub data, no keys, no real prices, no fund figures.

## What it builds

(to fill after build)
