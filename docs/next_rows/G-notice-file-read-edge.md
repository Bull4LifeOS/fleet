# G: edge coverage for notice_file read_notices

## INTENT
Add a dedicated edge-case test file for reading notices back from a file in superleader/notice_file.py, covering missing files, empty files, malformed lines and mixed record shapes so read_notices degrades gracefully instead of raising. The module stays unchanged; this row adds tests only.

## OPEN ROWS
superleader/notice_file.py already has base tests and a writer edge file is planned separately. This row adds tests/test_notice_file_read_edge.py only and does not change the module, so it lands in any order with the other G briefs.

## DONE WHEN
- tests/test_notice_file_read_edge.py passes on its own
- missing, empty and malformed notice files return an empty or partial list without raising
- mixed record shapes and non-JSON lines are skipped or reported gracefully
- `python3 -m pytest -q tests/test_notice_file_read_edge.py tests/test_notice_file.py` passes

## FILES
- tests/test_notice_file_read_edge.py (new)

## CHECK
`python3 -m pytest -q tests/test_notice_file_read_edge.py tests/test_notice_file.py`