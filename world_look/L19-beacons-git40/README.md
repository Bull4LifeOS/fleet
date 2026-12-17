# L19 — the Beacons (seat git40)

Standalone three.js r186 (WebGL2) module for the world look: one lighthouse per model
provider. The beam colour shows provider health (green = ok, amber = slow, red = down)
and the beam length shows calls per hour. Demo: the piece alone on a plain sphere at a
three-quarter angle in warm golden key light, with buttons that change the data.
Nothing here is hub data: the demo plants its own small fictional list.

## STUDY note (FIRST-GO, written before the first code edit, 2026-12-17)

- **ASKS:** Build `world_look/L19-beacons-git40/` — the L19 look piece, one lighthouse per
  model provider with beam colour = health (`ok` green / `slow` amber / `down` red) and
  beam length = calls per hour (`perHour`) from
  `[{provider, health: 'ok'|'slow'|'down', perHour: n}]` — as a standalone three.js
  r186 WebGL2 module with the API
  `export function addPiece(scene, camera, opts) -> { setData(data), update(dt) -> bool, dispose() }`,
  sitting at one point on a radius-1 planet (`opts` gives `{lat, lon, scale}`, about
  0.05–0.12 across, never wider than its region), no global state, no network, no hub
  data. Ship `index.html` (plain sphere demo, buttons changing the data), `check.mjs`
  (Playwright headless Chrome 1707x960: no page error, `still.png` after 5 s, data
  changed twice with pixel diff > 0.5 % each time, 0 frames over 10 s at rest once
  update() returns false, ms/frame over 300 moving frames), committed `still.png`, and
  this README with API, data shape, what each number looks like, measured numbers, GL,
  triangles, draw calls, rest frames, and study recipe credits. Only this folder changes;
  `python3 -m pytest -q` passes.
- **BEST:** Follow `studies/world-a-a5-ring-moons-beacons-r2.md` §4 Recipe #2 (open-ended
  cone beam with additive fresnel `ShaderMaterial`, `depthWrite: false`, no post-process
  target) for the beams; `studies/world-a-a8-landmarks-code-r2.md` §4 Recipe #1 (lathe
  lighthouse profile, built in code, repeated parts in one `InstancedMesh` each) and
  `studies/world-a-a8-landmarks-code-r1.md` §3 #1/#6 (one InstancedMesh per landmark
  class) for the towers, bands, lanterns, roofs and rocks; recipe #2 of `...-r1.md` for
  placement along the surface normal with a pole guard; `studies/world-a-a9-showcase-refs-r1.md`
  §1 (tiny-planet, MIT, golden key-art planet with village lighthouse) as the look
  reference only; `studies/world-a-a7-perf-lite-r1.md` §2 Recipe 1 (render-on-demand
  loop, from the held `world_lab/pieces/rest/rest.js`) so the piece rests at 0 frames;
  and `studies/world-a-a2-atmosphere-light-r2.md` (warm golden key light, ACES tone
  mapping, `#include <tonemapping_fragment>` / `#include <colorspace_fragment>` in
  custom shaders). No post-process bloom: additive beams carry the glow.
- **DATA:** Studies read first (all dated 2026-12-16, fetched live in their runs):
  `studies/world-a-a5-ring-moons-beacons-r1.md` and `-r2.md`; `studies/world-a-a8-landmarks-code-r1.md`
  and `-r2.md`; `studies/world-a-a6-space-post-r1.md` and `-r2.md`;
  `studies/world-a-a7-perf-lite-r1.md` and `-r2.md`; `studies/world-a-a2-atmosphere-light-r1.md`
  and `-r2.md`; `studies/world-a-a1-planet-surface-r2.md`; `studies/world-a-a9-showcase-refs-r1.md`
  and `-r2.md`; `studies/world-a-a10-camera-labels-pick-r1.md` and `-r2.md`;
  `studies/hunt-world-a1-runner.md`..`a6-runner.md`. Stack pinned in
  `world_lab/package.json`: three 0.186.1 (r186, MIT); CDN importmap
  `https://cdnjs.cloudflare.com/ajax/libs/three.js/0.186.1/three.module.min.js` fetched
  2026-12-17 (HTTP 200). What the studies leave open for L19, decided here and tested:
  (a) health -> beam/lantern colour: ok `#3dff8a`, slow `#ffb02e`, down `#ff3b30`;
  (b) perHour -> beam length: 0 -> no beam, else `0.008 + 0.042 *
  log1p(perHour)/log1p(10000)` world units at scale 1, saturating at 0.05 so every beam
  stays inside the 0.12 region budget; (c) lat/lon convention `n = (cos lat cos lon,
  sin lat, cos lat sin lon)`, matching L7 and the a10-r2 pick formula; (d) providers are
  laid out in one ring of radius 0.024 (two rings above 8) on a 0.10-wide rocky headland.
  No hub data, no real provider names, no fund figures.
- **PLAN:** TDD, tests first. (1) Write this STUDY note. (2) Write `check.mjs` with the
  five required checks plus pixel-diff PNG decode and module API self-checks; watch it
  fail before the module exists. (3) Write `beacons.js`: pure exported helpers
  (`parseLatLon`, `latLonToUnit`, `beamLengthFor`, `parseRows`, `planPositions`,
  `HEALTH_COLORS`), `createOnDemandLoop`, and `addPiece` building a seeded rocky
  headland, instanced lighthouses (plinth, lathe tower, bands, gallery, lantern, roof,
  finial, door, lit windows) and one additive fresnel cone beam per provider. (4) Write
  `index.html`: CDN importmap, plain sphere in warm golden key light, three-quarter
  camera, HUD, three data buttons, on-demand loop, `window.__worldLook` hooks. (5) Run
  `node world_look/L19-beacons-git40/check.mjs`, fix to green, record measured numbers
  here. (6) Run `python3 -m pytest -q`; independent checker + reviewer re-read of diff.
- **DONE-10/10:** (1) `node world_look/L19-beacons-git40/check.mjs` exits 0 with no page
  error; (2) `still.png` written after 5 s at 1707x960 and committed; (3) data changed
  twice with > 0.5 % pixel diff each time; (4) 0 frames over 10 s at rest once update()
  returns false; (5) ms per frame measured over 300 moving frames; (6) one lighthouse
  per provider, beam colour = health, beam length increases with calls per hour;
  (7) only `world_look/L19-beacons-git40/` changes, five files; (8) README carries API,
  data shape, what each number looks like, measured ms/frame + GL, triangles/draw calls,
  rest frames, recipe file+section with credits; (9) all exported helpers and lifecycle
  have tests run by `check.mjs`; (10) `python3 -m pytest -q` passes and an independent
  checker + reviewer confirm the diff against the brief.

## What it builds

(measured sections follow after the first check run)
