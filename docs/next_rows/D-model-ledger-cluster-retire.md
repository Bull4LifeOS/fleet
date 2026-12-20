INTENT: The SuperLeader kit contains an unused model and ledger cluster (ledger, loop, meter, model_filter, model_pick). These modules are not called by the live harness (burst/supervisor.py, study/worker.py) and do not support the current runner goodput. Retiring them reduces maintenance burden and clarifies the harness structure.

OPEN ROWS: None of the currently open rows touch the model/ledger cluster modules.

DONE WHEN: 
- The modules superleader/ledger.py, superleader/loop.py, superleader/meter.py, superleader/model_filter.py, and superleader/model_pick.py are deleted.
- All associated test files and imports of these modules are removed.
- The entire test suite in tests/ passes, and the retired modules are recorded in tests/retired_modules.txt.

FILES: superleader/ledger.py, superleader/loop.py, superleader/meter.py, superleader/model_filter.py, superleader/model_pick.py, tests/retired_modules.txt

CHECK: python3 -m pytest -q tests/
