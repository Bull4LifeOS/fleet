# Notifier orchestrating notices

INTENT: Add a high-level notifier that gates a notice on dm_rules, renders its payload through the notice module, and dispatches it to either a webhook URL or a file sink, honoring a dry-run flag that returns what would be sent without side effects, so one call covers the whole outbound path.

OPEN ROWS: Needs G-notice-payload, G-webhook-sender and G-notice-file; if any has not landed, tests skip with pytest.importorskip and the notifier degrades to accepting plain payloads and no-op sinks. dm_rules remains the single gate for allowed content.

DONE WHEN:
- tests/test_notify.py passes
- disallowed DMs are not sent or written
- dry-run performs no side effects
- `python3 -m pytest -q` stays green

FILES:
- superleader/notify.py (new)
- tests/test_notify.py (new)

CHECK: `python3 -m pytest tests/test_notify.py -q`
