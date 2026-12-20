# INTENT
Wire superleader/board_doctor.py into burst/supervisor.py to improve the runner's capability to audit its own board file. The gap is the lack of status tallying in board audits (139.7 seat-hours).

# OPEN ROWS
none

# DONE WHEN
1. burst/supervisor.py calls board_doctor.inspect() at the end of each turn, logging the result.
2. A test planted case in tests/test_supervisor_doctor.py verifies board_doctor.inspect is called and produces the expected report.

# FILES
burst/supervisor.py
superleader/board_doctor.py
tests/test_supervisor_doctor.py

# CHECK
python3 -m pytest -q tests/test_supervisor_doctor.py
