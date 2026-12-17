# STUDY note (FIRST-GO) — fix row t_26121704014828b0f9, before the first code edit, 2026-12-17

Defect this row was asked to fix (single, named): a phone seat reviewing the landed
drilldown-history diff (fleet main 44cbc7bd25ef, fix row t_261217001135dc2b98) claimed
`restore()` **rejects** a valid serialised history when the source's recorded maxDepth is
larger than the receiver's old cap and the history contains more entries than that old cap,
because the recorded cap is assigned only after entries validation has already run against
the receiver's old maxDepth. QUOTE: `// Apply the recorded cap only once every other field
has validated, so a` (`history.mjs:175`, a real line of that diff — `git show 44cbc7bd`).
This row answers that claim for the piece and nothing else, so the piece stays what the
world already builds on.

Door-check note: the FIRST-GO door test named by the kit (`tools/test_study_door.py`) does
not exist in this checkout. Run live on 2026-12-17: `ls tools/` holds only
`study_freshness_check.py`; `python3 tools/test_study_door.py` -> no such file. Same
absence the sibling fix rows (`pieces/asks-lane/STUDY-fix.md`,
`pieces/seat-assigner/STUDY-fix-serialize.md`) record. Per that precedent this first-go
note ships inside the deliverable (this file) and the operative checks are the row CHECK,
the full `node --test` suite, the bench and `python3 -m pytest -q`; **no claim is made that
the named door test passes.**

- **ASKS:** Answer the phone-review claim about `world_lab/pieces/drilldown-history/history.mjs`
  restore() (FILES: `world_lab/pieces/drilldown-history/` and `world_lab/test/drilldown-history.test.mjs`
  only; never `src/feed/` or `data/`). Reproduce the named situation in a node test, then either
  fix it and turn the test green, or — if it does not reproduce — write the test that shows why
  the quoted line is right, put the one-line reason in the piece README, and say so. Done when:
  the reproduction/refutation is quoted from a real run; every other test green; the README
  carries the one line; row CHECK green (`cd world_lab && npm ci --ignore-scripts &&
  node --test "test/*.test.mjs"`); no edit outside FILES.

- **BEST:** The claim's mechanism, read live: entry validation (`history.mjs:148-154`) touches
  only each entry's shape (`isEntry`, non-empty string `regionId`); the position validation
  (`:155-168`) compares against `ents.length`; nothing in restore() reads `maxDepth` except
  building the local `depth` (`:146`) and the late assignment (`:177`) the quote names.
  `grep -n "maxDepth\|depth"` on the file: the receiver's cap is read only at `:60` (create),
  `:146` (fallback for an omitted recorded cap) and assigned at `:177` — so "entries validation
  ran against the receiver's old maxDepth" has no line to stand on, and the late assignment
  cannot reject anything. What the late assignment *does* buy is atomicity, exactly as its
  comment says ("a refused restore leaves the receiving instance (cap included) untouched"),
  which is the property to pin with a test. The one-cause answer to the claim therefore adds
  no code change to `history.mjs`; it adds two tests — one reproducing the claim's situation
  (accepted, with the source cap applied and enforced), one pinning the quoted line's order
  (RED if the assignment is hoisted above the entries loop). No existing module duplicates
  this behaviour (the piece is imported only by its own test and bench; the reader confirmed
  zero other callers repo-wide), and the sibling "same stack" piece the hunt looked at
  (`pieces/fire-history/`) is a curve sampler with no restore at all.

- **DATA:** Measured 2026-12-17 in this worktree (node v22.24.0). Baseline
  `node --test test/drilldown-history.test.mjs` -> 17 tests, 17 pass, 0 fail. Reproduction of
  the claim's exact situation, live (`restore` of a 12-entry, cap-12 history into a
  `maxDepth: 5` receiver): **ACCEPTED** —
  `{"maxDepth":12,"entries":12,"position":11,"dropped":0,"current":"R12"}`, receiver cap now
  12, next push enforces the source cap (`entries` stays 12, `dropped` 1); the same holds with
  the recorded cap omitted from the serial (5-entry receiver, 12 entries, accepted). The claim
  is refuted by run, not by reading. Ordering experiment, live: with
  `maxDepth = depth` hoisted above the entries loop (the arrangement the claim demands) the
  refused-restore test is **RED** with `expected: 5 / actual: 9` — a refused restore would then
  leave the receiver holding the source cap — and `git diff --stat` after the revert is empty
  (piece byte-identical to HEAD). Untested corner confirmed by read and left alone by decision
  (below): restore of a serial whose entries exceed the serialised cap itself restores it
  verbatim and the cap is enforced from the next push — the piece's landed behaviour, not the
  named defect.

- **PLAN:** (1) Append two node tests to `world_lab/test/drilldown-history.test.mjs` (existing
  17 left byte-identical): test 18 reproduces the phone situation verbatim and pins that it is
  accepted with the source cap applied and enforced; test 19 pins the quoted line's order — a
  refused restore leaves the receiver's cap and stack untouched. (2) Watch 18 green (claim not
  real) and 19 green. (3) Prove 19 bites: hoist the quoted assignment above the entries loop,
  watch 19 RED (`expected: 5 actual: 9`), revert byte-clean. (4) README one-line reason under
  `## Fixes` (sections and the G7=5 / G8=4 gate counts untouched; the row's study lives in this
  file, not the README, so those counts stay). (5) Fill this row's gates (G11+) in the piece
  `GATES.md` from fresh runs, then the row CHECK and `python3 -m pytest -q`. (6) Commit only
  this row's files on `burst/t_26121704014828b0f9`; leave the pre-existing `opencode.json`
  modification uncommitted.

- **DONE-10/10:** (1) the claim's exact situation is reproduced and it is **accepted**, not
  rejected (quoted run above) — the defect is not real; (2) the test that shows why the quoted
  line is right exists and passes on the landed piece; (3) that test is RED (`expected: 5` /
  `actual: 9`) with the assignment hoisted, proving it pins the order rather than restating the
  code; (4) the piece file is byte-identical to HEAD after the experiment (`git diff --stat`
  empty) — the row changes tests and docs, not the piece's behaviour; (5) the piece test file
  is 19/19 with the original 17 untouched; (6) the whole `world_lab` suite is green under the
  row's exact CHECK (`npm ci --ignore-scripts` then `node --test "test/*.test.mjs"`);
  (7) `python3 -m pytest -q` green at the repo root; (8) the piece README carries the one-line
  reason under `## Fixes`, G7=5 and G8=4 unaffected; (9) no edit outside
  `world_lab/pieces/drilldown-history/` and `world_lab/test/drilldown-history.test.mjs`;
  (10) committed on the row branch with fresh quoted evidence in `GATES.md`.

DECIDED: no code change to history.mjs — the claim is refuted by run (12-entry, cap-12 serial
restores into a 5-cap receiver with no throw and the source cap applied), so fixing it would
mean changing nothing observable; instead pin both directions with tests and record the reason
in the README. Also decided: do **not** trim restored entries to the recorded cap — that would
add a behaviour the brief never asked for (class 11) and would change the piece the world
already builds on; the claim was about rejection, and there is none.