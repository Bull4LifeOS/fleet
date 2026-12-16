# Gates: W-world-g17 (t_26121604465517692d) — perf HUD with frames and CPU numbers

Row: t_26121604465517692d · Piece: world_lab/pieces/perf-hud · Tests: world_lab/test/perf-hud.test.mjs
Scope: the perf HUD (G-17): frames rendered (rendered-at-rest = 0 as its own proof), frame time, and CPU%
per piece/scene label, each number with its source (the counter that produced it) and age, computed from a
bounded ring of frame/CPU samples fed by the scene on the landed rest piece's render-on-change discipline.
The HUD owns no timer and no frame scheduler of its own: it updates on sample events only, so at rest it
adds 0 renders. A metric with no contributing sample reads 'no reader yet' and is counted, never faked
with a 0 that looks measured. Node-testable with fake clocks/counters, no GPU.

Each name-pinning CHECK awk-filters the node TAP lines of that one test (ok <n> - <name> / not ok <n> - <name>)
together with the file's failure total, so a gate cannot pass because the named test never ran.

- [x] G1: DONE-WHEN 1 — frames-rendered counts only actual renders (exact scripted count; idle window = 0)
  CHECK: cd world_lab && T=$(node --test test/perf-hud.test.mjs 2>&1) && printf "framesexact ok=%d filefail=%d\n" $(printf "%s" "$T" | grep -c "^ok .*scripted scenario exact") $(printf "%s" "$T" | grep -c "^not ok")
  EXPECT: framesexact ok=1 filefail=0
  EVIDENCE: framesexact ok=1 filefail=0

- [x] G2: DONE-WHEN 2 — frame-time and CPU% computed from the sample ring with stated windows; empty ring reads no reader yet, counted
  CHECK: cd world_lab && T=$(node --test test/perf-hud.test.mjs 2>&1) && printf "ringwin ok=%d noreader ok=%d filefail=%d\n" $(printf "%s" "$T" | grep -c "^ok .*frame time and cpu_pct are ring means") $(printf "%s" "$T" | grep -c "^ok .*reads no reader yet, counted per read metric") $(printf "%s" "$T" | grep -c "^not ok")
  EXPECT: ringwin ok=1 noreader ok=1 filefail=0
  EVIDENCE: ringwin ok=1 noreader ok=1 filefail=0

- [x] G3: DONE-WHEN 3 — every HUD number carries source + age; readings older than the stated stale age are marked stale, never live
  CHECK: cd world_lab && T=$(node --test test/perf-hud.test.mjs 2>&1) && printf "stale ok=%d filefail=%d\n" $(printf "%s" "$T" | grep -c "^ok .*marked stale") $(printf "%s" "$T" | grep -c "^not ok")
  EXPECT: stale ok=1 filefail=0
  EVIDENCE: stale ok=1 filefail=0

- [x] G4: DONE-WHEN 4 — the HUD adds 0 renders of its own at rest (fake-timer tested; updates ride sample events only)
  CHECK: cd world_lab && T=$(node --test test/perf-hud.test.mjs 2>&1) && printf "rest ok=%d filefail=%d\n" $(printf "%s" "$T" | grep -c "^ok .*adds 0 renders of its own at rest") $(printf "%s" "$T" | grep -c "^not ok")
  EXPECT: rest ok=1 filefail=0
  EVIDENCE: rest ok=1 filefail=0

- [x] G5: DONE-WHEN 5 — bench prints one JSON line {"piece":"perf-hud",...} with samples in, frames counted, no-reader-yet count, ms per 1,000 samples folded
  CHECK: cd world_lab && node pieces/perf-hud/bench.mjs
  EXPECT: {"piece":"perf-hud"
  EVIDENCE: {"piece":"perf-hud","samples_in":20252,"frames_counted":26,"no_reader_yet_count":2,"ms_per_1000_samples_folded":2.275,"simulated_ms":60000,"idle_frames":0,"ring_size":240,"evicted":20012,"scripted_mean_frame_ms":20,"scripted_mean_cpu_pct":37.692,"mean_frame_ms":15.988,"mean_cpu_pct":54.5}

- [x] G6: DONE-WHEN 6a — the whole world_lab suite passes (all test/*.test.mjs green)
  CHECK: cd world_lab && node --test "test/*.test.mjs" 2>&1 | grep -E "^# (pass|fail)"
  EXPECT: # fail 0
  EVIDENCE: # pass 661 | # fail 0

- [x] G7: DONE-WHEN 6b — python3 -m pytest -q passes with zero failures
  CHECK: OUT=$(python3 -m pytest -q 2>&1); printf "pytest_exit=%d %s\n" $? "$(printf %s "$OUT" | tail -1)"
  EXPECT: pytest_exit=0
  EVIDENCE: pytest_exit=0 6152 passed, 4 skipped, 868 xfailed in 309.12s (0:05:09)

- [x] G8: no edit outside FILES (world_lab/pieces/perf-hud/ and world_lab/test/perf-hud.test.mjs)
  CHECK: git show --name-only --format= HEAD | grep -vE "^world_lab/pieces/perf-hud/|^world_lab/test/perf-hud\.test\.mjs$" | sort | tr '\n' ' '
  EXPECT: 
  EVIDENCE: (no output)

- [x] G9: STUDY note (FIRST-GO) ships inside the piece README with all five parts
  CHECK: grep -cE "ASKS:|BEST:|DATA:|PLAN:|DONE-10/10" world_lab/pieces/perf-hud/README.md
  EXPECT: 5
  EVIDENCE: 5

- [x] G10: README carries the sibling-piece sections (API, Bench measured, Tests, CONTRACT ASK)
  CHECK: grep -cE "^## (API|Bench|Tests|CONTRACT ASK)" world_lab/pieces/perf-hud/README.md
  EXPECT: 4
  EVIDENCE: 4

- [x] G11: work is committed on the row branch
  CHECK: git log --oneline -1
  EXPECT: t_26121604465517692d
  EVIDENCE: acd2877 t_26121604465517692d: perf HUD with frames and CPU numbers (W-world-g17) (sha pre-amend; amend only records this evidence)
