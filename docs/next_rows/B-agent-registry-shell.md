# B: register the shell agent adapter

## INTENT
Add a shell adapter to superleader.agent_registry so a plain shell command can be selected by name alongside opencode, claude, codex and aider, with build_command and run passing through to superleader.shell_adapter just like the other four adapters, importing shell_adapter lazily so the registry still loads before that module lands.

## OPEN ROWS
agent_registry currently maps only four adapter names and list_names reports four; master goal B requires a plain shell command adapter, and shell_adapter may land later, so the import must be lazy. Sibling area B briefs touch agent_adapter, agent_run and shell_adapter.

## DONE WHEN
- list_names includes shell and get_adapter("shell") returns shell_adapter
- build_command and run work for shell through the registry
- tests/test_agent_registry.py passes

## FILES
- superleader/agent_registry.py
- tests/test_agent_registry.py

## CHECK
`python3 -m pytest -q tests/test_agent_registry.py` then `python3 -m pytest -q`