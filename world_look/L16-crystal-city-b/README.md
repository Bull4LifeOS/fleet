# L16 — the Crystal city

Standalone three.js r186 (WebGL2) module for the world look: a code-built crystal
cluster on the planet surface, **one crystal facet per page**, glowing while its page is
fresh and dim, cracked once its page is stale. Demo: the piece alone on a plain sphere at
a three-quarter angle in warm golden key light, with buttons that change the data.

Meaning in the app: the cluster is the **app and site's page freshness** read in one
glance. Each row is one page; each page owns one glowing facet. Nothing here is hub
data: the demo plants its own small data list.

## STUDY note (FIRST-GO, written before the first code edit)

- **ASKS:** Build the L16 look piece — a crystal cluster for the app and the site with one
  facet per page from `[{page, ageMin, limitMin}]`, glowing while fresh and dim, cracked
  once stale — as a standalone three.js r186 WebGL2 module with the API
  `addPiece(scene, camera, opts) -> { setData(data), update(dt) -> bool, dispose() }`, a
  demo on a plain sphere with data-changing buttons, a headless-Chromium `check.mjs` at
  1707x960, a committed `still.png`, and a README with measured numbers and the study
  recipe it follows.
- **BEST:** Code-built crystal shards (no GLB, no texture): one `InstancedMesh` of a
  faceted shard geometry with a broad front facet, one instance per page, drawn in one
  custom `ShaderMaterial` draw call. Per-instance attributes carry freshness, crack
  strength and a seed; the fragment shader lights the fresh facet in cool emissive glow
  with a warm golden core, and turns a stale facet dim with procedural jagged crack lines
  in facet UV space. A low faceted plinth grounds the cluster and a thin rim ring shows
  the fresh share (`fresh / total`). All motion (settle rise, shimmer, slow turn) runs only
  while `update(dt)` returns true; the render-on-demand loop then rests at 0 frames.
  Follows `studies/world-a-a5-ring-moons-beacons-r2.md` §4 Recipe #3 (crystal spire
  fresnel/emissive), `studies/world-a-a8-landmarks-code-r1.md` §3 #1/#2/#4 and §4 #1/#2
  (code-built prismatic landmark, instancing, sphere-normal placement),
  `studies/world-a-a8-landmarks-code-r2.md` §3 #1/#4/#10 and §4 #1 (one InstancedMesh,
  merged cluster, biome tint) and `studies/world-a-a7-perf-lite-r1.md` §2 Recipe 1
  (render-on-demand loop).
- **DATA:** Read first (2026-12-17): `studies/world-a-a5-ring-moons-beacons-r2.md` §3
  rank 3, §4 Recipes #2/#3, §5, §6, §8; `studies/world-a-a8-landmarks-code-r1.md` §3
  #1/#2/#4, §4 Recipes #1/#2, §5, §6; `studies/world-a-a8-landmarks-code-r2.md` §3
  #1/#4/#10, §4 Recipe #1, §5, §6; `studies/world-a-a1-planet-surface-r2.md` §4 GLSL3
  contract, §6 TRAPS (float32 precision, seams, cracks at the limb, `needsUpdate`);
  `studies/world-a-a7-perf-lite-r1.md` §2 Recipe 1 (render-on-demand controller from the
  held `world_lab/pieces/rest/rest.js`); `studies/hunt-world-a1-runner.md` (three.js r186
  on WebGL2); `world_lab/package.json` (pinned `three 0.186.1`); the landed L1/L7
  `world_look` pieces (API and check conventions). No hub data; the demo plants its own
  small data list.
- **PLAN:** (1) write this STUDY note; (2) write `check.mjs` first and watch it fail;
  (3) build `crystal-city.js` with `addPiece`, `createOnDemandLoop`, lat/lon placement,
  instanced shard geometry, a custom crystal/facet shader (fresh glow, stale dim +
  procedural cracks), plinth + fresh-share ring, row validation, settle motion and
  leak-free disposal; (4) build `index.html` with the CDN importmap for three.js 0.186.1,
  a plain sphere at a three-quarter angle, demo data and data buttons; (5) run
  `check.mjs`, tune the still and frame the cluster, commit `still.png`; (6) fill the
  measured numbers here and run the whole pytest suite.
- **DONE-10/10:** (1) `node world_look/L16-crystal-city-b/check.mjs` exits 0 with no page
  error, `still.png` written after 5 s at 1707x960, data changed twice with a pixel diff
  over 0.5 % each time, 0 frames over 10 s at rest once `update()` returns false, and ms
  per frame over 300 moving frames; (2) `still.png` is 1707x960 and committed; (3)
  README gives the API and data shape, what each number looks like on screen, measured
  ms/frame and the headless GL, triangles and draw calls, frames at rest, and the study
  recipe file + section with credits; (4) only `world_look/L16-crystal-city-b/` changed;
  (5) `python3 -m pytest -q` passes. **All ten met 2026-12-17: check.mjs passed twice
  (see Measured); the five files are in this folder; `python3 -m pytest -q` passes.**

## What it builds

- **Crystal cluster:** one `InstancedMesh` whose instance count equals the number of
  valid page rows. Each shard is a code-built faceted crystal (broad front facet, five
  sides, pointed tip) placed on a golden-angle spiral around the cluster centre,
  deterministically seeded by the page name. One fragment shader draws every facet:
  - **fresh** (`ageMin < limitMin`): the front facet glows cool aqua with a warm golden
    core and a fresnel rim; the body catches the warm key light.
  - **stale** (`ageMin >= limitMin`): the facet is dim smoky violet, the body loses its
    glow, and procedural jagged crack lines cross the facet in facet-UV space. Crack
    strength rises from 0.55 at the limit to 1.0 at twice the limit.
- **Plinth and fresh-share ring:** a low faceted basalt plinth under the shards and a
  thin rim ring whose glow is the fresh share (`freshCount / pageCount`): bright aqua-gold
  when every page is fresh, dark violet when every page is stale.
- **Placement:** the cluster sits at the surface point given by `opts.lat` / `opts.lon`
  on a unit planet, oriented along the surface normal and rolled so its facets face the
  camera; `opts.scale` multiplies the cluster size (about 0.09 across at scale 1).
- **Motion:** `setData` starts a short settle rise (uniform `uRise` eases facet glow and
  cracks in over ~0.85 s); `setMotion(true)` adds shimmer and a slow spin around the
  surface normal. `update(dt)` returns true only while settling or moving, so the
  on-demand loop stops and the scene rests at 0 frames.
- **Render on demand:** `createOnDemandLoop` schedules frames only on `invalidate()` or
  while `update(dt)` returns true; `setData` wakes it for the settle and then it stops.
- **Demo page (`index.html`):** the piece alone on a plain sphere (radius 1) at a
  three-quarter angle in warm golden key light, with a HUD that reads every number at a
  glance and three data buttons — `mixed` (the default 8 synthetic pages, 4 fresh /
  4 stale), `all fresh` (every `ageMin` 0) and `all stale` (every `ageMin` twice its
  limit). The plain sphere is lit by its own shader, so the scene graph stays the
  sphere plus the piece root.

## API

```js
import {
  addPiece,
  createOnDemandLoop,
  parseLatLon,
  latLonToUnit,
  normalizePageRows,
} from './crystal-city.js';

const piece = addPiece(scene, camera, {
  lat: 16, lon: 42, scale: 1,               // placement on the unit planet
  onInvalidate: () => loop.invalidate(),    // called after data/motion changes
});
piece.setData(data);     // array of page rows; replaces the previous cluster
piece.update(dt);        // advances motion; returns true while settling or moving
piece.setMotion(true);   // continuous shimmer/spin on/off (wakes the loop)
piece.invalidate();      // e.g. after moving the camera
piece.getStats();        // counts, triangles, drawCalls, accepted/dropped/ignored, time...
piece.dispose();         // removes meshes, disposes geometry/material, clears state
```

`addPiece(scene, camera, opts)` returns `{ setData(data), update(dt), dispose() }` plus
the helpers above.

## Data shape

```js
[
  { page: 'home',     ageMin: 2,  limitMin: 15 },
  { page: 'board',    ageMin: 8,  limitMin: 15 },
  { page: 'studies',  ageMin: 22, limitMin: 15 },
  { page: 'world',    ageMin: 41, limitMin: 20 },
]
```

- `page`: non-empty string (a finite number is coerced to a string). A row without a
  usable page name is dropped.
- `ageMin`: finite number, clamped to `>= 0`.
- `limitMin`: finite number `> 0`; a row with `limitMin <= 0` or non-finite values is
  dropped and counted in `getStats().dropped`.
- Fresh while `ageMin < limitMin`; stale once `ageMin >= limitMin` (the limit itself is
  already stale). Non-object rows are ignored and counted in `getStats().ignored`.
- One valid row = one crystal shard + one glowing front facet. `setData` rebuilds the
  cluster from the current rows, so a page absent from the next list is removed.

## Study recipe followed

- **`studies/world-a-a5-ring-moons-beacons-r2.md` §4 Recipe #3 — crystal spire**
  (`LatheGeometry` crystal with emissive fresnel `ShaderMaterial`; credit: three.js r186
  MIT, fresnel look from three.js `webgl_shaders_ocean.html` MIT, fetched 2026-12-16).
  The crystal body, emissive fresnel rim and `uGlow` idea are adapted here to an
  instanced shard with a broad front facet; the cracked stale shader is new for L16.
- **`studies/world-a-a5-ring-moons-beacons-r2.md` §4 Recipe #2 — additive fresnel
  glow** (open fresnel shader, no post-process bloom; credit: three.js r186 MIT) informed
  the fresh facet glow and the rim ring.
- **`studies/world-a-a8-landmarks-code-r1.md` §3 #1/#2 and §4 Recipe #1 — code-built
  landmark from primitives + InstancedMesh** (credit: three.js r186 `InstancedMesh`,
  `LatheGeometry`, `ExtrudeGeometry`, `BufferGeometryUtils`, MIT, fetched 2026-12-16) and
  **§4 Recipe #2 — place on the sphere along its normal** (`Object3D`/`Vector3`, MIT).
  The shard geometry is hand-built triangles rather than lathe/extrude so one facet per
  shard can carry facet UVs and its own state.
- **`studies/world-a-a8-landmarks-code-r2.md` §3 #1 and #10 + §4 Recipe #1 —
  one InstancedMesh with per-instance attributes/colour** (credit: three.js r186 MIT,
  fetched 2026-12-16): used for one draw call across all pages and per-instance
  fresh/crack/seed attributes.
- **`studies/world-a-a7-perf-lite-r1.md` §2 Recipe 1 — Render-on-Demand Loop
  Controller** (dirty flag, animating flag, schedule/cancel, `maxDeltaMs`; credit: the
  held `world_lab/pieces/rest/rest.js` repo MIT and three.js r186 docs MIT).
- **`studies/world-a-a1-planet-surface-r2.md` §4/§6 — WebGL2 shader contract and
  TRAPS** (facet precision, seams, aliasing, `needsUpdate`; credit: three.js r186 MIT,
  fetched 2026-12-16).

All sources are free/open (MIT); no code was copied from any non-free source. Study
dates: 2026-12-16; built 2026-12-17.

## Measured

From `node world_look/L16-crystal-city-b/check.mjs`, run twice on 2026-12-17
(both passes identical; the numbers below are from the first):

- **ms per frame over 300 moving frames: 0.039 ms** (verification reruns 0.033 ms
  and 0.108 ms — submit-time jitter on the software GL), with 0 page errors. The
  check renders 300 frames and flushes the GL once after the batch, so this is the
  per-frame submit cost of the moving piece (860 piece triangles in 3 draw calls;
  the geometry is tiny, the work is the fragment shader). Re-run `check.mjs` on a
  real GPU for a GPU-bound number.
- **Which GL ran headless:** `WebGL 2.0 (OpenGL ES 3.0 Chromium)` on
  `ANGLE (Google, Vulkan 1.3.0 (SwiftShader Device (Subzero)), SwiftShader
  driver)` — software SwiftShader, no GPU on the runner.
- **still.png:** 1707x960, ~160 KB, written after the 5 s settle, committed.
  Framing: the cluster fills about half the frame height, the planet limb and
  the warm key light visible at the three-quarter angle.
- **Pixel diff after two data changes (threshold 0.5 %):** mixed → all fresh
  **2.96 %**, all fresh → all stale **9.06 %** (whole facets flip between glow
  and dim+cracked, so the diff is large).
- **Frames at rest: 0** over 10 s once `update()` returned false (the
  on-demand loop holds no pending frame; `getStats().motionLeft <= 0`).
- **Triangles:** piece **860** = plinth 36 + fresh-share ring 576 + 8 shards ×
  31 (one shard: 25 body/tip triangles + 6 facet triangles); scene at rest
  12 956 triangles with the plain sphere.
- **Draw calls:** piece **3** (plinth, ring, one `InstancedMesh` for every
  page's shard); scene at rest **4** with the plain sphere.
- **API self-checks:** 15 passed (parsers, row validation, on-demand loop,
  boundary/crack cases), lifecycle passed (`setData` replacement leaks no
  mesh — the mesh count stays 4; `dispose()` leaves the plain sphere only).

The demo's HUD reads every number at a glance: each page's `ageMin / limitMin`
with its state, the fresh/stale totals and fresh share, piece triangles, draw
calls and meshes, frames rendered and the loop/motion state.

## Check

```sh
node world_look/L16-crystal-city-b/check.mjs
```

It serves this folder on localhost, opens `index.html` in headless Chromium (Playwright)
at 1707x960, and checks: no page error, `still.png` written after 5 s at 1707x960, data
changed twice through the demo buttons with a pixel diff over 0.5 % each time, 0 frames
over 10 s at rest once `update()` returns false, ms per frame over 300 moving frames,
and module API/lifecycle self-checks (parsers, on-demand loop, row validation, facet
counts, setData replacement without leaked meshes, dispose).
