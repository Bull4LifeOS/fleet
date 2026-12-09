# Harden superleader/landing_bisect.py: edge cases and bad input

## INTENT
Harden superleader/landing_bisect.py find_bad against empty branch sets, malformed check callables, and non-subset results so a failed batch bisection degrades to a clear no-bad verdict instead of raising.

## OPEN ROWS
superleader/landing_bisect.py already implements bisection; tests/test_landing_bisect.py covers the happy path; no edge tests exist yet. Changes only landing_bisect.py and adds tests/test_landing_bisect_edge.py.

## DONE WHEN
- find_bad returns a clear verdict for empty or single-branch input
- malformed or raising check callables are reported without aborting the bisect
- subset and inverted verdicts handle None and wrong-typed results
- python3 -m pytest -q tests/test_landing_bisect_edge.py tests/test_landing_bisect.py passes

## FILES
- superleader/landing_bisect.py (changed)
- tests/test_landing_bisect_edge.py (new)

## CHECK
`python3 -m pytest -q tests/test_landing_bisect_edge.py tests/test_landing_bisect.py`