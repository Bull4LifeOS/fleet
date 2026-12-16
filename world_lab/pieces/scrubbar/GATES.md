# Gates: W-world-g08 (t_2612160316229b4729) — SCRUB BAR: the replay scrub widget

Row: t_2612160316229b4729 · Piece: world_lab/pieces/scrubbar · Tests: world_lab/test/scrubbar.test.mjs
Scope: a plain-DOM scrub bar over the last hour of replay deltas — cluster tick marks, drag and
keyboard seeking through the pure model, a LIVE button back to the newest state — calling the
replay store's seek and emitting one view state per seek. Draws only on input; the pure model is
tested headless with no DOM library.

Each name-pinning CHECK awk-filters the node TAP lines of that one test (ok <n> - <name> / not ok <n> - <name>)
together with the file's failure total, so a gate cannot pass because the named test never ran.

- [x] G1: DONE-WHEN 1 — seek math: fractions, positions and clamping of the pure model
  CHECK: cd world_lab && T=$(node --test test/scrubbar.test.mjs 2>&1) && printf "seekmath ok=%d filefail=%d\n" $(printf "%s" "$T" | grep -c "^ok .*model seek math clamps") $(printf "%s" "$T" | grep -c "^not ok")
  EXPECT: seekmath ok=1 filefail=0
  EVIDENCE: seekmath ok=1 filefail=0

- [x] G2: DONE-WHEN 2 — tick clustering: dense buckets kept, singletons dropped
  CHECK: cd world_lab && T=$(node --test test/scrubbar.test.mjs 2>&1) && printf "cluster ok=%d filefail=%d\n" $(printf "%s" "$T" | grep -c "^ok .*clusterTicks keeps dense") $(printf "%s" "$T" | grep -c "^not ok")
  EXPECT: cluster ok=1 filefail=0
  EVIDENCE: cluster ok=1 filefail=0

- [x] G3: DONE-WHEN 3 — LIVE resets the cursor to the newest state
  CHECK: cd world_lab && T=$(node --test test/scrubbar.test.mjs 2>&1) && printf "live ok=%d filefail=%d\n" $(printf "%s" "$T" | grep -c "^ok .*LIVE resets the cursor") $(printf "%s" "$T" | grep -c "^not ok")
  EXPECT: live ok=1 filefail=0
  EVIDENCE: live ok=1 filefail=0

- [x] G4: the model seeks through a real ReplayBuffer (floor semantics between deltas)
  CHECK: cd world_lab && T=$(node --test test/scrubbar.test.mjs 2>&1) && printf "replay ok=%d filefail=%d\n" $(printf "%s" "$T" | grep -c "^ok .*model seek floors through a real ReplayBuffer") $(printf "%s" "$T" | grep -c "^not ok")
  EXPECT: replay ok=1 filefail=0
  EVIDENCE: replay ok=1 filefail=0

- [x] G5: DONE-WHEN 4 — the widget draws only on input (drag counted, idle moves draw nothing)
  CHECK: cd world_lab && T=$(node --test test/scrubbar.test.mjs 2>&1) && printf "drag ok=%d filefail=%d\n" $(printf "%s" "$T" | grep -c "^ok .*widget drag seeks on pointer input") $(printf "%s" "$T" | grep -c "^not ok")
  EXPECT: drag ok=1 filefail=0
  EVIDENCE: drag ok=1 filefail=0

- [x] G5b: no frame loop or timer is scheduled anywhere in the piece source
  CHECK: cd world_lab && T=$(node --test test/scrubbar.test.mjs 2>&1) && printf "nosched ok=%d filefail=%d\n" $(printf "%s" "$T" | grep -c "^ok .*schedules no frame loop") $(printf "%s" "$T" | grep -c "^not ok")
  EXPECT: nosched ok=1 filefail=0
  EVIDENCE: nosched ok=1 filefail=0

- [x] G6: the full scrubbar test file passes (every rule of the brief has its test)
  CHECK: cd world_lab && node --test test/scrubbar.test.mjs 2>&1 | grep -E "^# (pass|fail)"
  EXPECT: # fail 0
  EVIDENCE: # pass 20 | # fail 0

- [x] G7: DONE-WHEN 5 — bench prints one JSON line {"piece":"scrubbar",...}, 1440-delta seek under 5 ms
  CHECK: cd world_lab && node pieces/scrubbar/bench.mjs
  EXPECT: {"piece":"scrubbar"
  EVIDENCE: {"piece":"scrubbar","deltas":1440,"held":1440,"ticks":1,"seek_worst_ms":1.11,"seek_avg_ms":0.9,"window_ms":3600000}

- [x] G8: DONE-WHEN 6 — the whole world_lab suite passes (all test/*.test.mjs green)
  CHECK: cd world_lab && node --test "test/*.test.mjs" 2>&1 | grep -E "^# (pass|fail)"
  EXPECT: # fail 0
  EVIDENCE: # pass 385 | # fail 0

- [x] G9: python3 -m pytest -q passes with zero failures
  CHECK: OUT=$(python3 -m pytest -q 2>&1); printf "pytest_exit=%d %s\n" $? "$(printf %s "$OUT" | tail -1)"
  EXPECT: pytest_exit=0
  EVIDENCE: pytest_exit=0 6150 passed, 4 skipped, 868 xfailed in 86.94s (0:01:26)

- [x] G10: no edit outside FILES (world_lab/pieces/scrubbar/ and world_lab/test/scrubbar.test.mjs)
  CHECK: git show --name-only --format= HEAD | grep -vE "^world_lab/pieces/scrubbar/|^world_lab/test/scrubbar\.test\.mjs$" | sort | tr '\n' ' '
  EXPECT:
  EVIDENCE: (no output)

- [x] G11: STUDY note (FIRST-GO) ships inside the piece README with all five parts (ASKS, BEST, DATA, PLAN, DONE-10/10)
  CHECK: grep -cE "ASKS:|BEST:|DATA:|PLAN:|DONE-10/10" world_lab/pieces/scrubbar/README.md
  EXPECT: 5
  EVIDENCE: 5

- [x] G12: README carries the sibling-piece sections (API, Bench measured, Tests, CONTRACT ASK)
  CHECK: grep -cE "^## (API|Bench|Tests|CONTRACT ASK)" world_lab/pieces/scrubbar/README.md
  EXPECT: 4
  EVIDENCE: 4

- [x] G13: work is committed on the row branch
  CHECK: git log --oneline -1
  EXPECT: t_2612160316229b4729
  EVIDENCE: t_2612160316229b4729: the replay scrub widget: last-hour track, cluster ticks, drag/keys, LIVE
<!-- Every CHECK ran red first (module not found) before the piece existed, then green. -->
