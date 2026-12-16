# Gates: W-world-firefx (t_2612160316053e2724) — fire effect, drawn only on change

Row: t_2612160316053e2724 · Piece: world_lab/pieces/firefx · Tests: world_lab/test/firefx.test.mjs
Scope: a cheap instanced flame+smoke effect per fire from the pieces/fires output: size by age class,
colour by kind, animation only inside a settle window after a fire appears or grows, then frozen
(0 frames). Pure logic in firefx.mjs (no DOM), the three.js layer takes THREE and caller positions.

Each name-pinning CHECK awk-filters the node TAP lines of that one test (ok <n> - <name> / not ok <n> - <name>)
together with the file's failure total, so a gate cannot pass because the named test never ran.

- [x] G1: DONE-WHEN settle — a new fire animates only inside its settle window, then 0 frames
  CHECK: cd world_lab && T=$(node --test test/firefx.test.mjs 2>&1) && printf "settle ok=%d filefail=%d\n" $(printf "%s" "$T" | grep -c "^ok .*settle window ends the frames") $(printf "%s" "$T" | grep -c "^not ok")
  EXPECT: settle ok=1 filefail=0
  EVIDENCE: settle ok=1 filefail=0

- [x] G2: DONE-WHEN no-rearm — identical resync and shrinking never re-arm; growth and age-class upgrade do
  CHECK: cd world_lab && T=$(node --test test/firefx.test.mjs 2>&1) && printf "rearm ok=%d filefail=%d\n" $(printf "%s" "$T" | grep -c "^ok .*growth of ten percent re-arms") $(printf "%s" "$T" | grep -c "^not ok")
  EXPECT: rearm ok=1 filefail=0
  EVIDENCE: rearm ok=1 filefail=0

- [x] G3: DONE-WHEN removal — a removed fire frees its instances; on return it is born new
  CHECK: cd world_lab && T=$(node --test test/firefx.test.mjs 2>&1) && printf "remove ok=%d filefail=%d\n" $(printf "%s" "$T" | grep -c "^ok .*removed fire frees its instance") $(printf "%s" "$T" | grep -c "^not ok")
  EXPECT: remove ok=1 filefail=0
  EVIDENCE: remove ok=1 filefail=0

- [x] G4: DONE-WHEN mapping — size by age class and colour by kind (source and id prefix agree)
  CHECK: cd world_lab && T=$(node --test test/firefx.test.mjs 2>&1) && printf "map ok=%d filefail=%d\n" $(printf "%s" "$T" | grep -c "^ok .*size by age class scales") $(printf "%s" "$T" | grep -c "^not ok")
  EXPECT: map ok=1 filefail=0
  EVIDENCE: map ok=1 filefail=0

- [x] G5: DONE-WHEN layer — one flame and one smoke instance per fire; step writes nothing after settle
  CHECK: cd world_lab && T=$(node --test test/firefx.test.mjs 2>&1) && printf "layer ok=%d filefail=%d\n" $(printf "%s" "$T" | grep -c "^ok .*step animates during settle then writes nothing") $(printf "%s" "$T" | grep -c "^not ok")
  EXPECT: layer ok=1 filefail=0
  EVIDENCE: layer ok=1 filefail=0

- [x] G6: the full firefx test file passes (every rule of the brief has its test)
  CHECK: cd world_lab && node --test test/firefx.test.mjs 2>&1 | grep -E "^# (pass|fail)"
  EXPECT: # fail 0
  EVIDENCE: # pass 27 | # fail 0

- [x] G7: DONE-WHEN bench — bench prints one JSON line with the 60 s steady and growing frame counts
  CHECK: cd world_lab && node pieces/firefx/bench.mjs
  EXPECT: {"piece":"firefx"
  EVIDENCE: {"piece":"firefx","settle_ms":8000,"frame_ms":50,"simulated_ms":60000,"steady_fires":10,"steady_frames":160,"steady_frames_after_settle":0,"steady_syncs":60,"growing_fires":1,"growing_frames":960,"growing_rearms":6,"snapshot_fires":24,"instances_peak":10,"ms":53.947}

- [x] G8: DONE-WHEN suite — the whole world_lab suite passes (all test/*.test.mjs green)
  CHECK: cd world_lab && node --test "test/*.test.mjs" 2>&1 | grep -E "^# (pass|fail)"
  EXPECT: # fail 0
  EVIDENCE: # pass 392 | # fail 0

- [x] G9: python3 -m pytest -q passes with zero failures
  CHECK: OUT=$(python3 -m pytest -q 2>&1); printf "pytest_exit=%d %s\n" $? "$(printf %s "$OUT" | tail -1)"
  EXPECT: pytest_exit=0
  EVIDENCE: pytest_exit=0 6150 passed, 4 skipped, 868 xfailed in 103.67s (0:01:43)

- [x] G10: no edit outside FILES (world_lab/pieces/firefx/ and world_lab/test/firefx.test.mjs)
  CHECK: git show --name-only --format= HEAD | grep -vE "^world_lab/pieces/firefx/|^world_lab/test/firefx\.test\.mjs$" | sort | tr '\n' ' '
  EXPECT:
  EVIDENCE: (no output)

- [x] G11: STUDY note (FIRST-GO) ships inside the piece README with all five parts
  CHECK: grep -cE "ASKS:|BEST:|DATA:|PLAN:|DONE-10/10" world_lab/pieces/firefx/README.md
  EXPECT: 5
  EVIDENCE: 5

- [x] G12: README carries the sibling-piece sections (API, Bench measured, Tests, CONTRACT ASK)
  CHECK: grep -cE "^## (API|Bench|Tests|CONTRACT ASK)" world_lab/pieces/firefx/README.md
  EXPECT: 4
  EVIDENCE: 4

- [x] G13: work is committed on the row branch
  CHECK: git log --oneline -1
  EXPECT: t_2612160316053e2724
  EVIDENCE: b257d5c t_2612160316053e2724: fire effect from pieces/fires output, drawn only on change
