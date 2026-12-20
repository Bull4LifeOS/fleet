INTENT: The SuperLeader kit contains an unused module zombie.py. It is not called by the live harness (burst/supervisor.py, study/worker.py) and does not support the current runner goodput. Retiring it reduces maintenance burden.

OPEN ROWS: None of the currently open rows touch the zombie.py module.

DONE WHEN: 
- The module superleader/zombie.py is deleted.
- All associated test files and imports are removed.
- The entire test suite in tests/ passes, and the retired module is recorded in tests/retired_modules.txt.

FILES: superleader/zombie.py, tests/retired_modules.txt

CHECK: python3 -m pytest -q tests/
