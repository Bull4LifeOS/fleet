# L14 — Engine HQ tower (seat b)

Standalone three.js r186 (WebGL2) module for the world look: a code-built HQ tower
with three stacked lead floors and a beacon on top. A floor glows while its lead is
working, and the beacon grows taller as the score rises from 0 to 10. Demo: the piece
alone on a plain sphere in warm golden key light, with three data buttons.

Nothing here is hub data, global state or network I/O: the demo plants its own small
data list, and every visual comes from `setData(data)`.

## STUDY note (FIRST-GO, written before the first code edit)

- **ASKS:** Build the L14 look piece — the Engine HQ tower: three lead floors lit while
  each lead works, and a beacon whose height shows the score (0..10) — as a standalone
  three.js r186 WebGL2 module with the API `addPiece(scene, camera, opts) ->
  { setData(data), update(dt) -> bool, dispose() }`, placed at `opts = { lat, lon,
  scale }` on a planet of radius 1 and about 0.05–0.12 across (never wider than its
  region). Deliver `index.html` (demo on a plain sphere with buttons that change the
  data), the module `.js`, `check.mjs` (headless Chromium at 1707x960: no page error,
  5 s `still.png`, two data changes each >0.5 % pixel diff, 0 frames over 10 s at rest
  once `update()` returns false, ms/frame over 300 moving frames), a committed
  `still.png` (1707x960), and this README with the API, data shape, what each number
  looks like, measured ms/frame and GL, triangles and draw calls, frames at rest, and
  the study recipes with file, section and credits.
- **BEST:** Follow the studies already on main (all dated 2026-12-16, read 2026-12-17):
  code-first landmarks from r186 primitives — `CylinderGeometry`/`LatheGeometry`/
  `BoxGeometry`/`TorusGeometry` plus one `InstancedMesh` per repeated part — from
  `studies/world-a-a8-landmarks-code-r1.md` §3 #1/#4, §4 Recipes #1/#2 and
  `studies/world-a-a8-landmarks-code-r2.md` §3 #1/#4, §5 (no GLB, no asset file);
  sphere placement `position = normal * radius` with a quaternion aligning local +Y to
  the surface normal and a pole guard from `world-a-a8-landmarks-code-r1.md` §4
  Recipe #2 / §6; emissive fresnel additive glow (`AdditiveBlending`, `depthWrite:
  false`) from `studies/world-a-a5-ring-moons-beacons-r2.md` §4 Recipes #2/#3 for the
  floor bands, windows, beacon orb and beam; the render-on-demand dirty-flag loop from
  `studies/world-a-a7-perf-lite-r1.md` §2 Recipe 1 (same semantics as
  `world_lab/pieces/rest/rest.js`) so `update()` returns false and 0 frames render at
  rest; the warm golden key-art palette (`0xf5c870` rim, ACES tone mapping) from
  `studies/world-a-a9-showcase-refs-r1.md` §4 Recipe #2 and
  `studies/world-a-a9-showcase-refs-r2.md` §5 Recipe 1. The lead names are drawn on a
  small `Sprite` with a `CanvasTexture` in code (no font file, no network), following
  the plaque pattern already used in `world_look/L18-plan-monument-git37`. The score
  also lights a 10-tick ring on the crown so the exact value is readable, while the
  beacon's height is the primary score read.
- **DATA:** Read first (2026-12-17): `studies/world-a-a8-landmarks-code-r1.md` (§3, §4
  Recipes #1/#2, §5, §6), `studies/world-a-a8-landmarks-code-r2.md` (§3, §4, §5, §6),
  `studies/world-a-a5-ring-moons-beacons-r1.md` and `-r2.md` (§4 Recipes #2/#3, §6),
  `studies/world-a-a7-perf-lite-r1.md` (§2 Recipe 1, §4), `studies/world-a-a9-showcase-refs-r1.md`
  and `-r2.md` (§4/§5 golden key light, §7 traps), `studies/world-a-a10-camera-labels-pick-r1.md`
  and `-r2.md` (camera three-quarter framing), `studies/world-a-a1-planet-surface-r1.md`
  (sphere placement), and the hunts `studies/hunt-world-a1-runner.md`..`a6-runner.md`
  (three.js r186 on WebGL2, no WebGPU, cap pixel ratio, skip post-processing, 0 frames
  at rest). Repo holdings: `world_lab/package.json` (`three 0.186.1`,
  `@types/three 0.186.0`), `world_lab/README.md` (ten regions; draws nothing at rest),
  `world_lab/pieces/rest/README.md` and `rest.js` (on-demand loop contract),
  `world_lab/pieces/terrain/README.md` (one-InstancedMesh pattern), and the landed
  look folders `world_look/L18-plan-monument-git37/` and `L19-beacons-git40/`
  (same API/check conventions). three.js r186 tag published 2026-09-24; all study
  sources fetched 2026-12-16 (MIT for three.js and the cited code recipes). The
  three.js 0.186.1 CDN asset returned HTTP 200 on 2026-12-17. No new web research was
  needed; no names of people, accounts or companies appear in the piece. Only
  `world_look/L14-engine-hq-tower-b/` is written.
- **PLAN:** (1) write this STUDY note first; (2) write `check.mjs` first and watch it
  fail before the module exists; (3) build `hq-tower.js` with pure helpers
  (`parseHQ`, `latLonToUnit`, `createOnDemandLoop`), the code-built tower (stepped
  octagonal plinth, three stacked floor drums with glowing band + 8 windows each,
  buttress columns, crown deck with 10 score ticks, score-height beacon mast + beam +
  orb, base halo, CanvasTexture roster plaque), smooth settle on `setData`, a
  `setMotion` benchmark hook, and leak-free `dispose`; (4) write `index.html` with the
  three.js 0.186.1 CDN importmap, plain sphere in warm key light at a three-quarter
  angle, three demo data states, HUD, and `window.__worldLook` hooks; (5) run
  `check.mjs`, inspect the still, fix the look until every number is clearly readable,
  record the measured numbers in this README; (6) run `node check.mjs` and
  `python3 -m pytest -q`.
- **DONE-10/10:** (1) `node world_look/L14-engine-hq-tower-b/check.mjs` exits 0 with
  no page/console error, `still.png` after 5 s at 1707x960, two button-driven data
  changes each over 0.5 % pixel diff, 0 frames over 10 s at rest once `update()`
  returns false, and finite ms/frame over 300 moving frames; (2) `still.png` is
  1707x960 and committed; (3) this README gives the API and data shape, what each
  number looks like on screen, measured ms/frame and the headless GL, triangles and
  draw calls, frames at rest, and the study recipes with file, section and credits;
  (4) all five files (index.html, hq-tower.js, check.mjs, still.png, README.md) are in
  the folder and only that folder changed; (5) `python3 -m pytest -q` passes.

## API and data shape

```js
import { addPiece } from './hq-tower.js';

const piece = addPiece(scene, camera, {
  lat: 18, lon: 52, scale: 1, onInvalidate: () => loop.invalidate(),
});
piece.setData({
  leads: [
    { name: 'engine', working: true },
    { name: 'harbour', working: false },
    { name: 'forge', working: true },
  ],
  score: 7.5,
});
piece.update(dt);   // returns true only while the settle/motion is still running
piece.dispose();    // removes the group and frees GPU resources
```

Data shape: `{ leads: [{ name: string, working: boolean }], score: 0..10 }`.
`leads[0..2]` map to the three stacked floors from bottom to top; missing entries are
treated as an idle empty floor and extra entries are ignored. `score` is clamped to
`[0, 10]`; non-finite values become `0`. The module also exports `parseHQ`,
`latLonToUnit`, `createOnDemandLoop`, `LEAD_FLOORS` (3) and `SCORE_MAX` (10).

## What each number looks like on screen

- **`leads[i].working`** — floor `i` (bottom, middle, top) has an octagonal gallery
  drum with a glowing band, 8 window slits and a soft additive fresnel shell. While
  the lead works the floor burns in its warm accent colour (gold, amber-orange, pale
  gold) and its row on the roster plaque reads `ON`; when idle the band and windows
  fall to a dark ember and the row reads `OFF`. All three floors lighting or dimming
  change the base halo and the whole tower's warmth.
- **`leads[i].name`** — printed on the small roster plaque (`Sprite` with a
  `CanvasTexture` drawn in code) beside the tower, with a dot, the name and `ON`/`OFF`.
- **`score` (0..10)** — sets the beacon's height: the mast, glowing beam and top orb
  rise linearly from a short stub at 0 to a tall spire at 10 (height uses the full
  score range, not just the integer part). At the same time the 10 radial ticks on the
  crown light up in proportion to `score` (the fractional next tick is partly lit), and
  the beacon glow warms slightly. The plaque header also prints the numeric score.
- **settle** — `setData` blends floors, beacon height and ticks over 0.75 s, then
  `update(dt)` returns false so the render loop rests at 0 frames.

## Measured numbers

(to fill from `node check.mjs` after the build)
