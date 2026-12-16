# Gates: W-world-g02 (t_26121603160170d43d) — SCENE: layout+units+fires+quests in one render-on-change loop

Row: t_26121603160170d43d · Piece: world_lab/pieces/scene · Tests: world_lab/test/scene.test.mjs
Scope: terrain-free composition of the layout, units, fires and quests pieces into one
THREE.Scene with one render-on-change loop (the rest piece's controller): one `invalidate()`
schedules a single frame, a contract delta marks only the parts it can touch dirty, at rest
nothing is scheduled or drawn, and `dispose()` frees every owned geometry/material/mesh.

Each name-pinning CHECK greps the node TAP lines of that one test together with the file's
failure total, so a gate cannot pass because the named test never ran.

- [x] G1: DONE-WHEN 1 — no frame without a change (60 s at rest renders 0, nothing scheduled)
  CHECK: cd world_lab && T=$(node --test test/scene.test.mjs 2>&1) && printf "rest ok=%d filefail=%d\n" $(printf "%s" "$T" | grep -c "^ok .*60 s with no change renders 0 frames") $(printf "%s" "$T" | grep -c "^not ok")
  EXPECT: rest ok=1 filefail=0
  EVIDENCE: rest ok=1 filefail=0

- [x] G2: DONE-WHEN 2 — a delta to one unit redraws once and rewrites no quest part
  CHECK: cd world_lab && T=$(node --test test/scene.test.mjs 2>&1) && printf "unit ok=%d filefail=%d\n" $(printf "%s" "$T" | grep -c "^ok .*a delta to one unit redraws once") $(printf "%s" "$T" | grep -c "^not ok")
  EXPECT: unit ok=1 filefail=0
  EVIDENCE: unit ok=1 filefail=0

- [x] G3: DONE-WHEN 3 — dispose() frees every geometry/material exactly once (counted before/after)
  CHECK: cd world_lab && T=$(node --test test/scene.test.mjs 2>&1) && printf "dispose ok=%d filefail=%d\n" $(printf "%s" "$T" | grep -c "^ok .*dispose frees every geometry") $(printf "%s" "$T" | grep -c "^not ok")
  EXPECT: dispose ok=1 filefail=0
  EVIDENCE: dispose ok=1 filefail=0

- [x] G4: the whole scene test file passes (every rule of the brief has its test)
  CHECK: cd world_lab && node --test test/scene.test.mjs 2>&1 | grep -E "^# (pass|fail)"
  EXPECT: # fail 0
  EVIDENCE: # pass 24 | # fail 0

- [x] G5: bench prints one JSON line {"piece":"scene",...} — 0 frames in 60 s at rest, frames <= deltas for 100 deltas, cost per frame present
  CHECK: cd world_lab && node pieces/scene/bench.mjs | python3 -c "import sys,json; d=json.load(sys.stdin); assert d['piece']=='scene' and d['frames_rest_60s']==0 and d['frames_for_deltas']<=d['deltas'] and d['cost_per_frame_ms']>0; print('bench ok', d['frames_rest_60s'], d['frames_for_deltas'])"
  EXPECT: bench ok 0 100
  EVIDENCE: bench ok 0 100

- [x] G6: the whole world_lab suite passes (all test/*.test.mjs green)
  CHECK: cd world_lab && node --test "test/*.test.mjs" 2>&1 | grep -E "^# (pass|fail)"
  EXPECT: # fail 0
  EVIDENCE: # pass 389 | # fail 0

- [x] G7: python3 -m pytest -q passes with zero failures
  CHECK: OUT=$(python3 -m pytest -q 2>&1); printf "pytest_exit=%d %s\n" $? "$(printf %s "$OUT" | tail -1)"
  EXPECT: pytest_exit=0
  EVIDENCE: pytest_exit=0 6150 passed, 4 skipped, 868 xfailed (checker run 2026-12-16; this row touches no Python)

- [x] G8: no edit outside FILES (world_lab/pieces/scene/ and world_lab/test/scene.test.mjs)
  CHECK: git show --name-only --format= HEAD | grep -vE "^world_lab/pieces/scene/|^world_lab/test/scene\.test\.mjs$" | sort | tr '\n' ' '
  EXPECT: 
  EVIDENCE: (no output)

- [x] G9: STUDY note (FIRST-GO) ships inside the piece README with all five parts (ASKS, BEST, DATA, PLAN, DONE-10/10)
  CHECK: grep -cE "ASKS:|BEST:|DATA:|PLAN:|DONE-10/10" world_lab/pieces/scene/README.md
  EXPECT: 5
  EVIDENCE: 5

- [x] G10: README carries the sibling-piece sections (API, Bench measured, Tests, CONTRACT ASK)
  CHECK: grep -cE "^## (API|Bench|Tests|CONTRACT ASK)" world_lab/pieces/scene/README.md
  EXPECT: 4
  EVIDENCE: 4

- [x] G11: work is committed on the row branch
  CHECK: git log --oneline -1
  EXPECT: t_26121603160170d43d
  EVIDENCE: t_26121603160170d43d: SCENE compose layout+units+fires+quests in one render-on-change loop
