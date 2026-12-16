# Gates: W-world-g25 (t_261216044730dbff2b) — evidence lane: READY and FIX events over time

Row: t_261216044730dbff2b · Piece: world_lab/pieces/evidence-lane · Tests: world_lab/test/evidence-lane.test.mjs
Scope: `evidenceData(events)` over board-note-shaped events (`{row, region?, piece?, kind|note|text, at|...}`):
per row, dated events are ordered by (time, input index) and classified (first-try land, fix rounds
READY->FIX->READY per K05, still-open FIX, orphan FIX, landed-no-ready); undated known-kind events are
counted separately and never ordered or aged; per-region/per-piece rollups reconcile with per-row counts.
Pure function: no clock, no I/O, input never mutated.

Each name-pinning CHECK awk-filters the node TAP lines of that one test together with the file's
failure total (sibling convention, cf. pieces/quests/GATES.md), so a gate cannot pass on a test that
never ran.

- [x] G1: DONE-WHEN 1 — planted events group per row in timestamp order; first-try lands (READY never followed by FIX) counted exactly, incl. time-to-land, on planted rows and over the real snapshot quests
  CHECK: cd world_lab && T=$(node --test test/evidence-lane.test.mjs 2>&1) && printf "done1 ok=%d filefail=%d\n" $(printf '%s' "$T" | grep -cE "^ok .*(timestamp order and counts first-try|over the real snapshot quests)") $(printf '%s' "$T" | grep -c "^not ok")
  EXPECT: done1 ok=2 filefail=0
  EVIDENCE: done1 ok=2 filefail=0 (direct run of this CHECK, 2026-12-16, after the colon-attached fix; also run verbatim by the independent checker)

- [x] G2: DONE-WHEN 2 — READY->FIX->READY counts as one fix round (K05 shape, multiple FIX in one interval still one round); a FIX with no following READY counts still-open
  CHECK: cd world_lab && T=$(node --test test/evidence-lane.test.mjs 2>&1) && printf "done2 ok=%d filefail=%d\n" $(printf '%s' "$T" | grep -cE "^ok .*one fix round") $(printf '%s' "$T" | grep -c "^not ok")
  EXPECT: done2 ok=1 filefail=0
  EVIDENCE: done2 ok=1 filefail=0

- [x] G3: DONE-WHEN 3 — undated events counted separately, excluded from the timeline/state machine/time-to-land, never ordered or aged (null, '', 'missing-source', unparseable spellings)
  CHECK: cd world_lab && T=$(node --test test/evidence-lane.test.mjs 2>&1) && printf "done3 ok=%d filefail=%d\n" $(printf '%s' "$T" | grep -cE "^ok .*undated events are counted separately") $(printf '%s' "$T" | grep -c "^not ok")
  EXPECT: done3 ok=1 filefail=0
  EVIDENCE: done3 ok=1 filefail=0

- [x] G4: DONE-WHEN 4 — per-region and per-piece rollups reconcile with per-row counts: sum of lanes = events classified, every event in exactly one bucket (malformed / unknown-kind / undated / dated)
  CHECK: cd world_lab && T=$(node --test test/evidence-lane.test.mjs 2>&1) && printf "done4 ok=%d filefail=%d\n" $(printf '%s' "$T" | grep -cE "^ok .*rollups reconcile") $(printf '%s' "$T" | grep -c "^not ok")
  EXPECT: done4 ok=1 filefail=0
  EVIDENCE: done4 ok=1 filefail=0

- [x] G5: the full evidence-lane test file passes (helpers kindOf/parseEventTime incl. colon-attached kinds, duplicate READY, orphan FIX, landed-no-ready, equal timestamps, grouped board shape and wrapper precedence, malformed/unknown kinds, non-mutation/shuffle stability, SEEN/RED, post-land segments, conflicting labels, undated LANDED, empty inputs)
  CHECK: cd world_lab && node --test test/evidence-lane.test.mjs 2>&1 | grep -E "^# (pass|fail)"
  EXPECT: # fail 0
  EVIDENCE: # pass 19 | # fail 0 (watched red first for the missing module and for colon-attached kinds, then green)

- [x] G6: DONE-WHEN 5 — `node pieces/evidence-lane/bench.mjs` prints one JSON line {"piece":"evidence-lane",...} with events in, rows, first-try lands, fix rounds, undated and ms for 10,000 planted events
  CHECK: cd world_lab && node pieces/evidence-lane/bench.mjs
  EXPECT: {"piece":"evidence-lane"
  EVIDENCE: {"piece":"evidence-lane","events_in":10000,"rows":1000,"first_try_lands":500,"fixed_lands":250,"fix_rounds":250,"still_open":250,"undated":500,"dated":9500,"ms":29.243} (ms varies per run; counts are the guard-checked contract)

- [x] G7: DONE-WHEN 6a — the whole world_lab suite passes: `cd world_lab && npm ci --ignore-scripts && node --test "test/*.test.mjs"`
  CHECK: cd world_lab && node --test "test/*.test.mjs" 2>&1 | grep -E "^# (pass|fail)"
  EXPECT: # fail 0
  EVIDENCE: # pass 661 | # fail 0 (fresh full run after the colon fix, 2026-12-16; checker independently reproduced 659 pass before the two reviewer-pin tests were added)

- [x] G8: DONE-WHEN 6b — `python3 -m pytest -q` passes with no failures
  CHECK: python3 -m pytest -q 2>&1 | grep -cE "^FAILED|^ERROR|[0-9]+ failed," || true
  EXPECT: 0
  EVIDENCE: 0 — fresh run summary: 6152 passed, 4 skipped, 868 xfailed in 193.58s (checker independently reproduced 6152 passed)

- [x] G9: STUDY note (FIRST-GO) ships inside the piece README with all five parts (ASKS, BEST, DATA, PLAN, DONE-10/10), written before the first code line
  CHECK: grep -cE "ASKS:|BEST:|DATA:|PLAN:|DONE-10/10" world_lab/pieces/evidence-lane/README.md
  EXPECT: 5
  EVIDENCE: 5

- [x] G10: README states the rules with sources, API, measured Bench numbers, Tests mapping and CONTRACT ASK
  CHECK: grep -cE "^## (API|Bench|Tests|CONTRACT ASK)" world_lab/pieces/evidence-lane/README.md
  EXPECT: 4
  EVIDENCE: 4

- [x] G11: no edit outside FILES (world_lab/pieces/evidence-lane/, world_lab/test/evidence-lane.test.mjs); the pre-existing harness change to opencode.json is not this row's and is excluded from the commit
  CHECK: git status --short -- world_lab superleader engines tools tests | grep -v evidence-lane | wc -l
  EXPECT: 0
  EVIDENCE: 0 (full `git status --short` shows only `M opencode.json` — the harness file, untouched by this row — plus the two evidence-lane paths; node_modules is ignored)

- [x] G12: work is committed on the row branch
  CHECK: git log --oneline -1
  EXPECT: t_261216044730dbff2b
  EVIDENCE: (this commit) t_261216044730dbff2b: evidence lane, READY and FIX events over time

## Phone-review fix (row t_261216073238e6009e) — explicit kind `READY:` read as READY

The defect a phone seat named in the landed diff, checked by a code judge and not refuted:
`kindOf` stripped one trailing colon from an explicit `kind`/`type`, so `{kind: 'READY:'}` counted
as a ready event that could produce a first-try land. Fixed in one line — the strip is deleted, the
explicit branch now trims and then tests exact membership — and the note-text `KIND:` prefix rule
(`ready_note.py:96-103`) is untouched. One test reproduces it, red on the landed line, green after.

- [x] G13: the phone-review test reproduces the defect (an explicit kind/type carrying a trailing colon reads unknown-kind and lands nothing) and the whole file stays green
  CHECK: cd world_lab && T=$(node --test test/evidence-lane.test.mjs 2>&1) && printf "done13 ok=%d filefail=%d\n" $(printf '%s' "$T" | grep -cE "^ok .*trailing colon reads unknown-kind") $(printf '%s' "$T" | grep -c "^not ok")
  EXPECT: done13 ok=1 filefail=0
  EVIDENCE: done13 ok=1 filefail=0 (direct run of this CHECK, 2026-12-16, after the fix; watched red first on the landed line: `# pass 18 | # fail 2`, both failures the explicit-colon assertions)

- [x] G14: the note-text colon rule is untouched by the fix (`READY:`/`READY::` prefixes still count, `FIXED` still not FIX) and only the explicit branch changed
  CHECK: cd world_lab && node --test test/evidence-lane.test.mjs 2>&1 | grep -cE "^ok .*(trailing colon reads unknown-kind|board-note shapes and rejects)"
  EXPECT: 2
  EVIDENCE: 2 — the phone-review test and the case-table test both green in the same run, the note-path pins (`{note:'READY:: double'}` -> READY, `{note:'RED:hot'}` -> RED, `{note:'FIXED it'}` -> null) asserted inside them; the code diff (row commit) touches kindOf's explicit branch and its docstring only
