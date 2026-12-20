# D-ledger-retire.md: retire the failed-approach ledger nothing consults

## INTENT
Retire superleader/ledger.py, the append-only JSONL ledger of refuted and kept approaches (Ledger.add / entries / do_not_repeat) meant to stop an agent retrying an approach that already failed. Nothing live consults it: burst/supervisor.py and study/worker.py never import it, superleader/cli.py has no ledger command, and no superleader/ module imports it; only its own six test files plus tests/test_paths.py and tests/test_review_8_14.py do. The live harness already keeps the record that matters: run_row returns one verdict per row, agent_loop tallies verdicts per seat, and cool() rests a refused door per key, so none of the measured gaps (47 % of seat-hours left a commit, 41 % went to no-change doors, a good turn's first write after a median 1560 s) is a missing do-not-repeat ledger. evals/cases/c02-reuse-lookup.json names superleader/ledger.py only as an existing path that its input brief calls "(new)", so this row retargets that input and its reference sentence to superleader/clean.py and keeps the reuse check executable.

## OPEN ROWS
- t_261220203355e7e9ac also edits tests/test_review_8_14.py (it retires ready_note's cases there); this row removes only the ledger import and its three ledger tests from that file, so the two edits touch different lines.

## DONE WHEN
- superleader/ledger.py and its six test files (tests/test_ledger.py, tests/test_ledger_edge.py, tests/test_git8_ledger_unicode_nfc_cycle496.py, tests/test_git11_ledger_min_overlap_huge_int_cycle497_1215.py, tests/test_git12_ledger_huge_int_cycle497.py, tests/test_git15_ledger_approach_type_confusion_cycle514_1215.py) are deleted, and `git grep -nE "superleader\.ledger\b|from \. import .*\bledger\b|import superleader\.ledger" -- superleader burst study .github` prints nothing.
- tests/test_paths.py drops ledger from its `from superleader import ...` line and removes only test_ledger_write_read_str_and_path and test_ledger_crlf_same_as_lf; `python3 -m pytest -q tests/test_paths.py` passes.
- tests/test_review_8_14.py drops ledger from its `from superleader import ...` line and removes only test_ledger_missing_and_empty_file, test_ledger_unicode_words_counted and test_ledger_bad_utf8_file_does_not_crash; `python3 -m pytest -q tests/test_review_8_14.py` passes.
- evals/cases/c02-reuse-lookup.json names superleader/clean.py instead of superleader/ledger.py in its input brief and its reference text; `python3 -m pytest -q tests/test_exam_c02_reuse_lookup.py` passes.
- tests/retired_modules.txt gains exactly one line, superleader/ledger.py, and `python3 -m pytest -q tests/` passes whole.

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
