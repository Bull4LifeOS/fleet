# Board contract tests for owned backends

INTENT: Add one parametrized contract test suite that runs the same five-call scenario (create, rows, row, claim, note) against the sqlite board on a temp file and the github board behind a stateful fake transport kept in the test, so both owned backends are held to the shared BoardBackend contract and any drift in return shapes, filtering or error handling fails one clearly named test instead of failing a user's fleet at runtime.

OPEN ROWS: Builds on the landed board_backend, sqlite_board and github_board modules, and tests only production code it imports. The hosted client is out of scope because it has no create call; the sibling round-2 area A briefs add transfer, paging and settings-check modules and list different files.

DONE WHEN:
- tests/test_board_contract.py parametrizes the sqlite board (tmp_path file) and the github board (in-memory fake transport implementing issue create, list, get, label claim and comment endpoints), and asserts create returns a row id with the given title and status open on both, unwrapping the sqlite result's task key in a test helper
- The same suite asserts rows() filtering by assignee and status, row(id) round-trips the title, claim makes the row report status claimed, and row() for a missing id raises BoardError on both backends
- The same suite asserts a posted note is observable per backend: the sqlite row's notes contain the text and the fake transport recorded a comment body equal to the text for github
- `python3 -m pytest -q tests/test_board_contract.py` passes with no network and standard library only

FILES:
- tests/test_board_contract.py (new)

CHECK: `python3 -m pytest -q tests/test_board_contract.py`
