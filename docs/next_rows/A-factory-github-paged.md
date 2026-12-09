# A: factory builds the paged github board

## INTENT
Make superleader.board_factory build superleader.github_paged_board.PagedGithubBoard for the github backend so a board with more issues than one API page is not silently truncated, while keeping GithubBoard as the fallback if the paged module is unavailable.

## OPEN ROWS
github_paged_board already subclasses GithubBoard and overrides rows(); board_factory._build_github currently imports only github_board and never the paged variant, so large boards lose rows. Sibling area A briefs touch cli, board and sqlite_board.

## DONE WHEN
- board_factory.build returns a PagedGithubBoard (subclass of GithubBoard) for backend github
- a board with more than one page of issues returns every issue through the factory-built board
- tests/test_board_factory_github_paged.py passes

## FILES
- superleader/board_factory.py
- tests/test_board_factory_github_paged.py (new)

## CHECK
`python3 -m pytest -q tests/test_board_factory_github_paged.py` then `python3 -m pytest -q`