# A-board-check-doc: show the offline board check to a new user

## INTENT
`superleader.board_config_check` already finds a bad backend name or a missing
GitHub token name before the first wake, but no page tells a new user that it
exists or how to call it. A user who owns a board should be able to check the
settings they just wrote without starting a fleet. This row adds one how-to
page with a runnable, offline example and a test that pins the page.

## OPEN ROWS
- A-board-config-permissions adds a new problem to the same check, and the page
  should describe the check rather than one fixed list of problems.
- A-board-transfer-doc is a sibling how-to page for moving rows between boards.

## DONE WHEN
- `python3 -m pytest -q tests/test_docs_board_check.py` passes, checking the page exists, names the module, and shows a callable example.
- The page contains no external URL and a word count between 250 and 700.
- `python3 -m pytest -q` stays green.

## FILES
- docs/howto/board-check.md (new)
- tests/test_docs_board_check.py (new)

## CHECK
`python3 -m pytest -q tests/test_docs_board_check.py && python3 -m pytest -q`
