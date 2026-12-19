# E-notify-retire.md: retire the DM-notice sender chain nothing runs

## INTENT
Retire four modules of the outbound-DM chain - superleader/notify.py (high-level notifier gating a DM through dm_rules
and dispatching it to a webhook URL or a file sink), superleader/notice_batch.py (sends a batch of candidate notices
through the notifier), superleader/notice_file.py (appends outbound notices to a file sink) and superleader/notice_log.py
(records every outbound notice outcome as an event) - because nothing in the live harness runs any of them: burst/supervisor.py,
study/worker.py and every .github/workflows file send no DM, no Slack/Discord webhook and no notice event (census of main
1cd21c6b: zero references outside superleader/ itself), and the four are one closed component - notice_batch imports only
notify, notify imports dm_rules/notice/webhook/notice_file/outbox, notice_file imports only notice, notice_log imports
nothing - so no superleader/ file outside the four needs an edit. The measured seat-time gaps (47% of seat time left a
commit, 41% to no-change doors) are untouched by DM sending, and the kit's own ASK-HANG rule forbids waiting on a person
by any channel, so the sender chain is code that nothing runs and gains nothing.

## OPEN ROWS
- D-q11-outbox-driver (open): extends superleader/outbox.py, which notify.py imports; this row deletes notify.py and
  touches nothing of outbox.py, so the two rows' FILES stay disjoint and the outbox store and its tests stay green.
- The round-71 areas-H planner's note on webhook: superleader/webhook.py (area H) keeps its guarded imports of notice
  and notice_config and waits for them; this row deletes no file webhook.py imports, so its wait is unaffected.

## DONE WHEN
- The four module files are deleted: `git ls-files superleader/` lists no notify.py, notice_batch.py, notice_file.py or
  notice_log.py, and `grep -rn "import notify|import notice_batch|import notice_file|import notice_log" superleader/`
  is empty (no other superleader/ file imported any of the four).
- The deleted modules' own test files are deleted with them: tests/test_notify.py, tests/test_notify_edge.py,
  tests/test_notify_edge_extra.py, tests/test_howto_notify.py, tests/test_docs_howto_notify.py,
  tests/test_notice_batch.py, tests/test_notice_batch_edge.py, tests/test_notice_file.py,
  tests/test_notice_file_dry_run.py, tests/test_notice_log.py and
  tests/test_git38_notice_file_modes_cycle516_1215.py (its only superleader import is notice_file).
- `python3 -m pytest -q` passes whole: superleader/notice.py keeps its guarded notice_redact import, webhook.py keeps
  notice_config, outbox.py and its tests stay green untouched, and the notice-family tests that remain (notice,
  notice_redact, notice_config) pass unchanged.

## FILES
- superleader/notify.py (deleted), superleader/notice_batch.py (deleted), superleader/notice_file.py (deleted),
  superleader/notice_log.py (deleted)
- tests/test_notify.py, tests/test_notify_edge.py, tests/test_notify_edge_extra.py, tests/test_howto_notify.py,
  tests/test_docs_howto_notify.py, tests/test_notice_batch.py, tests/test_notice_batch_edge.py,
  tests/test_notice_file.py, tests/test_notice_file_dry_run.py, tests/test_notice_log.py,
  tests/test_git38_notice_file_modes_cycle516_1215.py (all deleted)

## CHECK
python -m pytest -q
