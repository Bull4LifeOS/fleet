## INTENT
Retire superleader/key_cooldown.py: the live harness already cools per key and model in burst/supervisor.py cool() and attempts(), so this separate exact-key cooldown module duplicates that live job.

## OPEN ROWS
none open in this worktree.

## DONE WHEN
- Delete superleader/key_cooldown.py and tests/test_key_cooldown.py.
- Remove every import of key_cooldown inside superleader/ (none expected) and the cli dispatch entry (none expected).
- `python3 -m pytest -q` passes with the full suite green.

## FILES
- superleader/key_cooldown.py
- tests/test_key_cooldown.py

## CHECK
python -m pytest -q
