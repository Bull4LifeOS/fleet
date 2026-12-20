# I-events-retire.md

## INTENT
RETIRE superleader/events.py. Its functionality for reading/writing event logs is now fully integrated into the live harness via superleader/loop.py and superleader/meter.py, and the live harness relies on these directly. The module is used only by kit-internal test modules.

## OPEN ROWS: none

## DONE WHEN
- superleader/events.py, tests/test_events.py, and tests/test_events_edge.py are deleted.
- All imports of superleader.events are removed from superleader/cli.py, superleader/loop.py, superleader/meter.py, superleader/fleet_data.py, and any other kit modules.
- tests/retired_modules.txt contains "superleader/events.py".
- The full test suite passes.

## FILES
superleader/events.py, tests/test_events.py, tests/test_events_edge.py, tests/retired_modules.txt, superleader/cli.py, superleader/loop.py, superleader/meter.py, superleader/fleet_data.py, superleader/fleet_html.py, superleader/fleet_markdown.py, docs/howto/landing-events.md, tests/test_docs_landing_events.py

## CHECK
python3 -m pytest -q tests/
