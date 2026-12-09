INTENT: Add extra edge-case coverage for superleader/notify.py handling hostile inputs beyond the existing edge tests.

OPEN: superleader/notify.py exists and tests/test_notify_edge.py exists; additional hostile inputs still need dedicated coverage.

DONE WHEN:
- superleader/notify.py handles the extra hostile inputs without raising
- tests/test_notify_edge_extra.py passes

FILES: superleader/notify.py, tests/test_notify_edge_extra.py (new)

CHECK: python3 -m pytest tests/test_notify_edge_extra.py -q