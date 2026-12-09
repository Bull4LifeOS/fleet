# Harden superleader/landing_process.py: malformed queue and bad input

## INTENT
Harden superleader/landing_process.py against malformed queue files, missing worktrees, and wrong-typed records so one bad row is reported and skipped instead of aborting the whole landing pass, matching the edge coverage given to sibling landing modules.

## OPEN ROWS
superleader/landing_process.py processes the whole landing queue in one pass; tests/test_landing_process.py covers the happy path; no edge tests exist yet. Changes only landing_process.py and adds tests/test_landing_process_edge.py.

## DONE WHEN
- a missing or empty queue file yields zero counts and touches nothing
- malformed records (missing fields, wrong types) are reported and skipped without aborting
- a merge conflict or test failure on one row leaves main unchanged and continues
- `python3 -m pytest -q tests/test_landing_process_edge.py tests/test_landing_process.py` passes, standard library only

## FILES
- superleader/landing_process.py (changed)
- tests/test_landing_process_edge.py (new)

## CHECK
`python3 -m pytest -q tests/test_landing_process_edge.py tests/test_landing_process.py`