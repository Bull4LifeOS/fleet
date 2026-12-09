# A-board-backup: copy a live SQLite board without a torn file

## INTENT
The SQLite board is one file, and the current advice to copy that file is only
safe while nothing writes to it. A fleet writes claims and notes continuously,
so a plain file copy can produce a database that fails to open. This row adds a
stdlib backup helper that uses `sqlite3.Connection.backup` to write a
consistent copy while the source board stays open for other agents.

## OPEN ROWS
- A-board-doctor checks a copied database after the fact, so a backup should
  produce a file the doctor can read.
- A-board-transfer-doc covers moving rows as JSON; this row covers the whole
  file and its schema.
- A-sqlite-duplicate-id changes the same backend, and the backup must copy any
  duplicate-refusal fix with the rows.

## DONE WHEN
- `python3 -m pytest -q tests/test_board_backup.py` passes, including rows and notes present in the backup after the source is still open.
- The same test proves a missing parent folder is created and an unusable source raises one clear error.
- `python3 -m pytest -q` stays green.

## FILES
- superleader/board_backup.py (new)
- tests/test_board_backup.py (new)

## CHECK
`python3 -m pytest -q tests/test_board_backup.py && python3 -m pytest -q`
