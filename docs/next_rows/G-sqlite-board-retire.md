# G-sqlite-board-retire.md: retire the local SQLite board backend nothing runs

## INTENT
superleader/sqlite_board.py stores a whole task board in one local SQLite file with the same five calls as the hosted board, for a user with no network. Nothing needs it live: its only importer is superleader/board_factory.py via a guarded `_try_import`, and board_factory itself has no caller in burst/, study/ or .github/. The live harness uses its own Hub in burst/supervisor.py (Hub.rows at supervisor.py:91) and study/worker.py never touches a board, so the measured gaps (47 % of seat-hours left a commit, 41 % went to doors that ended with no change, a good turn's first write at a median 1560 s) are not a missing local board. B-github-board-cluster-retire already removes the GitHub backend from the same factory and page, so this row removes the SQLite one, leaving the hosted backend.

## OPEN ROWS
- B-github-board-cluster-retire (round 72) names superleader/board_factory.py and docs/howto/boards.md; this row edits the same two files to remove the SQLite backend, so the two rows' edits must be applied together (each becomes a no-op for the other's already-removed backend).

## DONE WHEN
- superleader/sqlite_board.py and tests/test_sqlite_board.py, tests/test_sqlite_board_edge.py and tests/test_sqlite_board_duplicate_id.py are deleted.
- superleader/board_factory.py no longer imports or offers the sqlite backend (its `_try_import` block for sqlite_board is removed), and `python -m pytest -q tests/test_board_factory_edge.py` passes with no test file changed.
- docs/howto/boards.md no longer documents the local file board (Option 1 and its example are removed; the hosted option remains).
- docs/howto/board-transfer.md no longer imports or uses sqlite_board (its example is rewritten to use the hosted board or removed).
- tests/test_docs_howto_boards.py no longer requires sqlite_board in its REQUIRED_MODULES.
- No import of sqlite_board remains under superleader/: `git grep -n "sqlite_board" -- superleader` prints nothing.
- `python -m pytest -q tests/` passes whole.

## FILES
- superleader/sqlite_board.py (deleted)
- tests/test_sqlite_board.py (deleted)
- tests/test_sqlite_board_edge.py (deleted)
- tests/test_sqlite_board_duplicate_id.py (deleted)
- superleader/board_factory.py (edited)
- docs/howto/boards.md (edited)
- docs/howto/board-transfer.md (edited)
- tests/test_docs_howto_boards.py (edited)

## CHECK
python -m pytest -q tests/