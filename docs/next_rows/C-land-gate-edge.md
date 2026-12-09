# Harden superleader/land_gate.py: edge cases and bad input

## INTENT
Harden `superleader/land_gate.py` so `decide` survives missing or malformed notes, None inputs, wrong-typed boards, and unusual sha prefixes instead of raising, matching edge-case coverage already given to `landing_decide`, `landing_apply` and `landing_runner`. The gate is the last check before a merge, so bad input must become a `hold` verdict with a reason, not a crash.

## OPEN ROWS
Builds on `superleader/land_gate.py` (`decide`) and its existing `tests/test_land_gate.py`; the module is already implemented and hardened in place, and this row adds the missing edge-case test file. Standard library only; no network.

## DONE WHEN
- missing, empty or wrong-typed notes yield a `hold` verdict with a reason instead of raising
- a `READY` without a preceding `SEEN`, or a `FIX` after `READY`, yields `hold`
- sha prefix matching of at least seven characters still works for messy input
- `python3 -m pytest -q tests/test_land_gate_edge.py tests/test_land_gate.py` passes

## FILES
- superleader/land_gate.py
- tests/test_land_gate_edge.py (new)

## CHECK
`python3 -m pytest -q tests/test_land_gate_edge.py tests/test_land_gate.py`