# Gates: W-world-picking (t_261215234724b4c0a9) — click picking of a unit on the instanced layer

Row: t_261215234724b4c0a9 · Piece: world_lab/pieces/picking · Tests: world_lab/test/picking.test.mjs
Scope: pick(scene, camera, x, y) raycasts three's InstancedMesh and returns the unit id under the click (or null);
makePicker(positions) builds a 2D-grid fast picker over unit positions returning the same id; both compared on the
real snapshot layout (77 units) and at 1,000 units. Bench prints one JSON line with picks per ms at 77 and 1,000.

Each name-pinning CHECK awk-filters the node TAP lines of that one test together with the file's failure total, so a
gate cannot pass because the named test never ran.

- [x] G1: DONE-WHEN 1 — both pickers return the same id on 200 random clicks over the real snapshot layout
  CHECK: cd world_lab && T=$(mktemp) && node --test test/picking.test.mjs >"$T" 2>&1; printf "agree200 ok=%d filefail=%d\n" $(grep -c "^ok .*200 random clicks" "$T") $(grep -c "^not ok" "$T"); rm -f "$T"
  EXPECT: agree200 ok=1 filefail=0
  EVIDENCE: agree200 ok=1 filefail=0

- [x] G2: DONE-WHEN 2 — a click on empty ground returns null from both pickers
  CHECK: cd world_lab && T=$(mktemp) && node --test test/picking.test.mjs >"$T" 2>&1; printf "empty ok=%d filefail=%d\n" $(grep -c "^ok .*empty ground" "$T") $(grep -c "^not ok" "$T"); rm -f "$T"
  EXPECT: empty ok=1 filefail=0
  EVIDENCE: empty ok=1 filefail=0

- [x] G3: DONE-WHEN 3 — the fast picker is at least 5x faster than raycast at 1,000 units
  CHECK: cd world_lab && node pieces/picking/bench.mjs | python3 -c "import json,sys; d=json.load(sys.stdin); print('speedup1000>=5:', d['sizes']['1000']['speedup'] >= 5)"
  EXPECT: speedup1000>=5: True
  EVIDENCE: speedup1000>=5: True

- [x] G4: DONE-WHEN 4 — bench prints one JSON line {"piece":"picking",...} with picks per ms, raycast vs fast, at 77 and 1,000
  CHECK: cd world_lab && node pieces/picking/bench.mjs | python3 -c "import json,sys; d=json.load(sys.stdin); s=d['sizes']; print(d['piece'], sorted(s), all(k in s['77'] and k in s['1000'] for k in ('raycast_picks_per_ms','fast_picks_per_ms','speedup')))"
  EXPECT: picking ['1000', '77'] True
  EVIDENCE: picking ['1000', '77'] True

- [x] G5: the full picking test file passes (every rule of the brief has its test)
  CHECK: cd world_lab && node --test test/picking.test.mjs 2>&1 | grep -E "^# (pass|fail)"
  EXPECT: # fail 0
  EVIDENCE: # pass 22 | # fail 0

- [x] G6: DONE-WHEN 5a — the whole world_lab suite passes (npm ci done; all test/*.test.mjs green)
  CHECK: cd world_lab && node --test "test/*.test.mjs" 2>&1 | grep -E "^# (pass|fail)"
  EXPECT: # fail 0
  EVIDENCE: # pass 80 | # fail 0

- [x] G7: DONE-WHEN 5b — python3 -m pytest -q passes with zero failures
  CHECK: python3 -m pytest -q 2>&1 | grep -cE "^FAILED|^ERROR|[0-9]+ failed" || true
  EXPECT: 0
  EVIDENCE: 0

- [x] G8: DONE-WHEN 5b — no edit outside the row's FILES in the commit
  CHECK: git show --name-only --format= HEAD | grep -vE "^world_lab/(pieces/picking/|test/picking\.test\.mjs)" | grep -c . || true
  EXPECT: 0
  EVIDENCE: 0

- [x] G9: STUDY note (FIRST-GO) ships inside the piece README with all five parts (ASKS, BEST, DATA, PLAN, DONE-10/10)
  CHECK: grep -cE "ASKS:|BEST:|DATA:|PLAN:|DONE-10/10" world_lab/pieces/picking/README.md
  EXPECT: 5
  EVIDENCE: 5

- [x] G10: README carries the sibling-piece sections (API, Bench measured, Tests, CONTRACT ASK)
  CHECK: grep -cE "^## (API|Bench|Tests|CONTRACT ASK)" world_lab/pieces/picking/README.md
  EXPECT: 4
  EVIDENCE: 4

- [x] G11: work is committed on the row branch
  CHECK: git log --oneline -1
  EXPECT: t_261215234724b4c0a9
  EVIDENCE: 729d27b t_261215234724b4c0a9 SL-X W-world-picking: click picking of a unit on the instanced layer

<!--
Demonstration note: every CHECK ran red first (the picking test file failed to load with ERR_MODULE_NOT_FOUND
before picking.js existed, and gate-check ran G1..G11 against that state), then green after the module. G1/G2
originally used bash herestrings; gate-check runs checks under /bin/sh, so they were rewritten POSIX-style
(mktemp file) after dash rejected them — the EXPECT strings are unchanged and were re-run green. G8/G11 fail
by construction before the commit exists and pass on the committed HEAD.
-->
