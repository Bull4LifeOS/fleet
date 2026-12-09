# B: Run one agent on one row

## INTENT
Add superleader.agent_run to orchestrate a single agent run on a single board row: read the row, build the prompt with agent_prompt, select the adapter through agent_registry, run it with a timeout and working directory, and return a result object carrying status, output and duration. This gives the lead a single call to hand out a row.

## OPEN ROWS
New module only. It builds on agent_prompt, agent_registry and agent_adapter but does not change them. Disjoint from the shell adapter and registry rows.

## DONE WHEN
- tests/test_agent_run.py passes, covering prompt building, adapter selection, result fields and timeout handling.
- agent_run.run_row accepts a board row mapping and an agent name and returns a result with status.

## FILES
- superleader/agent_run.py (new)
- tests/test_agent_run.py (new)

## CHECK
`python3 -m pytest -q tests/test_agent_run.py`