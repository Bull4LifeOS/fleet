# G: extra edge cases for the notice payload builder

## INTENT
Add a second edge-case test file for `superleader/notice.py` covering payload building with empty text, unusual field types and repeated calls, so the notice builder stays stable and idempotent on messy input. The module already has base and edge tests; this row deepens coverage without changing the module.

## OPEN ROWS
`superleader/notice.py` is also touched by the redaction and payload briefs in this set; this row adds tests only, so it does not change the module and cannot conflict with those rows. Sibling G briefs touch other files and land in any order.

## DONE WHEN
- tests/test_notice_extra.py exists and passes on its own
- the extra cases cover empty and whitespace text, non-string fields and repeated builds without raising
- `python3 -m pytest -q tests/test_notice_extra.py tests/test_notice.py tests/test_notice_edge.py` passes

## FILES
- tests/test_notice_extra.py (new)

## CHECK
`python3 -m pytest -q tests/test_notice_extra.py tests/test_notice.py tests/test_notice_edge.py`