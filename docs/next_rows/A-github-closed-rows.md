# A-github-closed-rows: keep done rows visible on the GitHub board

## INTENT
The GitHub Issues board asks for the default issue list, which omits every
closed issue, so rows closed as done vanish from `rows()` and from the fleet
report. A lead must be able to see finished work beside open work, so this row
makes the board request every state and keeps the existing status filter.
Without it, a board user loses their history as soon as a row lands.

## OPEN ROWS
- A-github-page-size changes the paged subclass that wraps this board's
  requests, so both must agree on the query sent to the issues endpoint.
- A-board-example-own builds an owned board with a fake transport and should
  assert that a closed row is still returned by `rows()`.

## DONE WHEN
- `python3 -m pytest -q tests/test_github_board_closed.py` passes, including a closed issue returned with status `done`.
- `python3 -m pytest -q tests/test_github_board_closed.py` also proves `rows(status="open")` still excludes that closed row.
- `python3 -m pytest -q` stays green with no network access.

## FILES
- superleader/github_board.py
- tests/test_github_board_closed.py (new)

## CHECK
`python3 -m pytest -q tests/test_github_board_closed.py && python3 -m pytest -q`
