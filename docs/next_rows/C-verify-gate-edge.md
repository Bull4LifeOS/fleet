# Harden superleader/verify_gate.py: edge cases and bad input

## INTENT
Harden `superleader/verify_gate.py` so `verdict` survives missing notes, malformed note shapes, None inputs, wrong-typed actors, and unusual exit-code spellings instead of raising, matching edge-case coverage already given to `land_gate` and sibling modules. A verify gate feeding on messy board notes should return a refuse verdict with a reason, not crash.

## OPEN ROWS
Builds on `superleader/verify_gate.py` (`verdict`, `check_note`) and its existing `tests/test_verify_gate.py`; the module is already implemented and hardened in place, and this row adds the missing edge-case test file. Standard library only; no network.

## DONE WHEN
- missing, empty or wrong-typed notes yield a `refuse` verdict with a reason instead of raising
- structured and plain-string note shapes are both parsed without crashing
- author detection falls back safely when no READY note is present
- `python3 -m pytest -q tests/test_verify_gate_edge.py tests/test_verify_gate.py` passes

## FILES
- superleader/verify_gate.py
- tests/test_verify_gate_edge.py (new)

## CHECK
`python3 -m pytest -q tests/test_verify_gate_edge.py tests/test_verify_gate.py`