# Round-trip integration tests for board_transfer

## INTENT
Add tests/test_board_transfer_roundtrip.py that moves rows between a sqlite backend and an in-memory hosted board through superleader.board_transfer, exercising export then import in both directions with fake data so cross-backend migration is verified without a network or a real hosted service.

## OPEN ROWS
superleader/board_transfer.py already exists with its own unit tests and edge tests; this row adds an integration test file only. It builds on sqlite_board and the hosted board client, using temporary databases and the demo board's in-memory transport patterns.

## DONE WHEN
- tests/test_board_transfer_roundtrip.py exports rows from a sqlite board and imports them into a hosted board, then asserts every row survived with identical fields
- tests/test_board_transfer_roundtrip.py repeats the transfer in the reverse direction and asserts row counts and ids match
- `python3 -m pytest -q tests/test_board_transfer_roundtrip.py` passes with standard library only and no network

## FILES
- tests/test_board_transfer_roundtrip.py (new)

## CHECK
`python3 -m pytest -q tests/test_board_transfer_roundtrip.py`
