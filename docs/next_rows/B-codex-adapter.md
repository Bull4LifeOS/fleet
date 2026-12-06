# Codex CLI headless adapter

INTENT: Add a headless adapter for the Codex CLI that builds its command line from a row, runs it through the shared agent adapter with a timeout, captures output and reports done, blocked or failed, so a free seat can drive Codex on one row without a person.

OPEN ROWS: needs docs/next_rows/B-agent-adapter.md to have landed; its tests import superleader.agent_adapter with pytest.importorskip so they skip when that row has not landed; does not touch the other B adapter modules. Implements run(target, executable="codex", timeout=..., cwd=None, env=None, extra_args=()) and build_command(target, executable="codex", extra_args=()) in superleader/codex_adapter.py; target may be a mapping with id, title and body or a prompt string. Default command is `codex exec <prompt>` with extra_args appended; status comes from the shared runner.

DONE WHEN:
- tests/test_codex_adapter.py passes using a fake executable, covering command construction, a successful run, a failed run, a timeout and status parsing
- the test file skips through pytest.importorskip when superleader.agent_adapter is missing
- python3 -m pytest -q stays green

FILES:
- superleader/codex_adapter.py (new)
- tests/test_codex_adapter.py (new)
CHECK: `python3 -m pytest tests/test_codex_adapter.py -q`