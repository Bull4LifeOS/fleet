# W-world-a-a5-r1: study the asteroid RING, MOONS, BEACON beams and the HQ spire (area A5 OBJECTS, runner 1 of 2)

- Slug: `world-a-a5-ring-moons-beacons-r1`
- Date: 2026-12-16 (every web source below was fetched live on 2026-12-16)
- Row: `t_261216132454b05675` (SL-NEXT W-world-a-a5-r1). A second runner (r2) studies the same area on its own; the two reports are compared. This row studies only — nothing was installed, no build.
- FILES: `studies/world-a-a5-ring-moons-beacons-r1.md` (this file only).

## STUDY note (FIRST-GO, five parts, written before the first body line of this file)

The kit preamble names `tools/test_study_door.py` as this note's check; measured in this checkout on
2026-12-16 it is absent (`tools/` holds `study_freshness_check.py` only) — the same absence the sibling
world rows record (`studies/hunt-world-a5-runner.md`, `world_lab/pieces/units/README.md:5-10`). Per that
precedent the note ships inside this deliverable and the operative checks are this row's CHECK
(`python3 -m pytest -q`) and the brief's DONE WHEN lines; no door pass is claimed.

- **ASKS:** Find the best existing, working techniques and code for the objects around and on look A's one
  living planet — an asteroid ring/belt (InstancedMesh of noise-displaced rocks, 2k–20k instances, lit to
  match), three small moons on orbits, light beams into space from the three lighthouse beacon towers and
  from the HQ spire (an additive cone with fresnel and a soft falloff, a cheap god-ray look), and a tall
  crystal spire built in code (extruded/lathed shards with an emissive glow) — for three.js r186 on WebGL2,
  code-first, light on a laptop GPU shared with other work, 0 frames at rest. Deliverable: 5–10 techniques
  ranked by fit to look A (name, link, licence, date, what it does, fit, cost); a ≤60-line recipe (GLSL
  and/or JS for three.js r186 WebGL2) for each of the top 3, licence-compatible, with uniforms and the one
  number to tune first; ONE recommended approach with 3–5 evidence lines; a TRAPS list; every link opened
  this run with its HTTP status from ≥5 different web searches; `python3 -m pytest -q` green; no edit
  outside FILES. Research only the gap: the 12-15 hunt already fixed engine/art/feed/commands.
- **BEST:** (hypothesis, to be confirmed or killed by fetched sources this run) instancing wins for the
  belt — ONE `InstancedMesh` whose per-instance matrices are built once on the CPU and whose motion is the
  group's orbit (no per-frame CPU work, so "0 frames at rest" is preserved); the beams are a cone +
  additive/fresnel shader instead of post-process god rays (no extra render targets on a shared GPU); the
  spire is lathe/extrude shards with an emissive fresnel shader rather than a bought model. Nothing here is
  from memory: every factual claim below cites a link fetched on 2026-12-16 with its HTTP status.
- **DATA:** Repo holdings read first (this run): the target stack is pinned in `world_lab/package.json`
  (`three 0.186.1`, `svelte 5.57.1`, `vite 7.3.6`); `world_lab/README.md:9` (draws nothing at rest) and
  `:12-13` (Tauri 2 + Svelte 5.57 + Vite 7 + three.js 0.186); `world_lab/pieces/units/README.md` (the held
  one-InstancedMesh pattern with ranged `instanceMatrix`/`instanceColor` updates); `world_lab/pieces/terrain/README.md`
  (one InstancedMesh for all hexes, ≤3 draw calls, seeded-build < 50 ms); `world_lab/pieces/rest/` (the
  render-on-demand controller). The 12-15 hunt on main (`studies/hunt-world-a1-runner.md` chose bare
  three.js r186; `a2` views; `a3` kit; `a4` art packs; `a5` feed; `a6` safe commands) fixes engine, views,
  kit, art, feed and commands — none of it covers ring/moons/beacons/spire, so that is the gap researched
  here. External data: five reader sub-agents, one per source family (three.js r186 docs; three.js r186
  examples; asteroid-belt techniques; cheap light-beam/god-ray techniques; crystal-spire and moon
  techniques), every link fetched live 2026-12-16 with its HTTP status ledger in §8.
- **PLAN:** §1 question and fit criteria for look A; §2 prior work (this note); §3 the ranked top 5–10
  techniques with name/link/licence/date/what/fit/cost; §4 recipes (≤60 lines each) for the top 3 with
  uniforms and the first tuning number; §5 the ONE recommended approach with evidence lines; §6 TRAPS;
  §7 how each object maps onto look A's ten regions; §8 dated sources, search record and the opened-link
  HTTP-status ledger; §9 claim notes.
- **DONE-10/10:** (1) this file exists with 5–10 techniques, each carrying all seven required fields;
  (2) for the top 3, a ≤60-line three.js r186 WebGL2 recipe with its uniforms and its first tuning number;
  (3) ONE recommended approach with 3–5 evidence lines plus a TRAPS list; (4) every link opened this run
  listed with its HTTP status, from ≥5 different web searches; (5) `python3 -m pytest -q` passes with no
  edit outside `studies/world-a-a5-ring-moons-beacons-r1.md`; (6) no paid or unclear-licence source is
  recommended (any found is named as such and excluded); (7) every source dated, everything older than the
  freshness windows sits under History; (8) recipes credit their licence-compatible source; (9) the report
  is written on this row's own (r2 works separately); (10) the row's CHECK output is quoted verbatim in §9.