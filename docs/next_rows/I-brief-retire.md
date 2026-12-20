INTENT
The superleader module brief is already live and heavily called across the codebase and harness, so no row is needed.

OPEN
none: no open row touches these files

DONE WHEN
- The module remains intact and fully functional as required by the live harness.
- python3 -m pytest -q passes successfully.

FILES
- superleader/brief.py

CHECK
python3 -m pytest -q
