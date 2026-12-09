# Cross-adapter integration tests for agent runs

## INTENT
Add tests/test_agent_adapter_integration.py that drives every landed adapter through a fake executable and asserts a consistent AgentResult across opencode, claude, codex, aider and the shared runner, so the common contract is verified end to end without installing any real agent or touching the network.

## OPEN ROWS
The adapter modules and agent_registry already exist; agent_adapter is added by the sibling runner row. This row adds an integration test file only and changes no production module, keeping file sets disjoint from the runner and registry hardening briefs.

## DONE WHEN
- tests/test_agent_adapter_integration.py runs each adapter against a fake executable that prints RESULT done and asserts status done and captured output
- tests/test_agent_adapter_integration.py asserts a RESULT blocked line yields blocked status even on non-zero exit for every adapter
- `python3 -m pytest -q tests/test_agent_adapter_integration.py` passes with standard library only and no network

## FILES
- tests/test_agent_adapter_integration.py (new)

## CHECK
`python3 -m pytest -q tests/test_agent_adapter_integration.py`
