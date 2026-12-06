# Runnable example for telling people

INTENT: Add `examples/howto_notify.py`, runnable as `python3 -m examples.howto_notify` and exiting 0, that walks one allowed HELP ask and one refused DONE status through the landed `superleader.notify` file sink inside a temporary directory and then shows a dry-run webhook payload, printing the written JSON line and the refusal reason, so a new user sees the whole tell-people path in one offline command with standard library only and no network.

OPEN ROWS: Builds only on the landed `superleader/notify.py`, `superleader/notice_file.py` (through the notifier) and `superleader/dm_rules.py`, following the sys.path pattern of `examples/howto_queue.py`, and changes no existing file. The sibling G-r2 briefs (CLI notify, webhook retry, notice config check, notice redact) are not imported here, so the example runs whichever of them lands first.

DONE WHEN:
- `python3 -m examples.howto_notify` exits 0
- tests/test_howto_notify.py runs the example as a subprocess and asserts stdout contains the HELP ask text and a line that parses as JSON with `text` and `content` equal to that ask
- tests/test_howto_notify.py asserts stdout says the DONE status was rejected or not sent, names the dm_rules reason, and shows a dry-run payload line, with no Traceback in stdout or stderr
- `python3 -m pytest -q tests/test_howto_notify.py` passes with standard library only, using a temporary directory and a loopback URL string that is never contacted

FILES:
- examples/howto_notify.py (new)
- tests/test_howto_notify.py (new)

CHECK: `python3 -m pytest -q tests/test_howto_notify.py`
