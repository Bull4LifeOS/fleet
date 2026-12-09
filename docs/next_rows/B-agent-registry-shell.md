# B-agent-registry-shell: register the shell adapter by name

## INTENT
`superleader.agent_registry` names only the four CLI adapters, so a plain shell adapter
cannot be selected by name even after it lands. Add `shell` to its names, lookup table, and
import, routing `build_command` and `run` to `superleader.shell_adapter` with a lazy import
that degrades gracefully when that module is absent.

## OPEN ROWS
`superleader.shell_adapter.py` is owned by the shell adapter row; this row imports it lazily
and does not require it to land first. `superleader/agent_registry.py` is changed only by
this row. Sibling registry test rows add tests only and do not edit the module.

## DONE WHEN
- `agent_registry.list_names()` includes `shell`.
- `agent_registry.get_adapter("shell")` returns the shell adapter module when available.
- `agent_registry.build_command("shell", target)` and `run(...)` delegate correctly.
- A missing shell adapter raises a clear error instead of crashing the import.
- `python3 -m pytest tests/test_agent_registry_shell.py tests/test_agent_registry.py -q` passes.

## FILES
- superleader/agent_registry.py
- tests/test_agent_registry_shell.py (new)

## CHECK
`python3 -m pytest tests/test_agent_registry_shell.py tests/test_agent_registry.py -q`