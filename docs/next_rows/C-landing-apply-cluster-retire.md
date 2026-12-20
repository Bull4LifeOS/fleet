# INTENT
This row retires the `landing_apply.py`, `landing_bisect.py`, `landing_branch.py`, `landing_decide.py`, `landing_events.py`, `landing_merge.py`, `landing_process.py`, and `landing_verify.py` modules. These modules are not called by the live harness.

# OPEN ROWS
none

# DONE WHEN
1. Deleted `superleader/landing_apply.py`, `superleader/landing_bisect.py`, `superleader/landing_branch.py`, `superleader/landing_decide.py`, `superleader/landing_events.py`, `superleader/landing_merge.py`, `superleader/landing_process.py`, `superleader/landing_verify.py`.
2. Removed all imports of these modules from `superleader/` and other files.
3. Updated `tests/retired_modules.txt` with these modules.
4. All tests in `tests/` pass.

# FILES
- superleader/landing_apply.py
- superleader/landing_bisect.py
- superleader/landing_branch.py
- superleader/landing_decide.py
- superleader/landing_events.py
- superleader/landing_merge.py
- superleader/landing_process.py
- superleader/landing_verify.py
- tests/test_landing_apply.py
- tests/test_landing_bisect.py
- tests/test_landing_branch.py
- tests/test_landing_decide.py
- tests/test_landing_events.py
- tests/test_landing_merge.py
- tests/test_landing_process.py
- tests/test_landing_verify.py
- tests/retired_modules.txt

# CHECK
python -m pytest -q tests/
