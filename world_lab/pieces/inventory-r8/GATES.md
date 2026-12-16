# Gates: inventory-r8 (R8 THE BOARD AND THE PLAN inventory panel)

Scope: panelData(snapshot, regionId) + renderText(panel) in world_lab/pieces/inventory-r8/,
tests in world_lab/test/inventory-r8.test.mjs, bench + README in the piece folder. No edit outside FILES.

- [x] G1: panelData lists every R8 entity and none from other regions (counts cross-checked against the snapshot in the test)
  CHECK: cd world_lab && node --test test/inventory-r8.test.mjs
  EXPECT: /pass|fail 0/
  EVIDENCE: 19 pass / 0 fail (builder + independent checker reruns); R8 pinned 170 = units 0 + jobs 96 + meters 23 + machines 0 + quests 51, per-collection segments and all-region name multisets cross-checked in the test

- [x] G2: every reading carries source+at from snapshot.sources; a collection with no source yields a missing-source reading, never an invented one
  CHECK: cd world_lab && node --test test/inventory-r8.test.mjs
  EXPECT: /pass|fail 0/
  EVIDENCE: tests pin verbatim copy per collection (incl. jobs source at ''), missing/no-name/empty-name -> source 'missing-source' with recorded at copied or null, no-sources-at-all -> all flagged; reader re-read confirmed no invented source/time

- [x] G3: fires == firesFrom(snapshot) filtered to the region exactly; moves are strings only, data only
  CHECK: cd world_lab && node --test test/inventory-r8.test.mjs
  EXPECT: /pass|fail 0/
  EVIDENCE: deepEqual vs firesFrom filtered for R8 (5 pinned meter fires) and all 10 regions; moves asserted all-strings, frozen table, copy-isolated; no execution API in panel.js (reader grep)

- [x] G4: renderText emits one line per reading in "<name> = <value> [<source> @ <at>]" shape
  CHECK: cd world_lab && node --test test/inventory-r8.test.mjs
  EXPECT: /pass|fail 0/
  EVIDENCE: line count == readings (170), per-line literal reconstruction + shape regex, pinned first line 'left_running_feed = false [job table @ ]' and last R8 quest line

- [x] G5: bench prints one JSON line {"piece":"inventory-r8",...} with R8 readings and ms to build all ten regions' panels
  CHECK: cd world_lab && node pieces/inventory-r8/bench.mjs
  EXPECT: {"piece":"inventory-r8"
  EVIDENCE: {"piece":"inventory-r8","readings":170,"regions":10,"reps":200,"ms":0.335} (latest run; README canonical run 0.622, observed range 0.335-0.676)

- [x] G6: full suites pass and no edit outside FILES
  CHECK: cd world_lab && npm ci --ignore-scripts && node --test "test/*.test.mjs" && cd .. && python3 -m pytest -q
  EXPECT: /passed|pass 0|fail 0/
  EVIDENCE: npm ci exit 0 (builder); node full suite 77 pass / 0 fail; pytest 6150 passed, 4 skipped, 868 xfailed, 0 failed (independent checker, 209.50s); git status shows only world_lab/pieces/inventory-r8/ + world_lab/test/inventory-r8.test.mjs (plus the harness-owned opencode.json modification, left unstaged and uncommitted)

- [x] G7: README says what it does, its API and its measured numbers; contract change needed (plan move names) recorded as CONTRACT ASK
  EVIDENCE: README.md sections API / Bench (measured JSON + range) / Tests / CONTRACT ASK (3 asks: absent plan move names with provisional table, per-collection sources, firesFrom R7 hardcode) — reader confirmed citations and honesty

- [x] G8: STUDY note (ASKS, BEST, DATA, PLAN, DONE-10/10) written in the piece README before the first production code edit
  EVIDENCE: README.md STUDY section written (with GATES.md) before panel.js; tests run red (module absent) before implementation; tools/test_study_door.py measured absent in this checkout, recorded in the note per the sibling fires precedent
