# GATES — asks-lane (row t_2612160446498f128e, W-world-g15)

Unit gates for this piece; the row CHECK (`cd world_lab && npm ci
--ignore-scripts && node --test "test/*.test.mjs" && node pieces/asks-lane/bench.mjs`)
is the integrator gate. Each gate: CHECK (runnable) + EXPECT (exact substring
of the check's output) + EVIDENCE (filled only after running, never before).

- [x] G1 every open ask appears exactly once, oldest first, ages at pinned now
  CHECK: `cd world_lab && node --test test/asks-lane.test.mjs`
  EXPECT: `pass`
  EVIDENCE: 21 tests pass 21 fail 0 (2026-12-16 run, incl. fixture order/ages and real-snapshot oracle)
- [x] G2 no text >80 chars in any output; planted long/private strings never in full, private spans redacted
  CHECK: `cd world_lab && node --test test/asks-lane.test.mjs`
  EXPECT: `pass`
  EVIDENCE: planted LONG_TEXT test + per-shape redact tests pass; reviewer probes (huge stamps, phone/AKIA/localhost, emoji surrogates) re-run green 2026-12-16
- [x] G3 summary reconciles exactly (open, oldest age, answered-today where carried)
  CHECK: `cd world_lab && node --test test/asks-lane.test.mjs`
  EXPECT: `pass`
  EVIDENCE: fixture summary deepEqual (asks_in 13 = 8+2+1+1+1) and snapshot oracle (100 open, oldest 1072440s) pass
- [x] G4 missing/unparseable timestamp counts undated, never age 0, never throws
  CHECK: `cd world_lab && node --test test/asks-lane.test.mjs`
  EXPECT: `pass`
  EVIDENCE: undated tests pass incl. 1e308 stamps/age/now (out-of-Date-range reads unparseable, no RangeError)
- [x] G5 bench prints one JSON line {piece:"asks-lane", asks_in, open_count, undated_count, ms} on the real snapshot
  CHECK: `cd world_lab && node pieces/asks-lane/bench.mjs`
  EXPECT: `"piece":"asks-lane"`
  EVIDENCE: {"piece":"asks-lane","asks_in":100,"open_count":100,"undated_count":0,"ms":2.401,...} (2026-12-16; ms 0.5 quiet to ~5 under load, counts identical every run)
- [x] G6 full node suite passes
  CHECK: `cd world_lab && node --test "test/*.test.mjs"`
  EXPECT: `fail 0`
  EVIDENCE: tests 663 pass 663 fail 0 (2026-12-16)
- [x] G7 python suite passes (from repo root), no edit outside FILES
  CHECK: `python3 -m pytest -q` (repo root)
  EXPECT: `passed`
  EVIDENCE: 6152 passed, 4 skipped, 868 xfailed (2026-12-16); git status shows only world_lab/pieces/asks-lane/ and world_lab/test/asks-lane.test.mjs
- [x] G8 README carries STUDY note (first), API, measured numbers, CONTRACT ASK
  CHECK: `grep -cE "ASKS:|BEST:|DATA:|PLAN:|DONE-10/10" world_lab/pieces/asks-lane/README.md`
  EXPECT: `5`
  EVIDENCE: grep count 5 (2026-12-16)
- [x] G9 input never mutated; bad top-level inputs read as empty, never throw
  CHECK: `cd world_lab && node --test test/asks-lane.test.mjs`
  EXPECT: `pass`
  EVIDENCE: purity + malformed-input tests pass (21/21)
- [x] G10 committed on the row branch
  CHECK: `git log --oneline -1`
  EXPECT: `asks-lane`
  EVIDENCE: build commit 63c04b6 "t_2612160446498f128e SL-X W-world-g15: asks lane for HQ, open admin asks by age" (2026-12-16); this evidence commit's subject also carries asks-lane, so `git log --oneline -1` matches after it lands

# W-world-fix (row t_261216075230646b5c): the phone-review fix — a blank state word never masks the real one

The defect (PHONE-REVIEW, checked by code): a record with state='' and status='done' leaked into
the OPEN lane — pick() returned the empty string as present, the empty word normalized to a
missing word, and missing words bucket as open, so a closed ask showed as open with
closed_count 0. QUOTE: `const rawStateValue = pick(rec, ['state', 'status']);`

- [x] G11 the defect reproduces RED on the old line (the new test fails before the fix)
  CHECK: manual — the old line no longer exists after the fix, so the RED run is quoted, not re-runnable
  EXPECT: the quoted run shows the new test failing on the unfixed piece
  EVIDENCE: `node --test test/asks-lane.test.mjs` on the unfixed piece (2026-12-16): "not ok 22 - a blank state never masks the real status word..." with "expected: 2 / actual: 3" (the done ask in the open lane) and "not ok 23 - a blank timestamp word..." with "expected: 'carried' / actual: ~"; "# pass 21 # fail 2"
- [x] G12 the new tests pass on the fixed piece
  CHECK: `cd world_lab && node --test test/asks-lane.test.mjs`
  EXPECT: `fail 0`
  EVIDENCE: tests 23 pass 23 fail 0 (2026-12-16 run on the fixed piece)
- [x] G13 the row CHECK is green: npm ci --ignore-scripts then the full node --test suite
  CHECK: `cd world_lab && npm ci --ignore-scripts && node --test "test/*.test.mjs"`
  EXPECT: `fail 0`
  EVIDENCE: tests 1023 pass 1023 fail 0 (2026-12-16 run of the row's exact CHECK command)
- [x] G14 the python suite is green (whole repo suite, not only this row's tests)
  CHECK: `python3 -m pytest -q`
  EXPECT: `passed`
  EVIDENCE: 6152 passed, 4 skipped, 868 xfailed, 2 warnings in 82.46s (2026-12-16, repo root) — same as the landed baseline, the JS-only fix disturbs nothing
- [x] G15 the piece README says in one line what was fixed
  CHECK: `grep -c "masks the real state word" world_lab/pieces/asks-lane/README.md`
  EXPECT: `1`
  EVIDENCE: grep count 1 (2026-12-16) — the History one-liner "pick() now reads a blank string ... as absent, so a blank state never masks the real state word ..."
- [x] G16 no edit outside this row's FILES (pieces/asks-lane/ and test/asks-lane.test.mjs)
  CHECK: manual — the commit's paths are listed, not re-derivable
  EXPECT: every committed path sits inside the row's FILES
  EVIDENCE: git show --stat on the build commit f9b84b0b (2026-12-16) lists exactly world_lab/pieces/asks-lane/{asks-lane.mjs,README.md,GATES.md,STUDY-fix.md} and world_lab/test/asks-lane.test.mjs; the pre-existing opencode.json modification was left uncommitted (not this row's file)
