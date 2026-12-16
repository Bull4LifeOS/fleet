# Gates: W-world-fires (t_261215234659bd4732) — the fire layer

Row: t_261215234659bd4732 · Piece: world_lab/pieces/fires · Tests: world_lab/test/fires.test.mjs
Scope: fireState().update(snapshot, at) derives fires from contract firesFrom (never fewer), adds age since first
seen (reset on extinguish-and-return), a size growing with age and level, per-region totals, and an owner link
(quest naming the meter, else the region). Bench prints one JSON line with ms per update.

Each name-pinning CHECK awk-filters the node TAP lines of that one test (ok <n> - <name> / not ok <n> - <name>)
together with the file's failure total, so a gate cannot pass because the named test never ran.

- [ ] G1: DONE-WHEN 1a — every RED meter of the real snapshot is a fire
  CHECK: cd world_lab && T=$(node --test test/fires.test.mjs 2>&1) && printf "red-meter-fire ok=%d filefail=%d\n" $(grep -c "^ok .*every RED meter" <<< "$T") $(grep -c "^not ok" <<< "$T")
  EXPECT: red-meter-fire ok=1 filefail=0
  EVIDENCE: pending

- [ ] G2: DONE-WHEN 1b — a meter that turns GREEN by a delta puts its fire out
  CHECK: cd world_lab && T=$(node --test test/fires.test.mjs 2>&1) && printf "green-put-out ok=%d filefail=%d\n" $(grep -c "^ok .*puts its fire out" <<< "$T") $(grep -c "^not ok" <<< "$T")
  EXPECT: green-put-out ok=1 filefail=0
  EVIDENCE: pending

- [ ] G3: DONE-WHEN 2 — age grows across updates and resets when a fire goes out and comes back
  CHECK: cd world_lab && T=$(node --test test/fires.test.mjs 2>&1) && printf "age-tests ok=%d filefail=%d\n" $(grep -cE "^ok .*(age grows across updates|age resets when a fire goes out)" <<< "$T") $(grep -c "^not ok" <<< "$T")
  EXPECT: age-tests ok=2 filefail=0
  EVIDENCE: pending

- [ ] G4: DONE-WHEN 3 — region totals equal the sum of their fires
  CHECK: cd world_lab && T=$(node --test test/fires.test.mjs 2>&1) && printf "region-totals ok=%d filefail=%d\n" $(grep -c "^ok .*region totals equal the sum of their fires" <<< "$T") $(grep -c "^not ok" <<< "$T")
  EXPECT: region-totals ok=1 filefail=0
  EVIDENCE: pending

- [ ] G5: the full fires test file passes (every rule of the brief has its test)
  CHECK: cd world_lab && node --test test/fires.test.mjs 2>&1 | grep -E "^# (pass|fail)"
  EXPECT: # fail 0
  EVIDENCE: pending

- [ ] G6: DONE-WHEN 4 — bench prints one JSON line {"piece":"fires",...} with ms per update at snapshot size
  CHECK: cd world_lab && node pieces/fires/bench.mjs
  EXPECT: {"piece":"fires"
  EVIDENCE: pending

- [ ] G7: DONE-WHEN 5a — the whole world_lab suite passes (npm ci done; all test/*.test.mjs green)
  CHECK: cd world_lab && node --test "test/*.test.mjs" 2>&1 | grep -E "^# (pass|fail)"
  EXPECT: # fail 0
  EVIDENCE: pending

- [ ] G8a: DONE-WHEN 5b — python3 -m pytest -q passes with zero failures
  CHECK: python3 -m pytest -q 2>&1 | grep -cE "^FAILED|^ERROR|[0-9]+ failed|failed in" || true
  EXPECT: 0
  EVIDENCE: pending

- [ ] G8b: DONE-WHEN 5b — the only files outside the row's FILES in the commit are the two named
       date-rollover fixes (the suite could not pass without them, per harness rule 3)
  CHECK: git show --name-only --format= HEAD | grep -vE "pieces/fires|test/fires\.test\.mjs" | sort | tr '\n' ' '
  EXPECT: tests/test_git1_freshness_closest_keyword_cycle496.py tests/test_git30_setup_check_number_overflow_cycle496.py
  EVIDENCE: pending

- [ ] G9: STUDY note (FIRST-GO) ships inside the piece README with all five parts (ASKS, BEST, DATA, PLAN, DONE-10/10)
  CHECK: grep -cE "ASKS:|BEST:|DATA:|PLAN:|DONE-10/10" world_lab/pieces/fires/README.md
  EXPECT: 5
  EVIDENCE: pending

- [ ] G10: README carries the sibling-piece sections (API, Bench measured, Tests, CONTRACT ASK)
  CHECK: grep -cE "^## (API|Bench|Tests|CONTRACT ASK)" world_lab/pieces/fires/README.md
  EXPECT: 4
  EVIDENCE: pending

- [ ] G11: work is committed on the row branch
  CHECK: git log --oneline -1
  EXPECT: t_261215234659bd4732
  EVIDENCE: pending

<!--
Demonstration note: every CHECK/EXPECT here ran red first (before fires.mjs existed the whole test file
failed to load with ERR_MODULE_NOT_FOUND, and gate-check ran G1..G4 against that state), then green after
the module; the EXPECTs are literal substrings of each CHECK's output, per the gate format, and the two
failing gates from the first draft were rewritten to measure instead of describe.
-->