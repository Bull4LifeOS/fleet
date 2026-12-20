# B-land-gate-retire.md: retire the READY/SEEN/FIX land gate nothing calls live

## INTENT
superleader/land_gate.py turns a row's note list into a land or hold verdict (a READY must be seen, no FIX after it, the
READY sha must prefix-match the head). Nothing needs it live: the lander applies its own READY/SEEN/FIX gate before landing,
burst/supervisor.py works one row per turn and never imports land_gate, study/worker.py never touches it, and no workflow
runs it. Its only superleader/ importers are the dead landing_decide.py (which already tolerates a None gate) and status.py
(which uses only land_gate._note_text, inlined by this row); the rest are tests. Retiring it inlines that helper into
status.py, drops the land_gate import from landing_decide.py, trims docs/howto/landing.md, and deletes the module with its
tests, leaving the lander's own gate untouched.

## OPEN ROWS
none among filed rows for the files this row names, apart from docs/howto/landing.md and tests/test_docs_landing.py, which
the C-landing-apply-cluster-retire row also names: this row removes the land_gate section and LANDING_MODULES entry, that
row removes the landing_apply/branch/decide/events/merge/process/recover sections, written without fixed line numbers so
either order stays green. landing_decide.py is scheduled for deletion by C-landing-apply-cluster-retire, so if that row
lands first this row's landing_decide.py edit is a no-op; status.py is scheduled for deletion by the G-status-retire row
(if it is re-filed and lands), so if that row lands first this row's status.py edit is a no-op. Either order stays green
because both edits are removals of a dependency on a module this row deletes.

## DONE WHEN
- superleader/land_gate.py is deleted.
- tests/test_land_gate.py, tests/test_land_gate_edge.py, tests/test_git5_land_gate_repost_stale_seen_1215.py and
  tests/audit/test_land_gate_audit.py are deleted.
- superleader/landing_decide.py no longer imports land_gate: the try/except import block is removed and the module-level
  handle resolves to None, which `_gate_verdict` already treats as a land-with-no-gate verdict; the gate-dependent
  assertions in tests/test_landing_decide.py and tests/test_landing_decide_edge.py are updated to match, and
  `python -m pytest -q tests/test_landing_decide.py tests/test_landing_decide_edge.py` passes.
- superleader/status.py no longer imports land_gate and inlines `land_gate._note_text` so `status._note_text` keeps its
  present behaviour; `python -m pytest -q tests/test_status.py tests/test_status_edge.py` passes with no test file
  changed.
- docs/howto/landing.md no longer names superleader/land_gate.py and tests/test_docs_landing.py drops "land_gate" from
  LANDING_MODULES and the flow-steps assertion that requires it; `python -m pytest -q tests/test_docs_landing.py` passes.
- tests/test_review_1_7.py, tests/test_own_help_blocked_path_1210.py, tests/test_seen_duration_tail_1210.py and
  tests/test_seen_pairing_rate_1210.py no longer import land_gate, and `python -m pytest -q tests/` passes whole.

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
- tests/test_landing_decide.py (edited)
- tests/test_landing_decide_edge.py (edited)
- tests/test_review_1_7.py (edited)
- tests/test_own_help_blocked_path_1210.py (edited)
- tests/test_seen_duration_tail_1210.py (edited)
- tests/test_seen_pairing_rate_1210.py (edited)

## CHECK
python -m pytest -q tests/
"""