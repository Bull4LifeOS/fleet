# A: sqlite board exclusive claim

## INTENT
Make superleader.sqlite_board.SqliteBoard.claim exclusive and atomic: a row that is already claimed must not be silently re-claimed, and concurrent claims on the same row must resolve to a single owner using a conditional update guarded by the database.

## OPEN ROWS
SqliteBoard.claim currently overwrites status and claimed_by unconditionally, so two agents claiming the same row both succeed and the last write wins; concurrent create and note paths already use locking but claim does not check prior state. Sibling area A briefs touch cli, board_factory and board.

## DONE WHEN
- claiming an already-claimed row raises BoardError (or returns a held result) naming the current owner
- two concurrent claims on one row produce exactly one owner and one failure
- tests/test_sqlite_board_exclusive_claim.py passes

## FILES
- superleader/sqlite_board.py
- tests/test_sqlite_board_exclusive_claim.py (new)

## CHECK
`python3 -m pytest -q tests/test_sqlite_board_exclusive_claim.py` then `python3 -m pytest -q`