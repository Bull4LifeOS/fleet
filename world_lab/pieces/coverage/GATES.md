# Gates: W-world-g12 (t_261216031635f38699) — inventory-r10 (HQ) + one coverage report over r1..r10
#        + fix row t_261216081229e9207d — the multiset match no longer steals a bare prefixed-looking id

Rows: t_261216031635f38699 (build) and t_261216081229e9207d (phone-review fix) · Piece: world_lab/pieces/coverage · Tests: world_lab/test/coverage.test.mjs
Scope: inventory-r10.mjs — panelData(snapshot, regionId = 'R10') -> {region, readings, fires, moves} like
r1..r9, plus hqData(snapshot) -> {focus, openAsks, correctionsByKind} (focus = the engine unit's row_now
as cut, openAsks = R10 open rows, correctionsByKind = null: no such collection — CONTRACT ASK) and
renderText(panel). coverage.mjs — coverageData(snapshot) joins the ten owning panels r1..r10 (each
called once, for its own region) against expectations derived straight off the snapshot: per region
present/expected/missing/extra, units mapped/unmapped (unmapped listed), missing-source readings
reported, fires/moves totals, the HQ summary, and one gapCount whose categories (unmapped records,
missing readings, extra readings) are disjoint by construction, so each gap is counted once.
renderText(report) -> per-region lines plus TOTAL and HQ. bench.mjs prints one JSON line with the
gap count on the real snapshot. No edit outside pieces/coverage/ and test/coverage.test.mjs.

Fix row scope (t_261216081229e9207d): the named defect is QUOTE
`if (collectionHint) idx = unmatched.findIndex((e) => e.id === rid && e.collection === collectionHint);`
— hint-first matching spends the record whose id is the hinted prefix's stripped form on a reading
that names a bare prefixed-looking id, so R10 units ['unit:5','5'], both present and both emitted,
report one missing plus one extra. The fix asks the owning panel which name form it writes (OWNERS,
coverage.mjs:57-73) and strips no prefix for the seven panels that name a reading with the record id
verbatim, leaving the hint in place for r4/r5/r7. Nothing else changes.

Each name-pinning CHECK grep-filters the node TAP lines of this one test file together with the
file's failure total, so a gate cannot pass because the named test never ran.

- [x] G1: DONE-WHEN 1 — inventory-r10 lists every R10 entity and none from other regions (counts cross-checked against the snapshot; all ten panels partition it)
  CHECK: cd world_lab && T=$(node --test test/coverage.test.mjs 2>&1) && printf "r10-counts ok=%d filefail=%d\n" $(printf '%s\n' "$T" | grep -c "^ok .*lists every R10 entity" || true) $(printf '%s\n' "$T" | grep -c "^not ok" || true)
  EXPECT: r10-counts ok=1 filefail=0
  EVIDENCE: r10-counts ok=1 filefail=0

- [x] G2: DONE-WHEN 2 — every r10 reading carries source and at from snapshot.sources; a collection with no source is flagged missing-source, never invented
  CHECK: cd world_lab && T=$(node --test test/coverage.test.mjs 2>&1) && printf "sources ok=%d filefail=%d\n" $(printf '%s\n' "$T" | grep -cE "^ok .*(carries source and at|flags a collection with no source)" || true) $(printf '%s\n' "$T" | grep -c "^not ok" || true)
  EXPECT: sources ok=2 filefail=0
  EVIDENCE: sources ok=2 filefail=0

- [x] G3: DONE-WHEN 3 — r10 fires are exactly firesFrom filtered to R10; moves are strings only, nothing executed
  CHECK: cd world_lab && T=$(node --test test/coverage.test.mjs 2>&1) && printf "fires-moves ok=%d filefail=%d\n" $(printf '%s\n' "$T" | grep -cE "^ok .*(fires are exactly|moves are strings only)" || true) $(printf '%s\n' "$T" | grep -c "^not ok" || true)
  EXPECT: fires-moves ok=2 filefail=0
  EVIDENCE: fires-moves ok=2 filefail=0

- [x] G4: DONE-WHEN 4 — hqData reports focus (engine row_now as cut), open asks (R10 open rows) and corrections by kind honestly (null: no such collection, never invented)
  CHECK: cd world_lab && T=$(node --test test/coverage.test.mjs 2>&1) && printf "hq ok=%d filefail=%d\n" $(printf '%s\n' "$T" | grep -c "^ok .*hqData reports focus" || true) $(printf '%s\n' "$T" | grep -c "^not ok" || true)
  EXPECT: hq ok=1 filefail=0
  EVIDENCE: hq ok=1 filefail=0

- [x] G5: DONE-WHEN 5 — the coverage join reports per-region present/expected/missing over inventory-r1..r10, cross-checked against the snapshot (497 records, every region exact)
  CHECK: cd world_lab && T=$(node --test test/coverage.test.mjs 2>&1) && printf "join ok=%d filefail=%d\n" $(printf '%s\n' "$T" | grep -c "^ok .*coverage joins inventory-r1" || true) $(printf '%s\n' "$T" | grep -c "^not ok" || true)
  EXPECT: join ok=1 filefail=0
  EVIDENCE: join ok=1 filefail=0

- [x] G6: DONE-WHEN 6 — the join counts each gap once (synthetic unmapped records: three gaps, listed once each, never also per-region missing)
  CHECK: cd world_lab && T=$(node --test test/coverage.test.mjs 2>&1) && printf "gap-once ok=%d filefail=%d\n" $(printf '%s\n' "$T" | grep -c "^ok .*counts each gap once" || true) $(printf '%s\n' "$T" | grep -c "^not ok" || true)
  EXPECT: gap-once ok=1 filefail=0
  EVIDENCE: gap-once ok=1 filefail=0

- [x] G7: DONE-WHEN 7 — unmapped units are listed (report field and renderText), with mapped/unmapped totals per coverage
  CHECK: cd world_lab && T=$(node --test test/coverage.test.mjs 2>&1) && printf "unmapped ok=%d filefail=%d\n" $(printf '%s\n' "$T" | grep -c "^ok .*lists unmapped units" || true) $(printf '%s\n' "$T" | grep -c "^not ok" || true)
  EXPECT: unmapped ok=1 filefail=0
  EVIDENCE: unmapped ok=1 filefail=0

- [x] G8: DONE-WHEN 8 — missing-source readings are reported without counting as entity gaps; coverage renderText emits one line per region plus TOTAL and HQ
  CHECK: cd world_lab && T=$(node --test test/coverage.test.mjs 2>&1) && printf "render-src ok=%d filefail=%d\n" $(printf '%s\n' "$T" | grep -cE "^ok .*(reports missing-source readings|one line per region plus TOTAL)" || true) $(printf '%s\n' "$T" | grep -c "^not ok" || true)
  EXPECT: render-src ok=2 filefail=0
  EVIDENCE: render-src ok=2 filefail=0

- [x] G9: DONE-WHEN 9 — bench prints one JSON line {"piece": "coverage", ...} with the gap count on the real snapshot (gap_count 0: 497 present of 497 expected)
  CHECK: cd world_lab && node pieces/coverage/bench.mjs
  EXPECT: {"piece":"coverage"
  EVIDENCE: {"piece":"coverage","regions":10,"readings_present":497,"readings_expected":497,"records":497,"gap_count":0,"unmapped_units":0,"missing_source_readings":239,"fires":24,"hq_open_asks":0,"reps":200,"ms_per_report":0.966}

- [x] G10: DONE-WHEN 10a — the whole world_lab suite passes (npm ci done; all test/*.test.mjs green)
  CHECK: cd world_lab && node --test "test/*.test.mjs" 2>&1 | grep -E "^# (pass|fail)"
  EXPECT: # fail 0
  EVIDENCE: # pass 338 | # fail 0

- [x] G11: DONE-WHEN 10b — python3 -m pytest -q passes with zero failures
  CHECK: python3 -m pytest -q 2>&1 | tail -1
  EXPECT: passed
  EVIDENCE: 6150 passed, 4 skipped, 868 xfailed in 92.60s (0:01:32)

- [x] G12: STUDY note (FIRST-GO) ships inside the piece README with all five parts, written before the first code line
  CHECK: grep -cE "ASKS:|BEST:|DATA:|PLAN:|DONE-10/10" world_lab/pieces/coverage/README.md
  EXPECT: 5
  EVIDENCE: 5

- [x] G13: README carries the sibling-piece sections (API, Bench with measured numbers, Tests, CONTRACT ASK)
  CHECK: grep -cE "^## (API|Bench|Tests|CONTRACT ASK)" world_lab/pieces/coverage/README.md
  EXPECT: 4
  EVIDENCE: 4

- [x] G14: purity — neither inventory-r10 nor coverage mutates the snapshot it reads; repeat calls agree
  CHECK: cd world_lab && T=$(node --test test/coverage.test.mjs 2>&1) && printf "purity ok=%d filefail=%d\n" $(printf '%s\n' "$T" | grep -c "never mutates the snapshot" || true) $(printf '%s\n' "$T" | grep -c "^not ok" || true)
  EXPECT: purity ok=2 filefail=0
  EVIDENCE: purity ok=2 filefail=0

- [x] G15: the commit touches only the row's FILES (world_lab/pieces/coverage/ and world_lab/test/coverage.test.mjs)
  CHECK: git show --name-only --format= HEAD | grep -vE "^world_lab/(pieces/coverage/|test/coverage\.test\.mjs$)" | grep -v "^$" | wc -l
  EXPECT: 0
  EVIDENCE: 0

- [x] G16: the named defect is RED on the old line (the QUOTE at HEAD) and GREEN on the fix — R10 units ['unit:5','5'], both present and both emitted, are neither missing nor extra
  CHECK: cd world_lab && git show HEAD:world_lab/pieces/coverage/coverage.mjs > /tmp/opencode/g16_head.mjs && cp pieces/coverage/coverage.mjs /tmp/opencode/g16_fixed.mjs && cp /tmp/opencode/g16_head.mjs pieces/coverage/coverage.mjs; T=$(node --test test/coverage.test.mjs 2>&1); RED=$(printf '%s\n' "$T" | grep -cE "^ok .*(bare prefixed-looking id whole|prefixed-looking id in every region)" || true); FAILR=$(printf '%s\n' "$T" | grep -c "^not ok" || true); cp /tmp/opencode/g16_fixed.mjs pieces/coverage/coverage.mjs; T=$(node --test test/coverage.test.mjs 2>&1); GRN=$(printf '%s\n' "$T" | grep -cE "^ok .*(bare prefixed-looking id whole|prefixed-looking id in every region|prefixed reading naming its own collection)" || true); printf "G16 red-ok=%d red-fail=%d green-ok=%d\n" $RED $FAILR $GRN
  EXPECT: G16 red-ok=0 red-fail=2 green-ok=3
  EVIDENCE: G16 red-ok=0 red-fail=2 green-ok=3  (old line: both new tests `not ok`, all 16 pre-existing tests still ok; fixed: 3 new ok, 0 fail; the QUOTE line is present at HEAD verbatim)

- [x] G17: all ten regions pair a prefixed-looking id: the seven bare-name panels match the whole id, and r4/r5/r7 still strip their own prefix so a repeated id stays in the right collection
  CHECK: cd world_lab && T=$(node --test test/coverage.test.mjs 2>&1); printf "G17 ok=%d filefail=%d\n" $(printf '%s\n' "$T" | grep -cE "^ok .*(prefixed-looking id in every region|prefixed reading naming its own collection)" || true) $(printf '%s\n' "$T" | grep -c "^not ok" || true)
  EXPECT: G17 ok=2 filefail=0
  EVIDENCE: G17 ok=2 filefail=0

- [x] G18: the whole world_lab suite stays green and the bench still prints one JSON line with gap_count 0 on the real snapshot
  CHECK: cd world_lab && node --test "test/*.test.mjs" > /tmp/opencode/g18_all.txt 2>&1; echo "oklines=$(grep -cE '^ok ' /tmp/opencode/g18_all.txt) fails=$(grep -cE '^not ok' /tmp/opencode/g18_all.txt)"; node pieces/coverage/bench.mjs | tee /tmp/opencode/g18_bench.txt; grep -c '"gap_count":0' /tmp/opencode/g18_bench.txt
  EXPECT: oklines=1070 fails=0
  EVIDENCE: oklines=1070 fails=0; bench `{"piece":"coverage",...,"gap_count":0,...,"missing_source_readings":239,...}`; `python3 -m pytest -q` 6152 passed, 4 skipped, 868 xfailed, exit 0

- [x] G19: the piece README carries the one-line fix statement and the fix row's five-part STUDY note
  CHECK: cd world_lab && A=$(grep -c '^\*\*Fixed (row t_261216081229e9207d):' pieces/coverage/README.md); B=$(awk '/^## STUDY note .*fix row/{f=1} f&&/^## /&&!/fix row/{f=0} f' pieces/coverage/README.md | grep -cE '^- \*\*(ASKS|BEST|DATA|PLAN|DONE-10/10):'); printf "G19 fixed=%d parts=%d\n" $A $B
  EXPECT: G19 fixed=1 parts=5
  EVIDENCE: G19 fixed=1 parts=5

- [x] G20: this fix row's commit touches only world_lab/pieces/coverage/ and world_lab/test/coverage.test.mjs
  CHECK: git show --name-only --format= HEAD | grep -vE "^world_lab/(pieces/coverage/|test/coverage\.test\.mjs$)" | grep -v "^$" | wc -l
  EXPECT: 0
  EVIDENCE: 0 (the pre-existing local `opencode.json` modification is not this row's change and is not staged)

<!--
Gate discipline (unlazy): each name-pinning gate ran red before the modules existed (test file fails
to load: ERR_MODULE_NOT_FOUND for pieces/coverage/inventory-r10.mjs), then green after. EXPECT
strings are literal substrings of CHECK output. G15's EVIDENCE was recorded for the file list the
row commits (verified with git show after committing; amend only if that check disagrees).
The fix row t_261216081229e9207d's gate G16 was run the same way: the piece's HEAD (old) line was
checked out over the fix, the two new tests went `not ok` while all sixteen pre-existing tests stayed
ok, and the fixed module was restored before the green run — so the tests are red on the old line,
not red on a broken harness. The QUOTE named on the row is present at HEAD verbatim (grep count 1).
-->
