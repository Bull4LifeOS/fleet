INTENT: record a row_done event in the shared event log whenever landing_apply lands a row so fleet reports and meter counts reflect landed work
OPEN ROWS: events.py defines append and row_done kind; landing_apply.py lands branches but never appends events; fleet_rate counts row_done events; no landing_events module exists
DONE WHEN:
- tests/test_landing_events.py passes
- landing events helper appends row_done with agent and row id
FILES: superleader/landing_events.py (new), tests/test_landing_events.py (new)
CHECK: `python3 -m pytest tests/test_landing_events.py -q`