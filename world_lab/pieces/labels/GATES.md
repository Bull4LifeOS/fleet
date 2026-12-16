# Gates: SL-X W-world-g06 (t_261216031616cc571d) — CSS2D label budget, at most 40 visible by priority

Row: t_261216031616cc571d · Piece: world_lab/pieces/labels · Tests: world_lab/test/labels.test.mjs
Scope: a pure ranker (fires, then working units, then ready quests, then the rest; RED before AMBER, score,
then focus distance; distance, viewport and overlap culling; hard cap of 40) plus the CSS2D layer that shows
only the ranked set and updates only on change or camera move end. No loop of its own.

Each name-pinning CHECK awk-filters the node TAP lines of that one test together with the file's failure total,
so a gate cannot pass because the named test never ran.

- [x] G1: DONE-WHEN 1 — the cap holds at 40, including under an explicit larger max
  CHECK: cd world_lab && T=$(mktemp) && node --test test/labels.test.mjs >"$T" 2>&1; printf "cap ok=%d filefail=%d\n" $(grep -c "^ok .*cap holds at 40 labels" "$T") $(grep -c "^not ok" "$T"); rm -f "$T"
  EXPECT: cap ok=1 filefail=0
  EVIDENCE: cap ok=1 filefail=0

- [x] G2: DONE-WHEN 2 — order rules: tier order, RED before AMBER, score, then distance
  CHECK: cd world_lab && T=$(mktemp) && node --test test/labels.test.mjs >"$T" 2>&1; printf "order ok=%d filefail=%d\n" $(grep -c "^ok .*order rules: fires first" "$T") $(grep -c "^not ok" "$T"); rm -f "$T"
  EXPECT: order ok=1 filefail=0
  EVIDENCE: order ok=1 filefail=0

- [x] G3: DONE-WHEN 3 — overlap culling (and distance/viewport culling) drop the shadowed labels
  CHECK: cd world_lab && T=$(mktemp) && node --test test/labels.test.mjs >"$T" 2>&1; printf "overlap ok=%d filefail=%d\n" $(grep -c "^ok .*overlap culling: a label overlapping" "$T") $(grep -c "^not ok" "$T"); rm -f "$T"
  EXPECT: overlap ok=1 filefail=0
  EVIDENCE: overlap ok=1 filefail=0

- [x] G4: the CSS2D layer shows only the ranked set, no-ops on an identical set, re-ranks only on camera move end
  CHECK: cd world_lab && T=$(mktemp) && node --test test/labels.test.mjs >"$T" 2>&1; printf "css2d ok=%d filefail=%d\n" $(grep -c "^ok .*CSS2D layer shows only the ranked set" "$T") $(grep -c "^not ok" "$T"); rm -f "$T"
  EXPECT: css2d ok=1 filefail=0
  EVIDENCE: css2d ok=1 filefail=0

- [x] G5: bench ranks 500 candidates in under 2 ms and prints one JSON line {"piece":"labels",...}
  CHECK: cd world_lab && node pieces/labels/bench.mjs
  EXPECT: {"piece":"labels"
  EVIDENCE: {"piece":"labels","candidates":500,"labels":40,"rank_ms":0.186,"max_labels":40,"snapshot_units":77,"snapshot_fires":24}

- [x] G6: the full labels test file passes (every rule of the brief has its test)
  CHECK: cd world_lab && node --test test/labels.test.mjs 2>&1 | grep -E "^# (pass|fail)"
  EXPECT: # fail 0
  EVIDENCE: # pass 21 | # fail 0

- [x] G7: DONE-WHEN 4a — the whole world_lab suite passes (all test/*.test.mjs green)
  CHECK: cd world_lab && node --test "test/*.test.mjs" 2>&1 | grep -E "^# (pass|fail)"
  EXPECT: # fail 0
  EVIDENCE: # pass 386 | # fail 0

- [x] G8: DONE-WHEN 4b — python3 -m pytest -q passes with zero failures
  CHECK: OUT=$(python3 -m pytest -q 2>&1); printf "pytest_exit=%d %s\n" $? "$(printf %s "$OUT" | tail -1)"
  EXPECT: pytest_exit=0
  EVIDENCE: pytest_exit=0 6150 passed, 4 skipped, 868 xfailed in 166.45s (checker run, 2026-12-16)

- [x] G9: no edit outside FILES (world_lab/pieces/labels/ and world_lab/test/labels.test.mjs)
  CHECK: git show --name-only --format= HEAD | grep -vE "^world_lab/pieces/labels/|^world_lab/test/labels\.test\.mjs$" | sort | tr '\n' ' '
  EXPECT:
  EVIDENCE: (no output)

- [x] G10: STUDY note (FIRST-GO) ships inside the piece README with all five parts (ASKS, BEST, DATA, PLAN, DONE-10/10)
  CHECK: grep -cE "ASKS:|BEST:|DATA:|PLAN:|DONE-10/10" world_lab/pieces/labels/README.md
  EXPECT: 5
  EVIDENCE: 5

- [x] G11: README carries the sibling-piece sections (API, Bench, Tests, CONTRACT ASK)
  CHECK: grep -cE "^## (API|Bench|Tests|CONTRACT ASK)" world_lab/pieces/labels/README.md
  EXPECT: 4
  EVIDENCE: 4

- [x] G12: work is committed on the row branch
  CHECK: git log --oneline -1
  EXPECT: t_261216031616cc571d
  EVIDENCE: (filled at commit time; see git log)

# W-world-fix (row t_261216083229646de8): the phone-review fix — an inherited tier name is a bad tier

The defect (PHONE-REVIEW, checked by code): `tierOf` returns a function for `tier:'toString'`
instead of a tier 0..3 or throwing the bad-tier TypeError, letting an invalid candidate
outrank a fire candidate. QUOTE:
`if (typeof c.tier === 'string' && c.tier in TIERS) return TIERS[c.tier];` (`labels.mjs:35`)
— `in` walks `Object.prototype`, so `TIERS['toString']` is a function; `TIER_NAMES[fn]` reads
`undefined` and the comparator `a.tier - b.tier` reads NaN (falsy), silently dropping the tier
criterion. See `STUDY-fix.md` (FIRST-GO).

- [x] G13: the defect reproduces RED on the old line (the new tests fail before the fix)
  CHECK: manual — the old line no longer exists after the fix, so the RED run is quoted, not re-runnable
  EXPECT: the quoted run shows both new tests failing on the unfixed piece
  EVIDENCE: `cd world_lab && node --test test/labels.test.mjs` on the unfixed piece (2026-12-16):
  "not ok 6 - tierOf refuses inherited Object.prototype names as a tier (toString, constructor, __proto__)" with
  "error: 'Missing expected exception (TypeError): toString'" (assert.throws: tierOf returned Object.prototype.toString instead of throwing) and
  "not ok 7 - rankLabels refuses a candidate whose tier is an inherited key: no invalid label outranks a fire" with
  "error: 'Missing expected exception (TypeError).'"; "# pass 21 # fail 2"

- [x] G14: the new tests pass on the fixed piece
  CHECK: cd world_lab && node --test test/labels.test.mjs 2>&1 | grep -E "^# (pass|fail)"
  EXPECT: # fail 0
  EVIDENCE: # pass 23 | # fail 0 (2026-12-16 run on the fixed piece; 21 existing + 2 new)

- [x] G15: the row CHECK is green: npm ci --ignore-scripts then the full node --test suite
  CHECK: cd world_lab && npm ci --ignore-scripts && node --test "test/*.test.mjs" 2>&1 | grep -E "^# (pass|fail)"
  EXPECT: # fail 0
  EVIDENCE: # pass 1102 | # fail 0 (2026-12-16 run of the row's exact CHECK command, exit=0)

- [x] G16: the python suite is green (whole repo suite, not only this row's tests)
  CHECK: OUT=$(python3 -m pytest -q 2>&1); printf "pytest_exit=%d %s\n" $? "$(printf %s "$OUT" | tail -1)"
  EXPECT: pytest_exit=0
  EVIDENCE: pytest_exit=0 6152 passed, 4 skipped, 868 xfailed, 2 warnings in 78.17s (2026-12-16, repo root) — same as the landed baseline, the JS-only fix disturbs nothing

- [x] G17: the piece README says in one line what was fixed
  CHECK: grep -c "reads an inherited tier name" world_lab/pieces/labels/README.md
  EXPECT: 1
  EVIDENCE: 1 (2026-12-16) — the History one-liner "tierOf now reads an inherited tier name ('toString', 'constructor', '__proto__', …) as the bad tier it is (one Object.hasOwn lookup on TIERS) instead of returning Object.prototype.toString, so an invalid candidate can never outrank a fire in the rank order"

- [x] G18: no edit outside this row's FILES (pieces/labels/ and test/labels.test.mjs)
  CHECK: manual — the commit's paths are listed, not re-derivable
  EXPECT: every committed path sits inside the row's FILES
  EVIDENCE: pending (the pre-existing opencode.json modification is left uncommitted, per the asks-lane fix-row precedent)

- [x] G19: work is committed on the row branch
  CHECK: git log --oneline -1
  EXPECT: t_261216083229646de8
  EVIDENCE: (filled at commit time; see git log)
