# H: extra edge cases for effort_scale

## INTENT
Add a second edge-case test file for `superleader/effort_scale.py` covering unusual task sizes, zero and negative inputs and boundary values, so effort scaling stays stable on messy input. The module already has base tests; this row deepens coverage without changing the module.

## OPEN ROWS
`superleader/effort_scale.py` is also touched by its base brief in this set; this row adds tests only, so it does not change the module and cannot conflict with that row. Sibling H briefs touch other files and land in any order.

## DONE WHEN
- tests/test_effort_scale_extra.py exists and passes on its own
- the extra cases cover zero, negative and boundary inputs without raising
- `python3 -m pytest -q tests/test_effort_scale_extra.py tests/test_effort_scale.py` passes

## FILES
- tests/test_effort_scale_extra.py (new)

## CHECK
`python3 -m pytest -q tests/test_effort_scale_extra.py tests/test_effort_scale.py`