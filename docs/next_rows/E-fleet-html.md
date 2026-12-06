# Fleet report html renderer

INTENT: Render the same report as one self-contained HTML file with inline CSS and no external JavaScript libraries, so it opens in any browser without network access.

OPEN ROWS: Needs superleader/fleet_data.py from docs/next_rows/E-fleet-data.md for the report shape; if it has not landed, skip tests with pytest.importorskip and accept a plain dict.

DONE WHEN:
- tests/test_fleet_html.py passes
- generated HTML contains no script src or link href to external resources
- all dynamic values are HTML-escaped

FILES:
- superleader/fleet_html.py (new)
- tests/test_fleet_html.py (new)

CHECK: `python3 -m pytest tests/test_fleet_html.py -q`
