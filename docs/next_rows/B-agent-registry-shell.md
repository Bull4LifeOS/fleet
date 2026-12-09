INTENT: register the shell adapter in agent_registry so a lead can select "shell" by name and build or run a shell command through the registry.
OPEN ROWS: agent_registry currently maps four adapters and rejects shell; shell_adapter lands in its own row. Only this row changes agent_registry.py and its tests.
DONE WHEN:
- "shell" appears in list_names and resolves to shell_adapter
- registry build_command and run pass through for shell
- tests/test_agent_registry.py passes
FILES: superleader/agent_registry.py, tests/test_agent_registry.py
CHECK: python3 -m pytest tests/test_agent_registry.py -q
