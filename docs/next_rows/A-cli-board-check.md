# CLI: board check command

## INTENT
Wire superleader.board_config_check into the CLI as `superleader board check` so a user can validate a board backend selection offline right after `superleader board init`, printing each problem and exiting non-zero when any exist.

## OPEN ROWS
board_config_check.problems already validates hosted, sqlite and github settings; cli._cmd_board currently only supports init, so the check is unreachable from the command line. The sibling area A briefs touch board_factory, board and sqlite_board, not cli.

## DONE WHEN
- `superleader board check` loads the config, runs problems, prints one problem per line and exits 1 when problems exist
- `superleader board check --config PATH` works and exits 0 for a valid sqlite config
- tests/test_cli_board_check.py passes

## FILES
- superleader/cli.py
- tests/test_cli_board_check.py (new)

## CHECK
`python3 -m pytest -q tests/test_cli_board_check.py` then `python3 -m pytest -q`