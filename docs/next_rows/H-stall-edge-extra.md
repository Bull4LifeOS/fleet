# H: extra edge cases for the stall counter

## INTENT
Add a second edge-case test file for `superleader/stall.py` covering missing rows, zero cycles and unusual counter values, so stall detection stays stable on messy input. The module already has base tests; this row deepens coverage without changing the module.

## OPEN ROWS
`superleader/stall.py` is also touched by its base brief in this set; this row adds tests only, so it does not change the module and cannot conflict with that row. Sibling H briefs touch other files and land in any order.

## DONE WHEN
- tests/test_stall_extra.py exists and passes on its own
- the extra cases cover missing rows and zero cycles without raising
- `python3 -m pytest -q tests/test_stall_extra.py tests/test_stall.py` passes

## FILES
- tests/test_stall_extra.py (new)

## CHECK
`python3 -m pytest -q tests/test_stall_extra.py tests/test_stall.py`