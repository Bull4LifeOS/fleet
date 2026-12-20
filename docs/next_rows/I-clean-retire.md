INTENT
The superleader module clean is already live and called by burst/supervisor.py for clean-context resets, so no row is needed.

OPEN
none: no open row touches these files

DONE WHEN
- The module remains intact and fully functional as required by the live harness.
- python3 -m pytest -q passes successfully.

FILES
- superleader/clean.py

CHECK
python3 -m pytest -q
