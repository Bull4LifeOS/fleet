# B-land_gate-retire.md

## INTENT
RETIRE superleader/land_gate.py. The landing gate is dead in the live harness (no caller in burst/, study/ or .github/): burst/supervisor.py already reads READY and FIX notes in waiting() and newest_fix(), and the module serves only superleader/status.py (cli) and docs/howto/landing.md, both of which can drop the import. Land gate closes no measured runner gap (47% commit rate, 41% no-change doors, 1560s first write), so it retires instead of wiring.

## OPEN ROWS
none: no open row touches these files

## DONE WHEN
- superleader/land_gate.py, tests/test_land_gate.py, and tests/test_land_gate_edge.py are deleted.
- The land_gate import and _note_text use are removed from superleader/status.py.
- docs/howto/landing.md and tests/test_docs_landing.py no longer name land_gate, and the land_gate references are removed from tests/test_review_1_7.py, tests/test_own_help_blocked_path_1210.py, tests/test_git5_land_gate_repost_stale_seen_1215.py, tests/test_seen_duration_tail_1210.py, tests/audit/test_land_gate_audit.py, and tests/test_seen_pairing_rate_1210.py.
- examples/walkthrough.py no longer mentions land_gate.py.
- tests/retired_modules.txt contains "superleader/land_gate.py".
- python3 -m pytest -q passes.

## FILES
superleader/land_gate.py, tests/test_land_gate.py, tests/test_land_gate_edge.py, superleader/status.py, docs/howto/landing.md, tests/test_docs_landing.py, tests/test_review_1_7.py, tests/test_own_help_blocked_path_1210.py, tests/test_git5_land_gate_repost_stale_seen_1215.py, tests/test_seen_duration_tail_1210.py, tests/audit/test_land_gate_audit.py, tests/test_seen_pairing_rate_1210.py, examples/walkthrough.py, tests/retired_modules.txt

## CHECK
python3 -m pytest -q