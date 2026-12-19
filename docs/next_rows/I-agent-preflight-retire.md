## INTENT
Retire superleader/agent_preflight.py: no caller anywhere in burst/, study/, .github/ or superleader/ uses it, and the live harness (burst/supervisor.py) already runs agents through its own run_agent path; resolving or checking an adapter executable before a run is not one of the measured gaps (47% commit rate, 41% no-change doors, 1560s first write), so the module gains nothing.

## OPEN ROWS
none (no open row touches these files).

## DONE WHEN
- Delete superleader/agent_preflight.py and the test files listed below.
- Remove every import of agent_preflight inside superleader/ (including any cli.py dispatch line).
- The full test suite passes.

## FILES
- superleader/agent_preflight.py
- tests/test_agent_preflight.py

## CHECK
python -m pytest -q
