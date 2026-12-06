# Fleet report markdown renderer

INTENT: Render the normalized fleet report as a readable markdown document with sections for who works on what, what waits on the lead, idle minutes, and rows landed per hour, so a lead can read the fleet in one file.

OPEN ROWS: Needs superleader/fleet_data.py from docs/next_rows/E-fleet-data.md for the report shape; if it has not landed, skip tests with pytest.importorskip and accept a plain dict.

DONE WHEN:
- tests/test_fleet_markdown.py passes
- render returns a string containing the four required section headings
- output is deterministic for the same report data

FILES:
- superleader/fleet_markdown.py (new)
- tests/test_fleet_markdown.py (new)

CHECK: `python3 -m pytest tests/test_fleet_markdown.py -q`
