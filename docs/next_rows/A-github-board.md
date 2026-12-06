# GitHub Issues board backend

INTENT: Implement a board backend that stores rows as GitHub Issues using the REST API through urllib, with labels for status and notes as comments, so a user can own their board on free GitHub infrastructure. Tests use a fake transport and never the network. No github_board module exists yet.

OPEN ROWS: Needs A-board-backend-base.md for BoardBackend; if that row has not landed, import with pytest.importorskip. Does not need the SQLite row.

DONE WHEN:
- tests/test_github_board.py uses a fake transport and checks issue create, list, claim via label, and note via comment.
- `python3 -m pytest -q tests/test_github_board.py` passes.
- No real network is used.

FILES:
- superleader/github_board.py (new)
- tests/test_github_board.py (new)

CHECK: `python3 -m pytest -q tests/test_github_board.py`
