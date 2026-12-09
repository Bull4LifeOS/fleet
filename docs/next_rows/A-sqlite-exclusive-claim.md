# A: Exclusive claim on the local SQLite board

## INTENT
Make SqliteBoard.claim exclusive so two agents sharing one database file cannot both hold the same row, returning BoardError naming the current claimer while the holder re-claiming succeeds as a no-op. This closes the race that today lets two agents work the same row.

## OPEN ROWS
superleader/sqlite_board.py stores claimed_by but never reads it back; tests/test_sqlite_board.py and tests/test_board_contract.py cover the backend. The hosted client's claim posts and returns the claimed task, so the local claim must return the same row shape. Sibling rows touch the hosted client, GitHub board and factory; none touches sqlite_board.py.

## DONE WHEN
- tests/test_sqlite_exclusive_claim.py passes with two SqliteBoard instances on one file, where a second agent's claim raises BoardError naming the first
- tests/test_sqlite_exclusive_claim.py proves the holder re-claiming succeeds and a missing id raises BoardError
- `python3 -m pytest -q` passes with standard library only, using a database file under a temp folder and no network

## FILES
- superleader/sqlite_board.py
- tests/test_sqlite_exclusive_claim.py (new)

## CHECK
`python3 -m pytest -q tests/test_sqlite_exclusive_claim.py tests/test_sqlite_board.py tests/test_board_contract.py`