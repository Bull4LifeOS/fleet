## INTENT
Harden superleader/verify_gate.py against a refused payload, a None input, and a malformed evidence blob so a check that lacks its own output is refused, never passed.

## OPEN ROWS
Tests superleader/verify_gate only; FILES are disjoint from every other row.

## DONE WHEN
- `tests/test_verify_gate_edge.py` passes under `python3 -m pytest -q` with cases for a refused verdict, a None payload, and unreadable evidence.
- The new tests import superleader.verify_gate and assert refusal, not a crash.

## FILES
- tests/test_verify_gate_edge.py (new)

## CHECK
`python3 -m pytest -q tests/test_verify_gate_edge.py`
