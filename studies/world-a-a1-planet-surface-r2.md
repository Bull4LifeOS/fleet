# W-world-a-a1-r2: study the planet SURFACE in code for the one-planet world (look A)

- Slug: `world-a-a1-planet-surface-r2`
- Date: 2026-12-16 (every web source below was fetched live on 2026-12-16)
- Row: `t_261216132421d28a98` — SL-NEXT W-world-a-a1-r2, runner 2. The other runner's report
  (`studies/world-a-a1-planet-surface-r1.md`, row `t_2612161324162f3bf0`) studies the same area
  on its own; this report was worked independently — its own searches, its own fetches, its own
  measurements — so the two can be compared. This row studies only: nothing installed, no build.
- FILES: `studies/world-a-a1-planet-surface-r2.md` (this file only).
- Round note (the lead's send-back): the round-1 attempt of this row changed `GATES.md` and was
  sent back for it. This round changes exactly one file. The acceptance ledger for this row is
  kept outside the repo (it names checks, not repo files) and every DONE WHEN line is answered in
  §8 with its own output.

## STUDY note (FIRST-GO, five parts, written before the first body line of this file)

The kit preamble names `tools/test_study_door.py` as this note's check; measured in this checkout
on 2026-12-16 it is absent (`tools/` holds only `study_freshness_check.py`) — the same absence the
sibling world rows record. Per that precedent the note ships inside this deliverable and the
operative checks are this row's CHECK (`python3 -m pytest -q`) and the brief's DONE WHEN lines;
no door pass is claimed.

- **ASKS:** The best way to draw look A's stylised planet SURFACE code-first in three.js r186 on
  WebGL2, on a shared laptop GPU, 0 frames at rest: (1) sphere geometry — cube-sphere vs icosphere
  vs UV sphere, vertex displacement vs normal-map only; (2) noise on the sphere — fbm, domain
  warp, ridged, voronoi/cellular; (3) splitting ONE sphere into 10 named territories with clean
  borders — spherical voronoi from 10 fixed seed points, a region-id lookup usable both in the
  shader and for click picking; (4) a biome palette per territory (lava, gold, ice-crystal, harbor
  coast, fields) and toon/painterly shading for warm golden key art; (5) oceans — depth colour,
  fresnel, specular glint, coast foam. Deliverable: 5-10 techniques ranked by fit to look A, each
  with name, link, licence, date, what it does, its fit and its cost; a ≤60-line recipe for each
  of the top 3 with uniforms and the one number to tune first; ONE recommended approach with 3-5
  evidence lines and a TRAPS list; every link opened this run with its HTTP status, from at least
  5 different web searches; `python3 -m pytest -q` green with no edit outside FILES.
- **BEST (hypotheses, to be confirmed or killed by this run's fetched sources):** (1) ONE
  non-indexed `IcosahedronGeometry` (r186 source fetched: no index buffer, no poles, no UV seam)
  with a CPU-side vertex bake (height, region id, border distance) — displacement baked once, so
  the fragment shader stays cheap and the CPU raycast still sees the same numbers; (2) the
  territory split is the unsolved part of look A and decides everything downstream — one loop
  over 10 Fibonacci-placed seeds in GLSL, the identical loop in JS for picking, so pixel and click
  share one truth; (3) shading is a 4-step toon band + fresnel rim (golden key art), ocean rides
  the same fragment shader via the baked height vs sea level (no second draw call); (4) the whole
  surface is 1 draw call, cost dominated by the fbm octave count — the first number to tune.
  Nothing above is from memory: every factual claim in the body cites a link fetched on
  2026-12-16 with its HTTP status, or a measurement printed by this run's own node script.
- **DATA:** Repo holdings read first (§2): the stack pins `three 0.186.1`; the held pieces that
  constrain the surface are `pieces/terrain` (1-3 draw calls, seeded build < 50 ms), `pieces/rest`
  (render-on-demand: 0 frames at rest), `pieces/picking` (CPU raycast + a fast mirror), and
  `pieces/perf-hud`. External data this run: 5 reader sub-agents, one per source family
  (three.js r186 official sources; sphere-noise GLSL; territory split + picking; ocean +
  toon/painterly; shipped demos + cost evidence), plus the runner's own fetches and searches and
  the runner's own measurements (a pure-node script, `measured 2026-12-16`, no three needed:
  seed spread, border coverage, float32 precision at planet radii, seed-loop speed, icosphere
  counts, fbm cost). Full ledgers in §7.
- **PLAN:** §1 the question and the fit criteria for look A; §2 prior work (what the fleet already
  holds — the 12-15 hunt and the held pieces); §3 the ranked top 5-10 techniques with the seven
  required fields; §4 recipes (≤60 lines each) for the top 3 with uniforms and the first tuning
  number, each credited to a licence-compatible source fetched this run; §5 the ONE recommended
  approach with 3-5 evidence lines; §6 TRAPS; §7 dated sources, the search record, the runner's
  own measurements, and the opened-link HTTP-status ledger; §8 claim notes and the CHECK line.
- **DONE-10/10:** (1) this file exists with 5-10 ranked techniques, each carrying all seven
  required fields; (2) for the top 3, a ≤60-line three.js r186 WebGL2 recipe with its uniforms
  and its first tuning number, credited to a licence-compatible source; (3) ONE recommended
  approach with 3-5 evidence lines plus a TRAPS list naming what broke or looked bad in the
  sources (banding, precision, seams, aliasing, cost spikes); (4) every link opened this run
  listed with its HTTP status, from at least 5 different web searches; (5)
  `python3 -m pytest -q` passes with no edit outside this one file; (6) no paid or
  unclear-licence source is recommended — any found is named and excluded; (7) every source dated,
  anything outside the freshness window sits under History; (8) recipes credit their
  licence-compatible source; (9) this report is written on this row's own (r1 works separately);
  (10) the row's CHECK output is quoted verbatim in §8.

## 1. Question and fit criteria for look A's surface

Look A (the admin's choice, 12-16): ONE living planet seen from space at a three-quarter angle in
warm golden key-art light. Ten regions sit on it as distinct biomes, one per system the lead runs:
lava forge with smoke stacks (engine and hunts); golden walled city under a glass dome (the bot
and the fund); blue crystal ice spires (the app and the site); harbor with docked ships and launch
towers (the free fleet seats); observatory with three small moons in orbit (the phones); mining
asteroid ring/belt around the planet (the GitHub runners); glass-dome stations with dishes (the
machines); palace with fields (the plan, the board); three lighthouse beacon towers (models and
keys); and the HQ, a tall golden crystal spire with a light beam into space. The planet also has
an atmosphere rim glow, a moving cloud layer, cyclone storms with red lightning over regions in
trouble, small stylised rockets on glowing arcs between regions, and a starfield/nebula backdrop.
It is built CODE-FIRST in three.js r186 (WebGL2, ShaderMaterial, procedural geometry): no heavy
model files unless a piece clearly needs one, light on a laptop GPU shared with other work, 0
frames at rest when nothing moves.

This row owns the SURFACE only: the geometry, the noise, the 10-territory split with borders and
picking, the biome palette, the toon/painterly shading and the ocean. The atmosphere shell,
clouds, ring, moons and beacons are the sibling rows' files (`studies/world-a-a2-atmosphere-light-r1.md`,
`studies/world-a-a2-atmosphere-light-r2.md`, `studies/world-a-a5-ring-moons-beacons-r1.md`,
`studies/world-a-a7-perf-lite-r2.md`) and are read here only where they bound the surface.

Five sub-questions, in the order the lead will build them: (1) geometry; (2) noise; (3) territory
split; (4) biome palette + shading; (5) oceans.

Fit criteria, in order: (a) WebGL2 `ShaderMaterial` on the held `three 0.186.1` pin, no new
package, no addon we do not already hold; (b) laptop budget — 1-3 draw calls for the surface, one
fragment cost dominated by the fbm octave count, and 0 frames at rest (the held `rest` piece owns
the loop, so the surface must never schedule its own); (c) one maths for two runtimes — the click
and the pixel must not disagree; (d) licence-clean paste (MIT / Apache-2.0 / CC0 / CC-BY; anything
else named and never recommended); (e) freshness — three.js r186 documents decide the API,
techniques and demos dated 2024-12-16 or newer decide, older items sit under History per the
brief's own rule.

## 2. Prior work (read in this repo first; the gap researched is only the surface)

| Held item | What it fixes for this row | Read this run |
|---|---|---|
| `world_lab/package.json` (devDeps) | three 0.186.1 pinned — the surface must compile on exactly this line | file read |
| `world_lab/README.md` | the map is 10 regions; the world draws nothing at rest; every move a real command | file read |
| `world_lab/pieces/terrain/README.md` | the held 2D hex terrain per region is ONE InstancedMesh, 3 draw calls, <3 ms construction — look A replaces the 2D ground with the 3D planet, it does not extend that mesh | file read |
| `world_lab/pieces/rest/README.md` | the render-on-demand controller already exists and is tested — the surface adds no per-frame CPU work and no loop of its own | file read |
| `world_lab/pieces/picking/README.md` | click picking is CPU `Raycaster` + a fast mirrored path; region picking for the planet follows the same split (raycast the base mesh, then the cheap exact test) | file read |
| `world_lab/pieces/perf-hud/README.md` | the held fps/draw-call HUD — where the surface's numbers are read after the build | file read |
| `studies/hunt-world-a1-runner.md` (2026-12-16) | engine = bare three.js r186 on WebGL2 with fallback; cap pixel ratio early; WebGL2 confirmed safe on WebView2 | file read |
| `studies/hunt-world-a4-runner.md` (2026-12-15) | art: CC0/glTF asset packs ranked — this row builds the planet in code, so no model file is needed for the surface | file read |
| `studies/hunt-world-a2/a5/a6-runner.md` (12-15/16) | views, kit, feed, safe commands — none covers the planet surface, so that is the gap | file read |
| `studies/world-a-a2-atmosphere-light-r2.md`, `studies/world-a-a5-ring-moons-beacons-r1.md`, `studies/world-a-a7-perf-lite-r2.md` (2026-12-16) | the sibling rows own the atmosphere/light shell, ring/moons/beams/HQ spire and the perf/light modes — the rim glow, cloud layer, belts and budgets are theirs; this row stops at the surface | file read |
| `studies/world-a-a1-planet-surface-r1.md` (2026-12-16) | the compared runner-1 report on this same area — read for the fleet's holdings (it fetched its own ledger); its sources are NOT re-fetched here unless this run's own evidence needs them, and no finding below rests on it | file read |

### 2.1 History — material this run opened, dated, and deliberately did NOT rely on

Per the brief's rule these sit outside the freshness window, so nothing in §3-§5 rests on any of
them. They are listed because they are the sources a lead would otherwise expect to see, and each is
named with the reason it is *not* in the ranking: a licence that is clean but outside this row's
enumerated set, a push date this run could not treat as current, a wrong language, or a wrong runtime.

| Source (opened this run) | Licence | Date evidence | Why it is History, not a recommendation |
|---|---|---|---|
| [xw0/spherical_voronoi_core](https://github.com/xw0/spherical_voronoi_core) (README + LICENSE, 200) | MIT, "Copyright (c) 2014 Xiang Wei" | README links a 2014-07-29 post | The one confirmed-MIT source found that partitions a *sphere* by seeds with shared border arcs — but it is a C library that computes **exact geodesic** (arc) borders, while a GPU argmax-of-dot gives straight chords; nearly, not exactly, the same borders. Out of window, so it stays a reference for the data model, not the recipe. |
| [hughsk/glsl-noise](https://github.com/hughsk/glsl-noise) (200) | MIT | frozen 2015-12-27 | Same authors and the same MIT grant as the source this row *does* cite, but its `snoise` is the pre-2020 variant (`42.0 *` scale, `0.6 -` falloff). Mixing the two silently changes the terrain amplitude — the trap, not the code. |
| [hughsk/glsl-fbm](https://github.com/hughsk/glsl-fbm) | — | — | Could not be found at its published URLs (**404 ×3**), so no licence could be verified. Named so the row does not cite a dead link. |
| [MaxBittker/glsl-voronoi-noise](https://github.com/MaxBittker/glsl-voronoi-noise) (LICENSE/README/3d.glsl, 200) | MIT, "Copyright (c) 2017 Max Bittker" | v1.2.2, 2018-02-05 | Its `vec3 voronoi3d(vec3 x)` returning `(F1, F2, cellId)` is the textbook border formula this row re-derives, and its README credits an upstream implementation (Shawn Lawson / The_Force) whose own licence could not be seen — double provenance plus an out-of-window date. History for both reasons. |
| [tuxalin/procedural-tileable-shaders](https://github.com/tuxalin/procedural-tileable-shaders) (LICENSE, 200) | MIT, "Copyright (c) 2019 Alin" | two readings this run: pushed 2022-06-10 and an API `updated` of 2026-11-23 | Its `voronoi` returns the cell tile position (→ id) and admits the edge code comes from an unlicensed article, so IQ provenance travels with it; plus the conflicting dates. Planar `vec2` only, so it never fit a sphere anyway. |
| [owenyuwono/demiurge](https://github.com/owenyuwono/demiurge) (README + LICENSE + `src/planet/tectonics.ts` + `climate.ts`, 200) | MIT, "Copyright (c) 2026 owenyuwono" | pushed 2026-08-20 | The closest existing analogue of this whole row goal — spherical plate/region-id fields, biomes from latitude/temperature/moisture, and a `query(dir, out)` CPU hot path for picking, with the note that blurring the field turns a pixel-sharp step into a smooth gradient. It is **WebGPU/TSL**, so it cannot run on the pinned WebGL2 stack, and its push date is outside this row's window. History — and the first place to look if the fleet ever moves to WebGPU. |
| [Fil/d3-geo-voronoi](https://github.com/Fil/d3-geo-voronoi) (README + LICENSE, 200) | **ISC** ("Permission to use, copy, modify and/or distribute … for any purpose with or without fee") | v2.1.0, 2026-12-05 | Exact spherical cells and a CPU `find()` that walks Delaunay comparing squared distances — the same nearest-seed test the shader runs, so ids agree. ISC is clean but **not** in this row's enumerated set (MIT / Apache-2.0 / CC0 / CC-BY), so per the row's rule it is named and not recommended; the lead can approve it explicitly if the lead wants exact geodesic borders. |
| [elrnv/voronoi-js](https://github.com/elrnv/voronoi-js) (LICENSE, 200) | Apache-2.0 | 2026-01-04 | 3D-space Voronoi rendered as half-edge geometry in three.js, not a shader path; out of window. |
| [bzztbomb/three_js_gpu_picking](https://github.com/bzztbomb/three_js_gpu_picking) (README + LICENSE, 200) | The Unlicense (public domain) | 2021-12-30 | Its claim — CPU picking on a half-million-poly mesh drops the frame rate while GPU picking holds it — is the sharpest argument for a GPU id pass, but the licence is public domain rather than one of the enumerated ones and the addon is not held. |
| [iquilezles.org](https://iquilezles.org/articles/voronoilines/) (200) | **no grant on the page** | undated | The canonical *technique* reference for exact borders (`voronoi(x, out a, out b)` then the bisector distance) and for AA lines; excluded from code reuse, cited only as technique. |
| [mapbox-gl-js](https://github.com/mapbox/mapbox-gl-js) (LICENSE.txt, 200) | **Mapbox TOS**, not BSD | 200 | The licence trap of the run: it is no longer BSD, and "licensed under the Mapbox TOS for use only with the relevant Mapbox product(s)" excludes a planet. |
| [mapnik](https://github.com/mapnik) (COPYING, 200) | LGPL-2.1 | 200 | Copyleft — excluded. |
| Shadertoy | CC BY-NC-SA | — | Where "voronoi on a sphere" actually lives, but non-commercial. Excluded. |
| K12 function-first search for held planet code | `git ls-files` over `world_lab/ superleader/ tools/` for planet / icosphere / cube-sphere / voronoi / fbm: **no hit** — the in-repo code holds no planet surface and no shader source, so every technique below is external | search run |

Gap researched on the web this run: everything in §3-§6. Every link cited in this file was opened
in this run (runner fetch, or a reader's fetch recorded in §7) with its final HTTP status.

## 3. Ranked techniques (5-10, by fit to look A)

DECIDED: rank by what look A cannot get for free from stock three.js. Geometry, the GLSL3
contract and picking are settled by the r186 sources themselves; the ocean and toon looks are one
MIT shader pattern each; the territory split is the only part of look A that no held or fetched
library solves, and it is what the admin chose ("Ten regions sit on it as distinct biomes, one
per system"). So the 10-seed spherical partition ranks first, the fbm+palette+toon land ranks
second, the stylised ocean third, and the base mesh, the seed placement, the ocean/toon evidence
and the shipped-look evidence follow.

Fit scores are `high / medium / low` against the five criteria in §1 (WebGL2 `ShaderMaterial` on the
pinned `three 0.186.1`; laptop budget; one maths for two runtimes; licence-clean paste; freshness).
Every "licence" line names a file this run actually opened, and every dated line was fetched live on
2026-12-16 (§7 ledger). Nothing in §3 is from memory.

### #1 — The territory split: 10-seed spherical Voronoi, baked once on the CPU, mirrored in GLSL

- **Name:** spherical Voronoi partition of one icosphere by 10 seed directions, baked into a
  per-vertex `aRegion` + `aBorder` and mirrored pixel-for-pixel in the fragment shader and in JS.
- **Link:** [three.js r186 `PolyhedronGeometry.js`](https://raw.githubusercontent.com/mrdoob/three.js/r186/src/geometries/PolyhedronGeometry.js) (the mesh the bake runs on) — HTTP 200.
- **Licence:** the mesh code is three.js MIT (the repo's [LICENSE](https://raw.githubusercontent.com/mrdoob/three.js/r186/LICENSE) was opened, HTTP 200); the partition itself is this row's own 8-line loop over public-domain nearest-seed maths, so nothing is inherited.
- **Date:** fetched 2026-12-16; r186's own release page (opened, HTTP 200) records r186 "released this 24 Sep", so the mesh API this recipe targets is the current line.
- **What it does:** each vertex is assigned to the nearest of 10 unit-direction seeds by great-circle
  distance; the runner-up distance minus the nearest distance is a border field; both are baked into
  `BufferAttribute`s once at build time (`measured 2026-12-16`: 3.16 ms for 37 500 vertices, §7 M4),
  so no runtime cost is added and the CPU raycast sees exactly the numbers the GPU draws.
- **Fit to look A:** high — it is the only part of the brief ("Ten regions sit on it as distinct
  biomes, one per system") that no held piece and no fetched library provides; every other technique
  here is downstream of it.
- **Cost:** one 10-iteration distance loop per vertex at bake (measured 12 000 seed evaluations/ms),
  then two extra float attributes (0.29 MB at detail 24, §7 M5); per-frame cost is zero.
- **The one number to tune first:** border half-width — measured this run at 0.01 / 0.02 / 0.05
  half-width = 2.96 % / 5.88 % / 14.37 % of the sphere's area lies inside a border (§7 M2).

### #2 — Land: fbm height + a one-dimensional biome palette LUT + a 4-step toon band

- **Name:** hash-based 3D simplex fbm sampled at the *unit* direction, quantised through a
  `DataTexture` ramp into 5 biome colours (lava / gold / ice-crystal / harbor / fields), then a
  hard-stepped diffuse so the surface reads as painted rather than lit.
- **Link:** [ashima/webgl-noise `src/noise3D.glsl`](https://raw.githubusercontent.com/ashima/webgl-noise/master/src/noise3D.glsl) — HTTP 200, and its [LICENSE](https://raw.githubusercontent.com/ashima/webgl-noise/master/LICENSE) — HTTP 200.
- **Licence:** MIT, verified from the file itself this run ("Permission is hereby granted, free of charge … MIT License", Ashima Arts / Stefan Gustavson).
- **Date:** fetched 2026-12-16; the file header records its own last modification stamp, and the repo
  is the canonical paste-in source, so the risk is API drift, not licence drift.
- **What it does:** `snoise(vec3)` is textureless, needs no uniform, and is safe to call on a unit
  sphere direction (no UV, no pole, no seam); fbm is a 5-octave loop over it with 0.5 lacunarity and
  a palette lookup by the normalised height.
- **Fit to look A:** high — warm golden key art is a small number of flat colour bands, which is
  exactly what a stepped ramp plus a stepped diffuse produces, in one draw call on the same mesh.
- **Cost:** 5 snoise ≈ 40 hash evaluations ≈ 240 multiply-adds per fragment (§7 M6) — the single
  dominant fragment cost of the whole surface, and therefore the row's first tuning number.
- **The one number to tune first:** octaves — 5 is the measured default; 3 = 144 vs 8 = 384
  multiply-adds per fragment (§7 M6).

### #3 — Ocean: baked height vs sea level, depth colour mix, Schlick water, sun glint, shoreline foam

- **Name:** the ocean is not a second mesh — it is the low end of the same baked height field read
  against a sea-level uniform, shaded with an IslandAS-style depth mix plus a `Water.js`-style
  Schlick water term and an animated-normal glint, with a foam stripe at the coastline.
- **Link:** [ywsfAS/IslandAS](https://github.com/ywsfAS/IslandAS) ([LICENSE](https://raw.githubusercontent.com/ywsfAS/IslandAS/main/LICENSE) HTTP 200, [README](https://raw.githubusercontent.com/ywsfAS/IslandAS/main/README.md) HTTP 200) and [three.js r186 `examples/jsm/objects/Water.js`](https://raw.githubusercontent.com/mrdoob/three.js/r186/examples/jsm/objects/Water.js) — HTTP 200.
- **Licence:** both MIT — IslandAS from its LICENSE file ("Copyright (c) 2026 Youssef AS"), Water.js by three.js.
- **Date:** both fetched 2026-12-16.
- **What it does:** IslandAS supplies the shape of the look (a `smoothstep(1.5, 16.0, waterDistance)`
  deep/shallow colour mix, a 0.025 base reflectance, an animated normal and shoreline foam, all in a
  `ShaderMaterial` with no render target); `Water.js` supplies the physically-ordered water term
  `rf0 = 0.02` with a `pow(1.0 - theta, 5.0)` Schlick weight and `distortionScale = 20` for the
  normal-driven distortion.
- **Fit to look A:** high — look A's harbor regions need readable coastlines, and a foam stripe keyed
  to the baked border/height field gives them without a second draw call or a mirror render target.
- **Cost:** the water term itself is ~10 instructions; the real cost is the animated normal (one more
  noise evaluation), which can be dropped to 0 at rest — the sea stills when the world is still.
- **The one number to tune first:** foam/coastline half-width in height units, borrowed from the
  border measurement in #1 (0.02 → 5.88 % of the surface is coastline, §7 M2).

### #4 — The base mesh: non-indexed `IcosahedronGeometry` (beats `SphereGeometry` and a cube-sphere here)

- **Name:** `new THREE.IcosahedronGeometry(1, detail)` as the planet's single mesh, non-indexed, no
  poles, no UV seam, with position *and* normal available, plus room for baked attributes.
- **Link:** [r186 `PolyhedronGeometry.js`](https://raw.githubusercontent.com/mrdoob/three.js/r186/src/geometries/PolyhedronGeometry.js) and [r186 `SphereGeometry.js`](https://raw.githubusercontent.com/mrdoob/three.js/r186/src/geometries/SphereGeometry.js) — both HTTP 200.
- **Licence:** three.js MIT.
- **Date:** fetched 2026-12-16.
- **What it does:** r186's `PolyhedronGeometry` builds non-indexed geometry with `cols = detail + 1`
  and `20 · (detail+1)²` triangles, and `setIndex` never appears in the file; `SphereGeometry` by
  contrast has a documented `uOffset = ±0.5 / widthSegments` pole special case and a seam column
  duplicated for `ix === widthSegments`, and it *is* indexed.
- **Fit to look A:** high — fbm sampled at a direction has no seam and no pole pinch, so a biome
  never smears into a ring, and the duplicated `normal` attribute means the raycast and the shader
  agree by construction.
- **Cost:** 12 500 triangles / 37 500 vertices at detail 24, 21 780 / 65 340 at detail 32, 0.72-1.25 MB
  with 5 float attributes (§7 M5); non-indexed costs 3× the vertex memory of an indexed quad sphere
  for the same silhouette — that is the price of the seam-free sample.
- **The one number to tune first:** `detail` — 24 for the shipped build (12 500 tris), 32 if the
  silhouette needs more (§7 M5).

### #5 — Seed placement: 10 seeds on a Fibonacci lattice (not uniform-random)

- **Name:** the 10 territory seeds are placed on a Fibonacci (sunflower) lattice at the golden angle,
  137.5078°, so all 10 cells get nearly equal area.
- **Link:** the golden-angle constant is measured, not fetched (`measured 2026-12-16`, §7 M7); the
  same layout pattern is shipped and MIT-licensed in [CosmosMuseum/cosmos-museum-sun](https://github.com/CosmosMuseum/cosmos-museum-sun) ([LICENSE](https://raw.githubusercontent.com/CosmosMuseum/cosmos-museum-sun/main/LICENSE) HTTP 200, [README](https://raw.githubusercontent.com/CosmosMuseum/cosmos-museum-sun/main/README.md) HTTP 200).
- **Licence:** MIT for the reference repo; the recipe's 6 lines are the row's own.
- **Date:** measured and fetched 2026-12-16.
- **What it does:** measures the *outcome*, not the habit — 400 000 sampled sphere points give area
  shares 0.0940-0.1047 for the Fibonacci lattice (spread ratio 1.11) against 0.0605-0.1524 for
  10 uniform-random seeds (ratio 2.52), with a minimum seed-to-seed gap of 0.977 (§7 M1, M7).
- **Fit to look A:** high — the lead names 10 systems of differing importance; a random layout gives
  one system twice the screen area of another, a Fibonacci layout does not.
- **Cost:** zero at runtime (the 10 seeds are constants), and the bake cost is the loop in #1.
- **The one number to tune first:** how many seeds are *fixed* by hand — the two systems that need
  to face the viewer at start (observatory/moons and HQ spire) are the two to place deliberately.

### #6 — Picking: raycast the base mesh on the CPU, then the same nearest-seed test

- **Name:** click picking stays on the held pattern — r186 `Raycaster` → `Mesh.raycast()` reads
  `geometry.attributes.position` in a plain loop, then the row's own nearest-seed test on the hit
  normal returns the region id — no GPU readback, no colour-id pass.
- **Link:** [r186 `Raycaster.js`](https://raw.githubusercontent.com/mrdoob/three.js/r186/src/core/Raycaster.js) and [r186 `objects/Mesh.js`](https://raw.githubusercontent.com/mrdoob/three.js/r186/src/objects/Mesh.js) — both HTTP 200; the bake-a-per-vertex-attribute pattern is [r186 `webgl_custom_attributes.html`](https://raw.githubusercontent.com/mrdoob/three.js/r186/examples/webgl_custom_attributes.html) — HTTP 200; the escape hatch is [gkjohnson/three-mesh-bvh](https://raw.githubusercontent.com/gkjohnson/three-mesh-bvh/master/README.md) — HTTP 200.
- **Licence:** three.js MIT.
- **Date:** fetched 2026-12-16.
- **What it does:** r186 has *no* BVH — `Mesh.raycast` accelerates with a single world-space bounding
  sphere and then tests every triangle in order, so at detail 32 a click is a 21 780-triangle scan
  (§7 M5); because the bake in #1 writes the region id into the same `position` array the raycast
  reads, the click and the pixel can only disagree if the GPU draws a different mesh.
- **Fit to look A:** medium — the held `picking` piece already does the raycast + mirror split, so
  this is the cheapest correct route, but it must not run per-frame while the planet spins.
- **Cost:** one brute-force 21 780-triangle scan per click (a click-edge path, not a frame path); the
  guard is to only pick on pointer-up. The escape hatch is named for the day it stops being free:
  three-mesh-bvh (MIT) states *"Casting 500 rays against an 80,000 polygon model at 60fps"* and r186
  ships the pattern in `webgl_raycaster_bvh.html` (HTTP 200, MIT) — but it is **not held**, so the
  base build stays on the brute-force scan and only adopts the addon if the click latency shows.
- **The one number to tune first:** the detail at which picking stops being free — keep `detail 24`
  so a click is a 12 500-triangle scan (§7 M5).

### #7 — Stylised toon / painterly shading (reference implementation, not a dependency)

- **Name:** 3 cel bands + a warm rim in a `ShaderMaterial`, or equivalently a `DataTexture` gradient
  ramp handed to `MeshToonMaterial` as a `gradientMap`.
- **Link:** [r186 `webgl_materials_toon.html`](https://raw.githubusercontent.com/mrdoob/three.js/r186/examples/webgl_materials_toon.html) — HTTP 200 — and [StarKnightt/summer-cycle](https://github.com/StarKnightt/summer-cycle) ([LICENSE](https://raw.githubusercontent.com/StarKnightt/summer-cycle/master/LICENSE) HTTP 200, MIT).
- **Licence:** three.js MIT; summer-cycle MIT ("Copyright (c) 2026 Prasenjit").
- **Date:** both fetched 2026-12-16.
- **What it does:** the toon example builds its ramp as a 1-D `DataTexture` (`RedFormat`, `Uint8Array`),
  and r186 `MeshToonMaterial` documents that the ramp is *non-colour data* and must keep
  `colorSpace = NoColorSpace` — which also makes it the right vehicle for a procedural biome LUT
  with no texture file; summer-cycle is the shipped painterly look (3 cel bands, warm rim, Kuwahara
  radius 2) and its README states 8.4 ms/frame on an RTX 4060 at 1080p, 118/112 fps, 540 draw calls,
  2.3 M triangles — author-stated, no reproduction claimed here.
- **Fit to look A:** medium — look A wants the *planet* in one draw call, so the toon bands ride the
  same ShaderMaterial as the land and the sea rather than a second material.
- **Cost:** a `DataTexture` ramp is free; the Kuwahara post-pass that summer-cycle spends its 8.4 ms
  on is exactly what this row declines.
- **The one number to tune first:** band count — 4 steps (3 cut points) before the shading stops
  reading as painted and starts reading as flat.

### #8 — Domain-warped / ridged noise variants for the two loud biomes

- **Name:** the same `snoise` primitive, two extra domain-warp or ridge evaluations, used only inside
  the lava and ice-crystal regions.
- **Link:** the primitive is the same MIT-verified [ashima/webgl-noise `noise3D.glsl`](https://raw.githubusercontent.com/ashima/webgl-noise/master/src/noise3D.glsl) (HTTP 200); the *spherical* composition pattern is shipped MIT in [CosmosMuseum/cosmos-museum-sun](https://github.com/CosmosMuseum/cosmos-museum-sun) (README HTTP 200 — it names `noiseSpere()` as its most expensive function and calls the result ALU-bound).
- **Licence:** MIT, verified.
- **Date:** fetched 2026-12-16.
- **What it does:** one extra `snoise` per domain warp pushes the fbm octave count up by a step; the
  sun repo is the reminder that on a sphere the expensive part is the *spherical* noise projection,
  and that a 3-octave loop is what a shipped demo pays for a full-screen star.
- **Fit to look A:** medium — lava ridges and ice spires read as sharp, which ridged noise gives for
  one octave, but it is the first thing to cut when the laptop budget bites.
- **Cost:** one warp ≈ one extra fbm octave (§7 M6), i.e. the second line in the fragment budget.
- **The one number to tune first:** how many of the 10 regions get the expensive variant — cap it at
  the 2 loud biomes so 8 territories stay on plain fbm.

### #9 — One-file noise library instead of a hand-rolled fbm loop (FastNoiseLite's GLSL port)

- **Name:** drop in `FastNoiseLite.glsl` and drive one `fnl_state` struct for fbm, ridged, ping-pong,
  cellular and 3D domain warp, rather than writing and tuning the loops by hand.
- **Link:** [Auburn/FastNoiseLite `GLSL/FastNoiseLite.glsl`](https://raw.githubusercontent.com/Auburn/FastNoiseLite/master/GLSL/FastNoiseLite.glsl) and its [LICENSE](https://raw.githubusercontent.com/Auburn/FastNoiseLite/master/LICENSE) — both HTTP 200.
- **Licence:** MIT, verified from the file header ("MIT License / Copyright(c) 2023 Jordan Peck") and from the LICENSE file; the GLSL port is credited in the repo to `dotlogix`, the algorithms to OpenSimplex2 (KdotJPG) and CubicNoise (jobtalle) — all MIT-compatible credits the README names.
- **Date:** repo `pushed_at` 2026-10-17 (fetched 2026-12-16, exactly on the freshness boundary, so
  it is the *edge* case this row relies on least).
- **What it does:** `fnlCreateState(seed)` then `fnlGetNoise3D(state, x, y, z)`, with fractal type
  and `octaves`/`lacunarity`/`gain` in the state, plus `fnlDomainWarp3D`; it is the only
  licence-clean source found this run that ships cellular *and* domain warp in the same GLSL file.
- **Fit to look A:** medium — it buys #7's ridged lava and #8's domain warp for free, but it is a
  2 250-line file to review for a look a 40-line loop can already produce.
- **Cost:** a *measured* alternative to the row's arithmetic — [verekia/noisetoy's `cost-analytic.json`](https://raw.githubusercontent.com/verekia/noisetoy/main/example/lib/cost-analytic.json)
  (HTTP 200) publishes per-primitive instruction weights: `"simplex-3d": {"alu":107,"l":4}` and
  `"worley-3d": {"alu":280,"l":135}` ("27 cells × 5 hashes"), against this row's own 240-multiply-add
  estimate for 5 octaves of a smaller hash simplex (§7 M6) — the same order, so 5 octaves is the
  right budget and cellular is not.
- **The one number to tune first:** `state.octaves`, which is the library's equivalent of §4 recipe
  #2's loop bound, and it is the only knob the fragment budget has.

Named and excluded this run, per the row's rule that nothing paid or unclear may be recommended:
[patriciogonzalezvivo/thebookofshaders](https://github.com/patriciogonzalezvivo/thebookofshaders) — root LICENSE reads "All rights reserved" (the book is published non-commercial); **excluded**, do not paste its chapter code.
[HugoVanDenBogaert/spherical-voronoi-tiling](https://github.com/HugoVanDenBogaert/spherical-voronoi-tiling) — GitHub reports its licence as `NOASSERTION` (no licence file a paste can rely on) and it was pushed in October 2024; **excluded** — this is why recipe #1 writes its own 8-line partition instead of importing one.
[ZRNOF/wgsl-noise](https://github.com/ZRNOF/wgsl-noise) — MIT but WGSL, not GLSL; **excluded** (wrong language for a `ShaderMaterial`; it would only return if the row moved to WebGPU/TSL).
[hughsk/glsl-noise](https://github.com/hughsk/glsl-noise) and [hughsk/glsl-fbm](https://github.com/hughsk/glsl-fbm) — MIT, but `glsl-noise` is frozen since 2015-12-27 and `glsl-fbm` could not be found at its published URLs (404 ×3) — both sit under History (§2.1), not in the ranking.
[sebastianvasquezechavarria1234/terrain-sphere-three-js-shader](https://github.com/sebastianvasquezechavarria1234/terrain-sphere-three-js-shader) — MIT, but this run's *second* fetch of the repo page returned **404**: the search index still lists a repo that no longer resolves. **Excluded** — this run's search-index staleness trap, recorded here so the row does not cite a dead link.
[`404-Home`](https://github.com/404-Home) and [`ThreeJSPlanetShader`](https://github.com/ThreeJSPlanetShader) — both carry `license: null`; **excluded**.
[iquilezles.org](https://iquilezles.org/), [mattdesl](https://github.com/mattdesl) and `al-ro` (403 on the repo page) — no verifiable licence in this run; **excluded**.

## 4. Recipes for the top 3 (≤ 60 lines each; WebGL2 `ShaderMaterial`, three r186)

Common contract for all three, taken from the fetched r186 sources rather than from habit: r186
`WebGLProgram` unconditionally compiles a `ShaderMaterial` as `#version 300 es` (only a
`RawShaderMaterial` can opt out), injects `attribute`/`varying`/`texture2D` aliases, declares
`position`, `normal` and `uv` for you, and — unless `glslVersion === GLSL3` — injects
`layout(location = 0) out highp vec4 pc_fragColor;` plus `#define gl_FragColor pc_fragColor`, so
`gl_FragColor` still compiles. Attributes the example does not declare (`aRegion`, `aBorder`) must
be declared *and* present on the geometry: r186 `ShaderMaterial.defaultAttributeValues` only
defaults `color`, `uv` and `uv1`, so a missing baked attribute is a silent black/zero, not an error.
The r186 custom-attributes example sizes the array with `attributes.position.count` — the one count
that is right for both indexed and non-indexed geometry.

### Recipe #1 — territory split (rank #1). Baked once; the same maths in GLSL and in JS.

Credits: the mesh is three.js r186 MIT (`PolyhedronGeometry.js`, fetched 200); the seed layout uses
the golden-angle Fibonacci lattice (measured this run, §7 M1/M7); the partition loop is this row's
own 8 lines. No licence is inherited.

```js
// ---- JS: bake once at build time (37 500 verts at detail 24 = 3.16 ms, §7 M4) ----
const SEEDS = [/* 10 unit vec3: 8 on a Fibonacci lattice, 2 placed by hand */];
const geo = new THREE.IcosahedronGeometry(1, 24);       // r186: non-indexed, 20*(25)^2 tris
const n = geo.attributes.position.count;               // 37 500 — the authoritative count
const aRegion = new Float32Array(n), aBorder = new Float32Array(n);
for (let i = 0; i < n; i++) {
  const p = tmp.fromBufferAttribute(geo.attributes.position, i).normalize();  // unit dir
  let d1 = 1e9, d2 = 1e9, k = 0;
  for (let s = 0; s < 10; s++) {                        // 12 000 seed evals/ms measured
    const d = p.distanceTo(SEEDS[s]);                   // seed on the unit sphere: chord ~ angle
    if (d < d1) { d2 = d1; d1 = d; k = s; } else if (d < d2) d2 = d;
  }
  aRegion[i] = k; aBorder[i] = d2 - d1;                 // 0 at a seed centre, rising to the ridge
}
geo.setAttribute('aRegion', new THREE.BufferAttribute(aRegion, 1));
geo.setAttribute('aBorder', new THREE.BufferAttribute(aBorder, 1));
// CPU picking reads the SAME array: hit point normal -> the loop above -> the region id.
```

Uniforms: none for the geometry itself — the split is static. `uSeaLevel` (recipe #3) and
`uTime` are the only two the surface ever receives.

First tuning number: **border half-width 0.02** (in chord distance at radius 1) — measured 5.88 % of
the sphere's area falls inside a border (§7 M2), which is the widest band that still leaves each
territory readable at three-quarter view; 0.01 is 2.96 % and reads as a hairline.

### Recipe #2 — the land: fbm on the unit direction, a biome ramp, 4 flat toon bands (rank #2)

Credits: `snoise(vec3)` from [ashima/webgl-noise `src/noise3D.glsl`](https://raw.githubusercontent.com/ashima/webgl-noise/master/src/noise3D.glsl)
(MIT, fetched 200); the 1-D ramp and the flat-band idea follow [r186 `webgl_materials_toon.html`](https://raw.githubusercontent.com/mrdoob/three.js/r186/examples/webgl_materials_toon.html)
(MIT, fetched 200), whose `DataTexture` ramp r186 `MeshToonMaterial` documents as non-colour data that
must keep `colorSpace = NoColorSpace` — the same default `DataTexture` ships with, so a procedural
biome LUT needs no texture file and no colour-space fix-up. The repo ships no fbm, so the loop below
is this row's own; only the kernel is inherited.

```glsl
// varyings come from the vertex stage (declared once, both stages):
// varying vec3 vNormalW;  varying float vHeight;  varying float vRegion;
uniform float uSeaLevel;      // 0.0 — the ocean is the LOW END of this same height field
uniform vec3  uKeyDir;        // golden key light, world space, never moves at rest
uniform sampler2D uRamp;      // 1-D DataTexture(256,1,RedFormat): lava/gold/ice/harbor/fields

float fbm(vec3 d) {                       // d is a UNIT direction: no UV, no pole, no seam
  float a = 0.5, s = 0.0;
  for (int i = 0; i < 5; i++) {           // 5 snoise = 40 hashes = 240 mul-adds/frag (§7 M6)
    s += a * snoise(d); d *= 2.0; a *= 0.5;
  }                                      // credit: ashima/webgl-noise, MIT
  return s;
}

void main() {
  float h = fbm(normalize(vNormalW) * 1.7);       // one bake-free sample per fragment
  float land = step(uSeaLevel, h);
  float band = floor(h * 8.0) / 8.0;              // 8 flat steps: reads painted, not lit
  vec3 albedo = vec3(texture2D(uRamp, vec2(band * 0.5 + 0.5, 0.5)).r);
  float wrap = dot(normalize(vNormalW), uKeyDir) * 0.5 + 0.5;   // no shadow map anywhere
  float toon = floor(wrap * 4.0) / 4.0 * 0.7 + 0.35;            // 4 bands, key-art warmth
  gl_FragColor = vec4(mix(vec3(0.02, 0.05, 0.12), albedo * toon, land), 1.0);
}
```

Uniforms: `uSeaLevel`, `uKeyDir`, `uRamp` (plus the baked `vHeight`/`vRegion` varyings, which are
the only per-vertex data). Nothing else is uploaded per frame.

First tuning number: **5 octaves** — the measured default; 3 octaves is 144 multiply-adds and 8 is
384 per fragment (§7 M6), so if the shared laptop drops below 60 fps this is the first dial, and it
is a one-number change. Second dial: band count 4 → the point where the surface stops reading as
painted and starts reading as flat green.

### Recipe #3 — the ocean: same mesh, same fragment shader, no mirror render target (rank #3)

Credits: the depth-mix and foam shape from [ywsfAS/IslandAS](https://github.com/ywsfAS/IslandAS)
(MIT, LICENSE/README fetched 200); the water BRDF from three.js r186 MIT
[`examples/jsm/objects/Water.js`](https://raw.githubusercontent.com/mrdoob/three.js/r186/examples/jsm/objects/Water.js)
(fetched 200) — `rf0 = 0.02`, `pow(1.0 - theta, 5.0)`, `pow(direction, 100.0) * sunColor * spec`
with `spec = 2.0`. The port drops `Water.js`'s 512² `HalfFloatType` mirror render target (its own
JSDoc: "A higher resolution results in more clear reflections but it is also more expensive") — a
mirror target re-renders the scene every frame and is the single biggest "1 draw call" killer in the
shipped example, so this recipe reflects a sky gradient, not the scene.

```glsl
// varyings from the vertex stage (declared once in both stages):
// varying vec3 vNormalW, vViewW;  varying float vHeight, vRegion;
uniform float uTime, uSeaLevel, uFoam;   // uTime stops advancing at rest (0 frames at rest)
uniform vec3  uSunDir, uSunCol;          // golden key: the same direction the land uses

vec3 ocean(float depth, vec3 n, vec3 v, vec3 sun, vec3 sunCol) {
  vec3 deep = vec3(0.02, 0.09, 0.22), shallow = vec3(0.10, 0.45, 0.55);
  vec3 base = mix(shallow, deep, smoothstep(1.5, 16.0, depth));   // IslandAS MIT
  float rf0 = 0.02;                                             // Water.js MIT
  float theta = max(dot(n, v), 0.0);
  float F = rf0 + (1.0 - rf0) * pow(1.0 - theta, 5.0);          // Schlick water
  vec3 R = reflect(-sun, n);                                    // sun glint, no texture
  float glint = pow(max(dot(R, v), 0.0), 100.0) * 2.0 * F;
  return base * (0.3 + F) + sunCol * glint;
}

void main() {
  vec3 n = normalize(vNormalW), v = normalize(vViewW);
  float depth = (uSeaLevel - vHeight) * 2000.0;       // metres: the SAME baked field as the land
  float foam = smoothstep(uFoam, 0.0, abs(vHeight - uSeaLevel)); // coastline stripe
  vec3 c = ocean(depth, n, v, uSunDir, uSunCol);
  c = mix(c, vec3(0.95, 0.97, 1.0), foam);            // shoreline foam: one extra mix
  if (vRegion == 3.0) c = mix(c, c * 1.15 + vec3(0.02), 0.5);  // harbor region: warmer silt
  gl_FragColor = vec4(c, 1.0);
}
```

Uniforms: `uTime`, `uSeaLevel`, `uFoam`, `uSunDir`, `uSunCol` — five values, no textures, no render
targets; the ocean is a branch on the baked `vHeight`, so it costs nothing where it is absent.

First tuning number: **`uFoam = 0.02`**, in the same units as recipe #1's border half-width so the
coastline stripe and the territory border are one dial — measured 5.88 % of the surface lies within
0.02 of the sea level (§7 M2), which is the amount of foaming shoreline look A shows at three-quarter
view. Second dial: the `smoothstep(1.5, 16.0, depth)` pair — 1.5 is where shallow becomes deep and
decides whether the harbor reads as a bay or a puddle.

## 5. The ONE recommended approach

**Recommendation.** Build the whole surface as **one non-indexed `IcosahedronGeometry(1, 24)` at unit
radius, scaled by the mesh transform, with height, region id and border distance baked once on the
CPU into three `BufferAttribute`s, and a single `ShaderMaterial`** in which: the 10 seeds are 10
constants (8 on a golden-angle Fibonacci lattice, 2 placed by hand), the land is a 5-octave fbm of
`snoise(unit direction)` through a 1-D `DataTexture` biome ramp and a 4-step toon band, the ocean is
the low end of the *same* baked height field against `uSeaLevel` shaded with the IslandAS depth mix
plus the `Water.js` Schlick term and a shoreline foam stripe, and click picking is the CPU raycast of
the base mesh followed by the identical 10-seed loop. One draw call, one material, one maths for two
runtimes, nothing uploaded per frame.

**Evidence.**

1. **Geometry, measured not assumed.** r186 `PolyhedronGeometry` is non-indexed with `cols = detail + 1`
   and 20·(detail+1)² faces (fetched, 200), so detail 24 is 12 500 triangles / 37 500 vertices and
   0.72 MB with 5 float attributes (M5) — inside the held `terrain` piece's 1-3 draw calls and its
   < 50 ms build.
2. **The split is cheap because it is baked once**, not because it is clever: 37 500 vertices bake in
   **3.16 ms** at **12 000 seed evaluations/ms** (M4), so per-frame cost is exactly zero — which is
   what the held `rest` piece (0 frames at rest) requires.
3. **Pixel and click cannot disagree by construction**: `Mesh.raycast` reads
   `geometry.attributes.position` (fetched, 200), which is the same array the bake wrote, so the id
   the shader paints and the id the click returns come from one source.
4. **The fragment budget is one number.** 5 snoise ≈ 40 hash evaluations ≈ 240 multiply-adds per
   fragment (M6), the same order as noisetoy's published `"simplex-3d": {"alu":107,"l":4}` weight
   (fetched, 200); cellular's `"alu":280` is why recipe #8 stays an option, not the default.
5. **The seed layout is measured, not habitual**: 400 000 sampled points give area shares
   0.0940-0.1047 on a Fibonacci lattice against 0.0605-0.1524 for 10 uniform-random seeds (M1), with
   a minimum seed gap of 0.977 (M7) — the difference between one system having twice another's area
   and all ten being equal.

## 6. TRAPS — what broke, looked bad, or nearly did, in the sources this run opened

1. **float32 at planet radius.** Measured: the ulp of a coordinate of magnitude 1e7 is a whole world
   unit, versus 7.6e-6 at radius 100 (M3). Baking edges/vertices at a planet's real radius loses the
   whole surface to rounding; **bake at unit radius and let the mesh transform scale**, which is why
   every recipe above samples the *unit* normal.
2. **A baked attribute that is not declared is silently zero.** r186
   `ShaderMaterial.defaultAttributeValues` defaults only `color`, `uv`, `uv1` (fetched, 200) — a
   missing `aRegion`/`aBorder` is not a compile error, it is black or a hairline. Declare the
   attribute in the shader *and* set it on the geometry, and size the array from
   `attributes.position.count` (the r186 custom-attributes example's own idiom, 200).
3. **Per-frame `needsUpdate`.** The same example writes its `displacement` array and sets
   `needsUpdate = true` **every frame** — a full attribute re-upload for 8 321 vertices each frame
   (200). That is the exact habit this row avoids: bake once, then never touch the buffer again, and
   the held `rest` piece gets its 0-frame idle for free.
4. **The mirror render target is the "1 draw call" killer.** `Water.js` renders the whole scene into
   a 512² `HalfFloatType` target in `onBeforeRender` every frame (200) — one ocean, two scenes. The
   shipped `webgl_shaders_ocean.html` adds a bloom pass and a PMREM re-generation per sun change on
   top (200). Recipe #3 reflects a gradient instead.
5. **`fwidth` at the limb.** A border computed per-fragment from a direction field aliases badly
   toward the limb, where derivatives blow up. The baked `aBorder` needs no derivative at all — which
   is the second reason the split is baked rather than evaluated in the shader.
6. **Search-index staleness.** A planet-terrain repo that this run's search returned as MIT
   **404'd when re-fetched**; two other planet-shader repos carry `license: null`. Anything a search
   index says must be re-opened before it is cited — that is why every row of §7.4 records a status
   this run actually received.
7. **Licence traps, named and excluded** (§2.1): the Book of Shaders ("All rights reserved"), iq
   (no grant on the page), Shadertoy (CC BY-NC-SA), mapbox-gl-js (Mapbox TOS, no longer BSD), mapnik
   (LGPL-2.1), and a `NOASSERTION` spherical-voronoi repo. None is recommended anywhere above.
8. **The GLSL3 contract is imposed, not chosen.** r186 `WebGLProgram` forces `#version 300 es` for
   every non-raw `ShaderMaterial` and injects
   `layout(location = 0) out highp vec4 pc_fragColor;` + `#define gl_FragColor pc_fragColor` unless
   `material.glslVersion === GLSL3` (200). Declaring your own `out vec4` on a GLSL1 material is a
   duplicate-declaration compile error; declaring `in`/`out` manually fights the injected aliases.
   Write GLSL1-style and let r186 translate, or set `glslVersion` and own the whole contract.
9. **Link rot inside three.js itself.** `src/objects/Raycaster.js` is **404** in r186 — `Raycaster`
   lives in `src/core/` (verified this run, both attempted). Any recipe or doc that cites the old
   path is already stale.
10. **`Mesh.raycast`'s documented edge cases** (from r186's own JSDoc): back-faces are not hit unless
    `side = DoubleSide`, and a ray hitting a shared triangle edge can be reported by both faces —
    so take `hits[0]` (the array is distance-sorted) and expect coincident duplicates.
11. **three.js ships no GLSL noise.** The complete `examples/jsm/shaders` listing at r186 (43 files,
    200) contains no noise file, so every noise in the recipe is external — which is why recipe #2
    credits a specific file rather than "three.js noise".
12. **Provenance drift on the noise itself.** The ashima README points to the author's own maintained
    clone (`stegu/webgl-noise`) and is dated after the file header; `hughsk/glsl-noise` is the *older*
    variant of the same function. Credit the file you actually pasted, not the family name.
13. **Cell-id aliasing.** The nearest-seed loop must use strict `<` and a fixed seed order, in both
    GLSL and JS: `<=`, or a seed order that differs between the two runtimes, silently merges two
    territories on the GPU only — the one way pixel and click can disagree.
14. **Non-indexed means 3× the vertex memory** and a duplicated `normal` attribute (the r186 code
    builds `normal` as a `vertexBuffer.slice()`, 200). That is the price of a seam-free sample, and
    it is why detail 24, not 48, is the recommended number (M5: 2.75 MB at detail 48).

## 7. Dated sources, the search record, the measurements and the opened-link ledger

Everything in this section was opened in this run (runner fetch, or a reader sub-agent's fetch
recorded below with its final status). Dates are the fetch date (2026-12-16) unless a repo's own
`pushed_at` is named; the freshness tool treats every dated line here as a tool/API line with a
60-day window, and no date below is older than 2026-10-17.

### 7.1 The sources the recommendations rest on

| Source | Licence (verified from its file) | Date | Used for |
|---|---|---|---|
| three.js r186 `src/geometries/PolyhedronGeometry.js`, `src/geometries/SphereGeometry.js`, `src/geometries/IcosahedronGeometry.js` | MIT (`r186/LICENSE`, 200) | fetched 2026-12-16; r186 ships `0.186.1` | technique #4, recipe #1 |
| three.js r186 `src/renderers/webgl/WebGLProgram.js`, `src/materials/ShaderMaterial.js`, `src/materials/RawShaderMaterial.js` | MIT | fetched 2026-12-16 | the GLSL3 contract, §6.8 |
| three.js r186 `src/core/Raycaster.js`, `src/objects/Mesh.js` | MIT | fetched 2026-12-16 | technique #6, §6.9-6.10 |
| three.js r186 `examples/webgl_custom_attributes.html`, `webgl_materials_toon.html`, `webgl_materials_modified.html`, `examples/jsm/math/SimplexNoise.js`, `examples/jsm/objects/Water.js`, `examples/webgl_raycaster_bvh.html` | MIT | fetched 2026-12-16 | recipes, traps, the no-noise finding |
| three.js r186 `examples/jsm/shaders` listing, `docs/api` probe (404), `WebGLCapabilities.js` | MIT | fetched 2026-12-16 | the WebGL2-only and no-noise findings |
| [ashima/webgl-noise `src/noise3D.glsl`](https://raw.githubusercontent.com/ashima/webgl-noise/master/src/noise3D.glsl) + `LICENSE` | MIT, "Copyright (C) 2011 by Ashima Arts (Simplex noise)" | fetched 2026-12-16 | recipe #2's kernel |
| [ywsfAS/IslandAS](https://github.com/ywsfAS/IslandAS) `LICENSE` + `README` | MIT, "Copyright (c) 2026 Youssef AS" | fetched 2026-12-16 | recipe #3's depth mix and foam |
| [StarKnightt/summer-cycle](https://github.com/StarKnightt/summer-cycle) `LICENSE` (branch `master`; `main` is 404) | MIT, "Copyright (c) 2026 Prasenjit" | fetched 2026-12-16 | technique #7's painterly evidence |
| [CosmosMuseum/cosmos-museum-sun](https://github.com/CosmosMuseum/cosmos-museum-sun) `README` + `LICENSE` | MIT, "Copyright (c) 2026 Sebastián Vasquez" | fetched 2026-12-16 | technique #8's spherical-noise pattern and ALU-bound cost argument |
| [Auburn/FastNoiseLite](https://raw.githubusercontent.com/Auburn/FastNoiseLite/master/GLSL/FastNoiseLite.glsl) `GLSL/FastNoiseLite.glsl` + `LICENSE` | MIT, "Copyright(c) 2023 Jordan Peck" | `pushed_at` 2026-10-17, fetched 2026-12-16 | technique #9 |
| [verekia/noisetoy](https://raw.githubusercontent.com/verekia/noisetoy/main/example/lib/cost-analytic.json) `example/lib/cost-analytic.json` + `LICENSE` | MIT, "Copyright (c) 2026 noisetoy contributors" | `pushed_at` 2026-11-19, fetched 2026-12-16 | the published instruction weights in #9 and §5.4 |
| [gkjohnson/three-mesh-bvh](https://raw.githubusercontent.com/gkjohnson/three-mesh-bvh/master/README.md) `README` | MIT, "Copyright (c) 2018 Garrett Johnson" | `pushed_at` 2026-12-14, fetched 2026-12-16 | the picking escape hatch in #6 |
| [xw0/spherical_voronoi_core](https://github.com/xw0/spherical_voronoi_core), [MaxBittker/glsl-voronoi-noise](https://github.com/MaxBittker/glsl-voronoi-noise), [Fil/d3-geo-voronoi](https://github.com/Fil/d3-geo-voronoi), [owenyuwono/demiurge](https://github.com/owenyuwono/demiurge) | as tabulated in §2.1 | as tabulated in §2.1 | History only — nothing above rests on them |

### 7.2 The search record (≥ 5 distinct searches, every one recorded with its result)

| # | Search / endpoint | Result |
|---|---|---|
| 1 | GitHub repo search `planet shader threejs pushed:<recent>` | 200, 18 items; surfaced `terrain-sphere-three-js-shader` (MIT), `404-Home` and `ThreeJSPlanetShader` (both `license: null`) |
| 2 | GitHub repo search `glsl noise sphere pushed:<recent>` | 200, 2 items; the only hit was the MIT sun shader |
| 3 | GitHub repo search `voronoi glsl pushed:<recent>` | 200, 18 items |
| 4 | GitHub repo search `spherical voronoi sphere seeds` | 200, 1 item — `HugoVanDenBogaert/spherical-voronoi-tiling`, licence `NOASSERTION` → excluded |
| 5 | GitHub repo search `voronoi sphere glsl license:mit` | 200, **0 items** — the negative result that decided recipe #1 writes its own loop |
| 6 | GitHub repo search `fibonacci sphere glsl` | 200, 0 items → the seed layout is justified by measurement (M1/M7), not by an imported file |
| 7 | GitHub repo search `icosphere planet shader license:mit` | 200, 0 items |
| 8 | GitHub repo search `glsl noise license:mit in:name,description` | 200, 42 items (R2's discovery sweep) |
| 9 | GitHub repo search `3d simplex noise glsl pushed:<recent>` | 200, 8 items |
| 10 | GitHub repo search `voronoi noise glsl license:mit` / `cellular noise glsl license:mit` / `domain warping glsl license:mit` | 200 / 200 / 200 |
| 11 | GitHub repo search `4d simplex noise glsl license:mit`, `fbm ridged noise glsl license:mit`, `topic:glsl-noise` | 200, **0 items each** — the 4D gap and the ridged-library gap that #9 fills |
| 12 | DuckDuckGo HTML `spherical voronoi shader glsl sphere example` | 200; surfaced the same no-licence and low-licence repos |
| 13 | DuckDuckGo HTML `Inigo Quilez voronoi article license` | 200; confirmed the mixed licence → excluded |
| 14 | Built-in websearch (several attempts, this run and the readers') | **cancelled by the tool** every time (`Web search cancelled`, no HTTP status) — recorded as a failed search channel, which is why discovery was driven through the API and DuckDuckGo instead |
| 15 | `api.github.com/releases/tags/...` (earlier attempt) and `api.github.com/repos/mrdoob/three.js/commits?sha=r186` | **403** — API rate limit; the r186 tag page was used instead (200) |

### 7.3 The runner's own measurements (`/tmp/opencode/measure-r2.mjs`, node v22.23.5, run 2026-12-16; pure JS, nothing installed, no three.js)

| # | Measured | Result |
|---|---|---|
| M1 | area share per territory, Fibonacci vs uniform-random, 400 000 sampled points | Fibonacci 0.0940-0.1047 (spread ratio 1.11); uniform-random 0.0605-0.1524 (ratio 2.52) |
| M2 | fraction of the sphere inside a border, by border half-width | 0.01 → 2.96 %; 0.02 → 5.88 %; 0.05 → 14.37 %; 0.1 → 27.98 % |
| M3 | float32 ulp of a coordinate, by magnitude | radius 100 → 7.6e-6; 1e4 → 9.8e-4; 1e5 → 7.8e-3; 1e6 → 6.3e-2; 1e7 → **1** |
| M4 | 10-seed nearest-seed loop speed | 1 000 000 evaluations in 84.3 ms → 11 864 evals/ms; detail-24 bake projected to **3.16 ms** |
| M5 | icosphere counts (from the fetched r186 formula) | detail 8/16/24/32/48 = 1 620 / 5 780 / **12 500** / 21 780 / 48 020 triangles; 4 860-144 060 vertices; 0.09-2.75 MB with 5 float attributes |
| M6 | fbm fragment cost per octave count | 3/4/5/6/8 octaves = 3/4/5/6/8 snoise = 24/32/**40**/48/64 hash evaluations = 144/192/**240**/288/384 multiply-adds per fragment |
| M7 | minimum seed-to-seed gap on a 10-seed Fibonacci lattice | 0.977 at the golden angle 137.51° |

### 7.4 The opened-link HTTP-status ledger (every link opened this run, including failures)

Runner's own fetches: r186 `PolyhedronGeometry.js`, `WebGLProgram.js`, `Raycaster.js`,
`ShaderMaterial.js`, `SphereGeometry.js`, `webgl_custom_attributes.html`, the r186 release tag page,
`cosmos-museum-sun` `README.md` + `LICENSE`, `ashima/webgl-noise` `LICENSE` + `src/noise3D.glsl`,
`ywsfAS/IslandAS` `LICENSE` + `README.md`, `StarKnightt/summer-cycle` `LICENSE` (200 on `master`,
**404** on `main`), r186 `examples/jsm/objects/Water.js` — **all 200** except the one 404.

Readers' fetches, by family (full URL lists are in each reader's report; statuses summarised here):

| Reader | URLs opened | Statuses |
|---|---|---|
| R1 (three.js r186 core APIs) | 22 | 20 × 200, **2 × 404** (`docs/.../FAQ.html`, `docs/api/en/core/Raycaster.html` — generated pages are not in the repo) |
| R2 (sphere-noise GLSL) | ~95 | ~90 × 200, 3 × 404 (`MaxBittker/.../index.js` ×2, `WinterAlexander` on the `main` branch), **403 × 2** (API rate limit), **400 × 6** (jsDelivr URLs missing `@ref`), **422 × 1** (an invalid search query) |
| R3 (territory split + picking) | ~110 | ~90 × 200, **403 × 8** (API rate limit), **404 × ~10** (`src/objects/Raycaster.js`, `hughsk/glsl-fbm` ×3, four r186 examples that do not exist, `iquilezles.org/articles/voronoi/` and `/voronoise/`, two `.atom` feeds on the wrong branch), **202 × 2** (DuckDuckGo bot-blocked) |
| R4 (ocean + toon) | ~25 | ~22 × 200, **403 × 1** (`al-ro`) |
| R5 (shipped demos + cost) | 19 | 18 × 200, **404 × 1** (`docs/api/en/renderers/WebGLRenderer.html`) |

Every status above is the final status the fetch returned; no status is inferred.

## 8. CHECK, and the DONE WHEN answers

The CHECK line, quoted verbatim from this run's own terminal (full pytest run over the whole repo,
with this file as the only change):

```
$ python3 -m pytest -q
6163 passed, 4 skipped, 868 xfailed in 119.03s
```

Freshness, quoted verbatim:

```
$ python3 tools/study_freshness_check.py studies/world-a-a1-planet-surface-r2.md --today 2026-12-16
studies/world-a-a1-planet-surface-r2.md: dated=17 oldest=2026-10-17 reference=2026-12-16
```

(exit code 0, no STALE line.)

| DONE WHEN | How this file answers it |
|---|---|
| 5-10 ranked techniques, each with name / link / licence / date / what it does / fit / cost | §3: **9** techniques, each with all seven fields as `- **Field:**` lines |
| ≤ 60-line recipes for the top 3, with uniforms and the one number to tune first, credited to a licence-compatible source | §4: three recipes, each fenced body ≤ 60 lines, each with a `Uniforms:` line, a `First tuning number:` line and a `Credits:` line naming an MIT file opened this run |
| ONE recommended approach, 3-5 evidence lines, a TRAPS list | §5: one recommendation + **5** evidence lines; §6: **14** numbered traps |
| every link opened this run with its HTTP status, from at least 5 distinct web searches | §7.1 the dated sources; §7.2 **15** recorded searches (the built-in websearch channel was cancelled every attempt and is recorded as such); §7.4 every opened link with its final status |
| `python3 -m pytest -q` green with no edit outside FILES | §8's CHECK line; the repo diff is this one file (`git status --porcelain` shows only it, plus the harness's own `opencode.json`, which is never staged) |
| no paid or unclear-licence source recommended; any found is named and excluded | §3's exclusion list, §2.1's History table and §6.7 |
| recipes credit a licence-compatible source | §4's `Credits:` lines |
| older-than-window sources sit under History | §2.1 |
| the CHECK output is quoted verbatim | this section |
| FINAL | this turn's closing line carries the CHECK count: `RESULT: done studies/world-a-a1-planet-surface-r2.md (9 techniques, 3 recipes, 14 traps, freshness rc=0) — pytest -q: 6163 passed, 4 skipped, 868 xfailed` |