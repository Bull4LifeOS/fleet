# Harden superleader/clean.py: edge cases and bad input

## INTENT
Harden superleader/clean.py verdict and stale detection against malformed porcelain, wrong-typed timestamps, and bad max-age values so cleanup decisions never raise on bad input.

## OPEN ROWS
superleader/clean.py already implements cleanup checks; tests/test_clean.py covers the happy path; no edge tests exist yet. Changes only clean.py and adds tests/test_clean_edge.py.

## DONE WHEN
- verdict returns a safe result for empty or malformed porcelain
- stale detection handles None, wrong-typed and negative max-age values
- untracked parsing ignores malformed lines without raising
- python3 -m pytest -q tests/test_clean_edge.py tests/test_clean.py passes

## FILES
- superleader/clean.py (changed)
- tests/test_clean_edge.py (new)

## CHECK
`python3 -m pytest -q tests/test_clean_edge.py tests/test_clean.py`