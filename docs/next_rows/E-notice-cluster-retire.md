# E-notice-cluster-retire.md: retire the dead outbound-notice family - notice, notice_redact and outbox

## INTENT
Retire the three surviving dead outbound-notice modules: superleader/notice.py (renders an allowed DM into a webhook payload), superleader/notice_redact.py (the secret scrubber notice.py calls on the allowed path) and superleader/outbox.py (the transactional DM delivery store the landed D-q11 driver extended). Nothing in the live harness runs any of them - no burst/, study/ or .github/ line touches any of the three, and superleader/webhook.py's lazy import of notice is guarded and silent when it is absent. The live harness tells people only on the board rows themselves (burst/supervisor.py Hub.note at :106, called at :271, :275 and :1139, its only superleader import is files_disjoint at :772), so none of the measured gaps (47 % of seat-hours left a commit, 41 % went to doors that ended with no change, first write at a median 1560 s) is a missing DM sender, and ASK-HANG forbids waiting on a person by any channel. The DM gate that still runs - superleader/dm_rules.py - stays, documented in docs/OPERATING_MODEL.md:110-119; docs/howto/notify.md documents only retired modules plus that same gate, so it goes with the row.

## OPEN ROWS
- H-webhook-retire (round 82, feed a523944c) owns superleader/webhook.py and tests/test_webhook.py, tests/test_webhook_edge.py and tests/test_webhook_url.py: this row names none of those files. It deletes webhook.py whole later; deleting notice.py leaves it with a guarded import of nothing - exactly what its lazy import tolerates.
- E-model-score-retire (round 70, feed 32535e18; fed 6 of 8) owns model_score.py, models_dev.py, model_filter.py, model_pick.py and their test files: disjoint.
- E-opencode-adapter-retire (round 70, feed 32535e18) owns opencode_adapter.py and its tests/audit file: disjoint.
- D-loop-meter-retire (round 83, feed e996057f) owns docs/howto/landing-events.md and tests/test_docs_landing_events.py: this row names neither. (Round 83's notice-cluster brief was dropped at that feed for touching both - this row is its corrected re-file.)
- D-leaderboard-cluster-retire (round 83, feed e996057f) owns the leaderboard cluster: disjoint.
- The G-*.md briefs from round 83's G line sit on this branch, unfiled: G-stall-cluster-retire, G-status-retire, G-sqlite-board-retire and the rest name only G-line files; disjoint.
- D-q11-outbox-driver (round ~71, landed at 24e08f90) owned outbox.py; it has landed, so no open row owns outbox.py or its tests.
- notice_config.py is NOT retired here: tests/test_webhook_url.py (H row owns) hard-imports it at :18, so it must stay until the H row lands; this row retires notice.py and notice_redact.py only and never touches notice_config.py, test_notice_config.py or test_notice_config_edge.py.

## DONE WHEN
- The three modules are deleted, and no superleader/ file imports any of them except webhook.py's guarded lazy import, which the open H-webhook-retire row deletes together with webhook.py: `git grep -nE "from superleader import (notice|notice_redact|outbox)\\b|import superleader\\.(notice|notice_redact|outbox)\\b|from \\. import (notice|notice_redact|outbox)\\b" -- superleader | head -5` prints only webhook.py's lazy import of notice.
- The dm_rules gate this row leaves behind is intact: `python3 -c "from superleader import dm_rules; assert dm_rules.classify('HELP x')['ok']"` exits 0.
- These test files are gone: tests/test_notice.py, tests/test_notice_edge.py, tests/test_notice_redact.py, tests/test_notice_redact_edge.py, tests/test_notice_redact_wire.py, tests/test_git9_notice_redact_guard_cycle531_1215.py, tests/test_git45_notice_redact_quoted_tail_cycle515_1215.py, tests/test_outbox.py and tests/test_sl_kit_k10_dm_outbox.py.
- The two READY-PATCH carriers keep their study-note checks and lose only the module parts: tests/test_git14_base64url_long_run_cycle514_1215.py drops its notice_redact import, its FIXED_LONG_RUN_SRC and LEAK_BLOBS constants and its three redaction tests (test_base64url_long_run_redacted, test_fixed_class_redacts_every_leak, test_unpatched_long_run_and_label_controls_unchanged), keeping the study-note checks and the embedded study text; tests/test_git32_notice_redact_quoted_space_cycle495_1215.py drops its notice_redact import, the _assert_tail_gone helper and the SENTINEL/TAIL_WORDS constants and its five redaction tests (test_quoted_passphrase_is_redacted_whole, test_json_quoted_secret_and_scheme_shapes, test_one_word_quoted_value_still_redacts, test_unquoted_redaction_and_sentence_survival_unchanged, test_already_redacted_and_other_passes_unchanged), keeping the study-note checks and the embedded study text. `python -m pytest -q tests/test_git14_base64url_long_run_cycle514_1215.py tests/test_git32_notice_redact_quoted_space_cycle495_1215.py` passes.
- docs/howto/notify.md is deleted; no test file pins that page (nothing in tests/ references notify.md or howto/notify).
- `python -m pytest -q tests/` passes whole, with only the intended deletions and the two carriers edited.

## FILES
- superleader/notice.py (deleted)
- superleader/notice_redact.py (deleted)
- superleader/outbox.py (deleted)
- docs/howto/notify.md (deleted)
- tests/test_notice.py (deleted)
- tests/test_notice_edge.py (deleted)
- tests/test_notice_redact.py (deleted)
- tests/test_notice_redact_edge.py (deleted)
- tests/test_notice_redact_wire.py (deleted)
- tests/test_git9_notice_redact_guard_cycle531_1215.py (deleted)
- tests/test_git45_notice_redact_quoted_tail_cycle515_1215.py (deleted)
- tests/test_outbox.py (deleted)
- tests/test_sl_kit_k10_dm_outbox.py (deleted)
- tests/test_git14_base64url_long_run_cycle514_1215.py (edited)
- tests/test_git32_notice_redact_quoted_space_cycle495_1215.py (edited)

## CHECK
python -m pytest -q tests/
