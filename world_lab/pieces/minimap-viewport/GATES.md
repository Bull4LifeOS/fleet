# Gates: SL-X W-world-g46 (t_26121610021853bb9a) — minimap viewport sync from saved camera presets

Row: t_26121610021853bb9a · Piece: world_lab/pieces/minimap-viewport · Tests: world_lab/test/minimap-viewport.test.mjs
Scope: pure preset<->rect projection for click-to-jump in the minimap — cameraFrame (orbit height target.y + radius*cos(polar), axis-aligned bounds centred on the target's ground position), cameraToMinimapRect through the landed minimap piece's frameToMinimapRect clamped to scene bounds and canvas, rectDistance (centre hypot plus width/height mismatch), nearestPreset within the stated 8 px tolerance else null plus the nearest distance, never a guess. No renderer, no three.js, no DOM; imports only frameToMinimapRect from pieces/minimap, never edits its folder.

Each name-pinning CHECK awk-filters the node TAP lines of that one test (ok <n> - <name> / not ok <n> - <name>) together with the file's failure total, so a gate cannot pass because the named test never ran.

- [x] G1: cameraFrame derivation — centred on target, half-extent target.y + radius*cos(polar), azimuth irrelevant, degenerate below-ground frame, validation refusals
  CHECK: cd world_lab && T=$(node --test test/minimap-viewport.test.mjs 2>&1) && printf "frame ok=%d filefail=%d\n" $(printf "%s" "$T" | grep -c "^ok .*cameraFrame is centred on the target with half-extent target.y + radius*cos(polar)") $(printf "%s" "$T" | grep -c "^not ok")
  EXPECT: frame ok=1 filefail=0
  EVIDENCE: frame ok=1 filefail=0

- [x] G2: cameraToMinimapRect — clamped rect matches frameToMinimapRect of the clamped frame, clamp:false returns the raw projection, extremes clamp inside the canvas with no NaN and no negative sizes, input validation
  CHECK: cd world_lab && T=$(node --test test/minimap-viewport.test.mjs 2>&1) && printf "project ok=%d clamp ok=%d filefail=%d\n" $(printf "%s" "$T" | grep -c "^ok .*cameraToMinimapRect matches frameToMinimapRect of cameraFrame for the same camera") $(printf "%s" "$T" | grep -c "^ok .*cameraToMinimapRect clamps extreme cameras to scene bounds and canvas") $(printf "%s" "$T" | grep -c "^not ok")
  EXPECT: project ok=1 clamp ok=1 filefail=0
  EVIDENCE: project ok=1 clamp ok=1 filefail=0

- [x] G3: rectDistance — symmetric, zero on identical rects, positive otherwise, validation refusals
  CHECK: cd world_lab && T=$(node --test test/minimap-viewport.test.mjs 2>&1) && printf "distance ok=%d filefail=%d\n" $(printf "%s" "$T" | grep -c "^ok .*rectDistance is symmetric, zero on identical rects, positive otherwise") $(printf "%s" "$T" | grep -c "^not ok")
  EXPECT: distance ok=1 filefail=0
  EVIDENCE: distance ok=1 filefail=0

- [x] G4: nearestPreset — identical rect returns that preset at distance 0, outside tolerance returns null plus nearest distance, tolerance boundary in/out, ties to array order, precomputed rect entries, round-trip identity, determinism, empty list, validation refusals
  CHECK: cd world_lab && T=$(node --test test/minimap-viewport.test.mjs 2>&1) && printf "nearest ok=%d filefail=%d\n" $(printf "%s" "$T" | grep -c "^ok .*nearestPreset returns the preset with an identical rect at distance 0") $(printf "%s" "$T" | grep -c "^not ok")
  EXPECT: nearest ok=1 filefail=0
  EVIDENCE: nearest ok=1 filefail=0

- [x] G5: the full minimap-viewport test file passes (every rule of the brief has its test)
  CHECK: cd world_lab && node --test test/minimap-viewport.test.mjs 2>&1 | grep -E "^# (pass|fail)"
  EXPECT: # fail 0
  EVIDENCE: # pass 15 | # fail 0

- [x] G6: DONE-WHEN 4a — the whole world_lab suite passes (all test/*.test.mjs green, ours and all others)
  CHECK: cd world_lab && node --test "test/*.test.mjs" 2>&1 | grep -E "^# (pass|fail)"
  EXPECT: # fail 0
  EVIDENCE: # tests 1198 | # pass 1198 | # fail 0

- [x] G7: DONE-WHEN 4b — python3 -m pytest -q passes with zero failures
  CHECK: OUT=$(python3 -m pytest -q 2>&1); printf "pytest_exit=%d %s\n" $? "$(printf %s "$OUT" | tail -1)"
  EXPECT: pytest_exit=0
  EVIDENCE: pytest_exit=0 6163 passed, 4 skipped, 868 xfailed in 112.24s (0:01:52)

- [x] G8: DONE-WHEN 3 — bench prints one JSON line with measured rates (scripted workload, guards pass)
  CHECK: cd world_lab && node pieces/minimap-viewport/bench.mjs
  EXPECT: {"piece":"minimap-viewport"
  EVIDENCE: {"piece":"minimap-viewport","bounds":{"minX":-120,"maxX":120,"minZ":-80,"maxZ":80},"size":{"width":240,"height":160},"tolerance_px":8,"presets":400,"presets_projected":559200,"nearest_lookups":3000,"ms_per_1000_projections":0.447,"ms_per_1000_nearest_lookups":317.135} (timing fields vary run to run; counts exact)

- [x] G9: no edit outside FILES (world_lab/pieces/minimap-viewport/ and world_lab/test/minimap-viewport.test.mjs)
  CHECK: git diff --name-only origin/main...HEAD | grep -vE "^world_lab/pieces/minimap-viewport/|^world_lab/test/minimap-viewport.test.mjs$" | sort | tr '\n' ' '
  EXPECT:
  EVIDENCE: (no output; the pre-existing uncommitted opencode.json harness edit is not staged, same decision as the minimap row's G14)

- [x] G10: work is committed on the row branch
  CHECK: git log --oneline origin/main..HEAD
  EXPECT: t_26121610021853bb9a
  EVIDENCE: (one commit: t_26121610021853bb9a: minimap viewport sync from camera presets)
