# Wire the paged GitHub board into the factory

INTENT: Make superleader/board_factory build the paged GitHub backend for github selections so large issue lists are fetched page by page through superleader/github_paged_board, while keeping the plain github backend available, and expose the choice through settings or a backend alias.

OPEN ROWS: superleader/github_paged_board.py exists and is tested but board_factory._build_github imports only superleader/github_board.py; board_config_check validates github settings; tests cover factory edges. Sibling area A briefs touch board.py, sqlite_board.py and github_board.py, not board_factory.py.

DONE WHEN:
- tests/test_board_factory_github_paged.py passes, asserting a github-paged alias or paged flag builds GithubPagedBoard and still validates settings, with no network
- the same test asserts the plain github alias still builds GithubBoard and an unknown name falls back to hosted
- `python3 -m pytest -q` passes with standard library only

FILES:
- superleader/board_factory.py
- tests/test_board_factory_github_paged.py (new)

CHECK: `python3 -m pytest -q tests/test_board_factory_github_paged.py tests/test_board_factory_edge.py`