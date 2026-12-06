# Run tests on a row branch and name failing test

INTENT: Run the test suite on a row's branch in its worktree, capture the result and extract the first failing test name, so a lander can send the branch back with a precise failure instead of a vague tests failed message. Uses subprocess and the standard library only.

OPEN ROWS: needs C-landing-queue (first C brief) for branch records; tests skip with pytest.importorskip if that module is absent.

DONE WHEN:
- tests/test_landing_runner.py covers pass, fail with named test and timeout handling in temp git repos
- missing landing_queue is skipped cleanly via pytest.importorskip

FILES: superleader/landing_runner.py (new), tests/test_landing_runner.py (new)

CHECK: python3 -m pytest -q tests/test_landing_runner.py
