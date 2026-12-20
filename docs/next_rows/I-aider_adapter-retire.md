INTENT
The superleader module aider_adapter is an unused helper with no callers in burst/, study/, or .github/, so it is retired along with agent_registry references.

OPEN
none: no open row touches these files

DONE WHEN
- superleader/aider_adapter.py and tests/test_aider_adapter.py are removed and references in superleader/agent_registry.py are removed.
- tests/retired_modules.txt lists superleader/aider_adapter.py.
- python3 -m pytest -q passes successfully across the test suite.

FILES
- superleader/aider_adapter.py
- tests/test_aider_adapter.py
- superleader/agent_registry.py
- tests/retired_modules.txt

CHECK
python3 -m pytest -q
