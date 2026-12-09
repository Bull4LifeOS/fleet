# A: hosted board create call

## INTENT
Add a create method to superleader.board.Board that POSTs a new task to the hosted board API and returns the created row, matching the five-call contract shared by sqlite and github backends so board_transfer.import_rows works against a hosted board.

## OPEN ROWS
board_backend declares create as part of the common contract and sqlite/github implement it, but the hosted client only implements rows, row, claim and note, so importing rows into a hosted board fails with AttributeError. Sibling area A briefs touch cli, board_factory and sqlite_board.

## DONE WHEN
- Board.create accepts keyword fields and a dict payload and returns the created task
- create posts to the hosted tasks endpoint and surfaces BoardError on failure
- tests/test_board_hosted_create.py passes

## FILES
- superleader/board.py
- tests/test_board_hosted_create.py (new)

## CHECK
`python3 -m pytest -q tests/test_board_hosted_create.py` then `python3 -m pytest -q`