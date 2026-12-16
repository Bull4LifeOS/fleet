# Gates: W-world-g21 (t_26121604471310138a) — unit trails from replay deltas

Row: t_26121604471310138a · Piece: world_lab/pieces/unit-trails · Tests: world_lab/test/unit-trails.test.mjs
Scope: each unit's trail is its region-change events from the journal deltas in seq order, ending
at its current region; capped at DEFAULT_MAX_POINTS (16) with oldest dropped and counted; aging is
a pure function of event age at a pinned read time; a unit with no history has an empty trail,
counted as no_history; one delta extends only its unit's trail and a no-change delta changes none.
Bench prints one JSON line from a scripted journal on the real snapshot.

Each name-pinning CHECK awk-filters the node TAP lines of that one test file together with its
failure total, so a gate cannot pass because the named test never ran.

- [x] G1: DONE-WHEN 1 — trails are region-change events in seq order ending at current region, no cross-unit leak
  CHECK: cd world_lab && T=$(node --test test/unit-trails.test.mjs 2>&1) && printf "seqorder ok=%d filefail=%d\n" $(grep -c "^ok .*seq order" <<< "$T") $(grep -c "^not ok" <<< "$T")
  EXPECT: seqorder ok=1 filefail=0
  EVIDENCE: seqorder ok=1 filefail=0 (2026-12-16; fake journal u1 R1->R4->R6 seqs 0,1,3, u2 R2->R5, u3 empty; file 20 pass / 0 fail)

- [x] G2: DONE-WHEN 2 — cap drops oldest and counts dropped; aging is pure at a pinned time
  CHECK: cd world_lab && T=$(node --test test/unit-trails.test.mjs 2>&1) && printf "cap ok=%d pure ok=%d filefail=%d\n" $(grep -c "^ok .*cap" <<< "$T") $(grep -c "^ok .*pure" <<< "$T") $(grep -c "^not ok" <<< "$T")
  EXPECT: cap ok=1 pure ok=1 filefail=0
  EVIDENCE: cap ok=1 pure ok=1 filefail=0 (2026-12-16; maxPoints=3 over R1,R4,R5,R6,R7 keeps R5,R6,R7 dropped=2; opacity 1/half/0 at pinned times, stored trail reference unchanged by reads)

- [x] G3: DONE-WHEN 3 — no-history unit yields empty trail and increments the no-history count
  CHECK: cd world_lab && T=$(node --test test/unit-trails.test.mjs 2>&1) && printf "nohistory ok=%d filefail=%d\n" $(grep -c "^ok .*no history" <<< "$T") $(grep -c "^not ok" <<< "$T")
  EXPECT: nohistory ok=1 filefail=0
  EVIDENCE: nohistory ok=1 filefail=0 (2026-12-16; stats no_history 3 at seed -> 2 after one unit moves; unknown id reads empty and is not counted)

- [x] G4: DONE-WHEN 4 — one delta extends only that unit; a no-change delta changes none
  CHECK: cd world_lab && T=$(node --test test/unit-trails.test.mjs 2>&1) && printf "only ok=%d none ok=%d filefail=%d\n" $(grep -c "^ok .*only that unit" <<< "$T") $(grep -c "^ok .*changes no trail" <<< "$T") $(grep -c "^not ok" <<< "$T")
  EXPECT: only ok=1 none ok=1 filefail=0
  EVIDENCE: only ok=1 none ok=1 filefail=0 (2026-12-16; changed=["u2"] with u1/u3 trail references === before; same-region+foreign delta returns changed=[] and every reference ===)

- [x] G5: DONE-WHEN 5 — bench prints one JSON line {"piece":"unit-trails",...} with units_trailed, total_points, no_history, ms
  CHECK: cd world_lab && node pieces/unit-trails/bench.mjs
  EXPECT: {"piece":"unit-trails","units":77,"deltas":59,"units_trailed":30,"total_points":83,"no_history":47,"dropped":6,"ms":
  EVIDENCE: {"piece":"unit-trails","units":77,"deltas":59,"units_trailed":30,"total_points":83,"no_history":47,"dropped":6,"ms":15.02} (2026-12-16, one line; counts identical across repeated runs, ms 3.8-18.08 observed)

- [x] G6: DONE-WHEN 6a — the whole world_lab suite passes
  CHECK: cd world_lab && node --test "test/*.test.mjs" 2>&1 | grep -E "^# (pass|fail)"
  EXPECT: # fail 0
  EVIDENCE: # tests 662 / # pass 662 / # fail 0 (2026-12-16, after final piece content; also 659/659 before the 3 edge tests were added)

- [x] G7: DONE-WHEN 6b — python3 -m pytest -q passes with no edit outside FILES
  CHECK: python3 -m pytest -q 2>&1 | tail -1
  EXPECT: passed
  EVIDENCE: 6152 passed, 4 skipped, 868 xfailed, 1 warning in 235.58s (2026-12-16, run by the builder after final piece content; a checker sub-agent's identical run timed out at 240s at 64% and claimed nothing)

- [x] G8: STUDY note (FIRST-GO) ships inside the piece README with all five parts
  CHECK: grep -cE "ASKS:|BEST:|DATA:|PLAN:|DONE-10/10" world_lab/pieces/unit-trails/README.md
  EXPECT: 5
  EVIDENCE: 5 (2026-12-16)

- [x] G9: README carries API / Bench measured / Tests / CONTRACT ASK sections and the stated cap
  CHECK: printf "sections=%d caplines=%d\n" $(grep -cE "^## (API|Bench|Tests|CONTRACT ASK)" world_lab/pieces/unit-trails/README.md) $(grep -c "DEFAULT_MAX_POINTS" world_lab/pieces/unit-trails/README.md)
  EXPECT: sections=4 caplines=2
  EVIDENCE: sections=4 caplines=2 (2026-12-16)

- [x] G10: work is committed on the row branch, touching only FILES
  CHECK: git show --name-only --format= HEAD | grep -vE "^world_lab/(pieces/unit-trails/|test/unit-trails\.test\.mjs$)" | sort | tr '\n' ' '
  EXPECT:
  EVIDENCE: empty output on the first commit (2026-12-16) — the commit touches only world_lab/pieces/unit-trails/{GATES.md,README.md,bench.mjs,unit-trails.mjs} and world_lab/test/unit-trails.test.mjs; the pre-existing harness modification to opencode.json was left uncommitted. This evidence line itself landed by amending that commit (GATES.md only); node tests re-run green after the amend.
