# D-ledger-retire.md: retire the failed-approach ledger nothing consults

## INTENT
Retire superleader/ledger.py, the JSONL ledger of refuted approaches (Ledger.add / entries / do_not_repeat) whose purpose is to stop an agent retrying an approach that already failed. Nothing runs it: no caller in burst/, study/, .github/ or superleader/cli.py's dispatch, and no superleader/ module imports it (only its own tests plus tests/test_paths.py and tests/test_review_8_14.py). The live harness already keeps its own record of what each seat tried: run_row returns one verdict per row and agent_loop tallies verdicts per seat, while a refused door is cooled per key by cool() so a seat does not walk into it twice. None of the measured gaps (47 % of seat-hours left a commit, 41 % went to no-change doors, a good turn's first write after a median 1560 s) is a missing do-not-repeat ledger over approaches. The eval case c02-reuse-lookup names the path superleader/ledger.py as an already-existing file; this row retargets that case to superleader/clean.py so the exam keeps its (new)-claim check.

## OPEN ROWS
none (no open row names superleader/ledger.py on main; RUNNER-HOUR-CUT names neither run_row nor run_agent).

## DONE WHEN
- superleader/ledger.py is deleted and `git grep -nE "superleader\.ledger\b|from \. import .*ledger\b|import superleader\.ledger" -- superleader burst study .github` prints nothing.
- Its own test files are deleted: tests/test_ledger.py, tests/test_ledger_edge.py, tests/test_git8_ledger_unicode_nfc_cycle496.py, tests/test_git11_ledger_min_overlap_huge_int_cycle497_1215.py, tests/test_git12_ledger_huge_int_cycle497.py, tests/test_git15_ledger_approach_type_confusion_cycle514_1215.py.
- tests/test_paths.py drops `ledger` from its `from superleader import clean, config, events, handoff, ledger` line and removes only test_ledger_write_read_str_and_path and test_ledger_crlf_same_as_lf; tests/test_review_8_14.py drops `ledger` from its `from superleader import routing, ledger, clean, ready_note` line and removes only test_ledger_missing_and_empty_file, test_ledger_unicode_words_counted and test_ledger_bad_utf8_file_does_not_crash. Every other test in both files is unchanged and passes.
- evals/cases/c02-reuse-lookup.json is edited to name superleader/clean.py (an existing module) instead of superleader/ledger.py in its FILES input, so the (new)-claim check still has an existing path to refuse.
- tests/retired_modules.txt gains one line `superleader/ledger.py`.
- `python3 -m pytest -q tests/` passes whole.

## FILES
- superleader/ledger.py (deleted)
- tests/test_ledger.py (deleted)
- tests/test_ledger_edge.py (deleted)
- tests/test_git8_ledger_unicode_nfc_cycle496.py (deleted)
- tests/test_git11_ledger_min_overlap_huge_int_cycle497_1215.py (deleted)
- tests/test_git12_ledger_huge_int_cycle497.py (deleted)
- tests/test_git15_ledger_approach_type_confusion_cycle514_1215.py (deleted)
- tests/test_paths.py (edited)
- tests/test_review_8_14.py (edited)
- evals/cases/c02-reuse-lookup.json (edited)
- tests/retired_modules.txt (edited)

## CHECK
python3 -m pytest -q tests/
