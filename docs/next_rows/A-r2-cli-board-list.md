# CLI: board list and show commands

INTENT: Add `board list` and `board show ID` commands next to the landed `board init` so a user who owns a board can see its rows from the command line through the configured backend (sqlite, github or hosted, built by superleader.config.board_from) without writing Python, instead of the board only being inspectable through the status report or library calls.

OPEN ROWS: Builds on the landed board init command, config backend switch, board_factory, sqlite_board and github_board. No other round-2 brief lists superleader/cli.py; the other seven planner areas write briefs under their own letters only.

DONE WHEN:
- tests/test_cli_board_list.py seeds a sqlite board in a temp folder, runs `board list` with no --config against the .superleader/config.json written by board init, and the output contains the seeded row id, status and title, with --status and --assignee passed through to rows(); an empty board prints "no rows"
- tests/test_cli_board_list.py runs `board show ID` for a seeded row and the output contains its id, status and title, and `board show` for a missing id exits 2 with an error on stderr and no traceback
- `python3 -m pytest -q tests/test_cli_board_list.py` passes using only a local sqlite file, standard library only, and no network
- Existing board init tests still pass: `python3 -m pytest -q tests/test_cli_board_init.py`

FILES:
- superleader/cli.py (changed)
- tests/test_cli_board_list.py (new)

CHECK: `python3 -m pytest -q tests/test_cli_board_list.py`
