# H: edge tests for superleader/pass_ledger.py

## INTENT
Add a dedicated edge-case test file for superleader/pass_ledger.py covering missing files, malformed ledger records and unusual inputs, so pass tracking stays stable on messy input the same way other kit modules have dedicated edge suites. The module already survives bad input internally; this row deepens coverage without changing the module.

## OPEN ROWS
Changes only tests/test_pass_ledger_edge.py; superleader/pass_ledger.py is not modified, so base behaviour and tests/test_pass_ledger.py stay untouched and this row lands independently of the other H briefs. Sibling H briefs touch other files and land in any order.

## DONE WHEN
- tests/test_pass_ledger_edge.py exists and passes on its own
- the extra cases cover missing, empty and malformed input without raising
- unusual inputs (None, dicts, tuples, objects) are handled or skipped without crashing
- `python3 -m pytest -q tests/test_pass_ledger_edge.py tests/test_pass_ledger.py` passes, standard library only, with no network use

## FILES
- tests/test_pass_ledger_edge.py (new)

## CHECK
`python3 -m pytest -q tests/test_pass_ledger_edge.py tests/test_pass_ledger.py`