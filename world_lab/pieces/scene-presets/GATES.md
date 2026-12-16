# Gates: W-world-g30 SCENE-PRESETS (t_261216044753dbe118) — saved scene presets, camera and layers as data

Row: t_261216044753dbe118 · Piece: world_lab/pieces/scene-presets · Tests: world_lab/test/scene-presets.test.mjs
Scope: scene-presets.mjs pure data (save/apply/list/delete over an in-memory store, serialisable
preset form, strict refuse-never-clamp validation naming the field, apply landing exactly through
the camera piece), bench.mjs printing one JSON line, this README, GATES.md. Nothing outside
world_lab/pieces/scene-presets/ and world_lab/test/scene-presets.test.mjs is touched.

Each name-pinning CHECK grep-filters the node TAP lines of that one test together with the file's
failure total, so a gate cannot pass because the named test never ran.

- [x] G1: save->apply round-trips exactly (camera + layers + labels + scrub identical)
  CHECK: cd world_lab && T=$(mktemp) && node --test test/scene-presets.test.mjs >"$T" 2>&1; printf "roundtrip ok=%d filefail=%d\n" $(grep -c "^ok .*save/apply round-trips exactly" "$T") $(grep -c "^not ok" "$T"); rm -f "$T"
  EXPECT: roundtrip ok=1 filefail=0
  EVIDENCE: roundtrip ok=1 filefail=0

- [x] G2: serialise/deserialise round-trips exactly, including the store envelope
  CHECK: cd world_lab && T=$(mktemp) && node --test test/scene-presets.test.mjs >"$T" 2>&1; printf "serial ok=%d filefail=%d\n" $(grep -c "^ok .*serialise/deserialise round-trips exactly" "$T") $(grep -c "^not ok" "$T"); rm -f "$T"
  EXPECT: serial ok=1 filefail=0
  EVIDENCE: serial ok=1 filefail=0

- [x] G3: every invalid-field plant refused with the field named, nothing partially applies
  CHECK: cd world_lab && T=$(mktemp) && node --test test/scene-presets.test.mjs >"$T" 2>&1; printf "plants ok=%d filefail=%d\n" $(grep -c "^ok .*invalid-field plants are refused" "$T") $(grep -c "^not ok" "$T"); rm -f "$T"
  EXPECT: plants ok=1 filefail=0
  EVIDENCE: plants ok=1 filefail=0

- [x] G4: applying from a different camera state lands exactly via the camera piece (no drift, no NaN)
  CHECK: cd world_lab && T=$(mktemp) && node --test test/scene-presets.test.mjs >"$T" 2>&1; printf "land ok=%d filefail=%d\n" $(grep -c "^ok .*lands exactly" "$T") $(grep -c "^not ok" "$T"); rm -f "$T"
  EXPECT: land ok=1 filefail=0
  EVIDENCE: land ok=1 filefail=0

- [x] G5: delete removes exactly that preset, listing sorted, duplicate save atomic-overwrite
  CHECK: cd world_lab && T=$(mktemp) && node --test test/scene-presets.test.mjs >"$T" 2>&1; printf "store ok=%d filefail=%d\n" $(grep -c "^ok .*delete removes exactly" "$T") $(grep -c "^not ok" "$T"); rm -f "$T"
  EXPECT: store ok=1 filefail=0
  EVIDENCE: store ok=1 filefail=0

- [x] G6: bench prints one JSON line {"piece":"scene-presets",...} with stored count, ms/cycle, plants refused
  CHECK: cd world_lab && node pieces/scene-presets/bench.mjs | python3 -c "import json,sys; d=json.load(sys.stdin); print(d['piece'], d['presets_stored'], d['invalid_plants_refused'], d['ms_per_save_apply_cycle'] > 0)"
  EXPECT: scene-presets 10 12 True
  EVIDENCE: scene-presets 10 12 True

- [x] G7: the full scene-presets test file passes (every rule of the brief has its test)
  CHECK: cd world_lab && node --test test/scene-presets.test.mjs 2>&1 | grep -E "^# (pass|fail)"
  EXPECT: # fail 0
  EVIDENCE: # pass 20 | # fail 0

- [x] G8: DONE-WHEN suite — the whole world_lab suite passes (npm ci done; all test/*.test.mjs green)
  CHECK: cd world_lab && node --test "test/*.test.mjs" 2>&1 | grep -E "^# (pass|fail)"
  EXPECT: # fail 0
  EVIDENCE: # pass 662 | # fail 0

- [x] G9: python3 -m pytest -q passes with zero failures
  CHECK: OUT=$(python3 -m pytest -q 2>&1); printf "pytest_exit=%d %s\n" $? "$(printf %s "$OUT" | tail -1)"
  EXPECT: pytest_exit=0
  EVIDENCE: pytest_exit=0 6152 passed, 4 skipped, 868 xfailed in 133.44s

- [x] G10: no edit outside FILES (world_lab/pieces/scene-presets/ and world_lab/test/scene-presets.test.mjs) in the commit
  CHECK: git show --name-only --format= HEAD | grep -vE "^world_lab/(pieces/scene-presets/|test/scene-presets\.test\.mjs)" | grep -c . || true
  EXPECT: 0
  EVIDENCE: 0

- [x] G11: STUDY note (FIRST-GO) ships inside the piece README with all five parts
  CHECK: grep -cE "ASKS:|BEST:|DATA:|PLAN:|DONE-10/10" world_lab/pieces/scene-presets/README.md
  EXPECT: 5
  EVIDENCE: 5

- [x] G12: README carries the sibling-piece sections (API, Bench measured, Tests, CONTRACT ASK)
  CHECK: grep -cE "^## (API|Bench|Tests|CONTRACT ASK)" world_lab/pieces/scene-presets/README.md
  EXPECT: 4
  EVIDENCE: 4

- [x] G13: work is committed on the row branch
  CHECK: git log --oneline -1
  EXPECT: t_261216044753dbe118
  EVIDENCE: t_261216044753dbe118: SL-X W-world-g30 scene-presets: pure-data camera/layer/label/scrub bookmarks with store, strict refuse-never-clamp apply, bench (HEAD subject)
