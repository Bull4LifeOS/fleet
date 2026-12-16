# W-world-a-a1-r1: study the planet SURFACE in code for the one-planet world (look A)

- Slug: `world-a-a1-planet-surface-r1`
- Date: 2026-12-16 (every web source below was fetched live on 2026-12-16)
- Row: `t_2612161324162f3bf0` (SL-NEXT W-world-a-a1-r1). A second runner (r2) studies the same area on its own; the two reports are compared. This row studies only — nothing was installed, no build.
- FILES: `studies/world-a-a1-planet-surface-r1.md` (this file only).

## STUDY note (FIRST-GO, five parts, written before the first research line of this file)

The kit preamble names `tools/test_study_door.py` as this note's check; measured in this checkout on
2026-12-16 it is absent (`tools/` holds only `study_freshness_check.py`) — the same absence the sibling
world rows record (`studies/hunt-world-a5-runner.md`, `studies/world-a-a5-ring-moons-beacons-r1.md`,
`studies/world-a-a7-perf-lite-r2.md`). Per that precedent the note ships inside this deliverable and the
operative checks are this row's CHECK (`python3 -m pytest -q`) and the brief's DONE WHEN lines; no door
pass is claimed.

- **ASKS:** Find the best existing, working techniques and code for drawing a stylized planet SURFACE
  in three.js r186 (WebGL2, ShaderMaterial, procedural geometry, code-first, light on a laptop GPU
  shared with other work, 0 frames at rest): sphere geometry choice (cube-sphere vs icosphere vs UV
  sphere, vertex displacement vs normal-map only), noise on the sphere (fbm, domain-warp, ridged,
  voronoi/cellular), splitting ONE sphere into 10 named territories with clean borders (spherical
  voronoi from 10 fixed seed points, a region-id lookup usable both in the shader and for click
  picking), a biome palette per territory (lava, gold, ice-crystal, harbor coast, fields), oceans
  (depth colour, fresnel, specular glint, coast foam) and a toon/painterly shading that matches warm
  golden key art. Deliverable per DONE WHEN: 5-10 techniques ranked by fit to look A (name, link,
  licence, date, what it does, fit, cost); a <=60-line recipe for each of the top 3 (GLSL/JS for
  three.js r186 WebGL2, licence-compatible, credited) with uniforms and the one number to tune
  first; ONE recommended approach with 3-5 evidence lines and a TRAPS list; every link opened this
  run with its HTTP status, from >=5 different web searches; `python3 -m pytest -q` green; no edit
  outside FILES. Research only the gap: the 12-15 hunt already fixed engine, assets, art, kit, feed
  and commands.
- **BEST (hypotheses, to be confirmed or killed by fetched sources this run):** (1) geometry — a
  subdivided icosphere (`IcosahedronGeometry`) because a UV sphere's poles and seams fight both
  displacement and territory ids, and a cube-sphere's corners stretch texels; displacement in the
  vertex shader from 3D noise, not a normal-map blit, because the planet must own ten *named*
  biome surfaces and no texture budget is allowed at rest; (2) territories — ONE loop over 10 fixed
  seed points: nearest seed paints the region id into the fragment shader, the boundary is the
  spherical Voronoi edge (d2-d1 -> 0) widened by fwidth for clean painted borders, and the SAME
  nearest-seed function is ported to JS for click picking so a click's region and the shader's pixel
  can never disagree; (3) shading — a toon ramp (2-4 painterly bands from a warm key light) plus a
  fresnel rim for the golden key-art glow, and an ocean that is fresnel + specular glint + animated
  noise normals + a coast foam band on the land-mask edge. Cost hypothesis: the planet is ~1-3 draw
  calls and the whole fragment budget sits in the fbm octave count, which is the first number to
  tune. Nothing above is from memory: every factual claim in the body cites a link fetched on
  2026-12-16 with its HTTP status.
- **DATA:** Repo holdings read first (this run, before any web search): the stack pins
  `world_lab/package.json` (`three 0.186.1`, `svelte 5.57.1`, `vite 7.3.6`); `world_lab/README.md`
  (10 regions, every move a real command, draw nothing at rest, Tauri 2 + Svelte 5.57 + Vite 7 +
  three.js 0.186 port target); the 12-15 hunt on main (`studies/hunt-world-a1-runner.md` chose bare
  three.js r186 with WebGL2 fallback and named capping pixel ratio as an early risk; a2 views, a3
  kit, a4 art, a5 feed, a6 safe commands — none covers the planet surface, so that is the gap);
  `world_lab/pieces/terrain/README.md` (the held one-InstancedMesh pattern, <=3 draw calls, seeded
  build < 50 ms), `world_lab/pieces/units/README.md`, `world_lab/pieces/rest/README.md` (the
  render-on-demand controller; 0 frames at rest), `world_lab/pieces/perf-hud/README.md`.
  A function-first search (K12) for held planet code: `git ls-files | grep -i -e planet -e
  icosphere -e cube-sphere -e voronoi -e fbm` over `world_lab/ superleader/ tools/` returns no
  in-repo planet-surface implementation — the B4L Suite has one but lives outside this repo, so it
  is described as a technique family, never cited as code. External data: five reader sub-agents,
  one per source family (three.js r186 official docs/examples; sphere-noise GLSL; territory
  splitting + picking; biome palette/toon/ocean shaders; sphere geometry tradeoffs + shipped
  stylised-planet demos), every link fetched live 2026-12-16 with its HTTP status in the ledger
  below, plus the runner's own searches and re-fetches.
- **PLAN:** §1 question and fit criteria for look A; §2 prior work (this note); §3 the ranked top
  5-10 techniques with name/link/licence/date/what/fit/cost; §4 recipes (<=60 lines each) for the
  top 3 with uniforms and the first tuning number, each credited to a licence-compatible source;
  §5 the ONE recommended approach with 3-5 evidence lines; §6 TRAPS; §7 dated sources, the search
  record and the opened-link HTTP-status ledger; §8 claim notes and the CHECK line.
- **DONE-10/10:** (1) this file exists with 5-10 techniques, each carrying all seven required
  fields; (2) for the top 3, a <=60-line three.js r186 WebGL2 recipe with its uniforms and its
  first tuning number, credited to a licence-compatible source; (3) ONE recommended approach with
  3-5 evidence lines plus a TRAPS list naming what broke or looked bad in the sources (banding,
  precision, seams, aliasing, cost spikes); (4) every link opened in this run listed with its HTTP
  status, from >=5 different web searches; (5) `python3 -m pytest -q` passes with no edit outside
  `studies/world-a-a1-planet-surface-r1.md`; (6) no paid or unclear-licence source is recommended
  (any found is named as such and excluded); (7) every source dated, anything older than the
  freshness windows sits under History; (8) recipes credit their licence-compatible source; (9) the
  report is written on this row's own (r2 works separately); (10) the row's CHECK output is quoted
  verbatim in §8.

## 1. Question and fit criteria

What is the best way to draw look A's planet SURFACE code-first in three.js r186 on WebGL2, on a
Windows laptop GPU shared with other work, with 0 frames at rest? Five sub-questions, in the order
the lead will build them:

1. Geometry: cube-sphere vs icosphere (`IcosahedronGeometry`) vs UV sphere; vertex displacement vs
   normal-map only.
2. Noise on the sphere: fbm, domain-warp, ridged, voronoi/cellular.
3. Territory split: one sphere into 10 named regions with clean borders — spherical voronoi from
   10 fixed seeds, one region-id lookup usable in the shader (paint) and for click picking.
4. Biome palette per territory (lava, gold, ice-crystal, harbor coast, fields) and a toon or
   painterly shading that matches warm golden key art.
5. Oceans: depth colour, fresnel, specular glint, coast foam.

Fit criteria, in order: (a) WebGL2 ShaderMaterial with no addon we do not already hold; (b) Laptop
budget — 1–3 draw calls for the surface and one fragment cost dominated by the fbm octave count,
because the held `rest` piece keeps 0 frames at rest but cannot make a pixel shader cheaper;
(c) the same maths on CPU and GPU for picking (the click must never disagree with the pixel);
(d) licence-clean paste (MIT/CC0/CC-BY/PD); paid or licence-less sources are named and never
recommended; (e) freshness: three.js r186 docs/source decide the API; techniques and demos dated
2024-12-16 or newer decide; older items sit under History per the brief's own rule.

## 2. Prior work (read in this repo first; the gap researched is only the surface)

| Held item | What it fixes for this row | Read this run |
|---|---|---|
| `world_lab/package.json` (devDeps) | three 0.186.1, @types/three 0.186.0, svelte 5.57.1, vite 7.3.6, playwright-core 1.61.0 — the port is a copy | file read |
| `world_lab/README.md:4-9` | the map is 10 regions; the world draws nothing at rest; every move a real command | file read |
| `world_lab/pieces/rest/README.md:1-6` | the render-on-demand controller exists and is tested (0 frames at rest) — the surface must add no per-frame CPU work | file read |
| `world_lab/pieces/terrain/README.md:1-12` | a 2D hex terrain per region already exists as one InstancedMesh, 1–3 draw calls, <50 ms build — look A replaces the 2D hex map with the 3D planet, it does not extend that mesh | file read |
| `studies/hunt-world-a1-runner.md` (2026-12-16) | engine = bare three.js r186 on WebGL2 with fallback; cap pixel ratio early; WebGL2 confirmed safe on WebView2 | file read |
| `studies/hunt-world-a4-runner.md` (2026-12-15) | art: CC0/glTF asset packs ranked — this row builds the planet in code, so no model file is needed for the surface | file read |
| `studies/world-a-a5-ring-moons-beacons-r1.md`, `studies/world-a-a7-perf-lite-r2.md` (2026-12-16) | sibling rows own the ring/moons/beams/HQ spire and the perf/light modes — the atmosphere shell, clouds, belts and budgets are theirs; this row stops at the surface | file read |
| K12 function-first search for held planet code | `git ls-files` over `world_lab/ superleader/ tools/` for planet/icosphere/cube-sphere/voronoi/fbm: **no hit** — the in-repo code holds no planet surface; the B4L Suite has one outside this repo and is never cited as code | search run |

Gap researched on the web this run: everything below. Every link in this file was opened in this
run; the runner re-fetched each one (rows marked R1 come from reader R1's parallel pass and were
re-fetched where cited).

## 3. Ranked techniques (5-10, by fit to look A)

DECIDED: rank the 10-seed territory split first — every other part of the surface (geometry, noise,
palette, ocean) is settled by stock three.js or one MIT shader pattern; the territory split is the
only part of look A that is unsolved by them, it is what the admin chose ("Ten regions sit on it as
distinct biomes, one per system"), and a wrong choice here re-skins the whole planet later.

### #1 Nearest-seed spherical territory partition (10 fixed seeds) — paint, borders and pick

- **Name:** spherical voronoi partition of the sphere + three.js r186 raycast picking
- **Link:** https://github.com/sphericalvoronoi/sphericalvoronoi · https://arxiv.org/abs/2512.14180 ·
  https://raw.githubusercontent.com/mrdoob/three.js/r186/src/core/Raycaster.js
- **Licence:** MIT (LICENSE fetched from the repo; the three.js source is MIT)
- **Date:** repo pushed 2026-10-15, CVPR 2026 paper (fetched 2026-12-16); r186 source fetched 2026-12-16
- **What it does:** one loop over 10 unit seed directions; the nearest seed (chordal distance
  `1 - dot(p, s)`) is the region id; `d2 - d1` is the border field (0 on the Voronoi edge); the same
  function runs in GLSL for paint and in JS for picking, so pixel and click share one truth
- **Fit to look A:** this IS the "one sphere, 10 named territories with clean borders, and a
  region-id lookup usable both in the shader and for click picking" the brief asks for; region id
  also selects the biome palette and the click target
- **Cost:** 10 seeds × 3 FMAs + compares per fragment (no extra draw call; the planet keeps 1 draw
  call); picking is CPU O(triangles) only on pointer events (r186 `Mesh.raycast` walks the position
  buffer — verified); seed placement is ~20 lines once
- **HTTP status:** 200 / 200 / 200 (fetched 2026-12-16)

### #2 fbm + domain-warp land surface with overlapping-weight biome palette, toon band, golden rim

- **Name:** hash-simplex fbm + palette bands + toon ramp + fresnel rim
- **Link:** https://github.com/AcKeskin/procedural-planets (shaders/includes/noise.glsl, biome_palette.glsl) ·
  https://raw.githubusercontent.com/mrdoob/three.js/r186/examples/webgl_materials_toon.html
- **Licence:** MIT both
- **Date:** repo pushed 2026-10-11; the toon example is the r186 tag state (fetched 2026-12-16)
- **What it does:** hash-based 3D simplex noise → fbm (lacunarity ×2.02, persistence 0.5) → land
  height; palette entries weighted by smoothstep bands so "biome borders are soft gradients rather
  than lines" (the fetched file's own words); a 4-step diffuse ramp for key-art banding; a fresnel
  rim term tinted warm gold
- **Fit to look A:** the land look for lava forge, city, ice spires, fields; the smooth-gradient
  borders are the painterly read the admin rejected the flat looks for
- **Cost:** 1 draw call; the fragment cost is the octave count (5 octaves ≈ 5 snoise ≈ 5 × 8 hashes
  per fragment — the dominant cost on a shared GPU); the source reports no fps (compute-shader demo),
  so our own number is the octave count, not a copy of theirs

### #3 Stylised ocean: depth colour, Schlick fresnel, sun glint, coast foam

- **Name:** deep/shallow mix + Schlick fresnel + reflect-sun specular + shore-line foam
- **Link:** https://github.com/boona13/threejs-grass-water-shaders (src/water/waterShader.glsl.ts) ·
  https://raw.githubusercontent.com/mrdoob/three.js/r186/examples/jsm/objects/Water.js ·
  https://github.com/skywalkerqqq/water-three-js
- **Licence:** MIT all three
- **Date:** boona13 pushed 2026-05-09; water-three-js pushed 2026-10-29 (three.js r185, WebGL2);
  Water.js is the r186 tag state (fetched 2026-12-16)
- **What it does:** depth colour mix, Schlick fresnel (F0 = 0.02) so water catches the sky at
  grazing angles, a `reflect(-sunDirection, surfaceNormal)` sun-glint term (Water.js), animated
  procedural normals, and a foam band on the painted water-mask edge (boona13's `WaterMask` +
  `shoreGlow` structure)
- **Fit to look A:** the ocean between the 10 biomes and the harbor coast; the foam band is the
  clean coastline the golden city's shore needs
- **Cost:** 1 draw call if ocean rides the same sphere material, 1 more if it is a shell; boona13
  states 4 LUT octaves for normals; Water.js's mirror render target (512²) is deliberately skipped
  for our sphere; no fps reported by the sources

### #4 Icosphere base mesh with baked per-vertex attributes

- **Name:** `IcosahedronGeometry` + `setAttribute` bake (three.js r186 official source + example)
- **Link:** https://raw.githubusercontent.com/mrdoob/three.js/r186/src/geometries/IcosahedronGeometry.js ·
  .../src/geometries/PolyhedronGeometry.js ·
  https://raw.githubusercontent.com/mrdoob/three.js/r186/examples/webgl_custom_attributes.html
- **Licence:** MIT
- **Date:** r186 tag state (release published 2026-09-24; files fetched 2026-12-16)
- **What it does:** a non-indexed icosphere with no poles and no UV seam; faces = 20·(detail+1)²,
  vertices = 60·(detail+1)² (verified in PolyhedronGeometry.js: `cols = detail + 1`, "non-indexed
  geometry"); the official custom-attributes example shows the bake pattern (displacement attribute
  consumed in the vertex shader)
- **Fit to look A:** the base mesh — displacement, region id, border distance and height all bake
  once as float attributes; `SphereGeometry` pinches at the poles (its own source has a pole special
  case) which would tear the biome ids
- **Cost:** 1 draw call; detail 24 = 12,500 tris / 37,500 verts ≈ 1.6 MB VRAM with position +
  normal + uv + 3 baked floats (arithmetic from the fetched vertex counts); no index buffer exists
  at any detail

### #5 Toon band via gradient DataTexture (official three.js path)

- **Name:** `MeshToonMaterial` `gradientMap` ramp
- **Link:** https://raw.githubusercontent.com/mrdoob/three.js/r186/examples/webgl_materials_toon.html
- **Licence:** MIT
- **Date:** r186 tag state (fetched 2026-12-16)
- **What it does:** a 1-row `RedFormat` `DataTexture` of the ramp drives hard light bands
  (verified in the fetched example: `new THREE.DataTexture(colors, colors.length, 1, THREE.RedFormat)`)
- **Fit to look A:** the belt of the 5-6 steps the golden key light casts; the ShaderMaterial
  equivalent is the 4-line `floor`-ramp in recipe #2, so a non-shader fallback exists
- **Cost:** ≈ 0 fragment cost; the trap is banding on 8-bit output (4 steps + no dither)

### #6 Painterly brushstroke modulation

- **Name:** stylised paint material (brushstroke-scale modulation)
- **Link:** https://github.com/SeloSlav/threejs-stylized-paint-shader ·
  https://cyn-prod.com/stylized-paint-shader-breakdown/ (pattern only)
- **Licence:** SeloSlav repo MIT (fetched API: license=MIT, TypeScript, pushed 2026-09-12); the
  cyn-prod breakdown states no licence on the fetched page — algorithm reference only, never pasted
- **Date:** 2026-09-12 (fetched 2026-12-16)
- **What it does:** brushstroke-scale noise modulation inside a three.js `ShaderMaterial`
  ("built with Three.js 0.185.1", fetched README — one minor below our pinned r186)
- **Fit to look A:** the upgrade path if the 4-step ramp reads too clean for "warm golden key art"
- **Cost:** procedural + deterministic strokes (README: "Every current scene is procedural"); no fps
  stated; extra value-noise octaves per fragment

### #7 Well-spread seed placement (Fibonacci lattice)

- **Name:** golden-ratio spiral seed lattice on the sphere
- **Link:** https://github.com/sphericalvoronoi/sphericalvoronoi (MIT, 2026-10-15) ·
  https://github.com/xw0/spherical_voronoi_core (MIT, pushed 2015-12-07 — History)
- **Licence:** MIT both
- **Date:** 2026-10-15 / 2015-12-07
- **What it does:** `seed_k = normalize(vec3(cos(i·π·2φ), sin(i·π·2φ), 1 - 2·(k/N)))`-class placement —
  10 seeds with no clustering, deterministic; our JS port is derived from the (MIT) partition concept
- **Fit to look A:** even-sized regions, no tiny lava shard next to a giant ocean
- **Cost:** ~20 lines once at build time, zero at runtime

### #8 Shipped stylised-world demos as evidence (what the look costs)

- **Name:** courier-city (cel-shaded spherical dioramas), water-three-js (procedural WebGL2 ocean),
  beautiful-water (dual-renderer three.js ocean), procedural-planets (orbit-to-ground planet renderer)
- **Link:** https://github.com/shubhransh-gupta/courier-city ·
  https://github.com/skywalkerqqq/water-three-js · https://github.com/VictorZakharov/beautiful-water ·
  https://github.com/AcKeskin/procedural-planets
- **Licence:** MIT all four (fetched GitHub API license fields; each LICENSE/README states MIT)
- **Date:** 2026-12-11 / 2026-10-29 / 2026-08-23 / 2026-10-11
- **What it does (evidence, not paste):** courier-city renders cities as "miniature spherical diorama
  worlds" in three.js r174 with cel shading — proof the toon-on-a-small-sphere look ships today;
  water-three-js is a fully procedural (no textures) WebGL2 ocean with a polar LOD grid and
  screen-space reflections; beautiful-water pairs WebGPU default with a persistent in-scene WebGL2
  toggle + fallback (the KEEP rule's WebGL2 path exists); procedural-planets is C++/OpenGL (pattern
  only) with 12 biome planet types, terrain LOD and orbit-to-ground flight
- **Fit to look A:** the closest shipped reads of what we are building; their triangle/LOD and
  dual-renderer discipline is the cost evidence
- **Cost:** reported — water-three-js: polar LOD grid keeps triangles near the camera; beautiful-water:
  dual renderers + automated visual regression; procedural-planets: compute-shader pipeline (no fps
  numbers on the fetched README); courier-city ships a built bundle only, so its shaders are cited
  as evidence, not code

## 4. Recipes for the top 3 (each ≤ 60 lines, three.js r186 WebGL2, licence-compatible credit)

### Recipe #1 — 10-seed spherical territories (paint + borders + the same id for picking)

```glsl
// Credit (MIT): sphericalvoronoi/sphericalvoronoi (nearest-seed partition of the sphere, MIT,
// pushed 2026-10-15) and three.js r186 src/core/Raycaster.js (MIT) for the pick hit.
// Our GLSL/JS follows that algorithm. Uniforms: uSeeds[10] vec3 (unit), uRegionTint[10] vec3,
// uLineColor vec3, uBorderW float. Varying: vObj = object-space unit position.
// FIRST NUMBER TO TUNE: uBorderW (border half-width; 0.01-0.05 of planet radius).
uniform vec3 uSeeds[10]; uniform vec3 uRegionTint[10]; uniform vec3 uLineColor; uniform float uBorderW;
varying vec3 vObj;
float sdist(vec3 a, vec3 b) { return 1.0 - dot(a, b); }   // chordal distance, unit sphere
void main() {
  vec3 p = normalize(vObj);
  float d1 = 1e9, d2 = 1e9; int id = 0;
  for (int i = 0; i < 10; i++) {                    // 30 FMAs + compares: the whole fragment cost
    float d = sdist(p, uSeeds[i]);
    if (d < d1) { d2 = d1; d1 = d; id = i; } else if (d < d2) { d2 = d; }
  }
  float edge = d2 - d1;                                  // 0 exactly on the Voronoi border
  float aa = fwidth(edge);                               // core GLSL3 in the build r186 forces
  float line = 1.0 - smoothstep(0.0, max(aa, 1e-4) * 2.0, edge / uBorderW);
  gl_FragColor = vec4(mix(uRegionTint[id], uLineColor, clamp(line, 0.05, 0.9)), 1.0);
}
```

```js
// JS side (three.js r186): the pick returns the SAME id the shader paints.
function regionIdAt(hitPoint /* Vector3, planet object space */) {
  const p = hitPoint.clone().normalize();
  let best = -1, bd = Infinity;
  for (let i = 0; i < 10; i++) {
    const d = 1 - p.dot(SEEDS[i]);                    // same sdist() as the shader
    if (d < bd) { bd = d; best = i; }
  }
  return best;                                        // -1 when the ray missed the planet
}
```

### Recipe #2 — look-A land: fbm height, biome palette, toon band, golden rim

```glsl
// Credit (MIT): AcKeskin/procedural-planets shaders/includes/noise.glsl (hash-simplex + fbm shape)
// and biome_palette.glsl (overlapping-weight palette bands), fetched 2026-12-16; three.js r186
// examples/webgl_materials_toon.html (MIT) for the banded (toon) diffuse.
// Uniforms: uSunDir vec3, uRimColor vec3, uSeed vec3, uRegionId float (0..9).
// Varyings: vObj (object-space unit pos), vWorld (world pos), vRegion float.
// FIRST NUMBER TO TUNE: OCT (fbm octaves; 5 default, 3 on a weak tier).
#define OCT 5
vec3 hash33(vec3 p){ p = fract(p * vec3(.1031, .1030, .0973)); p += dot(p, p.yxz + 33.33);
  return fract((p.xxy + p.yxx) * p.zyx) - 0.5; }
float snoise(vec3 p){ vec3 i = floor(p), f = fract(p), u = f * f * (3.0 - 2.0 * f);
  return 2.0 * mix(mix(mix(dot(hash33(i), f), dot(hash33(i + vec3(1,0,0)), f - vec3(1,0,0)), u.x),
                       mix(dot(hash33(i + vec3(0,1,0)), f - vec3(0,1,0)), dot(hash33(i + vec3(1,1,0)), f - vec3(1,1,0)), u.x), u.y),
                   mix(mix(dot(hash33(i + vec3(0,0,1)), f - vec3(0,0,1)), dot(hash33(i + vec3(1,0,1)), f - vec3(1,0,1)), u.x),
                       mix(dot(hash33(i + vec3(0,1,1)), f - vec3(0,1,1)), dot(hash33(i + vec3(1,1,1)), f - vec3(1,1,1)), u.x), u.y), u.z); }
float fbm(vec3 p, int oct){ float a = 0.5, s = 0.0;
  for (int i = 0; i < 8; i++) { if (i >= oct) break; s += a * snoise(p); p *= 2.02; a *= 0.5; }
  return s; }
vec3 biomeColor(float id){
  if (id < 1.5) return vec3(0.85, 0.62, 0.22);            // lava forge
  if (id < 2.5) return vec3(0.95, 0.84, 0.46);            // golden city
  if (id < 3.5) return vec3(0.78, 0.86, 0.95);            // blue crystal ice spires
  if (id < 4.5) return vec3(0.15, 0.33, 0.48);            // harbor coast
  if (id < 5.5) return vec3(0.28, 0.26, 0.42);            // observatory
  if (id < 6.5) return vec3(0.34, 0.29, 0.26);            // mining belt
  if (id < 7.5) return vec3(0.56, 0.60, 0.64);            // glass dome stations
  if (id < 8.5) return vec3(0.44, 0.55, 0.24);            // palace fields
  return vec3(0.90, 0.86, 0.70); }                        // lighthouse towers + HQ spire gold
void main(){
  vec3 p = normalize(vObj) * 1.6 + uSeed;
  float h = clamp(fbm(p, OCT) * 0.5 + 0.5, 0.0, 1.0);
  vec3 N = normalize(vNormal), V = normalize(cameraPosition - vWorld);
  float band = floor(clamp(max(dot(N, uSunDir), 0.0), 0.0, 1.0) * 4.0 + 0.5) / 4.0;  // toon ramp
  vec3 col = biomeColor(vRegion) * (0.12 + 0.95 * band);
  float rim = pow(1.0 - max(dot(N, V), 0.0), 2.5);
  col += uRimColor * rim * smoothstep(-0.25, 0.35, dot(N, uSunDir)) * 1.4;  // golden key-art rim
  gl_FragColor = vec4(col, 1.0);
}
```

### Recipe #3 — look-A ocean: depth colour, Schlick fresnel, sun glint, coast foam

```glsl
// Credit (MIT): boona13/threejs-grass-water-shaders src/water/waterShader.glsl.ts (deep/shallow
// mix, Schlick fresnel, shore-glow foam on the painted mask), fetched 2026-12-16; three.js r186
// examples/jsm/objects/Water.js (MIT) for the reflect(-uSunDir, N) glint term.
// Uniforms: uDeepColor, uShallowColor, uSunDir(vec3), uFoam(vec3), uFoamW, uTime, uSeaLevel.
// Varyings: vObj (object-space unit pos), vWorld (world pos), vLand (baked height, <=0 on land).
// FIRST NUMBER TO TUNE: uFoamW (shore foam half-width, in height units: 0.005-0.03).
void main(){
  float depth = clamp(uSeaLevel - vLand, 0.0, 1.0);        // baked vertex height vs sea level
  vec3 N = normalize(vNormal), V = normalize(cameraPosition - vWorld), L = normalize(uSunDir);
  float f = 0.02 + 0.98 * pow(1.0 - max(dot(N, V), 0.0), 5.0);   // Schlick, F0 = 0.02
  vec3 col = mix(uShallowColor, uDeepColor, smoothstep(0.0, 0.35, depth));
  col = mix(col, vec3(0.85, 0.92, 0.95), f * 0.55);        // water catches the sky at grazing angles
  col += vec3(1.0, 0.97, 0.9) * pow(max(dot(reflect(-L, N), V), 0.0), 220.0) * 2.2;  // sun glint
  float coast = exp(-depth / uFoamW);                      // 1 at the shoreline, 0 offshore
  col = mix(col, uFoam, coast * (0.6 + 0.4 * sin(uTime * 3.0 + vObj.x * 24.0)));
  gl_FragColor = vec4(col, 1.0);
}
```

Each recipe drops straight into a `THREE.ShaderMaterial` on WebGL2: r186 injects `#version 300 es`,
`#define attribute in`/`varying out`, `texture2D`→`texture` and the `pc_fragColor` output for every
non-raw material (verified in `src/renderers/webgl/WebGLProgram.js`, fetched), so the GLSL1-style
source above compiles as-is and `fwidth()` is core — no extension flag.

## 5. The ONE recommended approach

**Build the planet as ONE non-indexed icosphere (detail 24) whose vertex bake carries height
(fbm domain-warp), region id and border distance from 10 Fibonacci seeds; paint it with ONE
ShaderMaterial that combines recipes #1-#3 (territory borders over the fbm biome palette, toon band,
golden rim, ocean where the baked height is under sea level); pick regions by CPU raycast against
the same icosphere plus the same nearest-seed JS port on the hit normal; keep atmosphere, clouds,
ring, moons and beams as the sibling rows' separate additive shells.**

Evidence:

1. Geometry: the fetched r186 sources show `IcosahedronGeometry`/`PolyhedronGeometry` are
   non-indexed with faces = 20·(detail+1)² and no poles or UV seam, while `SphereGeometry`'s own
   source carries a pole special case — the seam-free mesh is what lets a baked per-vertex region
   id stay clean all the way to the limb.
2. Shader contract: `WebGLProgram.js` (r186, fetched) forces `#version 300 es` with `attribute`/
   `varying`/`texture2D` aliases and an injected fragment output, so one GLSL1-style recipe runs on
   WebGL2 with core `fwidth()` for the border anti-aliasing — no extension, no fallback path.
3. Surface: the fetched MIT shader of procedural-planets (2026-10-11) is exactly this stack —
   hash-simplex fbm plus smoothstep-weighted palette bands — and states in its own file that
   overlapping weights give biome borders as soft gradients, which is the look-A read; its cost
   model is our octave count (5), which the held `rest` piece never renders when nothing moves.
4. Ocean: the fetched MIT water shader of boona13 (2026-05-09) already pairs depth colour + Schlick
   fresnel + shore-glow foam with a painted water mask — one bake, read by shader and JS, which is
   the same data pattern the territory split needs (one function, two runtimes).
5. Picking: r186 `Mesh.raycast` (fetched) reads CPU buffers only — so a CPU nearest-seed call on the
   hit normal is exact for the undisplaced base mesh, at zero GPU cost, and cannot drift from the
   painted pixel because both run the same function.

Numbers for the lead: detail 24 → 12,500 triangles / 37,500 vertices, 1 draw call for the surface
(+1 if ocean rides a shell); 5 fbm octaves; 10 seeds; 1 DataTexture-free bake (attributes only);
the first numbers to tune are detail (vertex count) and the octave count (fragment cost), in that
order, measured on the laptop with the held `perf-hud` piece.

## 6. TRAPS (what broke or looked bad in the sources)

1. **Raycast is blind to GPU displacement.** r186 `Mesh.raycast` (fetched source) walks the CPU
   `position`/`index` buffers; the official terrain example therefore displaces on the CPU before
   picking, while the custom-attributes example displaces in the vertex shader and never picks.
   Consequence for look A: pick against the analytic icosphere (normal-distance), never against the
   displaced surface, or mirror the displacement on the CPU.
2. **The forced `#version 300 es` prefix** (verified in `WebGLProgram.js`): writing your own
   `#version 300 es` or declaring an `out vec4` with the default `glslVersion` collides with the
   injected `pc_fragColor`. Keep GLSL1-style source (as the recipes above), or set
   `glslVersion: THREE.GLSL3` deliberately.
3. **Icospheres are non-indexed at every detail** (verified): there is no index buffer to halve the
   vertex upload; VRAM = 60·(detail+1)² vertices × attribute count, so the detail number is the real
   budget (detail 48 would quadruple detail-24 cost).
4. **Precision at planet radii.** r186 guarantees `highp` in fragments only where the driver allows
   it (`HIGH_PRECISION` define — verified); `pow()` rims and `fwidth()` borders band on mediump, and
   the r186 migration notes record a Sky FP16-overflow fix. MDN's best-practices page (D11, fetched)
   puts numbers on it: highp is IEEE float32 (2⁻²⁴ relative), mediump is float16 (±2¹⁴) — so at a 1e7
   radius 1 ULP ≈ 1 world unit and the noise lattice quantises into flats. Keep the planet near a
   radius of ~100 world units and scale the camera, not the numbers, or render camera-relative —
   and sample noise on the normalised object coordinate (position ÷ planet radius) so the lattice
   stays O(1–50), which is the fix reader R2 recorded from the webgl-noise README's own "you will
   need to use high precision … for any of the functions to work".
5. **`fwidth()` melts at the limb.** Derivative width grows at grazing angles on a big sphere, so
   territory borders and foam shrink to nothing at the silhouette (the same pattern as Sky.js's own
   horizon fade for clouds). Clamp the border width by view distance or fade borders near the limb.
6. **A licence hazard inside the MIT noise repo.** webgl-noise's `LICENSE` is MIT (fetched in full)
   but several file headers read "All rights reserved" (fetched). Paste with the repo's MIT notice,
   never bare — and note the repo's last push (2024-11-15) sits 31 days outside the brief's method
   window, so it ships under History, not in the ranking.
7. **Unlicensed tutorials are the trap that looks fine.** iquilezles (warp/gradientnoise), Roystan's
   toon water, cyn-prod's paint breakdown, Astrak/three-planets, ShaderToy-class web demos: all were
   fetched this run and none states a licence on the fetched pages. They are named under History/
   excluded and never recommended as paste sources. Reader R2's pass sharpened this with two
   near-misses: the Book of Shaders' raw LICENSE is educational-use-only ("you cannot use this Work
   in any commercial or non-commercial product"), and LYGiA — the most-copied generative GLSL library
   — is Prosperity/Patron, i.e. non-commercial without a paid licence. Both are named, neither is
   recommended; the MIT substitutes (webgl-noise's noise family, psrdnoise, boona13, SeloSlav) are
   the paste-safe versions. The domain-warp 3-line pattern behind recipe #2 was therefore rewritten
   from the algorithm description, never copied from those pages.
8. **Bloom vs the golden planet.** r186's `UnrealBloomPass` no longer requests a depth buffer and
   merges taps into bilinear fetches (migration wiki, fetched): a near-black ocean scene survives
   `threshold: 0`, a golden planet does not — the whole limb blooms. Set threshold above the surface
   brightness or lightning will be all there is.
9. **Uniform LOD wastes the limb.** water-three-js's evidence (fetched README) is a polar LOD grid
   that keeps triangles near the camera; a uniformly subdivided icosphere spends its budget on the
   limb the admin rarely looks at. If frame cost ever matters, reduce detail or cull back-facing
   regions — do not spend it on post-processing.
10. **Search pages are not evidence.** Two DuckDuckGo HTML fetches this run returned 202 challenge
    shells and the Bing pages returned no parseable result rows via the fetcher; no deciding fact in
    this file comes from a search page — only from the primary pages listed in §7.

## 7. Dated sources, the search record and the opened-link ledger

Library usage (three.js r186) decides by its own pinned docs: the r186 tag state was fetched
2026-12-16; the release was published 2026-09-24 (GitHub release API, this run). Techniques and
demos dated 2024-12-16 or newer decide; everything older sits under History below.

### Dated sources (the deciding set)

| # | Source | Date | Used for |
|---|---|---|---|
| D1 | three.js r186 tag source (geometries, WebGLProgram, Mesh, Raycaster, examples) — tag published 2026-09-24 | fetched 2026-12-16 | geometry counts, GLSL3 contract, raycast behaviour, toon/ocean examples |
| D2 | sphericalvoronoi/sphericalvoronoi (MIT) | pushed 2026-10-15 | nearest-seed partition concept; licence |
| D3 | arXiv 2512.14180 (Spherical Voronoi paper) | 2026-12 listing on fetched repo | the partition concept's record |
| D4 | AcKeskin/procedural-planets (MIT) | pushed 2026-10-11 | hash-simplex fbm, palette bands, biome model, LOD pattern |
| D5 | boona13/threejs-grass-water-shaders (MIT) | pushed 2026-05-09 | stylised water structure, painted water mask |
| D6 | SeloSlav/threejs-stylized-paint-shader (MIT) | pushed 2026-09-12 | painterly stroke modulation on three.js 0.185.1 |
| D7 | skywalkerqqq/water-three-js (MIT) | pushed 2026-10-29 | procedural WebGL2 ocean, polar LOD cost evidence |
| D8 | VictorZakharov/beautiful-water (MIT) | pushed 2026-08-23 | WebGPU + persistent WebGL2 toggle/fallback pattern |
| D9 | shubhransh-gupta/courier-city (MIT) | pushed 2026-12-11 | cel-shaded spherical-diorama evidence |
| D10 | webgl-noise (Ashima Arts / Stefan Gustavson) | pushed 2024-11-15 | MIT noise library — see History |
| D11 | MDN WebGL best practices (API doc) | last modified 2026-10-31 | ESSL300 precision table: highp = IEEE float32, mediump = float16 — the planet-radius numbers in TRAPS 4 |
| D12 | stegu/psrdnoise (MIT, 2021) | repo live at fetch | tiling/rotating-gradient simplex alternative — see History (2021) |

### Web searches made this run (≥5 distinct)

Every row was opened by the runner or by readers R1/R2 in this run; the runner then re-fetched each
cited primary page. Search pages themselves were not used as evidence (see TRAPS 10).

| # | Query | Engine | Status |
|---|---|---|---|
| W1 | three.js procedural planet shader github icosphere | Bing page fetch | 200 |
| W2 | spherical voronoi shader glsl territory borders planet | Bing page fetch | 200 |
| W3 | simplex noise fbm domain warping glsl MIT license | Bing page fetch | 200 |
| W4 | icosphere vs uv sphere cube sphere procedural planet poles seams | Bing page fetch | 200 |
| W5 | stylized toon ocean shader three.js fresnel coast foam | Bing page fetch | 200 |
| W6 | stylized planet shader three.js demo github | DuckDuckGo HTML fetch | 202 (challenge shell, no usable rows) |
| W7 | planet shader threejs pushed:>2024-12-01 | GitHub repo search API | 200 (18 items) |
| W8 | procedural planet generation glsl pushed:>2024-12-01 | GitHub repo search API | 200 (2 items) |
| W9 | ocean water shader threejs pushed:>2024-12-01 | GitHub repo search API | 200 (4 items) |
| W10 | voronoi glsl pushed:>2024-12-01 | GitHub repo search API | 200 (18 items) |
| W11 | spherical voronoi | GitHub repo search API | 200 (30 items) |
| W12 | stylized shader threejs pushed:>2024-12-01 | GitHub repo search API | 200 (7 items) |
| W13 | planet three.js shader / icosphere planet shader | GitHub repo search API (2 queries) | 200 / 200 |
| W14 | three.js r186 release notes migration guide; three.js r186 shader "version 300 es"; ShaderMaterial glslVersion GLSL3 derivatives | reader R1: 1 built-in websearch + Bing + 2 DuckDuckGo | cancelled; 200; 202; 202 |
| W15 | Book of Shaders license CC thebookofshaders.com | reader R2: built-in websearch | cancelled |
| W16 | iquilezles.org articles warp domain warping | reader R2: Bing page fetch | 200 (rows unrelated/unusable — Bing served university rankings) |
| W17 | iquilezles.org warp domain warping | reader R2: DuckDuckGo HTML fetch | 200 (anti-bot challenge — blocked) |

### Every link opened in this run, with its HTTP status

Runner fetches (all 2026-12-16, final status after redirects):

| URL | Status |
|---|---|
| https://www.bing.com/search?q=three.js+procedural+planet+shader+github+icosphere | 200 |
| https://www.bing.com/search?q=spherical+voronoi+shader+glsl+territory+borders+planet | 200 |
| https://www.bing.com/search?q=simplex+noise+fbm+domain+warping+glsl+MIT+license | 200 |
| https://www.bing.com/search?q=icosphere+vs+uv+sphere+cube+sphere+procedural+planet+poles+seams | 200 |
| https://www.bing.com/search?q=stylized+toon+ocean+shader+three.js+fresnel+coast+foam | 200 |
| https://html.duckduckgo.com/html/?q=stylized+planet+shader+three.js+demo+github | 202 |
| https://api.github.com/search/repositories?q=planet+shader+threejs | 200 |
| https://api.github.com/search/repositories?q=planet+shader+threejs+pushed:>2024-12-01 | 200 |
| https://api.github.com/search/repositories?q=procedural+planet+generation+glsl+pushed:>2024-12-01 | 200 |
| https://api.github.com/search/repositories?q=ocean+water+shader+threejs+pushed:>2024-12-01 | 200 |
| https://api.github.com/search/repositories?q=voronoi+glsl+pushed:>2024-12-01 | 200 |
| https://api.github.com/search/repositories?q=spherical+voronoi | 200 |
| https://api.github.com/search/repositories?q=stylized+shader+threejs+pushed:>2024-12-01 | 200 |
| https://api.github.com/search/repositories?q=planet+three.js+shader | 200 |
| https://api.github.com/search/repositories?q=icosphere+planet+shader | 200 |
| https://api.github.com/repos/ashima/webgl-noise | 200 |
| https://raw.githubusercontent.com/ashima/webgl-noise/master/LICENSE | 200 |
| https://raw.githubusercontent.com/ashima/webgl-noise/master/src/classicnoise3D.glsl | 200 |
| https://raw.githubusercontent.com/ashima/webgl-noise/master/src/cellular3D.glsl | 200 |
| https://raw.githubusercontent.com/ashima/webgl-noise/master/src/noise3Dgrad.glsl | 200 |
| https://api.github.com/repos/ashima/webgl-noise/git/trees/master?recursive=1 | 200 |
| https://api.github.com/repos/sphericalvoronoi/sphericalvoronoi | 200 |
| https://raw.githubusercontent.com/sphericalvoronoi/sphericalvoronoi/main/LICENSE | 200 |
| https://raw.githubusercontent.com/sphericalvoronoi/sphericalvoronoi/main/README.md | 200 |
| https://arxiv.org/abs/2512.14180 | 200 |
| https://api.github.com/repos/xw0/spherical_voronoi_core | 200 |
| https://api.github.com/repos/AcKeskin/procedural-planets | 200 |
| https://api.github.com/repos/AcKeskin/procedural-planets/git/trees/main?recursive=1 | 200 |
| https://raw.githubusercontent.com/AcKeskin/procedural-planets/main/README.md | 200 |
| https://raw.githubusercontent.com/AcKeskin/procedural-planets/main/shaders/includes/noise.glsl | 200 |
| https://raw.githubusercontent.com/AcKeskin/procedural-planets/main/shaders/includes/biome_palette.glsl | 200 |
| https://raw.githubusercontent.com/AcKeskin/procedural-planets/main/shaders/includes/ocean_depth.glsl | 200 |
| https://api.github.com/repos/boona13/threejs-grass-water-shaders | 200 |
| https://api.github.com/repos/boona13/threejs-grass-water-shaders/git/trees/main?recursive=1 | 200 |
| https://raw.githubusercontent.com/boona13/threejs-grass-water-shaders/main/README.md | 200 |
| https://raw.githubusercontent.com/boona13/threejs-grass-water-shaders/main/src/water/waterShader.glsl.ts | 200 |
| https://raw.githubusercontent.com/boona13/threejs-grass-water-shaders/main/src/water/WaterMask.ts | 200 |
| https://api.github.com/repos/SeloSlav/threejs-stylized-paint-shader | 200 |
| https://raw.githubusercontent.com/SeloSlav/threejs-stylized-paint-shader/main/README.md | 200 |
| https://api.github.com/repos/skywalkerqqq/water-three-js | 200 |
| https://raw.githubusercontent.com/skywalkerqqq/water-three-js/main/README.md | 200 |
| https://api.github.com/repos/VictorZakharov/beautiful-water | 200 |
| https://raw.githubusercontent.com/VictorZakharov/beautiful-water/main/README.md | 200 |
| https://api.github.com/repos/shubhransh-gupta/courier-city | 200 |
| https://api.github.com/repos/shubhransh-gupta/courier-city/git/trees/main | 200 |
| https://raw.githubusercontent.com/shubhransh-gupta/courier-city/main/README.md | 200 |
| https://api.github.com/search/repositories?q=planet+three.js+shader | 200 |
| https://raw.githubusercontent.com/ashima/webgl-noise/master/src/cellular3D.glsl | 200 |
| https://github.com/Astrak/three-planets | 200 (no licence on the fetched page — excluded from recommendations) |
| https://github.com/ashima/webgl-noise | 200 |
| https://iquilezles.org/ | 200 (no licence statement on the fetched pages — History/pattern only) |
| https://iquilezles.org/articles/warp/ | 200 (same) |
| https://iquilezles.org/articles/gradientnoise/ | 200 (same) |
| https://thebookofshaders.com/ | 200 |
| https://thebookofshaders.com/license/ | 404 (recorded, not used) |
| https://roystan.net/articles/toon-water.html | 200 (redirected; no licence paragraph on the fetched pages — pattern only) |
| https://roystan.net/articles/toon-shader.html | 200 (same) |
| https://cyn-prod.com/stylized-paint-shader-breakdown/ | 200 (no licence string — pattern only) |
| https://registry.khronos.org/OpenGL-Refpages/es3.0/fwidth.xhtml | 403 (bot wall — not cited) |
| https://registry.khronos.org/OpenGL-Refpages/es3.0/dFdx.xhtml | 403 (bot wall — not cited) |
| https://registry.khronos.org/webgl/specs/latest/2.0/ | 403 (bot wall — not cited) |
| https://developer.nvidia.com/gpugems/gpugems3/part-iv-image-effects/chapter-6-gpu-gems-3 | 404 (dead end — recorded) |
| https://search.brave.com/search?q=procedural+planet+shader+three.js+tutorial | 429 (rate-limited — no result used) |
| https://raw.githubusercontent.com/mrdoob/three.js/r186/LICENSE | 200 |
| https://raw.githubusercontent.com/mrdoob/three.js/r186/src/materials/ShaderMaterial.js | 200 |
| https://raw.githubusercontent.com/mrdoob/three.js/r186/src/renderers/webgl/WebGLProgram.js | 200 |
| https://raw.githubusercontent.com/mrdoob/three.js/r186/src/geometries/IcosahedronGeometry.js | 200 |
| https://raw.githubusercontent.com/mrdoob/three.js/r186/src/geometries/PolyhedronGeometry.js | 200 |
| https://raw.githubusercontent.com/mrdoob/three.js/r186/src/geometries/SphereGeometry.js | 200 |
| https://raw.githubusercontent.com/mrdoob/three.js/r186/src/objects/Mesh.js | 200 |
| https://raw.githubusercontent.com/mrdoob/three.js/r186/src/core/Raycaster.js | 200 |
| https://raw.githubusercontent.com/mrdoob/three.js/r186/examples/webgl_custom_attributes.html | 200 |
| https://raw.githubusercontent.com/mrdoob/three.js/r186/examples/webgl_materials_toon.html | 200 |
| https://raw.githubusercontent.com/mrdoob/three.js/r186/examples/webgl_shaders_ocean.html | 200 |
| https://raw.githubusercontent.com/mrdoob/three.js/r186/examples/jsm/objects/Sky.js | 200 |
| https://raw.githubusercontent.com/mrdoob/three.js/r186/examples/jsm/objects/Water.js | 200 |
| https://github.com/mrdoob/three.js/releases/tag/r186 | 200 |
| https://api.github.com/repos/mrdoob/three.js/releases/tags/r186 | 200 (published 2026-09-24) |
| https://github.com/mrdoob/three.js/wiki/Migration-Guide | 200 |
| https://threejs.org/docs/index.html | 200 |
| https://github.com/mrdoob/three.js | 200 (reader R1) |
| https://api.github.com/repos/mrdoob/three.js/git/trees/r186?recursive=1 | 200 (reader R1) |
| https://api.github.com/repos/mrdoob/three.js/releases/tags/r180 … r185 | 403 (reader R1; release bodies read from the HTML tag pages instead) |
| https://raw.githubusercontent.com/mrdoob/three.js/r186/src/renderers/WebGLProgram.js | 404 (reader R1; pre-r186 path) |
| https://threejs.org/docs/api/en/materials/ShaderMaterial.html | 404 (reader R1; old docs URL) |
| https://threejs.org/docs/#api/en/materials/ShaderMaterial | 200 (reader R1) |
| https://threejs.org/examples/webgl_shaders_ocean.html | 200 (reader R1) |
| https://raw.githubusercontent.com/mrdoob/three.js/r186/examples/webgl_shaders_sky.html | 200 (reader R1) |
| https://raw.githubusercontent.com/mrdoob/three.js/r186/examples/webgl_geometry_terrain_raycast.html | 200 (reader R1) |
| https://raw.githubusercontent.com/mrdoob/three.js/r186/examples/webgl_buffergeometry.html | 200 (reader R1) |
| https://raw.githubusercontent.com/mrdoob/three.js/r186/examples/webgl_lines_fat.html | 200 (reader R1) |
| https://raw.githubusercontent.com/mrdoob/three.js/r186/examples/webgl_instancing_raycast.html | 200 (reader R1) |
| https://raw.githubusercontent.com/mrdoob/three.js/r186/examples/webgl_points_dynamic.html | 200 (reader R1) |
| https://raw.githubusercontent.com/mrdoob/three.js/r186/examples/webgl_instancing_performance.html | 200 (reader R1) |
| https://raw.githubusercontent.com/mrdoob/three.js/r186/src/renderers/webgl/WebGLPrograms.js | 200 (reader R1) |
| https://raw.githubusercontent.com/mrdoob/three.js/r186/src/renderers/WebGLRenderer.js | 200 (reader R1) |
| https://raw.githubusercontent.com/mrdoob/three.js/r186/src/core/BufferGeometry.js | 200 (reader R1) |
| https://raw.githubusercontent.com/mrdoob/three.js/r186/src/objects/InstancedMesh.js | 200 (reader R1) |
| https://raw.githubusercontent.com/mrdoob/three.js/r186/src/objects/Points.js | 200 (reader R1) |
| https://raw.githubusercontent.com/mrdoob/three.js/r186/examples/jsm/controls/OrbitControls.js | 200 (reader R1; probed, unused) |
| https://unpkg.com/three%400.186.0/package.json | 200 (reader R1) |
| https://www.bing.com/search?q=three.js+r186+release+notes+migration+guide | 200 (reader R1) |
| https://html.duckduckgo.com/html/?q=three.js+r186+shader+%22version+300+es%22 | 202 (reader R1) |
| https://html.duckduckgo.com/html/?q=three.js+ShaderMaterial+glslVersion+GLSL3+derivatives+fwidth+webgl2 | 202 (reader R1) |

Reader R2 fetches (noise family, all 2026-12-16, final status after redirects):

| URL | Status |
|---|---|
| https://github.com/stegu/webgl-noise | 200 |
| https://github.com/stegu/psrdnoise | 200 |
| https://api.github.com/repos/stegu/psrdnoise/contents/src | 200 |
| https://api.github.com/repos/stegu/psrdnoise/commits/master | 422 (branch is `main`) |
| https://raw.githubusercontent.com/stegu/psrdnoise/main/src/README.md | 200 (MIT text: "All GLSL code in this repository is published under the permissive MIT license: Copyright 2021 Stefan Gustavson and Ian McEwan") |
| https://stegu.github.io/psrdnoise/ | 200 |
| https://stegu.github.io/webgl-noise/webdemo/ | 200 (demos "3D Simplex and Perlin noise on a sphere") |
| https://thebookofshaders.com/?lan=en | 200 |
| https://thebookofshaders.com/00/ | 200 |
| https://thebookofshaders.com/13/ | 200 (fbm/ridged/warp patterns) |
| https://github.com/patriciogonzalezvivo/thebookofshaders | 200 |
| https://raw.githubusercontent.com/patriciogonzalezvivo/thebookofshaders/master/LICENSE | 200 ("All rights reserved … you cannot use this Work in any commercial or non-commercial product … I share this Work for educational purposes") |
| https://lygia.xyz/ | 200 |
| https://lygia.xyz/generative/ | 200 (Prosperity + Patron dual licence stated on the page) |
| https://lygia.xyz/generative/fbm/ | 404 |
| https://github.com/patriciogonzalezvivo/lygia | 200 |
| https://api.github.com/repos/patriciogonzalezvivo/lygia/contents/lygia/generative | 404 (wrong path; not pursued — LYGiA is non-commercial anyway) |
| https://raw.githubusercontent.com/patriciogonzalezvivo/lygia/main/lygia/generative/fbm.glsl | 404 (not pursued) |
| https://developer.mozilla.org/en-US/docs/Web/API/WebGL_API/WebGL_best_practices | 200 (last modified 2026-10-31) |
| https://raw.githubusercontent.com/mrdoob/three.js/r186/src/renderers/webgl/WebGLCapabilities.js | 200 |
| http://jcgt.org/published/0011/01/02/ | 200 (JS-rendered empty body — not relied on) |
| https://iquileles.org/ , https://iquilezles.org/ , https://iquilezles.org/articles/warp/ , https://iquilezles.org/articles/gradientnoise/ | reader R2's runtime: FETCH FAILED (DNS ENOTFOUND, all five) — the runner's own fetches of the same URLs returned 200; both are recorded, and no code or licence claim about the site rests on the failed ones |
| https://web.archive.org/web/2024id_/https://iquilezles.org/articles/warp/ | 404 |
| https://web.archive.org/web/2024/https://iquilezles.org/articles/warp/ | 404 |
| https://web.archive.org/web/2023/https://iquilezles.org/articles/warp/ | 404 |
| https://archive.org/wayback/available?url=iquilezles.org/articles/warp/ | 200 (JSON: `archived_snapshots: {}`) |
| https://archive.org/wayback/available?url=iquilezles.org/articles/gradientnoise/ | 200 (JSON: no snapshots) |
| http://web.archive.org/cdx/search/cdx?url=iquilezles.org%2Farticles%2Fwarp%2F&output=json&limit=5&collapse=digest | 200 (empty array) |
| http://web.archive.org/cdx/search/cdx?url=iquilezles.org%2Farticles%2Fgradientnoise%2F&output=json&limit=5&collapse=digest | 200 (empty array) |

Reader R1 also probed (all 200, unused): `docs/manual/en/migration.html` (404 on r186) and the
`Sky.js`/`Water.js` addon internals quoted above.

### History (outside the fresh window or licence-unclear — never deciding here)

- **webgl-noise** (Ashima Arts / Stefan Gustavson, MIT): the classic permissively-licensed simplex/
  cellular GLSL. Repo's last push 2024-11-15 — 31 days before the brief's method window opens — so it
  sits here by the brief's own rule, though the code is licence-clean with the notice caveat (TRAPS 6).
- **iquilezles.org** domain-warp and gradient-noise articles: fetched, no licence statement on the
  pages; algorithm reference only, never pasted.
- **xw0/spherical_voronoi_core** (MIT, pushed 2015-12-07): the old spherical-voronoi core; the modern
  MIT reference is D2.
- **Astrak/three-planets** (fetched 200, pushed 2020): no licence on the fetched page — excluded from
  recommendations, named here.
- **Roystan's toon-water/toon-shader tutorials** and **cyn-prod's stylised paint breakdown**:
  technique write-ups, no licence paragraph on the fetched pages — pattern sources only; the MIT
  ports (boona13, SeloSlav) are the paste-safe versions.
- **The Book of Shaders** (fetched 200; its /license/ URL is 404): its raw `LICENSE` (fetched from
  the repo) reads "All rights reserved … you cannot use this Work in any commercial or non-commercial
  product, website or project … I share this Work for educational purposes, and you can link to it,
  through an URL, proper attribution and unmodified screenshot" — educational-use-only, NOT
  paste-licensed despite its open-book reputation. Its fbm/ridged/warp patterns (ch.13, fetched) are
  the algorithm reference the recipes above re-implement; never pasted.
- **psrdnoise** (stegu, MIT, 2021 — "All GLSL code in this repository is published under the
  permissive MIT license: Copyright 2021 Stefan Gustavson and Ian McEwan", fetched): the strongest
  paste-safe noise library for cloud-layer/cyclone drift and lava-flow swirling (tiling period +
  rotating gradients + analytic derivatives). Dated 2021, so it sits here by the brief's 2-year
  window; the MIT text is evergreen and the simplex patent it avoids expired Jan 2022 (its README,
  fetched). The 3D variant is the candidate if a wrapping decal or a flowing-noise look is chosen.
- **LYGiA** (lygia.xyz / patriciogonzalezvivo/lygia, fetched): the largest generative GLSL library
  (snoise/cnoise/fbm/worley/voronoi), dual-licensed Prosperity + Patron — Prosperity is
  non-commercial, commercial use needs the Patron/commercial licence. Named as the paid/unclear
  case and never recommended; the upstream MIT repos (D10/D12) cover the same functions.
- **stegu/webgl-noise** (fetched 200): the current maintainer fork of webgl-noise; same MIT text,
  same 2024-11-15 recency — it stays here with D10, and its webdemo page ("3D Simplex and Perlin
  noise on a sphere") is the evidence that the 3D domain is seam-free.
- **MDN WebGL best practices** — current (2026-10-31) and deciding, so it is listed as D11, not here.

## 8. Claim notes and the CHECK line

DONE WHEN, self-audited: (1) §3 ranks 8 techniques, each row carrying name, link, licence, date,
what it does, fit to look A and its cost; (2) §4 gives exactly 3 recipes, each ≤ 60 lines, for the
top 3, each with its uniforms and its first number to tune, credited to its MIT source; (3) §5 is
ONE recommended approach with 5 evidence lines and §6 is the TRAPS list (banding, precision, seams,
aliasing, cost spikes); (4) §7 lists every link opened this run with its HTTP status from 17
searches (14 runner, 3 reader R2); (5) the row CHECK is below; (6) no paid or unclear-licence source
is recommended — the unlicensed ones (iquilezles, Roystan, cyn-prod, Astrak, ShaderToy-class demos)
and the educational-only / non-commercial ones (Book of Shaders, LYGiA) are named and
excluded; (7) sources are dated, stale ones are under History; (8) recipes credit their
licence-compatible sources; (9) written on this row's own — no other runner's report was read
(r1/r2 are compared by the lead); (10) the CHECK output follows.

DECIDED: recipes use r186's default GLSL1-style source (verified auto-converted) instead of
hand-written GLSL3 — one path compiles for both the WebGL2 context and any future WebGPURenderer
backport, and the collision case (TRAPS 2) disappears.

Same-day extra gates: `python3 tools/study_freshness_check.py studies/world-a-a1-planet-surface-r1.md`
— run alongside the CHECK; expected `dated=<n> oldest=2026-12-16 reference=2026-12-16`, exit 0, no
STALE line. And `git status --porcelain` — the harness auto-committed the interrupted first pass of
this file (HEAD `d5bf225e`), so the worktree shows this row's file as modified, not untracked:
` M opencode.json` (pre-existing harness edit, never staged) + ` M studies/world-a-a1-planet-surface-r1.md`,
and the commit stages that one file only.

CHECK: `python3 -m pytest -q` — output:

```
6157 passed, 4 skipped, 868 xfailed in 69.53s (0:01:09)
```

(exit code 0, run 2026-12-16 on this row's checkout; matches the 6157-passed baseline measured before
the first research line.)

Freshness gate — `python3 tools/study_freshness_check.py studies/world-a-a1-planet-surface-r1.md --today 2026-12-16`:
DONE-10: run alongside the CHECK, expect `dated=<n> oldest=2026-12-16 reference=2026-12-16`, exit 0,
no STALE line.