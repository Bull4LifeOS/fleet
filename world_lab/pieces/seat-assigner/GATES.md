# Gates: SL-X W-world-g42 (t_261216100137f4743e) — seat assignment suggester

Row: t_261216100137f4743e · Piece: world_lab/pieces/seat-assigner · Tests: world_lab/test/seat-assigner.test.mjs
Scope: pure seat assignment suggester over board-shaped quests and seat-shaped workloads.
Reads no I/O, no clock; no edit outside world_lab/pieces/seat-assigner/ and
world_lab/test/seat-assigner.test.mjs. Each name-pinning CHECK counts the named TAP ok line
and the file's failure total so a gate cannot pass because a test never ran.

- [ ] G1: DONE-WHEN 1 — planted winner, exact tie by id, and all-idle first id
  CHECK: cd world_lab && T=$(node --test test/seat-assigner.test.mjs 2>&1) && printf "winner ok=%d tie ok=%d idle ok=%d filefail=%d\n" $(printf "%s" "$T" | grep -c "^ok .*least open claimed+READY load wins") $(printf "%s" "$T" | grep -c "^ok .*exact tie on load breaks by seat id") $(printf "%s" "$T" | grep -c "^ok .*all-idle input picks the first seat id") $(printf "%s" "$T" | grep -c "^not ok")
  EXPECT: winner ok=1 tie ok=1 idle ok=1 filefail=0
  EVIDENCE: pending

- [ ] G2: DONE-WHEN 2 — no-reader seat never suggested and counted no-reader in the bench
  CHECK: cd world_lab && T=$(node --test test/seat-assigner.test.mjs 2>&1) && printf "noreader ok=%d filefail=%d\n" $(printf "%s" "$T" | grep -c "^ok .*no-workload seat is no reader yet") $(printf "%s" "$T" | grep -c "^not ok")
  EXPECT: noreader ok=1 filefail=0
  EVIDENCE: pending

- [ ] G3: DONE-WHEN 3 — winner/runner-up counts as data; single-seat runner-up null
  CHECK: cd world_lab && T=$(node --test test/seat-assigner.test.mjs 2>&1) && printf "counts ok=%d single ok=%d filefail=%d\n" $(printf "%s" "$T" | grep -c "^ok .*suggestion carries winner and runner-up counts") $(printf "%s" "$T" | grep -c "^ok .*single-seat input suggests it with runner-up null") $(printf "%s" "$T" | grep -c "^not ok")
  EXPECT: counts ok=1 single ok=1 filefail=0
  EVIDENCE: pending

- [ ] G4: DONE-WHEN 4 — empty quest input yields explicit null + reason, never a guessed seat
  CHECK: cd world_lab && T=$(node --test test/seat-assigner.test.mjs 2>&1) && printf "empty ok=%d filefail=%d\n" $(printf "%s" "$T" | grep -c "^ok .*empty quest input yields no suggestion") $(printf "%s" "$T" | grep -c "^not ok")
  EXPECT: empty ok=1 filefail=0
  EVIDENCE: pending

- [ ] G5: DONE-WHEN 5 — bench prints one JSON line with seats considered, suggestions made, no-reader seats, ms per 1,000 suggestions
  CHECK: cd world_lab && node pieces/seat-assigner/bench.mjs
  EXPECT: "piece":"seat-assigner"
  EVIDENCE: pending

- [ ] G6: the full seat-assigner test file passes
  CHECK: cd world_lab && node --test test/seat-assigner.test.mjs 2>&1 | grep -E "^# (pass|fail)"
  EXPECT: # fail 0
  EVIDENCE: pending

- [ ] G7: DONE-WHEN 6a — whole world_lab suite passes
  CHECK: cd world_lab && node --test "test/*.test.mjs" 2>&1 | grep -E "^# (pass|fail)"
  EXPECT: # fail 0
  EVIDENCE: pending

- [ ] G8: DONE-WHEN 6b — python3 -m pytest -q passes
  CHECK: OUT=$(python3 -m pytest -q 2>&1); printf "pytest_exit=%d %s\n" $? "$(printf %s "$OUT" | tail -1)"
  EXPECT: pytest_exit=0
  EVIDENCE: pending

- [ ] G9: no edit outside FILES (world_lab/pieces/seat-assigner/ and world_lab/test/seat-assigner.test.mjs)
  CHECK: git diff --name-only HEAD -- . | grep -vE "^world_lab/pieces/seat-assigner/|^world_lab/test/seat-assigner\.test\.mjs$" | sort | tr '\n' ' '
  EXPECT:
  EVIDENCE: pending

- [ ] G10: STUDY note ships inside the piece README with all five parts
  CHECK: grep -cE "ASKS:|BEST:|DATA:|PLAN:|DONE-10/10" world_lab/pieces/seat-assigner/README.md
  EXPECT: 5
  EVIDENCE: pending

- [ ] G11: README carries API, Bench, Tests and CONTRACT ASK sections
  CHECK: grep -cE "^## (API|Bench|Tests|CONTRACT ASK)" world_lab/pieces/seat-assigner/README.md
  EXPECT: 4
  EVIDENCE: pending

- [ ] G12: work is committed on the row branch
  CHECK: git log --oneline -1
  EXPECT: t_261216100137f4743e
  EVIDENCE: pending
