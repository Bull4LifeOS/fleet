# B-example-shell: a runnable walkthrough of the shell adapter

## INTENT
A plain shell command is the simplest agent a user can run, but there is no
example that shows how its argv is built, how the timeout is passed, and how a
`RESULT:` line becomes a status. This row adds a runnable example that writes a
small fake script under a temporary folder and drives it through the shell
adapter, so a user can copy the shape for their own command.

## OPEN ROWS
- B-shell-adapter provides the adapter this example imports.
- B-agent-runner provides the runner that reads the fake script's output.
- B-shell-doc explains the same adapter in prose.

## DONE WHEN
- `python3 -m pytest -q tests/test_example_shell_agent.py` passes, running the example as a subprocess with no traceback.
- The output shows the built argv, the timeout, and a `done` status from `RESULT: done`.
- `python3 -m pytest -q` stays green.

## FILES
- examples/howto_shell_agent.py (new)
- tests/test_example_shell_agent.py (new)

## CHECK
`python3 -m pytest -q tests/test_example_shell_agent.py && python3 -m pytest -q`
