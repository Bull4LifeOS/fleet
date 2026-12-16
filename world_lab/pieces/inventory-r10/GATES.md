# Gates: W-world-inventory-r10 (t_261215201513c27cf6) — the R10 HQ - ENGINE ITSELF inventory panel

Row: t_261215201513c27cf6 · Piece: world_lab/pieces/inventory-r10 · Tests: world_lab/test/inventory-r10.test.mjs
Scope: panelData(snapshot, regionId) -> {region, readings, fires, moves} for R10 (default) and every other
region: one reading {name, value, source, at} per unit/job/meter/machine/quest of the region in the
snapshot, source/at from snapshot.sources (missing flagged `missing-source`, never invented); fires =
firesFrom(snapshot) filtered to the region; moves = plan section 2 move names as strings only (none in
this repo — CONTRACT ASK in the README). renderText(panel) -> one "<name> = <value> [<source> @ <at>]"
line per reading. Bench prints one JSON line with R10 readings and ms to build all ten regions' panels.

Each name-pinning CHECK awk-filters the node TAP lines of this one test file together with the file's
failure total, so a gate cannot pass because the named test never ran.

- [x] G1: DONE-WHEN 1 — panelData lists every R10 entity in the snapshot and none from other regions (counts cross-checked against the snapshot in the test)
  CHECK: cd world_lab && T=$(node --test test/inventory-r10.test.mjs 2>&1) && printf "r10-counts ok=%d filefail=%d\n" $(printf '%s\n' "$T" | grep -c "^ok .*lists every R10 entity" || true) $(printf '%s\n' "$T" | grep -c "^not ok" || true)
  EXPECT: r10-counts ok=1 filefail=0
  EVIDENCE: r10-counts ok=1 filefail=0

- [x] G2: DONE-WHEN 2 — every reading carries source and at from snapshot.sources; a collection with no source yields readings flagged missing-source, never a made-up one
  CHECK: cd world_lab && T=$(node --test test/inventory-r10.test.mjs 2>&1) && printf "sources ok=%d filefail=%d\n" $(printf '%s\n' "$T" | grep -cE "^ok .*(carries source and at|flagged missing-source)" || true) $(printf '%s\n' "$T" | grep -c "^not ok" || true)
  EXPECT: sources ok=2 filefail=0
  EVIDENCE: sources ok=2 filefail=0

- [x] G3: DONE-WHEN 3 — fires are exactly the region fires from firesFrom(snapshot); moves are strings only, nothing executed
  CHECK: cd world_lab && T=$(node --test test/inventory-r10.test.mjs 2>&1) && printf "fires-moves ok=%d filefail=%d\n" $(printf '%s\n' "$T" | grep -cE "^ok .*(exactly the region fires|moves are strings only)" || true) $(printf '%s\n' "$T" | grep -c "^not ok" || true)
  EXPECT: fires-moves ok=2 filefail=0
  EVIDENCE: fires-moves ok=2 filefail=0

- [x] G4: DONE-WHEN 4 — renderText emits one line per reading in the "<name> = <value> [<source> @ <at>]" shape
  CHECK: cd world_lab && T=$(node --test test/inventory-r10.test.mjs 2>&1) && printf "render ok=%d filefail=%d\n" $(printf '%s\n' "$T" | grep -c "^ok .*renderText emits one line per reading" || true) $(printf '%s\n' "$T" | grep -c "^not ok" || true)
  EXPECT: render ok=1 filefail=0
  EVIDENCE: render ok=1 filefail=0

- [x] G5: DONE-WHEN 5 — bench prints one JSON line {"piece": "inventory-r10", ...} with readings for R10 and ms to build all ten regions' panels
  CHECK: cd world_lab && node pieces/inventory-r10/bench.mjs
  EXPECT: {"piece":"inventory-r10"
  EVIDENCE: {"piece":"inventory-r10","region":"R10","readings":7,"counts":{"units":1,"jobs":3,"meters":3,"machines":0,"quests":0},"fires":2,"moves":0,"regions":10,"rounds":200,"ms_all_ten_regions":0.382

- [x] G6: DONE-WHEN 6a — the whole world_lab suite passes (all test/*.test.mjs green)
  CHECK: cd world_lab && node --test "test/*.test.mjs" 2>&1 | grep -E "^# (pass|fail)"
  EXPECT: # fail 0
  EVIDENCE: # pass 335 | # fail 0

- [x] G7: DONE-WHEN 6b — python3 -m pytest -q passes with zero failures
  CHECK: python3 -m pytest -q 2>&1 | tail -1
  EXPECT: passed
  EVIDENCE: 6150 passed, 4 skipped, 868 xfailed in 315.26s (0:05:15)

- [x] G8: STUDY note (FIRST-GO) ships inside the piece README with all five parts, written before the first code line
  CHECK: grep -cE "ASKS:|BEST:|DATA:|PLAN:|DONE-10/10" world_lab/pieces/inventory-r10/README.md
  EXPECT: 5
  EVIDENCE: 5

- [x] G9: README carries the sibling-piece sections (API, Bench with measured numbers, Tests, CONTRACT ASK)
  CHECK: grep -cE "^## (API|Bench|Tests|CONTRACT ASK)" world_lab/pieces/inventory-r10/README.md
  EXPECT: 4
  EVIDENCE: 4

- [x] G10: the commit touches only the row's FILES (world_lab/pieces/inventory-r10/ and world_lab/test/inventory-r10.test.mjs)
  CHECK: git show --name-only --format= HEAD | grep -vE "^world_lab/(pieces/inventory-r10/|test/inventory-r10\.test\.mjs$)" | grep -v "^$" | wc -l
  EXPECT: 0
  EVIDENCE: 0

<!--
Gate discipline (unlazy): each name-pinning gate ran red before the module existed (test file fails to
load / bench missing), then green after. EXPECT strings are literal substrings of CHECK output.
-->
