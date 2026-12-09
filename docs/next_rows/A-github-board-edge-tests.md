# Edge-case tests for the GitHub board backend

## INTENT
Pin the failure edges of the GitHub board backend with the edge-case tests its siblings
already carry, so a user's real repository - a transport that drops the connection, an API
answer that is not JSON, a 404 on a row, an issue with a missing number or a label list of
plain strings, and a token that must never be printed - produces one clear `BoardError` or
one mapped row instead of a traceback from inside the client. Every other module in the kit
landed an edge-case row in round 3; this is the one owned board backend with no such tests,
and it is the board a new user points at a repository they own, so its bad-day behaviour is
the behaviour they meet first.

## OPEN ROWS
This row adds tests only and changes no module, so it lands in any order against the other
area A briefs. Each described behaviour already exists in `superleader/github_board.py`: the
transport unpacking that accepts a three-field tuple, a shorter tuple and an object carrying
`status`/`body`/`headers`; the `BoardError` raised for a missing status, a status at or above
400, and a transport that raises; the token redaction in those messages; the non-JSON body
falling back to decoded text; and the status read from labels by priority. The existing
`tests/test_github_board.py` covers the happy path only, and the stateful fake transport in
`tests/test_board_contract.py` is the model to reuse for the issue-level cases.

## DONE WHEN
- `python3 -m pytest -q tests/test_github_board_edge.py tests/test_github_board.py tests/test_board_contract.py` passes with every test using a fake transport defined in the new file and no network
- the new tests pin the response unpacking: a three-element tuple, a two-element tuple, a one-element tuple, and an object with `status`, `body` and `headers` attributes, each returning the same rows for the same issue list
- the new tests pin the error paths: a transport raising an exception, a transport returning no status, a 404 answering `row`, and a 500 answering `create`, each raising `BoardError` whose message has any token replaced by a redaction marker rather than printed
- the new tests pin a body that is not JSON falling back to decoded text, an issue list holding a non-dict entry, an issue with no number, an issue whose labels are plain strings, an issue with both `assignee` and `assignees`, and a `in-progress` or `closed` label mapping to `claimed` or `done` by priority
- `python3 -m pytest -q` stays green with the standard library only

## FILES
- tests/test_github_board_edge.py (new)

## CHECK
`python3 -m pytest -q tests/test_github_board_edge.py tests/test_github_board.py tests/test_board_contract.py` then `python3 -m pytest -q`