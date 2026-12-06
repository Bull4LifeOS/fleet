# Age every open row, not only READY waits

INTENT: Add superleader/fleet_aging.py with ages(rows, now, include_done=False) and overdue(rows, now, max_hours=24) so a lead sees how long every open or claimed row has waited, not only rows whose newest note is READY. Each result carries id, status, owner, age_minutes and source; age comes from the newest note time, else the row's updated_at, created_at or claimed_at using the timestamp keys superleader.status accepts; landed, merged, done and closed rows are excluded unless include_done is true; rows with no usable time have age_minutes None and sort last; overdue returns ages above the limit. Standard library only and no network.

OPEN ROWS: Landed superleader/status.py supplies timestamp coercion and note extraction but reports only READY waits and stale claims; this adds ages for all open work without changing it. The other four E round-2 briefs add rate, wait detail, orphan and diff views; their FILES are disjoint.

DONE WHEN:
- `python3 -m pytest tests/test_fleet_aging.py -q` passes
- tests prove a note time is preferred over a row time and the oldest row comes first
- tests prove landed rows are excluded by default and included when asked for
- tests prove a row with no time has None age and sorts last, and overdue honors max_hours
- `python3 -m pytest -q` passes

FILES:
- superleader/fleet_aging.py (new)
- tests/test_fleet_aging.py (new)

CHECK: `python3 -m pytest tests/test_fleet_aging.py -q`
