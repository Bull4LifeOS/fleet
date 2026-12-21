## INTENT
superleader.sqlite_board is a local SQLite task-board backend (create/rows/row/claim/note, one portable database file). Nothing in the live harness runs it: burst/supervisor.py runner seats use the hosted Hub board over HTTP (Hub class, burst/supervisor.py:77), study/worker.py study slots read the git QUEUE (Git.queue, study/worker.py:168), and superleader/board_factory.py offers sqlite only as a graceful fallback (_try_import returns None and falls back to the hosted backend, board_factory.py:196-200). None of the measured gaps (47 % commit share, 41 % door waste, 1560 s median first write) names a local SQLite board, so this row retires sqlite_board: delete the module and its tests, drop the sqlite branch from board_factory, remove the docs/howto pages that pin it, and record it in tests/retired_modules.txt.

## OPEN ROWS
OPEN ROWS: none: no open row touches these files (the held-row snapshot names cli.py, loop.py, meter.py, landing-events.md, agent_prompt.py, board_backend.py, board_backup.py, clean.py, dm_rules.py, effort_scale.py, events.py, fleet_html.py, handoff.py, handoff_gate.py, journal.py, rule_ledger.py - none of them is superleader/sqlite_board.py, superleader/board_factory.py, docs/howto/boards.md, docs/howto/board-transfer.md, or tests under sqlite_board).

## DONE WHEN
- superleader/sqlite_board.py is deleted and `import superleader.sqlite_board` raises ModuleNotFoundError.
- superleader/board_factory.py no longer imports or builds the sqlite backend; `_build_sqlite` falls back to the hosted backend when sqlite_board is absent, so `import superleader.board_factory` and `board_factory.build` still import and run.
- tests/test_sqlite_board.py, tests/test_sqlite_board_edge.py, tests/test_sqlite_board_duplicate_id.py and tests/test_sqlite_exclusive_claim.py are deleted; tests/test_board_factory_edge.py, tests/test_board_contract.py and tests/test_example_own_board.py are edited to drop their sqlite_board references (commit carries TEST-CHANGE-OK: retires sqlite_board).
- docs/howto/boards.md has its sqlite_backend section removed and docs/howto/board-transfer.md is deleted (they pin only the retired module).
- tests/retired_modules.txt gains one line: superleader/sqlite_board.py (union-merged).
- `python3 -m pytest -q tests/` passes the whole suite after the changes.

## FILES
- superleader/sqlite_board.py (delete)
- tests/test_sqlite_board.py (delete)
- tests/test_sqlite_board_edge.py (delete)
- tests/test_sqlite_board_duplicate_id.py (delete)
- tests/test_sqlite_exclusive_claim.py (delete)
- superleader/board_factory.py (edit: remove the sqlite backend import and _build_sqlite sqlite branch)
- tests/retired_modules.txt (edit: add superleader/sqlite_board.py)
- docs/howto/boards.md (edit: remove the sqlite_backend section)
- docs/howto/board-transfer.md (delete)
- tests/test_board_factory_edge.py (edit: drop sqlite_board import and sqlite backend cases)
- tests/test_board_contract.py (edit: drop the sqlite_board import)
- tests/test_example_own_board.py (edit: drop the SqliteBoard assertion)
- evals/cases/c02-reuse-lookup.json (edit: its premise that the fleet ships superleader/sqlite_board.py no longer holds)

## CHECK
python3 -m pytest -q tests/ (whole suite, because this is a RETIRE row) and python3 -c "import superleader.board_factory; import superleader.sqlite_board" must raise ModuleNotFoundError for the second import.
