# Harden effort_scale.py: edge cases and bad input

## INTENT
Add edge-case tests for `superleader/effort_scale.py` covering cap values, row dicts, aliases, empty input, unicode kinds and bad types, so hardening matches the other modules and an unclear brief never buys a swarm.

## OPEN ROWS
`superleader/effort_scale.py` already exists with `base_for`, `agents_for`, `plan`, `kinds` and `ALIASES`; no other row touches it now. Sibling hardening rows touch other modules only.

## DONE WHEN
- `tests/test_effort_scale_edge.py` passes, covering missing and non-numeric caps, row dicts without ids or kinds, plain ids, aliases, empty and None input, unicode kinds, and a cap of zero or less
- every count stays at or below the cap and an unknown kind still yields one agent
- `python3 -m pytest -q` stays green with the standard library only

## FILES
- tests/test_effort_scale_edge.py (new)

## CHECK
`python3 -m pytest -q tests/test_effort_scale_edge.py` then `python3 -m pytest -q`