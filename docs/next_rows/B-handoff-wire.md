# B-handoff-wire.md

INTENT: Wire superleader.handoff into burst/supervisor.py to generate structured hand-off briefs with validation against the measured 12-18 gap where 47% of seat time left no commit and turns stalled on uncheckable finish lines.

OPEN: none

DONE WHEN:
- `burst/supervisor.py` imports and uses `superleader.handoff` for creating hand-off briefs.
- A test in `tests/test_supervisor_door_pulse_1218.py` (or a dedicated test) verifies that hand-off briefs are correctly generated with checkable finish lines.
- `python3 -m pytest -q tests/test_handoff.py` passes successfully.

FILES:
- superleader/handoff.py
- burst/supervisor.py
- tests/test_handoff.py

CHECK: python3 -m pytest -q tests/test_handoff.py tests/test_supervisor_door_pulse_1218.py
