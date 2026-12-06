# Agent adapter base and shell command runner

INTENT: Provide the shared runner every headless agent adapter uses to start one agent on one row, capture its output, enforce a timeout and report a done, blocked or failed result, plus a plain shell command adapter built on it, so the five B adapters share one code path and tests stay small.

OPEN ROWS: area B in docs/MASTER_GOAL.md; the OpenCode, Claude Code CLI, Codex CLI and Aider adapter rows build on this one; no other open row touches superleader/agent_adapter.py or tests/test_agent_adapter.py. Implements AgentResult (status, returncode, stdout, stderr, command, duration, timed_out), run_command(argv, timeout=..., cwd=None, env=None), run_shell(command, timeout=..., cwd=None, env=None), parse_status(text, returncode), with status mapping: a RESULT: done, blocked or failed line in combined output wins, else exit code 0 means done and non-zero means failed, and a timeout means failed. Uses only the standard library and starts each child in its own session so a timeout kills the whole process group.

DONE WHEN:
- tests/test_agent_adapter.py passes, covering a successful run, a non-zero exit, a timeout, output capture and status parsing
- every test uses a fake executable (a small Python script) and touches no real agent and no network
- python3 -m pytest -q stays green

FILES:
- superleader/agent_adapter.py (new)
- tests/test_agent_adapter.py (new)
CHECK: `python3 -m pytest tests/test_agent_adapter.py -q`