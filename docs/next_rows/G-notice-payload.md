# Notice payload builder for allowed DMs

INTENT: Build the foundation for outbound notices: a standard-library module that takes a DM text, applies dm_rules so only allowed asks become notices, and renders a Slack- or Discord-compatible webhook JSON payload carrying both text and content keys, returning nothing for disallowed DMs. This is the piece every other G row imports.

OPEN ROWS: Sibling briefs G-webhook-sender, G-notice-file, G-notifier and G-notice-batch build on this one; dm_rules and events already exist and are imported, never recreated.

DONE WHEN:
- tests/test_notice.py passes
- `python3 -c "import superleader.notice"` succeeds
- `python3 -m pytest -q` stays green

FILES:
- superleader/notice.py (new)
- tests/test_notice.py (new)

CHECK: `python3 -m pytest tests/test_notice.py -q`
