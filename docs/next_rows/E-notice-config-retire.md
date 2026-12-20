# E-notice-config-retire.md: retire the offline notice-settings checker nothing runs

## INTENT
Retire superleader/notice_config.py (offline problems with outbound notice settings) because nothing in the live harness runs it: burst/supervisor.py writes every fleet note to the board (Hub.note at burst/supervisor.py:106, called at :271, :275 and :1139) and its only HTTP is the board API and the door preflights, so no measured gap (47 % of seat-hours left a commit, 41 % went to doors that ended with no change, first write at a median 1560 s) is a notice-config gap, and ASK-HANG forbids waiting on a person by any channel. Its only kit importer is superleader/webhook.py (guarded lazy import at :29, used in _webhook_url_problem at :73), and webhook.py is owned by the open H-webhook-retire row (round 82, feed a523944c), which deletes webhook.py and tests/test_webhook_url.py; this row edits those two files to drop the notice_config reference and must land after H-webhook-retire so the guarded import and the hard import at tests/test_webhook_url.py:18 are removed together.

## OPEN ROWS
- H-webhook-retire (round 82, feed a523944c) owns superleader/webhook.py and tests/test_webhook.py, tests/test_webhook_edge.py and tests/test_webhook_url.py: this row edits webhook.py and tests/test_webhook_url.py to drop the notice_config reference, so it must land after H-webhook-retire (or coordinate FILES with that row); no other open row names notice_config.py.
- E-notice-cluster-retire (round 86, filed d89a36d1) owns notice.py, notice_redact.py and outbox.py and explicitly declines notice_config, leaving it to the H row: disjoint from this row's files.

## DONE WHEN
- superleader/notice_config.py, tests/test_notice_config.py and tests/test_notice_config_edge.py are deleted.
- superleader/webhook.py no longer imports notice_config (the guarded `try: from . import notice_config` block is replaced with `notice_config = None`, preserving the None fallback that _webhook_url_problem already handles at :63).
- tests/test_webhook_url.py no longer imports notice_config (the hard `from superleader import notice_config, webhook` at :18 becomes `from superleader import webhook`).
- `grep -rn "notice_config" superleader/` prints nothing except the None fallback line in webhook.py.
- `python -m pytest -q` passes whole.

## FILES
- superleader/notice_config.py (deleted)
- tests/test_notice_config.py (deleted)
- tests/test_notice_config_edge.py (deleted)
- superleader/webhook.py (edited: remove guarded notice_config import)
- tests/test_webhook_url.py (edited: remove notice_config from import)

## CHECK
python -m pytest -q