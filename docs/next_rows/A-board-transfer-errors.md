# A-board-transfer-errors: pin board transfer failure paths

## INTENT
`superleader.board_transfer` moves rows between boards, but its failure paths for transport
errors, mismatched row shapes, and missing ids are not pinned. Add
`tests/test_board_transfer_errors.py` covering those paths without changing
`board_transfer.py`, so a failed transfer is reported clearly and leaves no partial state.

## OPEN ROWS
`superleader/board_transfer.py` is owned by transfer rows; this row adds tests only and does
not edit it. Sibling `A-board-transfer-export-import` owns the round-trip success path.
Existing `tests/test_board_transfer.py` and `tests/test_board_transfer_edge.py` cover the
current contract.

## DONE WHEN
- `tests/test_board_transfer_errors.py` proves a transport error surfaces as `BoardError`.
- It proves a mismatched row shape is rejected without a partial write.
- It proves a missing id is rejected before any request.
- `python3 -m pytest tests/test_board_transfer_errors.py -q` passes.
- `python3 -m pytest -q` stays green.

## FILES
- tests/test_board_transfer_errors.py (new)

## CHECK
`python3 -m pytest tests/test_board_transfer_errors.py -q`