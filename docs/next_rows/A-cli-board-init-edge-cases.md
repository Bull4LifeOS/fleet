# Hardening for cli board init edge cases

## INTENT
Add tests/test_cli_board_init_edge.py exercising superleader.cli board init with bad backends, missing values, unreadable paths and Windows-style db paths, so the init command's documented error handling and path normalisation are pinned without changing production code or touching the network.

## OPEN ROWS
superleader.cli already implements board init and tests/test_cli_board_init.py covers the happy path. This row adds a new edge test file only. It complements the existing hosted and sqlite config tests.

## DONE WHEN
- tests/test_cli_board_init_edge.py asserts an unknown backend still writes a hosted starter config and exits zero
- tests/test_cli_board_init_edge.py asserts missing --backend value and unknown flags exit non-zero with a usage message
- tests/test_cli_board_init_edge.py asserts a db path with backslashes is stored verbatim
- `python3 -m pytest -q tests/test_cli_board_init_edge.py` passes with standard library only and no network

## FILES
- tests/test_cli_board_init_edge.py (new)

## CHECK
`python3 -m pytest -q tests/test_cli_board_init_edge.py`
