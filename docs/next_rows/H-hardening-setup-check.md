INTENT: Harden superleader/setup_check.py against malformed files, roots and settings with new edge-case tests.

OPEN: superleader/setup_check.py exists and tests/test_setup_check.py exists; tests/test_setup_check_edge.py does not exist yet.

DONE WHEN:
- superleader/setup_check.py handles malformed input without raising
- tests/test_setup_check_edge.py passes

FILES: superleader/setup_check.py, tests/test_setup_check_edge.py (new)

CHECK: python3 -m pytest tests/test_setup_check_edge.py -q