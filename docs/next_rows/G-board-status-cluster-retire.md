INTENT: The SuperLeader kit contains an unused board and status cluster (sqlite_board, status, verify_gate, wake). These modules are not called by the live harness (burst/supervisor.py, study/worker.py) and do not support the current runner goodput. Retiring them reduces maintenance burden and clarifies the harness structure.

OPEN ROWS: None of the currently open rows touch the board/status cluster modules.

DONE WHEN: 
- The modules superleader/sqlite_board.py, superleader/status.py, superleader/verify_gate.py, and superleader/wake.py are deleted.
- All associated test files and imports of these modules are removed.
- The entire test suite in tests/ passes, and the retired modules are recorded in tests/retired_modules.txt.

FILES: superleader/sqlite_board.py, superleader/status.py, superleader/verify_gate.py, superleader/wake.py, tests/retired_modules.txt

CHECK: python3 -m pytest -q tests/
