# A-cli-edge-tests: pin CLI edge cases and error redaction

## INTENT
The CLI has happy-path tests but no dedicated edge suite, so malformed arguments, missing config
files, and token leakage in error output are not pinned against regressions. Add
`tests/test_cli_edge.py` to cover those edge cases and redaction rules without changing
`superleader/cli.py`, so setup mistakes fail loudly and never expose a board token.

## OPEN ROWS
`superleader/cli.py` is owned by CLI rows; this row adds tests only and does not edit it.
Sibling CLI rows (board list, board check, board init edge cases) may change `cli.py`, but
this test file is new and disjoint from their files. Existing `tests/test_cli.py` and
`tests/test_cli_board_init.py` cover the current command surface.

## DONE WHEN
- `tests/test_cli_edge.py` covers a missing config file, an unknown subcommand, and redacted token output.
- The new tests fail if an error message contains a configured token value.
- `python3 -m pytest tests/test_cli_edge.py -q` passes.
- `python3 -m pytest -q` stays green.

## FILES
- tests/test_cli_edge.py (new)

## CHECK
`python3 -m pytest tests/test_cli_edge.py -q`