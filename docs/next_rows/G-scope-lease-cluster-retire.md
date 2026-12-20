# INTENT
This row retires the `scope_lease.py`, `setup_check.py`, `shards.py`, `shell_adapter.py`, `stall.py`, `state_admission.py`, and `takeover.py` modules. These are unused kit modules.

# OPEN ROWS
none

# DONE WHEN
1. Deleted the listed modules and their associated tests.
2. Removed all imports from `superleader/`.
3. Updated `tests/retired_modules.txt`.
4. All tests in `tests/` pass.

# FILES
- superleader/scope_lease.py
- superleader/setup_check.py
- superleader/shards.py
- superleader/shell_adapter.py
- superleader/stall.py
- superleader/state_admission.py
- superleader/takeover.py
- tests/test_scope_lease.py
- tests/test_setup_check.py
- tests/test_shards.py
- tests/test_shell_adapter.py
- tests/test_stall.py
- tests/test_state_admission.py
- tests/test_takeover.py
- tests/retired_modules.txt

# CHECK
python -m pytest -q tests/
