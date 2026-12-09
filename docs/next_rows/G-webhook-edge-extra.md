INTENT: Add extra edge-case coverage for superleader/webhook.py handling hostile payload and url inputs beyond existing tests.

OPEN: superleader/webhook.py exists and tests/test_webhook_edge.py exists; additional hostile inputs still need dedicated coverage.

DONE WHEN:
- superleader/webhook.py handles the extra hostile inputs without raising
- tests/test_webhook_edge_extra.py passes

FILES: superleader/webhook.py, tests/test_webhook_edge_extra.py (new)

CHECK: python3 -m pytest tests/test_webhook_edge_extra.py -q