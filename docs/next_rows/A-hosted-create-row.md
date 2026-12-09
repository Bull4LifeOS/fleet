# A: Hosted board gains a create call

## INTENT
Add a create method to superleader.board.Board so the hosted client offers the same five calls as the other backends, letting board_transfer import into a hosted board and letting a lead create rows through the REST API instead of only through SQLite or GitHub backends.

## OPEN ROWS
superleader/board.py defines rows, row, claim and note but no create; board_transfer names the hosted client as out of scope until it gains one. Sibling rows touch sqlite_board.py, board_factory.py and cli.py; none touches board.py's transport.

## DONE WHEN
- superleader.board.Board has a create method that posts a row payload through the injectable transport and returns the created row, matching the shape the other backends return
- tests/test_hosted_create_row.py covers a successful create, a transport failure and a missing required field, using a fake transport and no network
- `python3 -m pytest -q tests/test_hosted_create_row.py tests/test_board.py tests/test_board_contract.py` passes

## FILES
- superleader/board.py
- tests/test_hosted_create_row.py (new)

## CHECK
`python3 -m pytest -q tests/test_hosted_create_row.py tests/test_board.py tests/test_board_contract.py`