# GitHub create handles varied row shapes

INTENT: Harden superleader/github_board.py create so it accepts a title string, a dict, keyword arguments and positional forms the way sqlite_board.create does, and returns the created issue as a row with id, title, body, status and labels intact.

OPEN ROWS: superleader/github_board.py create reads title from kwargs or the first positional and posts one payload; superleader/sqlite_board.py create accepts a dict, title string, assignee and status positionals; hosted create is being added separately; board_backend declares create. Sibling area A briefs touch board.py, sqlite_board.py and board_factory.py, not github_board.py.

DONE WHEN:
- tests/test_github_create_row_shapes.py passes with a fake transport, covering title string, dict, keyword and positional forms, with no network
- the same test asserts the returned row carries id, title, body, status and labels and that labels default to the status
- `python3 -m pytest -q` passes with standard library only

FILES:
- superleader/github_board.py
- tests/test_github_create_row_shapes.py (new)

CHECK: `python3 -m pytest -q tests/test_github_create_row_shapes.py tests/test_github_board.py tests/test_github_board_edge.py`