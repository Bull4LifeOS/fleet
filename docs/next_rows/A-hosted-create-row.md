INTENT: add a create method to the hosted Board client so it supports the same five calls as the owned backends and can be an import target for board_transfer.
OPEN ROWS: board_backend declares create; sqlite and github implement it; hosted board.py has rows, row, claim, note but no create; board_transfer skips hosted for lack of create. Only this row changes board.py.
DONE WHEN:
- hosted Board.create posts a task and returns the created row
- created rows round trip through row() and rows()
- tests/test_board_hosted_create.py passes
FILES: superleader/board.py, tests/test_board_hosted_create.py (new)
CHECK: python3 -m pytest tests/test_board_hosted_create.py -q
