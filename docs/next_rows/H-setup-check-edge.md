## INTENT
Harden superleader/setup_check.py against a missing config file, a partial config, and an unset environment variable so a first run reports what to fix instead of raising.

## OPEN ROWS
Tests superleader/setup_check only; FILES are disjoint from every other row.

## DONE WHEN
- `tests/test_setup_check_edge.py` passes under `python3 -m pytest -q` with cases for no config, a malformed JSON config, and a missing variable.
- The new tests import superleader.setup_check and assert a clear problem list, not a crash.

## FILES
- tests/test_setup_check_edge.py (new)

## CHECK
`python3 -m pytest -q tests/test_setup_check_edge.py`
