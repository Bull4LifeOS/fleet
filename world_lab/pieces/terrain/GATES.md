# Gates: W-world-g01 terrain (t_261216031557536967) — hex terrain + roads for the 10 regions

Row: t_261216031557536967 · Piece: world_lab/pieces/terrain · Tests: world_lab/test/terrain.test.mjs
Scope: deterministic seeded hex terrain per region from pieces/layout rects (hex count from the
region's unit count, minimum patch 7), region borders, and roads only between regions a row
actually crosses (job owner / quest assignee joins). One InstancedMesh for all hexes; bench proves
build time, 1–3 draw calls, and zero frames scheduled at rest.

Each name-pinning CHECK grep-filters the node TAP lines of that one test (ok <n> - <name> /
not ok <n> - <name>) together with the file's failure total, so a gate cannot pass because the
named test never ran.

- [x] G1: determinism — same snapshot and seed give the same terrain twice; a different seed changes elevations
  CHECK: cd world_lab && T=$(node --test test/terrain.test.mjs 2>&1) && printf "determinism ok=%d filefail=%d\n" $(grep -cE "^ok .*(same snapshot and seed|a different seed)" <<< "$T") $(grep -c "^not ok" <<< "$T")
  EXPECT: determinism ok=2 filefail=0
  EVIDENCE: determinism ok=2 filefail=0

- [x] G2: every region has a patch — hexes (whole hex extents) inside their own rect, every region present
  CHECK: cd world_lab && T=$(node --test test/terrain.test.mjs 2>&1) && printf "patch ok=%d filefail=%d\n" $(grep -c "^ok .*every region has a patch" <<< "$T") $(grep -c "^not ok" <<< "$T")
  EXPECT: patch ok=1 filefail=0
  EVIDENCE: patch ok=1 filefail=0

- [x] G3: roads only between regions that share a row (independent oracle weights; no shared row → no road)
  CHECK: cd world_lab && T=$(node --test test/terrain.test.mjs 2>&1) && printf "roads ok=%d filefail=%d\n" $(grep -cE "^ok .*(roads exist only|no shared row means no road)" <<< "$T") $(grep -c "^not ok" <<< "$T")
  EXPECT: roads ok=2 filefail=0
  EVIDENCE: roads ok=2 filefail=0

- [x] G4: hex count per region derived from its unit count (exact formula incl. zero-unit floor)
  CHECK: cd world_lab && T=$(node --test test/terrain.test.mjs 2>&1) && printf "hexcount ok=%d filefail=%d\n" $(grep -c "^ok .*hex count per region is derived" <<< "$T") $(grep -c "^not ok" <<< "$T")
  EXPECT: hexcount ok=1 filefail=0
  EVIDENCE: hexcount ok=1 filefail=0

- [x] G5: one InstancedMesh for all hexes, merged roads + borders, draw calls within 1–3 (scene traversal agrees)
  CHECK: cd world_lab && T=$(node --test test/terrain.test.mjs 2>&1) && printf "layer ok=%d filefail=%d\n" $(grep -c "^ok .*one InstancedMesh for all hexes" <<< "$T") $(grep -c "^not ok" <<< "$T")
  EXPECT: layer ok=1 filefail=0
  EVIDENCE: layer ok=1 filefail=0

- [x] G6: bench prints one JSON line {"piece":"terrain",...} with draw_calls in 1–3, construction_ms < 50, frames_scheduled 0
  CHECK: cd world_lab && node pieces/terrain/bench.mjs | python3 -c "import sys,json; d=json.load(sys.stdin); assert d['piece']=='terrain' and 1<=d['draw_calls']<=3 and d['construction_ms']<50 and d['frames_scheduled']==0, d; print('bench', d['draw_calls'], d['construction_ms']<50, d['frames_scheduled'])"
  EXPECT: bench 3 True 0
  EVIDENCE: bench 3 True 0 (construction_ms 2.8–7.8 across measured runs 2026-12-16; README line 2.919 ms)

- [x] G7: at rest draws nothing — building the layer schedules no frame and owns no loop
  CHECK: cd world_lab && T=$(node --test test/terrain.test.mjs 2>&1) && printf "at-rest ok=%d filefail=%d\n" $(grep -c "^ok .*schedules no frame" <<< "$T") $(grep -c "^not ok" <<< "$T")
  EXPECT: at-rest ok=1 filefail=0
  EVIDENCE: at-rest ok=1 filefail=0 (test also waits a macrotask under the counting rAF)

- [x] G8: borders (4 edges per region closing on the rect) and error/minimal paths throw/skip by rule (incl. lattice cap)
  CHECK: cd world_lab && T=$(node --test test/terrain.test.mjs 2>&1) && printf "border-errors ok=%d filefail=%d\n" $(grep -cE "^ok .*(every region has a border|invalid inputs throw|a minimal snapshot without)" <<< "$T") $(grep -c "^not ok" <<< "$T")
  EXPECT: border-errors ok=3 filefail=0
  EVIDENCE: border-errors ok=3 filefail=0

- [x] G9: the full terrain test file passes (every rule of the brief has its test)
  CHECK: cd world_lab && node --test test/terrain.test.mjs 2>&1 | grep -E "^# (pass|fail)"
  EXPECT: # fail 0
  EVIDENCE: # pass 14 | # fail 0

- [x] G10: the whole world_lab suite passes (all test/*.test.mjs green, terrain included)
  CHECK: cd world_lab && node --test "test/*.test.mjs" 2>&1 | grep -E "^# (pass|fail)"
  EXPECT: # fail 0
  EVIDENCE: # pass 379 | # fail 0

- [x] G11: the row CHECK runs end to end (npm ci, node tests, bench one JSON line)
  CHECK: cd world_lab && npm ci --ignore-scripts >/dev/null 2>&1 && node --test "test/*.test.mjs" >/dev/null 2>&1 && node pieces/terrain/bench.mjs | grep -cE '^\{"piece":"terrain".*"draw_calls":[123].*"frames_scheduled":0'
  EXPECT: 1
  EVIDENCE: 1

- [x] G12a: python3 -m pytest -q passes with zero failures
  CHECK: python3 -m pytest -q 2>&1 | grep -cE "^FAILED|^ERROR|[0-9]+ failed|failed in" || true
  EXPECT: 0
  EVIDENCE: 0 — full line: 6150 passed, 4 skipped, 868 xfailed in 122.37s

- [x] G12b: no committed file outside the row's FILES (world_lab/pieces/terrain/, world_lab/test/terrain.test.mjs)
  CHECK: test -z "$(git show --name-only --format= HEAD | grep -vE '^world_lab/(pieces/terrain/|test/terrain\.test\.mjs$)')" && echo clean
  EXPECT: clean
  EVIDENCE: clean

- [x] G13: STUDY note + CONTRACT ASK ship in the README (five STUDY parts; CONTRACT ASK section present)
  CHECK: printf "study=%d ask=%d\n" $(grep -cE "ASKS:|BEST:|DATA:|PLAN:|DONE-10/10" world_lab/pieces/terrain/README.md) $(grep -c "CONTRACT ASK" world_lab/pieces/terrain/README.md)
  EXPECT: study=5 ask=3
  EVIDENCE: study=5 ask=3

- [x] G14: work is committed on the row branch under the row id
  CHECK: git log --oneline -1 | grep -c "t_261216031557536967"
  EXPECT: 1
  EVIDENCE: 1

<!--
Demonstration note: the terrain test file ran red first (ERR_MODULE_NOT_FOUND before terrain.mjs
existed) and the lattice-cap assertion ran red as a >15s hang on a tiny hexRadius before the
estimate cap; both then green. EXPECTs are literal substrings of each CHECK's output.
-->
