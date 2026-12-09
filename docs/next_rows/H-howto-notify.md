# H: document the tell-people outbound notice flow

## INTENT
Add a docs/howto/notify.md page that walks a new user through sending an outbound notice with superleader.dm_rules, superleader.notice, superleader.notify, superleader.notice_file and superleader.webhook, mirroring examples/howto_notify.py, so area G has written documentation like the board and landing howto pages already do. The page names the dm_rules gate, the file sink, the webhook dry-run and the redaction step, with no accounts or network needed.

## OPEN ROWS
Builds only on modules that already exist (dm_rules, notice, notify, notice_file, webhook, notice_redact, notice_config) and on examples/howto_notify.py; no code changes. Sibling H briefs touch other modules and land in any order.

## DONE WHEN
- docs/howto/notify.md exists and explains the dm_rules gate, the file sink, the webhook dry-run and the redaction step, and how to run python -m examples.howto_notify
- tests/test_docs_howto_notify.py passes and asserts every superleader/<name>.py path named in the page exists and that the page names dm_rules, notice, notify, notice_file and webhook
- every command in the page runs from a clean checkout and uses only the standard library and local fixtures
- python3 -m pytest -q tests/test_docs_howto_notify.py passes, since this row adds no code beyond the test

## FILES
- docs/howto/notify.md (new)
- tests/test_docs_howto_notify.py (new)

## CHECK
`python3 -m pytest -q tests/test_docs_howto_notify.py`
