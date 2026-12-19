## INTENT
Retire superleader/goal_contract.py: the hand-off goal contract checker has no caller in the live harness, and the live harness already does no goal-contract admission, so this acceptance checker is unused dead code.

## OPEN ROWS
none open in this worktree.

## DONE WHEN
- Delete superleader/goal_contract.py and tests/test_sl_kit_k8_goal_contract.py.
- Remove every import of goal_contract inside superleader/ (none expected) and the cli dispatch entry (none expected).
- `python3 -m pytest -q` passes with the full suite green.

## FILES
- superleader/goal_contract.py
- tests/test_sl_kit_k8_goal_contract.py

## CHECK
python -m pytest -q
