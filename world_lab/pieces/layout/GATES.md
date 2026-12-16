# Gates: W-world-layout (t_26121523471330c895) — the 10 regions and every unit inside its own

Row: t_26121523471330c895 · Piece: world_lab/pieces/layout · Tests: world_lab/test/layout.test.mjs
Scope: layout(snapshot, {width, height, seed}) sizes the 10 region rects by quantised holds
(units+jobs+meters+quests, 16 holds per cell, squarified treemap) and places every unit on a fixed hex
slot inside its own region: containment, all-pairs no-overlap at the declared radius, determinism per
seed, and single-unit-delta stability for other regions. Bench prints one JSON line with the snapshot
ms and the 500-unit synthetic ms.

Each name-pinning CHECK awk-filters the node TAP lines of that one test (ok <n> - <name> / not ok <n> - <name>)
together with the file's failure total, so a gate cannot pass because the named test never ran.

- [x] G1: DONE-WHEN 1 — every unit lies inside its own region (whole disc) on the real snapshot
  CHECK: cd world_lab && T=$(node --test test/layout.test.mjs 2>&1) && printf "inside-region ok=%d filefail=%d\n" $(grep -c "^ok .*every unit lies inside its own region" <<< "$T") $(grep -c "^not ok" <<< "$T")
  EXPECT: inside-region ok=1 filefail=0
  EVIDENCE: inside-region ok=1 filefail=0

- [x] G2: DONE-WHEN 2 — no two units overlap (min distance >= radius sum, all pairs)
  CHECK: cd world_lab && T=$(node --test test/layout.test.mjs 2>&1) && printf "no-overlap ok=%d filefail=%d\n" $(grep -c "^ok .*no two units overlap" <<< "$T") $(grep -c "^not ok" <<< "$T")
  EXPECT: no-overlap ok=1 filefail=0
  EVIDENCE: no-overlap ok=1 filefail=0

- [x] G3: DONE-WHEN 3 — same snapshot and seed give the same layout twice (and a new seed moves units)
  CHECK: cd world_lab && T=$(node --test test/layout.test.mjs 2>&1) && printf "determinism ok=%d filefail=%d\n" $(grep -cE "^ok .*(same snapshot and seed|a different seed)" <<< "$T") $(grep -c "^not ok" <<< "$T")
  EXPECT: determinism ok=2 filefail=0
  EVIDENCE: determinism ok=2 filefail=0

- [x] G4: DONE-WHEN 4 — a delta adding one unit moves no more than its region's units (all 10 regions of the real snapshot tried; no real weight sits on a 16-hold quantum boundary — see README Algorithm)
  CHECK: cd world_lab && T=$(node --test test/layout.test.mjs 2>&1) && printf "delta-stability ok=%d filefail=%d\n" $(grep -c "^ok .*delta adding one unit" <<< "$T") $(grep -c "^not ok" <<< "$T")
  EXPECT: delta-stability ok=1 filefail=0
  EVIDENCE: delta-stability ok=1 filefail=0

- [x] G5: DONE-WHEN 5 — bench prints one JSON line {"piece":"layout",...} with snapshot and 500-unit synthetic ms
  CHECK: cd world_lab && node pieces/layout/bench.mjs | grep -E '^\{"piece":"layout".*"synthetic_units":500.*"synthetic_ms":[0-9]'
  EXPECT: "synthetic_ms":
  EVIDENCE: {"piece":"layout","canvas":[1600,1200],"seed":7,"units":77,"iterations":100,"ms":1.143,"synthetic_units":500,"synthetic_ms":1.621,"snapshot":{"units":77,"jobs":239,"meters":76,"machines":5,"quests":10

- [x] G6: regions sized by holds — areas proportional to quantised cells, tiling the canvas, regionWeights agrees
  CHECK: cd world_lab && T=$(node --test test/layout.test.mjs 2>&1) && printf "sizing ok=%d filefail=%d\n" $(grep -cE "^ok .*(proportional to|regionWeights)" <<< "$T") $(grep -c "^not ok" <<< "$T")
  EXPECT: sizing ok=2 filefail=0
  EVIDENCE: sizing ok=2 filefail=0

- [x] G7: error paths — unknown region, bad canvas, capacity overflow all throw naming the cause
  CHECK: cd world_lab && T=$(node --test test/layout.test.mjs 2>&1) && printf "errors ok=%d filefail=%d\n" $(grep -cE "^ok .*(unknown region|invalid canvas|capacity overflow)" <<< "$T") $(grep -c "^not ok" <<< "$T")
  EXPECT: errors ok=3 filefail=0
  EVIDENCE: errors ok=3 filefail=0

- [x] G8: the full layout test file passes (every rule of the brief has its test)
  CHECK: cd world_lab && node --test test/layout.test.mjs 2>&1 | grep -E "^# (pass|fail)"
  EXPECT: # fail 0
  EVIDENCE: # pass 16 | # fail 0

- [x] G9a: DONE-WHEN 6a — the whole world_lab suite passes (npm ci done; all test/*.test.mjs green)
  CHECK: cd world_lab && node --test "test/*.test.mjs" 2>&1 | grep -E "^# (pass|fail)"
  EXPECT: # fail 0
  EVIDENCE: # pass 74 | # fail 0

- [x] G9b: DONE-WHEN 6b — the row CHECK runs end to end (npm ci, node tests, bench)
  CHECK: cd world_lab && npm ci --ignore-scripts >/dev/null 2>&1 && node --test "test/*.test.mjs" >/dev/null 2>&1 && node pieces/layout/bench.mjs | grep -cE '^\{"piece":"layout".*"synthetic_ms":[0-9]'
  EXPECT: 1
  EVIDENCE: 1

- [x] G10: DONE-WHEN 6c — python3 -m pytest -q passes with zero failures
  CHECK: python3 -m pytest -q 2>&1 | grep -cE "^FAILED|^ERROR|[0-9]+ failed|failed in" || true
  EXPECT: 0
  EVIDENCE: 0

- [x] G11: DONE-WHEN 6d — no committed file outside the row's FILES (world_lab/pieces/layout/, world_lab/test/layout.test.mjs)
  CHECK: test -z "$(git show --name-only --format= HEAD | grep -vE '^world_lab/(pieces/layout/|test/layout\.test\.mjs$)')" && echo clean
  EXPECT: clean
  EVIDENCE: clean

- [x] G12: STUDY note (FIRST-GO) ships inside the piece README with all five parts (ASKS, BEST, DATA, PLAN, DONE-10/10)
  CHECK: grep -cE "ASKS:|BEST:|DATA:|PLAN:|DONE-10/10" world_lab/pieces/layout/README.md
  EXPECT: 5
  EVIDENCE: 5

- [x] G13: work is committed on the row branch
  CHECK: git log --oneline -1
  EXPECT: t_26121523471330c895
  EVIDENCE: 6a46f93 t_26121523471330c895: W-world-layout piece: quantised weighted treemap regions, hex slots per unit, bench and tests

<!--
Demonstration note: every CHECK/EXPECT here ran red first (before layout.mjs existed the whole test file
failed to load with ERR_MODULE_NOT_FOUND, and gate-check ran against that state), then green after the
module. EXPECTs are literal substrings of each CHECK's output, per the gate format.
-->
