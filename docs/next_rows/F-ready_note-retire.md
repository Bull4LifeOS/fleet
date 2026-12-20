# F-ready_note-retire.md: retire the SEEN/READY note writer nothing runs

## INTENT
Retire superleader/ready_note.py, the SEEN/READY note writer whose only importers are dead kit modules (agent_run, landing_decide) and docs/howto/landing.md; the live harness writes READY notes itself in burst/supervisor.py around line 1394, so the module gains nothing.

## OPEN ROWS
none known - no open row names these files (SL-PLAN rounds 74-82 run on other letters' lines). STATUS-PREFLIGHT and RUNNER-HOUR-CUT touch burst/supervisor.py but this row changes no live file.

## DONE WHEN
- superleader/ready_note.py is deleted and `git grep -n -w ready_note -- superleader burst study .github` prints only the deleted module's own former references already removed (agent_run and landing_decide no longer import it).
- Its own test files are deleted: tests/test_ready_note.py, tests/test_ready_note_edge.py, tests/test_ready_note_hardening.py, tests/test_git9_ready_note_colon_attached_1215.py.
- superleader/agent_run.py no longer imports ready_note; `_note_for` formats the READY line inline as `READY <branch> <sha12>` (twelve hex characters of the sha) so `test_done_with_branch_and_sha_posts_a_parsable_ready_note` still expects `READY burst/r1 abcdef123456`.
- superleader/landing_decide.py no longer imports ready_note and no longer exposes a `ready_note` attribute.
- tests/test_review_8_14.py drops `ready_note` from its `from superleader import routing, ledger, clean, ready_note` line and removes only the `test_ready_note_latest_ready_none_variants`, `test_ready_note_seen_unicode_truncation` and `test_ready_note_parse_none` functions; every other test in the file is unchanged and passes.
- docs/howto/landing.md no longer imports ready_note; its READY-note example uses the inline `READY <branch> <sha>` spelling.
- examples/walkthrough.py no longer mentions ready_note in its example brief text.
- tests/retired_modules.txt gains one line `superleader/ready_note.py`.
- The builder's commit message carries the line `TEST-CHANGE-OK: retires ready_note`.
- `python3 -m pytest -q` passes whole.

## FILES
- superleader/ready_note.py (deleted)
- tests/test_ready_note.py (deleted)
- tests/test_ready_note_edge.py (deleted)
- tests/test_ready_note_hardening.py (deleted)
- tests/test_git9_ready_note_colon_attached_1215.py (deleted)
- superleader/agent_run.py (edited)
- superleader/landing_decide.py (edited)
- tests/test_review_8_14.py (edited)
- docs/howto/landing.md (edited)
- examples/walkthrough.py (edited)
- tests/retired_modules.txt (edited)

## CHECK
python3 -m pytest -q