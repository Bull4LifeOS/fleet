# Shell command agent adapter

INTENT: Add superleader/shell_adapter.py that builds a command line from a row and a shell command template, sets a timeout, captures stdout and stderr, and reports done, blocked or failed, so a lead can run any agent or script that is not one of the named adapters.

OPEN ROWS: superleader/agent_registry.py registers opencode, claude, codex and aider adapters but no shell adapter; superleader/agent_prompt.py builds the prompt handed to an agent; landing_runner shows the run-and-capture pattern. Sibling area B briefs touch agent_registry.py and a new run-row module, not shell_adapter.py.

DONE WHEN:
- tests/test_shell_adapter.py passes using a fake executable (a small Python script) only, with no network
- the same test asserts done, blocked and failed outcomes, timeout handling and captured stdout and stderr
- `python3 -m pytest -q` passes with standard library only

FILES:
- superleader/shell_adapter.py (new)
- tests/test_shell_adapter.py (new)

CHECK: `python3 -m pytest -q tests/test_shell_adapter.py`