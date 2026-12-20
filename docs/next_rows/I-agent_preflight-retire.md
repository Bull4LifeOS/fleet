# INTENT
The module superleader/agent_preflight.py is orphaned: its preflight responsibilities are fully covered and exceeded by burst/supervisor.py and study/worker.py, with zero callers anywhere in superleader/, burst/, study/, or .github/. Retiring it removes dead code, its test file tests/test_agent_preflight.py, and updates retired_modules.txt.

# OPEN ROWS
none: no open row touches these files

# DONE WHEN
- superleader/agent_preflight.py and tests/test_agent_preflight.py are deleted from the repository.
- tests/retired_modules.txt contains superleader/agent_preflight.py.
- python3 -m pytest -q passes fully across the entire test suite.

# FILES
- superleader/agent_preflight.py
- tests/test_agent_preflight.py
- tests/retired_modules.txt

# CHECK
python3 -m pytest -q
