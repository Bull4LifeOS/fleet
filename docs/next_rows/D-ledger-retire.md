# D-ledger-retire.md: retire the failed-approach ledger nothing consults

## INTENT
Retire superleader/ledger.py, the JSONL ledger of refuted approaches (Ledger.add / entries / do_not_repeat) whose purpose is to stop an agent retrying an approach that already failed. Nothing runs it: a census of fleet main found no caller for it in burst/, study/, .github/ or in superleader/cli.py's dispatch, and no superleader/ module imports it (git grep for `from . import ledger`, `superleader.ledger` and `import_module` returns only its own tests). The live harness already keeps its own record of what each seat tried and what came of it: burst/supervisor.py's run_row returns one verdict per row ('ready', 'red', 'nothing', 'cooling') and agent_loop tallies those verdicts (burst/supervisor.py:1398-1400), while a door that refused is cooled per key (cool at burst/supervisor.py:952) so a seat does not walk into it twice. None of the measured gaps - only 47 % of seat-hours left a commit, 41 % went to doors that ended with no change, a good turn's first write came after a median 1560 s - is a missing do-not-repeat ledger over approaches, so this module gains nothing by staying. Its only importers are its own tests plus two multi-module edge-case test files that also test other modules and keep them.

## OPEN ROWS
- No open row names superleader/ledger.py: the filed briefs in git history that carry the word "ledger" name rule_ledger, finding_ledger or pass_ledger, and the round-70 D pairs name lesson_packet and memory_pages, so nothing blocks this retire.
- tests/test_paths.py and tests/test_review_8_14.py import ledger next to other modules and hold ledger test functions; no filed brief touches either file, so this row's edits to them (dropping the ledger import and only the ledger test functions) stay disjoint from every open row. The other modules' tests in those two files are left untouched.

## DONE WHEN
- superleader/ledger.py is deleted and `git grep -n -E "superleader\.ledger\b|from \. import .*ledger\b|import superleader\.ledger" -- superleader burst study .github` prints nothing: no superleader/, burst/, study/ or .github/ file imported it before or after.
- Its own test files are deleted with it: tests/test_ledger.py, tests/test_ledger_edge.py, tests/test_git8_ledger_unicode_nfc_cycle496.py, tests/test_git11_ledger_min_overlap_huge_int_cycle497_1215.py, tests/test_git12_ledger_huge_int_cycle497.py, tests/test_git15_ledger_approach_type_confusion_cycle514_1215.py, and `git grep -l "import ledger" -- tests` then lists only tests/test_paths.py and tests/test_review_8_14.py (the two files edited below).
- tests/test_paths.py drops `ledger` from its `from superleader import clean, config, events, handoff, ledger` line and removes only test_ledger_write_read_str_and_path and test_ledger_crlf_same_as_lf; tests/test_review_8_14.py drops `ledger` from its import line and removes only test_ledger_missing_and_empty_file, test_ledger_unicode_words_counted and test_ledger_bad_utf8_file_does_not_crash. Every other test in both files (clean, config, events, handoff, pace, routing, ready_note, review) is unchanged and still passes.
- `python -m pytest -q` passes whole: after the deletions and the two edits no remaining test or module imports ledger, so no other file changes.

## FILES
- superleader/ledger.py (deleted)
- tests/test_ledger.py, tests/test_ledger_edge.py, tests/test_git8_ledger_unicode_nfc_cycle496.py, tests/test_git11_ledger_min_overlap_huge_int_cycle497_1215.py, tests/test_git12_ledger_huge_int_cycle497.py, tests/test_git15_ledger_approach_type_confusion_cycle514_1215.py (deleted)
- tests/test_paths.py (ledger import and its two ledger tests removed), tests/test_review_8_14.py (ledger import and its three ledger tests removed)

## CHECK
python -m pytest -q
