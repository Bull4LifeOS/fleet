# G-shell-adapter-retire.md: retire the plain-shell adapter nothing runs

## INTENT
superleader/shell_adapter.py turns a row or prompt into a plain shell command line, with the shared runner handling process, timeout, capture and status. Nothing needs it live: its only importer is superleader/agent_registry.py, which has no caller in burst/, study/ or .github/, and the live harness drives its agent turns through burst/supervisor.py directly instead of the adapter registry. The docs/howto/shell-agent.md page documents only this module. The measured gaps (47 % of seat-hours left a commit, 41 % went to doors that ended with no change, a good turn's first write at a median 1560 s) are not a missing shell adapter, so this dead module, its registry wiring, its doc page and tests are retired.

## OPEN ROWS
none among filed rows for the files this row names.

## DONE WHEN
- superleader/shell_adapter.py and tests/test_shell_adapter.py are deleted.
- superleader/agent_registry.py no longer imports or offers the `shell`/`shellcommand` adapters, and `python -m pytest -q tests/test_agent_registry.py` passes with no test file changed.
- tests/test_agent_registry_shell.py and tests/test_example_shell_agent.py are deleted.
- docs/howto/shell-agent.md is deleted and tests/test_docs_shell_agent.py is deleted.
- No import of shell_adapter remains under superleader/: `git grep -n "shell_adapter" -- superleader` prints nothing.
- `python -m pytest -q tests/` passes whole.

## FILES
- superleader/shell_adapter.py (deleted)
- tests/test_shell_adapter.py (deleted)
- superleader/agent_registry.py (edited)
- tests/test_agent_registry_shell.py (deleted)
- tests/test_example_shell_agent.py (deleted)
- docs/howto/shell-agent.md (deleted)
- tests/test_docs_shell_agent.py (deleted)

## CHECK
python -m pytest -q tests/