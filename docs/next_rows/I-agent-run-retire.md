## INTENT
Retire superleader/agent_run.py: no caller anywhere in burst/, study/, .github/ or superleader/ uses it, and burst/supervisor.py already claims, runs, checks and pushes rows through run_row; a second run path is not a measured gap (47% commit rate, 41% no-change doors, 1560s first write), so the module gains nothing.

## OPEN ROWS
none (no open row touches these files).

## DONE WHEN
- Delete superleader/agent_run.py and the test files listed below.
- Remove every import of agent_run inside superleader/ (including any cli.py dispatch line).
- The full test suite passes.

## FILES
- superleader/agent_run.py
- tests/test_agent_run.py

## CHECK
python -m pytest -q
