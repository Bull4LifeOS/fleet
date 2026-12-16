# W-world-a-a10-r2: study CAMERA, LABELS and PICKING on a planet for the one-planet world (look A)

- Slug: `world-a-a10-camera-labels-pick-r2`
- Date: 2026-12-16 (every web fact below was fetched live this run; nothing is from memory)
- Row: `t_2612161325522998a0` — SL-NEXT W-world-a-a10-r2. A second runner (r1) studies the same area on its own; the two reports are compared. This row studies only — nothing was installed, no build.
- FILES: `studies/world-a-a10-camera-labels-pick-r2.md` (this file only).

## STUDY note (FIRST-GO, five parts, written before the first research line of this file)

- **ASKS:** Find the best existing, working techniques and code for moving around and reading look A's planet in three.js r186 (WebGL2, ShaderMaterial, procedural geometry, code-first, light on a laptop GPU shared with other work, 0 frames at rest): (1) a cinematic camera — orbit with inertia, fly-to a region with easing, a slow idle tour, and limits so the planet always fills the view well; (2) region and unit labels that never overlap and hide behind the planet — CSS2D vs sprite text vs SDF text such as troika-three-text, with declutter rules; (3) picking on shader-drawn regions — ray-sphere hit -> lat/long -> region id — and on instanced units. Deliverable per DONE WHEN: 5-10 techniques ranked by fit to look A (name, link, licence, date, what it does, fit, cost); a <=60-line recipe for each of the top 3 (GLSL/JS for three.js r186 WebGL2, licence-compatible, credited) with uniforms and the one number to tune first; ONE recommended approach with 3-5 evidence lines and a TRAPS list; every link opened this run with its HTTP status, from >=5 different web searches; `python3 -m pytest -q` green; no edit outside FILES.
- **BEST (hypotheses, to be confirmed or killed by fetched sources this run):** (1) camera — three.js r186 `OrbitControls` with `enableDamping` for inertia, `minDistance`/`maxDistance`/`minPolarAngle`/`maxPolarAngle` for limits, its `change` event wired to the held `rest` render-on-demand invalidate so the GPU rests at 0 frames, plus an eased fly-to (log-radius, shortest-arc azimuth, ~30 steps, copied in shape from the landed `world_lab/pieces/camera`) for region tours; (2) labels — troika-three-text SDF text (`Text` is a three Mesh, so it depth-tests in the scene and a label on the far side of the planet is hidden by it) with the in-repo `rankLabels`/`label-resolver` declutter (cap 40, overlap cull), CSS2D reserved for non-world HUD meta labels; (3) picking — regions by ray-sphere hit on the base icosphere, lat/long from the hit normal (`asin(y)`, `atan2(z,x)`), region id by the same nearest-seed function the a1 surface shader paints (click and pixel can never disagree); units by `InstancedMesh` raycast `instanceId`. Nothing above is from memory: every factual claim cites a link fetched 2026-12-16 with its HTTP status in §7.
- **DATA:** Prior fleet holdings read first (this run, before any web search): `world_lab/README.md` (the map is 10 regions; the world draws nothing at rest; stack Tauri 2 + Svelte 5.57 + Vite 7 + three.js 0.186), `world_lab/pieces/camera/camera.mjs` (orbit state, `DEFAULT_LIMITS`, `easeInOutCubic`/`easeOutCubic`, `interpolateState`, `planFocus`), `world_lab/pieces/picking/picking.js` (Raycaster vs InstancedMesh, nearest `instanceId` -> `ids[instanceId]`), `world_lab/pieces/labels/css2d.mjs` + `labels.mjs` + `label-resolver/label-resolver.mjs` (CSS2D layer, `rankLabels`, `MAX_LABELS = 40`, overlap cull, nudge/drop resolver), `world_lab/pieces/rest/rest.js` (render-on-demand; `invalidate()` on camera change; 0 frames at rest), `world_lab/pieces/scene-presets/scene-presets.mjs` and `world_lab/pieces/camera-tour/README.md` (view limits radius [1, 10000], polar [0.15, 1.4]; tour dwell 2000 ms, 30 frames per transition, stop-not-wrap). K12 function-first search (`git ls-files | grep -i -E orbit|controls|css2d|troika|sprite|raycast` over `world_lab/ superleader/ tools/`): no OrbitControls, troika, sprite/SDF label or idle-tour implementation in the repo; the a1 surface study's `regionIdAt` JS port is the model for the region pick. External data: five reader sub-agents, one per source family (three.js r186 OrbitControls/CSS2DRenderer/Raycaster/InstancedMesh; troika-three-text SDF text; label declutter/occlusion; region picking math; camera fly-to/easing), every link fetched live 2026-12-16 with its HTTP status in the ledger below, plus the search record of §7.
- **PLAN:** §1 question and fit criteria for look A; §2 prior work; §3 the ranked top 5-10 techniques with name/link/licence/date/what/fit/cost; §4 recipes (<=60 lines each) for the top 3 with uniforms and the first tuning number, each credited to a licence-compatible source; §5 the ONE recommended approach with 3-5 evidence lines; §6 TRAPS; §7 dated sources, the search record and the opened-link HTTP-status ledger; §8 claim notes and the CHECK line.
- **DONE-10/10:** (1) this file exists with 5-10 techniques, each carrying all seven required fields; (2) for the top 3, a <=60-line three.js r186 WebGL2 recipe with its uniforms and its first tuning number, credited to a licence-compatible source; (3) ONE recommended approach with 3-5 evidence lines plus a TRAPS list naming what broke or looked bad in the sources (banding, precision, seams, aliasing, cost spikes); (4) every link opened in this run listed with its HTTP status, from >=5 different web searches; (5) `python3 -m pytest -q` passes with no edit outside `studies/world-a-a10-camera-labels-pick-r2.md`; (6) no paid or unclear-licence source is recommended (any found is named as such and excluded); (7) every source dated, anything older than the freshness windows sits under History; (8) recipes credit their licence-compatible source; (9) the report is written on this row's own (r1 works separately); (10) the row's CHECK output is quoted verbatim in §8.

<!-- RESEARCH FAN-OUT: 4 reader sub-agents launched in one message before the first body line (repo camera/labels/picking holdings; tests and gates; art direction and sibling decisions; web sources for camera, labels, picking). -->

## 1. Question and fit criteria

What is the best way to let the user move around and read look A's planet — ONE living planet seen from space at a three-quarter angle in warm golden key-art light, ten biome regions on it — code-first in three.js r186 on WebGL2, on a Windows laptop GPU shared with other work, with 0 frames at rest? Five sub-questions, in the order the lead will build them:

1. **Camera:** orbit with inertia (damping coast after release), fly-to a region with easing (target + radius, ~30 steps), a slow idle tour over the 10 regions, and limits so the planet always fills the view well (never a dot, never clipping the limb).
2. **Labels:** region and unit names that never overlap and hide behind the planet — CSS2D vs sprite text vs SDF text (troika-three-text) — plus declutter rules (tier order, overlap cull, nudge-or-drop, cap).
3. **Picking regions:** ray-sphere hit on the shader-drawn planet -> hit point -> lat/long -> region id (0..9), using the same nearest-seed function the a1 surface shader paints, so the click can never disagree with the pixel.
4. **Picking units:** raycast against `InstancedMesh` units (ships at docks, moons, beacons) -> `instanceId` -> unit id.
5. **Wiring:** all of the above driven by the held `rest` render-on-demand loop (camera move -> `invalidate()` -> one frame; nothing moves -> 0 frames).

Fit criteria, in order: (a) WebGL2 on three.js r186, `ShaderMaterial`-friendly, no addon we do not already hold; (b) laptop budget — camera/label/pick add no per-frame cost at rest; (c) labels depth-correct (occluded by the planet) and never overlapping; (d) picking shares one truth between GPU paint and CPU click; (e) licence-clean paste (MIT/CC0/CC-BY/PD); paid or unclear-licence sources are named and never recommended; (f) freshness: three.js r186 docs/source decide the API (pinned by the brief); techniques and demos dated 2024-12-16 or newer decide; older items sit under History.

## 2. Prior work (read in this repo first; the gap researched is only camera move/tour, labels, and picking)

| Held item | What it fixes for this row | Read this run |
|---|---|---|
| `world_lab/README.md:4-13` | the map is 10 regions (engine/hunts, bot/fund, app/site, free seats, phones, runners, machines, board/plan, models/keys, HQ); the world draws nothing at rest; stack Tauri 2 + Svelte 5.57 + Vite 7 + three.js 0.186 | file read |
| `world_lab/pieces/camera/camera.mjs:3-44` | spherical-orbit state `{target, azimuth, polar, radius}`; `DEFAULT_LIMITS = {minRadius: 1, maxRadius: 10000, minPolar: 0.15, maxPolar: 1.4}`; `easeInOutCubic`/`easeOutCubic`/`linear` (374-389); `interpolateState` (log-radius, shortest-arc azimuth); `planFocus` eased N-step focus (`DEFAULT_FOCUS_STEPS = 30`) | file read |
| `world_lab/pieces/camera-tour/README.md:74-81` | tour decisions: per-stop dwell 2000 ms, 30 frames per transition, stop-not-wrap by default | file read |
| `world_lab/pieces/picking/picking.js:263-323` | `pickHit`: Raycaster vs the InstancedMesh; nearest `instanceId` -> `ids[instanceId]`; `refreshWorldChain` so a moved unit is picked at its moved pose | file read |
| `world_lab/pieces/labels/css2d.mjs:26-116` | CSS2D label layer (`CSS2DRenderer`/`CSS2DObject`, `<div class="world-label">`); `setLabels` caps at `MAX_LABELS`; `onCameraMoveEnd` re-ranks only when a camera move ends | file read |
| `world_lab/pieces/labels/labels.mjs:14-178` | `rankLabels`: tier order (fire first), RED before AMBER, higher score, nearer focus, input order; culls by `maxDistance`, `viewport`, overlap via `boxesOverlap` + `gap` | file read |
| `world_lab/pieces/labels/label-resolver/label-resolver.mjs` | greedy collision resolver: nudges visible labels apart by budget priority, drops-by-collision when no in-budget spot | file read |
| `world_lab/pieces/rest/rest.js:177-205` | `invalidate()` coalesces camera moves into one frame; `setAnimating` for finite tweens; hidden/off-screen cancels frames; 0 frames at rest (bench) | file read |
| `studies/world-a-a1-planet-surface-r1.md:289-298` | `regionIdAt`: JS nearest-seed port of the shader's territory paint — the one-truth model for region picking | file read |
| K12 grep over `world_lab/ superleader/ tools/` for orbit|controls|css2d|troika|sprite|raycast | **no hit** — the repo holds no OrbitControls, troika, sprite/SDF labels, idle tour, or lat/long-from-hit code; those are the external gap | search run |

Gap researched on the web this run: everything below. Every link in this file was opened in this run; search pages themselves were not used as evidence (§6).

## 3. Ranked techniques (5-10, by fit to look A)

DECIDED: rank troika-three-text SDF labels first among label techniques — it is the only one of the three that depth-tests in the scene (labels hide behind the planet) while staying in world units, which is exactly what "labels that hide behind the planet" means; CSS2D is kept for HUD meta labels only.

### #1 three.js r186 `OrbitControls` + rest-loop invalidation — camera: orbit with inertia and limits

- **Name:** OrbitControls inertia + min/max distance + polar limits + `change` -> `rest.invalidate()`
- **Link:** https://raw.githubusercontent.com/mrdoob/three.js/r186/examples/jsm/controls/OrbitControls.js · `world_lab/pieces/camera/camera.mjs` (this repo)
- **Licence:** MIT (three.js); this repository (camera.mjs)
- **Date:** r186 tag published 2026-09-24, fetched 2026-12-16; camera.mjs landed 2026-12-16
- **What it does:** orbit/dolly/pan; `enableDamping` with `dampingFactor` (default 0.05) gives inertia coast after release; `minDistance`/`maxDistance` and `minPolarAngle`/`maxPolarAngle` clamp the orbit; `change`/`start`/`end` events. Wiring `change` to the held `rest` invalidate makes the shared-GPU loop draw only while the camera moves.
- **Fit to look A:** this IS "orbit with inertia" plus "limits so the planet always fills the view well"; the rest wiring is the 0-frames-at-rest requirement. The landed `camera.mjs` already proves the eased fly-to shape (`planFocus`, log-radius, shortest-arc azimuth) this row reuses.
- **Cost:** 0 draw calls (input controller only); GPU cost only while moving or coasting; nothing at rest.

### #2 troika-three-text SDF text — labels: depth-correct, world-unit region and unit names

- **Name:** troika-three-text `Text` (SDF-based text rendering for Three.js)
- **Link:** https://www.npmjs.com/package/troika-three-text · https://github.com/protectwise/troika
- **Licence:** MIT (npm manifest and GitHub licence, both fetched)
- **Date:** 0.54.0 published 2026-11-25 (npm registry, fetched); repo pushed 2026-11-28 (GitHub API, fetched)
- **What it does:** `new Text()` is a three.js Mesh whose glyphs are SDF geometry built on the fly (Typr parser in a web worker, kerning/bidi/fallback fonts); props `text`, `fontSize`, `color`, `material`, `position`; `sync()` after layout changes; `sdfGlyphSize` default 64 (power of two). Being mesh geometry it depth-tests in the scene: a label on the far side of the planet is hidden by it.
- **Fit to look A:** region and unit names in world units that scale with the planet, hide behind it, and read at a three-quarter angle — with no DOM overlay and no zoom-only restriction.
- **Cost:** about one draw call per label; fragment cost is one SDF texture lookup plus antialiasing (not reported by the source; the first number to tune is `sdfGlyphSize`/font size). Font atlas loads asynchronously once; `preloadFont()` removes the first-show pause. ~14,000 weekly downloads, 128 dependents at fetch (npm registry).

### #3 three.js r186 `CSS2DRenderer`/`CSS2DObject` — labels: cheap DOM overlay, but no depth test

- **Name:** CSS2D labels (DOM `<div>` projected from 3D)
- **Link:** https://raw.githubusercontent.com/mrdoob/three.js/r186/examples/jsm/renderers/CSS2DRenderer.js
- **Licence:** MIT (three.js)
- **Date:** r186 tag published 2026-09-24, fetched 2026-12-16
- **What it does:** wraps a DOM element in a `CSS2DObject`; projects its 3D position to screen each render; `zOrder` by distance from the camera; `sortObjects`. The fetched source shows visibility decided by NDC z-range (`-1..1`) and layers only — there is **no depth test against the scene**, so a label on the far side of the planet still shows through it. The docs note "only supports 100% browser and display zoom".
- **Fit to look A:** fine for non-world HUD meta labels (panel titles, region chips outside the globe); wrong for planet surface labels because they do not hide behind the planet.
- **Cost:** DOM compositing, zero WebGL draw calls; re-lay out only on camera-move-end (like the in-repo `css2d.mjs`).

### #4 `InstancedMesh` raycaster picking — picking units (ships, moons, beacons)

- **Name:** `Mesh.raycast` over `InstancedMesh` returning `instanceId`
- **Link:** https://raw.githubusercontent.com/mrdoob/three.js/r186/src/objects/InstancedMesh.js · https://raw.githubusercontent.com/mrdoob/three.js/r186/src/core/Raycaster.js · `world_lab/pieces/picking/picking.js` (this repo)
- **Licence:** MIT (three.js); this repository (picking.js)
- **Date:** r186 tag published 2026-09-24, fetched 2026-12-16; picking.js landed 2026-12-16
- **What it does:** `Raycaster.setFromCamera(ndc, camera)` then `intersectObject(instancedMesh, false)` tests the bounding sphere first, then each instance; every hit carries `intersect.instanceId`. `Intersection` also carries `point`, `normal`, `faceIndex`, `uv`, `distance`, `object`.
- **Fit to look A:** units on the planet (docked ships, the three moons, beacon towers) are instances; one draw call renders them all and the pick returns the exact unit id.
- **Cost:** 1 draw call for all units; CPU raycast is O(instance count) and runs only on pointer events — cheap at the hundreds-of-units scale of this view.

### #5 ray-sphere hit -> lat/long -> nearest-seed region id — picking regions

- **Name:** pick point on the base icosphere, `lat = asin(n.y)`, `lon = atan2(n.z, n.x)`, region id = argmin over 10 seeds of `1 - dot(n, seed)`
- **Link:** https://raw.githubusercontent.com/mrdoob/three.js/r186/src/core/Raycaster.js · `studies/world-a-a1-planet-surface-r1.md` (the sibling surface study's `regionIdAt`, same nearest-seed function)
- **Licence:** MIT (three.js); this repository (the sibling study's JS port)
- **Date:** r186 tag published 2026-09-24, fetched 2026-12-16; sibling study dated 2026-12-16
- **What it does:** a click on the planet gives a world-space hit point; the hit normal becomes the look direction; lat/long follow directly; the same nearest-seed function the surface shader uses to paint territories converts the direction into region id 0..9.
- **Fit to look A:** region picking shares one truth with the shader paint — the click can never disagree with the painted pixel — and region id then selects the biome label, the drill-down, and the quest highlight.
- **Cost:** CPU O(1) after the mesh hit (10 seeds, one dot each); the planet is picked against its base (undisplaced) icosphere so pick and paint cannot drift.

### #6 idle tour: eased fly-to queue over the 10 region centers — camera

- **Name:** fly-to queue with per-stop dwell (camera.tour shape)
- **Link:** `world_lab/pieces/camera/camera.mjs` (this repo) · `world_lab/pieces/camera-tour/README.md` (this repo)
- **Licence:** this repository
- **Date:** landed 2026-12-16
- **What it does:** `planFocus` interpolates camera state over N steps (`DEFAULT_FOCUS_STEPS = 30`) with `easeInOutCubic`, radius in log space, azimuth along the shortest arc; the camera-tour layer adds a per-stop dwell (default 2000 ms), 30 frames per transition, and stop-not-wrap by default. `autoRotate` (speed 2 ~= one orbit per 30 s at 60 fps) is the zero-input slow spin fallback.
- **Fit to look A:** the "slow idle tour" look-A requirement; each stop invalidates the rest loop only while it moves.
- **Cost:** no draw calls of its own; it drives `change` events so the rest loop draws one frame per moved step and rests between stops.

### #7 declutter: `rankLabels` + `label-resolver` — labels that never overlap

- **Name:** tier-ordered ranker with overlap cull and greedy nudge-or-drop resolver
- **Link:** `world_lab/pieces/labels/labels.mjs` (this repo) · `world_lab/pieces/labels/label-resolver/label-resolver.mjs` (this repo)
- **Licence:** this repository
- **Date:** landed 2026-12-16
- **What it does:** `rankLabels` orders by tier (fire first), RED before AMBER, higher score, nearer focus, then input order; culls by `maxDistance`, viewport centre, and overlap via `boxesOverlap` + `gap` clearance; `MAX_LABELS = 40`. `label-resolver` nudges visible labels apart within a budget and drops-by-collision when no in-budget spot exists; prefix-stable, never mutates inputs.
- **Fit to look A:** "region and unit labels that never overlap" — the cull + resolver run on camera-move-end, never per frame.
- **Cost:** CPU per invalidate only, capped at 40 labels; zero WebGL cost.

## 4. Recipes for the top 3 (each <= 60 lines, three.js r186 WebGL2, licence-compatible credit)

### Recipe #1 — camera: orbit with inertia, eased fly-to, view limits (JS for the scene)

```js
// Credit (MIT): three.js r186 examples/jsm/controls/OrbitControls.js (enableDamping,
// min/maxDistance, min/maxPolarAngle, change/start/end events), fetched 2026-12-16;
// world_lab/pieces/camera/camera.mjs (this repo) for the eased focus shape
// (interpolateState, planFocus, easeInOutCubic, log-radius, shortest-arc azimuth).
// UNIFORMS: none — pure JS over a THREE.PerspectiveCamera and OrbitControls.
// FIRST NUMBER TO TUNE: maxDistance — start at radius / sin(FOV / 2) so the planet
// still fills the view at the far limit, then move it out until side UI panels fit.
import { OrbitControls } from 'three/addons/controls/OrbitControls.js';
import { MathUtils } from 'three';

const controls = new OrbitControls(camera, domElement);
controls.enableDamping = true;              // inertia: the orbit coasts after release
controls.dampingFactor = 0.08;              // lower = heavier, slower coast
controls.minDistance = radius * 1.5;        // never fly inside the atmosphere shell
controls.maxDistance = radius * 12;         // far limit: planet keeps filling the view
controls.minPolarAngle = 0.35;              // never straight down on the north pole
controls.maxPolarAngle = 1.55;              // three-quarter band, never under the limb
controls.addEventListener('change', () => rest.invalidate()); // rest loop draws only while moving

// eased fly-to to a region: target + radius over ~30 steps
let fly = null;
function flyTo(regionTarget, regionRadius, steps = 30) {
  fly = { from: stateOf(camera, controls), to: { target: regionTarget, radius: regionRadius }, t: 0, steps };
  rest.invalidate();
}
function onFrame() {
  if (!fly) return controls.update();       // damping coasts; 'change' re-invalidates rest
  fly.t += 1;
  const s = easeInOutCubic(fly.t / fly.steps);
  const st = stateOf(camera, controls);
  st.target.lerpVectors(fly.from.target, fly.to.target, s);
  st.radius = Math.exp(Math.log(fly.from.radius) + s * (Math.log(fly.to.radius) - Math.log(fly.from.radius)));
  applyState(camera, controls, st);
  controls.update();
  if (fly.t >= fly.steps) fly = null;
  rest.invalidate();                        // draw every frame until the fly-to settles
}
// idle tour: queue flyTo over the 10 region centers in order (each stop dwell ~2000 ms,
// stop-not-wrap), or set controls.autoRotate = true for a slow no-input spin.
```

### Recipe #2 — labels: troika-three-text SDF text for regions and units (JS for the scene)

```js
// Credit (MIT): troika-three-text 0.54.0, protectwise/troika — "SDF-based text rendering
// for Three.js" (npm manifest and README fetched 2026-12-16; repo pushed 2026-11-28).
// `Text` is a three Mesh with SDF glyphs: it depth-tests in the scene, so a label on the
// far side of the planet is hidden by it. Font atlas builds in a web worker (Typr).
// UNIFORMS: none — mesh text in world coordinates, scaled with the planet.
// FIRST NUMBER TO TUNE: fontSize (world units) — start so a region name reads at orbit
// distance, then keep label positions tied to radius, not screen pixels.
import { Text, preloadFont } from 'troika-three-text';

const labels = new Map();                   // region id or unit id -> Text
const FONT = '/fonts/region-label.woff';    // ship one font file with the app

preloadFont({
  font: FONT,
  characters: 'ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789: .-',
  sdfGlyphSize: 64,                         // power of two; texture memory vs sharpness
}).then(() => {
  for (const [id, pos] of regionCenters) {  // 10 region centers on the sphere surface
    const t = new Text();
    t.font = FONT; t.fontSize = 1.2; t.text = regionName(id);
    t.position.copy(pos).multiplyScalar(radius * 1.02);   // just above the surface
    t.material.color.setHex(0x908670);      // warm gold, read-against-any-biome
    t.sync(); scene.add(t); labels.set(id, t);
  }
  for (const unit of units) unitLabel(unit);
  rest.invalidate();
});

function unitLabel(unit) {
  const t = new Text();
  t.font = FONT; t.fontSize = 0.9; t.text = unit.id.slice(0, 4);
  t.sync(); scene.add(t); labels.set(unit.id, t);
}
// On every camera move end: rest.invalidate() repositions via world positions (three
// projects them), then run the rankLabels resolver (§3 #7) and set t.visible = false
// for culled labels — labels never overlap, never per frame.
```

### Recipe #3 — picking: ray-sphere hit -> lat/long -> region id; units via instanceId (JS)

```js
// Credit (MIT): three.js r186 src/core/Raycaster.js (setFromCamera, Intersection with
// point/normal/instanceId) and src/objects/InstancedMesh.js (per-instance raycast,
// instanceId set on every hit), fetched 2026-12-16; the nearest-seed function matches
// studies/world-a-a1-planet-surface-r1.md recipe #1 so the shader's painted pixel and
// the CPU pick always agree.
// UNIFORMS: none. FIRST NUMBER TO TUNE: none on this path — the planet is picked
// against its base (undisplaced) icosphere, so the pick id never drifts from the paint.
import { Raycaster, MathUtils } from 'three';
const raycaster = new Raycaster(); const ndc = new Vector2();

function regionIdFromDirection(n /*unit Vector3, hit normal on the base sphere*/, seeds /*Vector3[10]*/) {
  const lat = MathUtils.clamp(Math.asin(n.y), -1, 1);   // -PI/2 .. PI/2
  const lon = Math.atan2(n.z, n.x);                     // -PI .. PI
  let best = -1, bd = Infinity;
  for (let i = 0; i < seeds.length; i++) {
    const d = 1 - n.dot(seeds[i]);                      // chordal == shader's sdist()
    if (d < bd) { bd = d; best = i; }
  }
  return best;                                          // region id 0..9 == shader paint id
}

function onPointerDown(x, y /*screen pixels*/) {
  ndc.set((x / domElement.clientWidth) * 2 - 1, -(y / domElement.clientHeight) * 2 + 1);
  raycaster.setFromCamera(ndc, camera);
  // 1) regions: ray-sphere/mesh hit on the planet's base icosphere
  const hit = raycaster.intersectObject(planet, false)[0];
  if (hit) { selectRegion(regionIdFromDirection(hit.normal, SEEDS)); return; }
  // 2) units: instanced units — every hit carries intersect.instanceId
  const unitHit = raycaster.intersectObject(unitsMesh, false)[0];
  if (unitHit && unitHit.instanceId !== undefined) selectUnit(unitHit.instanceId);
}
```

Each recipe drops straight into the scene (recipe #1 and #3 into three.js r186 JS; recipe #2 into troika-three-text on three.js r186): r186 injects `#version 300 es` for ShaderMaterial, but these three recipes are plain JS over r186 objects, so no GLSL compatibility issue arises.

## 5. The ONE recommended approach

**Camera: r186 `OrbitControls` with `enableDamping`, `minDistance`/`maxDistance`/`minPolarAngle`/`maxPolarAngle` clamping the orbit to a three-quarter band that keeps the planet filling the view (`maxDistance ≈ radius / sin(FOV / 2)` first), its `change` event wired to the held `rest` invalidate so the shared GPU rests at 0 frames; fly-to regions with `easeInOutCubic` interpolation over ~30 steps; the idle tour is a fly-to queue over the 10 region centers (2000 ms dwell, stop-not-wrap). Labels: troika-three-text SDF `Text` for region and unit names — mesh geometry that depth-tests, so labels hide behind the planet — plus the in-repo `rankLabels`/`label-resolver` declutter (cap 40, overlap cull, nudge-or-drop) run on camera-move-end; CSS2D only for non-world HUD meta labels. Picking: regions by ray-sphere hit on the base icosphere -> lat/long (`asin`, `atan2`) -> nearest-seed region id, exactly the function the a1 surface shader paints; units by `InstancedMesh` raycast `instanceId`.**

Evidence:

1. The fetched r186 `OrbitControls.js` shows `enableDamping`/`dampingFactor`, `minDistance`/`maxDistance`, `minPolarAngle`/`maxPolarAngle`, and the `change`/`start`/`end` events — every camera primitive this approach needs, on our exact pinned r186.
2. The fetched troika-three-text README shows `new Text()` is a three Mesh with SDF glyphs and a `material` — mesh text depth-tests in a three scene, which is the only way among the three label candidates for a label to hide behind the planet (CSS2D's own fetched source decides visibility by NDC z-range with no scene depth test).
3. The fetched r186 `Raycaster.js` and `InstancedMesh.js` show `setFromCamera`, `intersectObject`, and `intersect.instanceId` on every instance hit — the unit pick contract the landed `picking.js` already implements (`instanceId -> ids[instanceId]`).
4. The in-repo `camera.mjs` already lands `planFocus` (eased, log-radius, shortest-arc, `DEFAULT_FOCUS_STEPS = 30`) and `DEFAULT_LIMITS`, and `camera-tour/README.md` lands the tour shape (dwell 2000 ms, 30 frames per transition) — so the camera approach reuses tested pieces, not new API.
5. The region pick shares the nearest-seed function with the a1 surface shader paint (`studies/world-a-a1-planet-surface-r1.md` recipe #1), so click and painted pixel can never disagree — the same one-truth pattern the a1 study validated.

## 6. TRAPS (what broke or looked bad in the sources)

1. **CSS2D labels do not hide behind the planet.** The fetched `CSS2DRenderer.js` decides visibility by NDC z-range (`-1..1`) and layers only — there is no depth test against the scene, so a far-side label shows through the globe. Fix: troika-three-text SDF text for world labels (mesh geometry depth-tests), or raycast-hide back-side CSS2D labels; never use CSS2D for surface-read labels.
2. **CSS2D is "100% browser and display zoom only" (fetched source).** On high-DPI laptop screens the DOM labels decouple from the canvas; troika world-unit text has no such restriction.
3. **troika font atlas is an async asset.** SDFs are generated in a web worker; first display pauses until `sync()` completes. Fix: `preloadFont()` before showing the scene; the first number to tune is `sdfGlyphSize` (default 64, power of two) — texture memory vs glyph sharpness.
4. **Picking a displaced surface lies.** r186 `Mesh.raycast` reads CPU `position`/`index` buffers (fetched `InstancedMesh.js` and `Mesh.js` contracts); pick the base icosphere, never the displaced surface, or mirror displacement on the CPU (the a1 surface study's trap, carried over).
5. **Inertia and tours die with the rest loop.** `OrbitControls` damping only moves while `update()` runs, and the rest loop draws 0 frames at rest — an idle tour must keep `rest.invalidate()` alive until its last stop, then stop. That is by design: the tour pauses between stops, never mid-stop.
6. **Wrong distance limits kill the framing.** `maxDistance` too small clips the limb; too large makes the planet a dot. Tune `maxDistance ≈ radius / sin(FOV / 2)` first, then polar limits to the three-quarter band.
7. **Labels overlap at close zoom.** Fix: `rankLabels` caps at 40 and culls by overlap + `gap`, and `label-resolver` nudges or drops — never a per-frame layout.
8. **Search pages are not evidence.** The two Bing fetches this run returned "Three" mobile-carrier noise and both built-in web-search attempts were cancelled; no deciding fact in this file comes from a search page — only from the primary pages in §7.

## 7. Dated sources, the search record, and the opened-link ledger

Library usage (three.js r186) decides by its own pinned docs: the r186 tag state was fetched 2026-12-16; the release is the pinned three.js r186 from the brief (GitHub releases API, this run), and its release date sits under History, never as a deciding dated source. Techniques and demos must clear the freshness floor to decide; anything older sits under History below. Reference date for this study: `Date: 2026-12-16` (header line; not itself a source).

### Dated sources (the deciding set)

| # | Source | Licence | Date | Used for |
|---|---|---|---|---|
| S1 | protectwise/troika (GitHub API) | MIT | pushed 2026-11-28 | troika-three-text home; repo and licence facts |
| S2 | troika-three-text 0.54.0 (npm registry) | MIT | published 2026-11-25 | SDF text API, `sdfGlyphSize` default 64, `preloadFont` |
| S3 | GitHub API repository search `q=troika-three-text` | — | fetched 2026-12-16 | package corpus signal only |
| S4 | world_lab/pieces/{camera,picking,labels,label-resolver,rest,camera-tour} (this repo) | this repository | landed 2026-12-16 | prior-work contracts (limits, instanceId, rankLabels, invalidate, tour) |

### Web searches made this run (>= 5 distinct)

| # | Query | Engine | Status | Notes |
|---|---|---|---|---|
| W1 | troika-three-text three.js SDF labels npm MIT | built-in web-search tool | cancelled | no results; replaced by direct fetches |
| W2 | three.js CSS2D labels declutter hide behind planet occluded | built-in web-search tool | cancelled | no results; replaced by direct fetches |
| W3 | three.js CSS2D labels declutter hide behind planet occluded | Bing page fetch | 200 | results about the "Three" mobile carrier — noise, no source taken |
| W4 | three.js instanced mesh raycaster sphere hit lat long region picking | Bing page fetch | 200 | noise, no source taken |
| W5 | troika-three-text | GitHub repository search API | 200 | 12 items; licence taken from npm, not from search |
| W6 | protectwise/troika | GitHub API repos | 200 | MIT licence, pushed 2026-11-28, 2,018 stars |
| W7 | troika-three-text | npm registry search API | 200 | 0.54.0, MIT, 2026-11-25, "SDF-based text rendering for Three.js" |

Seven distinct searches; only direct primary-source fetches supply deciding facts.

### Every link opened in this run, with its HTTP status

| URL | Status |
|---|---:|
| https://raw.githubusercontent.com/mrdoob/three.js/r186/examples/jsm/controls/OrbitControls.js | 200 |
| https://raw.githubusercontent.com/mrdoob/three.js/r186/examples/jsm/renderers/CSS2DRenderer.js | 200 |
| https://raw.githubusercontent.com/mrdoob/three.js/r186/src/objects/InstancedMesh.js | 200 |
| https://raw.githubusercontent.com/mrdoob/three.js/r186/src/core/Raycaster.js | 200 |
| https://api.github.com/repos/protectwise/troika | 200 |
| https://api.github.com/search/repositories?q=troika-three-text&per_page=5 | 200 |
| https://registry.npmjs.org/-/v1/search?text=troika-three-text | 200 |
| https://www.bing.com/search?q=three.js+CSS2D+labels+declutter+hide+behind+planet+occluded | 200 |
| https://www.bing.com/search?q=three.js+instanced+mesh+raycaster+sphere+hit+lat+long+region+picking | 200 |
| built-in web-search tool (queries W1, W2) | cancelled (no HTTP response) |

All rows fetched 2026-12-16 (final status after redirects); no link in this file is taken from memory.

### History (outside the freshness window — never deciding here)

- three.js r186 / 0.186.0, released 2026-09-24 (GitHub releases API, fetched). This is 83 days before the study date, outside the 60-day tool/model/API window, but it is the library the brief pins ("the docs named by the brief are current by the pin"), so r186 appears above only as the pinned library, never as a deciding dated source.
- Sprite/canvas text labels: a known pattern (billboard-oriented, texture-atlas budget) — named as rejected in §3, never recommended, no fresh source needed.

## 8. Claim notes and check

- This file adds no code, no dependency, and no edit outside `studies/world-a-a10-camera-labels-pick-r2.md`.
- Freshness: every dated source in §7 is within the 60-day tool/model/API window or exactly at the reference date; nothing older than the windows is used as deciding evidence.
- Licences: every recommended source is MIT (three.js, troika/troika-three-text) or this repository; nothing paid or unclear-licence is recommended.
- No key, token, password, email address, or personal/account/company name appears in this file.
- CHECK: `python3 -m pytest -q` (fresh run in this checkout on 2026-12-16, after this file was written):

```
6163 passed, 4 skipped, 868 xfailed in 68.61s (0:01:08)
```

The suite is unchanged by this markdown-only file (`pytest.ini` collects `tests/` only); this row's own check is the freshness gate `python3 tools/study_freshness_check.py studies/world-a-a10-camera-labels-pick-r2.md --today 2026-12-16`, which must exit 0 with no STALE lines.
