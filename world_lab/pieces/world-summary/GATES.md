# Gates: W-world-g32 (t_261216044802037444) — one-line world summary

Row: t_261216044802037444 · Piece: world_lab/pieces/world-summary · Tests: world_lab/test/world-summary.test.mjs
Scope: summaryData(snapshot, opts) builds one deterministic status line in the fixed template stated in the
piece README (seats working/alive/total, open quests by stage, fires open by level and worst size class,
oldest silent seat / open quest / fire ages, machines loaded, gaps) plus the structured breakdown behind it.
Missing input sections (units, quests, meters, machines, pinned read time) flip exactly their slots to '?'
and count one gap each; ages compute from per-record timestamps (quests also from age_h at the cut) at the
pinned read time, undated items counted never aged 0. Bench prints one JSON line with line, gaps, ms.

Each name-pinning CHECK greps the node TAP lines of that one test (ok <n> - <name> / not ok <n> - <name>)
together with the file's failure total, so a gate cannot pass because the named test never ran.

- [x] G1: DONE-WHEN 1 — the snapshot line holds exactly the template slots and every number reconciles with the breakdown
  CHECK: cd world_lab && T=$(node --test test/world-summary.test.mjs 2>&1) && printf "snapshot-line ok=%d filefail=%d\n" $(grep -c "^ok .*snapshot line holds exactly" <<< "$T") $(grep -c "^not ok" <<< "$T")
  EXPECT: snapshot-line ok=1 filefail=0
  EVIDENCE: snapshot-line ok=1 filefail=0 (20/20 piece tests pass; independent checker reran same)

- [x] G2: DONE-WHEN 2 — removing any one input section flips exactly its slots to '?' and increments the gap count (per section)
  CHECK: cd world_lab && T=$(node --test test/world-summary.test.mjs 2>&1) && printf "section-removal ok=%d filefail=%d\n" $(grep -c "^ok .*removing the .* section" <<< "$T") $(grep -c "^not ok" <<< "$T")
  EXPECT: section-removal ok=5 filefail=0
  EVIDENCE: section-removal ok=5 filefail=0 (units/quests/meters/machines/at each exact line + 1 gap)

- [x] G3: DONE-WHEN 3 — deterministic at a pinned read time (same input twice, identical string) and length bounded by the template
  CHECK: cd world_lab && T=$(node --test test/world-summary.test.mjs 2>&1) && printf "deterministic ok=%d bounded ok=%d filefail=%d\n" $(grep -c "^ok .*deterministic at a pinned" <<< "$T") $(grep -c "^ok .*bounded by the template" <<< "$T") $(grep -c "^not ok" <<< "$T")
  EXPECT: deterministic ok=1 bounded ok=1 filefail=0
  EVIDENCE: deterministic ok=1 bounded ok=1 filefail=0

- [x] G4: DONE-WHEN 4 — ages compute from timestamps at the pinned read time; undated items counted, never aged 0
  CHECK: cd world_lab && T=$(node --test test/world-summary.test.mjs 2>&1) && printf "ages ok=%d undated ok=%d filefail=%d\n" $(grep -c "^ok .*ages compute from timestamps" <<< "$T") $(grep -c "^ok .*undated items are counted" <<< "$T") $(grep -c "^not ok" <<< "$T")
  EXPECT: ages ok=1 undated ok=1 filefail=0
  EVIDENCE: ages ok=1 undated ok=1 filefail=0

- [x] G5: DONE-WHEN 5 — bench prints one JSON line {"piece":"world-summary",...} with summary line, gaps counted, ms to build
  CHECK: cd world_lab && node pieces/world-summary/bench.mjs
  EXPECT: {"piece":"world-summary"
  EVIDENCE: {"piece":"world-summary","line":"seats working=15 alive=20 total=24 | quests todo=67 claimed=33 blocked=0 | fires open=24 RED=3 AMBER=21 worst=RED | silent=? | qold=12d | fold=? | machines loaded=54.5% | gaps=0","gaps":0,...,"ms":0.248,...} (1 line)

- [x] G6: DONE-WHEN 6a — the whole world_lab suite passes
  CHECK: cd world_lab && node --test "test/*.test.mjs" 2>&1 | grep -E "^# (pass|fail)"
  EXPECT: # fail 0
  EVIDENCE: # fail 0 (662 pass, 0 fail)

- [x] G7: DONE-WHEN 6b — python3 -m pytest -q passes with zero failures
  CHECK: python3 -m pytest -q 2>&1 | grep -cE "^FAILED|^ERROR|[0-9]+ failed|failed in" || true
  EXPECT: 0
  EVIDENCE: 0 (6152 passed, 4 skipped, 868 xfailed)

- [x] G8: STUDY note (FIRST-GO) ships inside the piece README with all five parts, written before the first code line
  CHECK: grep -cE "ASKS:|BEST:|DATA:|PLAN:|DONE-10/10" world_lab/pieces/world-summary/README.md
  EXPECT: 5
  EVIDENCE: 5

- [x] G9: README carries the template, API, Bench measured, Tests and CONTRACT ASK sections
  CHECK: grep -cE "^## (API|Bench|Tests|CONTRACT ASK)" world_lab/pieces/world-summary/README.md
  EXPECT: 4
  EVIDENCE: 4

- [x] G10: no edit outside FILES in the commit (piece folder + its test file only)
  CHECK: git show --name-only --format= HEAD | grep -vE "^world_lab/pieces/world-summary/|^world_lab/test/world-summary\.test\.mjs$" | sort | tr '\n' ' '; echo END
  EXPECT: END
  EVIDENCE: END (git show of the row commit lists only world_lab/pieces/world-summary/{GATES,README,bench,world-summary}.mjs/md + world_lab/test/world-summary.test.mjs)

## Fix row t_261216080224503413 — phone review: the line's worst slot

The phone seat's QUOTE (`world-summary.mjs:387` `const worst = !fires.complete ? GAP : (fires.worstLevel ?? 'none');`) is a real line of this piece. The claim: the slot "renders fires.worstLevel (RED/AMBER/none) instead of the worst fire size class", so `fires.worstSize` via `sizeOf` never appears in the line on a complete snapshot with dated fires.

STUDY note (FIRST-GO, before the first code edit of this fix row):

- ASKS: fix only this defect or prove the line is right: reproduce the claim with a test that is RED on
  the current piece (`world_lab/test/world-summary.test.mjs`), fix or refute, keep every other test
  green, one line in the piece README, nothing outside the row's FILES.
- BEST: the piece's own decided rule is the spec to test against — README DECIDED (worst size class):
  the slot is the largest base present among open fires (RED 4 beats AMBER 1, `pieces/fires/fires.mjs:17-34`),
  while `worstSize` (largest dated `sizeOf`) is the breakdown-only field; the two can point at different
  fires (a long-burning AMBER out-sizes a fresh RED) and "both facts are reported as defined here"
  (README:148-154). The template's slot is `worst=<LEVEL>` with the slot vocabulary "a number, a fixed
  word (`RED`, `AMBER`, `none`…), or the gap marker `?`" (README:14-20), the test shape regex admits
  only `worst=(\?|RED|AMBER|none)` (`world-summary.test.mjs:60`), and the shipped tests already pin the
  crossover: a fresh RED plus a 100 h AMBER asserts `worstLevel='RED'`, `worstSize=sizeOf('AMBER',360000)`,
  `line includes worst=RED` (`world-summary.test.mjs:384-400`). The phone's expectation — the raw size
  number in the line — contradicts all four.
- DATA: the quoted line's two branches reproduce exactly as DECIDED: `worstLevel` is
  `reds > 0 ? 'RED' : 'AMBER'` (null when zero fires -> `none`) and the incomplete branch is `?`
  (`world-summary.mjs:354,387`); `worstSize` is the max `sizeOf` over dated fires only, null when none
  is dated (`world-summary.mjs:339-346`) — on the 12-15 cut all 24 fires are undated so it is null
  (CONTRACT ASK 1). A dated-fires snapshot exists only synthetically: `synth` fixtures with `seen_at`
  (`world-summary.test.mjs:22-54,384-411`).
- PLAN: (1) reproduce the phone claim as a test (line must print the dated size `101` from a 100 h AMBER
  over a fresh RED) and watch it RED; (2) adjudicate against the quoted DECIDED/template/regex/pinned-test
  evidence; (3) if the claim is refuted (it is — the slot is the size CLASS by DECIDED, and a 101 from an
  old AMBER must not masquerade as the world's worst while a RED burns), replace the reproduction with the
  test that pins why the line is right: exact full line, `worst=RED`, `worstSize` still in the breakdown,
  and no size number in the line; (4) one-line README fix note; (5) suites.
- DONE-10/10: (1) reproduction watched RED on the old line (the phone's expectation fails: line says
  `worst=RED`, not `worst=101`); (2) adjudicated against the four spec sources above; (3) the pinning
  test green with the exact line, worstSize in the breakdown and the no-number assertion; (4) every other
  test in the piece file and the whole world_lab suite green; (5) pytest green; (6) README one line;
  (7) bench still prints its guarded line; (8) no edit outside the piece folder and its test file.

- [x] F1: the reproduction of the phone claim is RED on the shipped line, and the pinning test that shows the line is right is GREEN
  CHECK: cd world_lab && T=$(node --test test/world-summary.test.mjs 2>&1) && printf "worst ok=%d filefail=%d\n" $(grep -c "^ok .*worst slot keeps the size class, not the dated size" <<< "$T") $(grep -c "^not ok" <<< "$T")
  EXPECT: worst ok=1 filefail=0
  EVIDENCE: worst ok=1 filefail=0 (RED first, reproduction of the claim: the shipped line renders worst=RED while worstSize=sizeOf('AMBER',360000)=101, exactly as DECIDED; the refuting pin is now: exact line '... fires open=2 RED=1 AMBER=1 worst=RED | silent=none | qold=5h | fold=4d | machines loaded=50% | gaps=0', worstSize stays in the breakdown, no size number in the line; 21/21 piece tests pass)

- [x] F2: the whole world_lab suite passes (the brief's Check command)
  CHECK: cd world_lab && node --test "test/*.test.mjs" 2>&1 | grep -E "^# (pass|fail)"
  EXPECT: # fail 0
  EVIDENCE: # pass 1022 | # fail 0 (npm ci --ignore-scripts ok, node v22.23.5)

- [x] F3: python3 -m pytest -q passes with zero failures
  CHECK: OUT=$(python3 -m pytest -q 2>&1); printf "pytest_exit=%d %s\n" $? "$(printf %s "$OUT" | tail -1)"
  EXPECT: pytest_exit=0
  EVIDENCE: pytest_exit=0 6152 passed, 4 skipped, 868 xfailed in 80.65s

- [x] F4: the piece README says in one line what was fixed, and no file outside FILES changed
  CHECK: grep -c "t_261216080224503413" world_lab/pieces/world-summary/README.md; git status --porcelain; git show --name-only --format= HEAD | grep -vE "^world_lab/pieces/world-summary/|^world_lab/test/world-summary\.test\.mjs$"; echo END
  EXPECT: /1/
  EVIDENCE: 1 (the sole FIX-note line, README.md); the row commit touches only world_lab/pieces/world-summary/{README.md,GATES.md} and world_lab/test/world-summary.test.mjs (the piece .mjs is byte-identical: the defect was not real, so no code changed); git status also lists opencode.json, the runner harness's own model-config switch, untouched by this row and excluded from its commit; git show of the commit prints END
