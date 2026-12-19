## INTENT
Retire superleader/worktree_status.py: it reports each git worktree clean or dirty by feeding `git status --porcelain` through superleader.clean's verdict with an inside-root guard, and the live harness already does the whole worktree job outside the kit - the engine hands every seat its own worktree before burst/supervisor.py runs (supervisor.py:5) and removes it after landing, and no `git worktree` command exists anywhere in burst/, study/ or .github/, so nothing needs per-worktree status plumbing and no measured seat-time gap (47% commit rate, 41% no-change doors, 1560 s first write) touches it. Its one kit importer, worktree_changes.py:22 (inside_root, hard: both import branches raise without this module), is deleted by the open H-worktree-changes-retire row, so this row lands after it; the example walkthrough test that runs the only other importer is deleted here with the module.

## OPEN ROWS
H-worktree-changes-retire (open, round 78) deletes superleader/worktree_changes.py, the only superleader/ file importing this module (worktree_changes.py:22); this row is built after that row lands, which itself becomes possible once this round's H-worktree-clean-retire has deleted tests/test_docs_worktrees.py (the snapshot test that also pins worktree_changes.py into existence). No open row touches superleader/worktree_status.py, its own test files or tests/test_howto_worktrees.py.

## DONE WHEN
- superleader/worktree_status.py, tests/test_worktree_status.py and tests/test_worktree_status_edge.py are deleted.
- tests/test_howto_worktrees.py is deleted: it runs `python -m examples.howto_worktrees` (tests/test_howto_worktrees.py:23), whose import line (examples/howto_worktrees.py:27) hard-imports this module and whose clean-then-dirty assertions are this module's verdicts, so it goes red the moment this module goes; examples/howto_worktrees.py stays untouched (outside this row's FILES) and nothing runs it once this test is gone. This row lands before H-worktree-prune-retire, whose module the same example imports.
- `grep -rn "worktree_status" superleader/` shows no live import once H-worktree-changes-retire has landed (worktree_changes.py:22 is the only one; worktree_sweep.py, which that round's own row deletes, imports worktree, changes, prune, repair and stale but not this module), and `python3 -m pytest -q` passes whole.

## FILES
- superleader/worktree_status.py (deleted)
- tests/test_worktree_status.py (deleted)
- tests/test_worktree_status_edge.py (deleted)
- tests/test_howto_worktrees.py (deleted)

## CHECK
python -m pytest -q tests/
