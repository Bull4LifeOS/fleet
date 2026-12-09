INTENT: make board_factory build GitHub boards with github_paged_board.PagedGithubBoard when it is available, so rows() returns every issue page instead of only the first.
OPEN ROWS: github_paged_board.py already subclasses GithubBoard and overrides rows(); board_factory._build_github currently imports github_board. No other row changes board_factory.py.
DONE WHEN:
- a github backend created through board_factory returns all issues across pages
- board_factory falls back to GithubBoard when the paged module is unavailable
- tests/test_board_factory_github_paged.py passes
FILES: superleader/board_factory.py, tests/test_board_factory_github_paged.py (new)
CHECK: python3 -m pytest tests/test_board_factory_github_paged.py -q
