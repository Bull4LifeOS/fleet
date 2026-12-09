# A-board-config-permissions: report an unwritable SQLite folder offline

## INTENT
The offline board check catches a SQLite path that is a directory or sits under
a file, but not a parent folder the current user cannot write, so the first
wake fails with a database error instead of the check naming the bad setting.
This row adds a permission check for an existing parent folder, keeping the
module read-only and reporting only the path, never file contents or a token.

## OPEN ROWS
- A-board-check-doc documents this check and its read-only promise.
- A-sqlite-duplicate-id hardens the same backend at write time, which is the
  failure this offline check should prevent.

## DONE WHEN
- `python3 -m pytest -q tests/test_board_config_check_permissions.py` passes, including a read-only parent folder reported as a db_path problem.
- The same test proves a writable parent and a not-yet-created path stay clean.
- The problem string names the path and never leaks a token-shaped value.
- `python3 -m pytest -q` stays green.

## FILES
- superleader/board_config_check.py
- tests/test_board_config_check_permissions.py (new)

## CHECK
`python3 -m pytest -q tests/test_board_config_check_permissions.py && python3 -m pytest -q`
