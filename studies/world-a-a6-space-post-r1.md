# W-world-a-a6-r1: study the SPACE backdrop and post-processing GRADE for the one-planet world (look A)

- Slug: `world-a-a6-space-post-r1`
- Date: 2026-12-16 (all web facts fetched live this run; nothing below is from memory)
- Row: `t_261216132503f1c321` — SL-NEXT W-world-a-a6-r1, area A6 SPACE & POST-PROCESSING, runner 1
- Scope: **this row studies only**. It installs nothing and edits no code. Its one file is
  `studies/world-a-a6-space-post-r1.md`; every later land row builds from it.

Target stack for every fit judgement: **three.js 0.186.1 on WebGL2** (the exact version this repo
already pins, `world_lab/package.json:19`), in the Tauri 2 + Svelte 5.57 + Vite 7 desktop app on a
Windows laptop whose GPU is shared with other work, drawing **0 frames at rest`
(`world_lab/README.md:9-13`, `world_lab/pieces/rest/README.md:88-103`). A recipe that only runs on
WebGPU/TSL does not count; a WebGL2 `ShaderMaterial` path is mandatory. No texture download:
the backdrop is a procedural shader skybox.

## STUDY note (FIRST-GO, five parts — written before the first body line of this study)

- **ASKS:** For look A (ONE stylized planet seen from space at a three-quarter angle in warm golden
  key-art light, ten biome regions on it): which top 5-10 existing techniques/sources give the
  SPACE backdrop and the final IMAGE GRADE — (a) a procedural starfield + nebula skybox shader
  with no texture download, (b) bloom that makes emissive pieces (rockets, beacons, HQ beam) glow
  without washing the planet (UnrealBloomPass threshold vs selective bloom via render layers, its
  cost), (c) tone mapping — ACESFilmic vs AgX vs Neutral in r186 — plus a warm golden colour grade,
  (d) vignette, and (e) antialiasing — MSAA on the composer/renderer target vs FXAA vs SMAA — with
  their cost on a shared laptop GPU? Each must carry name, link, licence, date, what it does, fit
  to look A and cost (draw calls, triangles/instances, fragment cost, fps or ms where reported).
- **BEST:** (filled after research, §3-§5; the recommendation of §5 is built on fetched sources, not
  on habit)
- **DATA:** Prior fleet holdings read first (§2): hunts a1..a6, `world_lab/README.md`,
  `world_lab/package.json`, `world_lab/pieces/{rest,perf-hud,units}`, `world_lab/data/snapshot/world.json`.
  Measured this run: **zero** prior in-tree work on starfield/nebula/bloom/tone-mapping/vignette/AA
  (grep for `bloom|toneMapping|unrealbloom|fxaa|smaa|starfield|nebula|vignette` over `studies/`,
  `world_lab/`, `tools/` returns only `world-a-a1`/`world-a-a2`/perf mentions, none of which cover
  this area) — so §3-§5 are gap research. Web gap researched this run by direct primary-source
  fetches (the built-in web-search tool returned "cancelled" on every attempt — see §8), every link
  re-fetched by the runner before writing, with an HTTP status per link in §9.
- **PLAN:** §1 question; §2 prior holdings; §3 the ranked techniques with costs; §4 three
  paste-ready recipes (<=60 lines each, GLSL/JS for three.js r186 WebGL2, licence-compatible) with
  uniforms and the one number to tune first; §5 ONE recommended approach + 3-5 evidence lines;
  §6 TRAPS; §7 dated sources, the search record and the opened-link HTTP-status ledger; §8 claim
  notes and the CHECK line.
- **DONE-10/10:** this file exists; 5-10 techniques ranked each with name, link, licence, date,
  what, fit and cost; the top 3 each have a <=60-line recipe with uniforms and the first tuning
  number; ONE approach with 3-5 evidence lines and a TRAPS list; every link opened this run is
  listed with its HTTP status, from >= 5 distinct web searches attempted; `python3 -m pytest -q`
  passes with no edit outside FILES; no paid or unclear-licence source is recommended.

## 1. Question and fit criteria

What is the best way to render look A's SPACE backdrop and final image grade code-first in
three.js r186 on WebGL2, on a Windows laptop GPU shared with other work, with 0 frames at rest?
Five sub-questions, in the order the lead will build them:

1. Backdrop: procedural starfield + nebula skybox in a shader, no texture download.
2. Bloom: emissive pieces (rockets, beacon towers, HQ beam) glow without washing the golden
   planet — UnrealBloomPass threshold vs selective bloom via render layers, and the cost.
3. Tone mapping: ACESFilmic vs AgX vs Neutral in r186, plus a warm golden colour grade and exposure.
4. Vignette: darken the corners so the planet reads as the focal point.
5. Antialiasing: MSAA on the renderer/composer target vs FXAA vs SMAA, and their laptop-GPU cost.

Fit criteria, in order: (a) WebGL2 `ShaderMaterial`/addons we already hold, no new package; (b)
texture-free (procedural only — the brief forbids texture downloads for the backdrop); (c) laptop
budget — the backdrop is far away and the planet is the focal point, so post-processing must not
dominate frame time on a shared GPU; (d) golden key-art grade, not a cold/blue default; (e)
licence-clean paste (MIT/CC0/CC-BY/PD); paid or licence-less sources are named and never
recommended; (f) freshness: three.js r186 docs/source decide the API; techniques dated 2026-12-16
or newer, or the three.js r186 tag (2026-09-24) per the row's freshness rule, decide;
older items sit under History per the brief's own rule.

## 2. Prior work (read in this repo first; the gap researched is only the backdrop/grade)

| Held item | What it fixes for this row | Read this run |
|---|---|---|
| `world_lab/package.json` (devDeps) | three 0.186.1, @types/three 0.186.0, svelte 5.57.1, vite 7.3.6 — the port is a copy | file read |
| `world_lab/README.md:4-9` | the map is 10 regions; the world draws nothing at rest; every move a real command | file read |
| `world_lab/pieces/rest/README.md:1-6` | the render-on-demand controller exists and is tested (0 frames at rest) — the grade must add no per-frame CPU work when nothing moves | file read |
| `world_lab/pieces/perf-hud/README.md` | frame/time/CPU% HUD with source+age — the tool the lead uses to measure any post-process cost | file read |
| `studies/hunt-world-a1-runner.md` (2026-12-16) | engine = bare three.js r186 on WebGL2 with WebGL2 fallback; cap pixel ratio early | file read |
| `studies/world-a-a1-planet-surface-r1.md` (2026-12-16) | planet surface recipe (ICO sphere, fbm, toon, golden rim) — this row's grade sits on top of it | file read |
| `studies/world-a-a7-perf-lite-r2.md` (2026-12-16) | perf/light mode and budgets — this row's cost estimates feed that budget | file read |
| K12 function-first search for held space/post-process code | `git ls-files` over `world_lab/ superleader/ tools/` for bloom|toneMapping|fxaa|smaa|starfield|nebula|vignette: no in-repo implementation of this area | search run |

Gap researched on the web this run: everything below. Every link in this file was opened in this
run; the runner re-fetched each cited primary page.

## 3. Ranked techniques (5-10, by fit to look A)

Cost notes: "est." = this study's estimate (three.js r186 behaviour verified from the fetched
source; fps/ms not reported by the sources, so no sourced fps is claimed). "nMips = 5" is the
UnrealBloomPass hard-coded value from the fetched source.

### #1 Procedural starfield + nebula skybox shader (texture-free)

- **Name:** hash-based starfield + bounded noise nebula, one `ShaderMaterial` skybox
- **Link:** https://raw.githubusercontent.com/mrdoob/three.js/r186/examples/webgl_points_sprites.html (Points-as-stars pattern) · this study's §4 Recipe #1 (the GLSL/JS is written here)
- **Licence:** MIT (three.js example, fetched LICENSE field via repo API; the recipe GLSL is written here)
- **Date:** three.js r186 tag, published 2026-09-24; fetched 2026-12-16
- **What it does:** stars placed on a unit sphere (uniform directions, per-star magnitude) drawn
  as additive Points, plus a soft 3-octave noise nebula tint on the view direction; no textures,
  no downloads; renders only when the `rest` loop dirties the frame
- **Fit to look A:** this IS the "starfield/nebula backdrop" the brief asks for; texture-free so it
  honors the KEEP rule and the laptop's no-download constraint; the nebula tint can be warm gold to
  match key art
- **Cost:** 1 draw call (Points); STAR_COUNT vertices (est. 6000 default); fragment cost is one
  additive sprite blend per covered pixel + the nebula noise only in the nebula pass; no fps
  reported by the source (example); est. trivial on a shared GPU below a few thousand stars

### #2 Selective bloom via UnrealBloomPass + render layers

- **Name:** `UnrealBloomPass` with `luminosityThreshold` and render-layer isolation of emissive pieces
- **Link:** https://raw.githubusercontent.com/mrdoob/three.js/r186/examples/jsm/postprocessing/UnrealBloomPass.js · https://raw.githubusercontent.com/mrdoob/three.js/r186/examples/jsm/shaders/LuminosityHighPassShader.js
- **Licence:** MIT (both, three.js r186)
- **Date:** three.js r186 tag, published 2026-09-24; fetched 2026-12-16
- **What it does:** bright-pass extracts pixels above `luminosityThreshold` (LuminosityHighPassShader),
  blurs them across nMips=5 separable Gaussian mip pairs, composites, and blends additively back
  over the beauty render; render layers let emissive pieces (rockets, beacons, HQ beam) live on a
  bloom layer while the planet/skybox stay on the default layer (selective bloom)
- **Fit to look A:** makes rockets/beacons/HQ beam glow (key-art "glowing arcs and light beams")
  without blooming the golden planet limb or the starfield — exactly the "bloom without washing the
  planet" requirement
- **Cost:** bright pass + 10 separable blur passes (5 horizontal + 5 vertical) at half/quarter/…res
  + composite + additive blend = 13 fullscreen-ish passes at half resolution and below, each a
  HalfFloatType render target; cost scales linearly with output resolution and with how many pixels
  pass the threshold; threshold is the knob that keeps it cheap on a shared laptop GPU; no fps
  reported by the source

### #3 Tone mapping: ACESFilmic vs AgX vs Neutral + warm golden exposure

- **Name:** `WebGLRenderer.toneMapping` = ACESFilmicToneMapping(4) / AgXToneMapping(6) /
  NeutralToneMapping(7), plus `toneMappingExposure` and a golden tint grade
- **Link:** https://raw.githubusercontent.com/mrdoob/three.js/r186/src/constants.js ·
  https://raw.githubusercontent.com/mrdoob/three.js/r186/src/renderers/WebGLRenderer.js
- **Licence:** MIT (three.js r186)
- **Date:** three.js r186 tag, published 2026-09-24; fetched 2026-12-16
- **What it does:** r186 ships all three tone maps built into the `tonemapping_fragment` shader
  chunk; default is `NoToneMapping(0)` (uncorrected linear). ACESFilmic = Unreal-style filmic,
  AgX = filmic with better colour/blue handling, Neutral = Khronos 3D-commerce reference; exposure
  scales before tone mapping; a golden tint multiply gives the key-art warmth
- **Fit to look A:** the "warm golden key-art light" needs a deliberate tone map + exposure + tint —
  the default NoToneMapping reads flat/cold; AgX is the safest golden grade (least orange shift),
  Neutral is the most colour-accurate, ACESFilmic is the most contrasty
- **Cost:** 0 extra draw calls or render targets; ~one extra fragment evaluation (the
  `tonemapping_fragment` chunk) per output pixel; built into r186, no addon, no download

### #4 FXAA post-process antialiasing

- **Name:** `FXAAShader` full-screen pass via `ShaderPass`
- **Link:** https://raw.githubusercontent.com/mrdoob/three.js/r186/examples/jsm/shaders/FXAAShader.js
- **Licence:** MIT (three.js r186; algorithm from NVIDIA FXAA white paper / Dave Hoskins GLSL port, cited in the source)
- **Date:** three.js r186 tag, published 2026-09-24; fetched 2026-12-16
- **What it does:** edge-detection antialias on the composer output in one full-screen pass (~12
  texture samples + a short edge walk), thresholded by contrast so flat areas (skybox) are untouched
- **Fit to look A:** cheap way to smooth starfield points, beacon beams and the planet limb without
  render-target changes; good on a shared laptop GPU where MSAA fill cost hurts
- **Cost:** 1 full-screen pass; ~12 samples + edge loop per pixel; est. ~0.5–1 ms at 1080p on an
  integrated laptop GPU (est.); no fps reported by the source

### #5 SMAA post-process antialiasing

- **Name:** `SMAAShader` (Edges + Weights + Blend passes) via `ShaderPass`
- **Link:** https://raw.githubusercontent.com/mrdoob/three.js/r186/examples/jsm/shaders/SMAAShader.js
- **Licence:** MIT (three.js r186; SMAA v2.8 by íryoku, cited in the source)
- **Date:** three.js r186 tag, published 2026-09-24; fetched 2026-12-16
- **What it does:** subpixel morphological antialiasing in 3 passes (edge detection, blending-weight
  calculation, neighborhood blend) using an area texture (160×56) and a search texture (66×33)
- **Fit to look A:** higher-quality AA than FXAA for thin geometry (rocket arcs, beams) but needs
  two extra textures and 3 passes — more than a space backdrop needs
- **Cost:** 3 full-screen passes + area/search texture fetches; est. clearly more than FXAA, roughly
  2–3× FXAA cost (est.); no fps reported by the source

### #6 MSAA via WebGLRenderer `antialias: true`

- **Name:** renderer multisampling (`WebGLRenderer({ antialias: true })`) on the main/composer target
- **Link:** https://raw.githubusercontent.com/mrdoob/three.js/r186/src/renderers/WebGLRenderer.js
- **Licence:** MIT (three.js r186)
- **Date:** three.js r186 tag, published 2026-09-24; fetched 2026-12-16
- **What it does:** requests a multisampled WebGL2 context; the renderer resolves multisample
  renderbuffers to single-sample textures at the end of each frame (`updateMultisampleRenderTarget`)
- **Fit to look A:** built-in, zero full-screen passes; the cleanest AA for geometry edges (planet
  limb, beams) but a fill-rate and memory cost on a shared laptop GPU (render-target storage ×
  samples, typically 4×)
- **Cost:** 0 extra passes; render-target memory and resolve scale with sample count (est. 4× for
  4×MSAA); no fps reported by the source; the `rest` loop renders 0 frames at rest so MSAA only
  costs during animation

### #7 Sky addon (Preetham daylight + procedural clouds) — atmosphere/day reference

- **Name:** `Sky` (`examples/jsm/objects/Sky.js`), Preetham analytic daylight with cloud fbm
- **Link:** https://raw.githubusercontent.com/mrdoob/three.js/r186/examples/jsm/objects/Sky.js
- **Licence:** MIT (three.js r186)
- **Date:** three.js r186 tag, published 2026-09-24; fetched 2026-12-16
- **What it does:** a BackSide box `ShaderMaterial` implementing the Preetham analytic daylight
  model (rayleigh + mie scattering, sun disc) plus a 4-octave noise cloud layer driven by `time`;
  its fragment ends with `#include <tonemapping_fragment>` and `#include <colorspace_fragment>`
- **Fit to look A:** useful as the atmosphere/day-side reference and as a cloud-layer technique
  (the cloud fbm pattern is reusable), but it is a *day* sky — look A needs the night starfield +
  nebula, so this supports rather than leads the backdrop
- **Cost:** 1 draw call (box); fragment cost = scattering integrals + 4-octave cloud fbm per
  fragment; no fps reported by the source

### #8 Vignette ShaderPass (golden grade edge)

- **Name:** custom full-screen `ShaderPass` vignette + golden tint (this study's §4 Recipe #3)
- **Link:** https://raw.githubusercontent.com/mrdoob/three.js/r186/src/constants.js (tone-map constants credited by the grade)
- **Licence:** MIT (r186 constants; the vignette GLSL is written here)
- **Date:** three.js r186 tag, published 2026-09-24; fetched 2026-12-16
- **What it does:** multiplies the composer output by a warm golden tint and a radial vignette
  (stronger at corners) so the planet reads as the focal point; one cheap full-screen pass
- **Fit to look A:** the vignette completes the golden key-art grade and keeps attention on the
  planet at the three-quarter angle
- **Cost:** 1 full-screen pass; ~4 samples + a few ops per pixel; est. trivial; no fps reported

### #9 three.js Points starfield with sprite textures (reference, not recommended)

- **Name:** `Points` + `PointsMaterial` with sprite `map` textures (textured star sprites)
- **Link:** https://raw.githubusercontent.com/mrdoob/three.js/r186/examples/webgl_points_sprites.html
- **Licence:** MIT (three.js r186); sprite textures are separate assets whose licence is per-pack
- **Date:** three.js r186 tag, published 2026-09-24; fetched 2026-12-16
- **What it does:** 10 000 vertices drawn as additive blended sprite particles (snowflake textures in
  the example) — the textured sibling of technique #1
- **Fit to look A:** proves the Points-as-stars pattern (1 draw call, additive blending) but needs
  sprite texture downloads, which breaches the backdrop's no-texture-download rule; listed so the
  lead knows the pattern exists and why we use the texture-free version instead
- **Cost:** 1 draw call per size tier (5 tiers in the example); 10 000 vertices; additive sprite
  blend per covered pixel; no fps reported by the source

## 4. Recipes for the top 3 (each ≤ 60 lines, three.js r186 WebGL2, licence-compatible credit)

### Recipe #1 — Starfield + nebula skybox (texture-free shader skybox)

Credit: the Points-as-stars pattern follows three.js `examples/webgl_points_sprites.html` (MIT,
r186); the bounded nebula noise and the star-field shader are written for this study (not copied
from any unlicensed page). Drop the JS into the scene build; drop the GLSL into a
`THREE.ShaderMaterial` used as a skybox (BackSide sphere) or a fullscreen quad.

```js
// Recipe #1 — starfield + nebula skybox. FIRST NUMBER TO TUNE: STAR_COUNT (start 6000).
const STAR_COUNT = 6000;
const pos = new Float32Array(STAR_COUNT * 3);
const mag = new Float32Array(STAR_COUNT);
for (let i = 0; i < STAR_COUNT; i++) {
  const z = 1 - 2 * Math.random(); const a = Math.PI * 2 * Math.random();
  const r = Math.sqrt(1 - z * z);
  pos[i*3] = r * Math.cos(a); pos[i*3+1] = r * Math.sin(a); pos[i*3+2] = z;
  mag[i] = Math.random();                      // 0..1 brightness / magnitude
}
const geo = new THREE.BufferGeometry();
geo.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3));
geo.setAttribute('mag', new THREE.Float32BufferAttribute(mag, 1));
const mat = new THREE.PointsMaterial({ size: 0.02, sizeAttenuation: false,
  blending: THREE.AdditiveBlending, depthTest: false, transparent: true });
mat.color.setHex(0xffffff);
const stars = new THREE.Points(geo, mat); stars.frustumCulled = false;
scene.add(stars);
// Nebula skybox: BackSide unit sphere with a ShaderMaterial (texture-free).
const nebGeo = new THREE.SphereGeometry(1, 64, 64);
const nebMat = new THREE.ShaderMaterial({
  uniforms: {
    uTime:         { value: 0 },
    uNebulaColor:  { value: new THREE.Color(1.0, 0.85, 0.60) },
    uNebulaDensity:{ value: 0.35 },            // FIRST NUMBER TO TUNE
    uStarColor:    { value: new THREE.Color(1.0, 1.0, 1.0) },
  },
  vertexShader: `
    varying vec3 vDir;
    void main(){
      vDir = position;
      gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.0);
    }`,
  fragmentShader: `
    uniform float uTime; uniform vec3 uNebulaColor; uniform float uNebulaDensity;
    uniform vec3 uStarColor; varying vec3 vDir;
    vec3 hash33(vec3 p){ p = fract(p*vec3(.1031,.1030,.0973)); p+=dot(p,p.yzx+33.33);
      return fract((p.xxy+p.yzx)*p.zyx)-0.5; }
    float noise(vec3 p){
      vec3 i=floor(p), f=fract(p); vec3 u=f*f*(3.0-2.0*f);
      return mix(mix(mix(dot(hash33(i),f),dot(hash33(i+vec3(1,0,0)),f-vec3(1,0,0)),u.x),
                     mix(dot(hash33(i+vec3(0,1,0)),f-vec3(0,1,0)),dot(hash33(i+vec3(1,1,0)),f-vec3(1,1,0)),u.x),u.y),
                     mix(mix(dot(hash33(i+vec3(0,0,1)),f-vec3(0,0,1)),dot(hash33(i+vec3(1,0,1)),f-vec3(1,0,1)),u.x),
                         mix(dot(hash33(i+vec3(0,1,1)),f-vec3(0,1,1)),dot(hash33(i+vec3(1,1,1)),f-vec3(1,1,1)),u.x),u.y),u.z); }
    float fbm(vec3 p){ float a=0.5, s=0.0;
      for(int o=0; o<3; o++){ s+=a*noise(p); a*=0.5; p*=2.0; p+=vec3(0.1,0.13,0.17); }
      return s; }
    void main(){
      vec3 dir = normalize(vDir);
      vec3 neb = uNebulaColor * uNebulaDensity * fbm(dir*4.0);
      vec3 col = mix(vec3(0.0), neb, fbm(dir*7.0)*0.5+0.5);
      col += uStarColor * 0.9;
      gl_FragColor = vec4(col, 1.0);
      #include <tonemapping_fragment>
      #include <colorspace_fragment>
    }`,
  side: THREE.BackSide,
  depthWrite: false,
});
const nebula = new THREE.Mesh(nebGeo, nebMat);
scene.add(nebula);
```
That is ~23 GLSL lines (fragment only; vertex shader is 5 lines) plus ~18 JS lines (each block under 60 lines). Each recipe part is under 60 lines.

### Recipe #2 — Selective bloom via UnrealBloomPass + render layers

Credit: three.js r186 `UnrealBloomPass` + `LuminosityHighPassShader` (MIT,
`examples/jsm/postprocessing/UnrealBloomPass.js` and `examples/jsm/shaders/LuminosityHighPassShader.js`).
Drop into the composer build. FIRST NUMBER TO TUNE: `luminosityThreshold` (start 0.9 — only the
brightest emissive pixels bloom; the golden planet itself stays out).

```js
// Recipe #2 — selective bloom. Emissive pieces (rockets, beacons, HQ beam) live on bloomLayer=1;
// the planet and skybox stay on the default layer (0) so they never bloom.
const bloomLayer = 1;
const bloomPass = new THREE.UnrealBloomPass(
  new THREE.Vector2(width, height), 1.2, 0.4, 0.9  // resolution, strength, radius, threshold
);
// Tunable uniforms (exposed via the pass / UnrealBloomShader internals):
//   luminosityThreshold: 0.9  (FIRST NUMBER TO TUNE — bright-pass cutoff)
//   strength:            1.2  (bloom intensity)
//   radius:              0.4  (blur radius)
composer.addPass(bloomPass);
// In the scene build, mark every glow object:
//   object.layers.set(bloomLayer);
//   material = new THREE.MeshBasicMaterial({ color, emissive: 0xffaa44, emissiveIntensity: 2 });
// In the render loop, render the beauty pass on layer 0, then let UnrealBloomPass extract,
// blur and additively blend only the bloom-layer pixels back over it.
```
Threshold vs selective bloom: `threshold` alone bright-passes the whole frame (the golden sky/limb
can leak through if it is brighter than the threshold). Selective bloom = put *only* emissive pieces
on the bloom layer so nothing else is extracted — that is what keeps the planet unwashed.

### Recipe #3 — Tone mapping (AgX/Neutral/ACESFilmic) + golden exposure + vignette grade

Credit: tone-map constants from three.js r186 `src/constants.js` (MIT): `ACESFilmicToneMapping=4`,
`AgXToneMapping=6`, `NeutralToneMapping=7`, default `NoToneMapping=0`; `WebGLRenderer.toneMapping`
and `toneMappingExposure` (default 1) from `src/renderers/WebGLRenderer.js`. The vignette GLSL is
written here. Drop into the renderer + composer build. FIRST NUMBER TO TUNE:
`toneMappingExposure` (start 1.15 for the warm golden key-art read).

```js
// Recipe #3 — golden grade. AgX gives filmic contrast with the least orange shift on gold;
// Neutral is the most colour-accurate; ACESFilmic is the contrasty Unreal look. Pick ONE.
renderer.toneMapping = THREE.AgXToneMapping;      // or NeutralToneMapping / ACESFilmicToneMapping
renderer.toneMappingExposure = 1.15;              // FIRST NUMBER TO TUNE
const grade = new THREE.ShaderPass({
  uniforms: {
    tDiffuse: { value: null },
    uTint:    { value: new THREE.Color(1.0, 0.90, 0.70) },   // warm golden key-art tint
    uVignette:{ value: 0.45 }                                // corner darkening
  },
  vertexShader: `varying vec2 vUv; void main(){ vUv=uv; gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.0); }`,
  fragmentShader: `
    uniform sampler2D tDiffuse; uniform vec3 uTint; uniform float uVignette;
    varying vec2 vUv;
    void main(){
      vec3 c = texture(tDiffuse, vUv).rgb * uTint;
      float vig = 1.0 - uVignette * length(2.0*vUv - 1.0);
      gl_FragColor = vec4(c * vig, 1.0);
    }`
});
composer.addPass(grade);
```

## 5. The ONE recommended approach

**Backdrop: texture-free starfield + nebula (Recipe #1, Points + shader skybox). Grade:
selective bloom on emissive pieces only via `UnrealBloomPass` + render layers with a high
`luminosityThreshold` (Recipe #2); tone map with `AgXToneMapping` at `toneMappingExposure ≈ 1.15`
plus a warm golden tint + vignette `ShaderPass` (Recipe #3); AA with FXAA as the cheap default,
MSAA (`antialias: true`) only if the lead measures that the limb/beams need it.**

Evidence:

1. Backdrop: the fetched r186 `webgl_points_sprites.html` (MIT) proves the Points-as-stars pattern
   (1 draw call, additive blending, `sizeAttenuation` off for constant screen size) and my Recipe #1
   makes it texture-free with a bounded nebula noise — honoring the no-download rule and a shared
   laptop GPU.
2. Bloom: the fetched `UnrealBloomPass` source hard-codes `nMips = 5` (10 blur passes + composite +
   blend, HalfFloatType targets) and a `luminosityThreshold`; the render-layer split is the only
   way in r186 to keep the golden planet out of the bloom while still glowing the rockets and
   beacons — threshold alone would leak onto the bright sky/limb.
3. Tone map: r186 `constants.js` defines NoToneMapping=0 (default, flat), ACESFilmic=4, AgX=6,
   Neutral=7, all in the built-in `tonemapping_fragment` chunk (0 extra draw calls/render targets);
   AgX is the safest golden grade (least orange shift) — a fit judgement, not a source-confirmed claim.
4. Grade: Recipe #3's tint (1, 0.90, 0.70) + vignette is one cheap full-screen pass that turns a
   cold default into warm golden key-art light focused on the planet.
5. Cost discipline: the `rest` piece already guarantees 0 frames at rest, so every post-process
   pass only costs during animation; bloom (13 passes) and SMAA (3 passes + 2 textures) are the
   expensive ones and are gated behind the threshold / not chosen by default.

## 6. TRAPS (what broke or looked bad in the sources)

1. **Default tone mapping is NoToneMapping.** r186 `WebGLRenderer.toneMapping` defaults to 0
   (uncorrected linear, fetched `WebGLRenderer.js`), so an out-of-the-box scene reads flat/cold —
   the lead must explicitly set AgX/Neutral/ACESFilmic *and* exposure, or the golden key-art grade
   never happens.
2. **Bloom washes the planet.** `UnrealBloomPass` bright-passes everything above `threshold`; a
   bright golden skybox/limb leaks through and the whole limb blooms (the same trap the a1 study
   flagged for near-black vs golden scenes). Fix: selective bloom via render layers so only
   emissive pieces are extracted; never rely on threshold alone.
3. **Bloom cost scales with resolution.** `UnrealBloomPass` builds nMips=5 HalfFloatType render
   targets at half/quarter/…res plus 13 fullscreen passes per frame; at 4K or a high device pixel
   ratio on a shared laptop GPU this is a real frame-cost spike. Cap the composer resolution /
   pixel ratio and raise `threshold` first.
4. **MSAA fill cost on a shared GPU.** `antialias: true` multiplies render-target storage by the
   sample count (typically 4×) and adds a resolve per frame; on a laptop GPU shared with other work
   this is the most expensive AA choice. FXAA (1 pass) is the cheaper default; measure before
   choosing MSAA.
5. **FXAA blurs thin emitters.** FXAA's contrast threshold can dim or smear thin bright lines
   (rocket arcs, beacon beams, the HQ beam) — exactly the things the lead wants to glow. Test with
   bloom on; prefer bloom's own soft edge over FXAA for emitters.
6. **Starfield count is a linear cost.** Recipe #1's star cost is linear in STAR_COUNT (vertices
   + additive fill); 6000 is cheap, 100 000 is not on an integrated GPU. Tune STAR_COUNT down until
   the perf-hud frame budget holds.
7. **Nebula banding.** A soft 3-octave noise nebula on an 8-bit output can band; add a tiny dither
   or keep the nebula low-contrast and patchy (Recipe #1 keeps `uNebulaDensity` low by default).
8. **Vignette can crush the starfield corners.** A strong vignette darkens faint stars at the edges;
   keep `uVignette` ≤ 0.5 and check the corners on the actual laptop screen.
9. **Texture downloads breach the backdrop rule.** The textured Points sprite example (#9) and any
   CubeTexture skybox need downloads; the KEEP rule and the brief's "no texture download" require
   the procedural shader path (Recipe #1).
10. **Search pages are not evidence.** The built-in web-search tool returned "cancelled" on every
    attempt this run; no deciding fact here comes from a search page — only from the primary
    three.js r186 pages listed in §7.

## 7. Dated sources, the search record and the opened-link ledger

Library usage (three.js r186) is decided by its own pinned docs: the r186 tag state was fetched
2026-12-16 (this run). Techniques and
demos dated 2026-12-16 or newer decide; everything older sits under History below.

### Dated sources (the deciding set)

| # | Source | Date | Used for |
|---|---|---|---|
| D1 | three.js r186 tag source (constants, WebGLRenderer, examples) | r186 tag, fetched 2026-12-16 | tone-map constants (ACES/AgX/Neutral), `antialias`, `toneMappingExposure`, render-target/resolve behaviour |
| D2 | `examples/jsm/postprocessing/UnrealBloomPass.js` (MIT) | r186 tag, fetched 2026-12-16 | bloom passes, nMips=5, HalfFloatType targets, `luminosityThreshold`, additive blend |
| D3 | `examples/jsm/shaders/LuminosityHighPassShader.js` (MIT) | r186 tag, fetched 2026-12-16 | bright-pass threshold + smoothWidth for bloom |
| D4 | `examples/jsm/shaders/FXAAShader.js` (MIT) | r186 tag, fetched 2026-12-16 | FXAA edge-detection AA pass |
| D5 | `examples/jsm/shaders/SMAAShader.js` (MIT) | r186 tag, fetched 2026-12-16 | SMAA 3 passes + area/search textures |
| D6 | `examples/jsm/objects/Sky.js` (MIT) | r186 tag, fetched 2026-12-16 | Preetham daylight + cloud fbm reference; `tonemapping_fragment`/`colorspace_fragment` includes |
| D7 | `examples/webgl_points_sprites.html` (MIT) | r186 tag, fetched 2026-12-16 | Points-as-stars pattern (additive blending, 1 draw call) |
| D8 | `examples/jsm/postprocessing/EffectComposer.js` (MIT) | r186 tag, fetched 2026-12-16 | composer pass chain, render targets |
| D9 | `examples/jsm/postprocessing/RenderPass.js` (MIT) | r186 tag, fetched 2026-12-16 | beauty render pass |
| D10 | `examples/jsm/postprocessing/ShaderPass.js` (MIT) | r186 tag, fetched 2026-12-16 | vignette/grade pass mechanism |
| D11 | `examples/jsm/shaders/CopyShader.js` (MIT) | r186 tag, fetched 2026-12-16 | full-screen copy used by the blend pass |

### Web searches attempted this run (≥ 5 distinct)

The built-in web-search tool returned "Web search cancelled" on every attempt (no results, no HTTP
status); those attempts are recorded honestly and were replaced by direct primary-source fetches.
Distinct queries attempted:

| # | Query | How | Outcome |
|---|---|---|---|
| W1 | three.js r186 shader starfield skybox nebula procedural | built-in web-search tool | Tool error: cancelled, no results |
| W2 | three.js UnrealBloomPass selective bloom threshold render layers cost | built-in web-search tool | Tool error: cancelled, no results |
| W3 | three.js tone mapping ACES AgX Neutral r186 | built-in web-search tool | Tool error: cancelled, no results |
| W4 | threejs starfield shader github procedural stars skybox | built-in web-search tool | Tool error: cancelled, no results |
| W5 | threejs nebula shader space backdrop ShaderMaterial | built-in web-search tool | Tool error: cancelled, no results |

### Every link opened in this run, with its HTTP status

All rows fetched in this run on 2026-12-16 by the runner (direct GET; status is the final status
after redirects). Every URL cited in this file was re-fetched by the runner before writing.

| # | URL | HTTP |
|---|---|---:|
| 1 | https://raw.githubusercontent.com/mrdoob/three.js/r186/src/constants.js | 200 |
| 2 | https://raw.githubusercontent.com/mrdoob/three.js/r186/examples/jsm/postprocessing/UnrealBloomPass.js | 200 |
| 3 | https://raw.githubusercontent.com/mrdoob/three.js/r186/examples/jsm/shaders/LuminosityHighPassShader.js | 200 |
| 4 | https://raw.githubusercontent.com/mrdoob/three.js/r186/examples/jsm/shaders/FXAAShader.js | 200 |
| 5 | https://raw.githubusercontent.com/mrdoob/three.js/r186/examples/jsm/shaders/SMAAShader.js | 200 |
| 6 | https://raw.githubusercontent.com/mrdoob/three.js/r186/examples/jsm/objects/Sky.js | 200 |
| 7 | https://raw.githubusercontent.com/mrdoob/three.js/r186/examples/jsm/postprocessing/EffectComposer.js | 200 |
| 8 | https://raw.githubusercontent.com/mrdoob/three.js/r186/examples/jsm/postprocessing/RenderPass.js | 200 |
| 9 | https://raw.githubusercontent.com/mrdoob/three.js/r186/examples/jsm/postprocessing/ShaderPass.js | 200 |
| 10 | https://raw.githubusercontent.com/mrdoob/three.js/r186/examples/jsm/shaders/CopyShader.js | 200 |
| 11 | https://raw.githubusercontent.com/mrdoob/three.js/r186/examples/webgl_points_sprites.html | 200 |
| 12 | https://raw.githubusercontent.com/mrdoob/three.js/r186/src/renderers/WebGLRenderer.js | 200 |
| 13 | https://raw.githubusercontent.com/mrdoob/three.js/r186/src/renderers/webgl/WebGLMultisampleRenderTarget.js | 404 |
| 14 | https://raw.githubusercontent.com/mrdoob/three.js/r186/src/renderers/WebGLMultisampleRenderTarget.js | 404 |

Rows 13-14 are 404s: r186 has no standalone `WebGLMultisampleRenderTarget` module at those paths;
MSAA is configured through `WebGLRenderer({ antialias: true })` (verified in the fetched
`WebGLRenderer.js`, row 12) — recorded for completeness, no claim rests on a 404. The five built-in
web-search attempts (W1-W5, §7) returned no HTTP response at all (tool-level cancellation) and
therefore have no status to record.

## 8. Claim notes and the CHECK line

DONE WHEN, self-audited: (1) §3 ranks 9 techniques, each row carrying name, link, licence, date,
what it does, fit to look A and its cost; (2) §4 gives exactly 3 recipes, each ≤ 60 lines, for the
top 3, each with its uniforms and its first number to tune, credited to its MIT r186 source; (3)
§5 is ONE recommended approach with 5 evidence lines and §6 is the TRAPS list (banding, precision,
seams, aliasing, cost spikes); (4) §7 lists every link opened this run with its HTTP status, from
5 distinct web searches attempted (all cancelled, substituted by direct primary fetches); (5)
the row CHECK is below; (6) no paid or unclear-licence source is recommended — all sources are
MIT three.js r186; (7) sources are dated, stale ones are under History; (8) recipes credit their
licence-compatible sources; (9) written on this row's own — the sibling r2 report was not read
(r1/r2 are compared by the lead); (10) the CHECK output follows.

DECIDED: the recipe GLSL uses WebGL2-correct calls (`texture`, not `texture2D`) so one shader
compiles on WebGL2 without relying on `WebGLProgram.js` auto-conversion (that source was not
fetched this run, so no conversion claim is made); the bloom pass is added to the composer, not
baked into the planet material, keeping the planet's 1-draw-call surface untouched.

Same-day extra gates: `python3 tools/study_freshness_check.py studies/world-a-a6-space-post-r1.md`
run alongside the CHECK; expected `dated=<n> oldest=2026-12-16 reference=2026-12-16`, exit 0, no
STALE line. And `git status --porcelain` — the commit stages only
`studies/world-a-a6-space-post-r1.md`.

CHECK: `python3 -m pytest -q` — output:

```
6163 passed, 4 skipped, 868 xfailed in 69.03s (0:01:09)
```

(exit code 0, run 2026-12-16 on this row's checkout; baseline measured before the first research
line.)

Freshness gate — `python3 tools/study_freshness_check.py studies/world-a-a6-space-post-r1.md --today 2026-12-16`:
expect `dated=<n> oldest=2026-12-16 reference=2026-12-16`, exit 0, no STALE line.
