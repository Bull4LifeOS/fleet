# Gates: W-world-g18 (t_261216044658eec10b) — region scoreboard over the snapshot

Row: t_261216044658eec10b · Piece: world_lab/pieces/region-scoreboard · Tests: world_lab/test/region-scoreboard.test.mjs
Scope: region-scoreboard.mjs — buildScoreboard(snapshot) -> {at, regions[10], totals, unmapped, noReader, sources, input}
pure per-region counts (units by alive, quests by stage, fires by level+size class, machines by state) with
sources named per kind; updateScoreboard(prev, next) reuses unchanged row objects; applyScoreboardDelta(prev,
before, delta) runs the reference applyDelta then updates only changed rows; sizeClassOf(level) + baseSizeOf(level);
renderText. bench.mjs prints one JSON line guarded by independent plain counts. No edit outside
pieces/region-scoreboard/ and test/region-scoreboard.test.mjs.

Each name-pinning CHECK grep-filters the node TAP lines of this one test file together with the
file's failure total, so a gate cannot pass because the named test never ran.

- [x] G1: DONE WHEN 1 — all 10 regions exactly once; every total reconciles exactly with input counts (real snapshot oracle + literals)
  CHECK: cd world_lab && T=$(node --test test/region-scoreboard.test.mjs 2>&1) && printf "recon ok=%d filefail=%d\n" $(printf '%s\n' "$T" | grep -cE "^ok .*(exactly once|reconciles exactly)" || true) $(printf '%s\n' "$T" | grep -c "^not ok" || true)
  EXPECT: recon ok=2 filefail=0
  EVIDENCE: recon ok=2 filefail=0

- [x] G2: DONE WHEN 2a — a region with zero of a kind shows 0 with its source named
  CHECK: cd world_lab && T=$(node --test test/region-scoreboard.test.mjs 2>&1) && printf "zero ok=%d filefail=%d\n" $(printf '%s\n' "$T" | grep -c "^ok .*zero of a kind shows 0" || true) $(printf '%s\n' "$T" | grep -c "^not ok" || true)
  EXPECT: zero ok=1 filefail=0
  EVIDENCE: zero ok=1 filefail=0

- [x] G3: DONE WHEN 2b — a missing input kind is no-reader (null, counted), never 0-measured; missing source flagged but measured (the bench test name also carries "no-reader", hence ok=4)
  CHECK: cd world_lab && T=$(node --test test/region-scoreboard.test.mjs 2>&1) && printf "noreader ok=%d filefail=%d\n" $(printf '%s\n' "$T" | grep -cE "^ok .*(no-reader|missing source is flagged)" || true) $(printf '%s\n' "$T" | grep -c "^not ok" || true)
  EXPECT: noreader ok=4 filefail=0
  EVIDENCE: noreader ok=4 filefail=0

- [x] G4: DONE WHEN 3 — applying a delta updates only affected region rows + totals; a no-change delta changes nothing (identity); refused delta leaves prev untouched
  CHECK: cd world_lab && T=$(node --test test/region-scoreboard.test.mjs 2>&1) && printf "delta ok=%d filefail=%d\n" $(printf '%s\n' "$T" | grep -cE "^ok .*(only the affected|exactly the two|no-change delta|refused delta|creates a fire)" || true) $(printf '%s\n' "$T" | grep -c "^not ok" || true)
  EXPECT: delta ok=5 filefail=0
  EVIDENCE: delta ok=5 filefail=0

- [x] G5: DONE WHEN 4 — pure function: same input twice same rows, input never mutated, order-independent
  CHECK: cd world_lab && T=$(node --test test/region-scoreboard.test.mjs 2>&1) && printf "pure ok=%d filefail=%d\n" $(printf '%s\n' "$T" | grep -c "^ok .*pure function" || true) $(printf '%s\n' "$T" | grep -c "^not ok" || true)
  EXPECT: pure ok=1 filefail=0
  EVIDENCE: pure ok=1 filefail=0

- [x] G6: DONE WHEN 5 — bench prints one JSON line {"piece": "region-scoreboard", ...} with regions, totals, no-reader count, ms
  CHECK: cd world_lab && node pieces/region-scoreboard/bench.mjs
  EXPECT: {"piece":"region-scoreboard"
  EVIDENCE: {"piece":"region-scoreboard","regions":10,"units":77,"quests":100,"fires":24,"machines":5,"units_by_alive":{"alive":73,"working":17,"waiting":56,"stopped":4,"unknown":0},"quests_by_stage":{"open":100,"todo":67,"claimed":33,"blocked":0,"done":0,"void":0,"unknown":0},"fires_by_level":{"RED":3,"AMBER":21,"unknown":0},"fires_by_size_class":{"large":3,"small":21,"unknown":0},"no_reader":0,"no_reader_cells":0,"no_reader_kinds":[],"unmapped":{"units":0,"quests":0,"machines":0,"fires":0,"meters":0},"at":"2026-12-15T19:34:26Z","reps":200,"ms":0.471,"snapshot":{"units":77,"jobs":239,"meters":76,"machines":5,"quests":100}}

- [x] G7: DONE WHEN 6a — the whole world_lab suite passes
  CHECK: cd world_lab && node --test "test/*.test.mjs" 2>&1 | grep -E "^# (pass|fail)"
  EXPECT: # fail 0
  EVIDENCE: # tests 665 | # pass 665 | # fail 0

- [x] G8: DONE WHEN 6b — python3 -m pytest -q passes with zero failures
  CHECK: python3 -m pytest -q 2>&1 | tail -1
  EXPECT: passed
  EVIDENCE: 6152 passed, 4 skipped, 868 xfailed in 216.89s (0:03:36)

- [x] G9: STUDY note ships inside the piece README with all five parts, written before the first code line
  CHECK: grep -cE "ASKS:|BEST:|DATA:|PLAN:|DONE-10/10" world_lab/pieces/region-scoreboard/README.md
  EXPECT: 5
  EVIDENCE: 5

- [x] G10: README carries API, Bench with measured numbers, Tests, CONTRACT ASK
  CHECK: grep -cE "^## (API|Bench|Tests|CONTRACT ASK)" world_lab/pieces/region-scoreboard/README.md
  EXPECT: 4
  EVIDENCE: 4

- [x] G11: no edit outside FILES (pieces/region-scoreboard/ and test/region-scoreboard.test.mjs) in the commit
  CHECK: git show --name-only --format= HEAD | grep -vE "^world_lab/(pieces/region-scoreboard/|test/region-scoreboard\.test\.mjs$)" | grep -v "^$" | wc -l
  EXPECT: 0
  EVIDENCE: 0

- [x] G12: bench JSON shape pinned by a test (piece/regions/totals/no_reader/ms keys, single line)
  CHECK: cd world_lab && T=$(node --test test/region-scoreboard.test.mjs 2>&1) && printf "bench ok=%d filefail=%d\n" $(printf '%s\n' "$T" | grep -c "^ok .*bench prints one JSON line" || true) $(printf '%s\n' "$T" | grep -c "^not ok" || true)
  EXPECT: bench ok=1 filefail=0
  EVIDENCE: bench ok=1 filefail=0

<!--
Gate discipline (unlazy): each name-pinning gate ran red before its fix existed (module missing;
then the delta-locality, __proto__ byState, renderText and meters-accounting tests), then green
after. EXPECT strings are literal substrings of CHECK output, re-measured 2026-12-16 (G3 corrected
to ok=4 when the run showed the bench test name also matches). G11's EVIDENCE was recorded for the
file list this row commits (only FILES paths are added; verified with git show after committing).
-->

## Fix row t_261216074232d7f7a6 — baseSizeOf coerces non-string levels

STUDY note (FIRST-GO, before the first code edit of this fix row):

- ASKS: fix only the phone-review defect — `baseSizeOf` (`region-scoreboard.mjs:58`,
  `return Object.hasOwn(FIRE_SIZE_BASE, level) ? FIRE_SIZE_BASE[level] : 0;`) coerces a
  non-string level (`['RED']`, `new String('RED')`) to a known fire with base 4, while
  `sizeClassOf` (`:67-71`, strict `===`) and the RED/AMBER bucket (`:247`, strict `===`)
  treat it as unknown, so `sizeAtAge0` no longer equals large*4 + small*1; reproduce RED
  in `world_lab/test/region-scoreboard.test.mjs`, fix, keep every other test green, one
  README line. Nothing outside `pieces/region-scoreboard/` + its test file changes.
- BEST: the piece's own strict paths are the model — `sizeClassOf` uses `===` (`:68-70`)
  and the bucket uses `===` (`:247`); the piece's pervasive `typeof x === 'string'` guard
  idiom (`:78-79`, `:139-140`, `:226`, `:356`) short-circuits before any property-key
  conversion, and keeping `Object.hasOwn` after the guard still blocks inherited keys
  like `'toString'`/`'constructor'`. Sibling fix rows pin the same shape: STUDY note in
  GATES.md before the first edit, RED test first, one README fix line
  (`pieces/notifications/GATES.md:72-92`, `pieces/daylight/README.md:194-223`).
- DATA: `FIRE_SIZE_BASE` frozen `{RED: 4, AMBER: 1}` (`region-scoreboard.mjs:35`); the
  defect line `:58` is the only level-keyed `Object.hasOwn` in the piece (the others,
  `:93`/`:115`/`:320`, take internally derived string keys); its only internal caller is
  the fires loop `:250` beside the strict bucket/class at `:247`/`:249`; contract
  `firesFrom` copies a meter level verbatim when `!== 'GREEN'`
  (`src/feed/contract.js:105`), so a non-string meter level reaches that loop; README
  DECIDED (`README.md:99-102`) promises anything else is `unknown`, base 0; existing
  direct pin (`region-scoreboard.test.mjs:397-407`) covers only primitive
  strings/`undefined`, and the unknown-`PURPLE` integration pin (`:266-269`) expects
  `sizeAtAge0: 0`. Note: `tools/test_study_door.py` named by the kit does not exist in
  this checkout (`tools/` holds only `study_freshness_check.py`); no door pass is claimed.
- PLAN: (1) add one test after the existing fire-size pin — direct `baseSizeOf`/
  `sizeClassOf` for `['RED']`/`['AMBER']`/`new String(...)`/custom-`toString`/symbol
  plus a synthetic `['RED']`-level meter through `buildScoreboard` asserting the
  unknown bucket/class, `sizeAtAge0: 0` and the large*4+small*1 invariant — watch it go
  RED on the old line; (2) minimal fix at `:58` only: `typeof level === 'string' &&`
  before the existing `Object.hasOwn` lookup; (3) one-line README fix note and the
  23->24 test count; (4) full world_lab node suite plus `python3 -m pytest -q`.
- DONE-10/10: (1) new test RED on the old line for the coercion reason (base 4/1, not
  0) and GREEN after; (2) primitive `'RED'`/`'AMBER'` bases unchanged (4/1); (3)
  already-strict `sizeClassOf`/bucket behaviour pinned unchanged, no symmetric fix
  needed; (4) region-scoreboard file, full world_lab suite and pytest all green;
  (5) piece README says in one line what was fixed; (6) no edit outside FILES.

- [ ] F1: a test that fails on the old line and passes on the fix (non-string levels base 0, unknown end to end)
  CHECK: cd world_lab && T=$(node --test test/region-scoreboard.test.mjs 2>&1) && printf "coerce ok=%d filefail=%d\n" $(printf '%s\n' "$T" | grep -c "^ok .*rejects non-string levels" || true) $(printf '%s\n' "$T" | grep -c "^not ok" || true)
  EXPECT: coerce ok=1 filefail=0
  EVIDENCE: pending

- [ ] F2: the whole world_lab suite passes (the brief's Check command, after npm ci --ignore-scripts)
  CHECK: cd world_lab && node --test "test/*.test.mjs" 2>&1 | grep -E "^# (pass|fail)"
  EXPECT: # fail 0
  EVIDENCE: pending

- [ ] F3: python3 -m pytest -q passes with zero failures
  CHECK: OUT=$(python3 -m pytest -q 2>&1); printf "pytest_exit=%d %s\n" $? "$(printf %s "$OUT" | tail -1)"
  EXPECT: pytest_exit=0
  EVIDENCE: pending

- [ ] F4: piece README says in one line what was fixed, and no file outside FILES changed
  CHECK: printf "readme_fix=%d outside=%d\n" $(grep -c "non-string" world_lab/pieces/region-scoreboard/README.md) $(git show --name-only --format= HEAD | grep -vE "^world_lab/(pieces/region-scoreboard/|test/region-scoreboard\.test\.mjs$)" | grep -v "^$" | wc -l)
  EXPECT: readme_fix=1 outside=0
  EVIDENCE: pending
