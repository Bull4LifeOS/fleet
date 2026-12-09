# Harden verify_gate.py: edge cases and bad input

## INTENT
Add edge-case tests for `superleader/verify_gate.py` covering missing checks, bad statuses, unicode evidence, empty results and malformed inputs, so the verify gate never raises and returns a clear hold verdict on messy data.

## OPEN ROWS
`superleader/verify_gate.py` already implements the gate and `tests/test_verify_gate.py` covers the happy paths. No other row touches verify_gate now.

## DONE WHEN
- `tests/test_verify_gate_edge.py` passes, covering missing checks, bad statuses, unicode evidence, empty results and malformed inputs
- the gate returns a clear hold verdict and no input raises
- `python3 -m pytest -q` stays green with the standard library only

## FILES
- tests/test_verify_gate_edge.py (new)

## CHECK
`python3 -m pytest -q tests/test_verify_gate_edge.py tests/test_verify_gate.py` then `python3 -m pytest -q`