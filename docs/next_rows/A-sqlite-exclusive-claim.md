# Exclusive claim on the local SQLite board

## INTENT
Make `SqliteBoard.claim` an exclusive claim so two agents sharing one board file cannot both
hold the same row: the claim reads the row inside one immediate transaction, refuses a row
another agent already claimed with a `BoardError` naming the current claimer, and lets the
row's own holder claim it again as a no-op. The backend stores the claimer in `claimed_by`
today but never reads it back, so a second agent's claim succeeds and the first agent's row
is handed to two workers, which is the one race a local board must not have when a fleet of
agents runs against it.

## OPEN ROWS
`superleader/sqlite_board.py` is the only file this row changes; the owned-backend contract
in `tests/test_board_contract.py` and `tests/test_sqlite_board.py` must keep passing
unchanged. The hosted client's `claim` in `superleader/board.py` posts to the board and returns
the claimed task, so the local claim must return the same row shape with `claimed_by` set to
the agent that now holds it, which is the shape `rows` and `row` already read back. Sibling
brief A-hosted-create-row changes that hosted client, A-github-create-row-shapes changes the
GitHub board, and A-factory-github-paged changes the factory; none of them touches this
backend.

## DONE WHEN
- `python3 -m pytest -q tests/test_sqlite_exclusive_claim.py tests/test_sqlite_board.py tests/test_board_contract.py` passes, covering two `SqliteBoard` instances on one file in `tmp_path` where one agent claims a row and a second agent's claim raises `BoardError` naming the first agent
- the new test proves the holder claiming again succeeds and leaves exactly one claim, that an unclaimed row is claimable by anyone, and that `row` and `rows` report the claimer after a successful claim without altering the row's notes or score
- the new test proves claiming a missing id raises `BoardError` and that a refused claim leaves the stored row byte-for-byte as it was
- `python3 -m pytest -q` stays green with the standard library only, using a database file under a temp folder and no network

## FILES
- superleader/sqlite_board.py (changed)
- tests/test_sqlite_exclusive_claim.py (new)

## CHECK
`python3 -m pytest -q tests/test_sqlite_exclusive_claim.py tests/test_sqlite_board.py tests/test_board_contract.py` then `python3 -m pytest -q`