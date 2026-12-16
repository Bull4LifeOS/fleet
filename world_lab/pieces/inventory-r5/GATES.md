# Gates: W-world-inventory-r5 (t_261215201452fb3fae) — the R5 THE PHONES inventory panel

Row: t_261215201452fb3fae · Piece: world_lab/pieces/inventory-r5 · Tests: world_lab/test/inventory-r5.test.mjs
Scope: panelData(snapshot, regionId) -> {region, readings, fires, moves} for one region (this piece owns R5),
readings carrying source/at from snapshot.sources (missing-source flagged, never invented), fires exactly
firesFrom filtered to the region, moves strings-only data. renderText(panel) one shaped line per reading.
Bench prints one JSON line {"piece":"inventory-r5",...} with R5 readings and ms for all ten regions.

Each name-pinning CHECK awk-filters the node TAP lines of the piece test file (ok <n> - <name> /
not ok <n> - <name>) together with the file's failure total, so a gate cannot pass because the named
test never ran.

- [x] G1: DONE-WHEN 1 — panelData lists every R5 entity and none from other regions (counts cross-checked)
  CHECK: cd world_lab && T=$(node --test test/inventory-r5.test.mjs 2>&1) && printf "r5-complete ok=%d filefail=%d\n" $(grep -c "^ok .*lists every R5 entity" <<< "$T") $(grep -c "^not ok" <<< "$T")
  EXPECT: r5-complete ok=1 filefail=0
  EVIDENCE: lists every R5 entity ok=1 filefail=0 (piece file 11 pass / 0 fail, run 2026-12-16)

- [x] G2: DONE-WHEN 2a — every reading carries source and at from snapshot.sources for its collection
  CHECK: cd world_lab && T=$(node --test test/inventory-r5.test.mjs 2>&1) && printf "source-at ok=%d filefail=%d\n" $(grep -c "^ok .*carries source and at from snapshot.sources" <<< "$T") $(grep -c "^not ok" <<< "$T")
  EXPECT: source-at ok=1 filefail=0
  EVIDENCE: source-at ok=1 filefail=0

- [x] G3: DONE-WHEN 2b — a collection with no source yields a reading flagged missing-source, never made-up
  CHECK: cd world_lab && T=$(node --test test/inventory-r5.test.mjs 2>&1) && printf "missing-source ok=%d filefail=%d\n" $(grep -c "^ok .*flagged missing-source" <<< "$T") $(grep -c "^not ok" <<< "$T")
  EXPECT: missing-source ok=1 filefail=0
  EVIDENCE: missing-source ok=1 filefail=0

- [x] G4: DONE-WHEN 3a — fires contains exactly the region fires from firesFrom
  CHECK: cd world_lab && T=$(node --test test/inventory-r5.test.mjs 2>&1) && printf "fires-exact ok=%d filefail=%d\n" $(grep -c "^ok .*exactly the region fires from firesFrom" <<< "$T") $(grep -c "^not ok" <<< "$T")
  EXPECT: fires-exact ok=1 filefail=0
  EVIDENCE: fires-exact ok=1 filefail=0

- [x] G5: DONE-WHEN 3b — moves are strings only, data only (fresh copy, nothing executed)
  CHECK: cd world_lab && T=$(node --test test/inventory-r5.test.mjs 2>&1) && printf "moves ok=%d filefail=%d\n" $(grep -c "^ok .*moves are strings only" <<< "$T") $(grep -c "^not ok" <<< "$T")
  EXPECT: moves ok=1 filefail=0
  EVIDENCE: moves ok=1 filefail=0

- [x] G6: DONE-WHEN 4 — renderText emits one "<name> = <value> [<source> @ <at>]" line per reading
  CHECK: cd world_lab && T=$(node --test test/inventory-r5.test.mjs 2>&1) && printf "render ok=%d filefail=%d\n" $(grep -c "^ok .*renderText emits one line per reading" <<< "$T") $(grep -c "^not ok" <<< "$T")
  EXPECT: render ok=1 filefail=0
  EVIDENCE: render ok=1 filefail=0

- [x] G7: DONE-WHEN 5 — bench prints one JSON line {"piece":"inventory-r5",...} with R5 readings + ms (all ten regions)
  CHECK: cd world_lab && node pieces/inventory-r5/bench.mjs
  EXPECT: {"piece":"inventory-r5"
  EVIDENCE: {"piece":"inventory-r5","region":"R5","readings":10,"regions":10,"reps":200,"ms":0.293,...} one line (runs measured 0.29-1.0 ms by load)

- [x] G8: DONE-WHEN 6a — the whole world_lab suite passes (node --test "test/*.test.mjs" green)
  CHECK: cd world_lab && npm ci --ignore-scripts >/dev/null 2>&1; node --test "test/*.test.mjs" 2>&1 | grep -E "^# (pass|fail)"
  EXPECT: # fail 0
  EVIDENCE: # tests 69 / # pass 69 / # fail 0 after npm ci --ignore-scripts (2026-12-16)

- [x] G9: DONE-WHEN 6b — python3 -m pytest -q passes with zero failures
  CHECK: python3 -m pytest -q 2>&1 | tail -1
  EXPECT: passed
  EVIDENCE: 6150 passed, 4 skipped, 868 xfailed (tail line, 2026-12-16 rerun after final edits)

- [x] G10: DONE-WHEN 6b — no edit outside FILES in the commit (piece folder + its test file only;
       the harness's own uncommitted opencode.json rewrite is session config, never staged)
  CHECK: git show --name-only --format= HEAD
  EXPECT: world_lab/pieces/inventory-r5/panel.mjs
  EVIDENCE: git show HEAD (build commit 526791f) lists only world_lab/pieces/inventory-r5/{GATES.md,README.md,bench.mjs,panel.mjs} + world_lab/test/inventory-r5.test.mjs; harness opencode.json left unstaged

- [x] G11: STUDY note (FIRST-GO) ships inside the piece README with all five parts
  CHECK: grep -cE "ASKS:|BEST:|DATA:|PLAN:|DONE-10/10" world_lab/pieces/inventory-r5/README.md
  EXPECT: 5
  EVIDENCE: 5

- [x] G11b: README carries the sibling-piece sections (API, Bench, Tests, CONTRACT ASK)
  CHECK: grep -cE "^## (API|Bench|Tests|CONTRACT ASK)" world_lab/pieces/inventory-r5/README.md
  EXPECT: 4
  EVIDENCE: 4

- [x] G12: work is committed on the row branch
  CHECK: git log --oneline -1
  EXPECT: t_261215201452fb3fae
  EVIDENCE: build commit 526791f "t_261215201452fb3fae: W-world-inventory-r5: ..." on burst/t_261215201452fb3fae (this gates-evidence commit follows it)
