INTENT: document the fleet report workflow with a how-to page naming the data collector, renderers and aging modules so new users can generate markdown and html reports
OPEN: docs/howto has pages for boards, briefs and landing but no fleet page; fleet_markdown and fleet_html render reports and fleet_data collects input
DONE WHEN:
- tests/test_docs_howto_fleet.py passes
- the page names fleet_data, fleet_markdown and fleet_html modules
FILES: docs/howto/fleet.md (new), tests/test_docs_howto_fleet.py (new)
CHECK: python3 -m pytest tests/test_docs_howto_fleet.py -q
