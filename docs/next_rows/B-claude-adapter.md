# Claude Code CLI headless adapter

INTENT: Add a headless adapter for the Claude Code CLI that builds its command line from a row, runs it through the shared agent adapter with a timeout, captures output and reports done, blocked or failed, so a free seat can drive Claude Code on one row without a person.

OPEN ROWS: needs docs/next_rows/B-agent-adapter.md to have landed; its tests import superleader.agent_adapter with pytest.importorskip so they skip when that row has not landed; does not touch the other B adapter modules. Implements run(target, executable="claude", timeout=..., cwd=None, env=None, extra_args=()) and build_command(target, executable="claude", extra_args=()) in superleader/claude_adapter.py; target may be a mapping with id, title and body or a prompt string. Default command is `claude -p <prompt>` with extra_args appended; status comes from the shared runner.

DONE WHEN:
- tests/test_claude_adapter.py passes using a fake executable, covering command construction, a successful run, a failed run, a timeout and status parsing
- the test file skips through pytest.importorskip when superleader.agent_adapter is missing
- python3 -m pytest -q stays green

FILES:
- superleader/claude_adapter.py (new)
- tests/test_claude_adapter.py (new)
CHECK: `python3 -m pytest tests/test_claude_adapter.py -q`