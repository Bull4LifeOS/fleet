# A-github-page-size: reject a page size the issues API cannot serve

## INTENT
The paged GitHub board accepts any positive `per_page`, but the issues API
caps a page at 100 items, so a setting such as 500 makes the first request fail
with an API error that names no setting. A user who owns a large board should
learn the bad page size before any request is sent. This row bounds the page
size and reports the bound in one clear `ValueError` from the existing
validation path.

## OPEN ROWS
- A-github-closed-rows changes the query that each page request carries, so
  both rows must keep the request shape they share.
- A-board-check-doc documents the offline settings check, which may later
  report a configured page size.

## DONE WHEN
- `python3 -m pytest -q tests/test_github_paged_board_page_size.py` passes, including a value over 100 refused before any transport call.
- The same test proves 100 and 1 are still accepted and reach the transport.
- `python3 -m pytest -q` stays green.

## FILES
- superleader/github_paged_board.py
- tests/test_github_paged_board_page_size.py (new)

## CHECK
`python3 -m pytest -q tests/test_github_paged_board_page_size.py && python3 -m pytest -q`
