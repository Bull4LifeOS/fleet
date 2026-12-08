# Enriched fleet report: true landed rate, waits, overdue, orphans

## INTENT
Add `superleader/fleet_enrich.py` building one enriched fleet report carrying the true windowed landed rate, per-agent rates, lead waits with branch and sha, overdue rows and orphan rows, because `fleet_data.collect` counts `row_done` events raw while `fleet_rate`, `fleet_waiting`, `fleet_aging` and `fleet_orphans` each compute a slice that no report path currently calls. `enrich(rows, events, now=None, agents=None, hours=2)` returns the `fleet_data.collect` dict with `rows_landed_per_hour` replaced by `fleet_rate.landed_per_hour` over the window ending at the report's resolved `now`, plus `landed_per_agent` from `fleet_rate.per_agent`, `lead_wait_details` from `fleet_waiting.waiting`, `overdue_rows` from `fleet_aging.overdue`, and `orphans` from `fleet_orphans.orphans` against the collected agent roster. `render_sections(report)` renders those slices as deterministic markdown sections (landed per hour per agent, waiting on the lead including branch and sha, overdue rows, orphan rows, busy without landing), printing `none` for empty sections.

## OPEN ROWS
Builds on `superleader/fleet_data.py`, `fleet_rate.py`, `fleet_waiting.py`, `fleet_aging.py`, `fleet_orphans.py` and `meter.py` (via collect); a grep shows none of the four slice modules is imported by another superleader module today. The raw landed total stays available as `rows_landed_total`, which collect already writes.

## DONE WHEN
- With a fixed `now`, `row_done` events inside the window count toward the rate and per-agent rates while older ones do not; events with missing or non-numeric timestamps are ignored rather than raising.
- A READY row past the wait threshold appears in `lead_wait_details` with its branch and sha, a claimed row held off-roster appears in `orphans`, and a long-open row appears in `overdue_rows`.
- `render_sections` output contains each new heading with sorted entries, and `python3 -m pytest -q` passes including tests/test_fleet_enrich.py.

## FILES
- superleader/fleet_enrich.py (new)
- tests/test_fleet_enrich.py (new)

## CHECK
`python3 -m pytest -q tests/test_fleet_enrich.py` then `python3 -m pytest -q`
