# Gates: W-world-inventory-r1 (t_261215201356a3adab) — the R1 ENGINE AND HUNTS inventory panel

Row: t_261215201356a3adab · Piece: world_lab/pieces/inventory-r1 · Tests: world_lab/test/inventory-r1.test.mjs
Scope: panelData(snapshot, regionId) -> {region, readings, fires, moves} with one reading per entity of the
region (each {name, value, source, at} from snapshot.sources), fires = firesFrom(snapshot) filtered to the
region, moves = string names only (data, nothing executed); renderText(panel) -> one
"<name> = <value> [<source> @ <at>]" line per reading; bench prints one JSON line with the R1 readings
count and the ms to build all ten regions' panels.

Each name-pinning CHECK awk-filters the node TAP lines of that one test (ok <n> - <name> / not ok <n> - <name>)
together with the file's failure total, so a gate cannot pass because the named test never ran.

- [x] G1: DONE WHEN 1 — every R1 entity listed, none from other regions, counts cross-checked against the snapshot
  CHECK: cd world_lab && T=$(node --test test/inventory-r1.test.mjs 2>&1) && printf "counts ok=%d filefail=%d\n" $(grep -c "^ok .*every R1 entity" <<< "$T") $(grep -c "^not ok" <<< "$T")
  EXPECT: counts ok=1 filefail=0
  EVIDENCE: counts ok=1 filefail=0 (file: # tests 11, # pass 11, # fail 0; R1 0/19/16/0/38 = 73)

- [x] G2: DONE WHEN 2a — every reading carries source and at from snapshot.sources of its collection
  CHECK: cd world_lab && T=$(node --test test/inventory-r1.test.mjs 2>&1) && printf "sources ok=%d filefail=%d\n" $(grep -c "^ok .*carries source and at" <<< "$T") $(grep -c "^not ok" <<< "$T")
  EXPECT: sources ok=1 filefail=0
  EVIDENCE: sources ok=1 filefail=0 (card_parity {64, vitals, 2026-12-15T18:43:52Z}; job table at "")

- [x] G3: DONE WHEN 2b — a collection with no source yields a missing-source reading, never an invented one
  CHECK: cd world_lab && T=$(node --test test/inventory-r1.test.mjs 2>&1) && printf "missing ok=%d filefail=%d\n" $(grep -c "^ok .*missing-source" <<< "$T") $(grep -c "^not ok" <<< "$T")
  EXPECT: missing ok=1 filefail=0
  EVIDENCE: missing ok=1 filefail=0 (synthetic: source 'missing-source', at null, for absent/empty-name/no-object sources)

- [x] G4: DONE WHEN 3a — fires contains exactly the region fires from firesFrom(snapshot)
  CHECK: cd world_lab && T=$(node --test test/inventory-r1.test.mjs 2>&1) && printf "fires ok=%d filefail=%d\n" $(grep -c "^ok .*exactly the R1 fires" <<< "$T") $(grep -c "^not ok" <<< "$T")
  EXPECT: fires ok=1 filefail=0
  EVIDENCE: fires ok=1 filefail=0 (R1 fires deep-equal firesFrom filtered: meter:card_parity RED, meter:hlev_swap AMBER)

- [x] G5: DONE WHEN 3b — moves are strings only, data only, nothing executed
  CHECK: cd world_lab && T=$(node --test test/inventory-r1.test.mjs 2>&1) && printf "moves ok=%d filefail=%d\n" $(grep -c "^ok .*moves are strings only" <<< "$T") $(grep -c "^not ok" <<< "$T")
  EXPECT: moves ok=1 filefail=0
  EVIDENCE: moves ok=1 filefail=0 (R1_MOVES frozen ['start_hunt','pause_hunt','resume_hunt','stop_hunt'], copy-isolated, module exports exactly R1_MOVES/panelData/renderText)

- [x] G6: DONE WHEN 4 — renderText emits one line per reading in the required shape
  CHECK: cd world_lab && T=$(node --test test/inventory-r1.test.mjs 2>&1) && printf "render ok=%d filefail=%d\n" $(grep -c "^ok .*one line per reading" <<< "$T") $(grep -c "^not ok" <<< "$T")
  EXPECT: render ok=1 filefail=0
  EVIDENCE: render ok=1 filefail=0 (73 lines, no trailing newline; 'card_parity = 64 [vitals @ 2026-12-15T18:43:52Z]', 'live_loop_feed = false [job table @ ]')

- [x] G7: DONE WHEN 5 — bench prints one JSON line {"piece":"inventory-r1",...} with R1 readings and ms for all ten regions
  CHECK: cd world_lab && node pieces/inventory-r1/bench.mjs
  EXPECT: {"piece":"inventory-r1"
  EVIDENCE: {"piece":"inventory-r1","region":"R1","readings":73,"fires":2,"regions":10,"reps":200,"ms_build_all_ten_regions":0.264,"readings_all_regions":497}

- [x] G8: DONE WHEN 6a — the whole world_lab suite passes (npm ci done; all test/*.test.mjs green)
  CHECK: cd world_lab && node --test "test/*.test.mjs" 2>&1 | grep -E "^# (pass|fail)"
  EXPECT: # fail 0
  EVIDENCE: # pass 69 / # fail 0 (after npm ci --ignore-scripts exit 0, 47 packages)

- [x] G9: DONE WHEN 6b — python3 -m pytest -q passes
  CHECK: python3 -m pytest -q 2>&1 | tail -1
  EXPECT: passed
  EVIDENCE: 6150 passed, 4 skipped, 868 xfailed in 167.58s

- [x] G10: STUDY note (FIRST-GO) ships inside the piece README with all five parts
  CHECK: grep -cE "ASKS:|BEST:|DATA:|PLAN:|DONE-10/10" world_lab/pieces/inventory-r1/README.md
  EXPECT: 5
  EVIDENCE: 5

- [x] G11: README carries the sibling-piece sections (API, Bench, Tests, CONTRACT ASK)
  CHECK: grep -cE "^## (API|Bench|Tests|CONTRACT ASK)" world_lab/pieces/inventory-r1/README.md
  EXPECT: 4
  EVIDENCE: 4

- [x] G12: work is committed on the row branch inside FILES only (row id in subject)
  CHECK: git show --name-only --format= HEAD | grep -cvE "world_lab/pieces/inventory-r1/|world_lab/test/inventory-r1.test.mjs" ; git log --oneline -1
  EXPECT: t_261215201356a3adab
  EVIDENCE: 0 outside FILES in da61f08 (5 files, all inside FILES); git log subject carries t_261215201356a3adab

<!--
Demonstration note: every CHECK above ran red first (before panel.js existed the whole test file failed
to load with ERR_MODULE_NOT_FOUND, measured 2026-12-16), then green after the module (11/11 in the file,
the eleventh test first watched red on a null meter record crashing firesFrom, then fixed).
Pytest needed a 600s shell timeout in this runner (197.69s) and passed with no edit by this row.
-->
