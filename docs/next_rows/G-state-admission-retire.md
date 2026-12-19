## INTENT
Retire superleader/state_admission.py: it serves only superleader/routing.py, which is itself unused by the live harness, so its admission gate has no live caller.

## OPEN ROWS
none open in this worktree.

## DONE WHEN
- Delete superleader/state_admission.py, tests/test_state_admission.py and tests/test_sl_kit_k3_state_admission.py.
- Remove the import of state_admission from superleader/routing.py and make `_admitted_pin` return the pinned value directly.
- `python3 -m pytest -q` passes with the full suite green.

## FILES
- superleader/state_admission.py
- superleader/routing.py
- tests/test_state_admission.py
- tests/test_sl_kit_k3_state_admission.py

## CHECK
python -m pytest -q