# Config backend switch

INTENT: Let a settings file choose which board backend to use (hosted, sqlite, or github) and have board_from build the matching backend, so one config switch moves the whole kit between a hosted board, a local SQLite file, or GitHub Issues without code changes. No board_factory module exists yet.

OPEN ROWS: Needs A-board-backend-base.md, A-sqlite-board.md and A-github-board.md; if any has not landed, skip its import with pytest.importorskip and fall back to the hosted backend.

DONE WHEN:
- tests/test_config_backend.py sets backend=sqlite and gets a SqliteBoard from config.board_from.
- `python3 -m pytest -q tests/test_config_backend.py` passes.
- Existing config tests still pass.

FILES:
- superleader/config.py (changed)
- superleader/board_factory.py (new)
- tests/test_config_backend.py (new)

CHECK: `python3 -m pytest -q tests/test_config_backend.py`
