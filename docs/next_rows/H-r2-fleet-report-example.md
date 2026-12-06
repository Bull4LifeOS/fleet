# H: runnable example for the fleet report

INTENT: Add a runnable example that collects a small in-memory set of rows and events with superleader/fleet_data.py and prints the result through superleader/fleet_markdown.py and superleader/fleet_html.py, so a new user sees who works on what and what waits on the lead in one offline command.

OPEN ROWS: superleader/fleet_data.py, superleader/fleet_markdown.py and superleader/fleet_html.py have landed with their own tests; examples/walkthrough.py shows the wake loop but not the fleet report, and examples/support.py is not needed because collect takes plain lists.

DONE WHEN:
- `python3 -m examples.howto_fleet` exits 0
- tests/test_howto_fleet.py passes and asserts the output contains the markdown report heading and an HTML document with no `<script src=` reference
- tests/test_howto_fleet.py passes and asserts the output names the sample agent and the sample row from the example data
- `python3 -m pytest tests/test_howto_fleet.py -q` passes
- `python3 -m pytest -q` is green

FILES:
- examples/howto_fleet.py (new)
- tests/test_howto_fleet.py (new)

CHECK: `python3 -m pytest tests/test_howto_fleet.py -q`
