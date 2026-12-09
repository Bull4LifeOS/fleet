INTENT: document how to generate markdown and html fleet reports from a board and event log using shipped modules and no external services
OPEN ROWS: examples/howto_fleet.py exists; docs/howto/fleet.md is missing; other howto pages exist; no docs_howto_fleet test exists
DONE WHEN:
- tests/test_docs_howto_fleet.py passes
- documented module paths all exist
FILES: docs/howto/fleet.md (new), tests/test_docs_howto_fleet.py (new)
CHECK: `python3 -m pytest tests/test_docs_howto_fleet.py -q`