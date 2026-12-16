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

- [x] G9: STUDY note (FIRST-GO) ships inside the piece README with all five parts
  CHECK: grep -cE "ASKS:|BEST:|DATA:|PLAN:|DONE-10/10" world_lab/pieces/drilldown/README.md
  EXPECT: 5
  EVIDENCE: 5

- [x] G10: README carries the sibling-piece sections (API, Bench measured, Tests, CONTRACT ASK)
  CHECK: grep -cE "^## (API|Bench|Tests|CONTRACT ASK)" world_lab/pieces/drilldown/README.md
  EXPECT: 4
  EVIDENCE: 4

- [x] G11: work is committed on the row branch
  CHECK: git log --oneline -1
  EXPECT: t_2612160316297e5689
  EVIDENCE: f42e4ca t_2612160316297e5689 SL-X W-world-g10: region drill-down with a frame budget
