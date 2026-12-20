# INTENT
This row retires the `pace.py`, `pass_ledger.py`, `precompact.py`, `queue.py`, `ready_note.py`, `retro.py`, `retry.py`, `review.py`, `rule_ledger.py`, and `scale_sim.py` modules. These are unused kit modules.

# OPEN ROWS
none

# DONE WHEN
1. Deleted the listed modules and their associated tests.
2. Removed all imports from `superleader/`.
3. Updated `tests/retired_modules.txt`.
4. All tests in `tests/` pass.

# FILES
- superleader/pace.py
- superleader/pass_ledger.py
- superleader/precompact.py
- superleader/queue.py
- superleader/ready_note.py
- superleader/retro.py
- superleader/retry.py
- superleader/review.py
- superleader/rule_ledger.py
- superleader/scale_sim.py
- tests/test_pace.py
- tests/test_pass_ledger.py
- tests/test_precompact.py
- tests/test_queue.py
- tests/test_ready_note.py
- tests/test_retro.py
- tests/test_retry.py
- tests/test_review.py
- tests/test_rule_ledger.py
- tests/test_scale_sim.py
- tests/retired_modules.txt

# CHECK
python -m pytest -q tests/
