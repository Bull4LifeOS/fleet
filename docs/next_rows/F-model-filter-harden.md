## INTENT
Harden model_filter tests for edge cases and bad input so constraint filtering never crashes on malformed candidates.

## OPEN ROWS
model_filter.py filters candidates by modality, context and cost constraints.

## DONE WHEN
- tests/test_model_filter_harden.py (new) covers missing modalities, bad context and non-numeric costs.
- tests/test_model_filter_harden.py (new) covers empty candidate lists and unknown task kinds.
- `python3 -m pytest -q tests/test_model_filter_harden.py` passes.

## FILES
- tests/test_model_filter_harden.py (new)

## CHECK
python3 -m pytest -q tests/test_model_filter_harden.py
