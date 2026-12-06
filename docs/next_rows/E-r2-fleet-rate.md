# Rows landed per hour over a time window

INTENT: Add superleader/fleet_rate.py with landed_per_hour(events, now, hours=2) and per_agent(events, now, hours=2) so a lead gets the true throughput over a chosen window, because the landed fleet_data report currently calls a raw row_done count rows_landed_per_hour. The window includes both ends, the rate is the count divided by hours, events may be a list or a path read through superleader.events.read, and events with missing, boolean or non-numeric timestamps are ignored; an empty log, a non-positive window or a bad now returns 0.0. Standard library only and no network.

OPEN ROWS: Landed superleader/events.py supplies the row_done event shape and the JSONL reader, and landed superleader/fleet_data.py keeps its existing raw count unchanged so no current test breaks. The other four E round-2 briefs add separate new modules and tests; this brief imports none of them and its FILES stay disjoint.

DONE WHEN:
- `python3 -m pytest tests/test_fleet_rate.py -q` passes
- tests prove a row_done inside the window counts and ones before or after it do not
- tests prove the result is divided by hours and per_agent reports only agents with a landed row
- tests prove an empty log, a non-positive window and bad timestamps give 0.0 without a crash
- `python3 -m pytest -q` passes

FILES:
- superleader/fleet_rate.py (new)
- tests/test_fleet_rate.py (new)

CHECK: `python3 -m pytest tests/test_fleet_rate.py -q`
