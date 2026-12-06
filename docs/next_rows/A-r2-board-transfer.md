# Export and import rows between backends

INTENT: Add superleader.board_transfer with export_rows(board, path) returning the exported count and import_rows(board, path) returning the new row ids, moving rows as JSON through the five board calls and replaying note texts after recreating each row, so a user who owns a board can back it up or move between the local sqlite board and the github board with one small module instead of a hand-written script; the target backend generates fresh ids.

OPEN ROWS: Builds on the landed sqlite_board and github_board five-call interface (rows, row, claim, note, create). Import targets need a create call, so the hosted client is out of scope until it gains one. The sibling round-2 area A briefs list different files and share no helpers with this module.

DONE WHEN:
- tests/test_board_transfer.py seeds a temp sqlite board with title, body, status, assignee, score, cost and a note, exports to a nested temp path, imports into a second sqlite board, and asserts titles, statuses, scores, costs and note texts match and the returned ids are the target board's ids
- The same test file imports a small JSON list into the github board behind a fake transport and asserts the create POST bodies carry the titles and status labels and that note replay posts the expected comment bodies
- The same test file asserts malformed input raises ValueError: a top-level JSON object instead of a list, and a list item without a title
- `python3 -m pytest -q tests/test_board_transfer.py` passes with standard library only and no network

FILES:
- superleader/board_transfer.py (new)
- tests/test_board_transfer.py (new)

CHECK: `python3 -m pytest -q tests/test_board_transfer.py`
