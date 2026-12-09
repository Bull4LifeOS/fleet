## INTENT
Harden landing_recover tests so a half-applied queue or a missing worktree is recovered without losing any row.

## OPEN ROWS
landing_queue holds the records; landing_apply records the landed sha that recovery reads back on a replay.

## DONE WHEN
- tests/test_landing_recover_harden.py (new) asserts recovery replays a queue whose applied row lost its worktree.
- tests/test_landing_recover_harden.py (new) asserts a queue with a missing landed sha is reported, not crashed on.
- `python3 -m pytest -q tests/test_landing_recover_harden.py` passes.

## FILES
- tests/test_landing_recover_harden.py (new)

## CHECK
python3 -m pytest -q tests/test_landing_recover_harden.py
