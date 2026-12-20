# INTENT
Plan module `agent_adapter.py`: check its callers and live usage in the SuperLeader harness. `superleader/agent_adapter.py` is a live module used by adapter modules (`aider_adapter.py`, `codex_adapter.py`, `claude_adapter.py`) and referenced in examples, providing shared runner functionality for headless agent execution.

# OPEN ROWS
- none

# DONE WHEN
- The module status is recorded in the plan file, confirming it is live and called by adapters and examples.
- `python3 -m pytest -q tests/test_agent_adapter.py` passes successfully.

# FILES
- superleader/agent_adapter.py
- tests/test_agent_adapter.py

# CHECK
python3 -m pytest -q tests/test_agent_adapter.py
