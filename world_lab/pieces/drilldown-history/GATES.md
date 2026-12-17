# Gates: W-world-g47 (t_261216100221768c1d) — drill-down visit history with back navigation

Scope: world_lab/pieces/drilldown-history/ (history.mjs, bench.mjs, README.md) +
world_lab/test/drilldown-history.test.mjs. Nothing else is touched.

- [x] G1: the piece's test file passes with zero failures
  CHECK: cd world_lab && node --test test/drilldown-history.test.mjs 2>&1 | grep -E "^# (tests|pass|fail)"
  EXPECT: /# fail 0/
  EVIDENCE: # pass 16 | # fail 0
- [x] G2: every DONE-WHEN rule is covered by a test in that file (manual)
  EVIDENCE: 16 tests in world_lab/test/drilldown-history.test.mjs cover every rule: empty-history no-ops, push to root, back to root, forward to tip, mid-stack drill-in clears forward cache, cycles kept as separate visits, cap drops oldest from bottom with count, cap preserves mid-stack position, default max depth 50, serialise/restore round-trip, restore refuses corrupted entry naming its index, restore refuses corrupted position/entries, push refuses bad region id, camera stored verbatim, captureDrilldown reads drilldown state (node --test: # pass 16 # fail 0)
- [x] G3: the whole world_lab suite stays green
  CHECK: cd world_lab && node --test "test/*.test.mjs" 2>&1 | grep -E "^# (tests|pass|fail)"
  EXPECT: /# fail 0/
  EVIDENCE: # pass 1186 | # fail 0
- [x] G4: bench.mjs prints one JSON line whose piece is "drilldown-history"
  CHECK: cd world_lab && node pieces/drilldown-history/bench.mjs
  EXPECT: "piece":"drilldown-history"
  EVIDENCE: {"piece":"drilldown-history","max_depth":50,"pushes":121,"backs":40,"forwards":20,"dropped":70,"ops":181,"ms":1.016,"ms_per_1000_ops":5.616}
- [x] G5: the bench JSON line carries pushes, backs, forwards, dropped and ms per 1,000 ops (manual)
  EVIDENCE: {"piece":"drilldown-history","max_depth":50,"pushes":121,"backs":40,"forwards":20,"dropped":70,"ops":181,"ms":1.23,"ms_per_1000_ops":6.794} — keys pushes, backs, forwards, dropped, ms_per_1000_ops all present (cd world_lab && node pieces/drilldown-history/bench.mjs)
- [x] G6: python3 -m pytest -q passes at the repo root
  CHECK: python3 -m pytest -q 2>&1 | tail -1
  EXPECT: passed
  EVIDENCE: 6163 passed, 4 skipped, 868 xfailed in 103.34s (0:01:43)
- [x] G7: README carries the five-part STUDY note (ASKS, BEST, DATA, PLAN, DONE-10/10)
  CHECK: grep -cE "ASKS:|BEST:|DATA:|PLAN:|DONE-10/10" world_lab/pieces/drilldown-history/README.md
  EXPECT: 5
  EVIDENCE: 5
- [x] G8: README carries the API, Bench, Tests and CONTRACT ASK sections
  CHECK: grep -cE "^## (API|Bench|Tests|CONTRACT ASK)" world_lab/pieces/drilldown-history/README.md
  EXPECT: 4
  EVIDENCE: 4
- [x] G9: no edit outside FILES in the landing commit
  CHECK: git show --name-only --format= HEAD | grep -vE "^world_lab/pieces/drilldown-history/|^world_lab/test/drilldown-history\.test\.mjs$|^$" | sort | tr '\n' ' '
  EXPECT:
  EVIDENCE: (no output: the commit touches only world_lab/pieces/drilldown-history/ and world_lab/test/drilldown-history.test.mjs)
- [x] G10: the commit is on the row branch
  CHECK: git log --oneline -1
  EXPECT: t_261216100221768c1d
  EVIDENCE: 46723d9f t_261216100221768c1d: drill-down visit history with back navigation

# W-world-fix (row t_26121704014828b0f9): the phone-review drilldown-history case — restore() is right as landed

The defect (PHONE-REVIEW, checked by code): restore() "rejects a valid serialized history when
the source's recorded maxDepth is larger than the receiver's old cap and the history contains
more entries than that old cap, because the recorded cap is assigned only after entries
validation has already run against the receiver's old maxDepth".
QUOTE: // Apply the recorded cap only once every other field has validated, so a
(history.mjs:175, a real line of the reviewed diff 44cbc7bd25ef).

- [x] G11: the claim's exact situation is reproduced and it is ACCEPTED, not rejected (the defect is not real)
  CHECK: cd world_lab && node --test test/drilldown-history.test.mjs 2>&1 | grep -E "PHONE-REVIEW|^# (tests|pass|fail)"
  EXPECT: both PHONE-REVIEW tests ok, # fail 0
  EVIDENCE: live 2026-12-17: ok 18 - restore accepts a serialised history longer than the receiver old cap (PHONE-REVIEW case, not a rejection), ok 19 - a refused restore leaves the receiver cap and stack untouched..., # tests 19 # pass 19 # fail 0. The claim's own numbers, run live before the tests shipped: a 12-entry, maxDepth-12 history restored into a maxDepth: 5 receiver prints ACCEPTED -> {"maxDepth":12,"entries":12,"position":11,"dropped":0,"current":"R12"}, receiver cap 12, next push enforces the source cap (entries 12, dropped 1); with the recorded cap omitted from the serial it is accepted too (12 entries, cap 5). Nothing in restore() reads maxDepth except the local depth (history.mjs:146) and the quoted assignment (history.mjs:177) — entry validation (history.mjs:148-154) checks entry shape and the position checks compare against ents.length (history.mjs:155-168), never against a cap.
- [x] G12: the quoted line is pinned — the guard test is RED with the cap assignment hoisted above the entries loop
  CHECK: manual — hoist maxDepth = depth above the entries loop in restore(), rerun the piece file, revert
  EXPECT: not ok 19 with expected: 5 / actual: 9, and an empty git diff --stat after the revert
  EVIDENCE: live 2026-12-17: hoisted variant prints not ok 19 - a refused restore leaves the receiver cap and stack untouched... with expected: 5 / actual: 9 (a refused restore left the receiver holding the source cap 9), # pass 18 # fail 1; after copying back, git diff --stat -- pieces/drilldown-history/history.mjs is empty (piece byte-identical to HEAD) and # tests 19 # pass 19 # fail 0 returns. The order the quote describes is therefore load-bearing, and the claim's implied reorder is the real bug.
- [x] G13: the row CHECK is green: npm ci --ignore-scripts then the full world_lab suite
  CHECK: cd world_lab && npm ci --ignore-scripts && node --test "test/*.test.mjs" 2>&1 | grep -E "^# (tests|pass|fail)"
  EXPECT: # fail 0
  EVIDENCE: live 2026-12-17, the row's exact CHECK: npm ci --ignore-scripts exit 0; # tests 1319 # pass 1319 # fail 0 (the piece's own file is 19/19, world_lab/test/drilldown-history.test.mjs)
- [x] G14: python3 -m pytest -q passes at the repo root
  CHECK: python3 -m pytest -q 2>&1 | tail -1
  EXPECT: passed
  EVIDENCE: live 2026-12-17 at the repo root: 6163 passed, 4 skipped, 868 xfailed, 2 warnings in 78.53s (0:01:18) — same as the landed baseline; this row touches no python file
- [x] G15: the piece README says in one line what was checked/found (the not-real reason)
  CHECK: grep -c "not real" world_lab/pieces/drilldown-history/README.md
  EXPECT: 1
  EVIDENCE: live 2026-12-17: grep count 1 — the Fixes bullet "phone review (row t_26121704014828b0f9) claimed restore() rejects a valid serialised history ...; reproduced live and the claim is not real ..."; the five-part STUDY-note grep count stays 5 and the API/Bench/Tests/CONTRACT ASK section count stays 4 (live greps)
- [x] G16: no edit outside FILES in this row's commit
  CHECK: git show --name-only --format= HEAD | grep -vE "^world_lab/pieces/drilldown-history/|^world_lab/test/drilldown-history\.test\.mjs$|^$"
  EXPECT: (empty)
  EVIDENCE: live 2026-12-17, commit 50e9a837: git show --name-only --format= HEAD lists exactly world_lab/pieces/drilldown-history/{GATES.md,README.md,STUDY-fix.md} and world_lab/test/drilldown-history.test.mjs — every path inside FILES. history.mjs is byte-identical to its landed blob (the ordering experiment was reverted; git diff --stat empty before commit). The pre-existing opencode.json modification was left uncommitted (not this row's file).
- [x] G17: the commit is on this row branch
  CHECK: git log --oneline -1
  EXPECT: t_26121704014828b0f9
  EVIDENCE: live 2026-12-17: 50e9a837 t_26121704014828b0f9: drilldown-history phone claim refuted by run; tests pin both directions

<!--
Rules (full spec in .agents/skills/unlazy/references/gates.md):
- One box per outcome; flip it only when CHECK output contains EXPECT (or EVIDENCE
  states the proof for manual gates). Evidence is the deciding lines only.
- A checked box whose EVIDENCE still reads "pending" is UNMET.
- If a gate becomes impossible, add `ABANDON: G<n> <reason>`; never delete a gate.
-->
