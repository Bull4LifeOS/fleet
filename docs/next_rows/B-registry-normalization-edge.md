# Hardening for agent_registry edge cases

## INTENT
Add tests/test_agent_registry_edge.py covering unknown names, case and separator aliases, None and non-string inputs, and passthrough of executable, timeout, cwd, env and extra_args, so the registry's normalization and delegation contract is pinned beyond the existing base tests without changing production code.

## OPEN ROWS
superleader.agent_registry already exists and is covered by tests/test_agent_registry.py; the shared runner tests are skipped until agent_adapter lands. This row adds a new edge test file only and does not touch the registry module.

## DONE WHEN
- tests/test_agent_registry_edge.py asserts that unknown and None names raise ValueError naming the bad name and known names
- tests/test_agent_registry_edge.py asserts hyphen, underscore and case variants resolve to the canonical adapter
- tests/test_agent_registry_edge.py asserts build_command and run forward extra_args and a None executable or timeout cleanly
- `python3 -m pytest -q tests/test_agent_registry_edge.py` passes with standard library only and no network

## FILES
- tests/test_agent_registry_edge.py (new)

## CHECK
`python3 -m pytest -q tests/test_agent_registry_edge.py`
