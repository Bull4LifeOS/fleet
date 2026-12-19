## INTENT
Retire superleader/scope_lease.py: it has no caller anywhere in burst/, study/, .github/, superleader/ or cli dispatch, and the live harness serializes rows through board claims, so its path leases are unused.

## OPEN ROWS
none open in this worktree.

## DONE WHEN
- Delete superleader/scope_lease.py and tests/test_sl_kit_k7_scope_lease.py.
- Remove every import of scope_lease inside superleader/ (none expected) and the cli dispatch entry (none expected).
- `python3 -m pytest -q` passes with the full suite green.

## FILES
- superleader/scope_lease.py
- tests/test_sl_kit_k7_scope_lease.py

## CHECK
python -m pytest -q