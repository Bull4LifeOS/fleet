# Harden superleader/land_gate.py: malformed notes and bad input

## INTENT
Harden superleader/land_gate.py against malformed note lists, missing SHAs, and wrong-typed inputs so the gate returns a hold verdict with a reason instead of raising, matching the edge coverage given to sibling landing modules.

## OPEN ROWS
superleader/land_gate.py turns SEEN, READY and FIX notes into a land or hold verdict; tests/test_land_gate.py covers the happy path; no edge tests exist yet. Changes only land_gate.py and adds tests/test_land_gate_edge.py.

## DONE WHEN
- malformed notes, missing SHAs, and wrong-typed note lists yield a hold verdict instead of raising
- a note list containing None, numbers, or objects is handled without crashing
- `python3 -m pytest -q tests/test_land_gate_edge.py tests/test_land_gate.py` passes, standard library only

## FILES
- superleader/land_gate.py (changed)
- tests/test_land_gate_edge.py (new)

## CHECK
`python3 -m pytest -q tests/test_land_gate_edge.py tests/test_land_gate.py`