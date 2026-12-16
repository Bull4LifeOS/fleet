# Gates: W-world-g38 (t_26121607161887cb71) — diff-trend

Row: t_26121607161887cb71 · Piece: world_lab/pieces/diff-trend · Tests: world_lab/test/diff-trend.test.mjs
Scope: fold the landed snapshot-diff piece's per-step diffs over a SEQUENCE of snapshots into a trend:
per-kind net change (last-minus-first), peak/trough, direction (rising/falling/flat by the stated
wobble rule) for units alive, open quests, open fires. A missing snapshot breaks the segment — counted,
never interpolated, no trend spans the gap. Bench prints one JSON line with the 1,000-snapshot ms.
No edit outside pieces/diff-trend/ and test/diff-trend.test.mjs.

Each name-pinning CHECK grep-filters the node TAP lines of this one test file together with the
file's failure total, so a gate cannot pass because the named test never ran.

- [ ] G1: DONE-WHEN 1 — net change per kind over a planted sequence equals last-minus-first exactly; peaks/troughs match hand-computed values
   CHECK: cd world_lab && T=$(node --test test/diff-trend.test.mjs 2>&1) && printf "net ok=%d filefail=%d\n" $(printf '%s\n' "$T" | grep -c "^ok .*last-minus-first" || true) $(printf '%s\n' "$T" | grep -c "^not ok" || true)
   EXPECT: net ok=1 filefail=0
   EVIDENCE: pending

- [ ] G2: DONE-WHEN 2a — direction follows the stated rule at its boundaries (flat when net is 0; net ±1 flat, ±2 rising/falling)
   CHECK: cd world_lab && T=$(node --test test/diff-trend.test.mjs 2>&1) && printf "dir ok=%d filefail=%d\n" $(printf '%s\n' "$T" | grep -c "^ok .*boundaries" || true) $(printf '%s\n' "$T" | grep -c "^not ok" || true)
   EXPECT: dir ok=1 filefail=0
   EVIDENCE: pending

- [ ] G3: DONE-WHEN 2b — a single-step wobble never flips the direction the rule excludes
   CHECK: cd world_lab && T=$(node --test test/diff-trend.test.mjs 2>&1) && printf "wob ok=%d filefail=%d\n" $(printf '%s\n' "$T" | grep -c "^ok .*single-step wobble" || true) $(printf '%s\n' "$T" | grep -c "^not ok" || true)
   EXPECT: wob ok=1 filefail=0
   EVIDENCE: pending

- [ ] G4: DONE-WHEN 3 — a missing snapshot in the sequence splits segments (counted) and no trend spans the gap
   CHECK: cd world_lab && T=$(node --test test/diff-trend.test.mjs 2>&1) && printf "gap ok=%d filefail=%d\n" $(printf '%s\n' "$T" | grep -c "^ok .*missing snapshot" || true) $(printf '%s\n' "$T" | grep -c "^not ok" || true)
   EXPECT: gap ok=1 filefail=0
   EVIDENCE: pending

- [ ] G5: DONE-WHEN 4 — per-step diffs fed in reconcile: the sum of step nets equals the overall net per kind (asserted on planted data)
   CHECK: cd world_lab && T=$(node --test test/diff-trend.test.mjs 2>&1) && printf "rec ok=%d filefail=%d\n" $(printf '%s\n' "$T" | grep -c "^ok .*per-step diffs reconcile" || true) $(printf '%s\n' "$T" | grep -c "^not ok" || true)
   EXPECT: rec ok=1 filefail=0
   EVIDENCE: pending

- [ ] G6: DONE-WHEN 5 — bench (run in world_lab/) prints one JSON line {"piece": "diff-trend", ...} with snapshots folded, kinds trended, gaps counted, ms for a 1,000-snapshot sequence
   CHECK: cd world_lab && node pieces/diff-trend/bench.mjs
   EXPECT: {"piece":"diff-trend"
   EVIDENCE: pending

- [ ] G7: builds ON the landed snapshot-diff output shape — the fold's values and step nets equal that piece's per-side counts (units total, open quest stages, fires before/after)
   CHECK: cd world_lab && T=$(node --test test/diff-trend.test.mjs 2>&1) && printf "interop ok=%d filefail=%d\n" $(printf '%s\n' "$T" | grep -c "^ok .*snapshot-diff shape" || true) $(printf '%s\n' "$T" | grep -c "^not ok" || true)
   EXPECT: interop ok=1 filefail=0
   EVIDENCE: pending

- [ ] G8: totality — the fold never throws on damaged entries; an absent collection reads null (never a silent zero) and breaks only that kind; empty, all-missing and single-snapshot sequences trend honestly
   CHECK: cd world_lab && T=$(node --test test/diff-trend.test.mjs 2>&1) && printf "total ok=%d filefail=%d\n" $(printf '%s\n' "$T" | grep -cE "^ok .*(never throws|absent collection|all-missing|single snapshot)" || true) $(printf '%s\n' "$T" | grep -c "^not ok" || true)
   EXPECT: total ok=4 filefail=0
   EVIDENCE: pending

- [ ] G9: purity — the fold never mutates its inputs, repeat calls agree, per-step diff gaps are counted without breaking a segment, peaks/troughs take the first index at a tied extreme, TREND_KINDS names the three counted kinds
   CHECK: cd world_lab && T=$(node --test test/diff-trend.test.mjs 2>&1) && printf "pure ok=%d filefail=%d\n" $(printf '%s\n' "$T" | grep -cE "^ok .*(never mutates|first index|TREND_KINDS|per-step diff gaps)" || true) $(printf '%s\n' "$T" | grep -c "^not ok" || true)
   EXPECT: pure ok=4 filefail=0
   EVIDENCE: pending

- [ ] G10: DONE-WHEN 6a — the whole world_lab suite passes (all test/*.test.mjs green)
   CHECK: cd world_lab && node --test "test/*.test.mjs" 2>&1 | grep -E "^# (pass|fail)"
   EXPECT: # fail 0
   EVIDENCE: pending

- [ ] G11: DONE-WHEN 6b — python3 -m pytest -q passes with zero failures
   CHECK: python3 -m pytest -q 2>&1 | tail -1
   EXPECT: passed
   EVIDENCE: pending

- [ ] G12: STUDY note (FIRST-GO) ships inside the piece README with all five parts, written before the first code line
   CHECK: grep -cE "ASKS:|BEST:|DATA:|PLAN:|DONE-10/10" world_lab/pieces/diff-trend/README.md
   EXPECT: 5
   EVIDENCE: pending

- [ ] G13: the commit touches only the row's FILES (world_lab/pieces/diff-trend/ and world_lab/test/diff-trend.test.mjs)
   CHECK: git show --name-only --format= HEAD | grep -vE "^world_lab/(pieces/diff-trend/|test/diff-trend\.test\.mjs$)" | grep -v "^$" | wc -l
   EXPECT: 0
   EVIDENCE: pending

<!--
Gate discipline (unlazy): each name-pinning gate runs red before the module exists
(ERR_MODULE_NOT_FOUND for pieces/diff-trend/diff-trend.mjs), then green after. EXPECT strings
are literal substrings of CHECK output. G6's ms varies run to run on this shared runner; the
counts and the planted identities in the line are the stable part. G13's EVIDENCE is recorded
for the file list the row commits (verified with git show after committing).
-->