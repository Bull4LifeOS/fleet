# Notice file sink

INTENT: Add a module that writes an allowed notice to a file, either as the webhook JSON payload or a compact text record, creating parent directories and using newline-safe writes, so a fleet without a webhook URL can still leave outbound notices for people to read.

OPEN ROWS: Needs G-notice-payload (superleader/notice.py); if that brief has not landed, tests skip it with pytest.importorskip and the sink still accepts plain dict payloads. It never sends anything over the network.

DONE WHEN:
- tests/test_notice_file.py passes
- writing creates parent directories and is newline-safe
- `python3 -m pytest -q` stays green

FILES:
- superleader/notice_file.py (new)
- tests/test_notice_file.py (new)

CHECK: `python3 -m pytest tests/test_notice_file.py -q`
