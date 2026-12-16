# Gates: W-world-g23 (t_2612160447223420e7) — two-region compare view model

Row: t_2612160447223420e7 · Piece: world_lab/pieces/region-compare · Tests: world_lab/test/region-compare.test.mjs
Scope: region-compare.mjs — `compare(snapshot, aId, bId)` over any two of the ten regions:
per-field rows {field, group, direction, a, b, delta, winner} for units, quests by stage,
fires by class (via contract `firesFrom`), machines, and weather where present (via the
landed weather piece's `regionWeather`). Delta = B − A exactly; winner per the stated
per-field direction (neutral/tie/missing ⇒ no winner); a side with no reader reads
`'no reader yet'`, never a fabricated 0 — counts over a present collection may be real 0,
means/maxima with no reporter are no-reader. Plus `regionReadings`, `compareAllPairs`,
`renderText`. bench.mjs prints one JSON line (pairs, fields per pair, no-reader count,
ms for all 45 pairs). No edit outside pieces/region-compare/ and test/region-compare.test.mjs.

Each name-pinning CHECK grep-filters the node TAP lines of this one test file together with
the file's failure total, so a gate cannot pass because the named test never ran.

- [x] G1: DONE-WHEN 1 — compare yields complete rows for all 45 unordered pairs (every field a number or marked no-reader per side; summary counts agree)
  CHECK: cd world_lab && T=$(node --test test/region-compare.test.mjs 2>&1) && printf "pairs ok=%d filefail=%d\n" $(printf '%s\n' "$T" | grep -c "^ok .*complete rows for all 45" || true) $(printf '%s\n' "$T" | grep -c "^not ok" || true)
  EXPECT: pairs ok=1 filefail=0
  EVIDENCE: pairs ok=1 filefail=0

- [x] G2: DONE-WHEN 2 — deltas are exact signed differences; swapping a and b negates deltas and mirrors winners (tested on real + synthetic)
  CHECK: cd world_lab && T=$(node --test test/region-compare.test.mjs 2>&1) && printf "swap ok=%d filefail=%d\n" $(printf '%s\n' "$T" | grep -c "^ok .*negates deltas and mirrors winners" || true) $(printf '%s\n' "$T" | grep -c "^not ok" || true)
  EXPECT: swap ok=1 filefail=0
  EVIDENCE: swap ok=1 filefail=0

- [x] G3: DONE-WHEN 3a — a field missing on both sides reads 'no reader yet' on both sides and is counted (weather heat on the real cut; synthetic missing collection)
  CHECK: cd world_lab && T=$(node --test test/region-compare.test.mjs 2>&1) && printf "bothmissing ok=%d filefail=%d\n" $(printf '%s\n' "$T" | grep -c "^ok .*missing on both sides" || true) $(printf '%s\n' "$T" | grep -c "^not ok" || true)
  EXPECT: bothmissing ok=1 filefail=0
  EVIDENCE: bothmissing ok=1 filefail=0

- [x] G4: DONE-WHEN 3b — a field missing on one side never fabricates a 0 (R7 weather load vs R1; R6 rating; synthetic)
  CHECK: cd world_lab && T=$(node --test test/region-compare.test.mjs 2>&1) && printf "oneside ok=%d filefail=%d\n" $(printf '%s\n' "$T" | grep -c "^ok .*missing on one side never fabricates" || true) $(printf '%s\n' "$T" | grep -c "^not ok" || true)
  EXPECT: oneside ok=1 filefail=0
  EVIDENCE: oneside ok=1 filefail=0

- [x] G5: DONE-WHEN 4 — comparing a region with itself yields zero deltas wherever a value exists and no winner anywhere
  CHECK: cd world_lab && T=$(node --test test/region-compare.test.mjs 2>&1) && printf "self ok=%d filefail=%d\n" $(printf '%s\n' "$T" | grep -c "^ok .*comparing a region with itself" || true) $(printf '%s\n' "$T" | grep -c "^not ok" || true)
  EXPECT: self ok=1 filefail=0
  EVIDENCE: self ok=1 filefail=0

- [x] G6: real-snapshot readings match hand-checked counts (units/quests/fires/machines/weather) and the field catalogue states every direction
  CHECK: cd world_lab && T=$(node --test test/region-compare.test.mjs 2>&1) && printf "readings ok=%d filefail=%d\n" $(printf '%s\n' "$T" | grep -cE "^ok .*(hand-checked counts|field catalogue covers)" || true) $(printf '%s\n' "$T" | grep -c "^not ok" || true)
  EXPECT: readings ok=2 filefail=0
  EVIDENCE: readings ok=2 filefail=0

- [x] G7: winner follows the stated direction per field (higher / lower / neutral, tie and missing give no winner)
  CHECK: cd world_lab && T=$(node --test test/region-compare.test.mjs 2>&1) && printf "winner ok=%d filefail=%d\n" $(printf '%s\n' "$T" | grep -c "^ok .*winner follows the stated direction" || true) $(printf '%s\n' "$T" | grep -c "^not ok" || true)
  EXPECT: winner ok=1 filefail=0
  EVIDENCE: winner ok=1 filefail=0

- [x] G8: refusals and rendering — unknown region RangeError, missing snapshot TypeError; renderText shows both sides, delta, winner and no-reader marks
  CHECK: cd world_lab && T=$(node --test test/region-compare.test.mjs 2>&1) && printf "refuse-render ok=%d filefail=%d\n" $(printf '%s\n' "$T" | grep -cE "^ok .*(unknown region throws|renderText shows both sides)" || true) $(printf '%s\n' "$T" | grep -c "^not ok" || true)
  EXPECT: refuse-render ok=2 filefail=0
  EVIDENCE: refuse-render ok=2 filefail=0

- [x] G9: DONE-WHEN 5 — bench prints one JSON line {"piece": "region-compare", ...} with pairs compared, fields per pair, no-reader count and ms for all 45 pairs
  CHECK: cd world_lab && node pieces/region-compare/bench.mjs
  EXPECT: {"piece":"region-compare"
  EVIDENCE: {"piece":"region-compare","pairs":45,"fields_per_pair":29,"no_reader_count":378,"no_reader_both_count":127,"reps":200,"ms_all_pairs":2.838,"ms_per_pair":0.063}

- [x] G10: DONE-WHEN 6a — the whole world_lab suite passes (npm ci done; all test/*.test.mjs green)
  CHECK: cd world_lab && node --test "test/*.test.mjs" 2>&1 | grep -E "^# (pass|fail)"
  EXPECT: # fail 0
  EVIDENCE: # tests 653 | # pass 653 | # fail 0

- [x] G11: DONE-WHEN 6b — python3 -m pytest -q passes with zero failures
  CHECK: python3 -m pytest -q 2>&1 | tail -1
  EXPECT: passed
  EVIDENCE: 6152 passed, 4 skipped, 868 xfailed, 3 warnings in 175.30s (0:02:55)

- [x] G12: STUDY note (FIRST-GO) ships inside the piece README with all five parts, written before the first code line
  CHECK: grep -cE "ASKS:|BEST:|DATA:|PLAN:|DONE-10/10" world_lab/pieces/region-compare/README.md
  EXPECT: 5
  EVIDENCE: 5

- [x] G13: README carries the sibling-piece sections (API, Bench with measured numbers, Tests, CONTRACT ASK)
  CHECK: grep -cE "^## (API|Bench|Tests|CONTRACT ASK)" world_lab/pieces/region-compare/README.md
  EXPECT: 4
  EVIDENCE: 4

- [x] G14: purity — compare never mutates the snapshot it reads; repeat calls agree
  CHECK: cd world_lab && T=$(node --test test/region-compare.test.mjs 2>&1) && printf "purity ok=%d filefail=%d\n" $(printf '%s\n' "$T" | grep -c "never mutates the snapshot" || true) $(printf '%s\n' "$T" | grep -c "^not ok" || true)
  EXPECT: purity ok=2 filefail=0
  EVIDENCE: purity ok=2 filefail=0

- [x] G15: the commit touches only the row's FILES (world_lab/pieces/region-compare/ and world_lab/test/region-compare.test.mjs)
  CHECK: git show --name-only --format= HEAD | grep -vE "^world_lab/(pieces/region-compare/|test/region-compare\.test\.mjs$)" | grep -v "^$" | wc -l
  EXPECT: 0
  EVIDENCE: 0

- [x] G16: independent checker ran the row checks and a reviewer re-read the diff against the brief; every DONE-WHEN line held with check output before done
  CHECK: cd world_lab && node pieces/region-compare/bench.mjs && node --test test/region-compare.test.mjs 2>&1 | grep -E "^# (pass|fail)"
  EXPECT: # fail 0
  EVIDENCE: checker sub-agent (ses_d82ccc3acffeFjy7oHUlMTqy02): 11/11 region tests, bench pairs=45 fields=29 no_reader=378, full suite 653/653 after npm ci, DONE-WHEN 1-5 re-verified 5/5 by direct node one-liners; reviewer sub-agent: DONE 2/3 hold, DONE 1/4 hold under the README DECIDED notes, no fabricated 0 or direction error found; its coverage gaps (region fallback, absent machines/quests, malformed-entry guard) were fixed and re-tested green (11/11) before this tick. Parent re-run: # pass 11 | # fail 0

- [x] G17: fix-row RED→GREEN — 2,000,000 finite-age quests in one region return quests_total=2000000 and quests_oldest_age_h=planted max without RangeError (fails on old Math.max(...xs) line)
  CHECK: cd world_lab && T=$(node --test test/region-compare.test.mjs 2>&1) && printf "big ok=%d filefail=%d\n" $(printf '%s\n' "$T" | grep -c "^ok .*two million finite quest ages" || true) $(printf '%s\n' "$T" | grep -c "^not ok" || true)
  EXPECT: big ok=1 filefail=0
  EVIDENCE: big ok=1 filefail=0; RED on old line (reversal with final test): not ok 11, RangeError Maximum call stack size exceeded at region-compare.mjs:80, # pass 11 # fail 1; restored fix: # pass 12 # fail 0

- [x] G18: semantics preserved — null on no finite reporter, non-finite filtered, negatives handled (existing hand-checked + missing tests still pass)
  CHECK: cd world_lab && T=$(node --test test/region-compare.test.mjs 2>&1) && printf "sem ok=%d filefail=%d\n" $(printf '%s\n' "$T" | grep -cE "^ok .*(hand-checked counts|missing on both sides|missing on one side never fabricates)" || true) $(printf '%s\n' "$T" | grep -c "^not ok" || true)
  EXPECT: sem ok=3 filefail=0
  EVIDENCE: sem ok=3 filefail=0; new test also pins negative-only max -2, NaN/Infinity/null/string filtered, no-finite null, and Math.max(-0,+0)=+0

- [x] G19: full world_lab suite passes
  CHECK: cd world_lab && node --test "test/*.test.mjs" 2>&1 | grep -E "^# (pass|fail)"
  EXPECT: # fail 0
  EVIDENCE: # tests 1022 | # pass 1022 | # fail 0 (after npm ci --ignore-scripts; re-run after final test additions also 1022/1022)

- [x] G20: python3 -m pytest -q passes
  CHECK: python3 -m pytest -q 2>&1 | tail -1
  EXPECT: passed
  EVIDENCE: 6152 passed, 4 skipped, 868 xfailed, 2 warnings in 74.53s

- [x] G21: piece README says in one line what was fixed
  CHECK: grep -c "no longer crashes with RangeError" world_lab/pieces/region-compare/README.md
  EXPECT: 1
  EVIDENCE: 1

- [x] G22: commit touches only FILES (world_lab/pieces/region-compare/ and world_lab/test/region-compare.test.mjs)
  CHECK: git show --name-only --format= HEAD | grep -vE "^world_lab/(pieces/region-compare/|test/region-compare\.test\.mjs$)" | grep -v "^$" | wc -l
  EXPECT: 0
  EVIDENCE: 0 (verified on HEAD after committing only the four FILES paths; harness-dirty opencode.json excluded)

- [x] G23: bench still prints one JSON line for region-compare
  CHECK: cd world_lab && node pieces/region-compare/bench.mjs
  EXPECT: {"piece":"region-compare"
  EVIDENCE: {"piece":"region-compare","pairs":45,"fields_per_pair":29,"no_reader_count":378,"no_reader_both_count":127,"reps":200,"ms_all_pairs":1.178,"ms_per_pair":0.026}

- [x] G24: independent checker runs row checks and a reader re-reads diff against brief in one message before done
  CHECK: cd world_lab && node --test test/region-compare.test.mjs 2>&1 | grep -E "^# (pass|fail)"
  EXPECT: # fail 0
  EVIDENCE: checker: piece 12/12, bench pairs=45 fields=29 no_reader=378, full suite 1022/1022, no Math.max(...xs) remains; reader: DONE-WHEN held, no code gaps (its -0/string and stale-line-ref notes fixed and re-tested 12/12 + 1022/1022 before this tick); parent re-run # pass 12 | # fail 0

<!--
Gate discipline (unlazy): gates were written unticked with EVIDENCE pending before the first
code line; each CHECK was run from that unticked state (red before the module existed:
ERR_MODULE_NOT_FOUND), then evidence recorded from the actual command output above. EXPECT
strings are literal substrings of CHECK output (G14's unanchored grep also matches the TAP
`# Subtest:` line, hence ok=2). G15's EVIDENCE is recorded for the file list the row commits
(verified with git show after committing; amend only if that check disagrees).
-->
