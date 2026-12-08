# Delete merged row branches after their worktrees go

## INTENT
Add `superleader/branch_prune.py` deleting local row branches whose commits are already in main so landed work stops leaving one stale branch per row behind, because `worktree_prune` removes merged worktrees but deliberately leaves their branches, and branches pile up across a burst with no safe cleanup path. The entry point mirrors `worktree_prune.prune`: `prune(root, main_branch="main", *, dry_run=False)` returns a result dataclass with `deleted`, `kept`, `skipped`, `errors`, `dry_run`, `root` and `main_branch` plus `to_dict`. Branches come from `git for-each-ref` over `refs/heads`; a branch is deleted only when it is not the main branch, is not checked out in any worktree (per `superleader/worktree.py` list records), is an ancestor of `main_branch`, and `git branch -d` accepts it. Only the safe `-d` delete is ever used, never `-D`; names starting with `-` are skipped defensively, and a non-repository root raises `ValueError` like its siblings.

## OPEN ROWS
Complements `superleader/worktree_prune.py` (merged worktrees) and `superleader/worktree.py` (`list_worktrees` branch records); a grep of superleader/ finds no branch deletion today. In dry-run mode merged branches are reported in `deleted` without being removed, matching `worktree_prune` semantics.

## DONE WHEN
- In a temp repo, a merged row branch is deleted, an unmerged branch and the main branch are kept, and a merged branch still checked out in a linked worktree is kept.
- `dry_run=True` reports the merged branch in `deleted` while the ref still exists afterwards; `python3 -m pytest -q` passes including tests/test_branch_prune.py.

## FILES
- superleader/branch_prune.py (new)
- tests/test_branch_prune.py (new)

## CHECK
`python3 -m pytest -q tests/test_branch_prune.py` then `python3 -m pytest -q`
