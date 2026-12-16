# Gates — t_26121520135903783c W-world-inventory-r2

Evidence recorded 2026-12-16 from direct runs (self, plus an independent checker sub-agent re-running
the row CHECK: node 74 pass before the final 2 tests were added, pytest 6150 passed; reader sub-agent
re-read the diff against the brief, no blocking gap).

- [x] G1: panelData lists every R2 entity and none from other regions, counts cross-checked against snapshot in test
  CHECK: cd world_lab && node --test test/inventory-r2.test.mjs
  EXPECT: fail 0
  EVIDENCE: 6 R2 entities cross-checked (1 unit + 4 jobs + 1 meter + 0 machines + 0 quests), name-set equality; suite 76 pass 0 fail
- [x] G2: every reading carries source/at from snapshot.sources; no-source collection flagged missing-source
  CHECK: cd world_lab && node --test test/inventory-r2.test.mjs
  EXPECT: fail 0
  EVIDENCE: per-collection source/at equality vs snapshot, empty jobs at kept faithful, missing-source synthetic tests; 76 pass 0 fail
- [x] G3: fires exactly firesFrom(snapshot) filtered to region; moves strings only, nothing executed
  CHECK: cd world_lab && node --test test/inventory-r2.test.mjs
  EXPECT: fail 0
  EVIDENCE: fires deep-equal for all 10 regions (R2 = [meter:live_stale] AMBER); moves deepEqual [] strings-only; 76 pass 0 fail
- [x] G4: renderText one line per reading in "<name> = <value> [<source> @ <at>]" shape
  CHECK: cd world_lab && node --test test/inventory-r2.test.mjs
  EXPECT: fail 0
  EVIDENCE: exact lines for bot/live_stale/bot_measures plus per-line shape regex over all readings; 76 pass 0 fail
- [x] G5: bench prints one JSON line {"piece":"inventory-r2",...} with R2 readings and ms to build all ten panels
  CHECK: cd world_lab && node pieces/inventory-r2/bench.mjs
  EXPECT: "piece":"inventory-r2"
  EVIDENCE: {"piece":"inventory-r2","readings":6,"regions":10,"reps":2000,"ms_build_all_10":0.087,"ms_per_panel":0.009,"snapshot":{...}} (idle runs 0.082-0.087ms)
- [x] G6: node test suite passes
  CHECK: cd world_lab && npm ci --ignore-scripts && node --test "test/*.test.mjs"
  EXPECT: fail 0
  EVIDENCE: 76 tests, 76 pass, 0 fail (independent checker reproduced 74/74 before final 2 tests)
- [x] G7: python suite passes, no edit outside FILES
  CHECK: python3 -m pytest -q; git status --short
  EXPECT: passed
  EVIDENCE: 6150 passed, 4 skipped, 868 xfailed (self + checker sub-agent); git status shows only this piece folder and its test file
- [x] G8: README in piece folder with STUDY note, API, measured bench numbers, CONTRACT ASK
  CHECK: grep -cE "ASKS:|BEST:|DATA:|PLAN:|DONE-10/10:" world_lab/pieces/inventory-r2/README.md
  EXPECT: 5
  EVIDENCE: count 5; CONTRACT ASK section present; bench numbers measured 2026-12-16
