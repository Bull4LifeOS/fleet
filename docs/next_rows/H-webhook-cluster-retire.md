# INTENT
This row retires the `webhook.py`, `webhook_retry.py`, `worktree.py`, `worktree_changes.py`, `worktree_clean.py`, `worktree_prune.py`, `worktree_repair.py`, `worktree_stale.py`, `worktree_status.py`, and `worktree_sweep.py` modules. These are unused kit modules.

# OPEN ROWS
none

# DONE WHEN
1. Deleted the listed modules and their associated tests.
2. Removed all imports from `superleader/`.
3. Updated `tests/retired_modules.txt`.
4. All tests in `tests/` pass.

# FILES
- superleader/webhook.py
- superleader/webhook_retry.py
- superleader/worktree.py
- superleader/worktree_changes.py
- superleader/worktree_clean.py
- superleader/worktree_prune.py
- superleader/worktree_repair.py
- superleader/worktree_stale.py
- superleader/worktree_status.py
- superleader/worktree_sweep.py
- tests/test_webhook.py
- tests/test_webhook_retry.py
- tests/test_worktree.py
- tests/test_worktree_changes.py
- tests/test_worktree_clean.py
- tests/test_worktree_prune.py
- tests/test_worktree_repair.py
- tests/test_worktree_stale.py
- tests/test_worktree_status.py
- tests/test_worktree_sweep.py
- tests/retired_modules.txt

# CHECK
python -m pytest -q tests/
