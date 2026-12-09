# CLI: board list rows from the configured board

INTENT: add a `board list` subcommand to superleader/cli.py that builds the configured board and prints its rows, so a user can inspect a backend without writing Python, matching the read side of the five-call contract from the command line.

OPEN ROWS: superleader/cli.py already implements `board init` and `status --board`; superleader/board_factory.py and superleader/config.py build and switch backends; no command currently lists raw rows; tests/test_cli_board_init.py covers board init.

DONE WHEN:
- tests/test_cli_board_list.py passes
- `superleader board list` against a sqlite backend prints one line per row
- python3 -m pytest -q passes

FILES: superleader/cli.py, tests/test_cli_board_list.py (new)
CHECK: python3 -m pytest tests/test_cli_board_list.py -q
