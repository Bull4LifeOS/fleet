# Harden superleader/verify_gate.py: edge cases and bad input

## INTENT
Harden superleader/verify_gate.py verdict against missing notes, wrong-typed rows, and malformed evidence so a gate check never raises on bad input and returns a clear hold verdict instead.

## OPEN ROWS
superleader/verify_gate.py already implements the gate; tests/test_verify_gate.py covers the happy path; no edge tests exist yet. Changes only verify_gate.py and adds tests/test_verify_gate_edge.py.

## DONE WHEN
- verdict returns a hold for None, empty and non-list notes
- wrong-typed rows and malformed evidence do not raise
- actor and author hints handle missing fields gracefully
- python3 -m pytest -q tests/test_verify_gate_edge.py tests/test_verify_gate.py passes

## FILES
- superleader/verify_gate.py (changed)
- tests/test_verify_gate_edge.py (new)

## CHECK
`python3 -m pytest -q tests/test_verify_gate_edge.py tests/test_verify_gate.py`