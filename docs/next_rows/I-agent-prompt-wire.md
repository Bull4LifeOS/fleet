# INTENT
Plan module `agent_prompt.py`: `superleader/agent_prompt.py` is a live module used by `agent_run.py`, documentation, and examples (`examples/howto_run_row.py`), building the single prompt a headless agent receives for one row.

# OPEN ROWS
- none

# DONE WHEN
- The module status is recorded as live and tested.
- `python3 -m pytest -q tests/test_agent_prompt.py` passes successfully.

# FILES
- superleader/agent_prompt.py
- tests/test_agent_prompt.py

# CHECK
python3 -m pytest -q tests/test_agent_prompt.py
