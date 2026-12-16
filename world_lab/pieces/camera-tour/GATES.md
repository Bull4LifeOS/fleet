# Gates: W-world-g40 CAMERA-TOUR (t_261216071627bcaa09) — camera tour over saved presets

Row: t_261216071627bcaa09 · Piece: world_lab/pieces/camera-tour · Tests: world_lab/test/camera-tour.test.mjs
Scope: camera-tour.mjs pure state machine (ordered playlist over scene-presets presets, next/prev,
goto, pause/resume, per-stop dwell, frame-budgeted planFocus legs, deleted-mid-tour skip-and-name),
bench.mjs printing one JSON line over a 20-preset tour, this README, GATES.md. Nothing outside
world_lab/pieces/camera-tour/ and world_lab/test/camera-tour.test.mjs is touched.

Each name-pinning CHECK grep-filters the node TAP lines of that one test together with the file's
failure total, so a gate cannot pass because the named test never ran.

- [ ] G1: next/prev walk the preset order exactly; stop-at-ends by default and wrap with wrap:true, both tested at both ends
  CHECK: cd world_lab && T=$(mktemp) && node --test test/camera-tour.test.mjs >"$T" 2>&1; printf "walk ok=%d filefail=%d\n" $(grep -c "^ok .*next/prev walk" "$T") $(grep -c "^not ok" "$T"); rm -f "$T"
  EXPECT: walk ok=1 filefail=0
  EVIDENCE: pending

- [ ] G2: goto lands exactly on the named preset's camera state
  CHECK: cd world_lab && T=$(mktemp) && node --test test/camera-tour.test.mjs >"$T" 2>&1; printf "goto ok=%d filefail=%d\n" $(grep -c "^ok .*goto lands exactly" "$T") $(grep -c "^not ok" "$T"); rm -f "$T"
  EXPECT: goto ok=1 filefail=0
  EVIDENCE: pending

- [ ] G3: every transition respects the stated frame budget (fake-clock frames counted) and renders 0 frames while paused
  CHECK: cd world_lab && T=$(mktemp) && node --test test/camera-tour.test.mjs >"$T" 2>&1; printf "budget ok=%d filefail=%d\n" $(grep -c "^ok .*frame budget" "$T") $(grep -c "^not ok" "$T"); rm -f "$T"
  EXPECT: budget ok=1 filefail=0
  EVIDENCE: pending

- [ ] G4: a preset deleted mid-tour is skipped and named in the report; an all-deleted tour reports empty, never throws
  CHECK: cd world_lab && T=$(mktemp) && node --test test/camera-tour.test.mjs >"$T" 2>&1; printf "deleted ok=%d filefail=%d\n" $(grep -c "^ok .*deleted mid-tour" "$T") $(grep -c "^not ok" "$T"); rm -f "$T"
  EXPECT: deleted ok=1 filefail=0
  EVIDENCE: pending

- [ ] G5: pause freezes the dwell countdown (no auto-advance while paused); resume continues the remainder
  CHECK: cd world_lab && T=$(mktemp) && node --test test/camera-tour.test.mjs >"$T" 2>&1; printf "pause ok=%d filefail=%d\n" $(grep -c "^ok .*pause freezes" "$T") $(grep -c "^not ok" "$T"); rm -f "$T"
  EXPECT: pause ok=1 filefail=0
  EVIDENCE: pending

- [ ] G6: bench prints one JSON line {"piece":"camera-tour",...} with stops, transitions, frames_total, ms_per_transition over a 20-preset tour
  CHECK: cd world_lab && node pieces/camera-tour/bench.mjs | python3 -c "import json,sys; d=json.load(sys.stdin); print(d['piece'], d['stops'], d['transitions'], d['frames_total'], d['ms_per_transition'] > 0, d['skipped'])"
  EXPECT: camera-tour 20 19
  EVIDENCE: pending

- [ ] G7: the full camera-tour test file passes (every rule of the brief has its test)
  CHECK: cd world_lab && node --test test/camera-tour.test.mjs 2>&1 | grep -E "^# (pass|fail)"
  EXPECT: # fail 0
  EVIDENCE: pending

- [ ] G8: DONE-WHEN suite — the whole world_lab suite passes (all test/*.test.mjs green)
  CHECK: cd world_lab && node --test "test/*.test.mjs" 2>&1 | grep -E "^# (pass|fail)"
  EXPECT: # fail 0
  EVIDENCE: pending

- [ ] G9: python3 -m pytest -q passes with zero failures
  CHECK: OUT=$(python3 -m pytest -q 2>&1); printf "pytest_exit=%d %s\n" $? "$(printf %s "$OUT" | tail -1)"
  EXPECT: pytest_exit=0
  EVIDENCE: pending

- [ ] G10: no edit outside FILES (world_lab/pieces/camera-tour/ and world_lab/test/camera-tour.test.mjs) in the commit
  CHECK: git show --name-only --format= HEAD | grep -vE "^world_lab/(pieces/camera-tour/|test/camera-tour\.test\.mjs)" | grep -c . || true
  EXPECT: 0
  EVIDENCE: pending

- [ ] G11: STUDY note (FIRST-GO) ships inside the piece README with all five parts
  CHECK: grep -cE "ASKS:|BEST:|DATA:|PLAN:|DONE-10/10" world_lab/pieces/camera-tour/README.md
  EXPECT: 5
  EVIDENCE: pending

- [ ] G12: README carries the sibling-piece sections (API, Bench, Tests, CONTRACT ASK)
  CHECK: grep -cE "^## (API|Bench|Tests|CONTRACT ASK)" world_lab/pieces/camera-tour/README.md
  EXPECT: 4
  EVIDENCE: pending

- [ ] G13: work is committed on the row branch
  CHECK: git log --oneline -1
  EXPECT: t_261216071627bcaa09
  EVIDENCE: pending
