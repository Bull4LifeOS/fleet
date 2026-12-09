## INTENT
Add hardening tests for landing_runner.run_tests so a timeout or a nonzero exit names the failure instead of passing.

## OPEN ROWS
landing_decide consumes the test result; landing_process runs the runner inside the row worktree before deciding.

## DONE WHEN
- tests/test_landing_runner_harden.py (new) asserts a nonzero exit marks passed False and sets a failing_test name.
- tests/test_landing_runner_harden.py (new) asserts a timeout marks timed_out True and is treated as a failure.
- `python3 -m pytest -q tests/test_landing_runner_harden.py` passes.

## FILES
- tests/test_landing_runner_harden.py (new)

## CHECK
python3 -m pytest -q tests/test_landing_runner_harden.py
