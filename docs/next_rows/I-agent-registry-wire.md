# INTENT
Plan module `agent_registry.py`: `superleader/agent_registry.py` is a live module used by `agent_run.py`, CLI dispatch, and examples to list names and build commands for agent runners.

# OPEN ROWS
- none

# DONE WHEN
- The module status is recorded as live and tested.
- `python3 -m pytest -q tests/test_agent_registry.py` passes successfully.

# FILES
- superleader/agent_registry.py
- tests/test_agent_registry.py

# CHECK
python3 -m pytest -q tests/test_agent_registry.py
