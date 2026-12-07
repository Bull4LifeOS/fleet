# Name every agent adapter in one registry

INTENT: Add superleader.agent_registry mapping the names opencode, claude, codex and aider to their landed adapter modules, with list_names() returning those four names in that order, get_adapter(name) returning the module, build_command(name, target, executable=None, extra_args=()) and run(name, target, executable=None, timeout=None, cwd=None, env=None, extra_args=()) passing through to the adapter, so a lead selects an agent by a config or command line name instead of importing modules, and an unknown name raises ValueError naming the bad name and every known name.

OPEN ROWS: Builds on the landed opencode_adapter, claude_adapter, codex_adapter and aider_adapter modules and their build_command and run functions; names are matched stripped and case-insensitively with hyphens treated as underscores, so claude-code and open-code are aliases. A None executable or timeout is omitted or passed through so adapter defaults apply rather than putting None into argv. It needs the B-r2 agent runner for its run test only, guarded with pytest.importorskip inside that test. No other B-r2 brief lists superleader/agent_registry.py or its test.

DONE WHEN:
- `python3 -m pytest -q tests/test_agent_registry.py` passes covering list_names order, get_adapter returning each landed module, alias and case handling, build_command passthrough with a fake executable path and with the adapter default executable, and an unknown name raising ValueError that names the bad name and lists all four known names
- tests/test_agent_registry.py runs one adapter through a fake executable under tmp_path printing a RESULT line and asserts the returned status, skipping that run test with pytest.importorskip when superleader.agent_adapter is unavailable and touching no real agent and no network
- `python3 -m pytest -q` stays green with standard library only

FILES:
- superleader/agent_registry.py (new)
- tests/test_agent_registry.py (new)

CHECK: `python3 -m pytest -q tests/test_agent_registry.py`
