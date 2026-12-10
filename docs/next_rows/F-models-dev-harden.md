## INTENT
Harden models_dev tests for edge cases and bad input so malformed api.json shapes never crash parsing.

## OPEN ROWS
models_dev.py flattens models.dev api.json into flat records with costs and limits.

## DONE WHEN
- tests/test_models_dev_harden.py (new) covers missing providers, bad costs and non-dict models without raising.
- tests/test_models_dev_harden.py (new) covers windows paths and bytes input deterministically.
- `python3 -m pytest -q tests/test_models_dev_harden.py` passes.

## FILES
- tests/test_models_dev_harden.py (new)

## CHECK
python3 -m pytest -q tests/test_models_dev_harden.py
