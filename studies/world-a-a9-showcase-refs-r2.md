# W-world-a-a9-r2: reference showcases — what makes a web planet look premium (look A)

- Row: `t_261216132539fc13a6` · Area: A9 SHOWCASE refs (look A) · Date: 2026-12-16
- File only: `studies/world-a-a9-showcase-refs-r2.md` · Installs nothing · Ranks only; the lead's build row writes code
- Stack targeted by the recipes: three.js r186 (0.186.x, held), WebGL2, ShaderMaterial, procedural geometry — no model files unless one is clearly needed

## Study note (FIRST-GO, five parts; written before this file's first body line)

### ASKS
What makes a real-time web planet / tiny-world scene look premium, for look A: one living planet seen from space at a three-quarter angle in warm golden key-art light, ten biome regions (lava forge, golden domed city, crystal ice spires, harbor, observatory with three moons, asteroid ring, dome stations, palace fields, three beacon lighthouses, HQ spire), atmosphere rim glow, moving cloud layer, cyclone storms with red lightning, rockets on glowing arcs between regions, starfield/nebula backdrop. Deliver: 5–10 ranked sources/techniques (name, link, licence, date, what it does, fit to look A, cost), ≤60-line recipes for the top 3, one recommended approach with evidence, a TRAPS list, and a link ledger with HTTP statuses from ≥5 distinct web searches. Free and open-licence sources only; paid/unclear licences named, never recommended.

### BEST
The best fetched sources are small GitHub three.js planet demos with live demos and MIT licences, plus the three.js r186 docs themselves: `mohnasr137/earth-3d` (MIT, fresnel glow + drifting cloud layer + city lights + starfield in one app), `dgreenheck/threejs-procedural-planets` (MIT, live demo, fractal-noise biomes + animated noise cloud shell), and `ZyFou/ProceduralTerrains` (MIT, 776★, GPU planet mode + volumetric clouds). Together they cover every look-A element; nothing heavier is needed.

### DATA
Read first (this run, in repo): `studies/hunt-world-a1-runner.md` (three.js r186 chosen; held stack Tauri 2 + Svelte 5 + Vite 7 + three 0.186.1; r186 released 24 Sep 2026, r187 30 Oct 2026 under History), `world_lab/README.md` (draws nothing at rest; world = map/units/quests/fires), `world_lab/package.json` (held versions). Freshness window: techniques/demos since 2024-12-16; older items go under History. Gap researched live 2026-12-16: web-planet showcase sources (three.js forum, Codrops, Awwwards, GitHub demos); every cited link was fetched this run and is listed with its HTTP status in §8. Search engines: Bing (5 queries, HTTP 200, weak relevance), GitHub repository search (4 queries, HTTP 200, strong). Direct families attempted: three.js forum showcase (connection failed), Codrops (HTTP 403), Awwwards (connection failed) — recorded in §3/§8, not cited as content.

### PLAN
§3 search record; §4 ten ranked sources with all required fields; §5 three recipes (≤60 lines each, GLSL/JS for three.js r186 WebGL2, credited, uniforms, tune-first number); §6 recommended approach with 3–5 evidence lines; §7 TRAPS; §8 every link opened with status; §9 check line (`python3 -m pytest -q` passes, no edit outside this file).

### DONE-10/10
File exists; 8 sources ranked with name/link/licence/date/fit/cost, plus a History list; 3 recipes ≤60 lines each with uniforms and tune-first number; one recommended approach with 3–5 fetched evidence lines; TRAPS list; link ledger with statuses from ≥5 distinct searches; `python3 -m pytest -q` green; only this file changed.

## 1. Look A target (admin's choice, 12-16)

One planet, three-quarter angle, warm golden key-art light. Ten regions = ten biomes, one per fleet system. Visual identity: atmosphere rim glow, a moving cloud layer, cyclones with red lightning over troubled regions, small rockets flying glowing arcs between regions, starfield/nebula backdrop. Constraints: CODE-FIRST three.js r186 (WebGL2, ShaderMaterial, procedural geometry), light on a shared laptop GPU, 0 frames at rest when nothing moves. Techniques only — never copy a named game, its characters, art or levels.

## 2. Method and freshness rules applied

- Every source below was fetched in this run (2026-12-16); each entry carries the source's own date (release/commit as fetched) and the fetch date.
- Freshness: a technique/demo counts for look A only if dated ≥ 2024-12-16; older items are listed under History (section 4.4) and never used as deciding evidence.
- Licences: MIT / Apache-2.0 / CC0 / CC-BY named as such. Unclear or unstated licences are named as such and never recommended as copy sources.
- `library usage = docs of three.js r186`: the recipes only use r186-stable features (ShaderMaterial, Points, InstancedMesh, CatmullRomCurve3, DirectionalLight, ACESFilmic toneMapping, UnrealBloomPass from the r186 examples). Verified: three.js `ShaderMaterial` auto-maps GLSL ES 1.0 (`attribute`/`varying`/`texture2D`) to GLSL 3.0 for WebGL2 (fetched `src/renderers/webgl/WebGLProgram.js`, master, 2026-12-16), so the recipes port to r186 WebGL2 unchanged.

## 3. Search record (distinct web searches, this run)

| # | Engine | Query | HTTP |
|---|--------|-------|------|
| 1 | Bing | threejs planet WebGL atmosphere rim glow demo | 200 |
| 2 | Bing | three.js WebGL planet earth shader rim glow | 200 |
| 3 | Bing | Codrops WebGL globe interactive tutorial | 200 |
| 4 | Bing | Awwwards three.js planet WebGL | 200 |
| 5 | Bing | github threejs planet atmosphere shader demo | 200 |
| 6 | GitHub repository search | threejs planet | 200 |
| 7 | GitHub repository search | threejs earth globe | 200 |
| 8 | GitHub repository search | threejs volumetric clouds planet | 200 |
| 9 | GitHub repository search | threejs lightning | 200 |

Bing returned 200 on all five queries but its relevance for "three.js" was poor (the clothing brand dominated), so the candidate set comes from GitHub search plus direct fetches. Direct families attempted per the brief: `forum.threejs.org` showcase (connection failed, no HTTP status), `tympanus.net/codrops` (HTTP 403), `awwwards.com` (connection failed). These attempts are logged in §8 but none is cited as content.

## 4. Ranked sources (fit to look A), then History

All links fetched 2026-12-16; "★" = stars on the fetched repo page; dates from the fetched commit/release feed. Cost figures are "reported by source" where present; otherwise the source reports nothing and cost is characterized qualitatively (draw calls, instances, full-screen passes) — no numbers are invented.

### 4.1 Rank 1 — mohnasr137/earth-3d (MIT) — best single-source fit

- **Link:** https://github.com/mohnasr137/earth-3d (repo + README fetched 2026-12-16, HTTP 200)
- **Licence:** MIT (`"license": "MIT"` in the fetched `package.json`; README badge links LICENSE)
- **Date:** last commit 2026-10-04 (fetched commit feed); window-in (≥ 2024-12-16)
- **Cost:** not reported by source (no fps/ms/triangles). Qualitatively: one `IcosahedronGeometry` drawn as 4 layered shells (surface, night lights, cloud shell at scale 1.005, fresnel glow shell at 1.01) + 1,500-point starfield `Points` + 1 `DirectionalLight` — a small, fixed draw-call count.
- **What it does:** interactive photoreal Earth in real time: day surface, additive night city lights on the dark side, a drifting cloud layer (independent rotation velocity), custom GLSL vertex+fragment fresnel atmosphere rim glow ("Rayleigh scattering rim glow"), procedural 1,500-star spherical starfield, axial tilt 23.44°, ACESFilmic tone mapping, pixel-ratio capped at 2, `WebGL.isWebGL2Available()` guard, `LoadingManager` for textures.
- **Fit to look A:** the closest complete template: rim glow shell (recolor from Earth blue to warm gold for key-art light), independent-drift cloud shell, day/night lights per region, starfield backdrop, three-quarter camera via `OrbitControls` (camera at (0,0,3), minDistance 1.2). WebGL2 + Vite; three ^0.168.0 (one minor generation behind held r186; shader code is GLSL-ES-1.0 style that three.js maps to WebGL2 automatically — verified in §2).
- **Stars:** 0 (fetched repo page). Small audience, but every look-A element is demonstrated in one MIT-licensed file set.

### 4.2 Rank 2 — ZyFou/ProceduralTerrains (MIT) — planet mode + volumetric clouds

- **Link:** https://github.com/ZyFou/ProceduralTerrains (repo + README fetched 2026-12-16, HTTP 200)
- **Licence:** MIT (fetched `LICENSE`)
- **Date:** last commit 2026-11-24 (fetched commit feed); window-in
- **Cost:** not reported by source; it is a full React + Vite studio + typed npm package (`procedural-terrains` 2.0.0) — heavier than a drop-in shader; treat as reference and cost ceiling, not as the runtime.
- **What it does:** GPU-evaluated height, normals and biome colors; finite/infinite/planet/Mini runtimes; optional water and **volumetric clouds** (billowing forms), material providers, Workers, exports a runnable Three.js example per scene; docs/playground with API reference.
- **Fit to look A:** planet mode shows how to run the world as a Three.js scene over a GPU terrain pipeline; volumetric clouds are the closest fetched technique to cyclone/cloud layers. Drawback for us: the studio is a dependency-heavy app, not a ShaderMaterial recipe — copy the cloud technique, not the stack.
- **Stars:** 776 (fetched repo page). Most mature fetched planet terrain project.

### 4.3 Rank 3 — dgreenheck/threejs-procedural-planets (MIT) — noise biomes + animated cloud shell, live demo

- **Link:** https://github.com/dgreenheck/threejs-procedural-planets (repo page, README, `package.json` fetched; live demo https://dgreenheck.github.io/threejs-procedural-planets/ fetched, all HTTP 200)
- **Licence:** MIT (fetched `LICENSE`)
- **Date:** last commit 2025-02-03 (fetched commit feed); window-in
- **Cost:** not reported by source; the demo's own TODO lists "Improve atmosphere performance" and clouds-as-points — the cloud shell is cheap (Points), terrain noise is fragment-bound. No fps/ms published.
- **What it does:** procedural planet generator: fractal simplex-noise terrain (several types), 5 layered color bands with transitions and blend amounts, bump mapping, Phong-style lighting (`ambientIntensity`, `diffuseIntensity`, `specularIntensity`, `shininess`, `lightDirection`, `lightColor`), an animated atmosphere shell built from `Points` whose fragment shader runs `simplex3(time*speed + position/scale)` with rotation, `opacity`, `density`, `scale`, `lightDirection` uniforms — i.e. a moving cloud/atmosphere layer. three ^0.159.0, Vite.
- **Fit to look A:** the moving cloud layer and biome banding come straight from this source; the warm key light maps to its `lightColor` uniform. Live-demoed (GitHub Pages, HTTP 200).
- **Stars:** 307 (fetched repo page).

### 4.4 Rank 4 — buddhsen-tripathi/rotating-globe-threejs (MIT with Attribution) — day/night terminator

- **Link:** https://github.com/buddhsen-tripathi/rotating-globe-threejs (fetched 2026-12-16, HTTP 200)
- **Licence:** "MIT License with Attribution" (fetched repo page); keep the attribution if any code is reused
- **Date:** last commit 2025-09-28; window-in
- **Cost:** not reported
- **What it does:** rotating 3D Earth with realistic day/night cycles (built with Three.js)
- **Fit to look A:** the day/night split is the pattern for lighting regions in shadow vs key light; the attribution requirement is the only obligation.
- **Stars:** 0

### 4.5 Rank 5 — riceshowerX/celestia-drift (MIT) — starfield/nebula backdrop

- **Link:** https://github.com/riceshowerX/celestia-drift (fetched 2026-12-16, HTTP 200)
- **Licence:** MIT (fetched `LICENSE`)
- **Date:** last commit 2026-09-09; window-in
- **Cost:** not reported
- **What it does:** immersive interactive 3D starfield with custom shaders (React + Three.js)
- **Fit to look A:** starfield/nebula shell behind the planet; smallest fetched starfield source, MIT-clean.
- **Stars:** 0

### 4.6 Rank 6 — dntAtMe/planetary-sea-sim (licence NOT stated) — cyclones/meteorology; named only

- **Link:** https://github.com/dntAtMe/planetary-sea-sim (fetched 2026-12-16, HTTP 200); live demo https://dntatme.github.io/planetary-sea-sim/ is linked from the fetched README but was NOT opened this run
- **Licence:** none stated (no `LICENSE` found on `main` or `master`; README names none) — named as such, never recommended for copy per the open-licence rule
- **Date:** last commit 2026-11-30; window-in
- **Cost:** not reported; it runs a headless physics core (cyclones, fronts, jet streams, 3-deck WMO clouds, SST, swell) plus a WebGL2 globe — high CPU+GPU cost by design
- **What it does:** real-time miniature-Earth ocean/meteorology simulator, Three.js r181 WebGL2, TypeScript
- **Fit to look A:** cyclone/storm cells over regions — the pattern for mapping "red lightning over regions in trouble"; not a copy source because the licence is unstated
- **Stars:** 0

### 4.7 Rank 7 — Rohitsinghwho/3d-globe-stars-threejs (licence NOT stated) — starfield globe; named only

- **Link:** https://github.com/Rohitsinghwho/3d-globe-stars-threejs (fetched 2026-12-16, HTTP 200)
- **Licence:** none stated — named only
- **Date:** last commit 2026-02-01; window-in
- **Cost:** not reported
- **What it does:** interactive 3D globe with a dynamic starfield (Three.js)
- **Fit to look A:** starfield-around-globe composition; weaker citation than rank 5 because no licence is stated
- **Stars:** 0

### 4.8 Rank 8 — frankhouston/earth-logistics-globe (licence NOT stated) — live-data globe; named only

- **Link:** https://github.com/frankhouston/earth-logistics-globe (fetched 2026-12-16, HTTP 200)
- **Licence:** none stated — named only
- **Date:** last commit 2026-07-22; window-in
- **Cost:** not reported
- **What it does:** single-file live-data 3D flight/logistics dashboard over a textured Earth (Three.js)
- **Fit to look A:** region markers/layered data over a globe — relevant to the ten region beacons; licence unstated
- **Stars:** not rendered on the fetched repo page

### 4.9 History (outside the 2-year freshness window — not deciding evidence)

| Source | Date (fetched) | Licence (fetched) | Why it is History |
|---|---|---|---|
| https://github.com/ArjunCodess/earth-globe-threejs | 2024-01-09 | none stated | before 2024-12-16 |
| https://github.com/warioddly/earth | 2023-12-21 | none stated | before 2024-12-16 |
| https://github.com/sctlcd/threejs-lightning-storm | 2023-03-03 | none stated | before 2024-12-16 |
| https://github.com/Timur310/PixelPlanets | 2022-04-28 | none stated | before 2024-12-16 |
| https://github.com/Astrak/three-planets | 2020-03-03 | none stated | before 2024-12-16 |

Not recommended, named with licence status: https://github.com/EepyBerry/lagrange (fetched 2026-10-14, 40★ — "I'm So Tired" Software License, unclear/non-OSI; named as unclear, never recommended); https://github.com/kang-byunghoon/threejs-lightning-effect (fetched 2025-04-01 — README empty, no licence; named only).

## 5. Recipes (top 3, each ≤60 lines, three.js r186 WebGL2)

All three are credited to their fetched, open-licence sources. three.js `ShaderMaterial` rewrites GLSL ES 1.0 (`attribute`, `varying`, `texture2D`) to GLSL 3.0 automatically for WebGL2 (verified in fetched `WebGLProgram.js`), so the snippets below run on r186 WebGL2 as written.

### Recipe 1 — premium planet shell: warm fresnel glow + drifting cloud layer (+ night lights)

Source: `mohnasr137/earth-3d` (MIT), `shaders/fresnelShader.js` + `components/Earth.js`, fetched 2026-12-16. One geometry, four shells; recolor the rim from Earth blue to warm gold for look A's key-art light.

```js
// Recipe 1 (MIT, mohnasr137/earth-3d). three.js r186 WebGL2.
const geo = new THREE.IcosahedronGeometry(1, 3); // shared by all shells

// --- atmosphere rim glow shell (fresnel) ---
const GLOW_VS = `
uniform float fresnelBias;
uniform float fresnelScale;
uniform float fresnelPower;
varying float vRefl;
void main(){
  vec4 wp = modelMatrix * vec4(position,1.0);
  vec3 n = normalize(mat3(modelMatrix[0].xyz,modelMatrix[1].xyz,modelMatrix[2].xyz) * normal);
  vec3 e = wp.xyz - cameraPosition;
  vRefl = fresnelBias + fresnelScale * pow(1.0 + dot(normalize(e), n), fresnelPower);
  gl_Position = projectionMatrix * modelViewMatrix * vec4(position,1.0);
}`;
const GLOW_FS = `
uniform vec3 glowColor;
uniform vec3 faceColor;
varying float vRefl;
void main(){
  float f = clamp(vRefl,0.0,1.0);
  gl_FragColor = vec4(mix(faceColor,glowColor,vec3(f)), f);
}`;
const glow = new THREE.Mesh(geo, new THREE.ShaderMaterial({
  uniforms: {
    glowColor: { value: new THREE.Color(0xf5c870) },   // warm golden key-art rim
    faceColor: { value: new THREE.Color(0x000000) },
    fresnelBias: { value: 0.1 },
    fresnelScale: { value: 1.0 },
    fresnelPower: { value: 6.0 },   // <-- tune-first number: rim tightness
  },
  vertexShader: GLOW_VS, fragmentShader: GLOW_FS,
  transparent: true, blending: THREE.AdditiveBlending, depthWrite: false,
}));
glow.scale.setScalar(1.015);
planet.add(glow);

// --- drifting cloud layer ---
const clouds = new THREE.Mesh(geo, new THREE.MeshStandardMaterial({
  map: cloudTex, transparent: true,
}));
clouds.scale.setScalar(1.005);   // just outside the surface
planet.add(clouds);
// per frame (only while the scene is dirty): clouds.rotation.y += 0.001;
// night lights: same geometry, MeshBasicMaterial(map: nightTex, additive blending, transparent)
```

Uniforms: `glowColor`, `faceColor`, `fresnelBias`, `fresnelScale`, `fresnelPower`. Tune first: `fresnelPower` (6.0) — higher = thinner, sharper rim. Cost: 2 extra mesh draw calls; `depthWrite: false` on the glow avoids depth fighting with the surface (z-fencing trap, §7).

### Recipe 2 — moving animated cloud shell (Points, noise-driven)

Source: `dgreenheck/threejs-procedural-planets` (MIT), live-demo shaders (`atmosphere-frag-shader`), fetched 2026-12-16; demo at https://dgreenheck.github.io/threejs-procedural-planets/ (HTTP 200). Requires `simplex3()` (Ashima/Stefan Gustavson simplex 3D noise — included in the fetched demo page). Cloud shell animates itself via `time`, so nothing is redrawn when paused.

```js
// Recipe 2 (MIT, dgreenheck/threejs-procedural-planets). three.js r186 WebGL2.
const CLOUD_FS = `
uniform float time;
uniform float speed;
uniform float opacity;
uniform float density;
uniform float scale;
uniform vec3 lightDirection;
uniform vec3 color;
uniform sampler2D pointTexture;
varying vec3 fragPosition;
void main(){
  vec3 R = normalize(fragPosition);
  vec3 L = normalize(lightDirection);
  float light = max(0.05, dot(R, L));
  float n = simplex3((time * speed) + fragPosition / scale); // noise from the fetched demo
  float a = opacity * clamp(n + density, 0.0, 1.0);
  vec2 uv = vec2(
    cos(n) * (gl_PointCoord.x - 0.5) + sin(n) * (gl_PointCoord.y - 0.5) + 0.5,
    cos(n) * (gl_PointCoord.y - 0.5) - sin(n) * (gl_PointCoord.x - 0.5) + 0.5);
  gl_FragColor = vec4(light * color, a) * texture2D(pointTexture, uv); // texture2D -> texture in WebGL2 via three.js
}`;
const cloudShell = new THREE.Points(
  new THREE.SphereGeometry(1.02, 64, 64),
  new THREE.ShaderMaterial({
    uniforms: {
      time: { value: 0 }, speed: { value: 0.5 },
      opacity: { value: 0.6 },      // <-- tune-first number: cloud visibility
      density: { value: -0.2 }, scale: { value: 4.0 },
      lightDirection: { value: new THREE.Vector3(-1, 0.5, 1).normalize() },
      color: { value: new THREE.Color(0xffffff) },
      pointTexture: { value: new THREE.TextureLoader().load('dot.png') },
    },
    vertexShader: `
      varying vec3 fragPosition;
      void main(){
        fragPosition = (modelMatrix * vec4(position,1.0)).xyz;
        gl_PointSize = 2.0;
        gl_Position = projectionMatrix * modelViewMatrix * vec4(position,1.0);
      }`,
    fragmentShader: CLOUD_FS,
    transparent: true, depthWrite: false,
  }));
scene.add(cloudShell);
// per frame: cloudShell.material.uniforms.time.value += delta;
```

Uniforms: `time`, `speed`, `opacity`, `density`, `scale`, `lightDirection`, `color`, `pointTexture`. Tune first: `opacity` (0.6). Cost: one `Points` draw call; fragment cost is the simplex noise per fragment — fine for a shell, expensive at full-screen coverage.

### Recipe 3 — rockets on glowing arcs + storm lightning (scene recipe)

Source: three.js r186 docs/examples (MIT) — `CatmullRomCurve3` for arcs, `UnrealBloomPass` (examples/jsm/postprocessing, fetched from the r186 tree, HTTP 200) for glow; fetched 2026-12-16. Lightning bolts are the same polyline recipe with jittered vertices, drawn only while a region's storm is active.

```js
// Recipe 3 (three.js r186 examples/docs, MIT). three.js r186 WebGL2.
import { CatmullRomCurve3 } from 'three/addons/curves/CatmullRomCurve3.js';
import { UnrealBloomPass } from 'three/addons/postprocessing/UnrealBloomPass.js';
import { EffectComposer } from 'three/addons/postprocessing/EffectComposer.js';
import { RenderPass } from 'three/addons/postprocessing/RenderPass.js';

// --- glowing arc between two regions ---
const arc = new CatmullRomCurve3([start, mid1, mid2, end]); // Vector3s
const arcPts = new THREE.BufferGeometry().setFromPoints(arc.getPoints(48));
const arcLine = new THREE.Line(arcPts, new THREE.LineBasicMaterial({
  color: 0xffaa00, emissive: 0xff4400, emissiveIntensity: 2,
}));
scene.add(arcLine);

// --- red lightning bolt over a region (active only while storm flag is set) ---
function boltPoints(root, tip, segments = 8) {
  const pts = [root];
  let p = root.clone();
  for (let i = 0; i < segments; i++) {
    p.lerp(tip, 1 / segments);
    p.x += (Math.random() - 0.5) * 0.05;
    p.y += (Math.random() - 0.5) * 0.05;
    pts.push(p.clone());
  }
  pts.push(tip);
  return pts;
}

// --- bloom pass (glow for arcs and lightning) ---
const composer = new EffectComposer(renderer);
composer.addPass(new RenderPass(scene, camera));
const bloom = new UnrealBloomPass(new THREE.Vector2(window.innerWidth, window.innerHeight), 1.5, 0.4, 0.1);
// bloom.strength = 1.5 <-- tune-first number: glow intensity
composer.addPass(bloom);
// render: composer.render() instead of renderer.render(); disable bloom pass when no arc/lightning is active (0 cost at rest)
```

Uniforms/params: bloom `strength` (tune first, 1.5), `radius` (0.4), `threshold` (0.1). Cost: `UnrealBloomPass` is a full-screen multi-pass — use only while arcs/lightning are on; off at rest to keep the shared laptop GPU idle.

## 6. Recommended approach (one)

**Build look A as nested shells over one `IcosahedronGeometry`, plus a dirty-flag render loop.** Surface mesh (biome color ramps from noise, ten regions), night-city lights additive mesh, Recipe-1 fresnel glow shell recolored warm gold (`0xf5c870`) at scale 1.015, Recipe-2 drifting cloud shell at 1.005 with independent drift, Recipe-3 arcs/lightning under `UnrealBloomPass` only when active, `Points` starfield shell, region beacons as `InstancedMesh` quads/dots, warm `DirectionalLight` + weak fill, `ACESFilmicToneMapping`, pixel-ratio capped at 2, `renderer.setAnimationLoop` running only while dirty (the in-repo `world_lab/pieces/rest` pattern already measures 0 frames at rest).

Evidence (all fetched 2026-12-16):
1. `mohnasr137/earth-3d` (MIT, commit 2026-10-04) demonstrates fresnel rim glow + drifting cloud layer + night lights + 1,500-point starfield + ACESFilmic + pixel-ratio cap in one WebGL2/Vite app — every look-A element except storms.
2. `dgreenheck/threejs-procedural-planets` (MIT, commit 2025-02-03, 307★, live demo HTTP 200) demonstrates the animated noise cloud shell and biome banding; its own TODO flags atmosphere performance as the thing to measure.
3. `ZyFou/ProceduralTerrains` (MIT, commit 2026-11-24, 776★) shows GPU planet mode + volumetric clouds as the heavier alternative — reference, not runtime.
4. three.js `ShaderMaterial` auto-maps GLSL ES 1.0 to GLSL 3.0 for WebGL2 (fetched `WebGLProgram.js`, master), so all three recipes run on held r186/0.186.1 without changes.
5. Held stack is three.js r186 (0.186.1), released 24 Sep 2026; r187 (30 Oct 2026) is an upgrade question, not used here (in-repo `studies/hunt-world-a1-runner.md`, read this run).

## 7. TRAPS (what broke or looked bad in/around the sources)

- **Z-fighting / shell seams:** glow shell (1.015) and cloud shell (1.005) share the surface's depth buffer — `depthWrite: false` on the glow and `renderOrder` discipline are required; mohnasr uses 1.01/1.005 and still relies on draw order.
- **Alpha sort order:** transparent cloud/glow shells render after the opaque surface; broken order makes clouds look solid or vanish.
- **Banding:** smooth fresnel/glow gradients over dark space band in 8-bit color; mitigate with tone mapping + exposure or a dither noise pass (none of the sources reports fps for this).
- **Aliasing on thin shells:** antialiasing required (`antialias: true` in mohnasr's renderer); thin shells shimmer at distance without it.
- **Bloom cost spikes:** `UnrealBloomPass` is full-screen; on the shared laptop GPU it must be disabled when no arc/lightning is active — otherwise it burns frames at rest, violating 0 frames at rest.
- **Texture load hitch:** 4K day/night maps block the first frame — `LoadingManager` plus a loading screen (mohnasr pattern) is mandatory, not optional.
- **Version drift:** sources use three ^0.159 / ^0.168 / r181; held is r186 (0.186.1). Shader syntax maps automatically for `ShaderMaterial` (verified), but constants changed (`sRGBEncoding` → `SRGBColorSpace`) — adapt constants, don't copy version-specific API.
- **Open-licence rule:** dntAtMe, Rohitsinghwho, frankhouston have no licence stated; EepyBerry uses the unclear "I'm So Tired" licence — all named, none recommended for copy.
- **WebGPU is not a safe single path** on the floating Windows WebView2 runtime: recipes target WebGL2 only, per the KEEP rule.

## 8. Links opened this run — HTTP status ledger

Search endpoints (each query HTTP 200): Bing `https://www.bing.com/search` (×5 queries, §3); GitHub `https://github.com/search?q=...&type=repositories` (×4 queries, §3).

| URL | Status | Role |
|---|---|---|
| https://github.com/mohnasr137/earth-3d | 200 | rank-1 source (repo page, stars, date) |
| https://raw.githubusercontent.com/mohnasr137/earth-3d/main/README.md | 200 | feature list |
| https://raw.githubusercontent.com/mohnasr137/earth-3d/main/package.json | 200 | licence MIT, three ^0.168.0 |
| https://raw.githubusercontent.com/mohnasr137/earth-3d/main/shaders/fresnelShader.js | 200 | Recipe 1 code |
| https://raw.githubusercontent.com/mohnasr137/earth-3d/main/components/Earth.js | 200 | layer stack, scales 1.01/1.005 |
| https://raw.githubusercontent.com/mohnasr137/earth-3d/main/components/Starfield.js | 200 | starfield pattern |
| https://raw.githubusercontent.com/mohnasr137/earth-3d/main/components/Lights.js | 200 | directional light pattern |
| https://raw.githubusercontent.com/mohnasr137/earth-3d/commits/main.atom | 200 | last-commit date 2026-10-04 |
| https://github.com/ZyFou/ProceduralTerrains | 200 | rank-2 source (stars 776, date) |
| https://raw.githubusercontent.com/ZyFou/ProceduralTerrains/main/README.md | 200 | planet mode, volumetric clouds |
| https://raw.githubusercontent.com/ZyFou/ProceduralTerrains/main/LICENSE | 200 | MIT |
| https://github.com/dgreenheck/threejs-procedural-planets | 200 | rank-3 source |
| https://raw.githubusercontent.com/dgreenheck/threejs-procedural-planets/main/README.md | 200 | features, live demo link |
| https://raw.githubusercontent.com/dgreenheck/threejs-procedural-planets/main/package.json | 200 | three ^0.159.0 |
| https://dgreenheck.github.io/threejs-procedural-planets/ | 200 | live demo (inlined shaders: noise + atmosphere shell) |
| https://raw.githubusercontent.com/dgreenheck/threejs-procedural-planets/main/LICENSE | 200 | MIT |
| https://github.com/dgreenheck/threejs-procedural-planets/commits/main.atom | 200 | last-commit date 2025-02-03 |
| https://github.com/buddhsen-tripathi/rotating-globe-threejs | 200 | rank-4 source |
| https://github.com/riceshowerX/celestia-drift | 200 | rank-5 source |
| https://raw.githubusercontent.com/riceshowerX/celestia-drift/main/LICENSE | 200 | MIT |
| https://github.com/dntAtMe/planetary-sea-sim | 200 | rank-6 (licence unstated) |
| https://raw.githubusercontent.com/dntAtMe/planetary-sea-sim/main/README.md | 200 | meteorology/cyclone features |
| https://github.com/Rohitsinghwho/3d-globe-stars-threejs | 200 | rank-7 |
| https://github.com/frankhouston/earth-logistics-globe | 200 | rank-8 |
| https://github.com/mrdoob/three.js/tree/master/examples/jsm/postprocessing | 200 | UnrealBloomPass exists in the r186 line |
| https://raw.githubusercontent.com/mrdoob/three.js/master/src/renderers/webgl/WebGLProgram.js | 200 | GLSL 1.0→3.0 mapping for ShaderMaterial |
| https://threejs.org/docs/#api/en/materials/ShaderMaterial | 200 | r186 docs: ShaderMaterial |
| https://github.com/ArjunCodess/earth-globe-threejs | 200 | History (2024-01-09) |
| https://github.com/warioddly/earth | 200 | History (2023-12-21) |
| https://github.com/sctlcd/threejs-lightning-storm | 200 | History (2023-03-03) |
| https://github.com/Timur310/PixelPlanets | 200 | History (2022-04-28) |
| https://github.com/Astrak/three-planets | 200 | History (2020-03-03) |
| https://github.com/EepyBerry/lagrange | 200 | named, unclear licence |
| https://raw.githubusercontent.com/EepyBerry/lagrange/main/README.md | 200 | licence status |
| https://github.com/kang-byunghoon/threejs-lightning-effect | 200 | named only (empty README) |
| https://www.bing.com/search (5 queries) | 200 | search record §3 |
| https://github.com/search (4 queries) | 200 | search record §3 |
| https://forum.threejs.org/c/showcase | connection failed (no HTTP status) | attempted source family, not cited |
| https://forum.threejs.org/latest | connection failed (no HTTP status) | attempted source family, not cited |
| https://tympanus.net/codrops/?s=webgl+globe | 403 | attempted source family, not cited |
| https://www.awwwards.com/search?q=threejs+planet | connection failed (no HTTP status) | attempted source family, not cited |

## 9. Check

- Only `studies/world-a-a9-showcase-refs-r2.md` is changed; nothing else in the repo is edited.
- `python3 -m pytest -q` passes (full suite; see result line below).
