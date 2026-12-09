## INTENT
Harden superleader/agent_registry.py against a duplicate agent id, a None entry, and a name with odd whitespace so the registry stays unique and usable on messy input.

## OPEN ROWS
Tests superleader/agent_registry only; FILES are disjoint from every other row.

## DONE WHEN
- `tests/test_agent_registry_edge.py` passes under `python3 -m pytest -q` with cases for a duplicate id, a None agent, and a name with surrounding whitespace.
- The new tests import superleader.agent_registry and assert safe handling, not a crash.

## FILES
- tests/test_agent_registry_edge.py (new)

## CHECK
`python3 -m pytest -q tests/test_agent_registry_edge.py`
