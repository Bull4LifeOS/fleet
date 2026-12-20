# I-agent-cluster-retire.md

### INTENT
Retire the `agent_*` module stack (`agent_adapter.py`, `agent_prompt.py`, `agent_registry.py`, `agent_run.py`, `aider_adapter.py`, `claude_adapter.py`, `codex_adapter.py`). These modules are currently unused in the live runner harness (`burst/supervisor.py`) and serve only deprecated or unused agent integration paths. Their functionality is superseded by the current runner architecture.

### OPEN ROWS
t_2612200457016190b2, t_2612201214274f846d

### DONE WHEN
- `agent_adapter.py`, `agent_prompt.py`, `agent_registry.py`, `agent_run.py`, `aider_adapter.py`, `claude_adapter.py`, `codex_adapter.py` are deleted.
- All imports of these modules are removed from `superleader/` and `examples/`.
- The full test suite passes.
- `tests/retired_modules.txt` is updated.

### FILES
- superleader/agent_adapter.py
- superleader/agent_prompt.py
- superleader/agent_registry.py
- superleader/agent_run.py
- superleader/aider_adapter.py
- superleader/claude_adapter.py
- superleader/codex_adapter.py
- tests/test_agent_registry.py
- tests/retired_modules.txt
- examples/howto_run_row.py
- docs/howto/agent-registry.md
- docs/howto/agents.md
- docs/howto/run-row.md

### CHECK
python -m pytest -q tests/
