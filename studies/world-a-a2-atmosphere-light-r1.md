# W-world-a-a2-r1: study ATMOSPHERE, sun and night side for the one-planet world (look A)

- Slug: `world-a-a2-atmosphere-light-r1`
- Date: 2026-12-16 (all web facts fetched live this run; nothing below is from memory)
- Row: `t_261216132426d685d6` — SL-NEXT W-world-a-a2-r1, area A2 ATMOSPHERE & LIGHT, runner 1
- Scope: **this row studies only**. It installs nothing and edits no code. Its one file is
  `studies/world-a-a2-atmosphere-light-r1.md`; every later land row builds from it.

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
  `world_lab/pieces/{rest,terrain,daylight,weather,firefx,scene,units}`, `world_lab/package.json`,
  `world_lab/data/snapshot/world.json` — measured this run: **zero** prior in-tree work on atmosphere,
  limb glow, Rayleigh/Mie or fresnel shells (grep for `atmosphere|fresnel|rayleigh|limb glow` over
  `studies/`, `world_lab/`, `tools/` returns no files), so §3-§5 are pure gap research. Web gap
  researched this run with five reader sub-agents (one per source family), the distinct web searches
  of §8 and the fetch ledger of §9 with an HTTP status per link.
- **PLAN:** §1 question; §2 prior holdings; §3 the six sub-problems of the area; §4 the ranked
  techniques with costs; §5 ONE recommended approach + TRAPS; §6 three paste-ready recipes (<=60 lines
  each, GLSL/JS for three.js r186 WebGL2, licence-compatible); §7 what the build row must do next;
  §8 search record; §9 fetch ledger.
- **DONE-10/10:** this file exists; 5-10 techniques ranked each with name, link, licence, date, what,
  fit and cost; the top 3 each have a <=60-line recipe with uniforms and the one number to tune
  first; ONE approach with 3-5 evidence lines and a TRAPS list; every link opened this run is listed
  with its HTTP status, from >= 5 distinct web searches; `python3 -m pytest -q` passes with no edit
  outside FILES.

<!-- RESEARCH FAN-OUT: 5 reader sub-agents launched in one message after this note. -->