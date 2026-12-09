INTENT: record landing outcomes as events in the shared event log so fleet reports can count rows landed per hour from real landing activity
OPEN: events.py defines start, end, idle, row_done and note kinds; landing_process and landing_apply do not append to the event log; no landing_events module exists
DONE WHEN:
- tests/test_landing_events.py passes
- landing outcomes append row_done events with row id and actor
FILES: superleader/landing_events.py (new), tests/test_landing_events.py (new)
CHECK: python3 -m pytest tests/test_landing_events.py -q
