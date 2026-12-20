INTENT: The SuperLeader kit contains an unused routing and queue cluster (queue, ready_note, retro, retry, routing). These modules are not called by the live harness (burst/supervisor.py, study/worker.py) and do not support the current runner goodput. Retiring them reduces maintenance burden and clarifies the harness structure.

OPEN ROWS: None of the currently open rows touch the routing/queue cluster modules.

DONE WHEN: 
- The modules superleader/queue.py, superleader/ready_note.py, superleader/retro.py, superleader/retry.py, and superleader/routing.py are deleted.
- All associated test files and imports of these modules are removed.
- The entire test suite in tests/ passes, and the retired modules are recorded in tests/retired_modules.txt.

FILES: superleader/queue.py, superleader/ready_note.py, superleader/retro.py, superleader/retry.py, superleader/routing.py, tests/retired_modules.txt

CHECK: python3 -m pytest -q tests/
