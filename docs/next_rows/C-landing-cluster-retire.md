INTENT: The SuperLeader kit contains an unused landing cluster (landing_queue, landing_runner). These modules are not called by the live harness (burst/supervisor.py, study/worker.py) and do not support the current runner goodput. Retiring them reduces maintenance burden and clarifies the harness structure.

OPEN ROWS: None of the currently open rows touch the landing cluster modules.

DONE WHEN: 
- The modules superleader/landing_queue.py and superleader/landing_runner.py are deleted.
- All associated test files and imports of these modules are removed.
- The entire test suite in tests/ passes, and the retired modules are recorded in tests/retired_modules.txt.

FILES: superleader/landing_queue.py, superleader/landing_runner.py, tests/retired_modules.txt

CHECK: python3 -m pytest -q tests/
