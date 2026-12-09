# Register the shell adapter in the agent registry

INTENT: Extend superleader/agent_registry.py to include the shell adapter under a shell name and alias, so a lead can select a plain shell command agent the same way as opencode, claude, codex or aider, while keeping build_command and run passing arguments through unchanged.

OPEN ROWS: superleader/agent_registry.py currently registers only four adapters and its list_names, get_adapter, build_command and run functions route through ADAPTERS and _LOOKUP; the shell adapter module is being added by a sibling brief. This brief only changes agent_registry.py and its tests. Sibling area B briefs add shell_adapter.py and the integration suite, not the registry.

DONE WHEN:
- tests/test_agent_registry_shell.py passes, asserting shell appears in list_names and get_adapter("shell") returns the shell adapter module
- the same test asserts build_command and run pass executable, timeout, cwd, env and extra_args through to the shell adapter
- `python3 -m pytest -q` passes with standard library only

FILES:
- superleader/agent_registry.py
- tests/test_agent_registry_shell.py (new)

CHECK: `python3 -m pytest -q tests/test_agent_registry_shell.py tests/test_agent_registry.py`