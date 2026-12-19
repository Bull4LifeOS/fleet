## INTENT
Retire superleader/webhook.py: it posts one rendered notice payload to a Slack- or Discord-compatible webhook URL through an injectable transport (a dry run returns the payload without a send, and dm_rules gates what may be sent), and nothing in the live harness runs it: burst/supervisor.py writes every fleet note to the board (Hub.note, burst/supervisor.py:105) and its only HTTP is the board API and the door preflights, so no measured seat-time gap (47% commit rate, 41% no-change doors, 1560 s first write) is a notice-send gap. Its one kit importer, superleader/notify.py:38, is a guarded import deleted by the open E-notify-retire row, and notify's degraded path with this module already absent is exactly what the DM-outbox exam test exercises (tests/test_sl_kit_k10_dm_outbox.py:273 sets the module to None and asserts the send still routes and records), so nothing depends on it.

## OPEN ROWS
E-notify-retire (open, filed by the 12-19 feed at 32535e18) deletes superleader/notify.py, the only superleader/ file importing this module (notify.py:38; the repo-wide grep finds no other - tests/audit/test_notify_audit.py:106 imports notify and only names this module in its docstring); this row is built after that row lands and shares no file with its FILES, whose test list owns no test_webhook file. That row's own OPEN ROWS note already says this module (area H) waits for it. No other open row touches superleader/webhook.py or its test files.

## DONE WHEN
- superleader/webhook.py, tests/test_webhook.py, tests/test_webhook_edge.py and tests/test_webhook_url.py are deleted.
- `grep -rn "import webhook" superleader/` is empty once E-notify-retire has landed (it deletes superleader/notify.py, the only file holding such an import; this module keeps its own guarded imports of dm_rules and notice_config, which that row does not touch, and they go with it here).
- `python3 -m pytest -q` passes whole: tests/test_docs_howto_notify.py, whose test_named_modules_exist pins superleader/webhook.py into existence through docs/howto/notify.md, is deleted with superleader/notify.py by E-notify-retire before this row runs, and that row's FILES already own it; the doc page itself stays untouched (outside this row's FILES) and goes stale with the sender chain.

## FILES
- superleader/webhook.py (deleted)
- tests/test_webhook.py (deleted)
- tests/test_webhook_edge.py (deleted)
- tests/test_webhook_url.py (deleted)

## CHECK
python -m pytest -q tests/
