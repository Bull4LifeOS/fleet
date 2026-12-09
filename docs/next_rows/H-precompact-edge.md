# H: edge tests for superleader/precompact.py

## INTENT
Add a dedicated edge-case test file for superleader/precompact.py covering missing state, malformed handoff data and unusual inputs, so the pre-compaction writer stays stable on messy input the same way other kit modules have dedicated edge suites. The module already survives bad input internally; this row deepens coverage without changing the module.

## OPEN ROWS
Changes only tests/test_precompact_edge.py; superleader/precompact.py is not modified, so base behaviour and tests/test_precompact.py stay untouched and this row lands independently of the other H briefs. Sibling H briefs touch other files and land in any order.

## DONE WHEN
- tests/test_precompact_edge.py exists and passes on its own
- the extra cases cover missing, empty and malformed input without raising
- unusual inputs (None, dicts, tuples, objects) are handled or skipped without crashing
- `python3 -m pytest -q tests/test_precompact_edge.py tests/test_precompact.py` passes, standard library only, with no network use

## FILES
- tests/test_precompact_edge.py (new)

## CHECK
`python3 -m pytest -q tests/test_precompact_edge.py tests/test_precompact.py`