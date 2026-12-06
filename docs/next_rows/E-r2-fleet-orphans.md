# Find claimed rows with no agent on the roster

INTENT: Add superleader/fleet_orphans.py with orphans(report, agents) and unowned(report) so a lead can see claimed or in-progress rows whose owner is not a live agent and open rows with no owner at all, both invisible in the current status and assignment views. report is the dict from superleader.fleet_data.collect, or a plain list of rows normalized through collect; agents is an iterable of names, and a comma-separated string is accepted; results are dicts with id, status, owner and reason, sorted by id, where reason is unknown owner or no owner; landed, done, merged and closed rows are ignored. Standard library only and no network.

OPEN ROWS: Landed superleader/fleet_data.py builds the normalized rows and assignments this reads, and superleader/status.py reports stale claims only for known owners; neither compares owners against a roster. The other four E round-2 briefs add different new modules and tests; FILES do not overlap.

DONE WHEN:
- `python3 -m pytest tests/test_fleet_orphans.py -q` passes
- tests prove a claimed row owned by an unknown agent is an orphan and one owned by a known agent is not
- tests prove open rows with no owner are unowned while owned or landed rows are not
- tests prove a report dict and a plain row list give the same answer and results are sorted by id
- `python3 -m pytest -q` passes

FILES:
- superleader/fleet_orphans.py (new)
- tests/test_fleet_orphans.py (new)

CHECK: `python3 -m pytest tests/test_fleet_orphans.py -q`
