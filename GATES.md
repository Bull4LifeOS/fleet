# GATES - t_261217155239bb8609 W-world-w4-11: planters & shrubbery 3D family

Row: build `world_lab/assets/planters/` - 6 seeded Blender-built planter/shrub models
(GLB + Draco + two 512 px previews), the row's node check, and the README.

## Gates

- [ ] G1 STUDY note on disk before the first production edit (ASKS, BEST, DATA, PLAN, DONE-10/10)
  - CHECK: grep -cE "^### (ASKS|BEST|DATA|PLAN|DONE-10/10)$" world_lab/assets/planters/README.md
  - EXPECT: 5
  - EVIDENCE: pending

- [ ] G2 `blender -b --factory-startup --python world_lab/assets/planters/make.py -- <outdir>` builds all 6 variants, seeded, one line per model with triangles and bounds
  - CHECK: /tmp/opencode/blender/blender-5.2.6-linux-x64/blender -b --factory-startup --python world_lab/assets/planters/make.py -- /tmp/opencode/gates_g2 2>&1 | tee /tmp/opencode/g2.log | grep -c "^model planters-"
  - EXPECT: 6
  - EVIDENCE: pending

- [ ] G3 every model line keeps ground at z=0 (min z = 0.000) and the run prints its summary
  - CHECK: grep -c "min=(.*,.*,0.000)" /tmp/opencode/g2.log; grep -c "built 6 model(s)" /tmp/opencode/g2.log
  - EXPECT: 1
  - EVIDENCE: pending

- [ ] G4 each model ships GLB + draco + 2 previews in the committed folder (12 + 12 files)
  - CHECK: ls world_lab/assets/planters/models | wc -l; ls world_lab/assets/planters/previews | wc -l
  - EXPECT: 12
  - EVIDENCE: pending

- [ ] G5 `node --test world_lab/assets/planters/check.test.mjs` passes (the row's own check: GLB parse, triangle budget, bounds min y >= -0.001, material names, draco extension, 512 px previews)
  - CHECK: node --test world_lab/assets/planters/check.test.mjs 2>&1 | tail -3
  - EXPECT: fail 0
  - EVIDENCE: pending

- [ ] G6 seeded build is reproducible: a second fresh build into another outdir produces byte-identical GLBs
  - CHECK: for f in world_lab/assets/planters/models/*.glb; do b=$(basename "$f"); cmp -s "$f" "/tmp/opencode/gates_g2/models/$b" || echo "DIFF $b"; done; echo REPRO_CHECKED
  - EXPECT: REPRO_CHECKED
  - EVIDENCE: pending

- [ ] G7 the repo's suite still passes: python3 -m pytest -q
  - CHECK: python3 -m pytest -q 2>&1 | tail -1
  - EXPECT: 6163 passed
  - EVIDENCE: pending

- [ ] G8 README.md documents family, models, triangles and bytes per model and links 12 previews
  - CHECK: grep -c "previews/planters-" world_lab/assets/planters/README.md; grep -c "| tris\|triangles" world_lab/assets/planters/README.md
  - EXPECT: 12
  - EVIDENCE: pending

- [ ] G9 no secret, home path or long hex/base64 run in any added line (added-lines review rule)
  - CHECK: ! grep -RInE "sk-[A-Za-z0-9]{20,}|[0-9a-fA-F]{32,}|[A-Za-z0-9+/]{40,}|/home/[a-z]+/|/Users/[a-z]+/" world_lab/assets/planters/make.py world_lab/assets/planters/check.test.mjs world_lab/assets/planters/README.md && echo CLEAN
  - EXPECT: CLEAN
  - EVIDENCE: pending

- [ ] G10 per-model triangle budget <= 500 on every model, read from the build's own lines
  - CHECK: awk -F'tris=' '{split($2,a," "); if (a[1]+0 > m) m = a[1]+0} END {print (m > 500) ? "TRI_OVER " m : "TRI_MAX_OK " m}' /tmp/opencode/g2.log
  - EXPECT: TRI_MAX_OK
  - EVIDENCE: pending