# F: extra edge cases for models_dev parsing

## INTENT
Add a second edge-case test file for `superleader/models_dev.py` covering malformed provider entries, missing model fields and unusual key spellings, so flattening a real models.dev file never raises on bad input. The module already has base and edge tests; this row deepens coverage without changing the module.

## OPEN ROWS
`superleader/models_dev.py` is also touched by its base and edge briefs; this row adds tests only, so it does not change the module and cannot conflict with those rows. Sibling F briefs touch other files and land in any order.

## DONE WHEN
- tests/test_models_dev_extra.py exists and passes on its own
- the extra cases cover missing providers, empty model maps and non-dict entries without raising
- `python3 -m pytest -q tests/test_models_dev_extra.py tests/test_models_dev.py tests/test_models_dev_edge.py` passes

## FILES
- tests/test_models_dev_extra.py (new)

## CHECK
`python3 -m pytest -q tests/test_models_dev_extra.py tests/test_models_dev.py tests/test_models_dev_edge.py`