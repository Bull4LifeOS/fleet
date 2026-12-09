## INTENT
Add an integration test wiring clean.verdict into the worktree prune and sweep so dirty trees are always kept.

## OPEN ROWS
clean.py is the single dirty verdict; worktree_prune and worktree_clean call it before any removal step.

## DONE WHEN
- tests/test_clean_wiring.py (new) asserts prune keeps a tree that clean.verdict marks dirty even when git looks clean.
- tests/test_clean_wiring.py (new) asserts the sweep preview lists the dirty tree and removes only clean merged ones.
- `python3 -m pytest -q tests/test_clean_wiring.py` passes.

## FILES
- tests/test_clean_wiring.py (new)

## CHECK
python3 -m pytest -q tests/test_clean_wiring.py
