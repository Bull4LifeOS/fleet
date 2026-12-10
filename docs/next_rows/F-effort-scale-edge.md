## INTENT
Harden effort_scale tests for edge cases and bad input so scaling plans never crash on malformed rows.

## OPEN ROWS
effort_scale.py scales agent counts by task kind and a cap for planning work.

## DONE WHEN
- tests/test_effort_scale_edge.py (new) covers empty rows, unknown kinds and non-numeric caps.
- tests/test_effort_scale_edge.py (new) covers zero caps and duplicate rows deterministically.
- `python3 -m pytest -q tests/test_effort_scale_edge.py` passes.

## FILES
- tests/test_effort_scale_edge.py (new)

## CHECK
python3 -m pytest -q tests/test_effort_scale_edge.py
