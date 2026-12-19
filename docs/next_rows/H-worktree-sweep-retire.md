## INTENT
Retire superleader/worktree_sweep.py: it has no caller anywhere in burst/, study/, .github/, superleader/ or cli dispatch, and the live harness cleans worktrees directly during each run.

## OPEN ROWS
none open in this worktree.

## DONE WHEN
- Delete superleader/worktree_sweep.py, tests/test_worktree_sweep.py and tests/test_worktree_sweep_subdir_cycle504.py.
- Remove every import of worktree_sweep inside superleader/ (none expected) and the cli dispatch entry (none expected).
- `python3 -m pytest -q` passes with the full suite green.

## FILES
- superleader/worktree_sweep.py
- tests/test_worktree_sweep.py
- tests/test_worktree_sweep_subdir_cycle504.py

## CHECK
python -m pytest -q