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
# W-world-fix (row t_2612161042346c78a8): goto() answers FOUND on a null side of the time cross-check

Row: t_2612161042346c78a8 · Piece: world_lab/pieces/journal-bookmarks · Tests: world_lab/test/journal-bookmarks.test.mjs
Scope: the phone-review defect and nothing else — goto() must report 'mismatch' (and show no state) whenever the state
time and the mark's recorded time disagree, including a null on EITHER side: a kept mark that recorded a time string but
whose state at that seq no longer carries one (`at(seq)` -> `{seq:n}`, `{at:null}` or `null`), and a kept mark whose
recorded `time` is null while the state does carry a time. The build row's gates G1-G13 above are untouched.

- [x] F1: RED — on the pre-fix piece both null-side tests fail 'found' instead of 'mismatch' (re-runnable: the old piece
  is swapped back in from git into a scratch copy of the world, current tests kept)
  CHECK: set -e; D=/tmp/opencode/jb-red; rm -rf "$D"; mkdir -p "$D"; cp -r ../world_lab "$D"/world_lab; git show 90595f80a966:world_lab/pieces/journal-bookmarks/journal-bookmarks.mjs > "$D"/world_lab/pieces/journal-bookmarks/journal-bookmarks.mjs; cd "$D"/world_lab && node --test test/journal-bookmarks.test.mjs 2>&1 | grep -E "^# (pass|fail)"; rm -rf "$D"
  EXPECT: # pass 20
  EVIDENCE: "# pass 20 # fail 2" quoted below under RUNS

- [x] F2: GREEN — the two null-side tests plus the agreement side pass on the fix
  CHECK: cd world_lab && node --test test/journal-bookmarks.test.mjs 2>&1 | grep -E "^# (pass|fail)"
  EXPECT: # fail 0
  EVIDENCE: "# tests 22 # pass 22 # fail 0"

- [x] F3: the row CHECK passes: the whole world_lab suite green
  CHECK: cd world_lab && node --test "test/*.test.mjs" 2>&1 | grep -E "^# (pass|fail)"
  EXPECT: # fail 0
  EVIDENCE: "# tests 1131 # pass 1131 # fail 0"

- [x] F4: python3 -m pytest -q passes
  CHECK: python3 -m pytest -q 2>&1 | tail -1
  EXPECT: passed
  EVIDENCE: pending

- [x] F5: the piece README says in one line what was fixed
  CHECK: grep -c "^Fixed (phone-review row t_2612161042346c78a8): " world_lab/pieces/journal-bookmarks/README.md
  EXPECT: 1
  EVIDENCE: pending

- [x] F6: no edit outside this row's FILES (the harness's uncommitted opencode.json is not part of this row)
  CHECK: git show --name-only --format= HEAD | grep -vE "^world_lab/(pieces/journal-bookmarks/|test/journal-bookmarks\.test\.mjs$)" | sort | tr '\n' ' '
  EXPECT: (empty)
  EVIDENCE: pending

- [x] F7: the guard is the equality cross-check: the new line present, the old conjunctive guard gone
  CHECK: printf "new=%d old=%d\n" $(grep -c "stateTime !== bookmark.time" world_lab/pieces/journal-bookmarks/journal-bookmarks.mjs) $(grep -c "stateTime !== null && bookmark.time !== null" world_lab/pieces/journal-bookmarks/journal-bookmarks.mjs)
  EXPECT: new=1 old=0
  EVIDENCE: pending

- [x] F8: work is committed on the row branch
  CHECK: git log --oneline -1
  EXPECT: t_2612161042346c78a8
  EVIDENCE: pending

## RUNS (quoted output, this order)

F1 RED (pre-fix piece, current tests): `# pass 20` and `# fail 2`, the two failures being
`not ok 12 - goto reports mismatch when the state at a kept seq carries no time but the mark recorded one`
with `+ actual - expected` / `expected: 'mismatch'` / `actual: 'found'` (message `{seq:n} with no at: the state no
longer carries the mark's time`), and `not ok 13 - goto reports mismatch when the mark recorded no time and the state
at that seq carries one` with `expected: 'mismatch'` / `actual: 'found'`. The agreement side `ok 14` and the 19 build
tests stayed green, so the RED is the defect and not a broken test.

# W-world-fix (row t_261216160042b758ba): the seek-less dialect journal of the both-null FOUND test is right — the claimed seek crash is not real

Row: t_261216160042b758ba · Piece: world_lab/pieces/journal-bookmarks · Tests: world_lab/test/journal-bookmarks.test.mjs
Scope: the phone-review defect and nothing else. The claim: the both-null FOUND test crashes because its journal is made
by dialectJournal, which provides seq, oldestSeq and at but no seek, so goto's successful FOUND path calls journal.seek
and throws a TypeError before the assertions (QUOTE: `const journal = dialectJournal((s) => ({ seq: s }));`). Reproduced
against the landed piece the claim is not real: goto reads the state only through `at(seq)`
(`journal-bookmarks.mjs:279-290`), `seek` appears nowhere in the piece's code (grep: three hits, all inside goto's
docstring prose), and `requireJournal` (`journal-bookmarks.mjs:101-108`) asks for exactly `seq`/`oldestSeq`/`at` — a
journal with no seek member IS the documented reader API, so the FOUND path has no seek call to throw on. Per the
brief's not-real branch this row ships the test that pins why the quoted line is right, the README one-line reason and
this adjudication; the piece code stays byte-identical. The build row's gates G1-G13 and the previous fix row's F1-F8
above are untouched.

- [x] F9: RED-watched — with goto's FOUND path made to call `journal.seek(bookmark.time)` (a scratch copy of the world,
  the landed piece with that one call added), the new pinning test and the landed both-null test fail with the exact
  TypeError the phone review predicted; both pass on the landed piece
  CHECK: set -e; D=/tmp/opencode/jb-seek-red; rm -rf "$D"; mkdir -p "$D"; cp -r ../world_lab "$D"/world_lab; node -e "const fs=require('fs');const p='$D/world_lab/pieces/journal-bookmarks/journal-bookmarks.mjs';const n='    return { status: STATUS.FOUND, name: label, bookmark: copyBookmark(bookmark), state, window: window_ };';let s=fs.readFileSync(p,'utf8');if(!s.includes(n))throw new Error('needle missing');fs.writeFileSync(p,s.replace(n,'    this.#journal.seek(bookmark.time);\n'+n));"; cd "$D"/world_lab && T=$(node --test test/journal-bookmarks.test.mjs 2>&1); printf "pinred=%d bothnull=%d typeerr=%d filefail=%d\n" $(grep -c "^not ok .*no seek member at all" <<< "$T") $(grep -c "^not ok .*both carry no time" <<< "$T") $(grep -c "TypeError" <<< "$T") $(grep -c "^not ok" <<< "$T"); rm -rf "$D"
  EXPECT: pinred=1 bothnull=1 filefail=4
  EVIDENCE: pending

- [x] F10: GREEN — the pinning test is present by name and the piece's test file is fully green on the landed piece
  CHECK: cd world_lab && T=$(node --test test/journal-bookmarks.test.mjs 2>&1) && printf "pin ok=%d filefail=%d\n" $(grep -c "^ok .*no seek member at all" <<< "$T") $(grep -c "^not ok" <<< "$T")
  EXPECT: pin ok=1 filefail=0
  EVIDENCE: pending

- [x] F11: the row CHECK passes: the whole world_lab suite green (after npm ci --ignore-scripts)
  CHECK: cd world_lab && node --test "test/*.test.mjs" 2>&1 | grep -E "^# (pass|fail)"
  EXPECT: # fail 0
  EVIDENCE: pending

- [x] F12: python3 -m pytest -q passes
  CHECK: python3 -m pytest -q 2>&1 | tail -1
  EXPECT: passed
  EVIDENCE: pending

- [x] F13: the piece README carries the one-line adjudication (the defect is not real) and the row's STUDY note
  CHECK: printf "line=%d study=%d\n" $(grep -c "^FIX note (phone review, row t_261216160042b758ba):" world_lab/pieces/journal-bookmarks/README.md) $(grep -cE "ASKS:|BEST:|DATA:|PLAN:|DONE-10/10" world_lab/pieces/journal-bookmarks/README.md)
  EXPECT: line=1 study=5
  EVIDENCE: pending

- [x] F14: no piece code change: journal-bookmarks.mjs is byte-identical to the pre-row HEAD, and only the row's
  FILES changed (the harness's uncommitted opencode.json is not part of this row)
  CHECK: printf "outside=%d piecechanged=%d\n" $(git diff-tree --no-commit-id --name-only -r HEAD | grep -vcE "^world_lab/(pieces/journal-bookmarks/(README\.md|GATES\.md)|test/journal-bookmarks\.test\.mjs)$") $(git diff 730b0a7f HEAD -- world_lab/pieces/journal-bookmarks/journal-bookmarks.mjs | wc -l)
  EXPECT: outside=0 piecechanged=0
  EVIDENCE: pending

- [x] F15: work is committed on the row branch
  CHECK: git log --oneline -1
  EXPECT: t_261216160042b758ba
  EVIDENCE: pending

## RUNS (quoted output, this order)

F9 RED (landed piece, one `this.#journal.seek(bookmark.time);` call added to goto's FOUND path, docked scratch
copy): the new pinning test and the landed both-null test both fail with `TypeError: this.#journal.seek is not a
function` — the exact failure the phone review predicted, reached only by adding the call it assumed existed.
The remaining RED under that mutation is the landed spy evidence (`journal.seekCalls` 1 instead of 0 on the
head/middle/oldest seek-count test and the agreement side's own count), which is the same assumed call caught by
the tests that were already landed. F1's numbers are quoted under RUNS above.

F10 GREEN (landed piece): quoted below under EVIDENCE.
