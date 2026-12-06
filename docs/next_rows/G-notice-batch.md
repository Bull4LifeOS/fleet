# Batch notice sender

INTENT: Add a module that sends a list of candidate notices through the notifier, skipping any that dm_rules rejects, aggregating per-item results and supporting a dry-run that reports what would be sent without side effects, so a lead can notify a whole fleet in one wake.

OPEN ROWS: Needs G-notifier (superleader/notify.py) and G-notice-payload; if either has not landed, tests skip with pytest.importorskip. It reuses dm_rules and the notifier rather than duplicating their logic.

DONE WHEN:
- tests/test_notice_batch.py passes
- rejected notices are skipped and counted
- dry-run performs no side effects
- `python3 -m pytest -q` stays green

FILES:
- superleader/notice_batch.py (new)
- tests/test_notice_batch.py (new)

CHECK: `python3 -m pytest tests/test_notice_batch.py -q`
