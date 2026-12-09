# G: wire webhook_retry into notify

## INTENT
Wire superleader.webhook_retry into superleader.notify so a webhook sink retries transient 429, 5xx and transport failures with the configured delays while the dm_rules gate still applies on every attempt, instead of making one attempt and giving up. Today notify calls webhook.send directly and webhook_retry has no production caller.

## OPEN ROWS
Extends the webhook dispatch path in notify.notify and Notifier to use webhook_retry.send_with_retry when it is available, falling back to webhook.send otherwise, with dry-run mode and file sinks unchanged. The notice_file and redaction briefs in this set touch other files and may land in any order.

## DONE WHEN
- notify uses webhook_retry.send_with_retry for a webhook sink when webhook_retry is importable, passing through transport, dry_run, max attempts and delays, and falls back to webhook.send otherwise
- a 5xx or 429 response is retried up to the configured maximum and the final result reports the attempt count, while a 400 response is not retried
- a dm_rules rejection propagates instead of being retried, and a dry run makes no transport call and returns the redacted payload
- the file sink path and its dry-run behaviour are unchanged
- tests/test_notify_webhook_retry.py checks retry counts, non-retry statuses, gate propagation, dry-run and file sinks with a fake transport, and passes with python3 -m pytest -q tests/test_notify_webhook_retry.py tests/test_notify.py tests/test_webhook_retry.py

## FILES
- superleader/notify.py
- tests/test_notify_webhook_retry.py (new)

## CHECK
`python3 -m pytest -q tests/test_notify_webhook_retry.py tests/test_notify.py tests/test_webhook_retry.py`
