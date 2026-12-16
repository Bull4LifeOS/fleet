# Gates: W-world-g05 (t_2612160316116c03c2) — ROADS FLOW: pulses along roads for deltas only

Row: t_2612160316116c03c2 · Piece: world_lab/pieces/roadflow · Tests: world_lab/test/roadflow.test.mjs
Scope: a delta that touches two regions spawns one pulse on the road between them for a fixed
duration; many deltas on one road within one second merge into that pulse with a count; no delta
-> no pulse -> no frame. Pure flow module (no DOM, no timers, no rAF) plus an injected-THREE
instanced layer that schedules nothing. Builds on layout (region centres) and the feed contract
(delta + pre-image regions); edits nothing outside this piece and its test file.

Each name-pinning CHECK awk-filters the node TAP lines of that one test (ok <n> - <name>) together
with the file's failure total, so a gate cannot pass because the named test never ran.

- [x] G1: DONE-WHEN 1 — a two-region delta spawns one pulse for the fixed duration, gone at bornAt+durationMs
  CHECK: cd world_lab && T=$(node --test test/roadflow.test.mjs 2>&1) && printf "lifetime ok=%d filefail=%d\n" $(printf "%s" "$T" | grep -c "^ok .*for the fixed duration") $(printf "%s" "$T" | grep -c "^not ok")
  EXPECT: lifetime ok=1 filefail=0
  EVIDENCE: lifetime ok=1 filefail=0

- [x] G2: DONE-WHEN 2a — many deltas on one road within one second merge into one pulse with a count
  CHECK: cd world_lab && T=$(node --test test/roadflow.test.mjs 2>&1) && printf "batch ok=%d filefail=%d\n" $(printf "%s" "$T" | grep -c "^ok .*merge into one pulse with a count") $(printf "%s" "$T" | grep -c "^not ok")
  EXPECT: batch ok=1 filefail=0
  EVIDENCE: batch ok=1 filefail=0

- [x] G2b: DONE-WHEN 2b — the batch window closes at exactly bornAt+batchMs; merges never extend the lifetime; the reverse road is separate
  CHECK: cd world_lab && T=$(node --test test/roadflow.test.mjs 2>&1) && printf "boundary ok=%d never=%d reverse=%d filefail=%d\n" $(printf "%s" "$T" | grep -c "^ok .*at exactly born plus batchMs") $(printf "%s" "$T" | grep -c "^ok .*never extends the fixed lifetime") $(printf "%s" "$T" | grep -c "^ok .*reverse road") $(printf "%s" "$T" | grep -c "^not ok")
  EXPECT: boundary ok=1 never=1 reverse=1 filefail=0
  EVIDENCE: boundary ok=1 never=1 reverse=1 filefail=0

- [x] G3: DONE-WHEN 3 — no pulses at rest: 60 s with no delta needs no frame, and a rest loop stops at expiry
  CHECK: cd world_lab && T=$(node --test test/roadflow.test.mjs 2>&1) && printf "rest ok=%d loop=%d filefail=%d\n" $(printf "%s" "$T" | grep -c "^ok .*no pulses at rest over 60 s") $(printf "%s" "$T" | grep -c "^ok .*renders nothing at rest and stops") $(printf "%s" "$T" | grep -c "^not ok")
  EXPECT: rest ok=1 loop=1 filefail=0
  EVIDENCE: rest ok=1 loop=1 filefail=0

- [x] G4: the full roadflow test file passes (every rule of the brief has its test)
  CHECK: cd world_lab && node --test test/roadflow.test.mjs 2>&1 | grep -E "^# (pass|fail)"
  EXPECT: # fail 0
  EVIDENCE: # pass 30 | # fail 0

- [x] G5: DONE-WHEN 4 — bench: 500 deltas over 60 s -> frames drawn, one JSON line, 0 idle frames
  CHECK: cd world_lab && node pieces/roadflow/bench.mjs
  EXPECT: "idle_frames_drawn":0
  EVIDENCE: {"piece":"roadflow","deltas":500,"simulated_ms":60000,"frames_checked":3600,"frames_drawn":3018,"last_expiry_ms":55300,"idle_frames_checked":582,"idle_frames_drawn":0,"pairs":500,"pulses_spawned":100,"merged":400,"expired":100,"process_ms":42.17}

- [x] G6: DONE-WHEN 5a — the whole world_lab suite passes (all test/*.test.mjs green)
  CHECK: cd world_lab && node --test "test/*.test.mjs" 2>&1 | grep -E "^# (pass|fail)"
  EXPECT: # fail 0
  EVIDENCE: # pass 395 | # fail 0

- [x] G7: DONE-WHEN 5b — python3 -m pytest -q passes with zero failures
  CHECK: OUT=$(python3 -m pytest -q 2>&1); printf "pytest_exit=%d %s\n" $? "$(printf %s "$OUT" | tail -1)"
  EXPECT: pytest_exit=0
  EVIDENCE: pytest_exit=0 6150 passed, 4 skipped, 868 xfailed in 105.74s (0:01:45)

- [x] G8: no edit outside FILES (world_lab/pieces/roadflow/ and world_lab/test/roadflow.test.mjs)
  CHECK: git show --name-only --format= HEAD | grep -vE "^world_lab/pieces/roadflow/|^world_lab/test/roadflow\.test\.mjs$" | sort | tr '\n' ' '
  EXPECT:
  EVIDENCE: (no output)

- [x] G9: STUDY note (FIRST-GO) ships inside the piece README with all five parts (ASKS, BEST, DATA, PLAN, DONE-10/10)
  CHECK: grep -cE "ASKS:|BEST:|DATA:|PLAN:|DONE-10/10" world_lab/pieces/roadflow/README.md
  EXPECT: 5
  EVIDENCE: 5

- [x] G10: README carries the sibling-piece sections (API, Bench measured, Tests, CONTRACT ASK)
  CHECK: grep -cE "^## (API|Bench|Tests|CONTRACT ASK)" world_lab/pieces/roadflow/README.md
  EXPECT: 4
  EVIDENCE: 4

- [x] G11: work is committed on the row branch
  CHECK: git log --oneline -1
  EXPECT: t_2612160316116c03c2
  EVIDENCE: 694257f t_2612160316116c03c2: ROADS FLOW: pulses along roads for deltas only (roadflow piece + layer, 30 tests, bench 500 deltas/60s)
