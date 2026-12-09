# G: transport-error coverage for the webhook sender

## INTENT
Add a dedicated test file for superleader/webhook.py covering transport failures, timeouts and retryable errors so a send reports a clear WebhookError and leaves no partial side effect. The module stays unchanged; this row adds tests only and complements the existing URL validation and retry briefs.

## OPEN ROWS
superleader/webhook.py already has base, edge and retry tests. This row adds tests/test_webhook_transport_errors.py only and does not change the module, so it lands in any order with the other G briefs.

## DONE WHEN
- tests/test_webhook_transport_errors.py passes on its own
- a transport that raises is surfaced as WebhookError without leaking the underlying exception
- dry runs and valid sends behave exactly as before on the same fixtures
- `python3 -m pytest -q tests/test_webhook_transport_errors.py tests/test_webhook.py tests/test_webhook_retry.py` passes

## FILES
- tests/test_webhook_transport_errors.py (new)

## CHECK
`python3 -m pytest -q tests/test_webhook_transport_errors.py tests/test_webhook.py tests/test_webhook_retry.py`