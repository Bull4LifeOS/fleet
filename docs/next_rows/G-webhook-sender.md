# Webhook sender with dry-run mode

INTENT: Add a module that posts a rendered notice payload to a Slack- or Discord-compatible webhook URL through an injectable transport, with a dry-run mode that returns the payload and performs no network call, so outbound notices can be tested without a live endpoint and never leak secrets.

OPEN ROWS: Needs G-notice-payload (superleader/notice.py); if that brief has not landed, tests skip it with pytest.importorskip and the sender still accepts plain dict payloads. dm_rules stays the gate for what may be sent.

DONE WHEN:
- tests/test_webhook.py passes
- dry-run returns the payload and makes no transport call
- `python3 -m pytest -q` stays green

FILES:
- superleader/webhook.py (new)
- tests/test_webhook.py (new)

CHECK: `python3 -m pytest tests/test_webhook.py -q`
