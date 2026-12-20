INTENT
The superleader module config is already live and heavily used across the CLI and configuration management, so no row is needed.

OPEN
none: no open row touches these files

DONE WHEN
- The module remains intact and fully functional as required by the live harness.
- python3 -m pytest -q passes successfully.

FILES
- superleader/config.py

CHECK
python3 -m pytest -q
