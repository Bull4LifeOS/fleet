# Gates: SL-X W-world-g11 (t_26121603163215a5c9) — minimap of the same scene, rendered on change

Row: t_26121603163215a5c9 · Piece: world_lab/pieces/minimap · Tests: world_lab/test/minimap.test.mjs
Scope: a second orthographic view of the same scene into a small canvas: pure bounds/projection/
frame/click-focus math plus a change tracker, and a three.js view (scene/renderer passed in) that
renders the identical scene object through its own top-down orthographic camera only when the scene
version or the camera frame changes. The camera frame is drawn as a rectangle in a separate
annotation scene; clicks answer a clamped focus target. No second copy of the scene's geometry.

Each name-pinning CHECK awk-filters the node TAP lines of that one test (ok <n> - <name> / not ok <n> - <name>)
together with the file's failure total, so a gate cannot pass because the named test never ran.

- [x] G1: DONE-WHEN 1a — render count follows changes (scene version, camera frame, coalescing, identical repeats are no-ops)
  CHECK: cd world_lab && T=$(node --test test/minimap.test.mjs 2>&1) && printf "coalesce ok=%d filefail=%d\n" $(printf "%s" "$T" | grep -c "^ok .*render count follows scene and frame changes") $(printf "%s" "$T" | grep -c "^not ok")
  EXPECT: coalesce ok=1 filefail=0
  EVIDENCE: coalesce ok=1 filefail=0

- [x] G2: DONE-WHEN 1b — click to focus target math (clamped by default, unclamped on request, pure and view)
  CHECK: cd world_lab && T=$(node --test test/minimap.test.mjs 2>&1) && printf "focus ok=%d viewfocus ok=%d filefail=%d\n" $(printf "%s" "$T" | grep -c "^ok .*focusFromClick clamps the target") $(printf "%s" "$T" | grep -c "^ok .*view focusAt answers the clamped target") $(printf "%s" "$T" | grep -c "^not ok")
  EXPECT: focus ok=1 viewfocus ok=1 filefail=0
  EVIDENCE: focus ok=1 viewfocus ok=1 filefail=0

- [x] G3: DONE-WHEN 1c — at rest the minimap draws nothing (bound rest loop, 60 s idle = 0, one render per change)
  CHECK: cd world_lab && T=$(node --test test/minimap.test.mjs 2>&1) && printf "rest ok=%d filefail=%d\n" $(printf "%s" "$T" | grep -c "^ok .*bound to a rest loop draws zero frames") $(printf "%s" "$T" | grep -c "^not ok")
  EXPECT: rest ok=1 filefail=0
  EVIDENCE: rest ok=1 filefail=0

- [x] G4: DONE-WHEN 2a — same scene, no second copy (identical scene object rendered, zero children added, camera is its own ortho)
  CHECK: cd world_lab && T=$(node --test test/minimap.test.mjs 2>&1) && printf "same ok=%d filefail=%d\n" $(printf "%s" "$T" | grep -c "^ok .*renders the same scene object") $(printf "%s" "$T" | grep -c "^not ok")
  EXPECT: same ok=1 filefail=0
  EVIDENCE: same ok=1 filefail=0

- [x] G4b: DONE-WHEN 2b — the ortho camera and the pure projection agree pixel for pixel (real three projections)
  CHECK: cd world_lab && T=$(node --test test/minimap.test.mjs 2>&1) && printf "align ok=%d filefail=%d\n" $(printf "%s" "$T" | grep -c "^ok .*camera projections match the pure projection") $(printf "%s" "$T" | grep -c "^not ok")
  EXPECT: align ok=1 filefail=0
  EVIDENCE: align ok=1 filefail=0

- [x] G5: DONE-WHEN 2c — camera frame drawn as a rectangle (line geometry follows the frame, hides without one, autoClear restored)
  CHECK: cd world_lab && T=$(node --test test/minimap.test.mjs 2>&1) && printf "frame ok=%d filefail=%d\n" $(printf "%s" "$T" | grep -c "^ok .*frame line geometry follows") $(printf "%s" "$T" | grep -c "^not ok")
  EXPECT: frame ok=1 filefail=0
  EVIDENCE: frame ok=1 filefail=0

- [x] G6: the full minimap test file passes (every rule of the brief has its test)
  CHECK: cd world_lab && node --test test/minimap.test.mjs 2>&1 | grep -E "^# (pass|fail)"
  EXPECT: # fail 0
  EVIDENCE: # pass 33 | # fail 0

- [x] G7: DONE-WHEN 3 — bench prints one JSON line with minimap frames at rest = 0 (scripted 60 s scenario)
  CHECK: cd world_lab && node pieces/minimap/bench.mjs
  EXPECT: {"piece":"minimap"
  EVIDENCE: {"piece":"minimap","idle_frames":0,"frames_rendered":3,"renders":3,"renderer_passes":5,"simulated_ms":60000,"scene_changes":2,"frame_changes":2,"units":77,"projection_ms_per_1000_points":0.172,"focus":{"x":707.614,"z":428.874}} (timing field varies run to run; counts exact)

- [x] G8: DONE-WHEN 4a — the whole world_lab suite passes (all test/*.test.mjs green, ours and all others)
  CHECK: cd world_lab && node --test "test/*.test.mjs" 2>&1 | grep -E "^# (pass|fail)"
  EXPECT: # fail 0
  EVIDENCE: # pass 398 | # fail 0

- [x] G9: DONE-WHEN 4b — python3 -m pytest -q passes with zero failures
  CHECK: OUT=$(python3 -m pytest -q 2>&1); printf "pytest_exit=%d %s\n" $? "$(printf %s "$OUT" | tail -1)"
  EXPECT: pytest_exit=0
  EVIDENCE: pytest_exit=0 6150 passed, 4 skipped, 868 xfailed in 102.43s (0:01:42)

- [x] G10: no edit outside FILES (world_lab/pieces/minimap/ and world_lab/test/minimap.test.mjs)
  CHECK: git diff --name-only origin/main...HEAD | grep -vE "^world_lab/pieces/minimap/|^world_lab/test/minimap.test.mjs$" | sort | tr '\n' ' '
  EXPECT:
  EVIDENCE: (no output)

- [x] G11: STUDY note (FIRST-GO) ships inside the piece README with all five parts (ASKS, BEST, DATA, PLAN, DONE-10/10)
  CHECK: grep -cE "ASKS:|BEST:|DATA:|PLAN:|DONE-10/10" world_lab/pieces/minimap/README.md
  EXPECT: 5
  EVIDENCE: 5

- [x] G12: README carries the sibling-piece sections (API, Bench measured, Tests, CONTRACT ASK)
  CHECK: grep -cE "^## (API|Bench|Tests|CONTRACT ASK)" world_lab/pieces/minimap/README.md
  EXPECT: 4
  EVIDENCE: 4

- [x] G13: work is committed on the row branch
  CHECK: git log --oneline origin/main..HEAD
  EXPECT: t_26121603163215a5c9
  EVIDENCE: b0edc1f t_26121603163215a5c9: minimap second ortho view rendered on change, click-to-focus; a56f996 gates evidence; the round-1 FIX-answer commit lands as the follow-up

- [x] G14: FIX answer — burst_lander round 1 files-outside-FILES ground answered on the piece (scope note, root cause files_disjoint.py:284-286, DECIDED, literal six-path FILES block; pinned by test)
  CHECK: cd world_lab && T=$(node --test test/minimap.test.mjs 2>&1) && printf "fixanswer ok=%d filefail=%d\n" $(printf "%s" "$T" | grep -c "^ok .*README answers the burst_lander round 1 FIX") $(printf "%s" "$T" | grep -c "^not ok")
  EXPECT: fixanswer ok=1 filefail=0
  EVIDENCE: fixanswer ok=1 filefail=0; files_of recomputed live this run: CHANGE-ONLY-shaped brief -> [], plain ## FILES block -> exact paths
