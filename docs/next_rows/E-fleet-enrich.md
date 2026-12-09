INTENT: enrich a fleet report with per-agent idle minutes and rows landed per hour derived fields so a lead sees bottlenecks without recomputing the base report
OPEN ROWS: fleet_data.py collects base report; fleet_rate.py computes landed per hour; fleet_markdown.py renders; no enrich step combines them; no fleet_enrich module exists
DONE WHEN:
- tests/test_fleet_enrich.py passes
- enrich adds derived fields without mutating input report
FILES: superleader/fleet_enrich.py (new), tests/test_fleet_enrich.py (new)
CHECK: `python3 -m pytest tests/test_fleet_enrich.py -q`