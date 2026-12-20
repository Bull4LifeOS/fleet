# INTENT
This row retires the `fleet_waiting.py`, `gap_rows.py`, `goal_contract.py`, `harness_profile.py`, `journal.py`, `key_cooldown.py`, and `land_gate.py` modules. These modules are either unused by the live harness (`burst/supervisor.py`, `study/worker.py`) or their functionality is entirely covered by the live harness.

# OPEN ROWS
none

# DONE WHEN
1. Deleted `superleader/fleet_waiting.py`, `superleader/gap_rows.py`, `superleader/goal_contract.py`, `superleader/harness_profile.py`, `superleader/journal.py`, `superleader/key_cooldown.py`, `superleader/land_gate.py`.
2. Removed all imports of these modules from `superleader/` and other files.
3. Updated `tests/retired_modules.txt` with these modules.
4. All tests in `tests/` pass.

# FILES
- superleader/fleet_waiting.py
- superleader/gap_rows.py
- superleader/goal_contract.py
- superleader/harness_profile.py
- superleader/journal.py
- superleader/key_cooldown.py
- superleader/land_gate.py
- tests/test_fleet_waiting.py
- tests/test_gap_rows.py
- tests/test_goal_contract.py
- tests/test_harness_profile.py
- tests/test_journal.py
- tests/test_key_cooldown.py
- tests/test_land_gate.py
- tests/retired_modules.txt

# CHECK
python -m pytest -q tests/
