# H: how-to page for hand-off briefs

INTENT: Add a short how-to page explaining the four parts of a hand-off brief and the lint checks, with a worked example, so a new lead can write passing briefs without reading source code.

OPEN ROWS: none; this page documents superleader.brief_lint and superleader.handoff which already exist.

DONE WHEN:
- docs/howto/briefs.md exists and its example brief passes `superleader.brief_lint.lint`
- tests/test_docs_howto_briefs.py passes
- `python3 -m pytest -q` is green

FILES:
- docs/howto/briefs.md (new)
- tests/test_docs_howto_briefs.py (new)

CHECK: python3 -m pytest tests/test_docs_howto_briefs.py -q