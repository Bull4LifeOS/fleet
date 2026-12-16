# STUDY note — row t_261216075230646b5c (SL-X, W-world-fix, asks-lane phone-review fix)

Written before the first code edit of this row (FIRST-GO). The kit's named door check
`tools/test_study_door.py` is absent in this checkout (measured `ls tools/test_study_door.py`
-> no such file, the same absence the landed piece records in its README), so per that house
precedent the note ships inside the deliverable, here in the piece folder. The operative checks
are the row CHECK, the full `node --test` suite, `python3 -m pytest -q` and the gates on
`GATES.md` (G11-G16); no claim is made that the named door test passes.

- **ASKS:** Fix exactly the defect a phone seat named in the landed asks-lane piece (fleet main
  52228980d286, row t_2612160446498f128e) and nothing else, so the piece stays what the world
  already builds on. The defect: a record with `state:''` (empty string) and `status:'done'`
  leaks into the OPEN lane — `pick()` returns the empty string as present, it normalizes to a
  missing word, and missing words bucket as open, so a closed ask is shown as open with
  `closed_count` 0. QUOTE: `const rawStateValue = pick(rec, ['state', 'status']);`
  (`asks-lane.mjs:204`). DONE WHEN: a node test in `world_lab/test/asks-lane.test.mjs` that fails
  on the old line and passes on the fix; every other test green; the piece README says in one
  line what was fixed. FILES: `world_lab/pieces/asks-lane/` and
  `world_lab/test/asks-lane.test.mjs` only.

- **BEST:** The root cause is `pick()`'s present-test `rec[k] != null` (`asks-lane.mjs:113-118`):
  a nullish check that lets an empty string stand in for a real word. The piece already states
  its own convention three times — state (`:205`, nullish or `''` reads null), id (`:214`,
  same), owner (`cleanOwner` `:126-130`, a trimmed-empty word reads null) — so a blank word is
  absent in this piece everywhere except inside `pick()`. Fix `pick()`'s present-test to skip a
  nullish or blank string, so the next key is read. That is the one-place fix at the quote's own
  reading; it also unmasks blank words at `pick`'s other three call sites (`answered_at` `:227`,
  timestamp words `:240`, text words `:261`), the same masking class, and it adds no new rule —
  it makes `pick` obey the rule the rest of the file already follows. No other module in the
  repo duplicates this reader (grep: no test outside `asks-lane.test.mjs` references the piece,
  and no other piece buckets records by a state word).

- **DATA:** Traced the defect on this checkout (2026-12-16) by reading `asks-lane.mjs`:
  `pick(['state','status'])` on `{state:'', status:'done'}` returns `''` (because `'' != null`
  is true); `rawState` becomes null via `:205`; the word `''` buckets `'open'` at `:208`; the
  record enters the lane and `closed_count` stays 0. Measured: no existing test pairs a blank
  state word with a real `status` (`asks-lane.test.mjs` uses state `'open'`/`'answered'`/
  `'closed'`/`'mystery'` and status `'todo'`/`'claimed'`), and no test passes an empty string
  for any picked word, so the fix breaks no existing assertion. Environment measured 2026-12-16:
  node v22.23.5, npm 10.9.9; `world_lab` has no runtime dependencies (package.json carries dev
  pins only); the python suite's last landed size was 6152 passed / 4 skipped / 868 xfailed.

- **PLAN:** (1) gates G11-G16 on the piece `GATES.md` (this row's ledger). (2) TDD: write the
  reproducing node tests first — one for the named leak (a blank state never masks a real
  status word: `state:''` + `status:'done'` reads closed; a blank state alone still reads open
  per the piece's DECIDED rule) and one for the same class on the timestamp words — run them
  and watch them RED on the current line. (3) Fix `pick()`'s present-test (skip nullish and
  blank strings), with the docstring saying what and why. (4) Rerun the piece test file green,
  then the row CHECK and the python suite. (5) README one line + History entry; evidence into
  `GATES.md`; commit only this row's files (never the unrelated pre-existing `opencode.json`
  modification).

- **DONE-10/10:** (1) the defect reproduces RED on the old line — G11. (2) the new tests pass
  on the fixed piece — G12. (3) the row CHECK green: `npm ci --ignore-scripts` then the full
  `node --test "test/*.test.mjs"` suite — G13. (4) `python3 -m pytest -q` green — G14. (5) the
  piece README carries the one-line fix note — G15. (6) no edit outside this row's FILES —
  G16. (7) committed on the row branch — G16's evidence lists the commit. The original build
  row's DONE-10/10 stands unchanged in the piece README.