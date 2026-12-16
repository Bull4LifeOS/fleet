# Gates: W-world-g10 (t_2612160316297e5689) — region drill-down with a frame budget

Row: t_2612160316297e5689 · Piece: world_lab/pieces/drilldown · Tests: world_lab/test/drilldown.test.mjs
Scope: click a region on the map and land in its detail view (its units, quests and fires from the snapshot,
the other regions dimmed and frozen) in a bounded number of frames, then back to the exact map state;
0 frames at rest. Pure transition model plus a rest-loop driver; the three.js adapter takes scene
objects passed in.

Each name-pinning CHECK greps the node TAP lines of that one test together with the file's failure
total, so a gate cannot pass because the named test never ran.

- [x] G1: DONE-WHEN 1 — transition frames within budget (enter/exit settle <= 30 frames, every region)
  CHECK: cd world_lab && T=$(mktemp) && node --test test/drilldown.test.mjs >"$T" 2>&1; printf "budget ok=%d filefail=%d\n" $(grep -c "^ok .*settles within the frame budget" "$T") $(grep -c "^not ok" "$T"); rm -f "$T"
  EXPECT: budget ok=1 filefail=0
  EVIDENCE: budget ok=1 filefail=0

- [x] G2: DONE-WHEN 2 — back restores the map state exactly
  CHECK: cd world_lab && T=$(mktemp) && node --test test/drilldown.test.mjs >"$T" 2>&1; printf "restore ok=%d filefail=%d\n" $(grep -c "^ok .*back restores the map state" "$T") $(grep -c "^not ok" "$T"); rm -f "$T"
  EXPECT: restore ok=1 filefail=0
  EVIDENCE: restore ok=1 filefail=0

- [x] G3: DONE-WHEN 3 — detail lists match the snapshot counts for every region
  CHECK: cd world_lab && T=$(mktemp) && node --test test/drilldown.test.mjs >"$T" 2>&1; printf "counts ok=%d filefail=%d\n" $(grep -c "^ok .*detail lists match the snapshot counts" "$T") $(grep -c "^not ok" "$T"); rm -f "$T"
  EXPECT: counts ok=1 filefail=0
  EVIDENCE: counts ok=1 filefail=0

- [x] G4: DONE-WHEN 4 — bench prints one JSON line {"piece":"drilldown",...} asserting the budget and 0 idle frames
  CHECK: cd world_lab && node pieces/drilldown/bench.mjs
  EXPECT: {"piece":"drilldown"
  EVIDENCE: {"piece":"drilldown","frame_budget":30,"enter_frames":18,"exit_frames":12,"transitions":21,"max_transition_frames":18,"total_transition_frames":303,"round_trip_frames":30,"interrupted_exit_frames":3,"idle_frames":0,"simulated_ms":66160,"regions":10,"detail_counts":{"units":77,"jobs":239,"meters":76,"machines":5,"quests":100,"fires":24},"snapshot":{"units":77,"jobs":239,"meters":76,"machines":5,"quests":100,"fires":24}}

- [x] G5: the full drilldown test file passes
  CHECK: cd world_lab && node --test test/drilldown.test.mjs 2>&1 | grep -E "^# (pass|fail)"
  EXPECT: # fail 0
  EVIDENCE: # pass 26 | # fail 0

- [x] G6: DONE-WHEN 5a — the whole world_lab suite passes
  CHECK: cd world_lab && node --test "test/*.test.mjs" 2>&1 | grep -E "^# (pass|fail)"
  EXPECT: # fail 0
  EVIDENCE: # pass 391 | # fail 0

- [x] G7: DONE-WHEN 5b — python3 -m pytest -q passes with zero failures
  CHECK: OUT=$(python3 -m pytest -q 2>&1); printf "pytest_exit=%d %s\n" $? "$(printf %s "$OUT" | tail -1)"
  EXPECT: pytest_exit=0
  EVIDENCE: pytest_exit=0 6150 passed, 4 skipped, 868 xfailed in 197.94s (0:03:17)

- [x] G8: no edit outside FILES (world_lab/pieces/drilldown/ and world_lab/test/drilldown.test.mjs)
  CHECK: git show --name-only --format= HEAD | grep -vE "^world_lab/pieces/drilldown/|^world_lab/test/drilldown\.test\.mjs$" | sort | tr '\n' ' '
  EXPECT:
  EVIDENCE: (no output)

- [x] G9: STUDY notes (FIRST-GO) ship inside the piece README with all five parts (landing row + fix row)
  CHECK: grep -cE "ASKS:|BEST:|DATA:|PLAN:|DONE-10/10" world_lab/pieces/drilldown/README.md
  EXPECT: 10
  EVIDENCE: 10

- [x] G10: README carries the sibling-piece sections (API, Bench measured, Tests, CONTRACT ASK)
  CHECK: grep -cE "^## (API|Bench|Tests|CONTRACT ASK)" world_lab/pieces/drilldown/README.md
  EXPECT: 4
  EVIDENCE: 4

- [x] G11: work is committed on the row branch
  CHECK: git log --oneline -1
  EXPECT: t_2612160316297e5689
  EVIDENCE: f42e4ca t_2612160316297e5689 SL-X W-world-g10: region drill-down with a frame budget

G1..G11 above are the landing row's evidence, pinned to its own commit (21b06a44313d / f42e4ca): G8
and G11 read `HEAD`, so after later rows land they are historical, not re-runnable here. The fix
row below re-proves scope (F5) and commit (F7) on its own commit.

## Fix row t_261216073236452c81 — PHONE-REVIEW defect: regionIdForUnit(snapshot, null) throws

Row: t_261216073236452c81 · Piece: world_lab/pieces/drilldown · Tests: world_lab/test/drilldown.test.mjs
Scope: one named defect and nothing else — a click that hit no unit (the picking piece's null on
empty ground) reached `regionIdForUnit` and threw a TypeError instead of reading as no region,
crashing the click-to-region bridge. Files: pieces/drilldown/{drilldown.mjs,README.md,GATES.md} +
test/drilldown.test.mjs.

- [x] F1: RED — the new test fails on the unfixed line, by itself (S07: a committed check, red on the unfixed code)
  CHECK: cd world_lab && F=pieces/drilldown/drilldown.mjs && cp "$F" /tmp/dd.fixed.mjs && node -e 'const fs=require("fs");let s=fs.readFileSync("pieces/drilldown/drilldown.mjs","utf8");const n=s.replace("  if (unitId === null || unitId === undefined) return null;\n","");if(n===s)process.exit(3);fs.writeFileSync("pieces/drilldown/drilldown.mjs",n)' && T=$(mktemp) && node --test test/drilldown.test.mjs >"$T" 2>&1; printf "patched=1 red ok=%d fail=%d\n" $(grep -c "^ok .*empty-ground" "$T") $(grep -c "^not ok" "$T"); cp /tmp/dd.fixed.mjs "$F"; rm -f "$T" /tmp/dd.fixed.mjs
  EXPECT: patched=1 red ok=0 fail=1
  EVIDENCE: patched=1 red ok=0 fail=1

- [ ] F2: GREEN — the new test passes on the fixed piece, and only that test is new in the file
  CHECK: cd world_lab && T=$(mktemp) && node --test test/drilldown.test.mjs >"$T" 2>&1; printf "fix ok=%d filefail=%d filetests=%d\n" $(grep -c "^ok .*empty-ground" "$T") $(grep -c "^not ok" "$T") $(grep -c "^# tests" "$T"); rm -f "$T"
  EXPECT: fix ok=1 filefail=0 filetests=27
  EVIDENCE: pending

- [x] F3: DONE-WHEN "every other test green" — the whole world_lab suite (the row's own Check)
  CHECK: cd world_lab && node --test "test/*.test.mjs" 2>&1 | grep -E "^# (tests|pass|fail)" | tr '\n' ' '
  EXPECT: # pass 1022 # fail 0
  EVIDENCE: # tests 1022 # pass 1022 # fail 0

- [x] F4: DONE-WHEN "every other test green" — the repo's python suite, zero failures
  CHECK: OUT=$(python3 -m pytest -q 2>&1); printf "pytest_exit=%d %s\n" $? "$(printf %s "$OUT" | tail -1)"
  EXPECT: pytest_exit=0
  EVIDENCE: pytest_exit=0 6152 passed, 4 skipped, 868 xfailed, 2 warnings in 75.89s (0:01:15)

- [x] F5: no edit outside the row's FILES (pieces/drilldown/ and test/drilldown.test.mjs)
  CHECK: printf "outside=%d\n" $(git show --name-only --format= HEAD | grep -vcE "^world_lab/pieces/drilldown/|^world_lab/test/drilldown\.test\.mjs$|^$")
  EXPECT: outside=0
  EVIDENCE: outside=0

- [x] F6: the piece README carries the one-line fix note and the fix row's five-part STUDY note
  CHECK: printf "fixline=%d studynote=%d\n" $(grep -c "review fix t_261216073236452c81" world_lab/pieces/drilldown/README.md) $(grep -cE "ASKS:|BEST:|DATA:|PLAN:|DONE-10/10" world_lab/pieces/drilldown/README.md)
  EXPECT: fixline=1 studynote=10
  EVIDENCE: fixline=1 studynote=10

- [x] F7: the fix is committed on the row branch
  CHECK: git log --oneline -1
  EXPECT: t_261216073236452c81
  EVIDENCE: 339a94f4 t_261216073236452c81: drilldown regionIdForUnit reads an empty-ground click as no region (null) instead of throwing TypeError, with a RED-first test, README fix note and fix gates F1-F7
