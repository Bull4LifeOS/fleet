# Adapter integration suite across all agents

INTENT: Add tests/test_adapter_integration.py that runs every registered adapter, including shell, against fake executables and asserts a common result shape with done, blocked and failed outcomes, so a lead can trust that swapping agents changes only the command line and not the result contract.

OPEN ROWS: superleader/agent_registry.py lists adapter names; each adapter exposes build_command and run; fake executables are small Python scripts already used by per-adapter tests. No cross-adapter test exists. This brief adds only a test file and changes no module.

DONE WHEN:
- tests/test_adapter_integration.py passes, exercising opencode, claude, codex, aider and shell with fake executables, with no network
- the same test asserts each result has status, stdout, stderr, returncode and timed_out fields
- `python3 -m pytest -q` passes with standard library only

FILES:
- tests/test_adapter_integration.py (new)

CHECK: `python3 -m pytest -q tests/test_adapter_integration.py`