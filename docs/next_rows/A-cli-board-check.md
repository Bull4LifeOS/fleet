INTENT: add a `board check` subcommand to the CLI that loads settings, runs board_config_check.problems, and prints each problem so users catch board config typos before a wake.
OPEN ROWS: board_config_check.py already implements problems(); cli.py has board init but no check; config.load and board_from exist. Only this row changes cli.py.
DONE WHEN:
- `superleader board check` prints problems for a bad sqlite/github/hosted config
- `superleader board check` prints nothing and exits 0 for a valid config
- tests/test_cli_board_check.py passes
FILES: superleader/cli.py, tests/test_cli_board_check.py (new)
CHECK: python3 -m pytest tests/test_cli_board_check.py -q
