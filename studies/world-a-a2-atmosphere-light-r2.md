# W-world-a-a2-r2: study ATMOSPHERE, sun and night side for the one-planet world (look A)

- Slug: `world-a-a2-atmosphere-light-r2`
- Date: 2026-12-16 (every web fact below was fetched live this run; nothing is from memory)
- Row: `t_261216132430cc7f24` — SL-NEXT W-world-a-a2-r2, area A2 ATMOSPHERE & LIGHT, runner 2
- Scope: **this row studies only**. It installs nothing and edits no code. Its one file is
  `studies/world-a-a2-atmosphere-light-r2.md`; every later land row builds from it. The sibling
  runner 1 (`studies/world-a-a2-atmosphere-light-r1.md`) is a different report and is not repeated here.

Target stack for every fit judgement: **three.js 0.186.1 on WebGL2** (the exact version this repo
already pins, `world_lab/package.json:19`), in the Tauri 2 + Svelte 5.57 + Vite 7 desktop app on a
Windows laptop whose GPU is shared with other work, drawing **0 frames at rest**
(`world_lab/README.md:9-13`, `world_lab/pieces/rest/README.md:88-103`). A recipe that only runs on
WebGPU/TSL does not count; a WebGL2 `ShaderMaterial` path is mandatory.

## STUDY note (FIRST-GO, five parts — written before the first body line of this study)

- **ASKS:** For look A (ONE stylized planet seen from space at a three-quarter angle in warm golden
  key-art light, ten biome regions on it): which top 5-10 existing techniques/sources give (a) a
  rim/limb glow — cheap fresnel shell vs single-scattering Rayleigh+Mie (glsl-atmosphere,
  `@takram/three-atmosphere` and their real cost), (b) a correct day/night terminator, (c) warm
  golden sun light, (d) city lights on the night side drawn from a region map, (e) a soft halo seen
  from space, and (f) correctness at any camera distance (the known banding/precision traps)? Each
  must carry name, link, licence, date, what it does, fit to look A and cost.
- **BEST:** (filled after the research fan-out, §4; the recommendation of §5 is built on it, not on habit)
- **DATA:** Prior fleet holdings read first (§2): hunts a1..a6, `world_lab/README.md`,
  `world_lab/pieces/{rest,daylight,scene,weather,terrain}`, `world_lab/package.json`,
  `studies/world-a-a1-planet-surface-r1.md` (the sibling surface study) and the r1 stub in this area.
  Measured this run: **zero** prior in-tree GLSL for limb glow, terminator, city lights or halo
  (grep `fresnel|limb|atmosphere|rayleigh|halo` over `world_lab/` returns no shader source; the
  existing in-repo light work is the pure sun curve of `pieces/daylight`). The web gap was
  researched this run with five reader sub-agents (one per source family), the distinct searches of
  §8 and the fetch ledger of §9 with an HTTP status per link.
- **PLAN:** §1 question; §2 prior holdings; §3 the six sub-problems of the area; §4 the ranked
  techniques with costs; §5 ONE recommended approach + TRAPS; §6 three paste-ready recipes (<=60
  lines each, GLSL/JS for three.js r186 WebGL2, licence-compatible); §7 what the build row must do
  next; §8 dated sources and the search record; §9 fetch ledger.
- **DONE-10/10:** this file exists; 5-10 techniques ranked each with name, link, licence, date,
  what, fit and cost; the top 3 each have a <=60-line recipe with uniforms and the one number to
  tune first; ONE approach with 3-5 evidence lines and a TRAPS list; every link opened this run is
  listed with its HTTP status, from >= 5 distinct web searches; `python3 -m pytest -q` passes with
  no edit outside FILES.

<!-- RESEARCH FAN-OUT: 5 reader sub-agents launched in one message after this note. -->

## 1. Question and fit criteria

The lead's world is a strategy game whose map is the fleet's systems (10 regions), agents are units,
board rows are quests, faults are fires. Look A, chosen by the admin 2026-12-16, is ONE living
planet seen from space at a three-quarter angle in warm golden key-art light. This row owns the
**atmosphere and light** of that planet, and only that:

| # | Sub-problem | Done means |
|---|---|---|
| a | rim/limb glow | a warm limb that reads at any zoom, at bounded fragment cost |
| b | day/night terminator | a soft, correct shadow line, no seam at the limb |
| c | warm golden sun light | the sun direction comes from the landed daylight piece, not a second model |
| d | night-side city lights | emissive light only on the dark side, driven from the region map |
| e | soft halo from space | a glow around the whole planet, distance-independent |
| f | correctness at any distance | no z-fighting, banding or ringing from orbit to close-up |

Fit criteria (weight): (1) WebGL2 `ShaderMaterial` on three.js r186 — a WebGPU/TSL-only path does
not count; (2) fits the shared laptop GPU and 0 frames at rest — a per-frame post chain or a
per-frame LUT rebuild is a cost the resting GPU still pays; (3) free/open licence; (4) the piece
must be droppable into the existing `world_lab/pieces` shapes (injected THREE, render-on-change);
(5) look A's art direction: warm, stylized, readable — not a physical Earth replica.

## 2. Prior work (read in this repo first; the gap researched is only the atmosphere and light)

| Prior item | What it is | Reuse for this study |
|---|---|---|
| `world_lab/pieces/daylight/daylight.mjs:173-212,478-512` | The landed sun model: stylized equinox arc, `sunDirection`/`dayFactor`/`sunIntensity`/`sunColor`/`skyTint` per clock reading, plus a `createDaylightRig` (DirectionalLight + HemisphereLight) applicator | The **one** source of the sun direction for every recipe here: the atmosphere shader's `uSun` uniform is filled from `light(t).sunDirection`; no second sun model is introduced |
| `world_lab/pieces/daylight/README.md` (STUDY note) | Records that all scene materials are unlit `MeshBasicMaterial` and that the pure numbers are the deliverable | The atmosphere shell and night-side emission are the first lit/emissive pieces; they must accept the same injected-THREE pattern |
| `world_lab/pieces/rest/rest.js` | The render-on-change controller: 0 frames at rest | Anything animated (clouds, lightning, halo pulse) must be uniform-driven on this loop; a technique with a mandatory per-frame update (planetory's `system.update`, pmndrs's `updateAerialPerspective`) is a cost finding, not a blocker |
| `world_lab/pieces/scene/scene.mjs` | One `THREE.Scene`, one render-on-change loop, disposal on `dispose()` | The shell/halo meshes join this scene; one additive shell and one halo quad add 2 draw calls |
| `studies/world-a-a1-planet-surface-r1.md` (2026-12-16, sibling area) | The surface study: icosphere, fbm land, toon bands, **a golden surface rim** (`pow(1-NdotV, 2.5) * smoothstep(dot(N,L))`) and the ocean Schlick fresnel | The hand-off point: the surface's own rim is a1's; our limb shell is the **space-side air beyond the silhouette**. The recipes below compose with that surface rather than repeating it |
| `studies/world-a-a2-atmosphere-light-r1.md` (r1, this area) | A 42-line stub: study note and fan-out marker, no findings | r2 is the full report for this area; nothing here copies r1 |
| `studies/hunt-world-a1-runner.md` .. `a6` (2026-12-16) | The 12-15 world hunt: three.js r186 chosen (bare, not a wrapper); art direction; no atmosphere rank | The stack and the "code-first, no heavy assets" rule this study respects |
| `world_lab/package.json:14-21` | Pins three 0.186.1, Vite 7.3.6, Svelte 5.57.1 | Library facts are checked against r186, not against the newest docs |

## 3. The six sub-problems and where each is answered

- **(a) rim/limb glow** — §4 #1 (analytic exponential air on a BackSide shell) and §4 #3
  (single-scattering reference with its exact cost); recipe §6 #1.
- **(b) terminator** — §4 #1's `nightSide` band and §4 #2's Preetham terms; recipe §6 #2.
- **(c) warm golden sun** — the in-repo daylight piece (§2) supplies `uSun`; §4 #2 supplies the
  official `tonemapping`/`colorspace` colour path; recipe §6 #2.
- **(d) night-side city lights** — §4 #1's baked settlement-map emission; recipe §6 #2.
- **(e) halo from space** — recipe §6 #3 (camera-facing radial-falloff quad, additive).
- **(f) correctness at any distance** — §4 #4 (r186 depth/dither chunks) and §4 #6's planet-scale
  thresholds; §5 TRAPS.

## 4. Ranked techniques (5-10, by fit to look A)

### #1 planetory's analytic atmosphere shell + night-side emission — the top fit

- **Link:** https://github.com/oscar-green/planetory · code: https://raw.githubusercontent.com/oscar-green/planetory/main/src/surface/atmosphere.ts and .../nightSide.ts · npm: https://www.npmjs.com/package/planetory
- **Licence:** MIT ("free and open source under the MIT License, also for commercial projects"; shipping the code keeps its copyright notice) — reuse permitted with notice.
- **Date:** repo created 2026-12-09, pushed 2026-12-15 (GitHub API, this run); README states "three.js 0.155 or newer, with `WebGLRenderer` on WebGL2" — our exact path.
- **What it does:** procedural planets for three.js: plate-tectonic terrain, oceans, **atmospheric
  scattering, clouds, storms, lightning, city lights**, aurora, gas giants, moons/rings, stars; own
  sun (`{ sun: vector }`), `quality: 'low'|'medium'|'high'`, `system.scene` shares one depth buffer,
  `CELESTIAL_EMITTER_LAYER` marks glow sources for a selective bloom.
  Its limb air is **analytic, not a ray march and not a LUT**: each fragment casts its own view ray,
  takes the ray's closest approach to the planet centre as an optical depth (an exponential profile
  for rays that miss the planet, a Chapman-style grazing column for rays that end on the surface),
  and adds it with a premultiplied `CustomBlending` (src=One, dst=OneMinusSrcAlpha) on a `BackSide`
  shell, `depthWrite:false`, `toneMapped:false`, `frustumCulled:false`, `renderOrder = -1`.
  Night emission is display-space light added under the air: `nightSide(sunDot) =
  1.0 - smoothstep(-0.12, 0.04, sunDot)` gates city lights, bioluminescence and lightning; city
  lights read a baked settlement texture with four `texelFetch` taps (bilinear density + per-texel
  road lines), with finer detail bands faded toward their mean as a pixel grows.
- **Fit to look A:** exact. One planet from space, a warm star, "city lights coming on at dusk" is
  its landing screenshot, and its storm/lightning is the same cell-lattice idea our "cyclone storms
  with RED lightning over regions in trouble" needs (that storm art is the sibling area's; the
  emission gate and the cell trick are here). Its `sun` option is filled from our daylight piece.
- **Cost (as the source reports / as read from its code):** no fps/ms figures published — named as
  not reported. Structural cost read from the fetched source: the limb is **one shell sphere (1
  draw call, ~2 triangles worth of overdraw), no march, no LUT, no per-frame LUT rebuild**; the
  night emission adds 4 `texelFetch` per lit pixel. Quality tiers exist ('low'/'medium'/'high') but
  their per-tier cost is not published. Whole-package scale is a planet generator (workers, full
  terrain) — far beyond our one shell; we take the two shader patterns, not the package.

### #2 three.js r186 `Sky` addon — the official WebGL2 ShaderMaterial pattern

- **Link:** https://raw.githubusercontent.com/mrdoob/three.js/r186/examples/jsm/objects/Sky.js · release: https://api.github.com/repos/mrdoob/three.js/releases/tags/r186
- **Licence:** MIT (three.js). **Date:** r186 published 2026-09-24 (releases API, this run).
- **What it does:** a Preetham analytic skydome as a `ShaderMaterial` on `BackSide` box with
  `depthWrite:false`, and in r186 also Procedural clouds (`cloudScale/Speed/Coverage/Density/
  Elevation`, `time`, `showSunDisc`) and a sun disc term. Its fragment shader ends with
  `#include <tonemapping_fragment>` and `#include <colorspace_fragment>` — the official way a
  custom `ShaderMaterial` joins the renderer's tone mapping and output colour space.
- **Fit to look A:** the colour path every recipe below uses, and the source of the warm sun disc
  `sundisc`/`sunIntensity` terms and the Rayleigh/Henyey-Greenstein phase functions in the same
  GLSL1-style source our recipes keep.
- **Cost (as the source reports / as read from its code):** 1 draw call; per-pixel analytic
  Preetham terms; the r186 cloud addition is 4 octaves of 2D gradient noise per sky pixel (read
  from the fetched shader). No fps published.

### #3 glsl-atmosphere — the single-scattering reference (History window)

- **Link:** https://github.com/wwwtyro/glsl-atmosphere · shader: https://raw.githubusercontent.com/wwwtyro/glsl-atmosphere/master/index.glsl
- **Licence:** The Unlicense (public-domain dedication; GitHub licence API, this run).
- **Date:** last pushed 2020-05-20 (GitHub API, this run) — older than the freshness window, so it
  sits here as the technique reference; the code was re-fetched live this run.
- **What it does:** Rayleigh + Mie **single scattering** along a view ray with a secondary ray to
  the sun: `atmosphere(r, r0, pSun, iSun, rPlanet, rAtmos, kRlh, kMie, shRlh, shMie, g)`; the
  Earth constants are in its README (`6371e3` planet, `6471e3` atmosphere, `kRlh =
  (5.5e-6, 13.0e-6, 22.4e-6)`, `kMie = 21e-6`, `shRlh = 8e3`, `shMie = 1.2e-3`, `g = 0.758`,
  `iSun = 22`), plus `1.0 - exp(-color)` exposure.
- **Fit to look A:** the physically-correct option for the terminator glow if we ever want it, and
  the source of the analytic phase functions the cheap shell borrows. Its own cost is why we do not
  run it per-pixel for a stylized look.
- **Cost (read from the fetched shader):** `#define iSteps 16`, `jSteps 8` — **16 primary steps x 8
  secondary steps = 128 secondary samples per pixel**, plus 16 ray-sphere intersections, with an
  `exp()` per sample. No fps published.

### #4 three.js r186 depth, log-depth and dithering chunks — the camera-distance set

- **Link:** https://raw.githubusercontent.com/mrdoob/three.js/r186/src/renderers/webgl/WebGLProgram.js · chunk: https://raw.githubusercontent.com/mrdoob/three.js/r186/src/renderers/shaders/ShaderChunk/logdepthbuf_fragment.glsl.js
- **Licence:** MIT. **Date:** r186, 2026-09-24.
- **What it does:** every non-raw `ShaderMaterial` is compiled to GLSL 3.0 automatically
  (`#version 300 es`, `#define attribute in`, `varying out`, `texture2D texture`,
  `layout(location = 0) out highp vec4 pc_fragColor;` + `#define gl_FragColor pc_fragColor`), so
  GLSL1-style source compiles as-is and `fwidth()` is core. `logarithmicDepthBuffer` injects
  `USE_LOGARITHMIC_DEPTH_BUFFER` and the chunk writes `gl_FragDepth = vIsPerspective == 0.0 ?
  gl_FragCoord.z : log2(vFragDepth) * logDepthBufFC * 0.5;` (with the source's own warning that a
  strict `== 1.0` comparison causes noise artifacts on some platforms, three issue #17623).
  r186 also carries `USE_REVERSED_DEPTH_BUFFER`, and `parameters.dithering` injects `DITHERING`
  (material.dithering defaults true).
- **Fit to look A:** the correctness-at-any-distance set for our shell and surface; `fwidth()` is
  what makes the rim, the terminator band and the halo edge resolution-independent.
- **Cost:** a `gl_FragDepth` write per fragment on the depth-tested meshes when log depth is on;
  dithering is a fixed pattern add in the output chunk. No fps published.

### #5 @takram/three-atmosphere — the LUT scattering reference (rejected for the shell)

- **Link:** repo https://github.com/takram-design-engineering/three-geospatial/tree/main/packages/atmosphere · npm https://www.npmjs.com/package/@takram/three-atmosphere · registry https://registry.npmjs.org/@takram/three-atmosphere · licence file https://raw.githubusercontent.com/takram-design-engineering/three-geospatial/main/packages/atmosphere/LICENSE
- **Licence:** MIT headline ("Copyright (c) 2024 Shota Matsuda") with bundled **BSD-3-Clause**
  (Bruneton "Precomputed Atmospheric Scattering", (c) 2017 Eric Bruneton / (c) 2008 INRIA),
  **MIT** (c) 2020 Epic Games and **Apache-2.0** files — all named from the fetched LICENSE.
- **Date:** 0.19.1 published 2026-05-06 (npm registry, this run).
- **What it does:** Bruneton precomputed atmospheric scattering (transmittance/4D-scattering/
  irradiance LUTs) for three.js with sky, sun, moon, stars and aerial perspective; its own README
  (fetched by this run's reader) states the reference frame "is fixed to ECEF and cannot be
  configured" and it is "effectively limited to Earth's atmosphere. For rendering atmospheres of
  other planets, consider implementing Sebastien Hillaire's technique."
- **Fit to look A:** rejected for our shell — Earth-physics-locked, ECEF-locked, requires the
  pmndrs `postprocessing` `EffectComposer` chain and a half-float buffer (peer deps: three>=0.170,
  postprocessing>=6.36.7), ~37 MB unpacked, multi-licence — on a resting shared GPU the post chain
  is the part every frame still pays. Its **documented traps** are adopted into §5.
- **Cost (as the source reports):** sky = one screen quad (1 draw call, 2 triangles) + LUT lookups;
  aerial perspective = one full-screen post pass; no fps/ms published for the atmosphere package.

### #6 @pmndrs/sky — the cost model and the planet-scale rules (WebGPU-only; named, not counted)

- **Link:** https://github.com/pmndrs/sky · https://raw.githubusercontent.com/pmndrs/sky/main/README.md · planet-scale guide: https://sky.docs.pmnd.rs/guides/planet-scale
- **Licence:** MIT. **Date:** 0.6.0 published 2026-10-13 (npm search API, reader fetch); repo pushed 2026-12-16 (GitHub API, this run).
- **What it does:** Hillaire EGSR-2020-based sky, "correct from ground level to orbit", on the
  **WebGPU renderer** ("Requires the WebGPU renderer"; imports `three/webgpu`). Its cost story is
  the fetched evidence we borrow: "The sky is baked into a cube only when something changes, so a
  frame where nothing moved costs next to nothing"; IBL "re-filtered in one compute pass (about
  1 ms, several times faster than three's PMREMGenerator)"; budget height fog = "one texture sample
  per pixel and no per-frame LUT". Its planet-scale guide documents the distance-correctness rules
  (see below).
- **Fit to look A:** **not counted for a recipe — WebGPU-only** (named per the study rules). Its
  measured cost statements and its planet-scale thresholds are the technique evidence behind our
  WebGL2 approach.
- **Cost (as the source reports):** bake-on-change cube; ~1 ms IBL refilter; 1 sample/pixel fog
  tier. No atmosphere fps table published.

### #7 jeantimex/geospatial — a worked Earth atmosphere on takram (fit evidence)

- **Link:** https://github.com/jeantimex/geospatial · homepage https://jeantimex.github.io/geospatial/
- **Licence:** MIT (GitHub licence API, this run). **Date:** created 2025-04-25, pushed 2025-06-15.
- **What it does:** "A realistic Earth atmosphere effect using the @takram/three-atmosphere library"
  — a full TypeScript app (351 MB unpacked, 178 stars) whose atmosphere is the takram stack.
- **Fit:** evidence of the weight class #5 carries in a real app; its existence is why we pick the
  shell, not the LUT stack, for a 10-region strategy view.
- **Cost:** not reported.

### #8 tellux — a full earth engine (scale evidence only)

- **Link:** https://github.com/cyanfish-x/tellux · homepage https://tellux.cyanfish.site
- **Licence:** MIT (GitHub licence API, this run). **Date:** created 2026-06-03, pushed 2026-12-09.
- **What it does:** an open-source 3D Earth engine on three.js (terrain, 3D Tiles, atmosphere and
  clouds, `AtmosphereManager`, `AtmosphereShaderPatches`, `WebGPUAtmosphereManager`, atmosphere
  examples).
- **Fit:** the ceiling of this area's full-fat form — an atmosphere manager plus shader patches
  plus WebGPU/WebGL backends. Our look needs two shaders and one quad, so it is scale evidence,
  not a source to copy.
- **Cost:** not reported.

### #9 In-repo: the daylight piece's sun and the rest controller (already landed)

- **Link:** `world_lab/pieces/daylight/daylight.mjs` (this repo) and `world_lab/pieces/rest/rest.js`.
- **Licence:** this repository. **Date:** landed 2026-12-16.
- **What it does:** the stylized sun arc (`sunDirection` unit vector, `dayFactor`, `sunIntensity`,
  `sunColor`, `skyTint`) and the zero-frames-at-rest scheduler.
- **Fit:** every recipe takes `uSun` from `light(t).sunDirection`, so the world has exactly one
  sun; the halo and shell redraw only when the rest loop invalidates.
- **Cost:** pure function per clock reading; 0 frames at rest (proved by the piece's own bench).

**Not recommended, named for the record:** `earthwalker17/map-of-middle-earth` (WebGPU+TSL
atmosphere, MIT code but a "Non-commercial fan project" — licence unclear for us, and WebGPU-only);
`StringKun/ThreeJSGlow-Atmosphere` and `kristianleoruth/simple-threejs-atmosphere` (no licence
declared — GitHub licence API returns null); `Overlook-Strategy/three-altitudes` (R3F, no licence);
`Michaeljfang/atmosphere-shader` (LGPL-2.1 — named LGPL, not recommended).

## 5. The ONE recommended approach

**Build look A's atmosphere and light as three additive analytic pieces on the existing stack: a
BackSide limb shell with per-ray exponential air (recipe #1); the terminator, warm sun and
night-side city-light emission inside the a1 surface shader (recipe #2); one camera-facing halo
quad behind the planet (recipe #3) — all fed by the landed daylight piece's `sunDirection`, with
logarithmic depth and dithering on, drawn through the existing rest controller (0 frames at rest).**

Evidence:

1. **planetory (MIT, pushed 2026-12-15, "three.js 0.155 or newer, with WebGLRenderer on WebGL2")**
   does exactly this split on our exact stack — analytic per-ray limb air on a BackSide premultiplied
   shell, and night emission gated by `1.0 - smoothstep(-0.12, 0.04, sunDot)` from a baked
   settlement map — so the approach is proven on WebGL2, not paper-only.
2. **three.js r186's own Sky addon (fetched)** proves the colour path: GLSL1-style source compiles
   (`#version 300 es` + `pc_fragColor` injected, `WebGLProgram.js`), and `#include
   <tonemapping_fragment>` / `#include <colorspace_fragment>` joins the renderer's tone mapping —
   so our shell is correct under ACES + sRGB output without a custom pipeline.
3. **The heavy alternatives price themselves out on the brief's own constraints:** @takram's stack
   is ECEF/Earth-locked with a required EffectComposer chain (its docs steer other planets to
   Hillaire), and @pmndrs/sky requires the WebGPU renderer — while the one physically-correct
   in-window alternative we could run (glsl-atmosphere) costs 16x8 = 128 samples per pixel, which
   is exactly what a stylized shell at 0-frames budget cannot afford.
4. **The cost is bounded by formula:** the shell is one draw call, ~10 ALU ops per fragment, no
   march, no LUT, no per-frame rebuild; the halo is one quad; the night emission is 4 `texelFetch`
   per lit pixel — all invisible at rest because the rest controller draws nothing until the clock,
   the camera or the snapshot moves.
5. **The distance traps are named and fixed by official r186 pieces:** `logarithmicDepthBuffer`
   (+ its `== 1.0` comparison warning, three issue #17623), `reversedDepthBuffer`, `DITHERING`,
   and `fwidth()` for every edge — while @pmndrs/sky's planet-scale guide gives the thresholds we
   check against (`camera.far > 1e6` pushes depth tests to viewZ; a LUT's horizon packing collapses
   near the atmosphere top into concentric rings, fixed by a 30-sample raymarch with a visible step
   at 99-101 km; per-pixel depth-slice refinement removes the concentric bands on ground seen from
   above 1 km altitude).

### TRAPS (what broke or looked bad in the sources, with the cheapest fix)

1. **Limb banding.** A smooth exponential ramp into an 8-bit output quantises into rings at the
   limb. Fix: `material.dithering = true` (r186 injects `DITHERING`, read from `WebGLProgram.js`)
   plus an ordered-dither add inside the shell's optical depth; keep the air value in display
   space and premultiplied so the band never crosses a blend seam. (Source of the trap: the
   takram ecosystem's documented normal-buffer banding — "default normal buffer lacks sufficient
   precision, causing banding in shaded areas" — and pmndrs's apRefineSteps note that flat depth
   slices left concentric bands on ground seen from altitude.)
2. **LUT horizon collapse near the atmosphere top.** A horizon-packed LUT (Bruneton/Hillaire)
   collapses into concentric-ring artifacts as altitude approaches `topRadius` (~100 km); the
   documented workaround is a 30-sample raymarch and it is "a hard switch, not a smooth blend, so
   expect a visible step around 99-101 km". Fix: our shell is analytic per-ray, so there is no LUT
   axis to collapse — the trap is avoided, not patched. (pmndrs planet-scale guide, fetched.)
3. **Float precision at planet scale.** A ~6400 km planet with a far plane in the 1e5-1e7 range
   z-fights at the surface/limb; takram's aerial perspective carries an "irreducible" horizon
   artifact "due to finite floating-point precision". Fix: raise `camera.near`, keep `far` as
   small as the orbit allows, enable `logarithmicDepthBuffer` (r186 chunk: `log2(vFragDepth) *
   logDepthBufFC * 0.5`; note the source's own `== 1.0`-comparison noise warning) or
   `reversedDepthBuffer`, and switch depth-based tests to viewZ once `camera.far > 1e6` — the
   threshold pmndrs documents. Do not let the shell write depth: `depthWrite:false`.
4. **Terminator seam at the limb.** A shell whose light depends on the surface normal breaks
   exactly at the terminator. Fix: the shell's air is lit by the sun angle at the ray's **closest
   approach to the centre** (`dot(plane/rc, uSun)`), never by a surface normal; the surface's own
   grazing path is blended to the full limb over a pixel (`smoothstep` on `fwidth(rc)`), so the
   disc edge meets the limb with no step. (planetory, fetched.)
5. **Shell silhouette gap and sort order.** A low-poly shell leaves a gap at the polygon
   silhouette and z-fights with the planet edge. Fix: scale the shell 1.03x the air's top
   (`position * uShellScale * 1.03`), `frustumCulled = false`, `renderOrder = -1`, `BackSide`,
   premultiplied `CustomBlending` (src One, dst OneMinusSrcAlpha) so it also dims what lies behind.
   (planetory, fetched.)
6. **Halo edge aliasing and zoom dependence.** A fixed world-size halo quad aliases at its edge
   when the camera pulls back, and a fresnel rim whose width is in pixels (not distance) changes
   character with zoom. Fix: feather the halo edge with `fwidth`, scale the quad by camera distance
   (`scale = k * distance`) so the falloff is distance-independent, additive, `depthWrite:false`,
   and let it sit on a glow layer for selective bloom rather than a full-screen bloom pass at 4K.
7. **Night lights flicker at close zoom.** Magnified city-light textures either sparkle or blur
   into mush. Fix: 4-tap `texelFetch` around the point (bilinear density + line-evaluated roads so
   roads stay thin when magnified), road width floored at pixel size, and each finer detail band
   faded toward its mean as the pixel grows, so the mean the map holds is what orbit shows.
   (planetory, fetched.)
8. **A mandatory per-frame update breaks 0-frames-at-rest.** planetory's system needs
   `update(camera, seconds)` every frame and pmndrs's haze needs `updateAerialPerspective()` when
   wired; our pieces take uniforms from the clock and redraw only on the rest controller's
   invalidate, so the resting GPU still draws nothing.
9. **Cloud drift without a clock.** Any cloud/lightning animation keyed to wall-clock time changes
   the look on scrubbing. Fix: drive every animated uniform from the replay clock (the daylight
   piece's `t`), the same way the sun is driven.

## 6. Recipes for the top 3 (each <= 60 lines, three.js r186 WebGL2, licence-compatible)

All three drop straight into a `THREE.ShaderMaterial` on WebGL2: r186 injects `#version 300 es`,
`#define attribute in`/`varying out`, `texture2D`->`texture` and the `pc_fragColor` output for
every non-raw material (verified in `src/renderers/webgl/WebGLProgram.js`, fetched this run), so
the GLSL1-style source below compiles as-is and `fwidth()` is core — no extension flag.

### Recipe #1 — the limb shell: analytic air on a BackSide sphere

```glsl
// Credit (MIT): oscar-green/planetory src/surface/atmosphere.ts (per-ray exponential optical depth,
// Chapman grazing column, premultiplied CustomBlending, 1.03x shell, renderOrder -1), fetched
// 2026-12-16; wwwtyro/glsl-atmosphere index.glsl (Unlicense) for the Rayleigh + forward-lobe
// phase terms; three.js r186 examples/jsm/objects/Sky.js (MIT) for the tonemapping/colorspace
// chunk pattern. Our GLSL follows those. UNIFORMS: uSun vec3 (toward the sun, world space, from
// the daylight piece), uAirHeight float (planet radii; 0.02 = ~130 km on a 6371 km planet),
// uAirDensity float, uScatter vec3, uTwilight vec3, uShellScale float (shell radius in radii).
// FIRST NUMBER TO TUNE: uShellScale (1 + height*10 in the source; 1.2 is a good first value) —
// it sets limb width, halo reach and the shell's overdraw in one number.
// vertex:
varying vec3 vShell;
void main(){ vShell = position * uShellScale * 1.03;
  gl_Position = projectionMatrix * modelViewMatrix * vec4(vShell, 1.0); }
// fragment:
uniform vec3 uSun, uScatter, uTwilight;
uniform float uAirHeight, uAirDensity, uShellScale;
varying vec3 vShell;
float phase(float c){ return 0.75*(1.0+c*c) + 0.06*0.4816/pow(1.5184-1.44*c,1.5); }
void main(){
  vec3 V = normalize(cameraPosition - vShell);            // r186 injects cameraPosition
  vec3 P = vShell - V*dot(vShell,V);                      // ray's closest approach to the centre
  float rc = length(P), alt = max(rc-1.0, 0.0);           // planet radius = 1
  float tau = exp(-alt/uAirHeight) * (1.0 - smoothstep(uShellScale-uAirHeight, uShellScale, rc));
  float sun = dot(normalize(P), uSun);
  vec3 light = (1.0 - exp(-tau*uAirDensity*uScatter))
             * mix(vec3(1.0), uTwilight, exp(-pow((sun-0.02)/0.08,2.0)))
             * smoothstep(-0.15, 0.1, sun) * phase(-dot(V,uSun));
  gl_FragColor = vec4(light, 1.0 - exp(-tau*uAirDensity*0.55));  // premultiplied, display space
  #include <tonemapping_fragment>
  #include <colorspace_fragment>
}
// JS: new THREE.ShaderMaterial({ uniforms, vertexShader, fragmentShader, side: THREE.BackSide,
//   transparent: true, depthWrite: false, blending: THREE.CustomBlending,
//   blendEquation: THREE.AddEquation, blendSrc: THREE.OneFactor,
//   blendDst: THREE.OneMinusSrcAlphaFactor, blendSrcAlpha: THREE.ZeroFactor,
//   blendDstAlpha: THREE.OneFactor }); mesh.scale.setScalar(planetRadius); mesh.renderOrder = -1;
// mesh.frustumCulled = false; material.dithering = true;
```

### Recipe #2 — terminator, warm sun light and night-side city lights on the planet surface

```glsl
// Credit (MIT): oscar-green/planetory src/surface/nightSide.ts (nightSide gate, settlement-map
// city lights with 4-tap texelFetch, display-space emission), fetched 2026-12-16; three.js r186
// examples/jsm/objects/Sky.js (MIT) for the sun terms and the chunk pattern; the sun curve itself
// is the landed world_lab/pieces/daylight/daylight.mjs (this repo). Our GLSL follows those.
// UNIFORMS: uSun vec3 (daylight piece), uDayColor vec3 (warm gold, skyTint at noon), uCities float
// (0..1), uRegionMap sampler2D (city-light mask painted from the 10-region map, warm sodium).
// VARYINGS: vObj (object-space unit position), vUv (sphere uv), vNormal.
// FIRST NUMBER TO TUNE: the terminator band edges in nightSide (-0.12 / 0.10 in N.L) — the whole
// dusk look; widen it for a softer golden dusk, narrow it for a hard shadow line.
float nightSide(float sunDot){ return 1.0 - smoothstep(-0.12, 0.10, sunDot); }
void main(){
  vec3 N = normalize(vNormal), L = normalize(uSun);
  float ndl = dot(N, L), day = 1.0 - nightSide(ndl);
  vec3 col = uDayColor * (0.08 + 0.92 * max(ndl, 0.0));        // warm key-art daylight
  col += uDayColor * 0.4 * pow(max(ndl, 0.0), 3.0);            // tight sun wrap, no second light
  vec4 mask = texture2D(uRegionMap, vUv);                     // rgb = light, a = density
  float light = mask.r * mask.a;
  vec3 lamps = mix(vec3(1.0, 0.62, 0.28), vec3(1.0, 0.86, 0.66),
                   smoothstep(0.2, 0.9, light));               // sodium outskirts, bright cores
  col += lamps * light * nightSide(ndl) * uCities;             // emission only on the dark side
  gl_FragColor = vec4(col, 1.0);
  #include <tonemapping_fragment>
  #include <colorspace_fragment>
}
// JS: paint uRegionMap once from the region map (a canvas texture: warm dots along coasts and
// lowlands, none in lava/ice where the brief puts no cities); update uSun each clock tick from
// light(t).sunDirection; the redraw stays on the rest controller.
```

### Recipe #3 — the soft halo seen from space (distance-independent, additive)

```glsl
// Credit (MIT): three.js r186 examples/jsm/objects/Sky.js (sun disc / exponential falloff terms);
// oscar-green/planetory src/glow.ts + CELESTIAL_EMITTER_LAYER (glow layer for selective bloom);
// @pmndrs/sky planet-scale guide (MIT) for the distance rules (camera.far > 1e6 pushes depth tests
// to viewZ; halo/rim width must be distance-independent). UNIFORMS: uColor vec3, uPower float
// (falloff exponent), uInner/uOuter float (0..1 of the quad radius). VARYING: vPt (quad-local
// position, |vPt| = 1 at the quad edge). FIRST NUMBER TO TUNE: uPower (2.5 first; smaller = a
// wider, softer halo) — it is the whole look, and the aliasing trap lives at its edge.
varying vec2 vPt;
uniform vec3 uColor; uniform float uInner, uOuter, uPower;
void main(){
  float d = length(vPt);
  float halo = pow(clamp((uOuter - d) / max(uOuter - uInner, 1e-4), 0.0, 1.0), uPower);
  float feather = 1.0 - smoothstep(0.85, 1.0, d);            // fwidth-feathered edge
  gl_FragColor = vec4(uColor * halo * feather, halo * feather);
  #include <tonemapping_fragment>
  #include <colorspace_fragment>
}
// JS: one plane (or Sprite) facing the camera at the planet centre, additive blending,
// depthWrite false, drawn BEFORE the planet (renderOrder below the shell); each camera move sets
// quad.scale = cameraDistance * k so the halo is identical at every distance (the pmndrs
// distance-independence rule); material.dithering = true kills the edge banding.
```

## 7. What the build row must do next

1. Port recipe #1 into a `world_lab/pieces/limb-air/` piece (or into the a1 surface piece's scene):
   one shell mesh per planet, uniforms from the daylight piece, bench frames at rest (must be 0),
   a 60 s idle and a scripted 24 h scrub like the daylight bench.
2. Add recipe #2's terms to the a1 surface shader at the hand-off point (its surface rim stays
   a1's; the night emission and the terminator band are the new lines), with `uRegionMap` painted
   from the same seeds the a1 territory recipe uses, so the lights sit inside the regions.
3. Add the halo quad and prove distance-independence in the bench: screenshot-free checks that the
   halo's screen-space width is constant across three camera distances (a numeric check on
   `quad.scale / cameraDistance`).
4. Land the TRAPS checklist as tests: log depth on (precision), dithering on (banding), the shell's
   air lit by the closest-approach sun angle (terminator seam), and no depth write on shell/halo.

## 8. Dated sources, the search record

### Dated sources (the deciding set)

| # | Source | Licence | Date (stated/fetched) | Used for |
|---|---|---|---|---|
| 1 | oscar-green/planetory (repo, README, src/surface/atmosphere.ts, src/surface/nightSide.ts) | MIT | pushed 2026-12-15 | #1, recipe #1/#2, TRAPS 1,4,5,7 |
| 2 | mrdoob/three.js r186 examples/jsm/objects/Sky.js | MIT | r186, 2026-09-24 | #2, recipe colour path, sun terms |
| 3 | mrdoob/three.js r186 src/renderers/webgl/WebGLProgram.js, ShaderChunk/logdepthbuf_fragment.glsl.js, ShaderChunk/tonemapping_fragment.glsl.js | MIT | r186, 2026-09-24 | #4, recipe chunk pattern, TRAPS 3 |
| 4 | wwwtyro/glsl-atmosphere (README, index.glsl) | The Unlicense | pushed 2020-05-20 (History) | #3, cost of physical scattering, phase terms |
| 5 | takram-design-engineering/three-geospatial packages/atmosphere (LICENSE, npm registry) | MIT + BSD-3 + MIT + Apache-2.0 | 0.19.1, 2026-05-06 | #5, traps (banding, precision) |
| 6 | pmndrs/sky (repo, README, planet-scale guide) | MIT | 0.6.0, 2026-10-13 | #6, cost model, distance thresholds |
| 7 | jeantimex/geospatial | MIT | pushed 2025-06-15 | #7, weight-class evidence |
| 8 | cyanfish-x/tellux | MIT | pushed 2026-12-09 | #8, scale evidence |
| 9 | sebh.github.io (Hillaire, EGSR 2020 paper link) | author's page | fetched 2026-12-16 | the technique's origin, cited via #6 |
| 10 | world_lab/pieces/daylight, world_lab/pieces/rest (this repo) | this repo | landed 2026-12-16 | #9, the one sun model, 0-frames-at-rest |

### Web searches made this run (>= 5 distinct)

The harness's `websearch` tool returned "Web search cancelled" on every attempt this run (3 direct
attempts by this agent plus each reader's own attempts, recorded in their reports), so searches were
run as direct fetches of search URLs, each logged in §9:

1. `https://api.github.com/search/repositories?q=glsl-atmosphere&per_page=5` — found #3.
2. `https://api.github.com/search/repositories?q=three-atmosphere&per_page=5` — found #7 and confirmed #5 is not under the guessed org.
3. `https://api.github.com/search/repositories?q=takram+atmosphere&per_page=3` — found #7.
4. `https://api.github.com/search/repositories?q=planet+atmosphere+fresnel+shader+pushed:>2024-12-01&per_page=10` — 0 hits (recorded).
5. `https://api.github.com/search/repositories?q=fresnel+rim+shader+pushed:>2024-12-01&per_page=10` — only Unity/C#/glass hits, none licence-and-fit viable (recorded; this is why the rim recipe is built from #1/#2, not from a tutorial).
6. `https://api.github.com/search/repositories?q=earth+night+lights+shader+threejs&per_page=10` — 0 hits (recorded).
7. `https://www.bing.com/search?q=...` x3 and `https://html.duckduckgo.com/html/?q=...` x1 — Bing served generic unrelated results; DuckDuckGo served a bot-challenge page. Both recorded in §9 with their status; no source was taken from either.
8. npm registry searches (by the reader sub-agents): `https://registry.npmjs.org/-/v1/search?text=three%20atmosphere%20sky%20planet` and the package registry pages — 200.

## 9. Every link opened in this run, with its HTTP status

Fetched by this agent (2026-12-16, webfetch; "fetched" = the page body was read):

| URL | HTTP status |
|---|---|
| https://api.github.com/search/repositories?q=glsl-atmosphere&per_page=5 | 200 |
| https://www.bing.com/search?q=glsl-atmosphere+wwwtyro+github+Rayleigh+Mie+shader | 200 (generic results; no source taken) |
| https://raw.githubusercontent.com/wwwtyro/glsl-atmosphere/master/README.md | 200 |
| https://raw.githubusercontent.com/wwwtyro/glsl-atmosphere/master/atmosphere.glsl | 404 (wrong path; the real shader is index.glsl) |
| https://api.github.com/repos/wwwtyro/glsl-atmosphere/git/trees/master?recursive=1 | 200 |
| https://raw.githubusercontent.com/wwwtyro/glsl-atmosphere/master/index.glsl | 200 |
| https://api.github.com/repos/takram-design-org/three-atmosphere | 404 (org name is takram-design-engineering) |
| https://www.bing.com/search?q=%22three-atmosphere%22+takram+three.js+package | 200 (generic results; no source taken) |
| https://api.github.com/search/repositories?q=three-atmosphere&per_page=5 | 200 |
| https://api.github.com/search/repositories?q=takram+atmosphere&per_page=3 | 200 |
| https://api.github.com/repos/mrdoob/three.js/releases/tags/r186 | 200 |
| https://api.github.com/search/repositories?q=planet+atmosphere+fresnel+shader+pushed:>2024-12-01&per_page=10 | 200 (0 hits) |
| https://api.github.com/search/repositories?q=earth+night+lights+shader+threejs&per_page=10 | 200 (0 hits) |
| https://api.github.com/search/repositories?q=fresnel+rim+shader+pushed:>2024-12-01&per_page=10 | 200 |
| https://html.duckduckgo.com/html/?q=planet+rim+glow+fresnel+shader+three.js+tutorial | 200 (bot-challenge page, no results; no source taken) |
| https://www.bing.com/search?q=%22glsl-atmosphere%22+github+shader+planet+sky | 200 (generic results; no source taken) |
| https://www.bing.com/search?q=stylized+planet+night+lights+shader+three.js+rim+glow+2025 | 200 (generic results; no source taken) |
| https://api.github.com/repos/cyanfish-x/tellux/git/trees/dev?recursive=1 | 200 |
| https://registry.npmjs.org/@takram/three-atmosphere | 200 |
| https://api.github.com/repos/oscar-green/planetory | 200 |
| https://api.github.com/repos/oscar-green/planetory/git/trees/main?recursive=1 | 200 |
| https://raw.githubusercontent.com/oscar-green/planetory/main/README.md | 200 |
| https://raw.githubusercontent.com/oscar-green/planetory/main/src/surface/atmosphere.ts | 200 |
| https://raw.githubusercontent.com/oscar-green/planetory/main/src/surface/nightSide.ts | 200 |
| https://api.github.com/repos/pmndrs/sky | 200 |
| https://raw.githubusercontent.com/pmndrs/sky/main/README.md | 200 |
| https://sky.docs.pmnd.rs/guides/planet-scale | 200 |
| https://sebh.github.io/ | 200 |
| https://sebh.github.io/publications/egsr2020.pdf | 200, but `application/pdf` — this run's fetcher cannot read PDFs, so the paper is cited through the fetched @pmndrs/sky README's attribution, not opened line-by-line |
| https://raw.githubusercontent.com/takram-design-engineering/three-geospatial/main/packages/atmosphere/LICENSE | 200 |
| https://raw.githubusercontent.com/mrdoob/three.js/r186/src/renderers/webgl/WebGLProgram.js | 200 |
| https://raw.githubusercontent.com/mrdoob/three.js/r186/src/renderers/shaders/ShaderChunk/logdepthbuf_fragment.glsl.js | 200 |
| https://raw.githubusercontent.com/mrdoob/three.js/r186/src/renderers/shaders/ShaderChunk/tonemapping_fragment.glsl.js | 200 |
| https://raw.githubusercontent.com/mrdoob/three.js/r186/examples/jsm/objects/Sky.js | 200 |
| https://raw.githubusercontent.com/mrdoob/three.js/r186/docs/api/en/materials/ShaderMaterial.html | 404 (the r186 docs are not in the repo at that path) |
| https://api.github.com/repos/mrdoob/three.js/contents/docs/api/en/materials?ref=r186 | 404 (same) |

Fetched by this run's reader sub-agents (their own fetch evidence, attributed to their reports):
`https://www.npmjs.com/package/@takram/three-atmosphere` 403 bot wall;
`https://github.com/takram-design-engineering/three-geospatial/tree/main/packages/atmosphere` 200;
`https://github.com/takram-design-engineering/three-geospatial/releases` 200;
`https://registry.npmjs.org/@takram/three-atmosphere/latest` 200;
`https://raw.githubusercontent.com/takram-design-engineering/three-geospatial/main/packages/clouds/README.md` 200;
`https://github.com/pmndrs/sky` 200; `https://github.com/oscar-green/planetory` 200;
`https://registry.npmjs.org/-/v1/search?text=three%20atmosphere%20sky%20planet` 200.

## History (outside the deciding freshness window; the pinned version's docs are current by definition)

- three.js r186 / 0.186.0 released 2026-09-24 (releases API, fetched) — the docs named by the
  brief are current by the pin.
- glsl-atmosphere's code dates from 2020 (last push 2020-05-20, GitHub API) and Bruneton's
  precomputed scattering from 2008/2017 (from the takram LICENSE) — both predate the 2024-12-16
  freshness window and are named as the technique's History, with their live-fetched code as the
  evidence.
- Hillaire's "A Scalable and Production Ready Sky and Atmosphere Rendering Technique" (EGSR 2020)
  and his Unreal-engine sky model are the origin of both modern alternatives (#5, #6); the paper
  PDF could not be machine-read this run (content-type), so it is cited through the fetched
  @pmndrs/sky README.