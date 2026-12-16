# STUDY note — row t_26121610324843dac3 (SL-X, W-world-fix, snapshot-diff phone-review fix)

Written before the first code edit (FIRST-GO). The kit-named door check `tools/test_study_door.py`
does not exist in this checkout (`tools/` holds `snapshot.py` only), so per house precedent
(hud/STUDY-fix.md, label-resolver/STUDY-fix.md, unit-trails/STUDY-fix.md: the note ships inside the
deliverable) the operative checks are this row's CHECK, the full `node --test` suite and
`python3 -m pytest -q`. No claim is made that the named door test passes.

- **ASKS:** A phone seat reviewed the whole diff of the landed build (fleet main 5e37f1e1bd6a, row
  t_2612160752329b4a38, which rewrote the recursive `canon` as an explicit frame walk) and named the
  defect: the rewritten `canon` renders an array slot holding an explicit `undefined` (likewise a
  function or a Symbol) as the literal text `undefined`, where the removed recursive `canon`
  (`v.map((x) => canon(x, seen)).join(',')`) rendered the empty join slot. So the canonical string
  for damaged-read array fields changed: `canon([undefined])` was `[]` and is now `[undefined]`,
  `canon([1,undefined,2])` was `[1,,2]` and is now `[1,undefined,2]`, and values that compared equal
  before (`[undefined]` vs `[]` vs a one-hole `new Array(1)`) now compare unequal — a same-id record
  whose field only dropped to `undefined`/a hole between two reads mints a phantom "changed" entry.
  QUOTE (a real line of that diff, at snapshot-diff.mjs:85, with its body at :86):
  `} else if (child === null || typeof child !== 'object') {`
  `/  f.parts[i] = `${prefix}${JSON.stringify(child)}`;`
  DONE WHEN: a node test in test/snapshot-diff.test.mjs that fails on the old line and passes on the
  fix; every other test green; the piece README says in one line what was fixed.
  FILES: world_lab/pieces/snapshot-diff/ and world_lab/test/snapshot-diff.test.mjs only.

- **BEST:** Root cause at the quote's own reading: `JSON.stringify(undefined)`, `(function(){})` and
  `Symbol()` all return the JS **value `undefined`, not a string**, so the template literal at :86
  stringifies that value into the nine-character literal text `undefined`. In the removed recursive
  canon the same value landed in the mapped array, and `Array.prototype.join(',')` renders a slot
  holding `undefined` as the **empty string** — the join slot. The object branch of the removed canon
  interpolated the same way the rewrite does (`${JSON.stringify(k)}:${canon(v[k], seen)}`), so an
  object-valued `undefined` already rendered as the literal text in both versions: only the **array
  element** path changed. Repo idiom reused: the piece's own hole rule, snapshot-diff.mjs:75-78
  ("A hole in a sparse array reads as the empty join slot, not as undefined") — the fix makes an
  explicit `undefined`/function/Symbol element read as that same empty join slot, exactly the
  rendering the removed `map`+`join` produced, so `[undefined]`, `new Array(1)` and `[fn]` again
  render `[]` and `[1,undefined,2]` renders `[1,,2]`. Rejected: re-implementing a mapped `join` per
  array (same result, heavier); touching the root branch at :45 (its behavior is identical in both
  versions — `canon(undefined)` returns the value `undefined` — and out of the row's scope); making
  holes render as text `undefined` to match the broken line (that would break the deliberate hole
  rule at :75-78 and the label-resolver row that cites it as the house idiom). The fix adds no new
  rule: it restores the removed canon's rendering, one place, one branch.

- **DATA:** (measured 2026-12-16 on this checkout) node v22.23.5, npm 10.9.9, `npm ci
  --ignore-scripts` exit 0. Before the edit the suite is green: `node --test "test/*.test.mjs"` →
  1128 tests, 1128 pass, 0 fail; the piece file alone 16 pass. Blast radius read: the piece's only
  importers are its own test (test/snapshot-diff.test.mjs:8) and its bench (bench.mjs:15); nothing in
  src/feed/ or data/ knows it; no test anywhere pins the changed rendering (the test file has zero
  occurrences of the token `undefined`), so the defect was invisible to the suite. Defect reproduced
  from the removed code (executed verbatim, via the reader sub-agent, at the parent sha
  8c02384a848ba0d4637d69ee76e4d859b79c7d33): `canon([undefined])` → `[]`, `canon([1,undefined,2])` →
  `[1,,2]`, `canon([function(){}])` → `[]`, `canon(new Array(1))` → `[]`, and
  `differs([undefined], [])` → false. Under the current rewrite the same inputs render
  `[undefined]`/`[1,undefined,2]`/`[undefined]` and `differs([undefined], [])` → true. The object-slot
  rendering (`{"a":undefined}`) is byte-identical in both versions, so the fix scope is array
  elements only. Baseline `python3 -m pytest -q`: see PLAN evidence below.

- **PLAN:**
  1. RED first: add one test to world_lab/test/snapshot-diff.test.mjs — two same-id unit records
     whose non-text field `meta` holds `[undefined]` on one side and a one-hole `new Array(1)` /
     `[]` on the other must read as unchanged (no fields, unchanged 1), a `[1,undefined,2]` vs
     `[1,,2]` pair likewise, a function/Symbol element likewise, and a `[undefined]` vs `[null]`
     pair must STILL read as changed (null stayed distinct in both versions — the fix must not
     collapse null). Watch it fail on the old line (current output: fields `['meta']`, changed
     length 1).
  2. Fix one place: at snapshot-diff.mjs:85-86, render an array element whose `JSON.stringify` is
     `undefined` (an explicit `undefined`, a function, a Symbol) as the empty join slot the removed
     recursive canon produced; object-valued slots keep the literal text, unchanged.
  3. Re-run: piece file green, then the full row CHECK (`npm ci --ignore-scripts`; `node --test
     "test/*.test.mjs"` → 1129+ pass, 0 fail), the bench (G7 one JSON line), and `python3 -m pytest
     -q` (G9).
  4. README: one line naming the fix, under a `## Fix (row t_26121610324843dac3, PHONE-REVIEW)`
     heading; bump the Tests count 16 → 17. GATES.md: append the fix ledger below the build-row
     gates (the build gates' numbering untouched).
  5. Commit only the row's files on the branch: `git add world_lab/pieces/snapshot-diff
     world_lab/test/snapshot-diff.test.mjs` — the pre-existing unrelated `opencode.json`
     modification stays uncommitted (G12: the tree list must be exactly the row's FILES).
  6. Checker pass: a checker sub-agent re-runs the row CHECK + pytest on the final tree; a reader
     re-reads the diff against the brief (defect line only, no scope creep).

- **DONE-10/10:**
  1. RED test written before the fix and saw fail — evidence: node output quoting `fields: ['meta']`
     on the old line. — G-L1
  2. The one-line fix lands at the QUOTE's branch, array elements only. — G-L2
  3. The RED test passes on the fix; `node --test test/snapshot-diff.test.mjs` → 17 pass 0 fail.
     — G-L3
  4. `[undefined]` vs `[null]` still reads as a change (null distinctness preserved). — G-L4
  5. Hole rendering unchanged: a one-hole array still reads `[]`; `[1,,2]` still equals `[1,,2]`.
     — G-L5
  6. The RangeError fix stays green: the deep-nesting test (DEPTH 12000) untouched and passing.
     — G-L6
  7. Full row CHECK green: `npm ci --ignore-scripts` then `node --test "test/*.test.mjs"` → 0 fail.
     — G-L7
  8. Bench still prints one JSON line starting `{"piece":"snapshot-diff"`. — G-L8
  9. `python3 -m pytest -q` passes with zero failures. — G-L9
  10. README one-liner lands, GATES ledger appended, commit subject names the row id and `git show
      --name-only` lists only the row's FILES, with the test count on the READY line.