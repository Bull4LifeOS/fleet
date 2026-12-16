# Gates: W-world-inventory-r7 (t_261215201456639693) — the R7 THE MACHINES inventory panel

Row: t_261215201456639693 · Piece: world_lab/pieces/inventory-r7 · Tests: world_lab/test/inventory-r7.test.mjs
Scope: panelData(snapshot, regionId) -> {region, readings, fires, moves} with every reading carrying its
collection source/at from snapshot.sources (missing-source when the feed names none), fires exactly
firesFrom(snapshot) filtered to the region, moves as data only; renderText(panel) one line per reading.
Bench prints one JSON line with the R7 reading count and ms to build all ten regions' panels.

Each name-pinning CHECK awk-filters the node TAP lines of that one test (ok <n> - <name> / not ok <n> - <name>)
together with the file's failure total, so a gate cannot pass because the named test never ran.

- [x] G1: DONE-WHEN 1 — R7 panel lists exactly the R7 entities, cross-checked against the snapshot
  CHECK: cd world_lab && T=$(node --test test/inventory-r7.test.mjs 2>&1) && printf "r7-exact ok=%d filefail=%d\n" $(grep -c "^ok .*R7 panel lists exactly" <<< "$T") $(grep -c "^not ok" <<< "$T")
  EXPECT: r7-exact ok=1 filefail=0
  EVIDENCE: 2026-12-16 run printed "r7-exact ok=1 filefail=0" (bench guard + test partition also recount 34 R7 / 497 total)

- [x] G2: DONE-WHEN 2 — every reading carries source/at from snapshot.sources; no source yields missing-source
  CHECK: cd world_lab && T=$(node --test test/inventory-r7.test.mjs 2>&1) && printf "source-tests ok=%d filefail=%d\n" $(grep -cE "^ok .*(carries its collection source|never an invented time)" <<< "$T") $(grep -c "^not ok" <<< "$T")
  EXPECT: source-tests ok=2 filefail=0
  EVIDENCE: 2026-12-16 run printed "source-tests ok=2 filefail=0"

- [x] G3: DONE-WHEN 3 — fires are exactly the filtered reference fires; moves are strings only, nothing executed
  CHECK: cd world_lab && T=$(node --test test/inventory-r7.test.mjs 2>&1) && printf "fires-moves ok=%d filefail=%d\n" $(grep -cE "^ok .*(exactly the reference fires|strings only)" <<< "$T") $(grep -c "^not ok" <<< "$T")
  EXPECT: fires-moves ok=2 filefail=0
  EVIDENCE: 2026-12-16 run printed "fires-moves ok=2 filefail=0"; moves are [] by the README DECIDED (plan section 2 list absent from repo), strings-only test passes over the empty table

- [x] G4: DONE-WHEN 4 — renderText emits one line per reading in the required shape
  CHECK: cd world_lab && T=$(node --test test/inventory-r7.test.mjs 2>&1) && printf "render ok=%d filefail=%d\n" $(grep -c "^ok .*renderText emits one line per reading" <<< "$T") $(grep -c "^not ok" <<< "$T")
  EXPECT: render ok=1 filefail=0
  EVIDENCE: 2026-12-16 run printed "render ok=1 filefail=0"

- [x] G5: DONE-WHEN 5 — bench prints one JSON line {"piece":"inventory-r7",...} with readings and all-ten ms
  CHECK: cd world_lab && node pieces/inventory-r7/bench.mjs
  EXPECT: {"piece":"inventory-r7"
  EVIDENCE: 2026-12-16 run printed {"piece":"inventory-r7","region":"R7","readings":34,"readings_all_regions":497,"fires":4,"regions":10,"builds":1000,"ms":0.185,"ms_all_regions":0.185,...} (exact line recorded in README Bench)

- [x] G6: the full inventory-r7 test file passes (every rule of the brief has its test)
  CHECK: cd world_lab && node --test test/inventory-r7.test.mjs 2>&1 | grep -E "^# (pass|fail)"
  EXPECT: # fail 0
  EVIDENCE: 2026-12-16 run printed "# pass 11" / "# fail 0"; independent checker sub-agent re-ran it: 11 pass, 0 fail

- [x] G7: DONE-WHEN 6a — the whole world_lab suite passes after npm ci
  CHECK: cd world_lab && node --test "test/*.test.mjs" 2>&1 | grep -E "^# (pass|fail)"
  EXPECT: # fail 0
  EVIDENCE: 2026-12-16 run after `npm ci --ignore-scripts` printed "# pass 69" / "# fail 0"; checker sub-agent re-ran: 69 pass, 0 fail

- [x] G8: DONE-WHEN 6b — python3 -m pytest -q passes with zero failures (no edit outside FILES)
  CHECK: python3 -m pytest -q 2>&1 | grep -cE "^FAILED|^ERROR|[0-9]+ failed|failed in" || true
  EXPECT: 0
  EVIDENCE: 2026-12-16 fresh rerun after the piece commit printed "6150 passed, 4 skipped, 868 xfailed"; failure-pattern count 0

- [x] G8b: DONE-WHEN 6b — the commit touches only the row's FILES
  CHECK: git show --name-only --format= HEAD | grep -vcE "world_lab/pieces/inventory-r7|world_lab/test/inventory-r7\.test\.mjs" || true
  EXPECT: 0
  EVIDENCE: 2026-12-16 run on ae0b18d printed 0 (HEAD lists only pieces/inventory-r7/{GATES,README}.md, bench.mjs, inventory.mjs and test/inventory-r7.test.mjs; the harness opencode.json change was left uncommitted)

- [x] G9: STUDY note (FIRST-GO) ships inside the piece README with all five parts
  CHECK: grep -cE "ASKS:|BEST:|DATA:|PLAN:|DONE-10/10" world_lab/pieces/inventory-r7/README.md
  EXPECT: 5
  EVIDENCE: 2026-12-16 run printed 5

- [x] G10: README carries the sibling-piece sections (API, Bench measured, Tests, CONTRACT ASK)
  CHECK: grep -cE "^## (API|Bench|Tests|CONTRACT ASK)" world_lab/pieces/inventory-r7/README.md
  EXPECT: 4
  EVIDENCE: 2026-12-16 run printed 4

- [x] G11: work is committed on the row branch
  CHECK: git log --oneline -1
  EXPECT: t_261215201456639693
  EVIDENCE: 2026-12-16 "ae0b18d t_261215201456639693: inventory-r7 panel - every R7 reading with source and age" (this gates-evidence commit follows on the same branch)
