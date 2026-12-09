## INTENT
Harden superleader/clean.py against Windows backslash paths and a symlink that points out of the tree so cleanup never follows a link into the host filesystem.

## OPEN ROWS
Tests superleader/clean only; FILES are disjoint from every other row and from the clean build row.

## DONE WHEN
- `tests/test_clean_edge.py` passes under `python3 -m pytest -q` with cases for a backslash path, a None entry, and an out-of-tree symlink target.
- The new tests import superleader.clean and assert fail-closed behaviour, not a crash.

## FILES
- tests/test_clean_edge.py (new)

## CHECK
`python3 -m pytest -q tests/test_clean_edge.py`
