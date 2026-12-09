# Harden superleader/landing_bisect.py: edge cases and bad input

## INTENT
Harden `superleader/landing_bisect.py` so `find_bad` survives empty branch lists, non-callable or failing check functions, malformed branch names, and unusual return shapes instead of raising, matching edge-case coverage already given to sibling landing modules. A batch bisection over messy input should report a clear result, not crash the lander.

## OPEN ROWS
Builds on `superleader/landing_bisect.py` (`find_bad`) and its existing `tests/test_landing_bisect.py`; the module is already implemented and hardened in place, and this row adds the missing edge-case test file. Standard library only; no network and no git.

## DONE WHEN
- an empty branch list returns an empty result without calling the check
- a check that raises or returns a malformed verdict is handled as a failure instead of propagating
- branch names that are empty or non-string do not crash the bisection
- `python3 -m pytest -q tests/test_landing_bisect_edge.py tests/test_landing_bisect.py` passes

## FILES
- superleader/landing_bisect.py
- tests/test_landing_bisect_edge.py (new)

## CHECK
`python3 -m pytest -q tests/test_landing_bisect_edge.py tests/test_landing_bisect.py`