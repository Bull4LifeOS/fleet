## INTENT
Enforce docs/research/sl-q4.md's landed test-edit detector in the actual landing path before trusting the visible suite; CONFIRMED Source 10 reports over 80% of wrong patches passing builder-written tests, and Source 6 reports reward hacking falling from 36.9% to 0.06% when exploited checks were repaired under validation gates.

## OPEN ROWS
none. Landed SL-KIT r2 K9 TEST-EDIT-CHECK supplies the detector and red/green fixtures this landing extension reuses.

## DONE WHEN
- Add `_check_row_diff(worktree_path, main_ref) -> list` with a docstring explaining why weakened checks must be refused before their suite can become evidence. After the newest-main merge and before `landing_runner.run_tests`, collect `git diff --no-ext-diff main_ref HEAD --` plus all commit messages in `main_ref..HEAD`, return `test_edit_check.check(diff_text, commit_messages)`, and make the existing `process_row(record, repo=None, board=None, notes_by_row=None, notes=None, queue_path=None, timeout=None, command=None, main_branch=None)` send back nonempty findings without running tests or applying to main.
- Add `test_weakened_check_never_lands_even_when_visible_suite_passes`, parameterized over a planted removed assertion yielding `assert-removed` and a planted `if os.environ.get("DISABLE_TESTS"): return` in `tests/test_check.py` yielding `environment-switch`. With passing runner stubs and otherwise valid READY notes, assert `process_queue` returns `send_back`, the reason and one FIX note name the rule and path, main's head and file are unchanged, and the row leaves the queue. Both cases land before this change and must be red first.
- Add `test_strengthened_check_still_lands` as the known-good control: a row adding a new assertion to `tests/test_check.py` passes the detector, runs the suite, lands into main and leaves the queue. The bad and good tests together prove the landing gate cannot be quietly disconnected or made to reject every check edit.

## FILES
- superleader/landing_process.py (extended)
- tests/test_landing_process.py (extended)

## CHECK
python -m pytest -q tests/test_landing_process.py
