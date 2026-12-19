## INTENT
Retire superleader/aider_adapter.py: its only importer is agent_registry, retired this round, and burst/supervisor.py drives the opencode CLI directly instead of through adapters; an Aider command builder is not a measured gap (47% commit rate, 41% no-change doors, 1560s first write), so the module gains nothing.

## OPEN ROWS
none (no open row touches these files).

## DONE WHEN
- Delete superleader/aider_adapter.py and the test files listed below.
- Remove every import of aider_adapter inside superleader/ (including any cli.py dispatch line).
- The full test suite passes.

## FILES
- superleader/aider_adapter.py
- tests/test_aider_adapter.py
- tests/test_aider_adapter_edge.py
- superleader/agent_registry.py (import of aider_adapter removed)

## CHECK
python -m pytest -q
