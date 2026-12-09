INTENT: add a plain shell adapter that builds a shell command line and runs it through the shared runner, reporting done, blocked or failed like the other adapters.
OPEN ROWS: agent_adapter provides run_shell; agent_registry lists only opencode, claude, codex and aider; agent_prompt builds prompts. This row adds shell_adapter.py and its tests only.
DONE WHEN:
- shell_adapter builds a command from a row or prompt string
- shell_adapter runs a fake shell command and reports status
- tests/test_shell_adapter.py passes
FILES: superleader/shell_adapter.py (new), tests/test_shell_adapter.py (new)
CHECK: python3 -m pytest tests/test_shell_adapter.py -q
