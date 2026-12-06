# Board backend base class

INTENT: Define a small shared base class for board backends so the SQLite and GitHub backends expose the same five calls (rows, row, claim, note, create) as the hosted Board, and tests can assert the common contract. This lets later backends build on one place instead of redefining the interface, and keeps the hosted client untouched. No board_backend module exists yet.

OPEN ROWS: First brief for area A; later A briefs depend on it.

DONE WHEN:
- tests/test_board_backend.py subclasses the base with a dummy backend and checks the five method signatures return lists or dicts.
- `python3 -m pytest -q tests/test_board_backend.py` passes.
- The base imports BoardError from superleader.board and exposes it.

FILES:
- superleader/board_backend.py (new)
- tests/test_board_backend.py (new)

CHECK: `python3 -m pytest -q tests/test_board_backend.py`
