# B: Agent registry shell entry

## INTENT
Register the shell adapter in superleader.agent_registry once it exists: add "shell" to the known names and lookup, pass build_command and run through to superleader.shell_adapter, and update the registry tests so the five adapters are covered. This lets a lead select a plain shell command agent by name like any other.

## OPEN ROWS
Depends on B-shell-adapter landing first. Modifies only agent_registry.py and its test file. No other row changes the registry.

## DONE WHEN
- tests/test_agent_registry.py passes with "shell" included in list_names and build_command/run passthrough.
- reg.get_adapter("shell") returns superleader.shell_adapter.

## FILES
- superleader/agent_registry.py
- tests/test_agent_registry.py

## CHECK
`python3 -m pytest -q tests/test_agent_registry.py`