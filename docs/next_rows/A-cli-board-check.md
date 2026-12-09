# CLI: board config check command

## INTENT
Wire superleader.board_config_check into the command line so a user can validate board backend settings offline right after `superleader board init`, before the first wake, instead of discovering a typo from a silent fallback or a failed backend call. Add a `board check` subcommand that loads settings, reads the environment, prints each problem, and exits non-zero when any exist.

## OPEN ROWS
Touches superleader/cli.py only among shared code; board_config_check.py is read as-is. Other planners' briefs own disjoint files. No other row changes cli.py at the same time.

## DONE WHEN
- `python3 -m superleader board check` loads settings, prints each problem from board_config_check.problems, and exits 0 when clean or 1 when problems exist.
- tests/test_cli_board_check.py covers missing settings, bad backend names, missing sqlite path, missing github owner/repo, and a clean hosted config.

## FILES
- superleader/cli.py
- tests/test_cli_board_check.py (new)

## CHECK
`python3 -m pytest -q tests/test_cli_board_check.py`