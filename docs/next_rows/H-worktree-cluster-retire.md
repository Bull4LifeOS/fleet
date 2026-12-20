## INTENT
Retire the dead worktree and webhook management cluster (worktree.py, worktree_changes.py, worktree_clean.py, worktree_prune.py, worktree_repair.py, worktree_stale.py, worktree_status.py, worktree_sweep.py, webhook.py, webhook_retry.py) which has no callers in burst/, study/, or .github/, as the live harness manages worktrees directly via git commands in burst/supervisor.py.

## OPEN ROWS
none: no open row touches these files

## DONE WHEN
- the modules superleader/worktree.py, superleader/worktree_changes.py, superleader/worktree_clean.py, superleader/worktree_prune.py, superleader/worktree_repair.py, superleader/worktree_stale.py, superleader/worktree_status.py, superleader/worktree_sweep.py, superleader/webhook.py, and superleader/webhook_retry.py are deleted along with their tests and retired_modules.txt entries
- python3 -m pytest -q passes for the entire test suite

## FILES
- superleader/worktree.py
- superleader/worktree_changes.py
- superleader/worktree_clean.py
- superleader/worktree_prune.py
- superleader/worktree_repair.py
- superleader/worktree_stale.py
- superleader/worktree_status.py
- superleader/worktree_sweep.py
- superleader/webhook.py
- superleader/webhook_retry.py
- tests/test_worktree.py
- tests/test_worktree_changes.py
- tests/test_worktree_clean.py
- tests/test_worktree_prune.py
- tests/test_worktree_repair.py
- tests/test_worktree_stale.py
- tests/test_worktree_status.py
- tests/test_worktree_sweep.py
- tests/test_webhook.py
- tests/test_webhook_retry.py
- tests/retired_modules.txt

## CHECK
python3 -m pytest -q tests/
