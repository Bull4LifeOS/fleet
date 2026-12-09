# B: Shell command agent adapter

## INTENT
Add superleader.shell_adapter, a headless adapter for a plain shell command: build a command line from a row or command string, run it through agent_adapter with a timeout, capture output, and report done, blocked or failed like the other adapters. This covers users whose agent is a script or a make target rather than a dedicated CLI.

## OPEN ROWS
New module plus its tests. Does not change agent_adapter or the registry; registration is a separate row. Disjoint files.

## DONE WHEN
- tests/test_shell_adapter.py passes, covering build_command for strings and mappings, extra args, and run success/failure/timeout.
- shell_adapter.run returns an AgentResult with status derived from RESULT lines or exit code.

## FILES
- superleader/shell_adapter.py (new)
- tests/test_shell_adapter.py (new)

## CHECK
`python3 -m pytest -q tests/test_shell_adapter.py`