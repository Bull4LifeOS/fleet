# Add create to the hosted board client

INTENT: Add a create method to superleader/board.py Board so the hosted backend supports the same five board calls as SQLite and GitHub, letting a lead file a new row through the hosted API instead of only reading and claiming; the method builds the POST payload, handles title/body/assignee/status/labels inputs, and returns the created row.

OPEN ROWS: superleader/board.py defines rows, row, claim and note but no create; superleader/sqlite_board.py and superleader/github_board.py already implement create; board_backend.py declares create in the shared interface; board_factory and board_config_check assume the five-call contract. Sibling area A briefs touch sqlite_board.py, github_board.py and board_factory.py, not board.py.

DONE WHEN:
- tests/test_hosted_create_row.py passes, using a fake transport that records the POST and returns a task dict, with no network
- the same test asserts the created row is returned and that title, body, assignee and status reach the transport
- `python3 -m pytest -q` passes with standard library only

FILES:
- superleader/board.py
- tests/test_hosted_create_row.py (new)

CHECK: `python3 -m pytest -q tests/test_hosted_create_row.py tests/test_board.py`