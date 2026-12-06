# H: how-to for owned board backends

INTENT: Add one short how-to page that shows a new user how to run the kit on a board they own, using the local file backend in superleader/sqlite_board.py, the issue-tracker backend in superleader/github_board.py, and the backend switch in superleader/config.py, so choosing a backend needs no source reading.

OPEN ROWS: docs/QUICKSTART.md already covers the hosted demo board; this page adds the owned-backend step on top of superleader/board_backend.py, superleader/board_factory.py and the shipped board init command, and changes no existing doc.

DONE WHEN:
- tests/test_docs_howto_boards.py passes and asserts every `superleader/<name>.py` path named in docs/howto/boards.md exists
- tests/test_docs_howto_boards.py passes and asserts the page names superleader/sqlite_board.py, superleader/github_board.py, superleader/board_factory.py, superleader/board_backend.py and the five calls rows, row, claim, note and create
- `python3 -m pytest tests/test_docs_howto_boards.py -q` passes
- `python3 -m pytest -q` is green

FILES:
- docs/howto/boards.md (new)
- tests/test_docs_howto_boards.py (new)

CHECK: `python3 -m pytest tests/test_docs_howto_boards.py -q`
