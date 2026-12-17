# W-world-w4-07 wells & water 3D family — STUDY note

Study date: 2026-12-17.

Written before the first edit on the row (FIRST-GO). The row builds
`world_lab/assets/wells/` only: 4 wells & water variants, each with a
`live_water` element a live reading drives, GLB + Draco copy + two 512 px
previews per model.

- ASKS: one seeded headless Blender script building 4 variants (each
  <= 600 triangles, pivot at base centre, ground at z=0, metres,
  materials only pal_slate / pal_brass / pal_teal / pal_glass /
  live_water), printing one line per model with triangles and bounds;
  one GLB (export_apply) + one Draco copy + two 512 px Cycles previews
  (16 samples, warm sun + cool sky fill, two fixed angles) per model;
  `node --test world_lab/assets/wells/check.test.mjs` passing (12-byte
  header GLB parse, triangle budget, bounds' min y >= -0.001, material
  names); README with family, models, triangles and bytes per model and
  the 2 previews linked. Nothing outside the folder changes.

- BEST: fork the in-repo pattern, build nothing the repo already has.
  make.py adapts `world_lab/assets/signal-boxes/make.py` (wave-4 tip:
  PALETTE dict, Family, box/cylinder/ring helpers, recentre() baking
  world bounds into mesh data so accessor min/max carry them, export_glb
  with export_apply + +Y up, the Cycles preview rig) plus water-tanks'
  cone helper (branch b25c090d, wave 4). check.test.mjs adapts
  `world_lab/assets/beacons-signs/check.test.mjs` (the most complete
  family gate: files exist + non-empty, GLB header/JSON parse, triangle
  budget, bounds, palette names, 512x512 previews that differ,
  KHR_draco_geometry_compression on the Draco copies, a named live
  node). Live-reading contract copies water-tanks' `live_level`: the
  Suite scales/moves the node named live_water with the gauge reading;
  this family renames it live_water per the brief.

- DATA: repo has 5 shipped families (beacons-signs, cranes-gantries,
  pipes-conduits, power-stations, rocks-cliffs) plus signal-boxes (models
  only) and water-tanks on branch b25c090d. No repo-wide test scans
  world_lab/assets (pytest.ini collects tests/ only; world_lab's npm test
  globs test/ only), so the family's own check.test.mjs is the gate, run
  by explicit path. Blender 5.2.6 LTS came from the brief's mirror,
  sha256 verified for linux-x64, runs headless here with no missing
  system libraries. node 22.23.5; the Draco step is the brief's pinned
  `npx --yes @gltf-transform/cli@4.5.1 draco in out --quantize-color 12`.
  `live_water` appears nowhere in the repo (grep: 0 hits) - a new name
  consistent with the live_* convention (live_signal, live_flow,
  live_level, live_label, live_accent). Triangle headroom from siblings:
  ~250-550 tris for 8-14 primitives per model.

- PLAN: (1) this STUDY note; (2) make.py: 4 builders - windlass (stone
  curb, brass rim + windlass + crank, rope, bucket, live_water disc),
  pump (brass body, spout, handle, glass sight tube with a live_water
  column), draw-well (slate curb walls with a low front kerb, brass
  posts, teal shelter roof + windlass, live_water surface), trough
  (slate basin, brass coping, teal standpipe + spout, live_water
  surface); (3) run the build, run the pinned Draco step per model;
  (4) check.test.mjs from beacons-signs with the wells names and a
  live_water node assertion; (5) README with the models table (triangles,
  bytes) and both previews linked; (6) full `python3 -m pytest -q` and
  `node --test world_lab/assets/wells/check.test.mjs` green, then commit.

- DONE-10/10: make.py prints 4 model lines (tris <= 600 each, min z =
  0.000); disk holds 4 GLB + 4 _draco.glb + 8 previews, each GLB under
  400 KB; the Draco copies carry KHR_draco_geometry_compression on every
  primitive; check.test.mjs passes; README lists triangles and bytes per
  model with both previews linked; `python3 -m pytest -q` stays green.

## Sources

- README of this task row, 2026-12-17 (intent, DONE WHEN, FILES).
- `world_lab/assets/signal-boxes/make.py`, 2026-12-17 (build pattern).
- `world_lab/assets/beacons-signs/check.test.mjs`, 2026-12-17 (check
  pattern).
- `world_lab/assets/water-tanks/` on branch b25c090d, 2026-12-17 (the
  live-level contract and the cone helper).
- Blender 5.2.6 LTS linux-x64 tarball + sha256 from the mirror named in
  the README, downloaded and verified 2026-12-17.
- `@gltf-transform/cli@4.5.1` (npm), the README's pinned Draco step,
  2026-12-17.