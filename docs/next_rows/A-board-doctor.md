# A-board-doctor: inspect a stored SQLite board without changing it

## INTENT
When a local board will not open or looks empty, a user needs a read-only way
to see the file path, whether the expected table exists, how many rows are
stored, and which stored payloads are not valid JSON. This row adds a small
doctor module for a SQLite board file. It never writes, never creates a
missing file, and never prints a note body, so it is safe to run on a copy.

## OPEN ROWS
- A-board-backup produces the copy a user may inspect.
- A-board-check-doc validates settings before a board exists; the doctor
  handles the file after it exists.
- A-sqlite-duplicate-id changes stored rows, and the doctor should still count
  them correctly.

## DONE WHEN
- `python3 -m pytest -q tests/test_board_doctor.py` passes, including a healthy file reported with its row count and no problems.
- The same test proves a missing file and a corrupt JSON payload become reported problems instead of exceptions.
- The doctor writes no file and leaves the source bytes unchanged.
- `python3 -m pytest -q` stays green.

## FILES
- superleader/board_doctor.py (new)
- tests/test_board_doctor.py (new)

## CHECK
`python3 -m pytest -q tests/test_board_doctor.py && python3 -m pytest -q`
