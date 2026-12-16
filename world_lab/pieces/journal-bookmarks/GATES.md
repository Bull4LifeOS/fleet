# Gates: W-world-g37 (t_261216071614fcf5a4) — named bookmarks over the replay journal

Row: t_261216071614fcf5a4 · Piece: world_lab/pieces/journal-bookmarks · Tests: world_lab/test/journal-bookmarks.test.mjs
Scope: named seq/time marks over the landed replay journal (`pieces/replay/replay.js`, API untouched): add/list/goto/delete,
serialise/parse as plain data, a note capped at 80 Unicode code points (refused, never truncated), a duplicate name refused
unless overwrite is asked for, list seq-sorted, a future seq refused with the valid range named, and a bookmark whose seq has
been trimmed reported as 'trimmed' with the oldest retained seq and no seek at all.

Each name-pinning CHECK awk-filters the node TAP lines of that one test together with the file's failure total, so a gate
cannot pass because the named test never ran.

- [x] G1: DONE-WHEN 1 — goto(bookmark) seeks exactly to its seq on a fake journal (head/middle/oldest)
  CHECK: cd world_lab && T=$(node --test test/journal-bookmarks.test.mjs 2>&1) && printf "goto3 ok=%d filefail=%d\n" $(grep -c "^ok .*head/middle/oldest" <<< "$T") $(grep -c "^not ok" <<< "$T")
  EXPECT: goto3 ok=1 filefail=0
  EVIDENCE: pending

- [x] G2: DONE-WHEN 1 — after trim past it goto reports 'trimmed' + oldest retained seq and seeks nowhere
  CHECK: cd world_lab && T=$(node --test test/journal-bookmarks.test.mjs 2>&1) && printf "trim ok=%d filefail=%d\n" $(grep -c "^ok .*never a silent wrong seek" <<< "$T") $(grep -c "^not ok" <<< "$T")
  EXPECT: trim ok=1 filefail=0
  EVIDENCE: pending

- [x] G3: DONE-WHEN 2 — the duplicate-name rule is stated and pinned; list is seq-sorted
  CHECK: cd world_lab && T=$(node --test test/journal-bookmarks.test.mjs 2>&1) && printf "dup ok=%d sorted ok=%d filefail=%d\n" $(grep -c "^ok .*duplicate" <<< "$T") $(grep -c "^ok .*seq-sorted" <<< "$T") $(grep -c "^not ok" <<< "$T")
  EXPECT: dup ok=1 sorted ok=1 filefail=0
  EVIDENCE: pending

- [x] G4: DONE-WHEN 3 — serialise->parse round-trips every bookmark exactly; the 80-char note rule is pinned
  CHECK: cd world_lab && T=$(node --test test/journal-bookmarks.test.mjs 2>&1) && printf "rt ok=%d note ok=%d filefail=%d\n" $(grep -c "^ok .*round-trips" <<< "$T") $(grep -c "^ok .*80 code points" <<< "$T") $(grep -c "^not ok" <<< "$T")
  EXPECT: rt ok=1 note ok=1 filefail=0
  EVIDENCE: pending

- [x] G5: DONE-WHEN 4 — a bookmark at a future seq is refused with the valid range named
  CHECK: cd world_lab && T=$(node --test test/journal-bookmarks.test.mjs 2>&1) && printf "future ok=%d filefail=%d\n" $(grep -c "^ok .*future seq" <<< "$T") $(grep -c "^not ok" <<< "$T")
  EXPECT: future ok=1 filefail=0
  EVIDENCE: pending

- [x] G6: DONE-WHEN 5 — bench prints ONE JSON line {"piece":"journal-bookmarks",...} with bookmarks/gotos/trimmed hits/ms per 1,000 ops
  CHECK: cd world_lab && node pieces/journal-bookmarks/bench.mjs | tee /tmp/g37-bench.json | wc -l && grep -c '"piece":"journal-bookmarks"' /tmp/g37-bench.json && grep -oE '"(bookmarks|gotos|trimmed_hits|ms_per_1000_ops)":[0-9.]+' /tmp/g37-bench.json | wc -l
  EXPECT: 1
  EVIDENCE: pending

- [x] G7: DONE-WHEN 6a — the whole world_lab suite passes (all test/*.test.mjs green)
  CHECK: cd world_lab && node --test "test/*.test.mjs" 2>&1 | grep -E "^# (pass|fail)"
  EXPECT: # fail 0
  EVIDENCE: pending

- [x] G8: DONE-WHEN 6b — python3 -m pytest -q passes and no edit outside FILES
  CHECK: python3 -m pytest -q 2>&1 | tail -1 && git show --name-only --format= HEAD | grep -vE "^world_lab/(pieces/journal-bookmarks/|test/journal-bookmarks\.test\.mjs$)" | sort | tr '\n' ' '
  EXPECT: passed
  EVIDENCE: pending

- [x] G9: STUDY note (FIRST-GO) ships inside the piece README with all five parts (ASKS, BEST, DATA, PLAN, DONE-10/10)
  CHECK: grep -cE "ASKS:|BEST:|DATA:|PLAN:|DONE-10/10" world_lab/pieces/journal-bookmarks/README.md
  EXPECT: 5
  EVIDENCE: pending

- [x] G10: README carries the sibling-piece sections (API, Bench measured, Tests, CONTRACT ASK) and the measured bench numbers
  CHECK: printf "sections=%d\n" $(grep -cE "^## (API|Bench|Tests|CONTRACT ASK)" world_lab/pieces/journal-bookmarks/README.md) && grep -c '"piece":"journal-bookmarks"' world_lab/pieces/journal-bookmarks/README.md
  EXPECT: sections=4
  EVIDENCE: pending

- [x] G11: work is committed on the row branch
  CHECK: git log --oneline -1
  EXPECT: t_261216071614fcf5a4
  EVIDENCE: pending

- [x] G12: the replay piece is untouched (its API and tests keep passing: extend, never break)
  CHECK: git show --name-only --format= HEAD | grep -c "world_lab/pieces/replay/\|world_lab/test/replay.test.mjs\|world_lab/src/feed/\|world_lab/data/"
  EXPECT: 0
  EVIDENCE: pending

- [x] G13: the piece adds no dependency (world_lab/package.json untouched, stdlib only, no network in code or tests)
  CHECK: git show --name-only --format= HEAD | grep -c "world_lab/package" ; grep -cE "require\(|node_modules|fetch\(|http" world_lab/pieces/journal-bookmarks/journal-bookmarks.mjs
  EXPECT: 0
  EVIDENCE: pending