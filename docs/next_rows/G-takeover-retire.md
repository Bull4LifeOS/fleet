## INTENT
Retire superleader/takeover.py: it has no caller anywhere in burst/, study/, .github/, superleader/ or cli dispatch, and the live harness does not perform typed handoffs.

## OPEN ROWS
none open in this worktree.

## DONE WHEN
- Delete superleader/takeover.py and tests/test_sl_kit_k11_takeover.py.
- Remove every import of takeover inside superleader/ (none expected) and the cli dispatch entry (none expected).
- `python3 -m pytest -q` passes with the full suite green.

## FILES
- superleader/takeover.py
- tests/test_sl_kit_k11_takeover.py

## CHECK
python -m pytest -q