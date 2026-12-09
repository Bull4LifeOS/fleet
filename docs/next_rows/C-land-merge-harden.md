## INTENT
Harden landing_merge tests so a conflict or a dirty main never silently becomes a clean merge into the row branch.

## OPEN ROWS
landing_process calls landing_merge before the tests; landing_branch records the pre-merge head for later recovery.

## DONE WHEN
- tests/test_landing_merge_harden.py (new) asserts a conflict returns status "conflict" with the conflicting files named.
- tests/test_landing_merge_harden.py (new) asserts merging into a dirty main is refused and the worktree stays clean.
- `python3 -m pytest -q tests/test_landing_merge_harden.py` passes.

## FILES
- tests/test_landing_merge_harden.py (new)

## CHECK
python3 -m pytest -q tests/test_landing_merge_harden.py
