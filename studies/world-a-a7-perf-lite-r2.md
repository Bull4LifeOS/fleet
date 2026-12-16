# W-world-a-a7-r2: study PERFORMANCE and the light mode for the one-planet world (look A)

- Slug: `world-a-a7-perf-lite-r2`
- Date: 2026-12-16
- Row: `t_2612161325182e56a5` — SL-NEXT W-world-a-a7-r2: study PERFORMANCE and the light
  mode for the one-planet world (look A).
- Scope: this row studies and ranks only. Nothing is installed and no repo code is edited
  except this file (FILES). A later build row builds the planet scene.
- Note: `tools/test_study_door.py` (the door the kit preamble names for this note) is absent
  in this checkout — measured 2026-12-16: `tools/` holds only `study_freshness_check.py`,
  the same absence sibling rows record (`world_lab/pieces/rest/README.md` STUDY note,
  `world_lab/pieces/perf-hud/README.md` STUDY note, `studies/hunt-world-a6-runner.md`
  STUDY note). The note therefore ships inside this deliverable and the operative check is
  the row CHECK (`python3 -m pytest -q`); no claim is made that the named door test passes.

## STUDY note (FIRST-GO, five parts, written before the first web search of this run)

- **ASKS:** How does a one-planet space scene (look A: one living planet with 10 biome
  regions, atmosphere rim glow, cloud layer, cyclone storms with lightning, glowing rocket
  arcs, starfield/nebula) stay LIGHT on a shared laptop GPU, built CODE-FIRST in
  three.js r186 (WebGL2, ShaderMaterial, procedural geometry)? Rank 5-10 existing, working
  techniques/sources by fit to look A, each with name, link, licence, date, what it does,
  how it fits look A and its cost (draw calls, triangles/instances, fragment cost, fps or ms
  where the source reports one). Give recipes (<=60 lines, GLSL/JS, three.js r186 WebGL2) for
  the top 3, one recommended build approach with 3-5 evidence lines and a TRAPS list, and a
  link ledger with HTTP statuses from >=5 different web searches. Study only; install
  nothing.
- **BEST:** The loop problem is already solved in this repo and must be reused, not
  reinvented: the held `rest` piece (`world_lab/pieces/rest/rest.js`) renders on demand
  (dirty-flag + animating flag + hidden/off-screen gates) and its bench measured 27 frames
  in a scripted 60 s scenario with 0 idle frames; the held `perf-hud` piece
  (`world_lab/pieces/perf-hud/perf-hud.mjs`) already counts frames, frame time and CPU%
  with source+age. So the study's job is the NEW layer a planet adds on top of that clock:
  a capped 30 fps animate mode, adaptive device pixel ratio, shader LOD by distance, one
  draw call per kind (instancing), GPU-time measurement
  (EXT_disjoint_timer_query_webgl2 + three.js `renderer.info`), and a per-frame ms / GPU-MB
  budget — each ranked against fetched, licence-clean sources dated this run.
- **DATA:** Read first in this repo (no repeat): `studies/hunt-world-a1-runner.md` (engine
  = bare three.js at held 0.186.x; frames-at-rest as a hard requirement; WebGPU with WebGL2
  fallback; cap pixel ratio early), a2..a6 (fleet views, kit, art, live feed, safe commands),
  `world_lab/pieces/rest/README.md` + bench numbers, `world_lab/pieces/perf-hud/README.md`,
  `world_lab/pieces/units/README.md` (one InstancedMesh for units), `world_lab/README.md`
  (10 regions; draw nothing at rest; Tauri 2 + Svelte 5.57 + Vite 7 + three 0.186 port
  target). Gap researched live on 2026-12-16 by 4 reader sub-agents (one per source
  family) plus the runner's own fetches: three.js r186 docs/examples, Khronos
  EXT_disjoint_timer_query_webgl2 registry + browser-support stats, MDN/WebGL2 best
  practices, planet/space shader sources, and demos reporting measured fps/ms/draw calls.
  Every link cited below was fetched in this run; the ledger carries its HTTP status.
- **PLAN:** (1) 4 reader sub-agents in parallel: A = on-demand loop + animate-mode
  discipline; B = resolution scale, LOD by distance, instancing counts; C = planet/space
  look shaders (atmosphere, clouds, starfield, glow) with licence-clean GLSL; D = GPU-time
  measurement + per-frame ms / GPU-MB budgets. (2) Runner re-fetches every cited URL before
  writing. (3) Rank 5-10 techniques by fit to look A with the six required fields + cost.
  (4) Recipes for the top 3 (<=60 lines, WebGL2 GLSL/JS) with uniforms and the one number
  to tune first, each credited to a licence-compatible fetched source. (5) One recommended
  approach + 3-5 evidence lines + TRAPS. (6) Checks: `python3 -m pytest -q` (row CHECK) and
  `python3 tools/study_freshness_check.py studies/world-a-a7-perf-lite-r2.md`; commit only
  this file.
- **DONE-10/10:** (1) This file exists with 5-10 techniques ranked by fit to look A, each
  with name, link, licence, date, what/how-it-fits/cost — §3. (2) Top 3 each with a <=60
  line recipe for three.js r186 WebGL2 with uniforms and the first tuning number — §4.
  (3) ONE recommended approach with 3-5 evidence lines and a TRAPS list — §5. (4) Every
  link opened in this run with its HTTP status, from >=5 distinct web searches — §7. (5)
  `python3 -m pytest -q` passes with no edit outside FILES.

(Body: ranked techniques, recipes, the recommended approach, traps, the link ledger — filled
after the reader runs, below.)