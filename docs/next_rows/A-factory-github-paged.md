# A: Board factory uses the paged GitHub backend

## INTENT
Wire superleader.board_factory to build a PagedGithubBoard instead of the single-page GithubBoard for the github backend, so a board holding more issues than one API page returns every row. The paged subclass already exists and overrides rows(); the factory just never selects it.

## OPEN ROWS
superleader/board_factory.py imports backend modules lazily and currently resolves github to GithubBoard; superleader/github_paged_board.py subclasses it. Sibling rows touch sqlite_board.py, board.py and cli.py; none touches board_factory.py's github branch.

## DONE WHEN
- board_factory returns a PagedGithubBoard (or its base) for backend github, preserving transport and credentials
- tests/test_board_factory_github_paged.py checks a multi-page fake transport returns all issues through the factory-built board
- `python3 -m pytest -q tests/test_board_factory_github_paged.py tests/test_board_factory.py tests/test_github_paged_board.py` passes

## FILES
- superleader/board_factory.py
- tests/test_board_factory_github_paged.py (new)

## CHECK
`python3 -m pytest -q tests/test_board_factory_github_paged.py tests/test_board_factory.py tests/test_github_paged_board.py`