# Runnable example for the worktree lifecycle

INTENT: Add `examples/howto_worktrees.py`, runnable as `python3 -m examples.howto_worktrees`, that uses only the standard library plus the shipped `superleader.worktree_status` and `superleader.worktree_prune` modules to walk one worktree through its life in a temp repository: create it, print a clean status, add an untracked scratch file and print the dirty status naming it, remove the scratch file, commit and merge the branch, print a prune dry run saying `would remove`, then apply the prune and print `removed`, exiting 0 with the temp directory cleaned up by a TemporaryDirectory context. Set a dummy local git identity inside the temp repository only, so the example needs no account and no network.

OPEN ROWS: `docs/WORKTREES.md` already exists with prose snippets that reimplement small helpers; this row adds a runnable version built on the shipped modules and changes no existing file. Other example rows touching `examples/` own their own files; this row owns only the two files below. The round-1 core listing brief `D-worktree-core` had not landed when this was written and this example must not depend on it.

DONE WHEN:
- `python3 -m examples.howto_worktrees` exits 0
- `python3 -m pytest -q tests/test_howto_worktrees.py` passes
- tests in `tests/test_howto_worktrees.py` run the example as a subprocess and check that stdout mentions clean and dirty statuses, the scratch file name, and both a would-remove prune line and a removed prune line, with no Traceback in stdout or stderr
- `python3 -m pytest -q` passes

FILES:
- examples/howto_worktrees.py (new)
- tests/test_howto_worktrees.py (new)

CHECK: `python3 -m pytest -q tests/test_howto_worktrees.py`
