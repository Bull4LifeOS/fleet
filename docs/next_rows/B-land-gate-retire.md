# B-land-gate-retire.md: retire the READY/SEEN/FIX land gate nothing calls live

## INTENT
superleader/land_gate.py turns a row's note list into a land or hold verdict (a READY must be seen, no FIX after it, the READY sha must match the branch head), but nothing live calls it: burst/supervisor.py imports only files_disjoint and queue, study/worker.py never touches the gate, and no workflow runs it. The only superloader/ importers are the dead kit modules superleader/landing_decide.py and superleader/status.py, and the rest are tests. Retire the gate and its tests, remove the land_gate import from landing_decide.py and status.py, edit docs/howto/landing.md so it no longer names superleader/land_gate.py, and drop land_gate from LANDING_MODULES in tests/test_docs_landing.py.

## OPEN ROWS
none among filed rows for the files this row names. land_gate imports nothing from superleader, so no other row retires a dependency of it; its superloader/ importers (landing_decide.py, status.py) are edited in this row only.

## DONE WHEN
- superleader/land_gate.py is deleted.
- tests/test_land_gate.py, tests/test_land_gate_edge.py, tests/test_git5_land_gate_repost_stale_seen_1215.py and tests/audit/test_land_gate_audit.py are deleted.
- superleader/landing_decide.py and superleader/status.py no longer import or reference land_gate.
- docs/howto/landing.md no longer contains superleader/land_gate.py and land_gate is removed from LANDING_MODULES in tests/test_docs_landing.py (its flow-steps assertion relaxed to match).
- python -m pytest -q tests/ passes whole.

## FILES
- superleader/land_gate.py (deleted)
- tests/test_land_gate.py (deleted)
- tests/test_land_gate_edge.py (deleted)
- tests/test_git5_land_gate_repost_stale_seen_1215.py (deleted)
- tests/audit/test_land_gate_audit.py (deleted)
- superleader/landing_decide.py (edited)
- superleader/status.py (edited)
- docs/howto/landing.md (edited)
- tests/test_docs_landing.py (edited)

## CHECK
python -m pytest -q tests/
