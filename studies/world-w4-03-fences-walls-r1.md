# STUDY — SL-X W-world-w4-03: fences & walls 3D family

Date: 2026-12-17. Row: `SL-X W-world-w4-03: fences & walls 3D family` (this
worktree, branch `burst/t_2612171551576cdc25`). Written before the first code
edit on the row (FIRST-GO), after the parallel reader sweep.

## ASKS (what the brief fixes, verbatim intent)

- World A's admin-rated look is 1/10: buildings and props read as primitives and
  the regions blend with no fill definition. This wave builds the 3D library
  World A draws from. **This row = the fences and walls family.**
- 4 variants, **each under 600 triangles**, exported as GLB **in our palette
  (`pal_slate`, `pal_brass`, `pal_teal`)** with a **Draco copy** and **two 512 px
  previews**.
- Runner parts go in `world_lab/assets/fences/`; **nothing else**. No other open
  row writes that folder. No runner makes a hero building.
- Blender 5.2.6 LTS, headless, on the laptop or any Linux runner (download +
  sha256 + apt libs recipe given). Never commit Blender itself. **Each GLB under
  400 KB raw.**
- DONE WHEN: (1) `blender -b --factory-startup --python
  world_lab/assets/fences/make.py -- <outdir>` builds all 4 variants, seeded,
  printing one line per model with triangles and bounds; (2) each model: GLB
  (`export_apply=True`), Draco copy (`npx --yes @gltf-transform/cli@4.5.1 draco
  in out --quantize-color 12`), a 512 px preview from 2 fixed angles (Cycles
  CPU, 16 samples, warm sun + cool sky fill); ≤600 tris per model; pivot at base
  centre, ground at z=0, metres; materials named `pal_slate`, `pal_brass` or
  `pal_teal`; (3) `node --test world_lab/assets/fences/check.test.mjs` passes:
  parses each GLB's JSON chunk (12-byte header, then JSON chunk), checks
  triangle budget, bounds' min y >= -0.001, material names; (4) README.md in the
  folder: family, models, triangles and bytes per model, 2 previews linked.

## BEST (what already exists — reuse, never rebuild)

The repo already has **six Blender-built asset families** following one exact
pattern: `beacons-signs`, `cranes-gantries`, `pipes-conduits`, `power-stations`,
`rocks-cliffs`, `signal-boxes`. Each = `make.py` (seeded `bpy` script) +
`check.test.mjs` (node:fs GLB parser, no packages) + `README.md` + `models/`
(`<family>-<model>.glb`, `..._draco.glb`) + `previews/`
(`<family>-<model>-<angle>.png`). Evidence:

- `world_lab/assets/signal-boxes/make.py` — closest sibling (same w4 wave,
  identical 600-tri budget, palette, angles, preview render code).
- `world_lab/assets/pipes-conduits/make.py` — 300-tri budget, same helpers.
- `world_lab/assets/beacons-signs/check.test.mjs:143-159` — the real Draco gate
  (`KHR_draco_geometry_compression` on every primitive, not just a filename).
- `world_lab/assets/pipes-conduits/README.md:20-25` — the pinned gltf-transform
  Draco recipe.
- `world_lab/assets/cranes-gantries/make.py:19-21` — the unit/pivot rule
  (Blender Z-up, base at z=0, exported +Y up, floor contact at y=0, pivot base
  centre, metres), baked by `recentre()` (`signal-boxes/make.py:234-257`).

So this row is **an extension of an existing, working pattern** (class 2 —
reuse), not a new module: the fences family follows the sibling contract exactly
so the Suite's asset bank can drop the GLBs in with no port work.

## DATA (measured on this machine, 2026-12-17)

- `blender --version` → **Blender 5.2.6 LTS** (installed by this row per the
  brief's recipe: `mirrors.ocf.berkeley.edu/blender/release/Blender5.2/
  blender-5.2.6-linux-x64.tar.xz`, 384,196,244 bytes, sha256
  `cb46b4a3f2cb033e4a1813d024ca5b184bd8738194e5aca8e6d313cd8a4cde4e` — checked
  against `blender-5.2.6.sha256` from the same folder: **OK**). No apt libs were
  missing on this runner.
- Smoke test in `/tmp` (a cube → GLB + 64 px Cycles render) → both work
  headless: `bpy` export via `addon_utils.enable("io_scene_gltf2")` and
  `bpy.ops.render.render` on CPU.
- `node v22.23.5`, `npx 10.9.9`, `npx --yes @gltf-transform/cli@4.5.1
  --version` → **4.5.1** (network reachable).
- Python 3.14.4; `pytest.ini` → `testpaths = tests`, so the repo suite is
  `python3 -m pytest -q` over `tests/` (nothing there imports
  `world_lab/assets`, so the family check stays the row's own node gate, as with
  every sibling family).
- Triangle cost of the shared helpers (measured with the sibling primitive
  helpers, Blender 5.2.6): a plain cube = 12 tris; cube with the 2-segment
  bevel = 108 tris; 6-vertex cylinder = 20 tris (NGON caps); torus 8×3 = 48
  tris. Budget 600 per model ⇒ a fence of 2 end posts (12 tris each, no bevel
  on small posts), a capping rail, 2 mid rails and 9-10 pales (12 tris each)
  lands near 230-330 tris with detail to spare.

## PLAN

1. STUDY note (this file) → `studies/world-w4-03-fences-walls-r1.md`.
2. **Test first**: `world_lab/assets/fences/check.test.mjs` — the same GLB JSON
   parser as the siblings (12-byte header, then the JSON chunk), with the row's
   constants (`TRI_BUDGET = 600`, palette `^(pal_slate|pal_brass|pal_teal)$`,
   `GLB_MAX_BYTES = 400 KiB`, preview tags `az45el34` / `az215el34`), plus the
   sibling-quality gates: every model ships GLB + Draco copy + two previews;
   each GLB parses; triangle budget; min y >= -0.001; palette-only materials;
   previews are 512×512 PNGs and the two angles of one model differ; the Draco
   copy really carries `KHR_draco_geometry_compression`; each model exposes a
   node named `cap` (the family's crisp top edge) and uses all three palette
   materials.
3. Watch it fail (no `models/`, no `previews/` yet — red for the right reason:
   missing artifacts, not a typo).
4. `world_lab/assets/fences/make.py` — the sibling pattern extended to the
   fences family: `SEED = 20261217`, `PREFIX = "fences-"`, palette of the three
   named materials, helpers `box` / `cylinder` / `torus` (bevel + flat shade,
   applied), `recentre()` baking world bounds (ground at 0, pivot base centre),
   `triangles_of()` guard against the 600 budget, GLB export with
   `export_apply=True`, Cycles CPU 16-sample previews from the two fixed angles
   (warm sun (1.0,0.72,0.45) + cool sky fill (0.20,0.30,0.55)), one printed line
   per model with triangles and bounds.
5. Four variants, each a clear silhouette that gives the regions their fill
   definition (the row's intent):
   - `picket-fence` — open timber/brass picket fence, 2 m run, 1.05 m tall:
     two slate posts, brass `cap` capping rail, two mid rails, 9 pales.
   - `stone-wall` — solid slate wall segment, 2 m long, 1.4 m tall: plinth,
     stacked panels, brass `cap` coping course.
   - `wall-corner` — the same wall language turned 90° with an inner pier, so
     wall runs join and regions close.
   - `chainlink-fence` — wire boundary: three slate posts, brass `cap` tops and
     tensioners, teal mesh strands and pales of the weave.
6. Build into a scratch outdir, read the printed lines, fix anything over budget
   or over 400 KB, then build into the folder itself.
7. Draco copy per model with the pinned CLI; run `node --test
   world_lab/assets/fences/check.test.mjs` to green.
8. `world_lab/assets/fences/README.md` — family, models table (triangles,
   bytes, both previews linked), palette, build/check/Draco commands.
9. Whole repo suite `python3 -m pytest -q`; commit; then parallel re-checks.

## DONE-10/10

1. `blender -b --factory-startup --python world_lab/assets/fences/make.py -- <outdir>`
   builds all 4 variants seeded, one line per model with triangles and bounds —
   verify with fresh output pasted on the row.
2. Per model: GLB (`export_apply=True`), Draco copy, two 512 px Cycles previews
   (16 samples, warm sun + cool sky), ≤600 tris, pivot base centre, ground
   z=0, metres, materials `pal_slate`/`pal_brass`/`pal_teal` — verified by
   `check.test.mjs` + the printed lines.
3. `node --test world_lab/assets/fences/check.test.mjs` passes — fresh output.
4. README.md in the folder with family, models, triangles and bytes per model,
   both previews linked per model.
5. Whole repo suite `python3 -m pytest -q` green (S01 evidence).
6. Files exactly as FILES names: `make.py`, `check.test.mjs`, `README.md`,
   `models/`, `previews/` — nothing else in the folder.