# CLI: worktrees status and prune

INTENT: Add a `worktrees` command to `superleader/cli.py` that delegates to the existing `superleader.worktree_status` scan and `superleader.worktree_prune` prune functions, so a lead can check fleet worktree health and preview or apply merged-branch pruning from the one kit command line with no Python written by hand. `worktrees status [--root PATH]` prints `<path> clean` or `<path> dirty <n> untracked` per worktree (root defaults to `.`); `worktrees prune [--root PATH] [--main BRANCH]` prints `<would-remove|removed|kept|skipped> <path>` lines, previews unless `--apply` is given, and prints prune errors to stderr. Standard library only and no network.

OPEN ROWS: Builds only on `superleader/worktree_status.py` and `superleader/worktree_prune.py`, which already exist, and changes neither of them. The round-1 core listing brief `D-worktree-core` had not landed when this was written; this row must not create that module.

DONE WHEN:
- `python3 -m pytest -q tests/test_cli_worktrees.py` passes
- tests in `tests/test_cli_worktrees.py` cover status on a temp repository: a clean worktree prints its path with `clean`, and after an untracked file is added the same worktree prints `dirty`
- tests in `tests/test_cli_worktrees.py` cover prune on a temp repository: without `--apply` a merged worktree prints `would-remove` and still exists, with `--apply` it prints `removed` and is gone, and an unmerged worktree is kept either way
- tests in `tests/test_cli_worktrees.py` cover usage errors: an unknown worktrees subcommand and a missing `--root` value each return exit code 2
- `python3 -m superleader --help` prints `worktrees`
- `python3 -m pytest -q` passes

FILES:
- superleader/cli.py
- tests/test_cli_worktrees.py (new)

CHECK: `python3 -m pytest -q tests/test_cli_worktrees.py`
