## INTENT
Harden superleader/land_gate.py against a row missing required fields and a hostile board response so a bad row is refused, never landed or silently passed.

## OPEN ROWS
Tests superleader/land_gate only; FILES are disjoint from every other row.

## DONE WHEN
- `tests/test_land_gate_edge.py` passes under `python3 -m pytest -q` with cases for a row missing fields, a None payload, and an unreadable verdict.
- The new tests import superleader.land_gate and assert the gate refuses, not a crash.

## FILES
- tests/test_land_gate_edge.py (new)

## CHECK
`python3 -m pytest -q tests/test_land_gate_edge.py`
