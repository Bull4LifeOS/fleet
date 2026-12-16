# Gates: W-world-g07 CAMERA (t_261216031619001925) — steer grammar (keyboard, wheel, focus a region)

Row: t_261216031619001925 · Piece: world_lab/pieces/camera · Tests: world_lab/test/camera.test.mjs
Scope: camera.mjs pure math (pan, zoom limits, orbit limits, focus(region) with an eased path of N steps,
keyboard map WASD/arrows, +/-, 1-0 = regions, wheel zoom about the cursor point), render only during a move
through the rest loop, bench printing one JSON line with frames for one focus move. Nothing outside
world_lab/pieces/camera/ and world_lab/test/camera.test.mjs is touched.

Each name-pinning CHECK grep-filters the node TAP lines of that one test together with the file's failure
total, so a gate cannot pass because the named test never ran.

- [x] G1: limits hold on every op — zoom radius, orbit polar, azimuth wrap, target bounds clamp
  CHECK: cd world_lab && T=$(mktemp) && node --test test/camera.test.mjs >"$T" 2>&1; printf "limits ok=%d filefail=%d\n" $(grep -c "^ok .*defaults and clamps radius" "$T") $(grep -c "^not ok" "$T"); rm -f "$T"
  EXPECT: limits ok=1 filefail=0
  EVIDENCE: limits ok=1 filefail=0

- [x] G2: a focus path ends exactly on the region at step N and starts exactly at the current pose
  CHECK: cd world_lab && T=$(mktemp) && node --test test/camera.test.mjs >"$T" 2>&1; printf "focus ok=%d filefail=%d\n" $(grep -c "^ok .*focus path ends exactly on the region" "$T") $(grep -c "^not ok" "$T"); rm -f "$T"
  EXPECT: focus ok=1 filefail=0
  EVIDENCE: focus ok=1 filefail=0

- [x] G3: the key map covers WASD/arrows, +/- and digits 1-0 to regions R1-R10
  CHECK: cd world_lab && T=$(mktemp) && node --test test/camera.test.mjs >"$T" 2>&1; printf "keymap ok=%d filefail=%d\n" $(grep -c "^ok .*keyAction maps WASD" "$T") $(grep -c "^not ok" "$T"); rm -f "$T"
  EXPECT: keymap ok=1 filefail=0
  EVIDENCE: keymap ok=1 filefail=0

- [x] G4: wheel zoom about the cursor keeps the anchor screen point fixed, even at the zoom limit
  CHECK: cd world_lab && T=$(mktemp) && node --test test/camera.test.mjs >"$T" 2>&1; printf "anchor ok=%d filefail=%d\n" $(grep -c "^ok .*wheel zoom about the cursor keeps the anchor" "$T") $(grep -c "^not ok" "$T"); rm -f "$T"
  EXPECT: anchor ok=1 filefail=0
  EVIDENCE: anchor ok=1 filefail=0

- [x] G5: one focus move renders exactly its N rest frames, then 0 frames at rest
  CHECK: cd world_lab && T=$(mktemp) && node --test test/camera.test.mjs >"$T" 2>&1; printf "frames ok=%d filefail=%d\n" $(grep -c "^ok .*controller focus renders exactly N rest frames" "$T") $(grep -c "^not ok" "$T"); rm -f "$T"
  EXPECT: frames ok=1 filefail=0
  EVIDENCE: frames ok=1 filefail=0

- [x] G6: bench prints one JSON line {"piece":"camera",...} with frames for one focus move (24, then 0 at rest)
  CHECK: cd world_lab && node pieces/camera/bench.mjs | python3 -c "import json,sys; d=json.load(sys.stdin); print(d['piece'], d['frames_for_one_focus_move'], d['idle_frames_after_move'], d['regions'])"
  EXPECT: camera 24 0 10
  EVIDENCE: camera 24 0 10

- [x] G7: the full camera test file passes (every rule of the brief has its test)
  CHECK: cd world_lab && node --test test/camera.test.mjs 2>&1 | grep -E "^# (pass|fail)"
  EXPECT: # fail 0
  EVIDENCE: # pass 30 | # fail 0

- [x] G8: DONE-WHEN suite — the whole world_lab suite passes (npm ci done; all test/*.test.mjs green)
  CHECK: cd world_lab && node --test "test/*.test.mjs" 2>&1 | grep -E "^# (pass|fail)"
  EXPECT: # fail 0
  EVIDENCE: # pass 395 | # fail 0

- [x] G9: python3 -m pytest -q passes with zero failures
  CHECK: OUT=$(python3 -m pytest -q 2>&1); printf "pytest_exit=%d %s\n" $? "$(printf %s "$OUT" | tail -1)"
  EXPECT: pytest_exit=0
  EVIDENCE: pytest_exit=0 6150 passed, 4 skipped, 868 xfailed in 108.97s

- [x] G10: no edit outside FILES (world_lab/pieces/camera/ and world_lab/test/camera.test.mjs) in the commit
  CHECK: git show --name-only --format= HEAD | grep -vE "^world_lab/(pieces/camera/|test/camera\.test\.mjs)" | grep -c . || true
  EXPECT: 0
  EVIDENCE: 0

- [x] G11: STUDY note (FIRST-GO) ships inside the piece README with all five parts
  CHECK: grep -cE "ASKS:|BEST:|DATA:|PLAN:|DONE-10/10" world_lab/pieces/camera/README.md
  EXPECT: 5
  EVIDENCE: 5

- [x] G12: README carries the sibling-piece sections (API, Bench measured, Tests, CONTRACT ASK)
  CHECK: grep -cE "^## (API|Bench|Tests|CONTRACT ASK)" world_lab/pieces/camera/README.md
  EXPECT: 4
  EVIDENCE: 4

- [x] G13: work is committed on the row branch
  CHECK: git log --oneline -1
  EXPECT: t_261216031619001925
  EVIDENCE: t_261216031619001925: SL-X W-world-g07 camera steer grammar: pure orbit/pan/zoom/focus math, keyboard+wheel, rest-frame wiring (HEAD subject)
