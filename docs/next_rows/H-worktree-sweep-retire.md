## INTENT
Retire superleader/worktree_sweep.py: it composes worktree_stale, worktree_repair, worktree_prune, worktree and worktree_changes into one cleanup report for the lead, and it has no caller in burst/, study/, .github/ or the cli dispatch; the live harness manages each row's worktree with raw git in run_row (burst/supervisor.py:1062-1064, git worktree remove --force then add), so the lead never asks for a cluster cleanup report. Nothing needs it.

## OPEN ROWS
none touches worktree_sweep.py's files. worktree_changes, worktree_repair and worktree_stale are imported only by worktree_sweep; their own retire rows (H-worktree-changes-retire, H-worktree-repair-retire, H-worktree-stale-retire) are filed with this one and built after it, so no surviving file imports a module already deleted. docs/howto/worktrees.md still names the cluster, but tests/test_docs_worktrees.py asserts only the doc text and no test asserts these modules exist.

## DONE WHEN
- Delete superleader/worktree_sweep.py and every test file listed in FILES.
- Remove every import of worktree_sweep inside superleader/ (none expected: nothing imports it) and the cli dispatch entry (none expected).
- `python3 -m pytest -q` passes with the full suite green.

## FILES
- superleader/worktree_sweep.py
- tests/test_worktree_sweep.py
- tests/test_worktree_sweep_subdir_cycle504.py

## CHECK
python -m pytest -q