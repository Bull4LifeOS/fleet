## INTENT
Harden superleader/landing_bisect.py against an empty test list, huge mixed output, and a test name with shell metacharacters so bisection cannot hang or mislabel the culprit.

## OPEN ROWS
Tests superleader/landing_bisect only; FILES are disjoint from every other row.

## DONE WHEN
- `tests/test_landing_bisect_edge.py` passes under `python3 -m pytest -q` with cases for no failing tests, very long output, and a hostile test name.
- The new tests import superleader.landing_bisect and assert a safe result, not a crash.

## FILES
- tests/test_landing_bisect_edge.py (new)

## CHECK
`python3 -m pytest -q tests/test_landing_bisect_edge.py`
