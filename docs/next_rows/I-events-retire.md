INTENT
The superleader module events is already live and heavily called across the harness for logging and tracking, so no row is needed.

OPEN
none: no open row touches these files

DONE WHEN
- The module remains intact and fully functional as required by the live harness.
- python3 -m pytest -q passes successfully.

FILES
- superleader/events.py

CHECK
python3 -m pytest -q
