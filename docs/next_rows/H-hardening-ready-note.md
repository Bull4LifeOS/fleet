# H: hardening for ready_note parser

INTENT: Add edge-case and bad-input tests for superleader.ready_note covering non-string shas, unicode evidence, None notes, and malformed READY lines so the single parser stays robust for every caller.

OPEN ROWS: none; builds only on superleader.ready_note which already exists.

DONE WHEN:
- tests/test_ready_note_hardening.py passes
- `python3 -m pytest -q` is green
- ready, seen, parse and latest_ready handle None, empty and unicode inputs without raising

FILES:
- tests/test_ready_note_hardening.py (new)

CHECK: python3 -m pytest tests/test_ready_note_hardening.py -q