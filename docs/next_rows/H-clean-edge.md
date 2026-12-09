# H: edge tests for superleader/clean.py

## INTENT
Add a dedicated edge-case test file for superleader/clean.py covering missing paths, malformed entries and unusual inputs, so the clean checks stay stable on messy input the same way other kit modules have dedicated edge suites. The module already survives bad input internally; this row deepens coverage without changing the module.

## OPEN ROWS
Changes only tests/test_clean_edge.py; superleader/clean.py is not modified, so base behaviour and tests/test_clean.py stay untouched and this row lands independently of the other H briefs. Sibling H briefs touch other files and land in any order.

## DONE WHEN
- tests/test_clean_edge.py exists and passes on its own
- the extra cases cover missing, empty and malformed input without raising
- unusual inputs (None, dicts, tuples, objects) are handled or skipped without crashing
- `python3 -m pytest -q tests/test_clean_edge.py tests/test_clean.py` passes, standard library only, with no network use

## FILES
- tests/test_clean_edge.py (new)

## CHECK
`python3 -m pytest -q tests/test_clean_edge.py tests/test_clean.py`
