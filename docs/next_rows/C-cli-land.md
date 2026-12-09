INTENT: add a `land` subcommand to cli.py that runs one landing pass over the queue using landing_process so a lead can land work from the command line without wiring modules by hand
OPEN: landing_process.py already runs merge, tests, decide and apply in one pass; cli.py has no landing command yet; cli.py changes belong to CLI rows only
DONE WHEN:
- tests/test_cli_land.py passes
- cli land runs landing_process.process_queue and prints counts
FILES: superleader/cli.py, tests/test_cli_land.py (new)
CHECK: python3 -m pytest tests/test_cli_land.py -q
