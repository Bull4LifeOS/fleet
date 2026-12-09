# Harden superleader/landing_process.py: edge cases and bad input

## INTENT
Harden `superleader/landing_process.py` so `process_queue` and `process_row` survive missing queue files, malformed records, wrong-typed boards, non-git repositories, and bad configuration instead of raising, matching edge-case coverage already given to sibling landing modules. A landing pass over messy input should return structured results, not crash the lead.

## OPEN ROWS
Builds on `superleader/landing_process.py` (`process_queue`, `process_row`) and its existing `tests/test_landing_process.py`; the module is already implemented and hardened in place, and this row adds the missing edge-case test file. Standard library only; temp git repos only, no network.

## DONE WHEN
- a missing or empty queue file yields an empty result without raising
- malformed records and wrong-typed boards are skipped or reported, not crashed on
- a non-git or dirty repository yields a structured failure result
- `python3 -m pytest -q tests/test_landing_process_edge.py tests/test_landing_process.py` passes

## FILES
- superleader/landing_process.py
- tests/test_landing_process_edge.py (new)

## CHECK
`python3 -m pytest -q tests/test_landing_process_edge.py tests/test_landing_process.py`