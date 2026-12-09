# Validate the webhook URL before any transport call

## INTENT
Check the resolved webhook URL before a send starts, so an unusable sink fails as one clear error instead of a bare transport failure deep inside the default transport: an empty or missing URL, a URL containing whitespace, a non-http scheme, a URL with no host or a bad port raises `webhook.WebhookError` carrying the `webhook_url` problem from `notice_config.problems`, and the injected transport is never called. Today `superleader.webhook` hands any URL straight to the transport, `WebhookError` is defined but never raised, and `notice_config` already owns the URL checks but no sender uses them.

## OPEN ROWS
Changes only `superleader/webhook.py` and adds its tests; the notice config, redaction and file dry-run briefs in this set touch their own modules and land in any order. Validation runs on dry runs too, so a rehearsal catches a bad sink before a real send, and valid http and https URLs and the existing `dm_rules` gate behave exactly as today.

## DONE WHEN
- `webhook.send` and `Webhook(...).send` raise `WebhookError` for an empty or missing resolved URL (argument or payload `url` key), a non-http scheme, a URL with no host, a bad port and a URL containing whitespace, with the injected transport never called in each case, on a dry run as on a real send
- the error text is the `notice_config` `webhook_url` problem naming the field and the reason in one line, and never echoes a userinfo or query component of the URL
- a valid http or https URL still sends exactly as today through the injected transport, and a payload that `dm_rules` refuses still raises `ValueError` before any transport call
- tests/test_webhook_url.py covers each bad-URL case, the transport-never-called assertion, the valid-URL send and the gate order, and passes with `python3 -m pytest -q tests/test_webhook_url.py tests/test_webhook.py tests/test_webhook_retry.py`

## FILES
- superleader/webhook.py (changed)
- tests/test_webhook_url.py (new)

## CHECK
`python3 -m pytest -q tests/test_webhook_url.py tests/test_webhook.py tests/test_webhook_retry.py`