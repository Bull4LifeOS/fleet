# Harden superleader/clean.py: edge cases and bad input

## INTENT
Harden superleader/clean.py checks against malformed porcelain output, wrong-typed paths, unicode and empty input so cleanup checks never raise on lead or builder input and return a clear verdict instead.

## OPEN ROWS
superleader/clean.py already implements cleanup checks; tests/test_clean.py covers the happy path; no edge tests exist yet. Changes only clean.py and adds tests/test_clean_edge.py.

## DONE WHEN
- tests/test_clean_edge.py passes
- checks return a clear verdict rather than raising for None, empty and non-string input
- malformed and unicode porcelain output does not crash
- python3 -m pytest -q tests/test_clean_edge.py tests/test_clean.py passes

## FILES
- superleader/clean.py (changed)
- tests/test_clean_edge.py (new)

## CHECK
`python3 -m pytest -q tests/test_clean_edge.py tests/test_clean.py`