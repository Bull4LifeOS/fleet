# GitHub board create takes every row shape

## INTENT
Make `GithubBoard.create` accept the same row shapes the other owned backend accepts - a row
mapping, a title string, or keyword arguments - and build the issue title, body, assignee
and status labels from them, so opening a row on a GitHub board and on the local board read
the same way for a lead that switches backends. Today `create({"title": "t", "body": "b"})`
treats the whole mapping as the title and drops the body, so a row created from a mapping
the rest of the kit passes around stores the wrong payload, and `create()` with no title at
all posts a null title instead of refusing the call.

## OPEN ROWS
`superleader/github_board.py` is the only file this row changes; the owned-backend contract
in `tests/test_board_contract.py` and `tests/test_github_board.py` must keep passing
unchanged. The shipped stateful fake transport in `tests/test_board_contract.py` already
records created issues, labels and comments, so the new tests reuse that shape rather than
adding another fake. Sibling A-factory-github-paged makes the factory construct the paged
subclass, whose `create` is inherited from this base class, so the two rows land in either
order and this one's tests cover the inherited call. A-hosted-create-row touches the hosted
client only.

## DONE WHEN
- `python3 -m pytest -q tests/test_github_create_shapes.py tests/test_github_board.py tests/test_board_contract.py` passes, covering `create` with a mapping, a title string, and keyword arguments against the stateful fake transport, asserting the payload's title, body, assignee and labels and the returned row's fields
- the new test proves a mapping's `title`, `body`, `assignee`, `status` and `labels` reach the posted payload and the row returned by `row`, and that a created row is listed by `rows` with the right status
- the new test proves `create()` with no title raises `BoardError` before any request is made, that a first argument which is neither a mapping nor a string raises `BoardError` the same way, and that no request is sent in either case
- `python3 -m pytest -q` stays green with the standard library only and no network

## FILES
- superleader/github_board.py (changed)
- tests/test_github_create_shapes.py (new)

## CHECK
`python3 -m pytest -q tests/test_github_create_shapes.py tests/test_github_board.py tests/test_board_contract.py` then `python3 -m pytest -q`