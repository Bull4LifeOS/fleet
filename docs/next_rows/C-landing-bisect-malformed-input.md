# Harden superleader/landing_bisect.py: malformed check results and bad input

## INTENT
Harden superleader/landing_bisect.py against malformed check results, empty batches, and wrong-typed branch lists so find_bad returns a clear result instead of raising, matching the edge coverage given to sibling landing modules.

## OPEN ROWS
superleader/landing_bisect.py isolates one bad branch in a failed batch using a caller-supplied check; tests/test_landing_bisect.py covers the happy path; no edge tests exist yet. Changes only landing_bisect.py and adds tests/test_landing_bisect_edge.py.

## DONE WHEN
- empty and single-branch batches are handled without raising
- malformed check results (None, strings, bad dicts) are interpreted or rejected without crashing
- wrong-typed branch lists (None, tuples, objects) are handled or skipped
- `python3 -m pytest -q tests/test_landing_bisect_edge.py tests/test_landing_bisect.py` passes, standard library only

## FILES
- superleader/landing_bisect.py (changed)
- tests/test_landing_bisect_edge.py (new)

## CHECK
`python3 -m pytest -q tests/test_landing_bisect_edge.py tests/test_landing_bisect.py`