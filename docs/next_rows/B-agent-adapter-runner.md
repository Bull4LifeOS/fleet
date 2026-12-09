# The shared agent adapter runner

## INTENT
Build the shared runner `superleader/agent_adapter.py` that every landed headless adapter
imports, so the kit can start an agent on a row instead of only building its command line.
`run_command(argv, timeout, cwd, env)` starts the process in its own session, captures stdout
and stderr separately, enforces the timeout by killing the whole process group, and reads the
`RESULT:` line from either stream as the status; `run_shell(command, timeout)` does the same
for one plain shell command; `parse_status(text, returncode)` is the status rule, a `RESULT:`
line winning over the exit code and a zero exit standing for done when no line is printed;
`AgentResult` carries status, returncode, stdout, stderr, command, duration and timed_out. Six
test files skip today for want of this module and every adapter's `run` raises a clear
`RuntimeError` without it, so area B cannot start a single agent until this row lands.

## OPEN ROWS
This row creates the one module and changes no other file. `tests/test_agent_adapter.py`
already pins the whole contract in 259 lines and is skipped today, so the row is finished when
that file runs green; the file's own module-level `importorskip` must no longer trigger, and
the process-group test it carries stays skipped on platforms without process groups. The four
adapters (`opencode_adapter`, `claude_adapter`, `codex_adapter`, `aider_adapter`) and
`agent_registry` call `run_command` and keep their own tests; each already raises the clear
`RuntimeError` naming this module when it is missing, so those error tests keep passing either
way. Sibling brief B-agent-run-row builds on this runner to drive one agent on one board row
and guards its own tests on this module, and B-registry-edge-tests adds no dependency on it.
No other brief in this round lists this path.

## DONE WHEN
- `python3 -m pytest -q tests/test_agent_adapter.py` passes with no skip, covering a done run, a zero exit with no `RESULT:` line, a non-zero exit with no line meaning failed, a line overriding the exit code in both directions, a line on stderr, stdout and stderr kept separate, and a timeout reporting failed with partial output
- the timeout test that kills the whole process group passes on platforms with process groups, and the missing-executable and empty-command cases report `failed` with a non-zero returncode instead of raising
- `python3 -m pytest -q tests/test_opencode_adapter.py tests/test_claude_adapter.py tests/test_codex_adapter.py tests/test_aider_adapter.py tests/test_agent_registry.py` passes with no skip, running each adapter's `run` against its own fake executable
- `python3 -m pytest -q` stays green with the standard library only, no network, and no real agent executable started by any test

## FILES
- superleader/agent_adapter.py (new)
- tests/test_agent_adapter.py (existing)

## CHECK
`python3 -m pytest -q tests/test_agent_adapter.py tests/test_opencode_adapter.py tests/test_claude_adapter.py tests/test_codex_adapter.py tests/test_aider_adapter.py tests/test_agent_registry.py` then `python3 -m pytest -q`