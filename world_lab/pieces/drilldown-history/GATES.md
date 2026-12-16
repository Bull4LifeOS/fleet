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

<!--
Rules (full spec in .agents/skills/unlazy/references/gates.md):
- One box per outcome; flip it only when CHECK output contains EXPECT (or EVIDENCE
  states the proof for manual gates). Evidence is the deciding lines only.
- A checked box whose EVIDENCE still reads "pending" is UNMET.
- If a gate becomes impossible, add `ABANDON: G<n> <reason>`; never delete a gate.
-->
