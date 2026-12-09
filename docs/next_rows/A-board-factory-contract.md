# Board factory base contract tests

## INTENT
Add tests/test_board_factory.py covering the base contract of superleader.board_factory.build for every backend selection so the factory's documented mapping from settings to board instance is locked in beside the existing edge tests, giving future changes a regression net without altering production code.

## OPEN ROWS
superleader/board_factory.py and superleader/config.py already exist and are exercised by tests/test_board_factory_edge.py and tests/test_config_backend.py; this row adds a new test file only and changes no module. Sibling planner briefs touch other area files, so there is no file overlap.

## DONE WHEN
- tests/test_board_factory.py asserts that sqlite, github and hosted Settings each build the matching backend class through board_factory.build
- tests/test_board_factory.py asserts that an unknown backend falls back to the hosted board, mirroring tests/test_config_backend.py
- `python3 -m pytest -q tests/test_board_factory.py` passes with standard library only and no network

## FILES
- tests/test_board_factory.py (new)

## CHECK
`python3 -m pytest -q tests/test_board_factory.py`
