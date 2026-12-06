# Fleet report file writer

INTENT: Write the markdown and HTML reports to a directory as fleet.md and fleet.html, creating the folder and returning both paths, so a lead can publish the fleet view with one call.

OPEN ROWS: Builds on docs/next_rows/E-fleet-data.md, docs/next_rows/E-fleet-markdown.md and docs/next_rows/E-fleet-html.md; each optional import is guarded so the module imports even when a renderer is absent.

DONE WHEN:
- tests/test_fleet_files.py passes
- writing to a missing directory creates it
- existing files are overwritten atomically enough for readers

FILES:
- superleader/fleet_files.py (new)
- tests/test_fleet_files.py (new)

CHECK: `python3 -m pytest tests/test_fleet_files.py -q`
