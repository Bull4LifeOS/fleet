# Verify on main after landing, with guarded rollback

## INTENT
Add `superleader/landing_verify.py` that re-runs the test suite on main immediately after a branch lands and rolls the merge back when the landed tree fails, because `landing_apply` merges code tested in its worktree while docs/howto/landing.md then asks a person to re-run pytest on main by hand as insurance, so a broken main can stand unnoticed until a later wake. The entry point is `verify_landed(repo, applied, queue=None, timeout=None, command=None)` taking a `landing_apply` result. It runs `landing_runner.run_tests` on the main checkout: a pass is `verified`. A failure rolls back only when `main_before_sha` is present, HEAD still equals `landed_sha` and `git status --porcelain` is empty; it then resets hard to `main_before_sha`, verifies HEAD, and updates the queue item for the row or branch to status `rolled_back` with `failing_test` and `reason` recorded. Any unmet precondition is `refused` and touches nothing; a result whose `applied` is not landed is refused before anything runs.

## OPEN ROWS
Builds on `superleader/landing_apply.py` result fields (`landed_sha`, `main_before_sha`, `row`, `branch`), `superleader/landing_runner.py` (`run_tests`, `failing_test`, `timed_out`) and `superleader/landing_queue.py` for the rolled_back record. Nothing today re-tests main after `apply_land` succeeds; the manual step lives only in docs/howto/landing.md.

## DONE WHEN
- A landed branch whose tests fail on main is rolled back: HEAD equals the pre-land sha again and the queue item reads status `rolled_back` with the failing test named.
- A landed branch whose tests pass on main stays `verified` with HEAD unchanged at the landed sha.
- A dirty main checkout or a HEAD that moved past the landed sha yields `refused`, with HEAD and queue untouched; `python3 -m pytest -q` passes including tests/test_landing_verify.py, using temp git repos only.

## FILES
- superleader/landing_verify.py (new)
- tests/test_landing_verify.py (new)

## CHECK
`python3 -m pytest -q tests/test_landing_verify.py` then `python3 -m pytest -q`
