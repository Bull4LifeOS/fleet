# Lead waits with branch, sha and age

INTENT: Add superleader/fleet_waiting.py with waiting(rows, now, min_minutes=30) and text(waiting) so a lead sees every row whose newest note is a READY line together with its branch, sha, title and waiting age, which superleader.status currently reduces to an id and a number. waiting includes only rows waiting longer than min_minutes, sorts oldest first, skips a row whose newest note is not READY such as a later FIX, reuses superleader.status note extraction and superleader.ready_note.parse, and tolerates a malformed READY line or a missing note time; text returns one line per wait. Standard library only and no network.

OPEN ROWS: Landed superleader/status.py already finds READY waits and landed superleader/ready_note.py parses READY lines, so this joins them without changing either module. The other four E round-2 briefs add different views in different new files; no FILES overlap.

DONE WHEN:
- `python3 -m pytest tests/test_fleet_waiting.py -q` passes
- tests prove branch and sha come from the newest READY note and waits are oldest first
- tests prove a later non-READY note removes the wait and a malformed READY or missing time does not raise
- tests prove text prints one line per wait
- `python3 -m pytest -q` passes

FILES:
- superleader/fleet_waiting.py (new)
- tests/test_fleet_waiting.py (new)

CHECK: `python3 -m pytest tests/test_fleet_waiting.py -q`
