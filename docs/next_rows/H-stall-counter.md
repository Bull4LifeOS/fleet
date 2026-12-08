# H-stall-counter: Build a stall counter per row so the lead re-plans after more than two cycles with no progress instead of repeating the step.

## INTENT

Build a stall counter per row so the lead re-plans after more than two cycles with no progress instead of repeating the step. It builds on the modules already in superleader/ and repeats none of them. Standard library only; no network except 127.0.0.1.

## OPEN ROWS

None open touch these files. Reason it is needed: The wake loop names a stall rule but keeps no counter.

## DONE WHEN

- `superleader.stall.update(state, row, progressed)` returns the new count.
- `superleader.stall.replan(state, row)` is true when the count is above 2.
- A progress event resets the count to zero.
- The test file passes with the pytest command in CHECK.

## FILES

- superleader/stall.py (new)
- tests/test_stall.py (new)

## CHECK

`python -m pytest -q tests/test_stall.py`
