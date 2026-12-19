## INTENT
Retire superleader/handoff_gate.py: the hand-off gap lister has no caller in the live harness, and the live harness already does no hand-off gating, so this gap lister is unused dead code.

## OPEN ROWS
none open in this worktree.

## DONE WHEN
- Delete superleader/handoff_gate.py and tests/test_git16_handoff_gate_none_sentinel_1215.py, tests/test_git1_handoff_gate_blank_1215.py, and tests/test_git48_handoff_gate_pointer_substring_cycle515_1215.py.
- Remove every import of handoff_gate inside superleader/ (none expected) and the cli dispatch entry (none expected).
- `python3 -m pytest -q` passes with the full suite green.

## FILES
- superleader/handoff_gate.py
- tests/test_git16_handoff_gate_none_sentinel_1215.py
- tests/test_git1_handoff_gate_blank_1215.py
- tests/test_git48_handoff_gate_pointer_substring_cycle515_1215.py

## CHECK
python -m pytest -q
