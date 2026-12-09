INTENT: Add a how-to page for telling people using notify, dm_rules and notice_file.

OPEN: examples/howto_notify.py and tests/test_howto_notify.py exist; docs/howto/notify.md is missing.

DONE WHEN:
- docs/howto/notify.md exists and names its modules
- tests/test_docs_howto_notify.py passes

FILES: docs/howto/notify.md (new), tests/test_docs_howto_notify.py (new)

CHECK: python3 -m pytest tests/test_docs_howto_notify.py -q