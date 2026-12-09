# B-agent-run-integration: pin end-to-end agent runs on a real board

## INTENT
`superleader.agent_run` joins a board row to an agent run, but its end-to-end behavior with
a fake executable and a real `SqliteBoard` is not pinned. Add
`tests/test_agent_run_integration.py` covering claim, note, and status propagation without
changing `agent_run.py`, so a hand-off regression cannot leave a row unclaimed or unnoted.

## OPEN ROWS
`superleader/agent_run.py` is owned by the run row; this row adds tests only and does not
edit it. Existing `tests/test_agent_run.py` covers the current contract.

## DONE WHEN
- `tests/test_agent_run_integration.py` proves a done run claims the row and posts one note.
- It proves a blocked run leaves the row claimed and notes the blocked status.
- `python3 -m pytest tests/test_agent_run_integration.py -q` passes.
- `python3 -m pytest -q` stays green.

## FILES
- tests/test_agent_run_integration.py (new)

## CHECK
`python3 -m pytest tests/test_agent_run_integration.py -q`