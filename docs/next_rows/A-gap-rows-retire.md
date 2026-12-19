## INTENT
Retire superleader/gap_rows.py: the self-backlog row miner has no caller in the live harness, and the live harness already gets its rows from the board and feeder, so this row generator is unused dead code.

## OPEN ROWS
none open in this worktree.

## DONE WHEN
- Delete superleader/gap_rows.py and tests/test_gap_rows.py.
- Remove every import of gap_rows inside superleader/ (none expected) and the cli dispatch entry (none expected).
- `python3 -m pytest -q` passes with the full suite green.

## FILES
- superleader/gap_rows.py
- tests/test_gap_rows.py

## CHECK
python -m pytest -q
