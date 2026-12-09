# Harden superleader/landing_process.py: edge cases and bad input

## INTENT
Harden superleader/landing_process.py run() against malformed queue records, missing worktrees, bad note shapes and wrong-typed arguments so the landing process never raises on lead or builder input and reports a clear outcome instead.

## OPEN ROWS
superleader/landing_process.py already implements the landing process; tests/test_landing_process.py covers the happy path; no edge tests exist yet. Changes only landing_process.py and adds tests/test_landing_process_edge.py.

## DONE WHEN
- tests/test_landing_process_edge.py passes
- run returns a structured result rather than raising for None, empty and malformed input
- missing worktrees and bad note shapes do not crash the process
- python3 -m pytest -q tests/test_landing_process_edge.py tests/test_landing_process.py passes

## FILES
- superleader/landing_process.py (changed)
- tests/test_landing_process_edge.py (new)

## CHECK
`python3 -m pytest -q tests/test_landing_process_edge.py tests/test_landing_process.py`