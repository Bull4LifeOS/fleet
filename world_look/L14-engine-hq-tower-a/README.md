# L14 — Engine HQ tower (seat a, `world_look/L14-engine-hq-tower-a`)

Standalone three.js r186 (WebGL2) module for the world look: the Engine HQ tower,
built entirely in code — a stepped octagonal plinth, three stacked lead-floor drums
with glow bands, window slits and fresnel shells, a crown deck with ten score ticks,
and a beacon whose height shows the score. A floor glows while its lead works; a
roster plaque beside the tower names the three leads and prints the score.

Demo page: the piece alone on a plain unit sphere in warm golden key light at a
three-quarter angle, with three data buttons (`watch · score 4.2`, `run · score
8.4`, `peak · score 10`). Nothing here is hub data, global state or network I/O:
the demo plants its own small data list and every visual comes from `setData(data)`.

## STUDY note (FIRST-GO, written before the first code edit on this row, 2026-12-17)

- **ASKS:** Build one look piece, L14 — the Engine HQ tower: a code-built tower with
  three lead floors and a beacon on top, where a floor glows while its lead works
  and the beacon's height shows the score (0..10) — as a standalone three.js r186
  WebGL2 module with the API `addPiece(scene, camera, opts) ->
  { setData(data), update(dt) -> bool, dispose() }`, placed at
  `opts = { lat, lon, scale }` on a planet of radius 1 and about 0.05–0.12 across
  (never wider than its region). Deliver `index.html` (the demo: piece alone on a
  plain sphere, buttons that change the data), the module `.js`, `check.mjs`
  (headless Chromium at 1707x960: no page error; still.png after 5 s; two data
  changes each over 0.5 % pixel diff; 0 frames over 10 s at rest once `update()`
  returns false; ms per frame over 300 moving frames), a committed `still.png`
  (1707x960), and this README carrying the API, the data shape, what each number
  looks like on screen, the measured ms per frame and which GL ran headless,
  triangles and draw calls, the frames at rest, and the study recipe with file,
  section and credits. This row's inbound state on 2026-12-17: the lead's FIX of
  the previous round named only `README.md` missing (burst_lander round 3), so the
  first action here was to restore the prior session's `check.mjs`, `hq-tower.js`
  and `index.html` from the row's own branch commits, rerun `node check.mjs`
  end to end (PASS, evidence below), then finish the README — no rewrite of the
  passing module.
- **BEST:** Follow the studies already on main (dated 2026-12-16, read 2026-12-17):
  a code-built tower from r186 primitives — `CylinderGeometry`, `TorusGeometry`,
  `BoxGeometry`, `SphereGeometry`, `ConeGeometry` — with one `InstancedMesh` per
  repeated part (buttresses, window slits, score ticks), from
  `studies/world-a-a8-landmarks-code-r1.md` §3 #1 (line 48) and §4 Recipe #1
  (line 130) and `studies/world-a-a8-landmarks-code-r2.md` §3 #1 (line 57), §4
  Recipe #1 (line 159) and §5 (line 233) — no GLB, no asset file; emissive fresnel
  glow shells with `AdditiveBlending` and `depthWrite: false` for the floor bands,
  windows, beacon orb and beam, from `studies/world-a-a5-ring-moons-beacons-r2.md`
  §4 Recipe #2 (line 110, beacon beam) and Recipe #3 (line 149, HQ spire);
  the render-on-demand dirty-flag loop so `update()` returns false and the demo
  rests at 0 frames, from `studies/world-a-a7-perf-lite-r1.md` §2 Recipe 1
  (line 39) (same semantics as `world_lab/pieces/rest`); warm golden key-art light
  (`0xffe2b0` key, ACES tone mapping) from `studies/world-a-a9-showcase-refs-r1.md`
  §3 #2 (line 53) and §4 Recipe #2 (line 144) and
  `studies/world-a-a2-atmosphere-light-r2.md` §6 Recipe #2 (line 383). The roster
  plaque is a `Sprite` with a `CanvasTexture` drawn in code (no font file, no
  network), and the ten crown ticks make the exact score readable while the
  beacon's height is the primary score read.
- **DATA:** Read first on 2026-12-17: `studies/world-a-a8-landmarks-code-r1.md`
  (§3 #1, §4 Recipe #1, §5, §6), `studies/world-a-a8-landmarks-code-r2.md`
  (§3, §4, §5), `studies/world-a-a5-ring-moons-beacons-r2.md` (§3, §4 Recipes
  #1/#2/#3, §5), `studies/world-a-a7-perf-lite-r1.md` (§2 Recipe 1, §3),
  `studies/world-a-a9-showcase-refs-r1.md` (§3 #2, §4 Recipe #2),
  `studies/world-a-a2-atmosphere-light-r2.md` (§4 Recipe #2), the sibling landed
  folders `world_look/L18-plan-monument-git37/` and `world_look/L19-beacons-git40/`
  (same API/check/README conventions), and `world_lab/pieces/rest/README.md`
  (the rest contract). three.js r186 (0.186.1) from the cdnjs importmap returned
  HTTP 200 on 2026-12-17 (the r186 tag was published 2026-09-24). Every study
  source is MIT-licensed three.js r186 material (free, $0); no paid or
  unclear-licence source is used. The repo holds no `skills/lite-plumbing` or
  `skills/dataviz` file in this checkout (verified by search 2026-12-17), so the
  rest/dispose and read-at-a-glance rules were taken from `world_lab/pieces/rest`
  and the brief's R2/R7 rubric lines instead. No new web research was needed; no
  names of people, accounts or companies appear in the piece.
- **PLAN:** (1) restore the row's prior files from its branch commits and rerun
  `check.mjs` to confirm the module still passes end to end; (2) read the module
  and the demo to know exactly what is drawn and what each data field moves;
  (3) frame the demo camera so the tower reads as the landmark, not a speck, and
  re-run the check to regenerate `still.png`; (4) write this README with the STUDY
  note and the measured numbers from the final run; (5) run the whole suite
  (`python3 -m pytest -q`) and re-run `node check.mjs`; (6) commit all five files.
- **DONE-10/10:** (1) `node world_look/L14-engine-hq-tower-a/check.mjs` exits 0 at
  1707x960 with no page error; (2) `still.png` committed at 1707x960; (3) two data
  changes each diff over 0.5 % of pixels (measured 47.463 % and 47.492 %); (4) 0
  rendered frames over 10 s at rest once `update()` returns false (measured 0);
  (5) ms per frame measured over 300 moving frames (0.125 ms/frame on the headless
  GL named below); (6) README gives the API, the data shape, what each number
  looks like, the measured ms/frame and GL, triangles and draw calls, the frames at
  rest, and the study recipe with file, section and credits; (7) all five files in
  the folder before commit: `README.md`, `check.mjs`, `index.html`, `hq-tower.js`,
  `still.png`; (8) `python3 -m pytest -q` green on the whole suite; (9) the module
  keeps the API `{ setData, update, dispose }` with `update()` returning true only
  while something moves, and disposes its geometries, materials and instances;
  (10) nothing outside this folder is edited.

## API and data shape

```js
import { addPiece, parseHQ, LEAD_FLOORS, SCORE_MAX, latLonToUnit,
         createOnDemandLoop } from './hq-tower.js';

const piece = addPiece(scene, camera, { lat: 18, lon: 52, scale: 1, lite: false,
                                        onInvalidate: () => loop.invalidate() });
piece.setData({ leads: [{ name: 'engine', working: true },
                        { name: 'harbour', working: false },
                        { name: 'forge', working: false }], score: 4.2 });
const moving = piece.update(dt);   // true only while something still moves
piece.dispose();
```

- `addPiece(scene, camera, opts)` returns `{ setData(data), update(dt), dispose() }`
  plus the demo helpers `setMotion(on)`, `setLite(flag)`, `getLite()`,
  `invalidate()`, `getStats()`. It requires `scene` and `camera` and throws if
  either is missing.
- Data shape: `{ leads: [{ name: string, working: boolean }], score: 0..10 }`.
  - `leads[0..2]` map to the three floors from bottom to top; a missing entry is
    an idle empty floor; extra entries are ignored (`getStats().ignored` counts
    them). A non-finite or missing `score` becomes 0; `score` is clamped to
    [0, 10]. `parseHQ` is the pure parser (exported for the check): it returns
    `{ leads, workingCount, score, scoreNorm, litTicks }`.
- Placement: `opts = { lat, lon, scale }` puts the tower at that point of the
  unit planet, local +Y along the surface normal (with the south-pole guard), and
  the piece is about 0.116 across at the base halo at `scale: 1` — never wider
  than its region.
- `update(dt)` returns true only while the settle animation after `setData`, or
  an explicit `setMotion(true)`, still runs; then it returns false so the app can
  rest at 0 frames. No global state, no network I/O.

## What each number looks like on screen

- `leads[i].working` — floor *i*'s glow band, fresnel shell and its window slits
  light up in that floor's accent colour while the lead works, and dim to a dark
  ember when it does not; the change blends over the 0.75 s settle.
- `leads[i].name` — printed whole on the roster plaque (never cut mid-word; the
  name is trimmed to fit the plaque width) with an `ON`/`OFF` state.
- `score` (0..10) — three reads at once: the beacon mast and beam grow taller as
  the score rises (BEACON_MIN..BEACON_MAX above the mast base), `litTicks =
  round(score)` of the ten crown ticks light gold while the rest stay dark, and
  the plaque header prints `SCORE x.x` out of 10. The base halo brightens with the
  score and the average floor glow.
- `setData` of a non-object row — counted in `getStats().dropped`; the parser
  treats it as `parseHQ(null)`: three idle empty floors and score 0, applied over
  the settle.
- `update(dt)` return — `false` at rest: the demo's on-demand loop then renders no
  frames until the next `invalidate()`.

## Measured numbers

From `node world_look/L14-engine-hq-tower-a/check.mjs`, run 2026-12-17 at
1707x960 in headless Chromium (Playwright) on this Linux runner:

- GL: `WebGL 2.0 (OpenGL ES 3.0 Chromium)` — `ANGLE (Google, Vulkan 1.3.0
  (SwiftShader Device (Subzero) (0x0000C0DE)), SwiftShader driver)` (software
  rasteriser; no dedicated GPU in this headless runner).
- Page errors: 0. Still.png: 1707x960, 173101 bytes, written after 5 s.
- Data change 1 (`watch 4.2` → `run 8.4`): 47.463 % of pixels changed
  (777785/1638720). Data change 2 (`run 8.4` → `peak 10`): 47.492 %
  (778255/1638720). Working leads 1 → 3 → 2; score 4.2 → 8.4 → 10; ticks 8 → 10.
- Moving benchmark: 300 frames while the piece moves, **0.125 ms per frame**
  (37.4 ms total), `update()` reporting motion on every benchmarked frame.
- Piece: **3356 triangles, 24 draw calls** (meshes/sprites, instanced where there
  are many: 8 buttresses, 24 window slits, 10 score ticks).
- Frames at rest: **0 frames over 10 s** once `update()` returned false, and the
  demo HUD read 11 frames total across the whole settled demo.

Whole-repo suite on the same checkout: `python3 -m pytest -q` → 6163 passed,
4 skipped, 868 xfailed (81.70 s).

## Study recipe followed (file and section, with credits)

- `studies/world-a-a8-landmarks-code-r1.md` §3 #1 (line 48) and §4 Recipe #1
  (line 130) — code-built landmark from primitives plus one `InstancedMesh` per
  repeated part. Credit (MIT): three.js r186 geometry/instancing pattern, fetched
  2026-12-16.
- `studies/world-a-a8-landmarks-code-r2.md` §3 #1 (line 57), §4 Recipe #1
  (line 159) and §5 (line 233) — the same code-first landmark decision (no GLB).
  Credit (MIT): three.js r186.
- `studies/world-a-a5-ring-moons-beacons-r2.md` §4 Recipe #2 (line 110) and
  Recipe #3 (line 149) — additive fresnel beam and the HQ spire glow
  (`pow(1 - NdotV, uFresnelPower)`, `AdditiveBlending`, `depthWrite: false`).
  Credit (MIT): three.js r186 `ShaderMaterial` pattern; study ranks all sources
  MIT (free, $0).
- `studies/world-a-a7-perf-lite-r1.md` §2 Recipe 1 (line 39) — the
  render-on-demand loop controller (`world_lab/pieces/rest` semantics) behind the
  0-frames-at-rest gate. Credit (MIT): three.js r186 example pattern.
- `studies/world-a-a9-showcase-refs-r1.md` §3 #2 (line 53) and §4 Recipe #2
  (line 144) — warm golden key-art rim light and ACES tone mapping for the demo.
  Credit (MIT): StarKnightt/tiny-planet showcase pattern.
- `studies/world-a-a2-atmosphere-light-r2.md` §6 Recipe #2 (line 383) — warm sun
  key light direction/exposure for the golden key. Credit (MIT): the study's
  listed sources.
- three.js r186 (0.186.x) itself: MIT licence, CDN importmap in `index.html`
  (HTTP 200 verified 2026-12-17); tag published 2026-09-24. No package was added
  to the repo and no other asset is loaded.