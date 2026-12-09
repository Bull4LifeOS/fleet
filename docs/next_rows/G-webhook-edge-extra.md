# G: extra edge cases for the webhook sender

## INTENT
Add a second edge-case test file for `superleader/webhook.py` covering dry runs, missing urls and transport errors, so the webhook sender fails clearly and performs no side effects on bad input. The module already has base and edge tests; this row deepens coverage without changing the module.

## OPEN ROWS
`superleader/webhook.py` is also touched by the url-check and sender briefs in this set; this row adds tests only, so it does not change the module and cannot conflict with those rows. Sibling G briefs touch other files and land in any order.

## DONE WHEN
- tests/test_webhook_extra.py exists and passes on its own
- the extra cases cover a missing url, a dry run and a failing transport without side effects
- `python3 -m pytest -q tests/test_webhook_extra.py tests/test_webhook.py tests/test_webhook_edge.py` passes

## FILES
- tests/test_webhook_extra.py (new)

## CHECK
`python3 -m pytest -q tests/test_webhook_extra.py tests/test_webhook.py tests/test_webhook_edge.py`