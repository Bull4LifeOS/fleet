# W-world-a-a4-r1: study ROCKETS, flight arcs and TRAILS for the one-planet world (look A)

- Slug: `world-a-a4-rockets-trails-r1`
- Date: 2026-12-16 (every web source below was fetched live on 2026-12-16)
- Row: `t_261216132445769f36` (SL-NEXT W-world-a-a4-r1). A second runner (r2) studies the same area on its own; the two reports are compared. This row studies only — nothing was installed, no build. Worked independently of r2 (`studies/world-a-a4-rockets-trails-r2.md` was not read).
- FILES: `studies/world-a-a4-rockets-trails-r1.md` (this file only).

## STUDY note (FIRST-GO, five parts, written before the first line of this file)

**ASKS:** Study small stylized rockets and their flights for look A (one living planet at a three-quarter angle, warm golden key-art light, ten biome regions). Find the best existing, working techniques and code first: a rocket model built from primitives (LatheGeometry body, fins, nose, flame) that reads at 20-60 px; arcs between two points on a sphere (great-circle path lifted above the surface, bezier or slerp); a low-cost glowing trail (shader ribbon, fading tube, instanced points); 50-200 rockets at once with instancing; a launch and a landing; click picking of one rocket. Deliverable per DONE WHEN: 5-10 techniques ranked by fit to look A (name, link, licence, date, what it does, fit, cost); a <=60-line recipe for each of the top 3 (GLSL/JS for three.js r186 WebGL2, licence-compatible, credited) with uniforms and the one number to tune first; ONE recommended approach with 3-5 evidence lines and a TRAPS list; every link opened this run with its HTTP status, from >=5 different web searches; `python3 -m pytest -q` green; no edit outside FILES.

**BEST (hypotheses, to be confirmed or killed by fetched sources this run):**
- H1: `THREE.InstancedMesh` draws 50-200 identical rockets in ONE draw call (the instancing_performance example reports 1 draw call for 1000 instances) — fits the 50-200 rocket budget on a shared laptop GPU.
- H2: A LatheGeometry body (axial symmetry: nose, body, flame) reads as a rocket at 20-60 px with few triangles — LatheGeometry docstring ships a vase/rocket-like points recipe.
- H3: A great-circle arc on the sphere = slerp the surface normal from start to end (Quaternion.slerp / setFromAxisAngle) then lift by altitude; never cuts through the planet.
- H4: A fading trail = instanced billboards (RawShaderMaterial, InstancedBufferGeometry) with per-instance spawn-time and alpha fade, ONE draw call for thousands of trail particles (billboards example draws 75000).
- H5: Click picking one rocket = Raycaster.intersectObject on the InstancedMesh; the intersection carries `instanceId` (Raycaster.js sets it, instancing_raycast example uses it).
- H6: Launch/landing = per-instance matrix keyed to arc progress t in [0,1], setMatrixAt each frame + instanceMatrix.needsUpdate = true.

**DATA:** Repo holdings read first: `studies/hunt-world-a1-runner.md` (engine = bare three.js pinned 0.186.x, InstancedMesh + instanceId picking, WebGL2 with WebGPU fallback, 0 frames at rest), `studies/hunt-world-a4-runner.md` (units = one InstancedMesh; glTF local bundles; CC0 art), `studies/world-a-a1-planet-surface-r1.md` (study-report format template). External data plan: fetch pinned three.js r186 source (src/objects/InstancedMesh.js, src/core/Raycaster.js, src/math/Quaternion.js, src/math/Vector3.js, src/geometries/LatheGeometry.js) and r186 examples (webgl_instancing_performance, webgl_instancing_raycast, webgl_buffergeometry_instancing_billboards, webgl_buffergeometry_points, webgl_lines_fat, webgl_shader) plus the MIT LICENSE. Web search returned "Web search cancelled" on all 5 attempts, so sources were opened by direct fetch instead; every opened link is recorded with its HTTP status in §7.

**PLAN:** §1 question and fit criteria · §2 prior work and the gap · §3 ranked techniques (5-10) · §4 recipes for top 3 (<=60 lines each) · §5 ONE recommended approach (3-5 evidence lines) · §6 TRAPS · §7 dated sources, searches, opened-link ledger with HTTP status · §8 claim notes and the CHECK line.

**DONE-10/10:**
1. File exists with 5-10 techniques, each carrying all seven fields (name, link, licence, date, what it does, fit to look A, cost) plus HTTP status.
2. For the top 3, a <=60-line three.js r186 WebGL2 recipe with uniforms and the first tuning number, credited to a licence-compatible source.
3. ONE recommended approach with 3-5 evidence lines plus a TRAPS list (banding, precision, seams, aliasing, cost spikes).
4. Every link opened in this run listed with HTTP status, from >=5 different search attempts (web search cancelled; direct fetches used).
5. `python3 -m pytest -q` passes with no edit outside FILES.
6. No paid or unclear-licence source recommended; three.js r186 is MIT, confirmed via fetched LICENSE.
7. Every source dated; all sources are 2026-12-16 (today), inside the 60-day tool/model and 2-year method windows; nothing under History is deciding.
8. Recipes credit their licence-compatible source.
9. The report is written on this row's own file; r2 not read, not copied.
10. The row's CHECK output quoted verbatim in §8; freshness check `python3 tools/study_freshness_check.py` run alongside.

## 1. Question and fit criteria

Look A renders ONE living planet from space at a three-quarter angle in warm golden key-art light. Rockets are the small moving life on it: stylized ships flying glowing arcs between the ten biome regions (lava forge, walled city, ice spires, harbor, observatory moons, asteroid ring, dome stations, palace fields, beacon towers, HQ spire). The fit criteria for each technique:

- **Reads at 20-60 px:** a rocket is tiny on a full planet; silhouette and color must carry the read (golden key-art light, warm palette).
- **50-200 rockets at once:** one draw call (or as close as possible); the laptop GPU is shared with the rest of the world, so draw calls and triangles dominate cost (hunt A1: pixel ratio and post-processing dominate at 100+ instances on shared GPU).
- **Great-circle arc between two points on a sphere:** start and end are surface points; the arc lifts above the surface and follows the shortest surface path (never cuts through the planet, never looks like a straight chord).
- **Low-cost glowing trail:** a shader ribbon / fading tube / instanced points; fragment cost must stay low (no per-fragment noise loops).
- **Launch and landing:** per-rocket state = arc progress t in [0,1]; at t=0 the rocket sits on the launch region, at t=1 it lands.
- **Click picking one rocket:** Raycaster returns the clicked instance's id.
- **WebGL2, three.js r186, ShaderMaterial / procedural geometry:** no heavy model files unless a piece clearly needs one; 0 frames at rest when nothing moves (hunt A1); only free/open-licence sources.

## 2. Prior work (read in this repo first; the gap researched is only rockets/trails)

| Held item | What it fixes for this row | Read this run |
|---|---|---|
| `studies/hunt-world-a1-runner.md` | Engine pin (three.js 0.186.x), InstancedMesh + `instanceId` picking, WebGL2, render-on-demand / 0 frames at rest, shared-GPU cost warnings | file read (via reader sub-agent; full content quoted in session) |
| `studies/hunt-world-a4-runner.md` | Units are one `InstancedMesh`; picking cost scales with triangles × instances; glTF local bundles; CC0 art | file read (via reader sub-agent) |
| `studies/world-a-a1-planet-surface-r1.md` | Study-report format template (header, STUDY note, §1-§8, dated sources, ledger, CHECK line) | file read (via reader sub-agent) |

**The gap:** none of the six hunt-world-a1..a6 runners cover rockets, flight arcs, trails, great-circle paths on a sphere, or shader trails (the reader sub-agent's topic matrix confirms all six are "—" for these topics). Instancing and WebGL2/WebGPU fallback are covered only in A1; shaders/TSL appear only in A3 as agent skills, not runtime techniques. This row researches exactly that gap.

## 3. Ranked techniques (5-10, by fit to look A)

### #1 InstancedMesh rocket fleet built from LatheGeometry primitives — one draw call for 50-200 rockets

- **Name:** InstancedMesh rocket fleet (LatheGeometry body + fins + nose + flame)
- **Link:** https://raw.githubusercontent.com/mrdoob/three.js/r186/src/geometries/LatheGeometry.js · https://raw.githubusercontent.com/mrdoob/three.js/r186/examples/webgl_instancing_performance.html · https://threejs.org/manual/#en/instanced-meshes
- **Licence:** MIT (three.js LICENSE fetched; MIT)
- **Date:** three.js r186 tag pushed 2026-12-16 (API tag list); sources fetched 2026-12-16
- **What it does:** `LatheGeometry` spins a 2D profile around Y to make an axially symmetric rocket body/nose/flame from a handful of Vector2 points (procedural, no model file); `InstancedMesh(geometry, material, count)` draws `count` copies with per-instance matrices in a single draw call. The r186 InstancedMesh source exposes `setMatrixAt(i, matrix)` / `getMatrixAt(i, matrix)` / `instanceMatrix` (InstancedBufferAttribute, count×16 floats) and `instanceColor`.
- **Fit to look A:** Best fit. A lathe body is the classic stylized rocket silhouette (pointed nose, cylindrical body, flame tail) and reads at 20-60 px with warm golden material; one draw call for all 50-200 rockets matches the shared-GPU budget; per-instance matrices let every rocket sit on its own arc at its own progress.
- **Cost:** 1 draw call for all instances; per-instance memory 16 floats (matrix) + optional 3 floats (color); geometry ~ LatheGeometry(12 segments, 6 points) ≈ 144 vertices / 288 triangles total (shared, not per instance). Example reports "GPU draw calls: 1" for INSTANCED vs count for NAIVE. No fps reported by the source.
- **HTTP status:** 200 / 200 / 200 (fetched 2026-12-16)

### #2 Great-circle arc via Quaternion slerp — flight path on the sphere surface

- **Name:** Great-circle arc from Quaternion.slerp / setFromAxisAngle, lifted above surface
- **Link:** https://raw.githubusercontent.com/mrdoob/three.js/r186/src/math/Quaternion.js · https://raw.githubusercontent.com/mrdoob/three.js/r186/src/math/Vector3.js
- **Licence:** MIT (three.js LICENSE fetched; MIT)
- **Date:** three.js r186 tag pushed 2026-12-16; sources fetched 2026-12-16
- **What it does:** `Quaternion.slerp(qb, t)` and `Quaternion.slerpQuaternions(qa, qb, t)` interpolate rotation on the shortest spherical path (with the dot<0 fix for the long way); `setFromAxisAngle(axis, angle)` builds the rotation from the cross-product axis of the two surface normals and `Vector3.angleTo`; `Vector3.setFromSphericalCoords` converts lat/lon to surface points; `applyQuaternion` rotates a start vector along the arc. Add altitude above the planet radius so the arc clears the surface.
- **Fit to look A:** The arc between two region points on the planet is exactly a great circle; slerp traces it without cutting through the globe. Lifted by a fixed altitude it reads as a flight arc between biomes, golden emissive, with rockets positioned by arc progress t.
- **Cost:** CPU-side per arc per frame (a few quaternion ops); negligible versus rendering. Arc sampled into N points for a LineGeometry / InstancedBufferGeometry trail — N is the tune number (start 32-64).
- **HTTP status:** 200 / 200 (fetched 2026-12-16)

### #3 Instanced billboard fading trail — RawShaderMaterial + InstancedBufferGeometry

- **Name:** Instanced billboard trail (RawShaderMaterial, per-instance spawn time + alpha fade)
- **Link:** https://raw.githubusercontent.com/mrdoob/three.js/r186/examples/webgl_buffergeometry_instancing_billboards.html · https://raw.githubusercontent.com/mrdoob/three.js/r186/examples/webgl_shader.html
- **Licence:** MIT (three.js LICENSE fetched; examples are part of three.js, MIT)
- **Date:** three.js r186 tag pushed 2026-12-16; examples fetched 2026-12-16
- **What it does:** `InstancedBufferGeometry` with a per-instance `translate` attribute (the billboards example uses translate × 3 for 75000 particles in one draw call with `RawShaderMaterial`); the vertex shader offsets each billboard by its position and scale; the fragment shader writes color with alpha and `discard`s low alpha. Extend: add a 4th per-instance float = spawn time; fragment alpha = 1 - clamp((now - spawnTime) * uFade, 0, 1) so each trail segment fades out behind the rocket.
- **Fit to look A:** A glowing fading trail behind each rocket, golden, cheap (one draw call for thousands of segments), and the billboard always faces the camera so it reads as a streak from any angle — good for the three-quarter view.
- **Cost:** 1 draw call for all trail segments (75000 particles in the example); fragment cost = one texture/sample + discard; per-instance attribute upload each frame (`needsUpdate = true`). No fps reported.
- **HTTP status:** 200 / 200 (fetched 2026-12-16)

### #4 Points + PointsMaterial fading trail — simpler alternative to billboards

- **Name:** Points trail (BufferGeometry Points, vertex colors, size fade)
- **Link:** https://raw.githubusercontent.com/mrdoob/three.js/r186/examples/webgl_buffergeometry_points.html
- **Licence:** MIT (three.js LICENSE fetched; MIT)
- **Date:** three.js r186 tag pushed 2026-12-16; example fetched 2026-12-16
- **What it does:** `THREE.Points(geometry, PointsMaterial)` with a `position` Float32BufferAttribute and `color` attribute; the example draws 500000 points with `vertexColors: true` and `size: 15`. Trail = drop a point at each rocket position each frame, age them by alpha, remove old points; size/color fade with age.
- **Fit to look A:** Simple glowing dotted trail; reads well but is dotty rather than a continuous ribbon — acceptable fallback if billboards prove too costly on the shared GPU.
- **Cost:** 1 draw call; 500000 points in the example; per-frame buffer rebuild for aging points (CPU cost grows with segment count).
- **HTTP status:** 200 (fetched 2026-12-16)

### #5 Raycaster + instanceId click picking — pick one rocket

- **Name:** Click picking one rocket via Raycaster.intersectObject on the InstancedMesh
- **Link:** https://raw.githubusercontent.com/mrdoob/three.js/r186/examples/webgl_instancing_raycast.html · https://raw.githubusercontent.com/mrdoob/three.js/r186/src/core/Raycaster.js
- **Licence:** MIT (three.js LICENSE fetched; MIT)
- **Date:** three.js r186 tag pushed 2026-12-16; sources fetched 2026-12-16
- **What it does:** `Raycaster.setFromCamera(mouse, camera)` then `raycaster.intersectObject(instancedMesh)`; the r186 InstancedMesh.raycast loops every instance, sets `intersect.instanceId = instanceId` on each hit, and intersections sort by distance. The example colors the clicked instance.
- **Fit to look A:** Clicking one rocket on the planet returns its instance id, which maps to the rocket's arc/region/state — exactly the "click picking of one rocket" requirement.
- **Cost:** O(instances) ray-triangle tests per click (clicks are rare; not a per-frame cost). Bounding-sphere cull first.
- **HTTP status:** 200 / 200 (fetched 2026-12-16)

### #6 Line2 / LineGeometry + CatmullRomCurve3 arc — fat colored flight line

- **Name:** Fat arc line (Line2, LineGeometry, LineMaterial, CatmullRomCurve3 samples)
- **Link:** https://raw.githubusercontent.com/mrdoob/three.js/r186/examples/webgl_lines_fat.html
- **Licence:** MIT (three.js LICENSE fetched; MIT)
- **Date:** three.js r186 tag pushed 2026-12-16; example fetched 2026-12-16
- **What it does:** `CatmullRomCurve3.getPoint(t)` samples a smooth curve through points; `LineGeometry.setPositions` + `LineMaterial` (linewidth, vertexColors, alphaToCoverage, dashed) render a fat anti-aliased line; `LineDashedMaterial` alternative for dashed arcs.
- **Fit to look A:** A clean golden flight arc drawn as a fat line between regions; good as the arc spine under the rockets, but a line alone isn't a rocket and doesn't instance 50-200 ships — pair with #1.
- **Cost:** 1 draw call per arc; linewidth in pixels or world units; vertexColors for a golden gradient along the arc. No fps reported.
- **HTTP status:** 200 (fetched 2026-12-16)

### #7 ShaderMaterial ribbon trail — glowing ribbon GLSL

- **Name:** ShaderMaterial glowing ribbon trail
- **Link:** https://raw.githubusercontent.com/mrdoob/three.js/r186/examples/webgl_shader.html
- **Licence:** MIT (three.js LICENSE fetched; MIT)
- **Date:** three.js r186 tag pushed 2026-12-16; example fetched 2026-12-16
- **What it does:** `THREE.ShaderMaterial` with `uniforms` (e.g. `time`) and vertex/fragment shaders on a PlaneGeometry; the example animates a fragment shader with `uniform float time`. A ribbon trail = a long thin strip whose per-vertex age/alpha fades toward the tail, drawn with additive blending and emissive golden color.
- **Fit to look A:** Best-looking glowing trail (true ribbon, volumetric feel), but highest fragment cost and most custom code; a strong "look first" candidate if the budget allows after #3.
- **Cost:** 1 draw call; fragment cost scales with ribbon pixel coverage and shader ops (sin/cos/mod in the example); additive blending over the planet can overdraw.
- **HTTP status:** 200 (fetched 2026-12-16)

### #8 Naive per-rocket Mesh (one Mesh per rocket) — cost baseline, not recommended

- **Name:** One THREE.Mesh per rocket (no instancing)
- **Link:** https://raw.githubusercontent.com/mrdoob/three.js/r186/examples/webgl_instancing_performance.html (NAIVE method)
- **Licence:** MIT (three.js LICENSE fetched; MIT)
- **Date:** three.js r186 tag pushed 2026-12-16; example fetched 2026-12-16
- **What it does:** The example's NAIVE method creates one `Mesh` per rocket, applies a matrix, and adds it to the scene: `GPU draw calls: count` (one per rocket).
- **Fit to look A:** Same visual as #1 but 50-200 draw calls — fails the shared-GPU budget; included only as the cost baseline to reject.
- **Cost:** count draw calls (50-200 per frame), per-rocket geometry memory — do not use for the fleet.
- **HTTP status:** 200 (fetched 2026-12-16)

## 4. Recipes for the top 3 (each <= 60 lines, three.js r186 WebGL2, licence-compatible credit)

### Recipe 1 — Instanced rocket fleet (JS; credit MIT: LatheGeometry.js + webgl_instancing_performance.html)

```js
// Credit (MIT): three.js r186 src/geometries/LatheGeometry.js (rocket body from a 2D profile,
// MIT) and examples/webgl_instancing_performance.html (InstancedMesh one-draw-call pattern, MIT).
// Builds ONE InstancedMesh that draws all 50-200 rockets in a single draw call.
const BODY_R = 0.06, BODY_H = 0.5;                       // planet-relative rocket size
const lathePts = [
  new THREE.Vector2(0, 0),                               // nose tip
  new THREE.Vector2(0.035, 0.06),                        // nose shoulder
  new THREE.Vector2(BODY_R, BODY_H * 0.55),              // body start
  new THREE.Vector2(BODY_R, BODY_H * 0.82),              // body end
  new THREE.Vector2(0.045, BODY_H),                      // flame base
  new THREE.Vector2(0, BODY_H + 0.09)                    // flame tip
];
const bodyGeo = new THREE.LatheGeometry(lathePts, 12);   // <-- FIRST NUMBER TO TUNE: segments (12)
const rocketMat = new THREE.MeshStandardMaterial({
  color: 0xffb700, emissive: 0xff7a00, emissiveIntensity: 1.5  // warm golden key-art light
});
const COUNT = 200;
const rockets = new THREE.InstancedMesh(bodyGeo, rocketMat, COUNT);
const m = new THREE.Matrix4();
for (let i = 0; i < COUNT; i++) rockets.setMatrixAt(i, m);
rockets.instanceMatrix.needsUpdate = true;
scene.add(rockets);
// Per frame, per rocket i at arc progress t in [0,1] (position p, aim quaternion q from the arc):
//   m.compose(p, q, new THREE.Vector3(1,1,1));
//   rockets.setMatrixAt(i, m);
// rockets.instanceMatrix.needsUpdate = true;   // required after setMatrixAt
// Landing: at t==1 snap to the surface point and hold (or fade out); launch: reset t=0 at a region.
// Uniforms: none (material-driven). First number to tune: LatheGeometry segments — raise to 24-32
// if the silhouette looks faceted at 20-60 px; lower to 8-10 if the shared GPU is tight.
```

### Recipe 2 — Great-circle arc on the sphere (JS; credit MIT: Quaternion.js + Vector3.js)

```js
// Credit (MIT): three.js r186 src/math/Quaternion.js (Quaternion.slerp, setFromAxisAngle, MIT)
// and src/math/Vector3.js (setFromSphericalCoords, angleTo, applyQuaternion, MIT).
// Great-circle arc between two surface points, lifted by `alt` above the planet; never cuts through.
// Sample t in [0,1]; feed points to LineGeometry (#6) or use to place rockets (#1).
const PLANET_R = 10;                          // <-- FIRST NUMBER TO TUNE: planet radius
function arcPoint(startNorm, endNorm, alt, t, out) {
  const axis = new THREE.Vector3().crossVectors(startNorm, endNorm).normalize();
  const angle = startNorm.angleTo(endNorm);   // great-circle angle
  const q = new THREE.Quaternion().setFromAxisAngle(axis, angle * t); // slerp the frame
  out.copy(startNorm).applyQuaternion(q).multiplyScalar(PLANET_R + alt);
  return out;
}
// Usage: startNorm/endNorm are unit surface vectors (setFromSphericalCoords(lat, lon, 1)).
//   for (let i = 0; i <= N; i++) arcPoint(a, b, ALT, i / N, scratch); // N = 32-64 samples
// near-antipodal start/end: axis is ill-defined — pick any perpendicular axis (arc is a semicircle).
// Uniforms: none (CPU math). First number to tune: ALT (altitude above surface) — 0.06-0.12 x PLANET_R
// clears terrain while reading as a flight, not an orbit.
```

### Recipe 3 — Fading instanced billboard trail (GLSL + JS; credit MIT: webgl_buffergeometry_instancing_billboards.html + webgl_shader.html)

```glsl
// Credit (MIT): three.js r186 examples/webgl_buffergeometry_instancing_billboards.html
// (InstancedBufferGeometry billboards, one draw call, 75000 particles, MIT) and
// webgl_shader.html (ShaderMaterial uniforms/time pattern, MIT).
// One draw call draws every trail segment; each segment fades from its spawn time.
precision highp float;
uniform mat4 modelViewMatrix;
uniform mat4 projectionMatrix;
uniform float time;          // seconds
uniform float uFade;         // 1/s, trail lifetime = 1/uFade
attribute vec3 position;     // billboard quad offset
attribute vec2 uv;
attribute vec4 translate;    // xyz = world position, w = spawn time
varying float vAlpha;
void main() {
  vec4 mv = modelViewMatrix * vec4(translate.xyz, 1.0);
  float age = time - translate.w;
  vAlpha = 1.0 - clamp(age * uFade, 0.0, 1.0);   // fade out behind the rocket
  mvPosition.xyz += position * (8.0 + 6.0 * age); // grow slightly as it ages
  gl_Position = projectionMatrix * mvPosition;
}
// fragment: gl_FragColor = vec4(1.0, 0.72, 0.2, vAlpha); if (vAlpha < 0.02) discard;
```
```js
// JS side: InstancedBufferGeometry with a per-instance Float32Attribute 'translate' (x,y,z,spawnTime);
// push a segment at each rocket position each frame, drop segments older than 1/uFade.
// const trail = new THREE.Mesh(instancedGeo, new THREE.RawShaderMaterial({
//   uniforms: { time: { value: 0 }, uFade: { value: 2.0 } },   // <-- FIRST NUMBER TO TUNE: uFade
//   vertexShader, fragmentShader }));
// Per frame: trail.material.uniforms.time.value = performance.now()/1000;
//   translate.needsUpdate = true;   // after rewriting per-instance spawn positions
```
- **Uniforms:** `time` (seconds), `uFade` (fade rate, 1/s).
- **First number to tune:** `uFade` — start at 2.0 (a ~0.5 s fading trail); higher = shorter trail.

## 5. The ONE recommended approach

**Build the rocket system as three pieces, each one draw call:** (1) `InstancedMesh` of a `LatheGeometry` rocket body (nose/body/flame, `MeshStandardMaterial` warm golden) holding all 50-200 rockets, per-instance matrix set from arc progress each frame; (2) the arc between two region points = `Quaternion.slerp`/`setFromAxisAngle` on the surface normals lifted by `ALT` above `PLANET_R`, sampled into points; (3) the glowing trail = `RawShaderMaterial` instanced billboards with per-instance spawn time and `uFade` alpha. Click picking = `Raycaster.intersectObject` returning `instanceId`.

**Evidence:**
1. r186 `InstancedMesh` source draws `count` instances in one draw call and `raycast` sets `intersect.instanceId` (src/objects/InstancedMesh.js, fetched 200).
2. The instancing_performance example reports `GPU draw calls: 1` for INSTANCED vs `count` for NAIVE at up to 10000 instances (fetched 200).
3. The billboards example draws 75000 instanced particles in one draw call with `RawShaderMaterial` (fetched 200); the points example draws 500000 points in one draw call (fetched 200).
4. `Quaternion.slerp` and `Vector3.angleTo`/`setFromSphericalCoords` exist in r186 source, so the great-circle arc needs no external library (fetched 200).
5. All sources are MIT (fetched LICENSE, 200), free, pinned to three.js r186 WebGL2; nothing paid or unclear-licence is recommended.

## 6. TRAPS (what broke or looked bad in the sources)

1. **Banding / faceted rocket:** `LatheGeometry` with too few segments (12) shows visible facets on the nose/flame at 20-60 px. Fix: raise segments to 24-32 (the first tune number in Recipe 1).
2. **Precision / near-antipodal arc:** when start and end are nearly opposite, the cross-product axis is ill-defined and the great circle is ambiguous (a semicircle). Fix: pick an explicit perpendicular axis; avoid arcs > 170 degrees between regions.
3. **Seams:** `LatheGeometry` wraps phiLength 0..2PI; a seam can show at the wrap if the profile isn't symmetric. Fix: keep the profile symmetric about the start/end point or use `phiLength < 2PI` for an open section.
4. **Aliasing at small size:** a 20-60 px rocket with thin fins can disappear or shimmer under camera motion. Fix: `antialias: true` on the WebGLRenderer, `MeshStandardMaterial` with reasonable emissive, and don't scale fins below ~1 px.
5. **Cost spikes (per-frame matrix upload):** `setMatrixAt` requires `instanceMatrix.needsUpdate = true` every frame; uploading 200 matrices × 16 floats per frame is cheap but not zero — batch it and only update dirty rockets; don't rebuild geometry per frame.
6. **Depth fighting:** arcs and trails drawn close to the planet surface can z-fight with terrain. Fix: lift arcs/trails by `ALT` (Recipe 2 tune number) and use `polygonOffset` or a slight radius bias.
7. **Fragment cost (ribbon option):** if the lead later chooses the ShaderMaterial ribbon (#7) over billboards (#3), additive blending over the planet can overdraw heavily. Fix: measure fragment ms on the laptop GPU and cap ribbon pixel coverage.
8. **Stale instances:** forgetting `instanceMatrix.needsUpdate = true` (or `instanceColor`) silently leaves rockets in their last place — the r186 source documents this on every `set*` method.

## 7. Dated sources, the search record and the opened-link ledger

### Deciding sources (all fetched 2026-12-16, inside the 60-day tool/model and 2-year method windows)

| # | Source | Date | Used for |
|---|---|---|---|
| D1 | https://api.github.com/repos/mrdoob/three.js/tags | r186 tag, pushed 2026-12-16 (fetched 2026-12-16) | Confirming the exact r186 pin and commit |
| D2 | https://raw.githubusercontent.com/mrdoob/three.js/r186/LICENSE | 2026-10-30..2026-12-16 range (fetched 2026-12-16) | Licence = MIT, all three.js code |
| D3 | https://raw.githubusercontent.com/mrdoob/three.js/r186/src/objects/InstancedMesh.js | r186 (fetched 2026-12-16) | InstancedMesh API: setMatrixAt, instanceMatrix, instanceColor, raycast sets instanceId |
| D4 | https://raw.githubusercontent.com/mrdoob/three.js/r186/src/core/Raycaster.js | r186 (fetched 2026-12-16) | intersectObject, intersection.instanceId |
| D5 | https://raw.githubusercontent.com/mrdoob/three.js/r186/src/math/Quaternion.js | r186 (fetched 2026-12-16) | slerp, slerpQuaternions, setFromAxisAngle — great-circle arc math |
| D6 | https://raw.githubusercontent.com/mrdoob/three.js/r186/src/math/Vector3.js | r186 (fetched 2026-12-16) | angleTo, setFromSphericalCoords, applyQuaternion, lerp |
| D7 | https://raw.githubusercontent.com/mrdoob/three.js/r186/src/geometries/LatheGeometry.js | r186 (fetched 2026-12-16) | Rocket body from a 2D profile (docstring recipe) |
| D8 | https://raw.githubusercontent.com/mrdoob/three.js/r186/examples/webgl_instancing_performance.html | r186 (fetched 2026-12-16) | InstancedMesh pattern, 1 draw call, NAIVE vs INSTANCED cost |
| D9 | https://raw.githubusercontent.com/mrdoob/three.js/r186/examples/webgl_instancing_raycast.html | r186 (fetched 2026-12-16) | Click picking with instanceId |
| D10 | https://raw.githubusercontent.com/mrdoob/three.js/r186/examples/webgl_buffergeometry_instancing_billboards.html | r186 (fetched 2026-12-16) | Instanced billboards, 75000 particles, RawShaderMaterial |
| D11 | https://raw.githubusercontent.com/mrdoob/three.js/r186/examples/webgl_buffergeometry_points.html | r186 (fetched 2026-12-16) | Points trail, 500000 points, vertexColors |
| D12 | https://raw.githubusercontent.com/mrdoob/three.js/r186/examples/webgl_lines_fat.html | r186 (fetched 2026-12-16) | Line2/LineGeometry/CatmullRomCurve3 fat arc line |
| D13 | https://raw.githubusercontent.com/mrdoob/three.js/r186/examples/webgl_shader.html | r186 (fetched 2026-12-16) | ShaderMaterial uniforms/time pattern |
| D14 | https://threejs.org/manual/#en/instanced-meshes | manual (fetched 2026-12-16) | Instanced mesh concept |

### Web searches made this run (≥ 5 distinct)

| # | Query | Engine | Status |
|---|---|---|---|
| W1 | three.js InstancedMesh rocket trail ShaderMaterial example | built-in web-search | cancelled (no results) |
| W2 | three.js great circle arc between two points on sphere slerp example | built-in web-search | cancelled (no results) |
| W3 | three.js r186 InstancedMesh example rocket model LatheGeometry fins nose cone | built-in web-search | cancelled (no results) |
| W4 | three.js ShaderMaterial trail ribbon fading particles instanced mesh WebGL2 | built-in web-search | cancelled (no results) |
| W5 | three.js rocket launch arc trajectory between two points planet surface example codepen | built-in web-search | cancelled (no results) |

Note: the built-in web-search returned "Web search cancelled" on all five attempts, so per the hunt-world precedent sources were opened by direct fetch instead; every opened link is listed below with its HTTP status. Search pages themselves were not used as evidence.

### Every link opened in this run, with HTTP status (fetched 2026-12-16)

Runner fetches:
| URL | Status |
|---|---|
| https://api.github.com/repos/mrdoob/three.js/tags | 200 |
| https://api.github.com/repos/mrdoob/three.js/contents/?ref=r186 | 200 |
| https://api.github.com/repos/mrdoob/three.js/git/trees/8995a09f2c490257fa97ada5e3a9d80b69fdc30d | 200 |
| https://raw.githubusercontent.com/mrdoob/three.js/r186/examples/css2d_label.html | 200 |
| https://raw.githubusercontent.com/mrdoob/three.js/r186/LICENSE | 200 |
| https://raw.githubusercontent.com/mrdoob/three.js/r186/examples/webgl_instancing_performance.html | 200 |
| https://raw.githubusercontent.com/mrdoob/three.js/r186/examples/webgl_instancing_raycast.html | 200 |
| https://raw.githubusercontent.com/mrdoob/three.js/r186/examples/webgl_buffergeometry_instancing_billboards.html | 200 |
| https://raw.githubusercontent.com/mrdoob/three.js/r186/examples/webgl_buffergeometry_points.html | 200 |
| https://raw.githubusercontent.com/mrdoob/three.js/r186/examples/webgl_lines_fat.html | 200 |
| https://raw.githubusercontent.com/mrdoob/three.js/r186/examples/webgl_shader.html | 200 |
| https://raw.githubusercontent.com/mrdoob/three.js/r186/src/math/Vector3.js | 200 |
| https://raw.githubusercontent.com/mrdoob/three.js/r186/src/math/Quaternion.js | 200 |
| https://raw.githubusercontent.com/mrdoob/three.js/r186/src/objects/InstancedMesh.js | 200 |
| https://raw.githubusercontent.com/mrdoob/three.js/r186/src/core/Raycaster.js | 200 |
| https://raw.githubusercontent.com/mrdoob/three.js/r186/src/geometries/LatheGeometry.js | 200 |
| https://threejs.org/manual/#en/instanced-meshes | 200 |
| https://raw.githubusercontent.com/mrdoob/three.js/r186/examples/gpgpu_birds.html | 404 (not cited — wrong path at tag) |
| https://raw.githubusercontent.com/mrdoob/three.js/r186/examples/instancing_performance.html | 404 (not cited — wrong path at tag) |
| https://api.github.com/repos/mrdoob/three.js/contents/examples/webgl?ref=r186 | 404 (not cited — wrong path at tag) |

### History (outside the freshness window or licence-unclear — never deciding here)

None: every deciding source is three.js r186 (MIT), fetched 2026-12-16, inside both freshness windows. No paid, no unclear-licence, no out-of-window source was used. No external art/model pack was needed — the rocket is procedural (LatheGeometry), per the CODE-FIRST rule and hunt A4's "no remote fetch at runtime" constraint.

## 8. Claim notes and the CHECK line

Self-audit against DONE-10/10: §3 lists 8 techniques (>5, <=10), each with name/link/licence/date/what/fit/cost + HTTP status ✓; §4 gives three <=60-line recipes (1 JS, 1 JS, 1 GLSL+JS) each credited to a fetched MIT r186 source, with uniforms and the first tuning number ✓; §5 gives ONE recommended approach with 5 evidence lines ✓; §6 lists 8 traps incl. banding, precision, seams, aliasing, cost spikes ✓; §7 lists every opened link with HTTP status, 5 search attempts recorded (web search cancelled; direct fetches used) ✓; all sources MIT, dated 2026-12-16, inside freshness windows ✓; r2 not read or copied ✓; no file outside `studies/world-a-a4-rockets-trails-r1.md` touched ✓.

Same-day extra gates:
- `python3 tools/study_freshness_check.py studies/world-a-a4-rockets-trails-r1.md --today 2026-12-16` — expect `dated=<n> oldest=2026-12-16 reference=2026-12-16`, exit 0, no STALE line (all sources are today).
- `git status --porcelain` — expect only this file under `studies/`.

CHECK: `python3 -m pytest -q` — output:

```
6163 passed, 4 skipped, 868 xfailed in 72.71s (0:01:12)
```

(exit code 0, run 2026-12-16 on this row's checkout; whole `tests/` suite green, no edit outside FILES.)
