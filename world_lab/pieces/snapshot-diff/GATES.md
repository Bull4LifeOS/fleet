# Gates: W-world-g24 (t_2612160447265e75ba) — snapshot-diff

Row: t_2612160447265e75ba · Piece: world_lab/pieces/snapshot-diff · Tests: world_lab/test/snapshot-diff.test.mjs
Scope: snapshotDiff(before, after) pure and total — per-collection added/removed/changed/stateChanged with
before+delta=after, quest stage transitions (incl. regressions, per-stage entries/exits), fires
opened/cleared/aged via firesFrom, malformed/missing counted as gaps. Bench prints one JSON line.
No edit outside pieces/snapshot-diff/ and test/snapshot-diff.test.mjs.

Each name-pinning CHECK grep-filters the node TAP lines of this one test file together with the
file's failure total, so a gate cannot pass because the named test never ran.

- [x] G1: DONE-WHEN 1a — diff(x,x) is all-zero for the snapshot fixture (every collection, totals, questStages entries/exits, fires opened/cleared)
  CHECK: cd world_lab && T=$(node --test test/snapshot-diff.test.mjs 2>&1) && printf "ident ok=%d filefail=%d\n" $(printf '%s\n' "$T" | grep -c "^ok .*identity diff" || true) $(printf '%s\n' "$T" | grep -c "^not ok" || true)
  EXPECT: ident ok=1 filefail=0
  EVIDENCE: ident ok=1 filefail=0

- [x] G2: DONE-WHEN 1b — diff reconciles (before + delta = after) for every counted kind in planted fixtures, totals included
  CHECK: cd world_lab && T=$(node --test test/snapshot-diff.test.mjs 2>&1) && printf "recon ok=%d filefail=%d\n" $(printf '%s\n' "$T" | grep -c "^ok .*reconcile" || true) $(printf '%s\n' "$T" | grep -c "^not ok" || true)
  EXPECT: recon ok=1 filefail=0
  EVIDENCE: recon ok=1 filefail=0

- [x] G3: DONE-WHEN 2 — stage movements counted per transition (todo->claimed, claimed->READY, READY->landed, regressions) with per-stage exit/entry sums
  CHECK: cd world_lab && T=$(node --test test/snapshot-diff.test.mjs 2>&1) && printf "stages ok=%d filefail=%d\n" $(printf '%s\n' "$T" | grep -c "^ok .*stage movements" || true) $(printf '%s\n' "$T" | grep -c "^not ok" || true)
  EXPECT: stages ok=1 filefail=0
  EVIDENCE: stages ok=1 filefail=0

- [x] G4: DONE-WHEN 3a — added/removed ids are exact sets (no duplicates, sorted)
  CHECK: cd world_lab && T=$(node --test test/snapshot-diff.test.mjs 2>&1) && printf "sets ok=%d filefail=%d\n" $(printf '%s\n' "$T" | grep -c "^ok .*exact sets" || true) $(printf '%s\n' "$T" | grep -c "^not ok" || true)
  EXPECT: sets ok=1 filefail=0
  EVIDENCE: sets ok=1 filefail=0

- [x] G5: DONE-WHEN 3b — a changed-but-same-count field is reported as changed (with its fields, and headline stateChanged), not as add+remove
  CHECK: cd world_lab && T=$(node --test test/snapshot-diff.test.mjs 2>&1) && printf "changed ok=%d filefail=%d\n" $(printf '%s\n' "$T" | grep -c "^ok .*same-count" || true) $(printf '%s\n' "$T" | grep -c "^not ok" || true)
  EXPECT: changed ok=1 filefail=0
  EVIDENCE: changed ok=1 filefail=0

- [x] G6: DONE-WHEN 4 — malformed/missing sections in either input are counted as gaps, never thrown on and never silently treated as zero
  CHECK: cd world_lab && T=$(node --test test/snapshot-diff.test.mjs 2>&1) && printf "gaps ok=%d filefail=%d\n" $(printf '%s\n' "$T" | grep -cE "^ok .*(counted as gaps|never silent)" || true) $(printf '%s\n' "$T" | grep -c "^not ok" || true)
  EXPECT: gaps ok=2 filefail=0
  EVIDENCE: gaps ok=2 filefail=0

- [x] G7: DONE-WHEN 5 — bench prints one JSON line {"piece": "snapshot-diff", ...} with units delta, quest transitions, fires opened/cleared, gaps, ms
  CHECK: cd world_lab && node pieces/snapshot-diff/bench.mjs
  EXPECT: {"piece":"snapshot-diff"
  EVIDENCE: {"piece":"snapshot-diff","diffs":2000,"ms_per_diff":1.574,"units":{"before":77,"after":77,"delta":0,"added":["bench_new_unit"],"removed":["git50"],"changed":2,"state_changed":1},"quest_transitions":{"(added)->todo":1,"claimed->(removed)":1,"claimed->todo":1,"todo->claimed":1},"quest_regressions":{"claimed->todo":1},"fires":{"before":24,"after":26,"opened":["machine:laptop","meter:gpu_duty","unit:bot"],"cleared":["meter:card_parity"],"aged":23},"gaps":0,"totals":{"before":497,"after":497,"delta":0,"added":2,"removed":2,"changed":8,"unchanged":487},"snapshot":{"units":77,"jobs":239,"meters":76,"machines":5,"quests":100}}

- [x] G8: DONE-WHEN 6a — the whole world_lab suite passes (npm ci done; all test/*.test.mjs green)
  CHECK: cd world_lab && node --test "test/*.test.mjs" 2>&1 | grep -E "^# (pass|fail)"
  EXPECT: # fail 0
  EVIDENCE: # pass 657 | # fail 0

- [x] G9: DONE-WHEN 6b — python3 -m pytest -q passes with zero failures
  CHECK: python3 -m pytest -q 2>&1 | tail -1
  EXPECT: passed
  EVIDENCE: 6152 passed, 4 skipped, 868 xfailed, 2 warnings in 148.39s (0:02:28)

- [x] G10: STUDY note (FIRST-GO) ships inside the piece README with all five parts, written before the first code line
  CHECK: grep -cE "ASKS:|BEST:|DATA:|PLAN:|DONE-10/10" world_lab/pieces/snapshot-diff/README.md
  EXPECT: 5
  EVIDENCE: 5

- [x] G11: purity — snapshotDiff never mutates either input; repeat calls agree; text (titles) never diffed or quoted beyond ids
  CHECK: cd world_lab && T=$(node --test test/snapshot-diff.test.mjs 2>&1) && printf "pure ok=%d filefail=%d\n" $(printf '%s\n' "$T" | grep -cE "^ok .*(never mutates|never diffed)" || true) $(printf '%s\n' "$T" | grep -c "^not ok" || true)
  EXPECT: pure ok=2 filefail=0
  EVIDENCE: pure ok=2 filefail=0

- [x] G12: the commit touches only the row's FILES (world_lab/pieces/snapshot-diff/ and world_lab/test/snapshot-diff.test.mjs)
  CHECK: git show --name-only --format= HEAD | grep -vE "^world_lab/(pieces/snapshot-diff/|test/snapshot-diff\.test\.mjs$)" | grep -v "^$" | wc -l
  EXPECT: 0
  EVIDENCE: 0

<!--
Gate discipline (unlazy): each name-pinning gate ran red before the module existed
(ERR_MODULE_NOT_FOUND for pieces/snapshot-diff/snapshot-diff.mjs), then green after. EXPECT
strings are literal substrings of CHECK output. G7's ms varies run to run on this shared
runner (0.915 ms to 2.189 ms measured across runs); the identities in the line are the stable part.
G12's EVIDENCE was recorded for the file list the row commits (verified with git show after
committing; amend only if that check disagrees).
-->
