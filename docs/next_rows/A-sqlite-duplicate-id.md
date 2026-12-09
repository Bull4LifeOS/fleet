# A-sqlite-duplicate-id: a create with an existing id must not overwrite a row

## INTENT
The SQLite board stores rows by id and its save step upserts, so calling
`create` with an id that already exists silently replaces another agent's row
instead of reporting a collision. A local board a user owns must never lose a
row that way. This row makes `create` refuse an explicit duplicate id with a
clear `BoardError` and leaves the stored row byte for byte unchanged.

## OPEN ROWS
- A-board-doctor reports duplicate or corrupt rows in a board file and relies
  on create never producing two rows with one id.
- A-board-transfer-doc explains importing rows, which must not reuse a target
  id and therefore depends on this collision being refused.

## DONE WHEN
- `python3 -m pytest -q tests/test_sqlite_board_duplicate_id.py` passes, including a refused duplicate create.
- The same test proves the original row's title, notes and score are unchanged after the refusal.
- `python3 -m pytest -q` stays green.

## FILES
- superleader/sqlite_board.py
- tests/test_sqlite_board_duplicate_id.py (new)

## CHECK
`python3 -m pytest -q tests/test_sqlite_board_duplicate_id.py && python3 -m pytest -q`
