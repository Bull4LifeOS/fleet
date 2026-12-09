# B: plain shell command adapter

## INTENT
Create superleader/shell_adapter.py implementing build_command and run so a free seat can drive any plain shell command headless on one row, building an argv from the row prompt or an explicit command, with a timeout, captured output, and done, blocked or failed status via the shared agent_adapter runner.

## OPEN ROWS
The four CLI adapters already follow this shape and hand commands to agent_adapter; a shell command has no fixed executable, so it takes the command from the row or arguments and still uses the same runner and RESULT-line contract. Sibling area B briefs touch agent_adapter, agent_registry and agent_run.

## DONE WHEN
- build_command returns the configured shell command argv and run reports status from RESULT or exit code
- a timeout kills the process group and reports failed
- tests/test_shell_adapter.py passes

## FILES
- superleader/shell_adapter.py (new)
- tests/test_shell_adapter.py (new)

## CHECK
`python3 -m pytest -q tests/test_shell_adapter.py` then `python3 -m pytest -q`