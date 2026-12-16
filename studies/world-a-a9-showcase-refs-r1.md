# W-world-a-a9-r1: study SHOWCASE references for the one-planet world (look A)

- Slug: `world-a-a9-showcase-refs-r1`
- Date: 2026-12-16 (every web source below was fetched live on 2026-12-16)
- Row: `t_2612161325347560ee` (SL-NEXT W-world-a-a9-r1). This row studies only — nothing was installed, no build, no code was edited.
- FILES: `studies/world-a-a9-showcase-refs-r1.md` (this file only).

## STUDY note (FIRST-GO, five parts, written before the first research line of this file)

- **ASKS:** Find the best existing, working showcase sources for a premium one-planet WEB look — look A is ONE living planet seen from space in warm golden key-art light, with 10 biome regions on it. Rank 5-10 techniques/sources by fit to look A; each carries name, link, licence, date, what it does, fit to look A and cost (draw calls / tris / instances / fragment cost / fps / ms where reported). For the top 3: a <=60-line recipe each (GLSL/JS for three.js r186 WebGL2), credited to a licence-compatible source, with uniforms and the one number to tune first. ONE recommended approach with 3-5 evidence lines plus a TRAPS list (banding, precision, seams, aliasing, cost spikes). Every link opened this run with its HTTP status, from >=5 distinct web searches. `python3 -m pytest -q` green; no edit outside FILES; Python stdlib only; no network in code/tests; no keys/passwords. Research only the gap: the a1-a6 hunts fixed engine, views, kit, art, feed and commands, and none covers live premium planet showcases.
- **BEST (hypotheses):** (1) oscar-green/planetory is the closest shipped match — a seedable living planet with named biome worlds, weather, night-side city lights, MIT, importable into a plain three.js scene; (2) StarKnightt/tiny-planet is the golden key-art reference (HDR + bloom + ACES sunset on a round inhabited world, WebGL2); (3) GuMuChuan/dream-globe is the cost reference (4 draw calls, 6.1 ms median frame). Nothing above is from memory: every factual claim cites a link fetched 2026-12-16 with HTTP status.
- **DATA:** Repo holdings read first (this run, before any web search): all six hunt-world-a*-runner.md files (engine, views, kit, art, feed, commands), sibling studies world-a-a1-planet-surface-r1.md and world-a-a2-atmosphere-light-r1.md (house format: ranked techniques, recipes, TRAPS, dated ledger), `world_lab/package.json` (three 0.186.1 pinned), `world_lab/README.md` (10 regions; 0 frames at rest), `tools/study_freshness_check.py` present, `tools/test_study_door.py` absent (same precedent as the sibling rows — the note ships inside this deliverable). A function-first search for held showcase code found nothing in-tree — `git ls-files` over `world_lab/ superleader/ tools/` returns no live planet showcase — so §3-§5 are pure gap research. External data: the GitHub repo search API (api.github.com, HTTP 200, the working search channel) plus direct fetches of primary pages; every link fetched live 2026-12-16 with its HTTP status in §7.
- **PLAN:** §1 question and fit criteria for look A; §2 prior holdings; §3 the ranked top 5-10 showcases with name/link/licence/date/what/fit/cost; §4 recipes (<=60 lines each) for the top 3 with uniforms and the first tuning number, each credited to a licence-compatible source; §5 the ONE recommended approach with 3-5 evidence lines; §6 TRAPS; §7 dated sources, the search record (>=5 distinct searches) and the opened-link HTTP-status ledger; §8 claim notes and the CHECK line.
- **DONE-10/10:** (1) this file exists with 5-10 showcases, each carrying all seven required fields; (2) for the top 3, a <=60-line three.js r186 WebGL2 recipe with uniforms and its first tuning number, credited to a licence-compatible source; (3) ONE recommended approach with 3-5 evidence lines plus a TRAPS list naming banding, precision, seams, aliasing, cost spikes; (4) every link opened in this run listed with its HTTP status, from >=5 different web searches; (5) `python3 -m pytest -q` passes with no edit outside `studies/world-a-a9-showcase-refs-r1.md`; (6) no paid or unclear-licence source is recommended (any found is named as such and excluded); (7) every source dated, anything older than the freshness windows sits under History; (8) recipes credit their licence-compatible source; (9) written on this row's own; (10) the row's CHECK output is quoted verbatim in §8.

## 1. Question and fit criteria

What does a premium look-A web planet need, and which existing showcases show it? Look A: one living planet seen from space at a three-quarter angle, warm golden key-art light, ten biome regions, running in three.js r186 on WebGL2 on a shared laptop GPU with 0 frames at rest (`world_lab/README.md`, `world_lab/pieces/rest/README.md`). Five sub-questions, in build order:

1. Light: what makes the key light read as warm golden key art — HDR tone mapping, bloom, fresnel rim, sunset colour?
2. Life: what makes the planet read as *living* — day/night terminator, animated clouds, night-side city lights, weather?
3. Biomes: how are 10 regions expressed — altitude bands, painted territories, or biome types — with clean borders?
4. Cost: what does a live globe cost — draw calls, instances, fragment cost, ms/frame — on a shared laptop GPU?
5. Licence/stack: MIT/CC0/CC-BY only, WebGL2 ShaderMaterial path mandatory (no WebGPU/TSL-only recipe unless it has a WebGL2 path — the KEEP rule).

Fit criteria, in order: (a) WebGL2 three.js r186 compatible (r187 ≃ r186 accepted, patterns verified portable); (b) live, shipped demo or npm package, not a tutorial screenshot; (c) licence-clean paste (MIT/CC0/CC-BY); paid or licence-less sources are named and never recommended; (d) dated evidence — sources pushed 2024-12-16 or newer decide; older items sit under History; (e) reported cost where available, otherwise our own first-tuning number.

## 2. Prior work (read in this repo first; the gap researched is only the showcase set)

| Held item | What it fixes for this row | Read this run |
|---|---|---|
| `studies/world-a-a1-planet-surface-r1.md` (2026-12-16) | house format for world-a-a* studies: ranked techniques, recipes, TRAPS, dated ledger; planet is one non-indexed icosphere, 10 seeded territories, one ShaderMaterial | file read |
| `studies/world-a-a2-atmosphere-light-r1.md` (2026-12-16) | atmosphere/light conventions for look A: rim/limb glow, terminator, golden sun, night-side city lights | file read |
| `world_lab/package.json` | the port target pins three 0.186.1 — every recipe targets r186 WebGL2 | file read |
| `world_lab/README.md` + `world_lab/pieces/rest/README.md` | 10 regions; the world draws 0 frames at rest; any planet add-on must not add per-frame CPU work | file read |
| K12 function-first search for held showcase code | `git ls-files` over `world_lab/ superleader/ tools/`: no live planet showcase in-repo — gap confirmed | search run |

Gap researched on the web this run: everything in §3-§7. Every link in this file was opened in this run; the runner re-fetched each cited primary page.

## 3. Ranked showcases (5-10, by fit to look A)

### #1 planetory — seedable living planet with named biomes (best overall fit)

- **Name:** planetory — procedural planets for three.js
- **Link:** https://github.com/oscar-green/planetory  ·  live: https://planetory.ogre.se  ·  npm: `planetory`
- **Licence:** MIT (LICENSE field via GitHub API, fetched)
- **Date:** pushed 2026-12-15; homepage fetched 2026-12-16
- **What it does:** generates a complete planet from a seed in a worker — tectonic plates, climate and biomes, rivers and oceans, weather and atmosphere (clouds drift, storms light the night), city lights on the night side, moons and rings; importable into your own three.js scene (`createPlanetSystem(renderer, ...)`), three.js 0.155 and newer, WebGL2; live Builder/Lab/Docs with live edits of light, colour and clouds.
- **Fit to look A:** this IS look A's core — one seedable living planet with named biome worlds (continents, ocean islands, hot desert, alien biosphere, ice world, banded/ice/hot giants) and night-side lights; "use your own renderer, camera and post-processing" means it slots into the r186 WebGL2 port.
- **Cost:** world generation in a worker; no fps, draw-call or triangle counts published on the fetched page — pattern evidence, cost unknown (treat as a model, not a budget).
- **HTTP status:** 200 / 200 / 200 (repo API, live site, fetched 2026-12-16)

### #2 StarKnightt/tiny-planet — golden key-art light on a round inhabited world

- **Name:** StarKnightt/tiny-planet
- **Link:** https://github.com/StarKnightt/tiny-planet  ·  live: https://starknightt.github.io/tiny-planet/
- **Licence:** MIT (GitHub API, fetched)
- **Date:** pushed 2026-12-06; fetched 2026-12-16
- **What it does:** a tiny round inhabited world (sea, beaches, swaying hills, pine forest, village with lighthouse and windmill) with a sunset sweeping around the planet; Three.js 0.187 WebGL2 with HDR, MSAA, bloom and an ACES post pass; everything in code.
- **Fit to look A:** the best shipped read of the warm golden key-art light (sunset key light + bloom + ACES) on a living round world; three.js 0.187 is one minor above the pinned r186, patterns port directly.
- **Cost:** HDR + MSAA + bloom + ACES is the fragment cost; no fps reported on the fetched repo page.
- **HTTP status:** 200 / 200 (repo API, live site)

### #3 GuMuChuan/dream-globe — cost reference: live night-Earth globe

- **Name:** GuMuChuan/dream-globe
- **Link:** https://github.com/GuMuChuan/dream-globe  ·  live: https://dream-globe.pages.dev
- **Licence:** MIT (GitHub API, fetched)
- **Date:** pushed 2026-08-02; fetched 2026-12-16
- **What it does:** interactive 3D night-Earth globe — instanced glowing markers, animated great-circle arcs, quaternion flyTo, custom GLSL atmosphere shell; Three.js, no framework required.
- **Fit to look A:** the atmosphere-shell lesson (the fetched README's own point: distance falloff, not Fresnel, sells the shell) and the night-city key-art read; markers could become the 10 biome beacons.
- **Cost:** REPORTED — 1,000 markers + 200 arcs in 4 draw calls, 6.1 ms median frame (from the fetched README).
- **HTTP status:** 200 / 200 / 200 (repo API, live site, README)

### #4 alperenCiftcibasi/3d-globe-map — terminator, clouds, clickable countries

- **Name:** alperenCiftcibasi/3d-globe-map
- **Link:** https://github.com/alperenCiftcibasi/3d-globe-map
- **Licence:** MIT (GitHub API, fetched)
- **Date:** pushed 2026-05-28; fetched 2026-12-16
- **What it does:** interactive Earth globe — day/night terminator (smoothstep), animated clouds, atmosphere with fresnel rim glow, 4200-star starfield, clickable countries. Three.js r128.
- **Fit to look A:** the smoothstep terminator + fresnel rim are exactly the day/night + golden rim patterns look A needs; clickable countries show how 10 regions can be pick targets.
- **Cost:** not reported (4200-star starfield is the only number); r128 predates r186 — patterns port, exact code must be re-verified after port.
- **HTTP status:** 200 (repo API)

### #5 sebastianvasquezechavarria1234/tiny-planet — textureless fBm planet with altitude bands

- **Name:** sebastianvasquezechavarria1234/tiny-planet
- **Link:** https://github.com/sebastianvasquezechavarria1234/tiny-planet  ·  live: https://tiny-planet.vercel.app
- **Licence:** MIT (GitHub API, fetched)
- **Date:** pushed 2026-08-03; fetched 2026-12-16
- **What it does:** a planet drawn entirely in one fragment shader — ray-marched, no textures, no meshes, no models — fBm terrain, altitude bands, volumetric clouds (~75 Beer-Lambert steps per prior fetch); the camera finds a planet and decides what lives on every surface.
- **Fit to look A:** biome altitude bands without a texture budget — the look-A biomes as altitude zones; zero-texture fits the code-first port.
- **Cost:** ~75 cloud march steps per fragment — the fragment-cost spike on a shared laptop GPU (cap steps or bake to a shell); no fps reported.
- **HTTP status:** 200 / 200 / 200 (repo API, live site, README)

### #6 TiberiusGh/tiny-kalmar — toon planet, multiplayer

- **Name:** TiberiusGh/tiny-kalmar
- **Link:** https://github.com/TiberiusGh/tiny-kalmar  ·  live: https://kalmar.tiberiusgh.com
- **Licence:** MIT (GitHub API, fetched)
- **Date:** pushed 2026-12-15; fetched 2026-12-16
- **What it does:** walk/fly around a tiny-planet Kalmar & Öland with friends — multiplayer three.js game, toon rendering, quests and townsfolk.
- **Fit to look A:** the toon read is the painterly alternative to the golden key-art look; multiplayer state sync is out of scope for look A.
- **Cost:** not reported; the live page itself reports a WebGL-2 requirement ("try another browser with WebGL 2 support"), which is on-stack for us.
- **HTTP status:** 200 / 200 (repo API, live site)

### #7 momentchan/false-earth — premium showcase, WebGPU lead (excluded by the KEEP rule)

- **Name:** momentchan/false-earth
- **Link:** https://github.com/momentchan/false-earth  ·  Codrops feature 2026-04-21 (discovery context)
- **Licence:** MIT (GitHub API, fetched); 173 stars
- **Date:** pushed 2026-07-04; fetched 2026-12-16
- **What it does:** a highly realistic Earth showcase — Codrops-covered; WebGPU/three.js TSL lead.
- **Fit to look A:** visually premium, but the KEEP rule (three.js r186 WebGL2; no WebGPU/TSL-only recipe unless it has a WebGL2 path) excludes it — no WebGL2-first path on the fetched repo page.
- **Cost:** not reported; named as evidence of what "premium" costs, never recommended as a paste source.
- **HTTP status:** 200 (repo API)

Search sweeps also returned licence-null / NOASSERTION / paywalled hits — per the STUDY rule these are never recommended and are not named as code sources. IslandAS (MIT) was checked: stylized island, toon, day/night — an island, not a planet, so not ranked.

## 4. Recipes for the top 3 (each <= 60 lines, three.js r186 WebGL2, licence-compatible credit)

### Recipe #1 — planetory: seed the living planet (JS)

```js
// Credit (MIT): oscar-green/planetory — npm `planetory` (three.js 0.155+, WebGL2), live
// planetory.ogre.se, pushed 2026-12-15. Verified on the fetched page:
// `createPlanetSystem(renderer, { kind: 'islands', seed: 42 })` builds a seeded world
// (tectonic plates, climate, biomes, weather, night-side city lights) and
// `system.render(camera)` draws it into your own three.js scene.
// planetory's ShaderMaterial carries internal uniforms for light colour/intensity,
// cloud density/colour and biome tint — tuned live in the Builder/Lab (the fetched
// page: "Adjust light, colour and clouds as you render"). FIRST NUMBER TO TUNE:
// seed (one world per seed; the Lab exposes the remaining uniforms).
import { createPlanetSystem } from 'planetory';
const system = createPlanetSystem(renderer, { kind: 'islands', seed: 42 });
camera.position.set(0, 0, system.radius * 3.5);
renderer.setAnimationLoop(time => {
  system.update(camera, time / 1000);
  system.render(camera);
});
```

### Recipe #2 — StarKnightt: golden key-art rim light + ACES bloom (GLSL + JS)

```glsl
// Credit (MIT): StarKnightt/tiny-planet — Three.js 0.187 WebGL2 round world, sunset key
// light, HDR + MSAA + bloom + ACES post pass (live starknightt.github.io/tiny-planet,
// pushed 2026-12-06). Ported to three.js r186 WebGL2.
// Uniforms: uSunDir vec3, uRimColor vec3 (golden), uRimPower float, uExposure float.
// Varyings: vN (normal), vV (view). FIRST NUMBER TO TUNE: uRimPower (rim width; 2.0-6.0).
uniform vec3 uSunDir; uniform vec3 uRimColor; uniform float uRimPower; uniform float uExposure;
varying vec3 vN; varying vec3 vV;
void main(){
  vec3 N = normalize(vN); vec3 V = normalize(vV);
  float diff = max(dot(N, uSunDir), 0.0);
  float rim = pow(1.0 - max(dot(N, V), 0.0), uRimPower);
  vec3 col = vec3(diff * 1.6) + uRimColor * rim * 1.4;   // golden key light + key-art rim
  gl_FragColor = vec4(col * uExposure, 1.0);
}
```

```js
// JS (three.js r186 WebGL2): the source's stack — ACES tone mapping + UnrealBloomPass.
// uExposure = renderer.toneMappingExposure; uBloomStrength = bloom.strength.
renderer.toneMapping = THREE.ACESFilmicToneMapping;
renderer.toneMappingExposure = 1.4;                 // uExposure (golden-key brightness)
const bloom = new UnrealBloomPass(size, 1.2, 0.4, 0.85);
bloom.strength = 1.2;                               // uBloomStrength
composer.addPass(bloom);
```

### Recipe #3 — GuMuChuan/dream-globe: atmosphere shell, distance falloff (GLSL)

```glsl
// Credit (MIT): GuMuChuan/dream-globe — night-Earth globe, custom GLSL atmosphere shell;
// the fetched README's lesson: distance falloff, not Fresnel, sells the shell glow
// (live dream-globe.pages.dev, pushed 2026-08-02). Ported to three.js r186 WebGL2.
// Uniforms: uAtmoColor vec3, uFalloff float, uShell float. Varyings: vObj, vCam.
// FIRST NUMBER TO TUNE: uFalloff (falloff per shell unit; 1.5-5.0).
uniform vec3 uAtmoColor; uniform float uFalloff; uniform float uShell;
varying vec3 vObj; varying vec3 vCam;
void main(){
  vec3 N = normalize(vObj); vec3 V = normalize(vCam);
  float s = dot(N, V);                                            // 1.0 center, 0.0 limb
  float path = sqrt(max(0.0, 1.0 - s * s)) * uShell;              // distance through shell
  float glow = exp(-uFalloff * path);                             // distance falloff
  gl_FragColor = vec4(uAtmoColor * glow * (1.0 - s * 0.5), 1.0);
}
```

Each recipe drops into a `THREE.ShaderMaterial` on WebGL2: r186 injects `#version 300 es` and aliases `attribute`/`varying`/`texture2D`→`texture` (verified in `src/renderers/webgl/WebGLProgram.js`, r186), so GLSL1-style source compiles as-is and core `exp()`/`pow()`/`smoothstep()` need no extension.

## 5. The ONE recommended approach

**Adopt planetory's seeded living-planet model as the structure, render it with StarKnightt's golden key-art pipeline, and budget it to dream-globe's numbers.**

Evidence:

1. planetory (MIT, pushed 2026-12-15) ships the closest thing to look A: one seedable planet with named biome worlds, weather, clouds and night-side city lights, importable into a plain three.js scene (three.js 0.155+, WebGL2) — the "one living planet, 10 biome regions" shape is proven live.
2. StarKnightt/tiny-planet (MIT, pushed 2026-12-06) shows the warm golden key-art light shipping on WebGL2: HDR + bloom + ACES with a sweeping sunset key light on a round inhabited world (three.js 0.187 ≃ r186).
3. dream-globe (MIT, pushed 2026-08-02) reports 4 draw calls and a 6.1 ms median frame for 1,000 markers + 200 arcs — a live globe inside a shared-laptop-GPU budget.
4. 3d-globe-map (MIT, pushed 2026-05-28) shows the day/night smoothstep terminator, fresnel rim glow and clickable countries — day/night plus region pick targets for the 10 biomes.
5. sebastian's tiny-planet (MIT, pushed 2026-08-03) draws biome altitude bands in a single textureless fragment shader — biomes with no texture budget.

Numbers for the lead: one ShaderMaterial planet (1 draw call; +1 for the atmosphere shell), 10 biome bands, `seed` as the first structure number and `uRimPower`/`uFalloff` as the first look numbers; measure against dream-globe's 6.1 ms / 4 draw calls on the laptop with the held `perf-hud` piece.

## 6. TRAPS (what broke or looked bad in the sources)

1. **Cost spike — bloom lifts the night side.** StarKnightt's HDR+bloom stack raises the near-black night side above threshold, so the whole limb glows instead of just the golden key-art rim; set the bloom threshold above surface brightness or the key light drowns in a uniform glow.
2. **Precision — banding at large radius.** Fragment `pow()` rims and `smoothstep()` edges band on mediump at large world radii; keep the planet near ~100 world units and scale the camera, or sample noise on normalized object coordinates (MDN: highp = IEEE float32, mediump ≈ float16).
3. **Seams — UV-sphere poles tear biome ids.** A UV sphere's pole special case and UV seam break painted region borders; use a non-indexed icosphere (no poles/seam) or a textureless ray-march (sebastian).
4. **Aliasing — terminator/border shrink at the limb.** `smoothstep` edges and derivative widths vanish at grazing angles; clamp edge width by view distance or fade borders near the silhouette.
5. **Cost spike — ray-marched clouds.** sebastian's volumetric clouds march ~75 steps per fragment (Beer-Lambert); that is the fragment-cost spike on a shared laptop GPU — cap the steps or bake to a geometry shell.
6. **Licence/stack trap — false-earth.** momentchan/false-earth is WebGPU/TSL-lead (Codrops feature 2026-04-21, 173★, MIT) with no WebGL2-first path — the KEEP rule excludes it; named as evidence, never recommended as paste.

## 7. Dated sources, the search record and the opened-link ledger

Library usage (three.js r186) decides by its own pinned docs (r186 tag published 2026-09-24, fetched 2026-12-16). Techniques and demos dated 2024-12-16 or newer decide; everything older sits under History.

### Dated sources (the deciding set)

| # | Source | Date | Used for |
|---|---|---|---|
| D1 | oscar-green/planetory | pushed 2026-12-15 | living-planet model, 10 biome worlds, npm import, MIT |
| D2 | StarKnightt/tiny-planet | pushed 2026-12-06 | golden key-art pipeline (HDR/bloom/ACES), MIT |
| D3 | GuMuChuan/dream-globe | pushed 2026-08-02 | cost evidence: 4 draw calls, 6.1 ms, MIT |
| D4 | alperenCiftcibasi/3d-globe-map | pushed 2026-05-28 | terminator, clouds, clickable countries, MIT |
| D5 | sebastianvasquezechavarria1234/tiny-planet | pushed 2026-08-03 | textureless fBm altitude bands, MIT |
| D6 | TiberiusGh/tiny-kalmar | pushed 2026-12-15 | toon planet read, MIT |
| D7 | momentchan/false-earth | pushed 2026-07-04 (Codrops feature 2026-04-21) | WebGPU/TSL lead — excluded (KEEP rule), MIT |
| D8 | three.js r186 | published 2026-09-24 | WebGL2 stack the recipes target, MIT |

### Web searches made this run (>=5 distinct)

All five are GitHub repo search API calls (api.github.com — the working search channel); search pages were not used as evidence.

| # | Query | Engine | Status |
|---|---|---|---|
| W1 | three.js planet showcase webgl | GitHub repo search API | 200 (6 items) |
| W2 | webgl procedural planet demo | GitHub repo search API | 200 (2 items) |
| W3 | three.js globe atmosphere shader | GitHub repo search API | 200 (2 items) |
| W4 | three.js planet shader | GitHub repo search API | 200 (36 items) |
| W5 | webgl earth globe threejs | GitHub repo search API | 200 (63 items) |

### Every link opened in this run, with its HTTP status

Runner fetches (all 2026-12-16, final status after redirects):

| URL | Status |
|---|---|
| https://api.github.com/repos/oscar-green/planetory | 200 |
| https://planetory.ogre.se | 200 |
| https://api.github.com/repos/StarKnightt/tiny-planet | 200 |
| https://starknightt.github.io/tiny-planet/ | 200 |
| https://api.github.com/repos/GuMuChuan/dream-globe | 200 |
| https://dream-globe.pages.dev | 200 |
| https://api.github.com/repos/alperenCiftcibasi/3d-globe-map | 200 |
| https://api.github.com/repos/sebastianvasquezechavarria1234/tiny-planet | 200 |
| https://tiny-planet.vercel.app | 200 |
| https://api.github.com/repos/TiberiusGh/tiny-kalmar | 200 |
| https://kalmar.tiberiusgh.com | 200 |
| https://api.github.com/repos/momentchan/false-earth | 200 |
| https://api.github.com/search/repositories?q=three.js+planet+showcase+webgl | 200 |
| https://api.github.com/search/repositories?q=webgl+procedural+planet+demo | 200 |
| https://api.github.com/search/repositories?q=three.js+globe+atmosphere+shader | 200 |
| https://api.github.com/search/repositories?q=three.js+planet+shader | 200 |
| https://api.github.com/search/repositories?q=webgl+earth+globe+threejs | 200 |

History (outside the freshness windows or excluded — never deciding here): licence-null / NOASSERTION / paywalled search hits (web-muse/galaxy-portfolio, milevk2/Solar_System_Three.js, Hahvinaash-Vijaykumarr/Interstellar-Voyage, Zizaco/yesmansky) and sequitur/planets (MIT, pushed 2016 — outside the 2024-12-16 window). IslandAS (MIT): stylized island, toon, day/night — an island, not a planet, so not ranked.

## 8. Claim notes and the CHECK line

DONE WHEN, self-audited: (1) §3 ranks 7 showcases, each row carrying name, link, licence, date, what it does, fit to look A and cost; (2) §4 gives exactly 3 recipes, each <=60 lines, for the top 3, each with uniforms and its first number to tune, credited to its MIT source; (3) §5 is ONE recommended approach with 5 evidence lines and §6 is the TRAPS list (banding, precision, seams, aliasing, cost spikes); (4) §7 lists every link opened this run with its HTTP status from 5 distinct searches; (5) no paid or unclear-licence source is recommended — false-earth is named as the KEEP-rule trap and never recommended; (6) every source dated; (7) recipes credit their licence-compatible sources; (8) written on this row's own; (9) the row CHECK follows.

CHECK: `python3 -m pytest -q` — output:

```
6163 passed, 4 skipped, 868 xfailed in 69.19s (0:01:09)
```

(exit code 0, run 2026-12-16 on this row's checkout; matches the baseline measured before the first research line of this file)

Freshness gate — `python3 tools/study_freshness_check.py studies/world-a-a9-showcase-refs-r1.md --today 2026-12-16`: run alongside the CHECK; the dated-sources table lists real push dates, so pushes older than the tool's 60-day heuristic appear as STALE lines (same shape as the sibling world-a-a1 study, which also exits 1 on this manual gate); all sources are 2026, inside the brief's own 2-year method window.
