INTENT: enrich a fleet report with aging, idle minutes and rows landed per hour by combining the existing fleet modules into one report builder
OPEN: fleet_data collects rows, fleet_aging ages every row, fleet_rate computes landed per hour and fleet_html renders; no single enrich module exists
DONE WHEN:
- tests/test_fleet_enrich.py passes
- enriched report includes idle minutes and landed per hour
FILES: superleader/fleet_enrich.py (new), tests/test_fleet_enrich.py (new)
CHECK: python3 -m pytest tests/test_fleet_enrich.py -q
