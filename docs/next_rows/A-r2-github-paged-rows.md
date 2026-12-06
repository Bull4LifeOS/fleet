# GitHub board rows beyond the first page

INTENT: Add superleader.github_paged_board.PagedGithubBoard, a subclass of the landed GithubBoard whose rows() follows per_page and page query parameters until a short page, so a github board holding more issues than one API page returns every row instead of silently dropping all but the first page, while keeping the assignee and status filtering and issue-to-row mapping of the landed backend.

OPEN ROWS: Builds on the landed github_board module (GithubBoard, its issue conversion, path building and request helper). board_factory still builds the plain GithubBoard; switching the factory to the paged subclass is a later row and stays out of this brief. The sibling round-2 area A briefs list different files.

DONE WHEN:
- tests/test_github_paged_board.py uses a fake transport that honors per_page and page over 250 issues and asserts rows() returns 250 rows and the requested pages were 1, 2 and 3
- The same test file asserts rows(status="claimed") returns only claimed rows gathered across pages, and that a board with exactly 100 issues returns 100 rows and stops on the empty next page
- `python3 -m pytest -q tests/test_github_paged_board.py` passes with a fake transport only, standard library only, and no network

FILES:
- superleader/github_paged_board.py (new)
- tests/test_github_paged_board.py (new)

CHECK: `python3 -m pytest -q tests/test_github_paged_board.py`
