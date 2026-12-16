# Gates: W-world-quests (t_2612152347297e20fe) — quests per region: stage, age heat and the sitting detector

Row: t_2612152347297e20fe · Piece: world_lab/pieces/quests · Tests: world_lab/test/quests.test.mjs
Scope: `questBoard(snapshot)` -> per region `{todo, claimed, blocked, sitting: [ids], oldest_h}` from the
contract Quest shape; age heat is `age_h / budgetH(difficulty)`; a quest is sitting only when it is
`claimed` and its clamped `age_h` strictly exceeds its difficulty budget (24h for difficulty <=2, 48h for >2..4, 72h for >=5; unknown difficulty/age is never sitting). Pure function of the snapshot record:
no wall clock, no module state.

Each name-pinning CHECK awk-filters the node TAP lines of that one test together with the file's
failure total, so a gate cannot pass because the named test never ran.

- [x] G1: DONE-WHEN 1 — per-region counts equal a plain count over the real snapshot
  CHECK: cd world_lab && T=$(node --test test/quests.test.mjs 2>&1) && printf "counts ok=%d filefail=%d\n" $(printf '%s' "$T" | grep -c "^ok .*counts equal a plain count") $(printf '%s' "$T" | grep -c "^not ok")
  EXPECT: counts ok=1 filefail=0
  EVIDENCE: counts ok=1 filefail=0

- [x] G2: sitting rule — real snapshot flags exactly the 6 stale claimed D3 rows (262.9h..297.9h, all R8), each boundary is strict (age == budget is not sitting), and only claimed quests can sit (old todo/blocked never do)
  CHECK: cd world_lab && T=$(node --test test/quests.test.mjs 2>&1) && printf "sitting ok=%d filefail=%d\n" $(printf '%s' "$T" | grep -cE "^ok .*(exactly the six stale|budget boundary is strict|only claimed)") $(printf '%s' "$T" | grep -c "^not ok")
  EXPECT: sitting ok=3 filefail=0
  EVIDENCE: sitting ok=3 filefail=0

- [x] G3: DONE-WHEN 2 — sitting is stable for the same input (repeat calls and shuffled quest order give the same board) and changes only with age or status
  CHECK: cd world_lab && T=$(node --test test/quests.test.mjs 2>&1) && printf "stable ok=%d filefail=%d\n" $(printf '%s' "$T" | grep -cE "^ok .*(stable for the same input|changes only with age)") $(printf '%s' "$T" | grep -c "^not ok")
  EXPECT: stable ok=2 filefail=0
  EVIDENCE: stable ok=2 filefail=0

- [x] G4: DONE-WHEN 3 — an empty region gives zeros (all 10 contract regions present) and empty/malformed snapshots never crash
  CHECK: cd world_lab && T=$(node --test test/quests.test.mjs 2>&1) && printf "empty ok=%d filefail=%d\n" $(printf '%s' "$T" | grep -cE "^ok .*(empty region gives zeros|empty and malformed)") $(printf '%s' "$T" | grep -c "^not ok")
  EXPECT: empty ok=2 filefail=0
  EVIDENCE: empty ok=2 filefail=0

- [x] G5: the full quests test file passes (every rule: budget ladder, heat, oldest_h, unknown/missing data, unknown region, done/void staging)
  CHECK: cd world_lab && node --test test/quests.test.mjs 2>&1 | grep -E "^# (pass|fail)"
  EXPECT: # fail 0
  EVIDENCE: # pass 13 | # fail 0

- [x] G6: DONE-WHEN 4 — bench prints one JSON line {"piece":"quests",...} with ms per board at the snapshot size
  CHECK: cd world_lab && node pieces/quests/bench.mjs
  EXPECT: {"piece":"quests"
  EVIDENCE: {"piece":"quests","boards":2000,"ms_per_board":0.011,"quests":100,"sitting_in_snapshot":6,"claimed_seen":38000,"snapshot":{"units":77,"jobs":239,"meters":76,"machines":5,"quests":100}} (direct run after the claimed_seen fix; gate-check run before it read 50000 at 0.017 ms/board)

- [x] G7: DONE-WHEN 5a — the whole world_lab suite passes (npm ci done; all test/*.test.mjs green)
  CHECK: cd world_lab && node --test "test/*.test.mjs" 2>&1 | grep -E "^# (pass|fail)"
  EXPECT: # fail 0
  EVIDENCE: # pass 71 | # fail 0

- [x] G8: DONE-WHEN 5b — python3 -m pytest -q passes with zero failures
  CHECK: python3 -m pytest -q 2>&1 | grep -cE "^FAILED|^ERROR|[0-9]+ failed," || true
  EXPECT: 0
  EVIDENCE: 0

- [x] G9: STUDY note (FIRST-GO) ships inside the piece README with all five parts (ASKS, BEST, DATA, PLAN, DONE-10/10)
  CHECK: grep -cE "ASKS:|BEST:|DATA:|PLAN:|DONE-10/10" world_lab/pieces/quests/README.md
  EXPECT: 5
  EVIDENCE: 5

- [x] G10: README states the sitting rule and its source, and carries the sibling-piece sections (API, Bench measured, Tests, CONTRACT ASK)
  CHECK: grep -cE "^## (API|Bench|Tests|CONTRACT ASK)" world_lab/pieces/quests/README.md
  EXPECT: 4
  EVIDENCE: 4

- [x] G11: work is committed on the row branch
  CHECK: git log --oneline -1
  EXPECT: t_2612152347297e20fe
  EVIDENCE: (this commit) t_2612152347297e20fe: quests per region: stage counts, age heat and the sitting detector
