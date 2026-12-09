# A-sqlite-board-concurrency: pin SQLite locking under concurrent claims

## INTENT
`superleader.sqlite_board.SqliteBoard` guards claims with a lock, but concurrent claims
from two boards on one database file are not pinned by tests. Add
`tests/test_sqlite_board_concurrency.py` exercising two boards on one file in `tmp_path`,
without changing `sqlite_board.py`, so a locking regression cannot let two agents own one
row.

## OPEN ROWS
`superleader/sqlite_board.py` is owned by the exclusive-claim row; this row adds tests only
and does not edit it. Existing `tests/test_sqlite_board.py` and
`tests/test_sqlite_board_edge.py` cover single-board behavior.

## DONE WHEN
- `tests/test_sqlite_board_concurrency.py` proves two boards on one file cannot both claim the same row.
- It proves a refused claim leaves the stored row unchanged.
- `python3 -m pytest tests/test_sqlite_board_concurrency.py -q` passes.
- `python3 -m pytest -q` stays green.

## FILES
- tests/test_sqlite_board_concurrency.py (new)

## CHECK
`python3 -m pytest tests/test_sqlite_board_concurrency.py -q`