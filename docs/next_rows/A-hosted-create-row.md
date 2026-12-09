# Hosted board gains the fifth call, create

## INTENT
Add the missing fifth call, `create`, to the hosted board client `superleader/board.py`, so a
lead can open a new row on the hosted board it already reads, claims and notes through the
same five-call contract the owned backends implement. The client today exposes `rows`, `row`,
`claim` and `note` only, so the QUICKSTART path can read and claim rows but never start one,
and the shipped demo server has to create rows its own way instead of through the client,
which is the first thing a new user wants to do after pointing the kit at a board.

## OPEN ROWS
`superleader/board.py` is the only file this row changes; `tests/test_board.py` and the
demo-board tests must keep passing unchanged. The request shape is already fixed by the
client itself: `claim` and `note` POST to `/api/v2/tasks/<id>/...` with the agent's own
`agent` and `by` keys, `row` unwraps a response's `task` key, and `_request` applies the retry,
the status-to-`BoardError` mapping and the token redaction the new call must reuse rather
than reimplement. The shipped demo server already answers a task create carrying a title, an
assignee, a score and a cost (`examples/demo_board.py`), which fixes the payload the new call
sends. The owned backends already carry `create` (`sqlite_board`, `github_board`,
and the `BoardBackend` base), so this row closes the gap on the last backend. Sibling
A-github-create-row-shapes changes the GitHub board and A-sqlite-exclusive-claim the SQLite
one; none of the three touches the same file.

## DONE WHEN
- `python3 -m pytest -q tests/test_board_create.py tests/test_board.py` passes against a fake transport that records the request, covering the POST path, the payload keys, the created task unwrapped from its `task` key, and the row then readable through `row`
- the new test proves a create with a title string, with keyword arguments and with a mapping all reach the same payload shape, that the row's assignee, score and cost are carried through, and that the returned row's id matches the created task's id
- the new test proves a create with no title raises `BoardError` before any request, and that a transport answering with an error status raises `BoardError` whose message has the token redacted
- `python3 -m pytest -q` stays green with the standard library only and no network

## FILES
- superleader/board.py (changed)
- tests/test_board_create.py (new)

## CHECK
`python3 -m pytest -q tests/test_board_create.py tests/test_board.py` then `python3 -m pytest -q`