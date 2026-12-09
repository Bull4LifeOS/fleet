# Factory builds the paged GitHub board

## INTENT
Make `board_factory.build` return a `PagedGithubBoard` when the settings name the
`github` backend, so a user whose repository holds more issues than one API page sees
every row through the one call the rest of the kit makes. Today the factory imports only
`superleader/github_board.py` and constructs the single-page `GithubBoard`, which reads the
first page and stops, so a board past the first page silently loses every row the lead
would otherwise claim. The paging logic itself already exists and is pinned in isolation;
this row only changes which class the factory constructs.

## OPEN ROWS
`superleader/github_paged_board.py` (`PagedGithubBoard.rows`) walks every page with
`per_page` defaulting to the largest page the issues API serves, and
`tests/test_github_paged_board.py` pins it; the factory never imports that module, and
`config.board_from` delegates to the factory. Sibling brief A-github-create-row-shapes
changes `create()` on the shared base class the paged board inherits, and
A-hosted-create-row changes the hosted client; none of the three touches the same file, and
no other brief in this round lists `superleader/board_factory.py`.

## DONE WHEN
- `python3 -m pytest -q tests/test_board_factory_github_paged.py tests/test_config_backend.py tests/test_github_board.py` passes, covering a `github` settings board built through `board_factory.build` that is both a `PagedGithubBoard` and a `GithubBoard`, constructed with an injected fake transport
- the new test proves `rows()` on the factory-built board returns rows from at least two pages of the fake transport and requests page two, never touching the network
- the new test proves the built board's `per_page` is the API's largest page when settings say nothing, that a settings `per_page`/`page_size` value is honoured, that a zero or non-integer page size raises the paged board's own `ValueError` instead of building a board that cannot page, and that `sqlite` and `hosted` settings still build the backend the factory picks today
- `python3 -m pytest -q` stays green with the standard library only and no change to the paging logic itself

## FILES
- superleader/board_factory.py (changed)
- tests/test_board_factory_github_paged.py (new)

## CHECK
`python3 -m pytest -q tests/test_board_factory_github_paged.py tests/test_config_backend.py tests/test_github_board.py` then `python3 -m pytest -q`