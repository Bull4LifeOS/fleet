# STUDY note — row t_261217155200b9e744 (SL-X, W-world-w4-04: street lamps & lights 3D family)

Written before the first code edit of this row (FIRST-GO). The kit's named door check
`tools/test_study_door.py` is absent in this checkout (measured `ls tools/` -> only
`study_freshness_check.py`), the same absence the family precedent
`world_lab/pieces/hud/STUDY-fix.md:1-8` records, so per that house precedent the note ships
inside the deliverable, here in the family folder. The operative checks are the row CHECK
(`node --test world_lab/assets/street-lamps/check.test.mjs`), the Blender build command in
DONE WHEN 1, the gates on `GATES.md` (G1-G12) and `python3 -m pytest -q`; no claim is made that
the named door test passes.

- **ASKS:** Build World A's street lamps and lights family: 4 distinct Blender models, each under
  500 triangles, exported as GLB in our palette (`pal_slate`, `pal_brass`, `pal_teal`, `pal_glass`,
  `live_light`) with a Draco copy and two 512 px previews from two fixed angles. `live_light` is
  the live material: the emissive element a live reading drives, so the Suite must be able to FIND
  it in the GLB — that is why the emissive part is a node named `live_light` and a material named
  `live_light`, both checked here. Pivot at base centre, ground at z=0, metres, on `export_apply`
  baked transforms, seeded so two builds agree byte for byte. Outputs only in
  `world_lab/assets/street-lamps/`; no runner part anywhere else; no hero, no ART-HEROES / ART-UI /
  ART-LIGHT folder touched (they write nothing under `world_lab/assets/` anyway — measured).
  DONE WHEN: the brief's four lines (the build command, per-model artifacts, the node check, the
  README). FILES: the five entries of the brief's FILES list, plus this note and GATES.md.

- **BEST:** The repo already builds 3D families in Blender (measured: six families in
  `world_lab/assets/`, all with the same shape — `make.py`, `check.test.mjs`, `models/`,
  `previews/`, `README.md`), so this row extends the existing pattern rather than inventing one:
  the closest template is `world_lab/assets/beacons-signs/make.py` (4 variants, the same palette,
  the same per-part primitives with applied bevels and baked transforms, the same preview pipeline)
  and its `check.test.mjs` (12-byte header + JSON chunk parse, index-count triangle budget, local
  accessor min y, palette regex). The best version of this row is therefore not "a lamp", it is the
  four lamp archetypes World A actually needs as street furniture, each with a different silhouette
  so a place reads as lit at different scales and heights: a tall civic post (bent arm, one
  lantern), a twin-arm mast (two heads, marks a junction), a bollard (low, marks a walkway edge) and
  a flood arm (a broad head aimed at the ground). Each shares the same construction so a live reader
  can address any of them the same way: a `live_light` node at the emissive core. Measured and
  rejected: a shared single mesh per model (the siblings keep one object per part so a reader can
  find named parts; joining would destroy the `live_light` node contract); bmesh-based geometry (no
  sibling uses it, primitives with applied bevels are the house idiom); an extra `--no-render` flag
  (no sibling has one, and the brief asks for previews always).

- **DATA:** Measured on this checkout 2026-12-17. Environment: Linux x64, node v22.23.5, python
  3.14.4; Blender 5.2.6 LTS was NOT present and was installed from the brief's own mirror
  (`blender-5.2.6-linux-x64.tar.xz`, sha256 `cb46b4a3...` matched the folder's
  `blender-5.2.6.sha256`, `blender --version` -> "Blender 5.2.6 LTS"); nothing Blender is ever
  committed, only its outputs. `npx --yes @gltf-transform/cli@4.5.1` resolves (latest == 4.5.1,
  already in the npx cache; `draco` exposes `--quantize-color`). Sibling baselines read from the
  repo: `beacons-signs/README.md` documents the same build + Draco + check commands and its four
  models at 428-464 triangles, 36-38 KB raw GLB; its `check.test.mjs:20-26` fixes the model list,
  the palette regex `/^(pal_slate|pal_brass|pal_teal|pal_glass|live_[a-z0-9_]+)$/`, the 400 KB raw
  GLB ceiling and the 500 triangle budget. No family, file or test anywhere in the repo mentions
  `street`, `live_light` or a lamp other than `beacons-signs`' own `lantern`
  (`world_lab/assets/beacons-signs/make.py:192`) — so this family is new work, not a rebuild, and it
  must not copy beacons-signs' silhouette. `world_lab/README.md` governs `pieces/` only (no mention
  of `assets/`); no test in `tests/` or `world_lab/test/` reads `world_lab/assets/`, and
  `.github/workflows/superleader_tests.yml` runs only `world_lab/test/*.test.mjs` plus
  `python -m pytest -q`, so the family checks are self-run exactly like every sibling's.

- **PLAN:** (1) GATES.md + this note, before any code. (2) `check.test.mjs` first, written against
  the four model names, run to RED (no models exist yet). (3) `make.py`: the sibling skeleton
  (docstring header, `SEED`, `PREFIX = "street-lamps-"`, `TRI_BUDGET = 500`,
  `GLB_MAX_BYTES = 400*1024`, `PALETTE` with `live_light` emissive strength 2, lazy `import bpy` /
  `mathutils` so the file parses without Blender, `Family`, `box`/`cylinder`/`taper`/`ring`
  wrappers, four builders, `recentre`, `triangles_of`, `export_glb` with `export_apply=True`,
  `setup_lighting` (warm sun + cool sky), `add_preview_ground`, `render_preview`,
  `setup_render` (Cycles CPU, 16 samples, 512 px, fixed seed), `make_camera`, `build_one` which
  enforces the budgets, `main` which prints one line per model with triangles and bounds). One node
  per model is named `live_light`. (4) Run the Blender build, then the Draco step for each GLB,
  then `node --test world_lab/assets/street-lamps/check.test.mjs` to GREEN. (5) `README.md` with
  the measured per-model triangles and bytes and the two preview links each. (6) Re-run the build
  into a second directory to prove the seeded build is byte-identical (determinism gate). (7) Gates
  all checked with evidence, then commit.

- **DONE-10/10:** (1) the brief's build command runs end to end on Blender 5.2.6 LTS and prints
  one line per model with triangles and bounds; (2) each model ships a GLB with `export_apply=True`,
  a Draco copy built by the pinned gltf-transform CLI with `--quantize-color 12`, two 512 px Cycles
  previews at the two fixed angles, <= 500 triangles, pivot at base centre, ground at z=0, metres,
  palette-only material names; (3) `node --test world_lab/assets/street-lamps/check.test.mjs`
  passes, parsing each GLB's JSON chunk from the 12-byte header; (4) `README.md` carries the family,
  the four models with triangles and bytes, and two linked previews each. Upkeep beyond the brief's
  lines: the whole `python3 -m pytest -q` suite green, the seeded build reproducible byte for byte,
  no key, token, account, company or path outside this repo committed, and the commit touching only
  this family folder.