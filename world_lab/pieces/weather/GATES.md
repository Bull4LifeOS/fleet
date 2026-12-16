# Gates: W-world-g04 (t_2612160316080e2f6c) — WEATHER: machine load and heat overlay for R7

Row: t_2612160316080e2f6c · Piece: world_lab/pieces/weather · Tests: world_lab/test/weather.test.mjs
Scope: pure weather readings (cloud density = load mean of present cpu/gpu/ram-used, tint = heat band
from the one frozen THRESHOLDS table, source+age on every value, missing load = visible `no-reading`
never a zero) plus a three.js overlay (one puff InstancedMesh, one tint plane over the layout R7
rect, no-reading rings) that owns no loop and draws 0 frames at rest through pieces/rest. Bench
prints one JSON line with the overlay update cost and the idle proof.

Each name-pinning CHECK awk-filters the node TAP lines of that one test (ok <n> - <name> / not ok <n> - <name>)
together with the file's failure total, so a gate cannot pass because the named test never ran.

- [x] G1: thresholds live in one named table — load/heat/ram bands pinned at every boundary, table frozen
  CHECK: cd world_lab && T=$(node --test test/weather.test.mjs 2>&1) && printf "thresholds ok=%d filefail=%d\n" $(grep -c "^ok .*thresholds live in one named table" <<< "$T") $(grep -c "^not ok" <<< "$T")
  EXPECT: thresholds ok=1 filefail=0
  EVIDENCE: thresholds ok=1 filefail=0

- [x] G2: a missing load is a visible no-reading state (nulls + label), never a zero; a reported 0 stays calm; partial readings name their missing fields
  CHECK: cd world_lab && T=$(node --test test/weather.test.mjs 2>&1) && printf "missing ok=%d filefail=%d\n" $(grep -cE "^ok .*(a missing load is a visible no-reading|a partial reading uses the present)" <<< "$T") $(grep -c "^not ok" <<< "$T")
  EXPECT: missing ok=2 filefail=0
  EVIDENCE: missing ok=2 filefail=0

- [x] G3: source and age pass through every value and are never invented (missing-source + null age when unnamed); heat only from a finite numeric field
  CHECK: cd world_lab && T=$(node --test test/weather.test.mjs 2>&1) && printf "provenance ok=%d filefail=%d\n" $(grep -cE "^ok .*(source and age pass through|heat is read only from)" <<< "$T") $(grep -c "^not ok" <<< "$T")
  EXPECT: provenance ok=2 filefail=0
  EVIDENCE: provenance ok=2 filefail=0

- [x] G4: regionWeather aggregates R7 on the real snapshot (5 machines, 4 reporting, runners_5 no-reading, heat no-reading, load 54.52 busy) and takes the hottest machine's heat
  CHECK: cd world_lab && T=$(node --test test/weather.test.mjs 2>&1) && printf "region ok=%d filefail=%d\n" $(grep -cE "^ok .*regionWeather (aggregates|takes the hottest)" <<< "$T") $(grep -c "^not ok" <<< "$T")
  EXPECT: region ok=2 filefail=0
  EVIDENCE: region ok=2 filefail=0

- [x] G5: the three layer — density made visible in puffs, heat tint on puffs + tint plane, no-reading ghost + ring, rect/canvas placement, puffsPerMachine honoured
  CHECK: cd world_lab && T=$(node --test test/weather.test.mjs 2>&1) && printf "layer ok=%d filefail=%d\n" $(grep -cE "^ok .*(the three layer builds|heat tints puffs|canvas-centred placement|puffsPerMachine is honoured|a no-reading machine with heat)" <<< "$T") $(grep -c "^not ok" <<< "$T")
  EXPECT: layer ok=5 filefail=0
  EVIDENCE: layer ok=5 filefail=0

- [x] G6: update rewrites only changed instances (exact update ranges), append/remove/reorder stay stable and counted
  CHECK: cd world_lab && T=$(node --test test/weather.test.mjs 2>&1) && printf "update ok=%d filefail=%d\n" $(grep -cE "^ok .*(update (rewrites only|appends and removes)|a pure reorder still)" <<< "$T") $(grep -c "^not ok" <<< "$T")
  EXPECT: update ok=3 filefail=0
  EVIDENCE: update ok=3 filefail=0

- [x] G7: 0 frames at rest through pieces/rest (60 s idle after settle renders nothing; one change renders one frame)
  CHECK: cd world_lab && T=$(node --test test/weather.test.mjs 2>&1) && printf "rest ok=%d filefail=%d\n" $(grep -c "^ok .*0 frames at rest" <<< "$T") $(grep -c "^not ok" <<< "$T")
  EXPECT: rest ok=1 filefail=0
  EVIDENCE: rest ok=1 filefail=0

- [x] G8: bench prints one JSON line {"piece":"weather",...} with overlay update ms and idle proof (idle_frames 0)
  CHECK: cd world_lab && node pieces/weather/bench.mjs | grep -E '^\{"piece":"weather".*"idle_frames":0.*"simulated_ms":60000'
  EXPECT: "idle_frames":0
  EVIDENCE: {"piece":"weather","region":"R7","machines":5,"puffs_per_machine":6,"puff_instances":30,"updates":2000,"changed_per_update":4,"ms":0.0455,"construction_ms":6.61,"rest_frames":1,"idle_frames":0,"simulated_ms":60000,"snapshot":{"units":77,"jobs":239,"meters":76,"machines":5,"quests":100}}

- [x] G9a: the full weather test file passes (every rule of the brief has its test)
  CHECK: cd world_lab && node --test test/weather.test.mjs 2>&1 | grep -E "^# (pass|fail)"
  EXPECT: # fail 0
  EVIDENCE: # pass 23 | # fail 0

- [x] G9b: DONE-WHEN — the whole world_lab suite passes (all test/*.test.mjs green)
  CHECK: cd world_lab && node --test "test/*.test.mjs" 2>&1 | grep -E "^# (pass|fail)"
  EXPECT: # fail 0
  EVIDENCE: # pass 1134 | # fail 0

- [x] G9c: the row CHECK runs end to end (npm ci, node tests, bench)
  CHECK: cd world_lab && npm ci --ignore-scripts >/dev/null 2>&1 && node --test "test/*.test.mjs" >/dev/null 2>&1 && node pieces/weather/bench.mjs | grep -cE '^\{"piece":"weather".*"idle_frames":0'
  EXPECT: 1
  EVIDENCE: 1

- [x] G10: python3 -m pytest -q passes with zero failures
  CHECK: python3 -m pytest -q 2>&1 | tail -1
  EXPECT: 6150 passed
  EVIDENCE: 6150 passed, 4 skipped, 868 xfailed in 104.65s (2026-12-16, final state)

- [x] G11: no committed file outside the row's FILES (world_lab/pieces/weather/, world_lab/test/weather.test.mjs)
  CHECK: test -z "$(git show --name-only --format= HEAD | grep -vE '^world_lab/(pieces/weather/|test/weather\.test\.mjs$)')" && echo clean
  EXPECT: clean
  EVIDENCE: clean

- [x] G12: STUDY note (FIRST-GO) ships inside the piece README with all five parts (ASKS, BEST, DATA, PLAN, DONE-10/10)
  CHECK: grep -cE "ASKS:|BEST:|DATA:|PLAN:|DONE-10/10" world_lab/pieces/weather/README.md
  EXPECT: 5
  EVIDENCE: 5

- [x] G13: work is committed on the row branch
  CHECK: git log --oneline -1
  EXPECT: t_2612160316080e2f6c
  EVIDENCE: t_2612160316080e2f6c: SL-X W-world-g04 weather piece: load/heat overlay, thresholds, no-reading state, bench and tests

- [x] G14: the phone-review defect (row t_261216110522a54d58) is adjudicated false with a pinned test — `weatherSrc` is a declared module-scope string, the misspelled export name stays gone
  CHECK: cd world_lab && T=$(node --test test/weather.test.mjs 2>&1) && printf "review ok=%d filefail=%d\n" $(grep -cE "^ok .*quoted source-scan line is bound to a declared source string" <<< "$T") $(grep -c "^not ok" <<< "$T")
  EXPECT: review ok=1 filefail=0
  EVIDENCE: review ok=1 filefail=0

<!--
Demonstration note: every CHECK/EXPECT here ran red first (before weather.mjs existed the whole test
file failed to load with ERR_MODULE_NOT_FOUND), then green after the module. Three reviewer-found
defects were also watched red before their fixes: a pure reorder reported no change and scheduled no
frame, puffsPerMachine != 6 broke counts/placement, and a hot no-reading machine drew a heat-tinted
ghost instead of grey. G14 was watched red the same way: with the `weatherSrc` declaration removed
from test/weather.test.mjs the file fails with `weatherSrc is not defined` (the exact failure the
phone review predicted, reached only by deleting the declaration). EXPECTs are literal substrings
of each CHECK's output, per the gate format.
-->
