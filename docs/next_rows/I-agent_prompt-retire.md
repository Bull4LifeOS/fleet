INTENT
The superleader module agent_prompt is an unused module with no callers in burst/, study/, or .github/, so it is retired to reduce codebase dead weight.

OPEN
none: no open row touches these files

DONE WHEN
- superleader/agent_prompt.py and tests/test_agent_prompt.py are removed from the repository.
- tests/retired_modules.txt lists superleader/agent_prompt.py.
- python3 -m pytest -q passes successfully across the test suite.

FILES
- superleader/agent_prompt.py
- tests/test_agent_prompt.py
- tests/retired_modules.txt

CHECK
python3 -m pytest -q
