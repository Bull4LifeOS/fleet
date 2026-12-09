# CLI: board check command

## INTENT
Add a `board check` subcommand to superleader.cli that runs superleader.board_config_check.problems against loaded settings and prints each problem, exiting non-zero when any problem is found, so a user validates a board init result offline before the first wake and catches typos in backend, repo, owner or db path early.

## OPEN ROWS
superleader.board_config_check and superleader.config already exist; the CLI already implements `board init`. This row extends cli.py with a new subcommand and a new test file. The title starts with CLI so the single-writer rule for cli.py is respected.

## DONE WHEN
- `superleader board check` loads settings from --config or the default path and prints one problem per line for invalid settings
- `superleader board check` prints nothing and exits zero when settings are valid for sqlite, github and hosted backends
- tests/test_cli_board_check.py covers a valid sqlite init and an invalid github selection missing its repo
- `python3 -m pytest -q tests/test_cli_board_check.py` passes with standard library only and no network

## FILES
- superleader/cli.py
- tests/test_cli_board_check.py (new)

## CHECK
`python3 -m pytest -q tests/test_cli_board_check.py`
