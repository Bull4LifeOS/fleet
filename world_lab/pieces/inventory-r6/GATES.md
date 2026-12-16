# Gates: W-world-inventory-r6 (t_2612152014546df969) — the R6 inventory panel

Row: t_2612152014546df969 · Piece: world_lab/pieces/inventory-r6 · Tests: world_lab/test/inventory-r6.test.mjs
Scope: panelData(snapshot, regionId) -> {region, readings, fires, moves} for R6 (generic over the ten
regions); renderText(panel) one line per reading. Bench prints one JSON line with the R6 reading count
and ms to build all ten regions' panels.

Each name-pinning CHECK awk-filters the node TAP lines of that one test file together with its failure
total, so a gate cannot pass because the named test never ran.

- [x] G1: DONE-WHEN 1 — every R6 entity listed, none from other regions, counts cross-checked
  CHECK: cd world_lab && T=$(node --test test/inventory-r6.test.mjs 2>&1) && printf "counts ok=%d filefail=%d\n" $(grep -c "^ok .*lists every R6 entity" <<< "$T") $(grep -c "^not ok" <<< "$T")
  EXPECT: counts ok=1 filefail=0
  EVIDENCE: 2026-12-16 fresh run: counts ok=1 filefail=0

- [x] G2: DONE-WHEN 2 — source/at from snapshot.sources; sourceless collection flagged missing-source
  CHECK: cd world_lab && T=$(node --test test/inventory-r6.test.mjs 2>&1) && printf "source-tests ok=%d filefail=%d\n" $(grep -cE "^ok .*(carries source and at|flagged missing-source)" <<< "$T") $(grep -c "^not ok" <<< "$T")
  EXPECT: source-tests ok=2 filefail=0
  EVIDENCE: 2026-12-16 fresh run: source-tests ok=2 filefail=0

- [x] G3: DONE-WHEN 3 — fires exactly the region firesFrom fires; moves strings only, nothing executed
  CHECK: cd world_lab && T=$(node --test test/inventory-r6.test.mjs 2>&1) && printf "fires-moves ok=%d filefail=%d\n" $(grep -cE "^ok .*(exactly the region fires|moves are strings only)" <<< "$T") $(grep -c "^not ok" <<< "$T")
  EXPECT: fires-moves ok=2 filefail=0
  EVIDENCE: 2026-12-16 fresh run: fires-moves ok=2 filefail=0 (moves provenance per README DECIDED + CONTRACT ASK 1: plan section 2 is hub-held and absent from this clone, so names are the snapshot's real R6 job ids, never claimed as the plan's)

- [x] G4: DONE-WHEN 4 — renderText one line per reading in "<name> = <value> [<source> @ <at>]" shape
  CHECK: cd world_lab && T=$(node --test test/inventory-r6.test.mjs 2>&1) && printf "render ok=%d filefail=%d\n" $(grep -c "^ok .*renderText emits one line per reading" <<< "$T") $(grep -c "^not ok" <<< "$T")
  EXPECT: render ok=1 filefail=0
  EVIDENCE: 2026-12-16 fresh run: render ok=1 filefail=0

- [x] G5: DONE-WHEN 5 — bench prints one JSON line {"piece":"inventory-r6",...} with R6 readings and ms for all ten panels
  CHECK: cd world_lab && node pieces/inventory-r6/bench.mjs
  EXPECT: {"piece":"inventory-r6"
  EVIDENCE: 2026-12-16 fresh run: {"piece":"inventory-r6","region":"R6","readings":56,"fires":0,"moves":3,"regions":10,"readings_all_regions":497,"rounds":200,"ms_all_ten_regions":0.274}

- [x] G6: DONE-WHEN 6a — the whole world_lab suite passes
  CHECK: cd world_lab && node --test "test/*.test.mjs" 2>&1 | grep -E "^# (pass|fail)"
  EXPECT: # fail 0
  EVIDENCE: 2026-12-16 fresh runs (twice, parent and independent checker): # pass 69 # fail 0

- [x] G7: DONE-WHEN 6b — python3 -m pytest -q passes with no edit outside FILES
  CHECK: python3 -m pytest -q 2>&1 | tail -1
  EXPECT: passed
  EVIDENCE: 2026-12-16 full runs at repo root: 6150 passed, 4 skipped, 868 xfailed in 239.18s, and again on the committed tree (86c6760): 6150 passed, 4 skipped, 868 xfailed in 147.96s

- [x] G8: STUDY note (FIRST-GO) ships in the piece README with all five parts plus the moves DECIDED
  CHECK: grep -cE "ASKS:|BEST:|DATA:|PLAN:|DONE-10/10|DECIDED \(moves source\)" world_lab/pieces/inventory-r6/README.md
  EXPECT: 6
  EVIDENCE: 2026-12-16 fresh run: 6

- [x] G9: the full piece test file passes (shape, values, partition, purity, unknown region, empty panel)
  CHECK: cd world_lab && node --test test/inventory-r6.test.mjs 2>&1 | grep -E "^# (pass|fail)"
  EXPECT: # fail 0
  EVIDENCE: 2026-12-16 fresh run: # pass 11 # fail 0

- [x] G10: work committed on the row branch, only FILES touched (opencode.json is a pre-existing harness edit, never staged)
  CHECK: git show --name-only --format= HEAD | grep -vE "pieces/inventory-r6|test/inventory-r6\.test\.mjs" | wc -l
  EXPECT: 0
  EVIDENCE: 2026-12-16: commit 86c6760 carries exactly the 5 FILES (outside-FILES count 0, fresh run); opencode.json remained unstaged throughout

<!--
Demonstration note: every CHECK ran red first (before panel.mjs existed the whole test file failed to
load with ERR_MODULE_NOT_FOUND), then green after the module; EXPECTs are literal substrings of each
CHECK's output. Re-run every CHECK fresh after ticking; a ticked box with stale evidence is not a pass.
The moves gate G3 is PARTIAL against the brief's literal plan-section-2 wording and is recorded that
way above: the plan file is absent from this clone (contract.js:2 hub pointer, repo-wide search), DECIDED
in the README, and asked for as CONTRACT ASK 1 instead of invented.
-->
