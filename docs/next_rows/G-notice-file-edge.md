INTENT: Harden superleader/notice_file.py against malformed input, bad paths and edge cases with new tests.

OPEN: superleader/notice_file.py exists and tests/test_notice_file.py exists; tests/test_notice_file_edge.py does not exist yet.

DONE WHEN:
- superleader/notice_file.py handles bad input without raising
- tests/test_notice_file_edge.py passes

FILES: superleader/notice_file.py, tests/test_notice_file_edge.py (new)

CHECK: python3 -m pytest tests/test_notice_file_edge.py -q