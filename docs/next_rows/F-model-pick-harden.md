## INTENT
Harden model_pick tests for edge cases and bad input so selecting winners never crashes on malformed candidates.

## OPEN ROWS
model_pick.py groups candidates by task kind and picks the best score per cost.

## DONE WHEN
- tests/test_model_pick_harden.py (new) covers empty candidates, ties and missing task kinds.
- tests/test_model_pick_harden.py (new) covers free-first ordering and deterministic tie breaks.
- `python3 -m pytest -q tests/test_model_pick_harden.py` passes.

## FILES
- tests/test_model_pick_harden.py (new)

## CHECK
python3 -m pytest -q tests/test_model_pick_harden.py
