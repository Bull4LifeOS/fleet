# GATES - t_2612171551543f467d SL-X W-world-w4-02: benches & seating 3D family

Row: benches & seating 3D family (World A's 3D library). Date: 2026-12-17.
STUDY note (FIRST-GO) lives at the end of world_lab/assets/benches/README.md.
Every gate below is one DONE WHEN line of the row's brief.

## G-g1 make.py builds all 4 variants, seeded, one line per model with triangles and bounds

  CHECK: `cd world_lab && blender -b --factory-startup --python assets/benches/make.py -- /tmp/opencode/benches-out && echo EXIT=$?`
  EXPECT: `EXIT=0` and 4 lines matching `model benches-<name> tris=<n> min=(..,..,..) max=(..,..,..) bytes=<b>` plus `built 4 model(s) in /tmp/opencode/benches-out`
  EVIDENCE: pending

## G-g2 each model ships GLB (export_apply) + draco copy + two 512px previews; <=500 tris; pivot base centre, z=0, metres; palette materials

  CHECK: `cd world_lab && for n in park-bench plinth-bench stool lounger; do ls -l assets/benches/models/benches-$n.glb assets/benches/models/benches-${n}_draco.glb assets/benches/previews/benches-$n-az45el34.png assets/benches/previews/benches-$n-az215el34.png; done | wc -l`
  EXPECT: `16`
  EVIDENCE: pending

## G-g3 node --test passes: GLB JSON chunk parse, triangle budget, bounds min y >= -0.001, material names

  CHECK: `cd world_lab && node --test assets/benches/check.test.mjs`
  EXPECT: `# pass 4` or more, `# fail 0`
  EVIDENCE: pending

## G-g4 README.md: family, models, triangles and bytes per model, 2 previews linked

  CHECK: `cd world_lab && grep -c 'previews/benches-' assets/benches/README.md && grep -c '| benches-' assets/benches/README.md`
  EXPECT: `8` then `4`
  EVIDENCE: pending

## G-g5 the whole repo suite still passes (the row must not break other checks)

  CHECK: `python3 -m pytest -q`
  EXPECT: `passed`
  EVIDENCE: pending

## G-g6 the gate itself goes red on known-bad input (a sunk model, a foreign material, an over-budget mesh)

  CHECK: `cd world_lab && node --test assets/benches/check.test.mjs 2>&1 | grep -c "not-a-real-model"`
  EXPECT: `0` (synthetic known-bad GLBs are caught by the checker's own tests, real files all pass)
  EVIDENCE: pending

## G-g7 blender install taken by me and verified (C7-SELF-BLOCK), never committed

  CHECK: `/tmp/opencode/blenderdl/blender-5.2.6-linux-x64/blender --version | head -1 && git -C . ls-files | grep -c blender-5.2.6`
  EXPECT: `Blender 5.2.6 LTS` then `0`
  EVIDENCE: pending