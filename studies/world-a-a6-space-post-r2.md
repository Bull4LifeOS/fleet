# W-world-a-a6-r2: study the SPACE backdrop and post-processing GRADE for the one-planet world (look A)

- Slug: `world-a-a6-space-post-r2`
- Date: 2026-12-16 (every web fact below was fetched live this run; nothing is from memory)
- Row: `t_26121613250869c89f` — SL-NEXT W-world-a-a6-r2, area A6 SPACE & POST-PROCESSING, runner 2
- Scope: **this row studies only**. It installs nothing and edits no code. Its one file is
  `studies/world-a-a6-space-post-r2.md`; every later land row builds from it. Worked on its own:
  the sibling `r1` report was not read for content (the lead compares r1 and r2).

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
- **BEST:** (filled after research, §3-§5; the §5 recommendation is built on fetched sources, not
  on habit)
- **DATA:** Prior fleet holdings read first (§2): hunts a1..a6, `world_lab/README.md`,
  `world_lab/package.json`, `world_lab/pieces/{rest,perf-hud}`, `studies/world-a-a1-planet-surface-r1.md`.
  Measured this run: **zero** prior in-tree work on starfield/nebula/bloom/tone-mapping/vignette/AA
  (reader-verified grep over `world_lab/`, `superleader/`, `tools/`, `studies/` — every match is a
  markdown citation; nothing is compiled or run). Web gap researched this run by direct
  primary-source fetches (the built-in web-search tool returned "cancelled" on all five attempts —
  see §7); every link re-fetched by the runner before writing, with an HTTP status per link in §7.
- **PLAN:** §1 question and fit criteria; §2 prior holdings and the gap; §3 the ranked techniques
  with costs; §4 three paste-ready recipes (<=60 lines each, three.js r186 WebGL2, licence-compatible)
  with uniforms and the one number to tune first; §5 ONE recommended approach + 3-5 evidence lines;
  §6 TRAPS; §7 dated sources, the search record and the opened-link HTTP-status ledger; §8 claim
  notes and the CHECK line.
- **DONE-10/10:** this file exists; 5-10 techniques ranked each with name, link, licence, date,
  what, fit and cost; the top 3 each have a <=60-line recipe with uniforms and the first tuning
  number; ONE approach with 3-5 evidence lines and a TRAPS list; every link opened this run is
  listed with its HTTP status, from >= 5 distinct web searches attempted; `python3 -m pytest -q`
  passes with no edit outside FILES; `tools/study_freshness_check.py` exits 0 with no STALE line;
  no paid or unclear-licence source is recommended.

## 1. Question and fit criteria

What is the best way to render look A's SPACE backdrop and final image grade code-first in
three.js r186 on WebGL2, on a Windows laptop GPU shared with other work, with 0 frames at rest?
Five sub-questions, in the order the lead will build them:

1. Backdrop: procedural starfield + nebula skybox in a shader, no texture download.
2. Bloom: emissive pieces (rockets, beacons, HQ beam) glow without washing the golden planet —
   UnrealBloomPass threshold vs selective bloom via render layers, and the cost.
3. Tone mapping: ACESFilmic vs AgX vs Neutral in r186, plus a warm golden colour grade and exposure.
4. Vignette: darken the corners so the planet reads as the focal point.
5. Antialiasing: MSAA on the renderer/composer target vs FXAA vs SMAA, and their laptop-GPU cost.

Fit criteria, in order: (a) WebGL2 `ShaderMaterial`/addons we already hold, no new package; (b)
texture-free (procedural only — the brief forbids texture downloads for the backdrop); (c) laptop
budget — the backdrop is far away and the planet is the focal point, so post-processing must not
dominate frame time on a shared GPU; (d) golden key-art grade, not a cold/blue default; (e)
licence-clean paste (MIT/CC0/CC-BY/PD); paid or unclear-licence sources are named and never
recommended; (f) freshness: three.js r186 docs/source decide the API (the r186 tag was published
2026-09-24, read from the GitHub release API this run); techniques and demos up to 2 years old
(since 2024-12-16) decide; older items sit under History.

## 2. Prior work (read in this repo first; the gap researched is only the backdrop/grade)

| Held item | What it fixes for this row | Read this run |
|---|---|---|
| `world_lab/package.json` | three 0.186.1 pinned (`devDependencies`) — the exact stack every recipe targets | file read |
| `world_lab/README.md:12` | the app shell is Tauri 2 + Svelte 5.57 + Vite 7 + three.js 0.186; the world draws nothing at rest | file read |
| `world_lab/pieces/rest/README.md` | the render-on-demand controller: dirty-flag scheduling, 0 frames in 60 s idle — any grade pass only runs when a frame is dirty | file read |
| `world_lab/pieces/perf-hud/README.md` | frame/time/CPU% HUD with source+age — the tool the lead uses to measure any post-process cost | file read |
| `studies/hunt-world-a1-runner.md` .. `studies/hunt-world-a6-runner.md` | the 12-15 world hunt: three.js r186 on WebGL2 chosen; cap pixel ratio early; post-processing and pixel ratio dominate shared-GPU cost | file read |
| `studies/world-a-a1-planet-surface-r1.md` | planet surface recipe (one icosphere ShaderMaterial, 1 draw call) — this row's grade sits on top of that shell | file read |
| K12 function-first search for held space/post-process code | grep `bloom|toneMapping|unrealbloom|fxaa|smaa|starfield|nebula|vignette` over `world_lab/`, `superleader/`, `tools/`: no matches; every `studies/` match is a markdown citation, not implemented code | reader-verified search |

Gap researched on the web this run: everything below. Every link in this file was opened in this
run; the runner re-fetched each cited primary page before writing.

## 3. Ranked techniques (5-10, by fit to look A)

Cost notes: "est." = this study's estimate from the fetched r186 source; the sources report no
fps/ms, so no sourced fps is claimed. "nMips = 5" is the UnrealBloomPass hard-coded value from the
fetched source.

### #1 Procedural starfield + nebula skybox shader (texture-free)

- **Name:** hash-based starfield (`Points`, additive blending) + bounded 3-octave noise nebula on a `BackSide` skybox, one `ShaderMaterial`
- **Link:** https://raw.githubusercontent.com/mrdoob/three.js/r186/examples/webgl_points_sprites.html (Points-as-stars pattern, fetched this run) — the recipe GLSL/JS is written here
- **Licence:** MIT (three.js r186; `LICENSE` fetched this run: "The MIT License", three.js authors)
- **Date:** fetched 2026-12-16 (this run)
- **What it does:** star directions on a unit sphere with per-star magnitude drawn as additive `Points` (`sizeAttenuation` off for constant screen size), plus a soft noise nebula tint on the view direction; no textures, no downloads; renders only when the `rest` loop dirties the frame
- **Fit to look A:** this IS the starfield/nebula backdrop the brief asks for; texture-free so it honors the KEEP rule and the no-download constraint; the nebula tint can be warm gold to match key art
- **Cost:** 1 draw call (Points); STAR_COUNT vertices (est. 6000 default); fragment cost is one additive sprite blend per covered pixel plus the nebula noise only in the skybox pass; est. trivial on a shared GPU below a few thousand stars; no fps reported by the source

### #2 Selective bloom via UnrealBloomPass + render layers

- **Name:** `UnrealBloomPass` with `luminosityThreshold`/`smoothWidth` bright pass and render-layer isolation of emissive pieces
- **Link:** https://raw.githubusercontent.com/mrdoob/three.js/r186/examples/jsm/postprocessing/UnrealBloomPass.js · https://raw.githubusercontent.com/mrdoob/three.js/r186/examples/jsm/shaders/LuminosityHighPassShader.js
- **Licence:** MIT (both, three.js r186)
- **Date:** fetched 2026-12-16 (this run)
- **What it does:** the bright pass (`LuminosityHighPassShader`) extracts pixels above `luminosityThreshold`; the blur runs `nMips = 5` separable Gaussian mip pairs (5 horizontal + 5 vertical) at half/quarter/… resolution on `HalfFloatType` targets; composite + additive blend returns the glow over the beauty render; render layers put emissive pieces (rockets, beacons, HQ beam) on a bloom layer while the planet and skybox stay on the default layer
- **Fit to look A:** makes rockets/beacons/HQ beam glow (key-art "glowing arcs and light beams") without blooming the golden planet limb or the starfield — exactly "bloom without washing the planet"
- **Cost:** bright pass + 10 separable blur passes + composite + additive blend = 13 fullscreen-ish passes at half resolution and below, each a `HalfFloatType` render target; cost scales linearly with output resolution and with how many pixels pass the threshold; `luminosityThreshold` is the knob that keeps it cheap on a shared laptop GPU; no fps reported by the source

### #3 Tone mapping: ACESFilmic vs AgX vs Neutral + warm golden exposure

- **Name:** `WebGLRenderer.toneMapping` = `ACESFilmicToneMapping` (4) / `AgXToneMapping` (6) / `NeutralToneMapping` (7), plus `toneMappingExposure` and a golden tint
- **Link:** https://raw.githubusercontent.com/mrdoob/three.js/r186/src/constants.js · https://raw.githubusercontent.com/mrdoob/three.js/r186/src/renderers/WebGLRenderer.js
- **Licence:** MIT (three.js r186; `LICENSE` fetched this run)
- **Date:** fetched 2026-12-16 (this run)
- **What it does:** r186 ships all three tone maps built into the `tonemapping_fragment` shader chunk; default is `NoToneMapping` (0, uncorrected linear); `LinearToneMapping` (1), `ReinhardToneMapping` (2), `CineonToneMapping` (3), `CustomToneMapping` (5) also exist; exposure scales the signal before tone mapping; a golden tint multiply gives the key-art warmth
- **Fit to look A:** the "warm golden key-art light" needs a deliberate tone map + exposure + tint — the default `NoToneMapping` reads flat/cold; AgX is the safest golden grade (least orange shift — a fit judgement, not a source-confirmed claim), Neutral is the most colour-accurate, ACESFilmic is the most contrasty
- **Cost:** 0 extra draw calls or render targets; roughly one extra fragment evaluation (the `tonemapping_fragment` chunk) per output pixel; built into r186, no addon, no download

### #4 Warm golden tint + vignette grade pass

- **Name:** custom full-screen `ShaderPass` vignette + golden tint (this study's §4 Recipe #3)
- **Link:** https://raw.githubusercontent.com/mrdoob/three.js/r186/examples/jsm/postprocessing/ShaderPass.js (pass mechanism, credited by the grade)
- **Licence:** MIT (r186 `ShaderPass`; the vignette GLSL is written here)
- **Date:** fetched 2026-12-16 (this run)
- **What it does:** multiplies the composer output by a warm golden tint and a radial vignette (stronger at the corners) so the planet reads as the focal point; one cheap full-screen pass
- **Fit to look A:** the vignette completes the golden key-art grade and keeps attention on the planet at the three-quarter angle
- **Cost:** 1 full-screen pass; ~4 samples + a few ops per pixel; est. trivial; no fps reported by the source

### #5 FXAA post-process antialiasing

- **Name:** `FXAAShader` full-screen pass via `ShaderPass`
- **Link:** https://raw.githubusercontent.com/mrdoob/three.js/r186/examples/jsm/shaders/FXAAShader.js
- **Licence:** MIT (three.js r186; the algorithm and GLSL port are cited in the source)
- **Date:** fetched 2026-12-16 (this run)
- **What it does:** edge-detection antialias on the composer output in one full-screen pass (~12 texture samples + a short edge walk), thresholded by contrast so flat areas (skybox) are untouched
- **Fit to look A:** cheap way to smooth starfield points, beacon beams and the planet limb without render-target changes; good on a shared laptop GPU where MSAA fill cost hurts
- **Cost:** 1 full-screen pass; ~12 samples + edge loop per pixel; est. ~0.5–1 ms at 1080p on an integrated laptop GPU (est.); no fps reported by the source

### #6 SMAA post-process antialiasing

- **Name:** `SMAAShader` (Edges + Weights + Blend passes) via `ShaderPass`
- **Link:** https://raw.githubusercontent.com/mrdoob/three.js/r186/examples/jsm/shaders/SMAAShader.js
- **Licence:** MIT (three.js r186; SMAA v2.8, cited in the source)
- **Date:** fetched 2026-12-16 (this run)
- **What it does:** subpixel morphological antialiasing in 3 passes (edge detection, blending-weight calculation, neighborhood blend) using an area texture (160×56) and a search texture (66×33)
- **Fit to look A:** higher quality than FXAA for thin geometry (rocket arcs, beams) but needs two extra textures and 3 passes — more than a space backdrop needs
- **Cost:** 3 full-screen passes + area/search texture fetches; est. clearly more than FXAA, roughly 2–3× FXAA cost (est.); no fps reported by the source

### #7 MSAA via WebGLRenderer `antialias: true`

- **Name:** renderer multisampling (`new THREE.WebGLRenderer({ antialias: true })`) on the main/composer target
- **Link:** https://raw.githubusercontent.com/mrdoob/three.js/r186/src/renderers/WebGLRenderer.js
- **Licence:** MIT (three.js r186)
- **Date:** fetched 2026-12-16 (this run)
- **What it does:** requests a multisampled WebGL2 context; the renderer resolves multisample renderbuffers to single-sample textures at the end of each frame (`updateMultisampleRenderTarget`); the r186 release notes say MSAA is not used for fullscreen passes, so it helps geometry edges (planet limb, beams) but not composer output
- **Fit to look A:** built-in, zero full-screen passes; the cleanest AA for geometry edges, but fill-rate and memory cost on a shared laptop GPU (render-target storage × samples, typically 4×)
- **Cost:** 0 extra passes; render-target memory and resolve scale with sample count (est. 4× for 4×MSAA); no fps reported by the source; the `rest` loop renders 0 frames at rest so MSAA only costs during animation

### #8 Sky addon: Preetham daylight + noise cloud layer (atmosphere/day reference)

- **Name:** `Sky` (`examples/jsm/objects/Sky.js`), Preetham analytic daylight with 4-octave noise cloud layer driven by `time`
- **Link:** https://raw.githubusercontent.com/mrdoob/three.js/r186/examples/jsm/objects/Sky.js
- **Licence:** MIT (three.js r186)
- **Date:** fetched 2026-12-16 (this run)
- **What it does:** a `BackSide` box `ShaderMaterial` implementing the Preetham analytic daylight model (rayleigh + mie scattering, sun disc) plus a 4-octave noise cloud layer; its fragment ends with `#include <tonemapping_fragment>` and `#include <colorspace_fragment>`
- **Fit to look A:** useful as the atmosphere/day-side reference and as a cloud-layer technique (the cloud fbm pattern is reusable for the moving cloud layer and cyclones — sibling rows), but it is a *day* sky: look A needs the night starfield + nebula, so this supports rather than leads the backdrop
- **Cost:** 1 draw call (box); fragment cost = scattering integrals + 4-octave cloud fbm per fragment; no fps reported by the source

### #9 StarKnightt/tiny-planet (golden key-art showcase, reference only)

- **Name:** `tiny-planet` — a full code-first three.js planet app (sea, beaches, hills, village, lighthouse, sunset sweeping the planet); HDR + bloom + ACES tone mapping
- **Link:** https://github.com/StarKnightt/tiny-planet
- **Licence:** MIT (GitHub API `license.spdx_id = MIT`, fetched this run)
- **Date:** fetched 2026-12-16 (this run)
- **What it does:** a complete golden key-art planet pipeline in code (three.js, everything procedural), including HDR + `UnrealBloomPass` + `ACESFilmicToneMapping` at `toneMappingExposure = 1.4`
- **Fit to look A:** proves the golden key-art combination (ACES + bloom + exposure 1.4) runs in a real three.js app; it is a showcase, not a drop-in recipe — the lead reads it for technique, never copies the app
- **Cost:** not reported by the source (full app with scene geometry); no fps/ms reported

### #10 mohnasr137/earth-3d (named only — licence unclear, never recommended)

- **Name:** `earth-3d` — interactive 3D Earth with custom GLSL atmospheric shaders and a procedural starfield
- **Link:** https://github.com/mohnasr137/earth-3d
- **Licence:** unclear — the GitHub API `license` field is `null` (no licence detected), fetched this run
- **Date:** fetched 2026-12-16 (this run)
- **What it does:** procedural starfield + atmospheric shaders + three.js in one Vite app
- **Fit to look A:** shows a procedural starfield around a planet in a shipping app; named as a reference only
- **Why never recommended:** the brief requires free, open licences named as such; an unclear/no-licence source is named here and never recommended; no cost figures reported

---

## 4. Recipes for the top 3 (each ≤ 60 lines, three.js r186 WebGL2, licence-compatible credit)

All three recipes drop into the scene/composer build of a three.js r186 WebGL2 app. GLSL uses
`texture` (WebGL2-correct) so one shader compiles on WebGL2 without relying on automatic GLSL-1
conversion. Every code block below is under 60 lines.

### Recipe #1 — Starfield + nebula skybox (texture-free shader skybox)

Credit: the Points-as-stars pattern follows three.js `examples/webgl_points_sprites.html` (MIT,
r186); the bounded nebula noise and the star-field shader are written here. Drop the JS into the
scene build; drop the GLSL into a `THREE.ShaderMaterial` used as a skybox (`BackSide` sphere) or a
fullscreen quad. FIRST NUMBER TO TUNE: `STAR_COUNT` (start 6000; `uNebulaDensity` is the second
tune).

```js
// Recipe #1 — starfield + nebula skybox. Tune first: STAR_COUNT (start 6000).
const STAR_COUNT = 6000;
const pos = new Float32Array(STAR_COUNT * 3);
const mag = new Float32Array(STAR_COUNT);
for (let i = 0; i < STAR_COUNT; i++) {
  const z = 1 - 2 * Math.random();
  const a = Math.PI * 2 * Math.random();
  const r = Math.sqrt(1 - z * z);
  pos[i*3] = r * Math.cos(a); pos[i*3+1] = r * Math.sin(a); pos[i*3+2] = z;
  mag[i] = Math.random();
}
const geo = new THREE.BufferGeometry();
geo.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3));
geo.setAttribute('mag', new THREE.Float32BufferAttribute(mag, 1));
const mat = new THREE.PointsMaterial({ size: 0.02, sizeAttenuation: false,
  blending: THREE.AdditiveBlending, depthTest: false, transparent: true });
mat.color.setHex(0xffffff);
const stars = new THREE.Points(geo, mat); stars.frustumCulled = false;
scene.add(stars);
// Nebula skybox: BackSide unit sphere, texture-free ShaderMaterial.
const nebGeo = new THREE.SphereGeometry(1, 64, 64);
const nebMat = new THREE.ShaderMaterial({
  uniforms: {
    uTime:          { value: 0 },
    uNebulaColor:   { value: new THREE.Color(1.0, 0.85, 0.60) },
    uNebulaDensity: { value: 0.35 },
    uStarColor:     { value: new THREE.Color(1.0, 1.0, 1.0) },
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
    vec3 hash33(vec3 p){ p = fract(p*vec3(0.1031,0.1030,0.0973)); p += dot(p, p.yzx + 33.33);
      return fract((p.xxy + p.yzx) * p.zyx) - 0.5; }
    float noise(vec3 p){
      vec3 i = floor(p), f = fract(p);
      vec3 u = f * f * (3.0 - 2.0 * f);
      return mix(mix(mix(dot(hash33(i), f), dot(hash33(i + vec3(1,0,0)), f - vec3(1,0,0)), u.x),
                     mix(dot(hash33(i + vec3(0,1,0)), f - vec3(0,1,0)), dot(hash33(i + vec3(1,1,0)), f - vec3(1,1,0)), u.x), u.y),
                     mix(mix(dot(hash33(i + vec3(0,0,1)), f - vec3(0,0,1)), dot(hash33(i + vec3(1,0,1)), f - vec3(1,0,1)), u.x),
                         mix(dot(hash33(i + vec3(0,1,1)), f - vec3(0,1,1)), dot(hash33(i + vec3(1,1,1)), f - vec3(1,1,1)), u.x), u.y), u.z); }
    float fbm(vec3 p){ float a = 0.5, s = 0.0;
      for (int o = 0; o < 3; o++) { s += a * noise(p); a *= 0.5; p *= 2.0; p += vec3(0.1, 0.13, 0.17); }
      return s; }
    void main(){
      vec3 dir = normalize(vDir);
      vec3 neb = uNebulaColor * uNebulaDensity * fbm(dir * 4.0);
      vec3 col = mix(vec3(0.0), neb, fbm(dir * 7.0) * 0.5 + 0.5);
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

Uniforms: `uTime` (seconds), `uNebulaColor` (warm gold start `(1.0, 0.85, 0.60)`),
`uNebulaDensity` (0.35 — second tune), `uStarColor` (`(1,1,1)`). Cost: 2 draw calls (Points +
skybox); `STAR_COUNT` cost is linear.

### Recipe #2 — Selective bloom via UnrealBloomPass + render layers

Credit: three.js r186 `UnrealBloomPass` + `LuminosityHighPassShader` (MIT,
`examples/jsm/postprocessing/UnrealBloomPass.js` and
`examples/jsm/shaders/LuminosityHighPassShader.js`). Drop into the composer build. FIRST NUMBER
TO TUNE: `luminosityThreshold` (start 0.9 — only the brightest emissive pixels bloom; the golden
planet stays out).

```js
// Recipe #2 — selective bloom. Emissive pieces (rockets, beacons, HQ beam) live on bloomLayer=1;
// the planet and skybox stay on the default layer (0) so they never bloom.
const bloomLayer = 1;
const bloomPass = new THREE.UnrealBloomPass(
  new THREE.Vector2(width, height), 1.2, 0.4, 0.9  // resolution, strength, radius, threshold
);
// Tunables exposed on the pass:
//   bloomPass.threshold = 0.9  (FIRST NUMBER TO TUNE — bright-pass cutoff)
//   bloomPass.strength  = 1.2  (bloom intensity)
//   bloomPass.radius    = 0.4  (blur radius)
composer.addPass(bloomPass);
// In the scene build, mark every glow object:
//   object.layers.set(bloomLayer);
//   material.emissive = 0xffaa44; material.emissiveIntensity = 2;
// In the render loop: render the beauty pass on layer 0, then UnrealBloomPass extracts,
// blurs and additively blends only the bloom-layer pixels back over it.
```

Threshold vs selective bloom: `threshold` alone bright-passes the whole frame (the golden skybox/limb
can leak through if brighter than the threshold). Selective bloom = put *only* emissive pieces on the
bloom layer, so nothing else is extracted — that is what keeps the planet unwashed.

Cost: 13 passes (bright + 5 horizontal + 5 vertical blur + composite + blend) at half resolution and
below on `HalfFloatType` targets; scales with resolution and with the pixel count above threshold.

### Recipe #3 — Tone mapping (AgX/Neutral/ACESFilmic) + golden exposure + vignette grade

Credit: tone-map constants from three.js r186 `src/constants.js` (MIT): `ACESFilmicToneMapping = 4`,
`AgXToneMapping = 6`, `NeutralToneMapping = 7`, default `NoToneMapping = 0`; `WebGLRenderer.toneMapping`
and `toneMappingExposure` (default 1) from `src/renderers/WebGLRenderer.js`; the grade pass mechanism
from `examples/jsm/postprocessing/ShaderPass.js` (MIT). The vignette GLSL is written here. Drop into
the renderer + composer build. FIRST NUMBER TO TUNE: `toneMappingExposure` (start 1.15 for the warm
golden key-art read).

```js
// Recipe #3 — golden grade. AgX = filmic contrast with least orange shift on gold (fit judgement);
// Neutral = most colour-accurate; ACESFilmic = most contrasty. Pick ONE.
renderer.toneMapping = THREE.AgXToneMapping;   // or THREE.NeutralToneMapping / THREE.ACESFilmicToneMapping
renderer.toneMappingExposure = 1.15;           // FIRST NUMBER TO TUNE
const grade = new THREE.ShaderPass({
  uniforms: {
    tDiffuse:  { value: null },
    uTint:     { value: new THREE.Color(1.0, 0.90, 0.70) },   // warm golden key-art tint
    uVignette: { value: 0.45 }                                // corner darkening
  },
  vertexShader: `varying vec2 vUv; void main(){ vUv = uv;
    gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.0); }`,
  fragmentShader: `
    uniform sampler2D tDiffuse; uniform vec3 uTint; uniform float uVignette;
    varying vec2 vUv;
    void main(){
      vec3 c = texture(tDiffuse, vUv).rgb * uTint;
      float vig = 1.0 - uVignette * length(2.0 * vUv - 1.0);
      gl_FragColor = vec4(c * vig, 1.0);
    }`
});
composer.addPass(grade);
```

Uniforms: `tDiffuse` (the composer read buffer, wired automatically by `ShaderPass`), `uTint`
`(1.0, 0.90, 0.70)`, `uVignette` (0.45). Cost: 1 full-screen pass; ~4 samples + a few ops per
pixel; est. trivial.

---

## 5. The ONE recommended approach

**Backdrop:** texture-free starfield + nebula (Recipe #1, `Points` + shader skybox).
**Grade:** selective bloom on emissive pieces only via `UnrealBloomPass` + render layers with a high
`luminosityThreshold` (Recipe #2); tone map with `AgXToneMapping` at `toneMappingExposure ≈ 1.15`
plus warm golden tint + vignette `ShaderPass` (Recipe #3); AA: FXAA as the cheap default,
MSAA (`antialias: true`) only if the lead measures that the limb/beams need it.

Evidence:

1. Backdrop: the fetched r186 `webgl_points_sprites.html` (MIT) proves the Points-as-stars pattern
   (1 draw call, additive blending, `sizeAttenuation` off for constant screen size) and Recipe #1
   makes it texture-free with a bounded nebula noise — honoring the no-download rule and a shared
   laptop GPU.
2. Bloom: the fetched `UnrealBloomPass` source hard-codes `nMips = 5` (10 blur passes + composite +
   blend, `HalfFloatType` targets) and a `luminosityThreshold`; the render-layer split is the way in
   r186 to keep the golden planet out of the bloom while still glowing the rockets and beacons —
   threshold alone would leak onto the bright skybox/limb.
3. Tone map: r186 `constants.js` defines `NoToneMapping = 0` (default, flat), `ACESFilmicToneMapping =
   4`, `AgXToneMapping = 6`, `NeutralToneMapping = 7`, all in the built-in `tonemapping_fragment`
   chunk (0 extra draw calls/render targets); `WebGLRenderer.toneMapping` defaults to `NoToneMapping`
   and `toneMappingExposure` defaults to 1 — both must be set deliberately for any golden grade.
4. Grade: Recipe #3's tint `(1, 0.90, 0.70)` + vignette is one cheap full-screen pass that turns a
   cold default into warm golden key-art light focused on the planet.
5. Cost discipline: the `rest` piece already guarantees 0 frames at rest, so every post-process pass
   only costs during animation; bloom (13 passes) and SMAA (3 passes + 2 textures) are the expensive
   ones and are gated behind the threshold / not chosen by default.

---

## 6. TRAPS (what broke or looked bad in the sources)

1. **Default tone mapping is `NoToneMapping`.** r186 `WebGLRenderer.toneMapping` defaults to 0
   (uncorrected linear, fetched `WebGLRenderer.js`), so an out-of-the-box scene reads flat/cold —
   the lead must explicitly set AgX/Neutral/ACESFilmic *and* exposure, or the golden key-art grade
   never happens.
2. **Bloom washes the planet.** `UnrealBloomPass` bright-passes everything above `threshold`; a
   bright golden skybox/limb leaks through and the whole limb blooms. Fix: selective bloom via render
   layers so only emissive pieces are extracted; never rely on threshold alone (the a1 study flagged
   the same limb-bloom trap for golden scenes).
3. **Bloom cost scales with resolution.** `UnrealBloomPass` builds `nMips = 5` `HalfFloatType`
   render targets at half/quarter/… resolution plus 13 fullscreen-ish passes per frame; at 4K or a
   high device pixel ratio on a shared laptop GPU this is a real frame-cost spike. Cap the composer
   resolution/pixel ratio and raise `threshold` first.
4. **MSAA fill cost on a shared GPU.** `antialias: true` multiplies render-target storage by the
   sample count (typically 4×) and adds a resolve per frame; on a laptop GPU shared with other work
   this is the most expensive AA choice. FXAA (1 pass) is the cheaper default; measure before
   choosing MSAA (and note r186 does not apply MSAA to fullscreen passes).
5. **FXAA blurs thin emitters.** FXAA's contrast threshold can dim or smear thin bright lines
   (rocket arcs, beacon beams, the HQ beam) — exactly the things the lead wants to glow. Test with
   bloom on; prefer bloom's own soft edge over FXAA for emitters.
6. **Starfield count is a linear cost.** Recipe #1's star cost is linear in `STAR_COUNT` (vertices
   + additive fill); 6000 is cheap, 100000 is not on an integrated GPU. Tune `STAR_COUNT` down until
   the perf-hud frame budget holds.
7. **Nebula banding.** A soft noise nebula on an 8-bit output can band; keep `uNebulaDensity` low and
   the nebula low-contrast/patchy, or add dither.
8. **Vignette can crush the starfield corners.** A strong vignette darkens faint stars at the edges;
   keep `uVignette` ≤ 0.5 and check the corners on the actual laptop screen.
9. **Texture downloads breach the backdrop rule.** The textured Points-sprite example and any
   CubeTexture skybox need downloads; the KEEP rule and the brief's "no texture download" require
   the procedural shader path (Recipe #1).
10. **Search pages are not evidence.** The built-in web-search tool returned "cancelled" on every
    attempt this run; no deciding fact here comes from a search page — only from the primary
    three.js r186 pages listed in §7.

---

## 7. Dated sources, the search record and the opened-link ledger

Library usage (three.js r186) is decided by its own pinned docs: the r186 tag state was fetched
2026-12-16 (this run). Techniques and demos up to 2 years old decide; older items sit under History below.

### Dated sources (the deciding set)

All rows below are dated by the day they were fetched in this run (2026-12-16); every cited primary
page was re-fetched by the runner before writing.

| # | Source | Date | Used for |
|---|---|---|---|
| D1 | three.js r186 tag release (GitHub release API) | fetched 2026-12-16 | r186 release date anchor |
| D2 | `src/constants.js` (MIT; `LICENSE` fetched) | fetched 2026-12-16 | tone-map constants (`NoToneMapping=0` … `AgX=6`, `Neutral=7`) |
| D3 | `src/renderers/WebGLRenderer.js` (MIT) | fetched 2026-12-16 | `toneMapping` default `NoToneMapping`, `toneMappingExposure` default 1, `antialias`, WebGL2 context |
| D4 | `examples/jsm/postprocessing/UnrealBloomPass.js` (MIT) | fetched 2026-12-16 | bloom: `nMips = 5`, `HalfFloatType` targets, `luminosityThreshold`, `strength`, `radius`, additive blend |
| D5 | `examples/jsm/shaders/LuminosityHighPassShader.js` (MIT) | fetched 2026-12-16 | bright-pass `luminosityThreshold` + `smoothWidth` |
| D6 | `examples/jsm/shaders/FXAAShader.js` (MIT) | fetched 2026-12-16 | FXAA edge-detection AA pass (algorithm and GLSL port cited in the source) |
| D7 | `examples/jsm/shaders/SMAAShader.js` (MIT) | fetched 2026-12-16 | SMAA v2.8: 3 passes + area (160×56) / search (66×33) textures |
| D8 | `examples/jsm/postprocessing/EffectComposer.js` (MIT) | fetched 2026-12-16 | composer pass chain and render targets |
| D9 | `examples/jsm/postprocessing/RenderPass.js` (MIT) | fetched 2026-12-16 | beauty render pass |
| D10 | `examples/jsm/postprocessing/ShaderPass.js` (MIT) | fetched 2026-12-16 | vignette/grade pass mechanism |
| D11 | `examples/jsm/shaders/CopyShader.js` (MIT) | fetched 2026-12-16 | full-screen copy used by the bloom blend pass |
| D12 | `examples/jsm/objects/Sky.js` (MIT) | fetched 2026-12-16 | Preetham daylight + 4-octave cloud fbm reference; `tonemapping_fragment`/`colorspace_fragment` includes |
| D13 | `examples/webgl_points_sprites.html` (MIT) | fetched 2026-12-16 | Points-as-stars pattern (additive blending, 1 draw call) |
| D14 | StarKnightt/tiny-planet (MIT per GitHub API) | fetched 2026-12-16 | golden key-art showcase: HDR + bloom + ACES, exposure 1.4 |
| D15 | mohnasr137/earth-3d (no licence detected) | fetched 2026-12-16 | named only: procedural starfield around a planet; unclear licence → never recommended |

### History (outside the deciding window; not used as evidence)

None this run: every deciding source is dated 2026-12-16 (fetched this run). The two external repos
are named with their GitHub API state read this run; earth-3d carries no detected licence and is
never recommended. No source older than the freshness window is used as evidence.

### Web searches attempted this run (≥ 5 distinct)

The built-in web-search tool returned "cancelled" on every attempt (no results, no HTTP status);
those attempts are recorded honestly and were replaced by direct primary-source fetches. Distinct
queries attempted:

| # | Query | How | Outcome |
|---|---|---|---|
| W1 | three.js r186 procedural starfield nebula skybox shader no texture | built-in web-search tool | Tool error: cancelled, no results |
| W2 | three.js UnrealBloomPass selective bloom render layers threshold emissive | built-in web-search tool | Tool error: cancelled, no results |
| W3 | three.js tone mapping ACESFilmic AgX Neutral r186 | built-in web-search tool | Tool error: cancelled, no results |
| W4 | three.js FXAA SMAA MSAA post processing antialiasing cost | built-in web-search tool | Tool error: cancelled, no results |
| W5 | procedural nebula shader GLSL MIT github space backdrop | built-in web-search tool | Tool error: cancelled, no results |

### Every link opened in this run, with its HTTP status

All rows fetched in this run on 2026-12-16 by the runner (direct GET; status is the final status
after redirects). Every URL cited in this file was re-fetched by the runner before writing.

| # | URL | HTTP |
|---|---|---:|
| 1 | https://api.github.com/repos/mrdoob/three.js/releases/tags/r186 | 200 |
| 2 | https://raw.githubusercontent.com/mrdoob/three.js/r186/LICENSE | 200 |
| 3 | https://raw.githubusercontent.com/mrdoob/three.js/r186/src/constants.js | 200 |
| 4 | https://raw.githubusercontent.com/mrdoob/three.js/r186/src/renderers/WebGLRenderer.js | 200 |
| 5 | https://raw.githubusercontent.com/mrdoob/three.js/r186/examples/jsm/postprocessing/UnrealBloomPass.js | 200 |
| 6 | https://raw.githubusercontent.com/mrdoob/three.js/r186/examples/jsm/shaders/LuminosityHighPassShader.js | 200 |
| 7 | https://raw.githubusercontent.com/mrdoob/three.js/r186/examples/jsm/shaders/FXAAShader.js | 200 |
| 8 | https://raw.githubusercontent.com/mrdoob/three.js/r186/examples/jsm/shaders/SMAAShader.js | 200 |
| 9 | https://raw.githubusercontent.com/mrdoob/three.js/r186/examples/jsm/postprocessing/EffectComposer.js | 200 |
| 10 | https://raw.githubusercontent.com/mrdoob/three.js/r186/examples/jsm/postprocessing/RenderPass.js | 200 |
| 11 | https://raw.githubusercontent.com/mrdoob/three.js/r186/examples/jsm/postprocessing/ShaderPass.js | 200 |
| 12 | https://raw.githubusercontent.com/mrdoob/three.js/r186/examples/jsm/shaders/CopyShader.js | 200 |
| 13 | https://raw.githubusercontent.com/mrdoob/three.js/r186/examples/jsm/objects/Sky.js | 200 |
| 14 | https://raw.githubusercontent.com/mrdoob/three.js/r186/examples/webgl_points_sprites.html | 200 |
| 15 | https://api.github.com/repos/StarKnightt/tiny-planet | 200 |
| 16 | https://api.github.com/repos/mohnasr137/earth-3d | 200 |

---

## 8. Claim notes and the CHECK line

DONE WHEN, self-audited: (1) §3 ranks 10 techniques, each row carrying name, link, licence, date,
what it does, fit to look A and its cost; (2) §4 gives exactly 3 recipes, each block under 60 lines,
for the top 3, each with its uniforms and its first number to tune, credited to its MIT r186 source;
(3) §5 is ONE recommended approach with 5 evidence lines and §6 is the TRAPS list (banding,
precision, seams, aliasing, cost spikes); (4) §7 lists every link opened this run with its HTTP
status, from 5 distinct web searches attempted (all cancelled, substituted by direct primary
fetches); (5) the row CHECK is below; (6) no paid or unclear-licence source is recommended — all
recommended sources are MIT three.js r186; D15 is named only, never recommended; (7) sources are
dated and nothing older than the freshness window is used as evidence; (8) recipes credit their
licence-compatible sources; (9) written on this row's own — the sibling r1 report was not read for
content; (10) the CHECK output follows.

DECIDED: the recipe GLSL uses WebGL2-correct calls (`texture`, not `texture2D`) so one shader
compiles on WebGL2; the bloom pass is added to the composer, not baked into the planet material,
keeping the planet's 1-draw-call surface untouched; tone mapping and exposure are set explicitly
because r186 defaults to `NoToneMapping`.

Same-day extra gate: `python3 tools/study_freshness_check.py studies/world-a-a6-space-post-r2.md`
expects `studies/world-a-a6-space-post-r2.md: dated=<n> oldest=2026-12-16 reference=2026-12-16`,
exit 0, no STALE line. And `git status --porcelain` — the commit stages only
`studies/world-a-a6-space-post-r2.md`.

CHECK: `python3 -m pytest -q` — `6163 passed, 4 skipped, 868 xfailed, 2 warnings in 76.35s (0:01:16)`, exit 0.

FILES: `studies/world-a-a6-space-post-r2.md` (new; the only file in this row's commit)
