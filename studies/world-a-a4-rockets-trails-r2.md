# W-world-a-a4-r2: study ROCKETS, flight arcs and TRAILS for the one-planet world (look A)

- Slug: `world-a-a4-rockets-trails-r2`
- Date: 2026-12-16
- Row: `t_2612161324506b1ab9` — SL-NEXT W-world-a-a4-r2: study ROCKETS, flight arcs and TRAILS for
  the one-planet world (look A).
- Scope: this row studies and ranks only. Nothing is installed and no repo code is edited except
  this file (FILES). A later build row builds the rockets. Another runner studies this same area
  on its own (r1); the two reports are compared, so this file is worked on its own.
- Note: `tools/test_study_door.py` (the door the kit preamble names for the FIRST-GO note) is
  absent in this checkout — measured 2026-12-16: `tools/` holds only `study_freshness_check.py`,
  the same absence sibling rows record (`studies/world-a-a7-perf-lite-r2.md` header note,
  `world_lab/pieces/unit-trails/README.md` STUDY note). The note therefore ships inside this
  deliverable and the operative check is the row CHECK (`python3 -m pytest -q`); no claim is made
  that the named door test passes.

## STUDY note (FIRST-GO, five parts, written before the first web search of this run)

- **ASKS:** Rank 5-10 existing, working techniques/sources for look A's rockets and their
  flights, by fit to look A, each with name, link, licence, date, what it does, how it fits look
  A and its cost (draw calls, triangles or instances, fragment cost, fps or ms where the source
  reports one). Give recipes (<= 60 lines, GLSL and/or JS for three.js r186 WebGL2, credited to
  a licence-compatible source) for the top 3, each with its uniforms and the one number to tune
  first. Give ONE recommended approach for our build with 3-5 lines of evidence and a TRAPS list
  (what broke or looked bad in the sources: banding, precision, seams, aliasing, cost spikes).
  List every link opened in this run with the HTTP status it returned, from at least 5 different
  web searches. Study only; install nothing; `python3 -m pytest -q` passes with no edit outside
  FILES. The area: a rocket model built from primitives (LatheGeometry body, fins, nose, flame)
  that reads well at 20-60 px; arcs between two points on a sphere (a great-circle path lifted
  above the surface, bezier or slerp); a glowing trail that costs little (shader ribbon, fading
  tube, instanced points); 50-200 rockets at once with instancing; a launch and a landing; and
  click picking of one rocket — CODE-FIRST in three.js r186 (WebGL2, ShaderMaterial), no heavy
  model files unless a piece clearly needs one, light on a laptop GPU shared with other work,
  0 frames at rest when nothing moves.
- **BEST (hypothesis, to be confirmed or killed by fetched sources this run):** ONE
  `InstancedMesh` for rocket bodies (LatheGeometry body + primitive fins/nose merged into one
  low-poly geometry, per-instance matrices uploaded per rocket per frame — a few hundred 4x4
  matrices is kilobytes, not a GPU problem), a second InstancedMesh for additive flame cones
  sharing the same matrices with a per-instance thrust attribute, flight arcs as CPU-side
  great-circle/bezier curves evaluated per rocket into a single rebuilt BufferGeometry (a
  camera-facing ribbon whose alpha fades with age), and `Raycaster` against the body
  InstancedMesh's `instanceId` for picking — all driven by the caller's clock through the held
  `rest` piece so nothing animates at rest. Each of the four parts is to be ranked against
  fetched, licence-clean, dated sources below, and the ranking may kill any part of it.
- **DATA (read first in this repo, no repeat; the gap is then researched live):** the 12-15
  world hunt `studies/hunt-world-a1-runner.md` (engine = bare three.js at the held pinned
  0.186.x; frames-at-rest a hard requirement; WebGPU with WebGL2 fallback; cap pixel ratio
  early; `InstancedMesh` raycast returns `instanceId`; labels via CSS2DRenderer) and
  `hunt-world-a4-runner.md` (the asset hunt: CC0 packs ranked, nothing rocket-shaped in them,
  which is why this area is code-first). The held pieces that this row's techniques must plug
  into: `world_lab/pieces/units/` (one InstancedMesh for units), `world_lab/pieces/picking/`
  (click selection), `world_lab/pieces/unit-trails/` (pure trail data from the replay journal —
  the data half of a trail, no renderer, aging as a pure function at a pinned time),
  `world_lab/pieces/roadflow/` (motion on a render-on-demand clock: pulses along straight
  layout roads, `tick`/`needsFrame` the rest loop calls, one InstancedMesh with
  `sync(atMs)`, no timers of its own), `world_lab/pieces/rest/` (0 frames at rest, measured),
  `world_lab/pieces/daylight/` (the one sun model). Gap researched live on 2026-12-16 by 5
  reader sub-agents (one per source family) plus the runner's own re-fetches of every cited
  URL.
- **PLAN:** (1) 5 reader sub-agents in ONE message, one per source family: R1 = three.js r186
  first-party (LatheGeometry, InstancedMesh + raycast/instanceId, ShaderMaterial GLSL1→300es
  path, curves incl. bezier/Frenet frames, additive Points, additive blending, LOD, glow
  sprites, the official instancing/points examples, r186 release records); R2 = procedural
  rocket bodies, fins, nose cones, engine bells and flame/exhaust shaders from open demos;
  R3 = trail techniques (camera-facing shader ribbons, fading tubes, instanced streak quads,
  CPU-rebuilt ribbons) with costs and traps; R4 = arcs between two points on a sphere
  (great-circle/slerp, lifted bezier control points, globe-arc demos and their dash-animation
  shaders); R5 = instancing scale (50-200 rockets in one draw call), launch/landing anim,
  picking an instanced rocket, small-object readability at 20-60 px, glow sprite and additive
  traps. (2) The runner re-fetches every cited URL before writing. (3) Rank 5-10 techniques by
  fit to look A with the six required fields + cost. (4) Recipes for the top 3 (<= 60 lines,
  WebGL2 GLSL/JS) with uniforms and the first tuning number, each credited to a
  licence-compatible fetched source. (5) ONE recommended approach + 3-5 evidence lines + TRAPS.
  (6) Checks: `python3 -m pytest -q` (row CHECK) and `python3 tools/study_freshness_check.py
  studies/world-a-a4-rockets-trails-r2.md`; commit only this file.
- **DONE-10/10:** (1) This file exists with 5-10 techniques ranked by fit to look A, each with
  name, link, licence, date, what it does, how it fits look A and its cost — §3. (2) Top 3 each
  with a <= 60 line recipe for three.js r186 WebGL2 with uniforms and the first tuning number —
  §4. (3) ONE recommended approach with 3-5 evidence lines and a TRAPS list — §5. (4) Every
  link opened in this run with its HTTP status, from >= 5 distinct web searches — §7. (5)
  `python3 -m pytest -q` passes with no edit outside FILES.

(Body: ranked techniques, recipes, the recommended approach, traps, the link ledger — filled
after the reader runs, below.)