# Harden superleader/verify_gate.py: malformed evidence and bad input

## INTENT
Harden superleader/verify_gate.py against malformed evidence, missing SHAs, and wrong-typed inputs so verification yields a hold with a reason instead of raising, matching the edge coverage given to sibling landing modules.

## OPEN ROWS
superleader/verify_gate.py checks evidence before a row can land; tests/test_verify_gate.py covers the happy path; no edge tests exist yet. Changes only verify_gate.py and adds tests/test_verify_gate_edge.py.

## DONE WHEN
- malformed evidence, missing SHAs, and wrong-typed inputs yield a hold verdict instead of raising
- None, numbers, and objects in evidence are handled without crashing
- `python3 -m pytest -q tests/test_verify_gate_edge.py tests/test_verify_gate.py` passes, standard library only

## FILES
- superleader/verify_gate.py (changed)
- tests/test_verify_gate_edge.py (new)

## CHECK
`python3 -m pytest -q tests/test_verify_gate_edge.py tests/test_verify_gate.py`