## INTENT
Retire superleader/agent_registry.py: its callers (agent_run and agent_preflight) are both retired this round, and burst/supervisor.py names the opencode adapter directly instead of through a registry; adapter lookup is not a measured gap (47% commit rate, 41% no-change doors, 1560s first write), so the module gains nothing.

## OPEN ROWS
none (no open row touches these files).

## DONE WHEN
- Delete superleader/agent_registry.py and the test files listed below.
- Remove every import of agent_registry inside superleader/ (including any cli.py dispatch line).
- The full test suite passes.

## FILES
- superleader/agent_registry.py
- tests/test_agent_registry.py
- tests/test_agent_registry_shell.py
- tests/test_docs_agent_registry.py
- tests/test_git6_agent_registry_bytes_name_1215.py
- superleader/agent_run.py (import of agent_registry removed)
- superleader/agent_preflight.py (import of agent_registry removed)

## CHECK
python -m pytest -q
