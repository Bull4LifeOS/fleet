## INTENT
Retire superleader/shell_adapter.py: the plain-shell adapter has no caller in burst/, study/, .github/ or cli dispatch, and the live harness drives agents through the OpenCode CLI, so the adapter is unused.

## OPEN ROWS
none open in this worktree.

## DONE WHEN
- Delete superleader/shell_adapter.py and every test file listed in FILES.
- Remove the shell adapter from superleader/agent_registry.py (import, ADAPTERS entry, _LOOKUP entries, and the "shell" name in _NAMES) so the registry no longer references it.
- Remove every other import of shell_adapter inside superleader/ (none expected) and the cli dispatch entry (none expected).
- `python3 -m pytest -q` passes with the full suite green.

## FILES
- superleader/shell_adapter.py
- superleader/agent_registry.py
- tests/test_shell_adapter.py
- tests/test_agent_registry.py
- tests/test_agent_registry_shell.py
- tests/test_docs_shell_agent.py

## CHECK
python -m pytest -q
