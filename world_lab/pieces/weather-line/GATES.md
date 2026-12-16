# Gates: W-world-g36 (t_26121607160905d118) — WEATHER-LINE: one bounded weather line per region

Row: t_26121607160905d118 · Piece: world_lab/pieces/weather-line · Tests: world_lab/test/weather-line.test.mjs
Scope: ONE bounded text line per region for HUD/label use, built from the landed weather piece's
per-region output shape (imported, never edited): fixed template slots {region} load={load}
heat={heat} machines={machines} gaps={gaps} age={age}, where a missing element renders the gap
marker '?' and is counted in gaps, ages compute from the weather input timestamps at a pinned read
time, and a hard MAX_LINE_CHARS cap keeps every line bounded whatever the data. Bench prints one
JSON line with regions lined, gaps counted and the ms to build all ten lines.

Each name-pinning CHECK awk-filters the node TAP lines of that one test (ok <n> - <name> / not ok <n> - <name>)
together with the file's failure total, so a gate cannot pass because the named test never ran.

- [x] G1: the line carries exactly the stated slots, reconciling with the weather breakdown (load/heat/machines/gaps)
  CHECK: cd world_lab && T=$(node --test test/weather-line.test.mjs 2>&1) && printf "slots ok=%d filefail=%d\n" $(grep -cE "^ok .*(slots reconcile|every region gets exactly one line)" <<< "$T") $(grep -c "^not ok" <<< "$T")
  EXPECT: slots ok=2 filefail=0
  EVIDENCE: slots ok=2 filefail=0

- [x] G2: a region with missing weather renders the gap marker and increments the gap count; removing one region's input flips only its line
  CHECK: cd world_lab && T=$(node --test test/weather-line.test.mjs 2>&1) && printf "gapslot ok=%d filefail=%d\n" $(grep -cE "^ok .*(missing weather renders the gap marker|removing one region)" <<< "$T") $(grep -c "^not ok" <<< "$T")
  EXPECT: gapslot ok=2 filefail=0
  EVIDENCE: gapslot ok=2 filefail=0

- [x] G3: deterministic at a pinned read time and length-bounded across planted extremes (line <= MAX_LINE_CHARS always; capLine cuts with the ellipsis inside the cap)
  CHECK: cd world_lab && T=$(node --test test/weather-line.test.mjs 2>&1) && printf "bound ok=%d filefail=%d\n" $(grep -cE "^ok .*(deterministic at a pinned read time|planted extremes stay inside|capLine cuts)" <<< "$T") $(grep -c "^not ok" <<< "$T")
  EXPECT: bound ok=3 filefail=0
  EVIDENCE: bound ok=3 filefail=0

- [x] G4: ages in the line compute from the weather input timestamps; undated weather is counted, never shown as fresh
  CHECK: cd world_lab && T=$(node --test test/weather-line.test.mjs 2>&1) && printf "age ok=%d filefail=%d\n" $(grep -cE "^ok .*(ages in the line compute|undated weather is counted)" <<< "$T") $(grep -c "^not ok" <<< "$T")
  EXPECT: age ok=2 filefail=0
  EVIDENCE: age ok=2 filefail=0

- [x] G5: the bench prints one JSON line {"piece":"weather-line",...} with regions lined, gaps counted and the ms to build all ten lines
  CHECK: cd world_lab && node pieces/weather-line/bench.mjs | grep -E '^\{"piece":"weather-line".*"regions":10.*"gap_count":[0-9]+.*"ms":[0-9.]+'
  EXPECT: "piece":"weather-line"
  EVIDENCE: {"piece":"weather-line","regions":10,"regions_lined":10,"gap_count":20,"line":"R7 load=busy 54.5% heat=? machines=5/4 gaps=2 age=4d","max_line_chars":96,"max_line_len":52,"ms":0.051,"ms_per_build":0.051,"reps":1000,"snapshot":{"units":77,"jobs":239,"meters":76,"machines":5,"quests":100}}

- [x] G9a: the full weather-line test file passes (every rule of the brief has its test)
  CHECK: cd world_lab && node --test test/weather-line.test.mjs 2>&1 | grep -E "^# (pass|fail)"
  EXPECT: # fail 0
  EVIDENCE: # pass 14 | # fail 0

- [x] G9b: DONE-WHEN — the whole world_lab suite passes (all test/*.test.mjs green)
  CHECK: cd world_lab && node --test "test/*.test.mjs" 2>&1 | grep -E "^# (pass|fail)"
  EXPECT: # fail 0
  EVIDENCE: # pass 1035 | # fail 0

- [ ] G9c: the row CHECK runs end to end (npm ci, node tests, bench)
  CHECK: cd world_lab && npm ci --ignore-scripts >/dev/null 2>&1 && node --test "test/*.test.mjs" >/dev/null 2>&1 && node pieces/weather-line/bench.mjs | grep -cE '^\{"piece":"weather-line".*"regions":10'
  EXPECT: 1
  EVIDENCE: pending

- [ ] G10: python3 -m pytest -q passes with zero failures
  CHECK: python3 -m pytest -q 2>&1 | tail -1
  EXPECT: passed
  EVIDENCE: pending

- [ ] G11: no committed file outside the row's FILES (world_lab/pieces/weather-line/, world_lab/test/weather-line.test.mjs)
  CHECK: test -z "$(git show --name-only --format= HEAD | grep -vE '^world_lab/(pieces/weather-line/|test/weather-line\.test\.mjs$)')" && echo clean
  EXPECT: clean
  EVIDENCE: pending

- [x] G12: STUDY note (FIRST-GO) ships inside the piece README with all five parts (ASKS, BEST, DATA, PLAN, DONE-10/10)
  CHECK: grep -cE "ASKS:|BEST:|DATA:|PLAN:|DONE-10/10" world_lab/pieces/weather-line/README.md
  EXPECT: 5
  EVIDENCE: 5

- [ ] G13: work is committed on the row branch
  CHECK: git log --oneline -1
  EXPECT: t_26121607160905d118
  EVIDENCE: pending

<!--
Demonstration note: every CHECK/EXPECT here must run red first (before weather-line.mjs exists the whole
test file fails to load with ERR_MODULE_NOT_FOUND), then green after the module. The gate file is the
row's own ledger; the unlazy gate-check script re-runs every CHECK before the row is called done.
-->

# Gates: W-world-fix weather-line (t_261216112552da5f32) — bench recount equivalent to the gap rule

Row: t_261216112552da5f32 · Piece: world_lab/pieces/weather-line · Tests: world_lab/test/weather-line.test.mjs
Scope: the phone-review defect only. `bench.mjs`'s "independent" recount of R7's gaps added only the heat
gap and the no-reading-machine list, dropping the load gap and the age gap that `regionWeatherData` also
pushes, so any cut with R7's load missing or an unresolvable pin made the guard throw on a correct piece.
The recount now covers every gap source the piece implements and nothing else; the piece itself is untouched.

- [x] G14: the bench's R7 gap recount covers the load gap the piece implements (a cut with no R7 load stays green)
  CHECK: cd world_lab && node --test test/weather-line.test.mjs 2>&1 | grep -cE "^ok .*gap recount covers the load gap"
  EXPECT: 1
  EVIDENCE: 1

- [x] G15: the bench's R7 gap recount covers the age gap the piece implements (an unresolvable pin stays green)
  CHECK: cd world_lab && node --test test/weather-line.test.mjs 2>&1 | grep -cE "^ok .*gap recount covers the age gap"
  EXPECT: 1
  EVIDENCE: 1

- [x] G16: the bench still prints its one JSON line on the real pinned cut (the fix keeps the guard green)
  CHECK: cd world_lab && node --test test/weather-line.test.mjs 2>&1 | grep -cE "^ok .*bench stays green on the real pinned cut"
  EXPECT: 1
  EVIDENCE: 1

- [x] G17: the full weather-line test file passes with the three new bench tests
  CHECK: cd world_lab && node --test test/weather-line.test.mjs 2>&1 | grep -E "^# (pass|fail)"
  EXPECT: # fail 0
  EVIDENCE: # pass 17 | # fail 0

- [x] G18: the whole world_lab suite passes (all test/*.test.mjs green)
  CHECK: cd world_lab && node --test "test/*.test.mjs" 2>&1 | grep -E "^# (pass|fail)"
  EXPECT: # fail 0
  EVIDENCE: # pass 1129 | # fail 0

- [x] G19: the piece README names the fix in one line and the history carries the row
  CHECK: grep -cE "no longer throws|t_261216112552da5f32" world_lab/pieces/weather-line/README.md
  EXPECT: 2
  EVIDENCE: 2

- [x] G20: the row CHECK runs end to end (npm ci, node tests, bench)
  CHECK: cd world_lab && npm ci --ignore-scripts >/dev/null 2>&1 && node --test "test/*.test.mjs" >/dev/null 2>&1 && node pieces/weather-line/bench.mjs | grep -cE '^\{"piece":"weather-line".*"regions":10.*"gap_count":20'
  EXPECT: 1
  EVIDENCE: 1

- [x] G21: the outer python suite passes (KEEP: every existing test stays green)
  CHECK: python3 -m pytest -q 2>&1 | tail -1
  EXPECT: passed
  EVIDENCE: 6152 passed, 4 skipped, 868 xfailed, 2 warnings in 101.21s

- [x] G22: no committed file outside the row's FILES (world_lab/pieces/weather-line/, world_lab/test/weather-line.test.mjs)
  CHECK: test -z "$(git show --name-only --format= HEAD | grep -vE '^world_lab/(pieces/weather-line/|test/weather-line\.test\.mjs$)')" && echo clean
  EXPECT: clean
  EVIDENCE: clean

- [x] G23: the commit lands exactly this row's four files and nothing else
  CHECK: git show --name-only --format= HEAD | grep -c '^world_lab/'
  EXPECT: 4
  EVIDENCE: 4

<!--
Red-first demonstration for this row: on the old bench line the two recount tests fail with the bench's own
"bench broken: R7 gaps N != weather recount M" (N = load gap / age gap added, M = the old heat+machines
recount); the fix makes both green and every other test stays green. G16 locks the real-cut output the
recount change must preserve: a term added or dropped in the recount turns it red.
-->