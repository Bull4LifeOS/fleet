INTENT: verify a landed row on main by rerunning its tests and confirming the row sha is an ancestor of main so a land is never reported on a broken main
OPEN ROWS: landing_apply.py lands and records sha; landing_runner.py runs tests in a worktree; no module reruns tests on main after landing; no landing_verify module exists
DONE WHEN:
- tests/test_landing_verify.py passes
- verifier refuses when tests fail or sha is not ancestor
FILES: superleader/landing_verify.py (new), tests/test_landing_verify.py (new)
CHECK: `python3 -m pytest tests/test_landing_verify.py -q`