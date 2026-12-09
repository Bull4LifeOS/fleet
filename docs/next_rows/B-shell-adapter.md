# Plain shell command adapter

## INTENT
Add superleader/shell_adapter.py that turns a row or prompt string into a shell command argv and runs it through superleader.agent_adapter.run_shell, so a lead can run a plain shell command as one of the five agent adapters from the master goal and read a done, blocked or failed status exactly like the CLI adapters.

## OPEN ROWS
superleader.agent_adapter provides run_shell and the shared AgentResult contract; the four CLI adapters and agent_registry already define the common build_command and run shape. This row adds a new module and its test file only, leaving registry registration to a follow-up integration row.

## DONE WHEN
- superleader/shell_adapter.py implements build_command and run matching the shape used by the CLI adapters
- tests/test_shell_adapter.py covers a successful RESULT line, a non-zero exit and a timeout using fake shell commands
- `python3 -m pytest -q tests/test_shell_adapter.py` passes with standard library only and no network

## FILES
- superleader/shell_adapter.py (new)
- tests/test_shell_adapter.py (new)

## CHECK
`python3 -m pytest -q tests/test_shell_adapter.py`
