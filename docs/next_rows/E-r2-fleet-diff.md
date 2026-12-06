# Compare two fleet reports between wakes

INTENT: Add superleader/fleet_diff.py with diff(before, after) and render(diff) so a lead can see what changed since the last fleet report instead of rereading every section. diff compares two dicts from superleader.fleet_data.collect and returns new_rows, gone_rows, new_lead_waits, cleared_lead_waits, newly_landed and idle_delta, all sorted deterministically; new_rows, gone_rows, new_lead_waits, cleared_lead_waits and newly_landed list ids, lead waits come from lead_wait_ids when present and otherwise from lead_waits, newly_landed means a row whose status is landed, done, merged or closed now but was not before, and idle_delta is after minus before per agent with a missing agent counting as zero; render returns markdown bullets. Standard library only, no files and no network.

OPEN ROWS: Landed superleader/fleet_data.py supplies the rows, lead-wait ids and idle-minutes fields compared here; fleet_markdown.py and fleet_html.py render one report, not a change between two. The other four E round-2 briefs add rate, wait detail, age and orphan views; none compares snapshots, and FILES are disjoint.

DONE WHEN:
- `python3 -m pytest tests/test_fleet_diff.py -q` passes
- tests prove new and gone row ids, new and cleared lead waits and newly landed ids
- tests prove idle deltas are per agent, a missing agent counts as zero, and equal reports give an empty diff
- tests prove render is deterministic and shows each non-empty group
- `python3 -m pytest -q` passes

FILES:
- superleader/fleet_diff.py (new)
- tests/test_fleet_diff.py (new)

CHECK: `python3 -m pytest tests/test_fleet_diff.py -q`
