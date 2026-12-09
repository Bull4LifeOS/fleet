# B-shell-adapter: run a plain shell command as an agent

## INTENT
The master goal names a plain shell command as one of the agent kinds, but the
registry knows only OpenCode, Claude Code, Codex and Aider. A user with a small
local script or a wrapper command has no way to put it on a row. This row adds
a shell adapter that builds one argv from a prompt or row, runs it through the
shared runner with a timeout, and registers the `shell` and `sh` names.

## OPEN ROWS
- B-agent-runner provides `run_command`; this adapter must not start a process
  itself.
- B-example-shell and B-shell-doc show the new adapter to a user.
- B-agent-adapters-contract parametrizes over every registered name, so the
  registry change must keep that test green.

## DONE WHEN
- `python3 -m pytest -q tests/test_shell_adapter.py` passes, including a fake executable that prints `RESULT: done`.
- `python3 -m pytest -q tests/test_agent_registry.py` passes with `shell` in the known names and `sh` as an alias.
- `python3 -m pytest -q` stays green.

## FILES
- superleader/shell_adapter.py (new)
- superleader/agent_registry.py
- tests/test_shell_adapter.py (new)
- tests/test_agent_registry.py

## CHECK
`python3 -m pytest -q tests/test_shell_adapter.py tests/test_agent_registry.py && python3 -m pytest -q`
