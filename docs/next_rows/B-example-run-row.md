# B-example-run-row: a runnable walkthrough of one row through one agent

## INTENT
The run-row loop is the heart of a fleet, but no shipped example claims a real
SQLite row, runs a fake agent against it, and prints the note that came back.
This row adds a runnable example that does exactly that with a temporary board
and a temporary executable, so a new user can see the claim, the prompt, the
status, and the READY note without installing an agent or touching a network.

## OPEN ROWS
- B-agent-runner supplies the runner the fake agent exercises.
- B-howto-run-row explains the same loop in prose.
- B-agent-run-hardening changes the error path this example does not exercise.
- A-board-example-own shows the board alone; this example adds the agent run.

## DONE WHEN
- `python3 -m pytest -q tests/test_example_run_row.py` passes, running the example as a subprocess with no traceback.
- The output shows a claimed row, a `done` status, and a READY note on the same row.
- `python3 -m pytest -q` stays green.

## FILES
- examples/howto_run_row.py (new)
- tests/test_example_run_row.py (new)

## CHECK
`python3 -m pytest -q tests/test_example_run_row.py && python3 -m pytest -q`
