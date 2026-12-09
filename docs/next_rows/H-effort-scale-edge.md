## INTENT
Harden superleader/effort_scale.py against non-numeric, negative, and None effort values so a messy row rating cannot crash the ranking or produce a negative priority.

## OPEN ROWS
Tests superleader/effort_scale only; FILES are disjoint from every other row.

## DONE WHEN
- `tests/test_effort_scale_edge.py` passes under `python3 -m pytest -q` with cases for None, a negative number, and a string that is not a number.
- The new tests import superleader.effort_scale and assert a safe default, not a crash.

## FILES
- tests/test_effort_scale_edge.py (new)

## CHECK
`python3 -m pytest -q tests/test_effort_scale_edge.py`
