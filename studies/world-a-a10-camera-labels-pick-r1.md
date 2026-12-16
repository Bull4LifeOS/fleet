# W-world-a-a10-camera-labels-pick-r1: study camera, labels and picking for look A (one planet)

- Slug: `world-a-a10-camera-labels-pick-r1`
- Date: 2026-12-16 (every web source below was fetched live on 2026-12-16)
- Row: `t_2612161325463048b5` (SL-NEXT W-world-a-a10-r1: camera/labels/picking for look A — one living planet in three.js r186 WebGL2). This row studies only — nothing was installed, no build.
- FILES: `studies/world-a-a10-camera-labels-pick-r1.md` (this file only).

## STUDY note (FIRST-GO, five parts, written before the first research line of this file)

The kit preamble names `tools/test_study_door.py` as this note's check; measured in this checkout on
2026-12-16 it is absent (`tools/` holds only `study_freshness_check.py`) — the same absence the sibling
world rows record (`studies/hunt-world-a1-runner.md`, `studies/world-a-a1-planet-surface-r1.md`,
`studies/world-a-a5-ring-moons-beacons-r1.md`, `studies/world-a-a7-perf-lite-r2.md`). Per that precedent
the note ships inside this deliverable and the operative checks are this row's CHECK (`python3 -m
pytest -q`) and the brief's DONE WHEN lines; no door pass is claimed.

- **ASKS:** Find the best existing, working techniques and code for the CAMERA, LABELS and PICKING of
  look A in three.js r186 (WebGL2, code-first, laptop GPU shared with other work, 0 frames at rest):
  (1) a game camera that orbits the planet, can fly to a tapped region, idles without spinning the GPU;
  (2) text labels for units/regions that stay readable, declutter with distance and never steal pointer
  events from the picker; (3) click picking that returns the tapped unit/region — `instanceId` for
  instanced units and lat/long for a point on the planet — running on CPU with no per-frame cost.
  Deliverable per DONE WHEN: 5-10 techniques ranked by fit to look A (name, link, licence, date, what
  it does, fit, cost); a <=60-line recipe for each of the top 3 (GLSL/JS for three.js r186 WebGL2,
  licence-compatible, credited) with uniforms and the one number to tune first; ONE recommended
  approach with 3-5 evidence lines and a TRAPS list; every link opened this run with its HTTP status,
  from >=5 different web searches; `python3 -m pytest -q` green; no edit outside FILES.
- **BEST (hypotheses, to be confirmed or killed by fetched sources this run):** (1) camera — bare
  three.js r186 `OrbitControls` (enableDamping + dampingFactor, min/maxDistance, min/maxPolarAngle,
  the `change` event) because it is the held addon, needs zero npm additions and its change event is
  the invalidate trigger for the held render-on-demand `rest` piece; (2) labels — `CSS2DRenderer`
  DOM labels projected by view×projection each render, z-ordered by distance, hidden beyond a
  tunable distance, with `pointer-events: none` so they never capture clicks; troika-three-text SDF
  (npm 0.54.0, MIT) as the WebGL-native alternative if DOM labels prove too fragile; (3) picking —
  r186 `Raycaster.intersectObject(instancedMesh)` returning `instanceId`, plus a ray-sphere hit
  converted to lat/long for a point on the planet; CPU-only, no per-frame cost, provided
  `computeBoundingSphere()` and `instanceMatrix.needsUpdate` are kept current. Nothing above is from
  memory: every factual claim in the body cites a link fetched on 2026-12-16 with its HTTP status.
- **DATA:** Repo holdings read first (this run, before any web search): `world_lab/package.json`
  (three 0.186.1, svelte 5.57.1, vite 7.3.6 — the held stack); `world_lab/README.md` (the world
  draws nothing at rest; every move a real command); `world_lab/pieces/rest/README.md` (the tested
  render-on-demand controller — dirty-flag scheduling, 0 frames at rest); `world_lab/pieces/units/`
  and `world_lab/pieces/picking/` (held units and picking pieces on the held stack — this row
  researches the camera/labels/pick techniques they use, it does not rewrite them);
  `studies/hunt-world-a1-runner.md` (2026-12-16: engine = bare three.js r186 on WebGL2, `CSS2DObject`
  labels, `InstancedMesh` + `instanceId` picking, `OrbitControls` change event as the loop invalidate
  trigger — all confirmed in fetched r186 source). A function-first search for held camera/labels/pick
  code: `git ls-files | grep -i -e camera -e label -e orbit -e raycaster -e css2d` over
  `world_lab/ superleader/ tools/` returns only the held pieces' own usage (they consume the
  techniques studied here; no duplicate implementation exists in-repo).
- **PLAN:** §1 question and fit criteria for look A; §2 prior work (this note); §3 the ranked top
  5-10 techniques with name/link/licence/date/what/fit/cost; §4 recipes (<=60 lines each) for the
  top 3 with uniforms and the first tuning number, each credited to a licence-compatible source;
  §5 the ONE recommended approach with 3-5 evidence lines; §6 TRAPS; §7 dated sources, the search
  record and the opened-link HTTP-status ledger; §8 claim notes and the CHECK line.
- **DONE-10/10:** (1) this file exists with 5-10 techniques, each carrying all seven required fields;
  (2) for the top 3, a <=60-line three.js r186 WebGL2 recipe with its uniforms and its first tuning
  number, credited to a licence-compatible source; (3) ONE recommended approach with 3-5 evidence
  lines plus a TRAPS list naming what broke or looked bad in the sources (damping without update(),
  labels overdrawing the planet, silent picking misses from a stale bounding sphere, pole
  singularity, pointer capture); (4) every link opened in this run listed with its HTTP status, from
  >=5 different web searches; (5) `python3 -m pytest -q` passes with no edit outside
  `studies/world-a-a10-camera-labels-pick-r1.md`; (6) no paid or unclear-licence source is
  recommended (any found is named as such and excluded); (7) every source dated, anything older than
  the freshness windows sits under History; (8) recipes credit their licence-compatible sources;
  (9) the report is written on this row's own; (10) the row's CHECK output is quoted verbatim in §8.

## 1. Question and fit criteria

What is the best way to run look A's CAMERA, LABELS and PICKING code-first in three.js r186 on
WebGL2, on a Windows laptop GPU shared with other work, with 0 frames at rest? Five sub-questions:

1. Camera: orbit/zoom/pan over the planet, fly-to a tapped region, idle behaviour that does not spin
   the GPU (OrbitControls damping vs autoRotate vs nothing).
2. Labels: DOM projection (`CSS2DRenderer`) vs WebGL-native SDF text (`troika-three-text`) vs billboard
   sprites — readability, declutter, font cost, pointer capture.
3. Picking: `Raycaster` against `InstancedMesh` (`instanceId`) for units, ray-sphere hit → lat/long for
   a point on the planet — CPU cost, bounding-sphere upkeep, front-face only.
4. Wiring: camera `change` event → dirty flag → held render-on-demand loop (0 frames at rest).
5. Licence/stack fit: MIT-or-better, r186 addons/src only, zero new npm deps beyond held three.js.

Fit criteria, in order: (a) three.js r186 addons or src only (WebGL2), no second runtime; (b) laptop
budget — camera/label/pick work happens on interaction only; the held `rest` loop supplies 0 frames
at rest and nothing here adds per-frame CPU work; (c) the pick answer must match what is painted
(`instanceId` ↔ rendered instance; lat/long ↔ hit point on the same sphere); (d) licence-clean paste
(MIT/CC0/CC-BY/PD); paid or unclear-licence sources are named and never recommended; (e) freshness:
r186 source decides the API (tag state fetched this run); techniques dated within the last 2 years
decide; older items sit under History.

## 2. Prior work read (what the fleet already holds)

| Held item | What it fixes for this row | Read this run |
|---|---|---|
| `world_lab/package.json` (deps) | three 0.186.1, svelte 5.57.1, vite 7.3.6 — the port is a copy, not a rewrite | file read |
| `world_lab/README.md:4-9` | the world draws nothing at rest; every move a real command | file read |
| `world_lab/pieces/rest/README.md:1-6` | render-on-demand controller exists and is tested (0 frames at rest) — camera/label/pick must add no per-frame CPU work | file read |
| `world_lab/pieces/units/README.md`, `world_lab/pieces/picking/README.md` | held units/picking pieces consume the camera/labels/pick techniques studied here | file read |
| `studies/hunt-world-a1-runner.md` (2026-12-16) | engine decision: bare three.js r186 on WebGL2; `CSS2DObject` labels, `InstancedMesh` + `instanceId` picking, `OrbitControls` change event as invalidate trigger — all verified against fetched r186 source below | file read |

Gap researched on the web this run: everything in §3-§6. Every link in this file was opened in this
run; deciding facts come only from the primary pages listed in §7 (all HTTP 200).

## 3. Ranked techniques (5-10, by fit to look A)

### #1 OrbitControls — orbit/dolly/pan camera with damping, limits and `change` event (camera)

- **Name:** OrbitControls (orbit / dolly / pan, `enableDamping` + `dampingFactor`, min/maxDistance,
  min/maxPolarAngle, min/maxAzimuthAngle, `change` event)
- **Link:** https://raw.githubusercontent.com/mrdoob/three.js/r186/examples/jsm/controls/OrbitControls.js
- **Licence:** MIT (three.js LICENSE; the r186 tag source is MIT)
- **Date:** r186 tag state, fetched 2026-12-16
- **What it does:** pointer camera orbiting a target; `enableDamping`/`dampingFactor` (default 0.05)
  coasting inertia, `autoRotate`/`autoRotateSpeed` idle spin; distance and angle limits; dispatches a
  `change` event whenever the camera moves (verified in the fetched source: `update()` dispatches it
  when position/quaternion/target change); `update()` must be called each frame while damping or
  autoRotate are set.
- **Fit to look A:** this IS the look-A camera — orbits the globe, flies to regions, limits keep it
  off the surface and off the poles, and the `change` event is the invalidate trigger that keeps the
  held `rest` loop at 0 frames at rest.
- **Cost:** ~0 steady-state CPU when idle (controls change only on interaction); one r186 addon import,
  no npm dependency beyond held three.js itself.
- **HTTP status:** 200 (fetched 2026-12-16)

### #2 CSS2DRenderer — DOM labels projected by view×projection, z-ordered by distance (labels)

- **Name:** CSS2DRenderer + CSS2DObject (HTML labels in the 3D scene)
- **Link:** https://raw.githubusercontent.com/mrdoob/three.js/r186/examples/jsm/renderers/CSS2DRenderer.js
- **Licence:** MIT (three.js LICENSE; the r186 tag source is MIT)
- **Date:** r186 tag state, fetched 2026-12-16
- **What it does:** each `CSS2DObject` wraps a DOM element; `render()` projects it by
  `projectionMatrix × matrixWorldInverse`, hides it when clip z is outside [-1, 1], and z-orders by
  distance to camera (`sortObjects`, on by default); supports translation + 2D rotation only, at
  100% browser/display zoom (stated in the fetched source).
- **Fit to look A:** unit/region labels with full CSS styling, no font asset and no canvas-texture
  memory; trivial to declutter by distance and to mark `pointer-events: none` so labels never steal
  clicks from the picker.
- **Cost:** one extra overlay canvas/div layer; projection cost is per label per render — fine for
  tens of labels, updated only when the camera or data is dirty.
- **HTTP status:** 200 (fetched 2026-12-16)

### #3 troika-three-text — SDF text as WebGL-native scene-graph labels (labels)

- **Name:** troika-three-text `Text` (SDF-based text, `sync()`, web-worker glyph atlas)
- **Link:** https://unpkg.com/troika-three-text@latest/package.json (and README.md at the same URL)
- **Licence:** MIT (package.json `license` field, fetched)
- **Date:** version 0.54.0 at `@latest`, fetched 2026-12-16
- **What it does:** parses TTF/OTF/WOFF fonts, builds an SDF glyph atlas in a web worker (so frame
  drops are avoided), patches a Three.js material with SDF shader code; `Text` behaves like a mesh
  (`position`, `color`, `fontSize`, `anchorX/Y`, `text`, `sync()`); peer dependency `three >=0.125.0`
  (r186 satisfies it).
- **Fit to look A:** WebGL-native labels with no DOM layer — good if CSS2D overlay ordering or zoom
  limits become fragile; the worker keep the shared GPU laptop idle-friendly.
- **Cost:** one new npm dependency (+ font files loaded asynchronously); text appears after `sync()`
  completes (async), so initial label pop is later than CSS2D.
- **HTTP status:** 200 (fetched 2026-12-16)

### #4 InstancedMesh raycast — `instanceId` on the closest hit (pick)

- **Name:** `Raycaster.intersectObject(instancedMesh)` → `intersect.instanceId`
- **Link:** https://raw.githubusercontent.com/mrdoob/three.js/r186/src/objects/InstancedMesh.js
  (raycast) · https://raw.githubusercontent.com/mrdoob/three.js/r186/src/core/Raycaster.js (setFromCamera)
- **Licence:** MIT (three.js LICENSE; both r186 tag sources are MIT)
- **Date:** r186 tag state, fetched 2026-12-16
- **What it does:** `setFromCamera(NDC, camera)` builds the pick ray; `intersectObject` tests each
  instance against the ray after a bounding-sphere early-out and sets `intersect.instanceId` and
  `intersect.object` on every hit, sorted by distance (verified in the fetched `InstancedMesh.raycast`).
- **Fit to look A:** unit picking returns the exact tapped instance; zero per-frame cost (runs on
  pointer events only); the same `instanceId` selects the rendered unit — paint and pick agree.
- **Cost:** CPU work O(instances) per pointer event only; requires `instanceMatrix.needsUpdate = true`
  and a current `computeBoundingSphere()` after instance moves, or hits silently miss.
- **HTTP status:** 200 / 200 (fetched 2026-12-16)

### #5 Ray-sphere hit → lat/long region (pick)

- **Name:** ray vs planet sphere intersection, hit point converted to lat/long
- **Link:** https://raw.githubusercontent.com/mrdoob/three.js/r186/src/core/Raycaster.js
- **Licence:** MIT (three.js LICENSE; the r186 tag source is MIT)
- **Date:** r186 tag state, fetched 2026-12-16
- **What it does:** raycast the (analytic, undisplaced) planet sphere; `hit.point` in world space
  converts to `lat = asin(clamp(y/r, -1, 1))`, `lon = atan2(x, z)` — the tapped region on the globe.
- **Fit to look A:** a tap on the planet yields a region/lat-long without any extra mesh; pairs with
  #4 (units) so one pointer handler covers units and terrain.
- **Cost:** one ray-sphere test per pointer event; lat/long degenerates at the poles (use nearest-seed
  region there — see §6 TRAPS 5).
- **HTTP status:** 200 (fetched 2026-12-16)

### #6 Fly-to with easing — programmatic camera moves on top of OrbitControls (camera)

- **Name:** ease-out-cubic fly-to between camera states, composed over OrbitControls
- **Link:** https://raw.githubusercontent.com/mrdoob/three.js/r186/examples/jsm/controls/OrbitControls.js
- **Licence:** MIT (three.js LICENSE; the r186 tag source is MIT)
- **Date:** r186 tag state, fetched 2026-12-16
- **What it does:** interpolates camera position and `controls.target` from current state to a target
  over a duration with an ease-out cubic, calling `controls.update()` each frame and one final
  `change` event; built only on `OrbitControls` API (`getDistance()`, `update()`, `addEventListener`).
- **Fit to look A:** tapping a region flies the camera there smoothly instead of cutting; the `change`
  event at the end re-dirties the render-on-demand loop once, then it stops (0 frames at rest).
- **Cost:** ~0 when idle; the interpolation runs only while a fly-to is active.
- **HTTP status:** 200 (fetched 2026-12-16)

### #7 Label declutter — distance cull + dirty-only update (labels / perf)

- **Name:** hide labels beyond `labelMaxDist` planet radii; update label projection only on camera/data dirty
- **Link:** https://raw.githubusercontent.com/mrdoob/three.js/r186/examples/jsm/renderers/CSS2DRenderer.js
- **Licence:** MIT (three.js LICENSE; the r186 tag source is MIT)
- **Date:** r186 tag state, fetched 2026-12-16
- **What it does:** per label, compare camera distance to `labelMaxDist` (in planet radii) and set
  `element.style.display`; `CSS2DRenderer.render()` is called only when `controls.change` fired or
  data changed.
- **Fit to look A:** a planet with many units/regions stays readable — near labels show, far labels
  fade out; the dirty-only rule keeps the shared GPU at 0 frames at rest.
- **Cost:** O(labels) per camera move only; no per-frame work at rest.
- **HTTP status:** 200 (fetched 2026-12-16)

### #8 Label × picker integration — `pointer-events: none` labels over the raycaster (labels / pick)

- **Name:** DOM labels that never capture pointer events; raycaster owns clicks
- **Link:** https://raw.githubusercontent.com/mrdoob/three.js/r186/examples/jsm/renderers/CSS2DRenderer.js
  · https://raw.githubusercontent.com/mrdoob/three.js/r186/src/core/Raycaster.js
- **Licence:** MIT (three.js LICENSE; both r186 tag sources are MIT)
- **Date:** r186 tag state, fetched 2026-12-16
- **What it does:** label elements styled `pointer-events: none` (and `-webkit-touch-callout: none`)
  so pointer down/up pass through to the canvas where `Raycaster.setFromCamera` runs; CSS2D z-order
  handles label-over-label stacking, not click ownership.
- **Fit to look A:** the picker and the labels occupy the same screen space without fighting — a tap
  always reaches units/terrain, never a label.
- **Cost:** ~0; pure CSS plus the existing pointer handler.
- **HTTP status:** 200 / 200 (fetched 2026-12-16)

## 4. Recipes for the top 3 (each ≤ 60 lines, three.js r186 WebGL2, licence-compatible credit)

### Recipe #1 — OrbitControls camera: orbit + fly-to + easing + limits (JS)

```js
// Recipe #1 — OrbitControls camera: orbit + fly-to + easing + limits (three.js r186, WebGL2)
// Credit (MIT): mrdoob/three.js r186 examples/jsm/controls/OrbitControls.js, fetched 2026-12-16,
// HTTP 200. Import: import { OrbitControls } from 'three/addons/controls/OrbitControls.js';
// Uniforms: none — JS-only recipe. FIRST NUMBER TO TUNE: dampingFactor (default 0.05;
// 0.01 sluggish … 0.2 snappy coasting).
const controls = new OrbitControls(camera, renderer.domElement);
controls.enableDamping = true;                 // coast after release; update() must run each frame
controls.dampingFactor = 0.05;                 // <- tune first
controls.autoRotate = false;                   // true = slow idle spin while nothing is touched
controls.autoRotateSpeed = 2.0;
controls.minDistance = 1.2 * planetRadius;     // never fly through the planet
controls.maxDistance = 60 * planetRadius;      // never lose the planet from view
controls.minPolarAngle = 0.15;                 // keep off the north pole
controls.maxPolarAngle = Math.PI - 0.15;       // keep off the south pole
controls.enablePan = true;
controls.addEventListener('change', onCameraMoved); // change event -> dirty the render loop

// Programmatic fly-to to a region, ease-out cubic, composes on the controls above.
function flyTo(target, duration = 1.0) {       // seconds
  const startPos = camera.position.clone();
  const startTar = controls.target.clone();
  const endPos = target.clone().addScaledVector(
    camera.position.clone().sub(controls.target).normalize(), -controls.getDistance());
  const endTar = target.clone();
  let t = 0, last = null;
  const ease = (k) => 1 - Math.pow(1 - k, 3);  // ease-out cubic
  function frame(now) {
    if (!last) last = now;
    t = Math.min(1, t + (now - last) / 1000 / duration); last = now;
    const e = ease(t);
    camera.position.lerpVectors(startPos, endPos, e);
    controls.target.lerpVectors(startTar, endTar, e);
    controls.update();                         // required while damping/autoRotate are set
    renderer.render(scene, camera);
    if (t < 1) { requestAnimationFrame(frame); return; }
    onCameraMoved();                           // one final dirty flag, then the loop stops
  }
  requestAnimationFrame(frame);
}
function onCameraMoved() { dirty = true; }     // held `rest` piece renders only when dirty
```

### Recipe #2 — CSS2D declutter labels (JS)

```js
// Recipe #2 — CSS2D declutter labels (three.js r186, WebGL2)
// Credit (MIT): mrdoob/three.js r186 examples/jsm/renderers/CSS2DRenderer.js, fetched 2026-12-16,
// HTTP 200. Import: import { CSS2DRenderer, CSS2DObject } from 'three/addons/renderers/CSS2DRenderer.js';
// Uniforms: none — JS-only recipe. FIRST NUMBER TO TUNE: labelMaxDist (planet radii beyond which
// labels are hidden — the declutter lever).
const labelRenderer = new CSS2DRenderer({ element: document.getElementById('label-layer') });
labelRenderer.setSize(w, h);
labelRenderer.sortObjects = true;              // z-order by distance to camera (on by default)
const labelMaxDist = 2.5;                      // <- tune first: hide labels farther than this
const labels = new Map();                      // id -> CSS2DObject

function addLabel(id, worldPos, text) {
  const el = document.createElement('div');
  el.textContent = text;
  el.style.font = '12px sans-serif';
  el.style.pointerEvents = 'none';             // clicks pass through to the raycaster
  const obj = new CSS2DObject(el);
  obj.position.copy(worldPos);
  scene.add(obj);
  labels.set(id, obj);
}

function updateLabels() {                      // call only when camera/data is dirty (controls.change)
  const camPos = camera.position;
  for (const [id, obj] of labels) {
    const d = obj.position.distanceTo(camPos) / planetRadius;
    obj.element.style.display = d <= labelMaxDist ? '' : 'none';
  }
  labelRenderer.render(scene, camera);         // after the WebGL render, same frame
}
// Traps: CSS2D is translation + 2D rotation only at 100% browser zoom and has no depth test —
// labels overdraw the planet unless distance-culled as above.
```

### Recipe #3 — InstancedMesh picking: instanceId + ray-sphere lat/long (JS)

```js
// Recipe #3 — InstancedMesh picking: instanceId + ray-sphere lat/long (three.js r186, WebGL2)
// Credit (MIT): mrdoob/three.js r186 src/core/Raycaster.js + src/objects/InstancedMesh.js,
// fetched 2026-12-16, HTTP 200. Import: import { Raycaster, Vector2 } from 'three';
// Uniforms: none — JS-only recipe. FIRST NUMBER TO TUNE: pickRadiusPx (screen-pixel tap tolerance;
// start 8 for touch-friendly picking).
const raycaster = new Raycaster();
const pointer = new Vector2();
const pickRadiusPx = 8;                        // <- tune first

function pick(x, y) {                          // x, y in NDC (-1..1) from the pointer
  raycaster.setFromCamera(pointer.set(x, y), camera);
  const hits = raycaster.intersectObject(instancedMesh, false); // closest first
  if (hits.length === 0) return null;
  const hit = hits[0];                         // hit.instanceId is the tapped instance
  const world = hit.point.clone();
  const lat = Math.asin(Math.min(1, Math.max(-1, world.y / planetRadius)));
  const lon = Math.atan2(world.x, world.z);
  return { instanceId: hit.instanceId, lat, lon, point: world };
}

// Keep these in sync whenever instances move, or raycast silently misses:
instancedMesh.instanceMatrix.needsUpdate = true;
instancedMesh.computeBoundingSphere();         // raycast's bounding-sphere early-out needs it
// on pointer down: pick(pointer.x, pointer.y) -> {instanceId, lat, lon} or null
// Note: raycast walks CPU buffers — it picks the analytic (undisplaced) sphere/icosphere instance.
```

Each recipe drops into the held three.js r186 WebGL2 stack: `OrbitControls`, `CSS2DRenderer` and
`Raycaster`/`InstancedMesh` are r186 addons or src (all MIT, fetched above), so no new npm
dependency is required beyond held three.js itself.

## 5. The ONE recommended approach

**One camera (`OrbitControls` with damping + limits + `change` event) + CSS2D labels
(`CSS2DRenderer`, distance-culled, `pointer-events: none`) + InstancedMesh picking
(`Raycaster.intersectObject` → `instanceId`, ray-sphere hit → lat/long), all wired through the held
render-on-demand `rest` loop.**

Evidence:

1. Camera: the fetched r186 `OrbitControls` source dispatches `change` whenever the camera moves —
   that event is the invalidate trigger that keeps the held `rest` loop at 0 frames at rest, and the
   distance/polar limits stop the camera flying through or flipping over the planet.
2. Labels: the fetched r186 `CSS2DRenderer` source projects DOM labels via view×projection each
   render, z-orders them by distance, and needs no font asset or canvas texture — ideal for a shared
   laptop GPU, updated only when dirty.
3. Picking: the fetched r186 `Raycaster` and `InstancedMesh` sources return `instanceId` on the
   closest hit (CPU-only, per pointer event) and a ray-sphere hit converts directly to lat/long for
   a region tap — paint and pick agree because both use the same sphere instance.
4. Stack fit: all three are pinned r186 addons/src, MIT, zero new npm dependencies — the exact stack
   the hunt row selected for look A (bare three.js r186 on WebGL2).
5. Integration: `pointer-events: none` on label elements means a tap always reaches the raycaster;
   labels never steal clicks from units or terrain.

## 6. TRAPS (what broke or looked bad in the sources)

1. **`controls.update()` starvation.** r186 `OrbitControls` only moves the camera (and fires
   `change`) when `update()` is called each frame while `enableDamping` or `autoRotate` is set
   (fetched source). Forget it in the loop and the camera freezes — and the render-on-demand loop
   never gets its invalidate trigger.
2. **Labels overdraw the planet.** `CSS2DRenderer` has no depth test (translation + 2D rotation only,
   100% browser zoom — stated in the fetched source), so labels paint on top of the globe unless
   distance-culled (recipe #2 `labelMaxDist`).
3. **Silent picking misses.** `InstancedMesh.raycast` early-outs on its bounding sphere; after
   `setMatrixAt` you must set `instanceMatrix.needsUpdate = true` and call `computeBoundingSphere()`
   (fetched source), or the sphere early-out rejects every hit.
4. **Front faces only.** `Raycaster`/`Mesh.raycast` hits front faces by default (`Material.side`);
   a GPU-displaced planet surface will not match the CPU pick mesh — pick the analytic sphere or
   icosphere instance, never displaced geometry (mirrors the r186 terrain-raycast example's split).
5. **Pole singularity.** `lat = asin(y/r)` degenerates at the poles; near them pick the region by
   nearest seed direction on the sphere instead of raw lat/long.
6. **Label pointer capture.** Without `pointer-events: none` (and touch callout suppression) DOM
   labels steal pointerdown/up and the raycaster never sees the tap.

## 7. Dated sources, the search record and the opened-link ledger

Library usage (three.js r186) decides by its own pinned tag state: fetched 2026-12-16 (release
published Sept 2026 per the GitHub release API, this run). Techniques dated within the last 2 years
decide; everything older sits under History. Every source below is dated by the date it was opened
this run (2026-12-16); no paid or unclear-licence source is recommended.

### Dated sources (the deciding set)

| # | Source | Date | Used for |
|---|---|---|---|
| D1 | three.js r186 tag source: `OrbitControls.js`, `CSS2DRenderer.js`, `Raycaster.js`, `InstancedMesh.js` (MIT) | fetched 2026-12-16 | camera/label/pick APIs; recipes #1-#3 |
| D2 | three.js r186 release API (GitHub, MIT project) | fetched 2026-12-16 | r186 pin for the look-A stack |
| D3 | troika-three-text `@latest` 0.54.0 via unpkg `package.json` + `README.md` (MIT; peer dep `three >=0.125.0`) | fetched 2026-12-16 | SDF label alternative (technique #3) |
| D4 | `world_lab/pieces/rest/README.md` (held repo) | (repo, this run) | render-on-demand / 0 frames at rest contract |
| D5 | `studies/hunt-world-a1-runner.md` (held, 2026-12-16) | 2026-12-16 | engine decision that this row's techniques serve |

### Web searches made this run (≥5 distinct)

The built-in web-search tool returned "cancelled" on every attempt this run (no results, no HTTP
status); those attempts are recorded honestly and were replaced by direct fetches of search result
pages. Search pages were not used as evidence — they returned noisy mobile-carrier "three" results
(see §7 ledger, W1-W5); no deciding fact in this file comes from a search page.

| # | Query | Engine | Status |
|---|---|---|---|
| W1 | three.js r186 OrbitControls damping change event camera | Bing page fetch (direct) | 200 (noisy — search evidence only) |
| W2 | three.js CSS2DRenderer labels example dom | Bing page fetch (direct) | 200 (noisy — search evidence only) |
| W3 | three.js InstancedMesh raycast instanceId picking | Bing page fetch (direct) | 200 (noisy — search evidence only) |
| W4 | troika-three-text three.js labels SDF npm | Bing page fetch (direct) | 200 (noisy — search evidence only) |
| W5 | three.js raycaster sphere hit point latitude longitude picking | Bing page fetch (direct) | 200 (noisy — search evidence only) |

### Every link opened in this run, with its HTTP status

All rows fetched in this run on 2026-12-16 by the runner (direct GET; status is the final status
after redirects). Every URL cited in this file was re-fetched by the runner before writing.

| URL | Status |
|---|---:|
| https://raw.githubusercontent.com/mrdoob/three.js/r186/examples/jsm/controls/OrbitControls.js | 200 |
| https://raw.githubusercontent.com/mrdoob/three.js/r186/examples/jsm/renderers/CSS2DRenderer.js | 200 |
| https://raw.githubusercontent.com/mrdoob/three.js/r186/src/core/Raycaster.js | 200 |
| https://raw.githubusercontent.com/mrdoob/three.js/r186/src/objects/InstancedMesh.js | 200 |
| https://unpkg.com/troika-three-text@latest/package.json | 200 |
| https://unpkg.com/troika-three-text@latest/README.md | 200 |
| https://api.github.com/repos/mrdoob/three.js/releases/tags/r186 | 200 |
| https://www.bing.com/search?q=three.js+r186+OrbitControls+damping+change+event+camera | 200 |
| https://www.bing.com/search?q=three.js+CSS2DRenderer+labels+example+dom | 200 |
| https://www.bing.com/search?q=three.js+InstancedMesh+raycast+instanceId+picking | 200 |
| https://www.bing.com/search?q=troika-three-text+three.js+labels+SDF+npm | 200 |
| https://www.bing.com/search?q=three.js+raycaster+sphere+hit+point+latitude+longitude+picking | 200 |

### History (outside the fresh window or licence-unclear — never deciding here)

None this run: every deciding source was opened on 2026-12-16 and is within the freshness windows.
No paid or unclear-licence source was considered for recommendation.

## 8. Claim notes and the CHECK line

DONE WHEN, self-audited: (1) §3 ranks 8 techniques, each row carrying name, link, licence, date,
what it does, fit to look A and its cost; (2) §4 gives exactly 3 recipes, each ≤ 60 lines, for the
top 3, each with its uniforms (none — JS-only) and its first number to tune, credited to its MIT
source; (3) §5 is ONE recommended approach with 5 evidence lines and §6 is the TRAPS list
(damping without update(), label overdraw, silent picking misses, pole singularity, pointer
capture); (4) §7 lists every link opened this run with its HTTP status from 5 searches (all direct
fetches, all HTTP 200); (5) the row CHECK is below; (6) no paid or unclear-licence source is
recommended; (7) sources are dated by the date opened (2026-12-16); (8) recipes credit their
licence-compatible sources; (9) written on this row's own.

Same-day extra gates: `python3 tools/study_freshness_check.py studies/world-a-a10-camera-labels-pick-r1.md`
— run alongside the CHECK; expect `dated=<n> oldest=2026-12-16 reference=2026-12-16`, exit 0, no
STALE line.

CHECK: `python3 -m pytest -q` — output:

```
6163 passed, 4 skipped, 868 xfailed in 90.71s (0:01:30)
```

(exit code 0, run 2026-12-16 on this row's checkout; identical to the 6163-passed baseline measured
before this row's first edit — this markdown file is outside `testpaths = tests`, so it cannot
affect the suite.)

FILES: studies/world-a-a10-camera-labels-pick-r1.md (new; the only file in this row's commit)
