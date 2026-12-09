# Harden superleader/land_gate.py: edge cases and bad input

## INTENT
Harden superleader/land_gate.py decide() against malformed note lists, wrong-typed notes, unicode evidence, and bad head shas so the gate never raises on lead or builder input and returns a clear hold verdict instead.

## OPEN ROWS
superleader/land_gate.py already implements the gate; tests/test_land_gate.py covers the happy path; no edge tests exist yet. Changes only land_gate.py and adds tests/test_land_gate_edge.py.

## DONE WHEN
- tests/test_land_gate_edge.py passes
- decide returns a hold verdict with a reason for None, empty and non-list input
- unicode and malformed READY notes do not raise
- python3 -m pytest -q tests/test_land_gate_edge.py tests/test_land_gate.py passes

## FILES
- superleader/land_gate.py (changed)
- tests/test_land_gate_edge.py (new)

## CHECK
`python3 -m pytest -q tests/test_land_gate_edge.py tests/test_land_gate.py`