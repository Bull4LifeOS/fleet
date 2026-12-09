INTENT: Harden superleader/cli.py argument parsing and bad input handling with new edge-case tests.

OPEN: superleader/cli.py exists and tests/test_cli.py exists; tests/test_cli_edge.py does not exist yet.

DONE WHEN:
- superleader/cli.py handles bad arguments without raising
- tests/test_cli_edge.py passes

FILES: superleader/cli.py, tests/test_cli_edge.py (new)

CHECK: python3 -m pytest tests/test_cli_edge.py -q