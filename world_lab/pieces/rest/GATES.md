# Gates: W-world-rest (t_261215234745fe3648) — render only on change

Row: t_261215234745fe3648 · Piece: world_lab/pieces/rest · Tests: world_lab/test/rest.test.mjs
Scope: the render-loop controller every world scene uses: renders only on a dirty flag (delta, hover, camera
move), animates only while something animates, renders 0 frames while the document is hidden or the canvas
is off screen, and catches up with exactly one coalesced frame when visible again. Injectable frame source
and visibility sources so tests and the bench run headless with a fake requestAnimationFrame.

Each name-pinning CHECK awk-filters the node TAP lines of that one test (ok <n> - <name> / not ok <n> - <name>)
together with the file's failure total, so a gate cannot pass because the named test never ran.

- [x] G1: DONE-WHEN 1 — 60 s with no change renders 0 frames
  CHECK: cd world_lab && T=$(node --test test/rest.test.mjs 2>&1) && printf "idle60 ok=%d filefail=%d\n" $(printf "%s" "$T" | grep -c "^ok .*60 s with no change renders 0 frames") $(printf "%s" "$T" | grep -c "^not ok")
  EXPECT: idle60 ok=1 filefail=0
  EVIDENCE: idle60 ok=1 filefail=0

- [x] G2: DONE-WHEN 2 — one delta renders exactly the frames its animation needs, then stops
  CHECK: cd world_lab && T=$(node --test test/rest.test.mjs 2>&1) && printf "anim ok=%d filefail=%d\n" $(printf "%s" "$T" | grep -c "^ok .*exactly the frames its animation needs") $(printf "%s" "$T" | grep -c "^not ok")
  EXPECT: anim ok=1 filefail=0
  EVIDENCE: anim ok=1 filefail=0

- [x] G3: DONE-WHEN 3a — hidden renders 0 frames whatever arrives, one catch-up frame when shown
  CHECK: cd world_lab && T=$(node --test test/rest.test.mjs 2>&1) && printf "hidden ok=%d filefail=%d\n" $(printf "%s" "$T" | grep -c "^ok .*hidden renders 0 frames whatever arrives") $(printf "%s" "$T" | grep -c "^not ok")
  EXPECT: hidden ok=1 filefail=0
  EVIDENCE: hidden ok=1 filefail=0

- [x] G3b: DONE-WHEN 3b — off screen (IntersectionObserver gate) renders 0 frames, one catch-up frame on return
  CHECK: cd world_lab && T=$(node --test test/rest.test.mjs 2>&1) && printf "offscreen ok=%d filefail=%d\n" $(printf "%s" "$T" | grep -c "^ok .*off screen renders 0 frames") $(printf "%s" "$T" | grep -c "^not ok")
  EXPECT: offscreen ok=1 filefail=0
  EVIDENCE: offscreen ok=1 filefail=0

- [x] G4: the full rest test file passes (every rule of the brief has its test)
  CHECK: cd world_lab && node --test test/rest.test.mjs 2>&1 | grep -E "^# (pass|fail)"
  EXPECT: # fail 0
  EVIDENCE: # pass 26 | # fail 0

- [x] G5: DONE-WHEN 4 — bench prints one JSON line {"piece":"rest",...} with frames in the scripted 60 s scenario
  CHECK: cd world_lab && node pieces/rest/bench.mjs
  EXPECT: {"piece":"rest"
  EVIDENCE: {"piece":"rest","frames_rendered":27,"simulated_ms":60000,"idle_frames":0,"hidden_frames":0,"catchup_frames":1,"deltas":3,"invalidations":5,"coalesced":2}

- [x] G6: DONE-WHEN 5a — the whole world_lab suite passes (all test/*.test.mjs green)
  CHECK: cd world_lab && node --test "test/*.test.mjs" 2>&1 | grep -E "^# (pass|fail)"
  EXPECT: # fail 0
  EVIDENCE: # pass 84 | # fail 0

- [x] G7: DONE-WHEN 5b — python3 -m pytest -q passes with zero failures
  CHECK: OUT=$(python3 -m pytest -q 2>&1); printf "pytest_exit=%d %s\n" $? "$(printf %s "$OUT" | tail -1)"
  EXPECT: pytest_exit=0
  EVIDENCE: pytest_exit=0 6150 passed, 4 skipped, 868 xfailed in 117.49s (0:01:57)

- [x] G8: no edit outside FILES (world_lab/pieces/rest/ and world_lab/test/rest.test.mjs)
  CHECK: git show --name-only --format= HEAD | grep -vE "^world_lab/pieces/rest/|^world_lab/test/rest\.test\.mjs$" | sort | tr '\n' ' '
  EXPECT: 
  EVIDENCE: (no output)

- [x] G9: STUDY note (FIRST-GO) ships inside the piece README with all five parts (ASKS, BEST, DATA, PLAN, DONE-10/10)
  CHECK: grep -cE "ASKS:|BEST:|DATA:|PLAN:|DONE-10/10" world_lab/pieces/rest/README.md
  EXPECT: 5
  EVIDENCE: 5

- [x] G10: README carries the sibling-piece sections (API, Bench measured, Tests, CONTRACT ASK)
  CHECK: grep -cE "^## (API|Bench|Tests|CONTRACT ASK)" world_lab/pieces/rest/README.md
  EXPECT: 4
  EVIDENCE: 4

- [x] G11: work is committed on the row branch
  CHECK: git log --oneline -1
  EXPECT: t_261215234745fe3648
  EVIDENCE: 5e0ce1d t_261215234745fe3648: render only on change: rest loop, 0 frames at rest and when hidden
