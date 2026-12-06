# H: how-to for landing a row

INTENT: Add one short how-to page that walks a lead through landing one finished row end to end with superleader/landing_queue.py, superleader/landing_branch.py, superleader/landing_merge.py, superleader/landing_runner.py and superleader/landing_decide.py, so the order branch, merge, test, decide is learned from one page instead of five module docstrings.

OPEN ROWS: docs/OPERATING_MODEL.md already states the READY and SEEN landing rule and docs/WORKTREES.md already covers worktree basics; this page sequences the landing modules on top of those two pages and repeats neither.

DONE WHEN:
- tests/test_docs_howto_landing.py passes and asserts every `superleader/<name>.py` path named in docs/howto/landing.md exists
- tests/test_docs_howto_landing.py passes and asserts the page names superleader/landing_queue.py, superleader/landing_branch.py, superleader/landing_merge.py, superleader/landing_runner.py and superleader/landing_decide.py
- tests/test_docs_howto_landing.py passes and asserts the page says a failing test is named when a row is sent back instead of landed
- `python3 -m pytest tests/test_docs_howto_landing.py -q` passes
- `python3 -m pytest -q` is green

FILES:
- docs/howto/landing.md (new)
- tests/test_docs_howto_landing.py (new)

CHECK: `python3 -m pytest tests/test_docs_howto_landing.py -q`
