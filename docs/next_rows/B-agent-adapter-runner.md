INTENT: implement the shared agent_adapter runner with AgentResult, run_command, parse_status and run_shell, so every headless adapter can start, time out and report a process.
OPEN ROWS: opencode, claude, codex and aider adapters import it optionally and raise RuntimeError when absent; agent_registry.run depends on it; tests/test_agent_adapter.py is skipped until it lands. No other row adds this module.
DONE WHEN:
- tests/test_agent_adapter.py passes
- adapters can run a fake executable through the runner
FILES: superleader/agent_adapter.py (new), tests/test_agent_adapter.py
CHECK: python3 -m pytest tests/test_agent_adapter.py -q
