# Harden landing_bisect.py: edge cases and bad input

## INTENT
Add edge-case tests for `superleader/landing_bisect.py` covering empty batches, bad shas, missing worktrees, malformed results and unicode names, so bisection never raises and reports a clear verdict on messy landing data.

## OPEN ROWS
`superleader/landing_bisect.py` already implements bisection and `tests/test_landing_bisect.py` covers the happy paths. No other row touches landing_bisect now.

## DONE WHEN
- `tests/test_landing_bisect_edge.py` passes, covering empty and None batches, bad shas, missing worktrees, malformed results and unicode names
- bisection returns a clear verdict and no input raises
- `python3 -m pytest -q` stays green with the standard library only

## FILES
- tests/test_landing_bisect_edge.py (new)

## CHECK
`python3 -m pytest -q tests/test_landing_bisect_edge.py tests/test_landing_bisect.py` then `python3 -m pytest -q`