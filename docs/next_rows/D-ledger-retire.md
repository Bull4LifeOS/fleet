# D-ledger-retire.md: retire the failed-approach ledger nothing consults

## INTENT
Retire superleader/ledger.py, the JSONL ledger of refuted approaches (Ledger.add /
entries / do_not_repeat) whose purpose is to stop an agent retrying an approach that
already failed. Nothing runs it: a census of fleet main found no caller for it in
burst/, study/, .github/ or in superleader/cli.py's dispatch (the cli imports loop and
meter but not ledger), and no superleader/ module imports it (git grep for
superleader.ledger, `from . import ledger` and `import ledger` returns only its own
tests plus tests/test_paths.py and tests/test_review_8_14.py). The live harness already
keeps its own record of what each seat tried and what came of it: run_row returns one
verdict per row ('cut' at burst/supervisor.py:1322, 'nothing' at :1350) and agent_loop
tallies those verdicts per seat (burst/supervisor.py:1492), while a door that refused
is cooled per key by cool() (burst/supervisor.py:1074) so a seat does not walk into it
twice. None of the measured gaps - only 47 % of seat-hours left a commit, 41 % went
to doors that ended with no change, a good turn's first write came after a median 1560 s -
is a missing do-not-repeat ledger over approaches: the dead doors are provider
refusals that cool() already rests, not absent lessons, so the module gains nothing
by staying.

## OPEN ROWS
- The board is not readable from this worktree (no .superleader config on disk, gh is
  not authenticated), the same situation rounds 86, 90 and 97 recorded. This row
  re-files the ledger retire so a dropped brief still yields a row; if an open row
  already names superleader/ledger.py, the feeder's FILES-disjointness rule drops this
  brief as a duplicate and no second row is made.
- Its only importers beyond its own tests are tests/test_paths.py (import line :4) and
  tests/test_review_8_14.py (import line :3), which import ledger next to other
  modules; no filed row I can read touches either file, so this row's edits to them
  stay disjoint.
- RUNNER-HOUR-CUT (open, a lead seat on burst/supervisor.py) names neither run_row nor
  run_agent; this row deletes a leaf module and its tests only.
- E-model-score-retire (round 70, fed 12-19, feed 32535e18) names model_score.py and
  models_dev.py only; disjoint.

## DONE WHEN
- superleader/ledger.py is deleted and `git grep -nE "superleader\.ledger\b|from \. import .*ledger\b|import superleader\.ledger" -- superleader burst study .github` prints nothing.
- Its own test files are deleted: tests/test_ledger.py, tests/test_ledger_edge.py,
  tests/test_git8_ledger_unicode_nfc_cycle496.py, tests/test_git11_ledger_min_overlap_huge_int_cycle497_1215.py,
  tests/test_git12_ledger_huge_int_cycle497.py, tests/test_git15_ledger_approach_type_confusion_cycle514_1215.py.
- tests/test_paths.py drops `ledger` from its `from superleader import clean, config, events, handoff, ledger` line
  and removes only test_ledger_write_read_str_and_path and test_ledger_crlf_same_as_lf; tests/test_review_8_14.py drops
  `ledger` from its `from superleader import routing, ledger, clean, ready_note, review` line and removes only
  test_ledger_missing_and_empty_file, test_ledger_unicode_words_counted and test_ledger_bad_utf8_file_does_not_crash.
  Every other test in both files is unchanged and passes.
- tests/retired_modules.txt gains one line `superleader/ledger.py`.
- `python -m pytest -q` passes whole.

## FILES
- superleader/ledger.py (deleted)
- tests/test_ledger.py, tests/test_ledger_edge.py, tests/test_git8_ledger_unicode_nfc_cycle496.py,
  tests/test_git11_ledger_min_overlap_huge_int_cycle497_1215.py, tests/test_git12_ledger_huge_int_cycle497.py,
  tests/test_git15_ledger_approach_type_confusion_cycle514_1215.py (deleted)
- tests/test_paths.py, tests/test_review_8_14.py (edited)
- tests/retired_modules.txt (edited)

## CHECK
python -m pytest -q