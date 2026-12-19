## INTENT
Retire superleader/worktree_prune.py: it removes worktrees whose branch merged into main, after a clean check and an inside-root guard that never follows a link out of the tree, and the live harness already does the removal job outside the kit - the engine hands every row its own worktree (burst/supervisor.py:5) and removes it after landing, only the current rows' worktree folders remaining on the live host, and no `git worktree` command exists anywhere in burst/, study/ or .github/, so nothing needs merged-worktree pruning and no measured seat-time gap (47% commit rate, 41% no-change doors, 1560 s first write) touches it. Its one kit importer, worktree_sweep.py:26, is deleted by the open H-worktree-sweep-retire row; branch_prune.py names this module in docstrings only and imports only worktree (branch_prune.py:33), so after that row lands no superleader/ file imports it.

## OPEN ROWS
H-worktree-sweep-retire (open, round 78) deletes superleader/worktree_sweep.py, the only superleader/ file importing this module (worktree_sweep.py:26); this row is built after it lands. This round's H-worktree-clean-retire lands first (it deletes tests/test_docs_worktrees.py, whose snapshot also pins this module's file into existence), and this round's H-worktree-status-retire lands before this row (it deletes tests/test_howto_worktrees.py, whose example run imports this module too, examples/howto_worktrees.py:27). No open row touches superleader/worktree_prune.py or its own test files.

## DONE WHEN
- superleader/worktree_prune.py, tests/test_worktree_prune.py and tests/test_worktree_prune_edge.py are deleted (the importorskip of superleader.worktree_clean in test_worktree_prune.py:202 dies with them; worktree_clean is gone before this row anyway).
- `grep -rn "import worktree_prune" superleader/` is empty once H-worktree-sweep-retire has landed (worktree_sweep.py is its only kit importer; worktree_stale.py, deleted by its own open row, names this module in its docstring only), and `python3 -m pytest -q` passes whole.

## FILES
- superleader/worktree_prune.py (deleted)
- tests/test_worktree_prune.py (deleted)
- tests/test_worktree_prune_edge.py (deleted)

## CHECK
python -m pytest -q tests/
