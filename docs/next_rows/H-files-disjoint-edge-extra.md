# H: extra edge cases for files_disjoint

## INTENT
Add a second edge-case test file for `superleader/files_disjoint.py` covering duplicate paths, case differences and malformed entries, so the disjoint check stays correct on unusual file lists. The module already has base tests; this row deepens coverage without changing the module.

## OPEN ROWS
`superleader/files_disjoint.py` is also touched by its base brief in this set; this row adds tests only, so it does not change the module and cannot conflict with that row. Sibling H briefs touch other files and land in any order.

## DONE WHEN
- tests/test_files_disjoint_extra.py exists and passes on its own
- the extra cases cover duplicate and malformed entries without raising
- `python3 -m pytest -q tests/test_files_disjoint_extra.py tests/test_files_disjoint.py` passes

## FILES
- tests/test_files_disjoint_extra.py (new)

## CHECK
`python3 -m pytest -q tests/test_files_disjoint_extra.py tests/test_files_disjoint.py`