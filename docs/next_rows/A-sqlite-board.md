# SQLite board backend

INTENT: Implement a board backend backed by a local SQLite database file so a user can run a fleet with no hosted board and no network. It exposes rows, row, claim, note and create like the hosted Board, stores rows and notes in a file under the repo's .superleader/ folder, and works with loop and status. No sqlite_board module exists yet.

OPEN ROWS: Needs A-board-backend-base.md for BoardBackend and BoardError; if that row has not landed, import BoardBackend with pytest.importorskip and fall back to object.

DONE WHEN:
- tests/test_sqlite_board.py creates a temp db path, creates rows, claims one, notes it, and reads rows back.
- `python3 -m pytest -q tests/test_sqlite_board.py` passes.
- No network is used; only stdlib sqlite3.

FILES:
- superleader/sqlite_board.py (new)
- tests/test_sqlite_board.py (new)

CHECK: `python3 -m pytest -q tests/test_sqlite_board.py`
