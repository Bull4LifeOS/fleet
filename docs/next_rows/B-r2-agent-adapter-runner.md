# Shared runner for headless agent adapters

INTENT: Provide superleader.agent_adapter, the shared runner the four landed adapters already call: AgentResult with status, returncode, stdout, stderr, command, duration and timed_out, plus run_command(argv, timeout=None, cwd=None, env=None), run_shell(command, timeout=None, cwd=None, env=None) and parse_status(text, returncode), where a RESULT line in stdout or stderr wins over the exit code, a timeout kills the whole process group and means failed, timeout=None uses a 300 second default, and a missing or empty command returns failed instead of raising, so adapter run calls work instead of their tests skipping.

OPEN ROWS: tests/test_agent_adapter.py is already in the repo and pins this contract field by field, and the opencode, claude, codex and aider adapter tests import this module with pytest.importorskip; this brief implements that module and changes none of the adapters. The sibling B-r2 registry, prompt and CLI briefs assume this API and guard their run tests with importorskip until it lands.

DONE WHEN:
- `python3 -m pytest -q tests/test_agent_adapter.py` passes covering a successful fake run, a RESULT override on stdout and stderr, a timeout with partial output and a killed process group, a missing executable, an empty command, cwd and env passthrough, shell pipes and AgentResult fields, with every process test using a fake executable under tmp_path
- `python3 -c "from superleader.agent_adapter import AgentResult, parse_status, run_command, run_shell"` exits 0
- `python3 -m pytest -q tests/test_opencode_adapter.py tests/test_claude_adapter.py tests/test_codex_adapter.py tests/test_aider_adapter.py` passes and runs their fake-executable run tests rather than skipping the files
- `python3 -m pytest -q` stays green with standard library only and no network

FILES:
- superleader/agent_adapter.py (new)

CHECK: `python3 -m pytest -q tests/test_agent_adapter.py tests/test_opencode_adapter.py tests/test_claude_adapter.py tests/test_codex_adapter.py tests/test_aider_adapter.py`
