INTENT: Retire the dangling examples/howto_notify.py leftover of the notify retirement: it imports the already-deleted superleader.notify and would crash if run, so it is broken dead code.
OPEN ROWS: none open on disk at queue time; this row shares no file with any other row, it owns examples/howto_notify.py alone.
DONE WHEN:
- examples/howto_notify.py is deleted and `python3 -m pytest -q tests/` passes for the whole suite
- no file in the tree imports superleader.notify anymore
FILES:
- examples/howto_notify.py
CHECK: python3 -m pytest -q tests/
