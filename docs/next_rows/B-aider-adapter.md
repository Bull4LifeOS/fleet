# Aider headless adapter

INTENT: Add a headless adapter for Aider that builds its command line from a row, runs it through the shared agent adapter with a timeout, captures output and reports done, blocked or failed, so a free seat can drive Aider on one row without a person.

OPEN ROWS: needs docs/next_rows/B-agent-adapter.md to have landed; its tests import superleader.agent_adapter with pytest.importorskip so they skip when that row has not landed; does not touch the other B adapter modules. Implements run(target, executable="aider", timeout=..., cwd=None, env=None, extra_args=()) and build_command(target, executable="aider", extra_args=()) in superleader/aider_adapter.py; target may be a mapping with id, title and body or a prompt string. Default command is `aider --message <prompt> --yes` with extra_args appended; status comes from the shared runner.

DONE WHEN:
- tests/test_aider_adapter.py passes using a fake executable, covering command construction, a successful run, a failed run, a timeout and status parsing
- the test file skips through pytest.importorskip when superleader.agent_adapter is missing
- python3 -m pytest -q stays green

FILES:
- superleader/aider_adapter.py (new)
- tests/test_aider_adapter.py (new)
CHECK: `python3 -m pytest tests/test_aider_adapter.py -q`