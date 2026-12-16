# Gates: W-world-g14 seat-card (t_261216044646960841) — seat detail card per unit

Row: t_261216044646960841 · Piece: world_lab/pieces/seat-card · Tests: world_lab/test/seat-card.test.mjs
Scope: a pure per-unit seat detail card view-model over the landed feed shapes. Every field the
shape carries (alive, model, rating, full_power, quest join, and the rest of the Unit record) is
shown with its collection source + age; the two fields the shape does not carry (sessions,
child_sessions) read 'no reader yet' and are counted. Unknown id yields an explicit empty card.
Bench prints one JSON line from the real snapshot.

Each name-pinning CHECK awk-filters the node TAP lines of that one test together with the file's
failure total, so a gate cannot pass because the named test never ran.

- [x] G1: DONE-WHEN 1 — every snapshot unit carded with each carried field + source + age; missing fields read 'no reader yet'
  CHECK: cd world_lab && T=$(node --test test/seat-card.test.mjs 2>&1) && printf "snapshot77 ok=%d missing2 ok=%d filefail=%d\n" $(grep -c "^ok .*snapshot unit" <<< "$T") $(grep -c "^ok .*no reader yet exactly sessions" <<< "$T") $(grep -c "^not ok" <<< "$T")
  EXPECT: snapshot77 ok=1 missing2 ok=1 filefail=0
  EVIDENCE: snapshot77 ok=1 missing2 ok=1 filefail=0 (2026-12-16; oracle over all 77 units + quest join, 17 tests)

- [x] G2: DONE-WHEN 2 — no-reader-yet count equals the fields the shape lacks (oracle over the snapshot keys, bench total agrees)
  CHECK: cd world_lab && node pieces/seat-card/bench.mjs
  EXPECT: "no_reader_yet_total":154
  EVIDENCE: {"piece":"seat-card","units_carded":77,"fields_per_card":21,"no_reader_yet_per_card":2,"no_reader_yet_total":154,"reps":200,"ms_to_build_all_cards":1.3811,"ms_per_card":0.0179} (2026-12-16; 154 = sessions+child_sessions x 77, shape key union measured to lack both)

- [x] G3: DONE-WHEN 3 — unknown unit id yields an explicit empty card, never another unit's data
  CHECK: cd world_lab && T=$(node --test test/seat-card.test.mjs 2>&1) && printf "unknown ok=%d filefail=%d\n" $(grep -c "^ok .*unknown unit id yields" <<< "$T") $(grep -c "^not ok" <<< "$T")
  EXPECT: unknown ok=1 filefail=0
  EVIDENCE: unknown ok=1 filefail=0 (2026-12-16; empty card compared against every real unit's card)

- [x] G4: DONE-WHEN 4 — pure function: same input twice gives the same card; mutating the input after the fact changes nothing
  CHECK: cd world_lab && T=$(node --test test/seat-card.test.mjs 2>&1) && printf "pure ok=%d filefail=%d\n" $(grep -c "^ok .*pure function" <<< "$T") $(grep -c "^not ok" <<< "$T")
  EXPECT: pure ok=1 filefail=0
  EVIDENCE: pure ok=1 filefail=0 (2026-12-16; same-input-twice, post-build mutation of unit/quest/source, deep-frozen card; renderer edge test watched red on the pre-fix code then green)

- [x] G5: DONE-WHEN 5 — the seat-card test file passes whole (every rule of the brief has its test)
  CHECK: cd world_lab && node --test test/seat-card.test.mjs 2>&1 | grep -E "^# (pass|fail)"
  EXPECT: # fail 0
  EVIDENCE: # pass 17 / # fail 0 (2026-12-16)

- [x] G6: DONE-WHEN 6a — the whole world_lab suite passes (npm ci done; all test/*.test.mjs green)
  CHECK: cd world_lab && node --test "test/*.test.mjs" 2>&1 | grep -E "^# (pass|fail)"
  EXPECT: # fail 0
  EVIDENCE: # pass 659 / # fail 0 (2026-12-16, fresh run after final fixes; checker sub-agent independently measured 658/0 before the added edge test)

- [x] G7: DONE-WHEN 6b — python3 -m pytest -q passes with zero failures
  CHECK: python3 -m pytest -q 2>&1 | tail -1
  EXPECT: passed
  EVIDENCE: 6152 passed, 4 skipped, 868 xfailed in 228.68s (2026-12-16, fresh post-fix run; checker sub-agent measured the same counts independently)

- [x] G8: DONE-WHEN 6c — no edit outside FILES in the commit (world_lab/pieces/seat-card/, world_lab/test/seat-card.test.mjs)
  CHECK: git show --name-only --format= HEAD | grep -vE "^world_lab/(pieces/seat-card/|test/seat-card\.test\.mjs$)" | sort | tr '\n' ' '
  EXPECT: 
  EVIDENCE: empty output — the commit touches only world_lab/pieces/seat-card/{GATES.md,README.md,bench.mjs,seat-card.mjs} and world_lab/test/seat-card.test.mjs (the working tree's opencode.json harness modification was pre-existing and deliberately not committed)

- [x] G9: STUDY note (FIRST-GO) ships inside the piece README with all five parts (ASKS, BEST, DATA, PLAN, DONE-10/10)
  CHECK: grep -cE "ASKS:|BEST:|DATA:|PLAN:|DONE-10/10" world_lab/pieces/seat-card/README.md
  EXPECT: 5
  EVIDENCE: 5 (2026-12-16; written before the first code line — the named door test is absent in this checkout, recorded in the note itself)

- [x] G10: README carries the sibling-piece sections (API, Bench measured, Tests, CONTRACT ASK)
  CHECK: grep -cE "^## (API|Bench|Tests|CONTRACT ASK)" world_lab/pieces/seat-card/README.md
  EXPECT: 4
  EVIDENCE: 4 (2026-12-16)

- [x] G11: work is committed on the row branch
  CHECK: git log --oneline -1
  EXPECT: t_261216044646960841
  EVIDENCE: 28d6722 t_261216044646960841: seat-card — per-unit seat detail card, 21 fields with source+age, sessions/child_sessions no reader yet (154 over 77 units) (hash superseded by the evidence-fill amend of this file only)
