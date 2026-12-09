# A-board-factory-unknown-backend: pin the hosted fallback for unknown backends

## INTENT
`superleader.board_factory.build` tries a module named after an unknown backend before
falling back to the hosted board, but that fallback and attempt order are not pinned by
tests. Add `tests/test_board_factory_unknown.py` to cover the hosted fallback and the
module-name attempt order without changing `board_factory.py`, so an unknown backend
never becomes a crash or a silently wrong board.

## OPEN ROWS
`superleader/board_factory.py` is owned by factory rows; this row adds tests only and does
not edit it. Sibling rows own the github-paged and contract cases. Existing
`tests/test_board_factory_edge.py` covers other factory edge behavior.

## DONE WHEN
- `tests/test_board_factory_unknown.py` proves an unknown backend builds the hosted board.
- It proves a backend-named module is attempted before the hosted fallback.
- `python3 -m pytest tests/test_board_factory_unknown.py -q` passes.
- `python3 -m pytest -q` stays green.

## FILES
- tests/test_board_factory_unknown.py (new)

## CHECK
`python3 -m pytest tests/test_board_factory_unknown.py -q`