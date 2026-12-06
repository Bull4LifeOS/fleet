# Retry transient webhook failures

INTENT: Add `superleader/webhook_retry.py` with `send_with_retry(url, payload, transport=None, dry_run=False, max_attempts=3, delays=(0.25, 0.5), sleep=time.sleep)` returning `{"sent": bool, "status": int or None, "attempts": int, "payload": rendered payload, "error": str}`, delegating each attempt to the landed `superleader.webhook.send` so the dm_rules gate still applies, and retrying only status 429, status 500 or above, and transport exceptions, sleeping `delays[retry index]` between attempts and reusing the last delay when attempts outnumber delays, so one busy minute at the receiving end does not lose a lead's ask.

OPEN ROWS: Builds on `superleader/webhook.py` (`send`, `SendResult`) and through it on `superleader/dm_rules.py`, changing no existing module. The notifier does not call this yet; wiring it into `superleader/notify.py` is a later row. The sibling G-r2 briefs list different files and import none of this module.

DONE WHEN:
- tests/test_webhook_retry.py uses a fake transport returning 503, 503, then 200, plus a recording fake sleep, and asserts sent is true, status is 200, attempts is 3, and sleep received the first two delays in order with no real waiting
- tests/test_webhook_retry.py asserts a 400 response is not retried (attempts 1, sent false) and a transport raising OSError twice then returning 200 ends sent with attempts 3
- tests/test_webhook_retry.py asserts a transport that always raises ends with attempts equal to max_attempts, sent false, status None, and the exception text in error, without raising
- tests/test_webhook_retry.py asserts a dry run calls the transport zero times, sleeps zero times, and reports attempts 1, sent false and status None, and that a disallowed payload raises ValueError with zero transport calls
- tests/test_webhook_retry.py asserts max_attempts below 1 raises ValueError
- `python3 -m pytest -q tests/test_webhook_retry.py` passes with standard library only and no network

FILES:
- superleader/webhook_retry.py (new)
- tests/test_webhook_retry.py (new)

CHECK: `python3 -m pytest -q tests/test_webhook_retry.py`
