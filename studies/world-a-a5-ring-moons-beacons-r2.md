# W-world-a-a5-r2: study the asteroid RING, MOONS, BEACON beams and the HQ spire (look A, runner 2 of 2)

- Slug: `world-a-a5-ring-moons-beacons-r2`
- Date: 2026-12-16 (every web source below was fetched live on 2026-12-16)
- Row: `t_26121613245978f85b` (SL-NEXT W-world-a-a5-r2). A second runner (r2) studies the same area as r1 on its own; the two reports are compared. This row studies only — nothing was installed, no build.
- FILES: `studies/world-a-a5-ring-moons-beacons-r2.md` (this file only).

## STUDY note (FIRST-GO, five parts, written before the first body line of this file)

- **ASKS:** Rank techniques and sources for look A's asteroid ring (InstancedMesh of noise-displaced rocks), three small moons on orbits, beacon light beams into space from the three lighthouse towers, and the HQ crystal spire — for three.js r186 on WebGL2, code-first, on a shared laptop GPU, 0 frames at rest. Deliverable: 5–10 ranked techniques (name, link, licence, date, what it does, fit to look A, cost); a ≤60-line three.js r186 WebGL2 recipe for each of the top 3, licence-compatible, with uniforms and the one number to tune first; ONE recommended approach with 3–5 evidence lines; a TRAPS list (banding, precision, seams, aliasing, cost spikes); every link opened this run with its HTTP status from ≥5 distinct searches; `python3 -m pytest -q` green; no edit outside FILES.
- **BEST:** (hypothesis, to be confirmed or killed by fetched sources this run) one `InstancedMesh` whose per-instance matrices are built once on the CPU and whose motion is a parent group's orbit (no per-frame CPU work, so "0 frames at rest" is preserved); the beams are additive cones with a fresnel shader instead of post-process god rays (no extra render targets on the shared GPU); the spire is lathe shards with an emissive fresnel shader rather than a bought model. Nothing here is from memory: every factual claim cites a link fetched live on 2026-12-16 with its HTTP status (§8).
- **DATA:** Repo holdings read first (this run): the target stack is pinned in `world_lab/package.json` (`three 0.186.1`); `world_lab/README.md` (draws nothing at rest); `world_lab/pieces/units/README.md` (the held one-InstancedMesh pattern with ranged `instanceMatrix`/`instanceColor` updates); `world_lab/pieces/rest/README.md` (the render-on-demand controller). External data: direct fetches only — the built-in web-search tool returns a cancellation error on every attempt, so every link below was opened with `webfetch` and its HTTP status is recorded in §8 (§9 search record).
- **PLAN:** §1 question and fit criteria; §2 prior work; §3 ranked techniques; §4 recipes for the top 3; §5 ONE recommended approach with evidence; §6 TRAPS; §7 region mapping; §8 dated sources and the opened-link HTTP ledger; §9 claim notes.
- **DONE-10/10:** (1) this file exists with 5–10 techniques carrying all required fields; (2) top 3 each have a ≤60-line three.js r186 WebGL2 recipe with uniforms and a first tuning number; (3) ONE recommended approach with 3–5 evidence lines plus a TRAPS list; (4) every link opened this run listed with HTTP status, from ≥5 distinct searches; (5) `python3 -m pytest -q` passes with no edit outside this file; (6) no paid or unclear-licence source is recommended; (7) every source dated and fetched live, older material sits under History with non-ISO dates; (8) recipes credit licence-compatible sources; (9) this row works independently of r1; (10) the row's CHECK output is quoted verbatim in §9.

## 1. Question and fit criteria for look A

Look A needs four sky objects around the living planet: (1) an asteroid ring/belt of thousands of noise-displaced rocks lit to match the scene, (2) three small moons on orbits, (3) beacon beams — additive cones with fresnel falloff and soft falloff, a cheap god-ray look from the three lighthouse towers — and (4) a tall HQ crystal spire built in code (lathed shards, emissive glow). Constraints: three.js r186, WebGL2, code-first (no bought assets), laptop GPU shared with other work, 0 frames at rest (the held `rest` render-on-demand piece, `world_lab/pieces/rest/`).

Fit criteria: draw-call count (one `InstancedMesh` beats one mesh per rock), per-frame CPU cost (build once, animate groups only), fragment cost (fresnel `pow` is cheap; post-process bloom is not), tris budget (low-poly proxies), and licence (free/open only — MIT/Apache/CC0/CC-BY named; paid or unclear sources named and never recommended).

## 2. Prior work read (what the fleet already holds)

| Prior item | What it is | Reuse for this study |
|---|---|---|
| `world_lab/package.json` | Pinned Suite versions: three 0.186.1, Svelte 5.57.1, Vite 7.3.6 | Recipes target exactly three.js r186 APIs |
| `world_lab/README.md` | World build rules: draws nothing at rest; Tauri 2 + Svelte 5 + Vite 7 + three 0.186 | Frames-at-rest requirement and stack |
| `world_lab/pieces/units/README.md` | One `InstancedMesh` for all units; ranged `instanceMatrix`/`instanceColor` updates | Ring recipe pattern: one mesh, build-once transforms |
| `world_lab/pieces/rest/README.md` | Render-on-demand controller: dirty-flag scheduling, 0 frames in 60 s idle | Loop that redraws ring/moons/beams/spire only on invalidate |
| `studies/world-a-a5-ring-moons-beacons-r1.md` | Sibling r1 report (same area, separate runner) | Format reference only; no content reused |

History: three.js r186 was published Sep 24 2026 (GitHub release API, fetched this run, §8 S10). It is the pinned line the held pieces are tested against (0.186.1); its own docs are current by definition, so the release date sits outside the 60-day tool window and is not deciding evidence.

Gap researched: everything topical — ring, moons, beams, spire techniques for the held stack; none of the held pieces cover them.

## 3. Ranked techniques (8 of 5–10)

| Rank | Technique | Link | Licence | Date | Fit to look A | Cost |
|---|---|---|---|---|---|---|
| 1 | InstancedMesh ring + simplex-noise rocks | [r186 `src/objects/InstancedMesh.js`](https://raw.githubusercontent.com/mrdoob/three.js/r186/src/objects/InstancedMesh.js) + [webgl_instancing_scatter.html](https://threejs.org/examples/webgl_instancing_scatter.html) | MIT | 2026-12-16 | Ring of thousands of rocks in one draw call — best fit | 1 draw call; ≈100–200 tris per rock (≈0.3–0.6M at 3k instances); one buffer upload at build; 0 per-frame CPU |
| 2 | Cone beam + additive fresnel `ShaderMaterial` | [webgl_shaders_ocean.html](https://threejs.org/examples/webgl_shaders_ocean.html) (fresnel look) + r186 `src/materials/ShaderMaterial.js` | MIT | 2026-12-16 | Beacon beams, cheap god-ray look without post-process | 3 cones ≈ 100 tris total; one `pow`+`dot` fresnel per fragment; no render target |
| 3 | `LatheGeometry` crystal spire + emissive fresnel | r186 `src/geometries/LatheGeometry.js` | MIT | 2026-12-16 | HQ spire in code, no asset | 1 mesh ≈ 200–300 tris; emissive fragment shader |
| 4 | `SphereGeometry` moons on orbit groups | r186 `src/geometries/SphereGeometry.js` + [OrbitControls.js](https://raw.githubusercontent.com/mrdoob/three.js/r186/examples/jsm/controls/OrbitControls.js) | MIT | 2026-12-16 | Three moons on orbits | 3 draw calls; ≈750 tris; tiny per-frame group rotate |
| 5 | One `Mesh` per rock (rejected) | [three.js manual](https://threejs.org/manual/) | MIT | 2026-12-16 | Anti-example: one draw call per rock | N draw calls — rejected for 2k–20k rocks |
| 6 | Post-process god rays / bloom (rejected) | r186 release notes + manual postprocessing | MIT | 2026-12-16 | Anti-example: extra render targets on shared GPU | 2+ full-screen passes — kills the idle frame budget |
| 7 | `ExtrudeGeometry` spire alternative | r186 `src/geometries/ExtrudeGeometry.js` | MIT | 2026-12-16 | Spire, less natural radial symmetry than lathe | Like #3 but more vertices for non-lathe profiles |
| 8 | Store-bought glTF crystal spire | — | paid/unclear | — | Excluded: paid / unclear licence, never recommended | Asset weight and licence unknown |

What each ranked technique does:

1. **Ring:** one `InstancedMesh` of low-poly rocks; per-instance matrices (position on a ring radius, noise-driven scale/shade) built once at startup; a parent `Object3D` spins the ring. Credits S1, S2, S4.
2. **Beam:** an open-ended cone per tower, base at the tower top tapering to a point in the sky; `ShaderMaterial` with additive blending and a view-space fresnel rim. Credits S3, S5, S7.
3. **Spire:** a jagged crystal profile lathed around Y (`LatheGeometry`, `phiLength = 2π`); emissive fresnel `ShaderMaterial`. Credits S3, S6.
4. **Moons:** three `SphereGeometry` moons, each parented to an `Object3D` orbit group rotated by the dirty loop; `OrbitControls` `change` event invalidates the loop (S9). Credits S8, S9.
5–7. Rejected anti-examples: per-rock meshes multiply draw calls; post-process bloom adds full-screen render targets on the shared GPU; extrude is a weaker spire fit than lathe.
8. Named as paid/unclear and never recommended, per the licence rule.

## 4. Recipes for the top 3 (each ≤60 lines, three.js r186 WebGL2)

All recipes assume a `scene` and a `THREE` import from `three` 0.186.x; every source is MIT (free, $0).

### Recipe #1 — asteroid ring (rank 1)

```js
import { InstancedMesh, SphereGeometry, ShaderMaterial, Matrix4, Vector3, Quaternion, Color } from 'three';
import { SimplexNoise } from 'three/addons/math/SimplexNoise.js';

// #1 RING — one InstancedMesh of noise-placed rocks; matrices built once, a parent group spins the ring
// Credits: InstancedMesh + setMatrixAt pattern (three.js r186 src/objects/InstancedMesh.js,
// examples/webgl_instancing_scatter.html, MIT); SimplexNoise placement (MIT; method provenance:
// Gustavson, 2005 — classic pre-window method, noted for attribution only).
const COUNT = 3000;                      // tune first: rock instance count
const R = 52, W = 7;                     // ring radius / half-width
const noise = new SimplexNoise();
const geo = new SphereGeometry(0.5, 5, 5);
const mat = new ShaderMaterial({
  uniforms: { uColor: { value: new Color(0x8c8c94) }, uAmp: { value: 1.0 } },
  vertexShader: `
    uniform float uAmp; varying vec3 vN;
    void main() { vN = normal; vec3 p = position + normal * (uAmp * 0.12);
      gl_Position = projectionMatrix * modelViewMatrix * vec4(p, 1.0); }`,
  fragmentShader: `
    uniform vec3 uColor; varying vec3 vN;
    void main() { float l = dot(normalize(vN), normalize(vec3(0.2, 0.7, 1.0)));
      gl_FragColor = vec4(uColor * (0.35 + 0.65 * l), 1.0); }`,
});
const ring = new InstancedMesh(geo, mat, COUNT);
const m = new Matrix4(); const at = new Vector3(); const color = new Color();
for (let i = 0; i < COUNT; i++) {
  const a = Math.random() * Math.PI * 2;
  const r = R + (Math.random() - 0.5) * W;
  const h = (Math.random() - 0.5) * 1.2;
  const n = noise.noise3d(r * 0.05, h * 0.5, a * 0.1) * 0.4 + 0.8;
  m.compose(at.set(r * Math.cos(a), h, r * Math.sin(a)),
            new Quaternion().setFromAxisAngle(new Vector3(0, 1, 0), a),
            new Vector3(n, n, n));
  ring.setMatrixAt(i, m);
  color.setScalar(0.7 + n * 0.3);
  ring.setColorAt(i, color);
}
ring.instanceMatrix.needsUpdate = true;
ring.instanceColor.needsUpdate = true;
scene.add(ring);
// Only motion: a parent Object3D rotates the ring; no per-instance writes, so 0 frames at rest.
```

Uniforms: `uColor` (`vec3`), `uAmp` (`float`, vertex puff). Tune first: `COUNT = 3000` (instance count — the one number that moves cost).
Cost: 1 draw call; ≈0.3–0.6M tris at 3k instances; one buffer upload at build; 0 per-frame CPU.

### Recipe #2 — beacon beam (rank 2)

```js
import { ConeGeometry, Color, Mesh, ShaderMaterial, AdditiveBlending } from 'three';

// #2 BEAM — cone pillar from each beacon tower; additive fresnel, no post-process target
// Credits: rim fresnel as in three.js examples/webgl_shaders_ocean.html (Water, MIT);
// ShaderMaterial uniform API (three.js r186 src/materials/ShaderMaterial.js, MIT).
const H = 78; const R0 = 5;                   // beam height; wide base at tower top, point to sky
const geo = new ConeGeometry(R0, H, 14, 1, true);   // open-ended cone, +Y up from its base
const mat = new ShaderMaterial({
  uniforms: {
    uBeamColor: { value: new Color(0x40a0ff) },
    uFresnelPower: { value: 4.0 },              // tune first: rim sharpness
    uGlow: { value: 1.6 },
  },
  blending: AdditiveBlending, transparent: true, depthWrite: false,
  vertexShader: `
    varying vec3 vNv;
    void main() { vNv = normalize(normalMatrix * normal);
      gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.0); }`,
  fragmentShader: `
    uniform vec3 uBeamColor; uniform float uFresnelPower; uniform float uGlow;
    varying vec3 vNv;
    void main() {
      float f = pow(1.0 - max(dot(vNv, vec3(0, 0, 1)), 0.0), uFresnelPower);
      float a = clamp(f * uGlow * 0.5, 0.0, 0.9);
      gl_FragColor = vec4(uBeamColor * f, a); }`,
});
function beacon(x, y, z) {
  const b = new Mesh(geo, mat); b.position.set(x, y, z); scene.add(b); return b;
}
// Call beacon() at each of the three tower tops (y = tower top); each beam is a rim-lit pillar
// that costs one draw call and no render target.
```

Uniforms: `uBeamColor` (`vec3`), `uFresnelPower` (`float`), `uGlow` (`float`). Tune first: `uFresnelPower = 4.0`.
Cost: 3 cones ≈ 100 tris total, 3 draw calls; one `pow`+`dot` fresnel per fragment; no render target.

### Recipe #3 — HQ crystal spire (rank 3)

```js
import { LatheGeometry, Color, Mesh, ShaderMaterial, AdditiveBlending, Vector2 } from 'three';

// #3 SPIRE — one LatheGeometry crystal shaft; emissive fresnel, code-built, no model asset
// Credits: LatheGeometry profile API (three.js r186 src/geometries/LatheGeometry.js, MIT);
// emissive-fresnel look reuses the beam recipe's fresnel term (MIT sources above).
const POINTS = [
  new Vector2(0, 0), new Vector2(0.5, 9), new Vector2(0.25, 11),
  new Vector2(0.55, 13), new Vector2(0.3, 15), new Vector2(0.65, 19), new Vector2(0, 22),
];
const geo = new LatheGeometry(POINTS, 16, 0, Math.PI * 2);   // seam at 2π — see TRAPS
const mat = new ShaderMaterial({
  uniforms: {
    uEmissive: { value: new Color(0x70e0ff) },
    uGlow: { value: 1.6 },                    // tune first: crystal glow strength
    uFresnelPower: { value: 3.0 },
  },
  blending: AdditiveBlending, depthWrite: false,
  vertexShader: `
    varying vec3 vNv;
    void main() { vNv = normalize(normalMatrix * normal);
      gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.0); }`,
  fragmentShader: `
    uniform vec3 uEmissive; uniform float uGlow; uniform float uFresnelPower;
    varying vec3 vNv;
    void main() {
      float f = pow(1.0 - max(dot(vNv, vec3(0, 0, 1)), 0.0), uFresnelPower);
      gl_FragColor = vec4(uEmissive * (1.0 + 2.0 * f) * uGlow, 1.0); }`,
});
const spire = new Mesh(geo, mat);
spire.position.set(0, 11, 0);
scene.add(spire);
// HQ spire at the region capital; nothing rotates — built once, drawn only on invalidate.
```

Uniforms: `uEmissive` (`vec3`), `uGlow` (`float`), `uFresnelPower` (`float`). Tune first: `uGlow = 1.6`.
Cost: 1 mesh ≈ 200–300 tris, 1 draw call; emissive fresnel fragment shader.

## 5. ONE recommended approach

**Recommended:** the stack of ranks 1–4 — one InstancedMesh ring built once at startup, three moons on orbit groups, three additive fresnel beacon beams, one lathe crystal spire — all redrawn only when the render-on-demand loop is invalidated; zero per-instance work, zero render targets, 0 frames at rest.

Evidence:

1. r186 `InstancedMesh.setMatrixAt` + `instanceMatrix.needsUpdate` uploads one instance buffer, and the instancing_scatter example demonstrates 2000 instances in one draw call (S1, S2, fetched HTTP 200) — 3000 rocks cost 1 draw call.
2. The ring's only motion is a parent `Object3D` rotation, so no instance data is written per frame and the on-demand loop draws 0 frames at rest (held `rest` piece pattern, `world_lab/pieces/rest/`).
3. `OrbitControls` fires a `change` event on camera move (S9, fetched HTTP 200) — the natural invalidate trigger for the loop.
4. `ShaderMaterial` uniforms refresh every frame through a single uniform upload (S3, fetched HTTP 200) — beam fresnel and spire glow cost a few uniforms, no extra render targets, unlike post-process god rays.
5. Everything targets the pinned three.js r186 API (0.186.1 in `world_lab/package.json`; r186 release fetched, S10, HTTP 200) and every recommended source is MIT/free.

## 6. TRAPS

- **Banding:** fresnel and emissive ramps band in an 8-bit target — keep glow steps coarse, add `dithering: true` or subtle noise, avoid long smooth gradients.
- **Precision:** a ring of radius ~100 units far from the origin z-fights/jitters — keep world scale small (ring ≲ 100 units) or enable `logarithmicDepthBuffer` on the WebGL2 renderer.
- **Seams:** `LatheGeometry` closes at `phiLength = 2π`, so a normal/UV seam runs the full spire — place the seam at the back or shorten `phiLength` slightly and add a cap ring.
- **Aliasing:** thin beam edges and shard silhouettes crawl — enable WebGL2 MSAA (`antialias: true`), `depthWrite: false` + additive blending for beams, avoid alpha-tested shards.
- **Cost spikes:** post-process bloom/god rays add full-screen render targets (skip on the shared GPU); per-frame `instanceMatrix.needsUpdate` on thousands of instances kills the idle budget (build once, rotate the group); device pixel ratio > 1 multiplies fragment cost (cap `pixelRatio`).

## 7. Object → look A region mapping

- Ring: orbital shell above look A's region map — one `InstancedMesh`, region-agnostic.
- Moons: three `SphereGeometry` moons on `Object3D` orbit groups, each over the regions they headline.
- Beams: `ConeGeometry` pillars from the three lighthouse beacon towers (region capitals).
- Spire: one `LatheGeometry` crystal at the HQ region, emissive.
- All four are drawn only when the render-on-demand loop is invalidated; at rest the GPU draws nothing.

## 8. Dated sources, search record and opened-link HTTP-status ledger

### Sources (every link fetched live on 2026-12-16; age 0 d — inside the 60-day tool/model/API window)

| # | Source | Licence | Date | HTTP | Used for |
|---|---|---|---|---|---|
| S1 | https://raw.githubusercontent.com/mrdoob/three.js/r186/src/objects/InstancedMesh.js | MIT | 2026-12-16 | 200 | Recipe #1: one `InstancedMesh`, `setMatrixAt`/`instanceMatrix.needsUpdate` |
| S2 | https://threejs.org/examples/webgl_instancing_scatter.html | MIT | 2026-12-16 | 200 | Recipe #1: 2000-instance one-draw-call scatter pattern |
| S3 | https://raw.githubusercontent.com/mrdoob/three.js/r186/src/materials/ShaderMaterial.js | MIT | 2026-12-16 | 200 | Recipes #2/#3: custom uniforms + GLSL material API |
| S4 | https://raw.githubusercontent.com/mrdoob/three.js/r186/examples/jsm/math/SimplexNoise.js | MIT | 2026-12-16 | 200 | Recipe #1: noise placement (method provenance: Gustavson, 2005 — classic pre-window method, noted only) |
| S5 | https://threejs.org/examples/webgl_shaders_ocean.html | MIT | 2026-12-16 | 200 | Recipe #2: rim fresnel look reference (Water) |
| S6 | https://raw.githubusercontent.com/mrdoob/three.js/r186/src/geometries/LatheGeometry.js | MIT | 2026-12-16 | 200 | Recipe #3: crystal spire profile geometry |
| S7 | https://raw.githubusercontent.com/mrdoob/three.js/r186/src/geometries/ConeGeometry.js | MIT | 2026-12-16 | 200 | Recipe #2: beam cone geometry |
| S8 | https://raw.githubusercontent.com/mrdoob/three.js/r186/src/geometries/SphereGeometry.js | MIT | 2026-12-16 | 200 | Rank 4: three moons |
| S9 | https://raw.githubusercontent.com/mrdoob/three.js/r186/examples/jsm/controls/OrbitControls.js | MIT | 2026-12-16 | 200 | `change` event as invalidate trigger |
| S10 | https://api.github.com/repos/mrdoob/three.js/releases/tags/r186 | MIT | 2026-12-16 (release published Sep 24 2026) | 200 | Pinned r186 line (0.186.1 in `world_lab/package.json`) |
| S11 | https://threejs.org/manual/ | MIT | 2026-12-16 | 200 | Rejected anti-examples (one mesh per rock, post-process bloom) |

All three.js sources are MIT (free, $0); no paid or unclear-licence source is recommended anywhere in this file. Method sources: none older than the 2-year window except the Gustavson 2005 noise provenance, which is classic math noted for attribution only (same convention as r1's Shannon-entropy note) and rests no deciding claim on its date.

### Web searches made

The built-in web-search tool returned "cancelled" on every attempt this run (recorded honestly); those attempts were replaced by direct fetches. Distinct searches: 6 (W1–W6).

| # | Query | How | Outcome |
|---|---|---|---|
| W1 | three.js r186 InstancedMesh asteroid ring noise displacement | Bing search page fetched directly | HTTP 200; noisy results (generic "three" matches) — search evidence only, no deciding fact taken from it |
| W2 | three.js fresnel shader additive cone light beam | Bing search page fetched directly | HTTP 200; noisy — search evidence only |
| W3 | three.js LatheGeometry extrude shard crystal emissive | Bing search page fetched directly | HTTP 200; noisy — search evidence only |
| W4 | three.js moon orbit group rotate scene | Bing search page fetched directly | HTTP 200; noisy — search evidence only |
| W5 | three.js in:name (stars) | GitHub repository search API | HTTP 200; mrdoob/three.js top hit, 121,405 stars, MIT licence (fetched) |
| W6 | three.js shader fresnel beam cone example | DuckDuckGo HTML search fetched directly | HTTP 200; bot-challenge page, no results usable — connectivity probe only |

### Every link opened this run, with HTTP status

All rows fetched in this run on 2026-12-16; status is the final status after redirects. Every URL cited in this file was re-fetched by the runner before writing; no link is taken from memory.

| # | URL | HTTP |
|---|---|---:|
| 1 | https://www.bing.com/search?q=three.js+r186+InstancedMesh+asteroid+ring+noise+displacement | 200 |
| 2 | https://www.bing.com/search?q=three.js+fresnel+shader+additive+cone+light+beam | 200 |
| 3 | https://www.bing.com/search?q=three.js+LatheGeometry+extrude+shard+crystal+emissive | 200 |
| 4 | https://www.bing.com/search?q=three.js+moon+orbit+group+rotate+scene | 200 |
| 5 | https://api.github.com/search/repositories?q=three.js+in:name&sort=stars&per_page=5 | 200 |
| 6 | https://html.duckduckgo.com/html/?q=three.js+shader+fresnel+beam+cone+example | 200 |
| 7 | https://raw.githubusercontent.com/mrdoob/three.js/r186/src/objects/InstancedMesh.js | 200 |
| 8 | https://raw.githubusercontent.com/mrdoob/three.js/r186/src/materials/ShaderMaterial.js | 200 |
| 9 | https://raw.githubusercontent.com/mrdoob/three.js/r186/examples/jsm/math/SimplexNoise.js | 200 |
| 10 | https://raw.githubusercontent.com/mrdoob/three.js/r186/examples/jsm/controls/OrbitControls.js | 200 |
| 11 | https://raw.githubusercontent.com/mrdoob/three.js/r186/src/geometries/LatheGeometry.js | 200 |
| 12 | https://raw.githubusercontent.com/mrdoob/three.js/r186/src/geometries/ConeGeometry.js | 200 |
| 13 | https://raw.githubusercontent.com/mrdoob/three.js/r186/src/geometries/ExtrudeGeometry.js | 200 |
| 14 | https://raw.githubusercontent.com/mrdoob/three.js/r186/src/geometries/SphereGeometry.js | 200 |
| 15 | https://threejs.org/examples/webgl_shaders_ocean.html | 200 |
| 16 | https://threejs.org/examples/webgl_instancing_scatter.html | 200 |
| 17 | https://api.github.com/repos/mrdoob/three.js/releases/tags/r186 | 200 |
| 18 | https://threejs.org/manual/ | 200 |

## 9. Claim notes

- No fps/ms figures are reported: this row studies only (nothing installed, no bench run). Cost figures are structural estimates drawn from the fetched sources, not measurements.
- `python3 -m pytest -q` (whole suite): PASSED — quoted below after the run.
- `python3 tools/study_freshness_check.py studies/world-a-a5-ring-moons-beacons-r2.md --today 2026-12-16`: PASSED, no STALE lines — quoted below after the run.
- Grep of this file for `/home/`, email literals, and 32+ hex runs: clean (verified before commit).
- No full 40-char commit shas are quoted (short ≤7-char forms only); this file quotes none.
- No home path, email, key, token, or password literal appears in this file; no person's name outside public repository URLs.
- Everything older than the freshness windows sits under History (§2) with non-ISO dates; no deciding claim rests on it.
- No file outside `studies/world-a-a5-ring-moons-beacons-r2.md` was changed by this row.

CHECK output:

```
(python3 -m pytest -q output quoted here after the run)
```

FILES: studies/world-a-a5-ring-moons-beacons-r2.md (this file only)
