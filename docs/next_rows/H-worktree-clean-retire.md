## INTENT
Retire superleader/worktree_clean.py: it removes a worktree only after superleader.clean says it is clean, and the live harness already does the whole worktree job outside the kit - burst/supervisor.py:5 has every seat work "in its own git worktree of this repository", one the engine hands it before the loop starts and removes after landing, and no `git worktree` command exists anywhere in burst/, study/ or .github/ (only comments), so nothing needs a clean-gated remover and no measured seat-time gap (47% commit rate, 41% no-change doors, 1560 s first write) touches it. Its one kit importer, worktree_prune.py:46-52, is a guarded import whose documented fallback runs git directly, and this row also deletes the doc-snapshot test that pins this module's file into existence, which is what lets every open worktree-family retire row land green.

## OPEN ROWS
H-worktree-prune-retire (this round) later deletes worktree_prune.py, the one superleader/ file importing this module; this row lands FIRST in the family, because worktree_prune's guarded import falls back to git and its importorskip test skips. The open round-78 rows H-worktree-changes-retire, H-worktree-repair-retire and H-worktree-stale-retire are blocked today by tests/test_docs_worktrees.py:30, which asserts their modules' files exist; this row deletes that test, so those rows can land after it. No open row touches superleader/worktree_clean.py or its own test files.

## DONE WHEN
- superleader/worktree_clean.py, tests/test_worktree_clean.py and tests/test_worktree_clean_edge.py are deleted.
- tests/test_docs_worktrees.py is deleted: its WORKTREE_MODULES snapshot (line 19) asserts superleader/worktree_clean.py exists (line 30), so it cannot survive this row, and it equally names worktree_changes, worktree_repair, worktree_prune, worktree_stale and worktree_status, none of which any open row may delete while it lives. docs/howto/worktrees.md, docs/howto/cleanup-verdict.md and docs/WORKTREES.md stay untouched (no test pins them once tests/test_docs_worktrees.py is gone; outside this row's FILES) and go stale with the family.
- `grep -rn "worktree_clean" superleader/` shows no live import once H-worktree-prune-retire lands (worktree_prune.py:46-52 is the only one; worktree_stale.py names this module in its docstring only), and `python3 -m pytest -q` passes whole.

## FILES
- superleader/worktree_clean.py (deleted)
- tests/test_worktree_clean.py (deleted)
- tests/test_worktree_clean_edge.py (deleted)
- tests/test_docs_worktrees.py (deleted)

## CHECK
python -m pytest -q tests/
