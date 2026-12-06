# Fleet report command line

INTENT: Provide a command-line entry point that reads rows and events from files or a board, builds the report, and writes both outputs, so the fleet view can be generated without code.

OPEN ROWS: Builds on docs/next_rows/E-fleet-data.md, docs/next_rows/E-fleet-markdown.md, docs/next_rows/E-fleet-html.md and docs/next_rows/E-fleet-files.md; optional imports are guarded and tests skip missing pieces with pytest.importorskip.

DONE WHEN:
- tests/test_fleet_command.py passes
- running with --rows and --events writes both files and exits zero
- bad input prints a usage error and exits non-zero

FILES:
- superleader/fleet_command.py (new)
- tests/test_fleet_command.py (new)

CHECK: `python3 -m pytest tests/test_fleet_command.py -q`
