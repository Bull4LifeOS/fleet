# G-stall-retire.md: retire the stall counter and verdict nothing runs

## INTENT
Retire superleader/stall.py: the per-row stall counter (update, replan, counts, reset_counts) and the STALL-VERDICT classer (verdict, evidence_seen). The counter half has zero non-test callers anywhere in burst/, study/, .github/ or superleader/. The verdict half serves only superleader/wake.py's STALL-VERDICT routing (wake.py:14/17 import, :155 evidence_seen, :190 verdict), and that routing runs only when wake.plan is handed an evidence argument — the only in-repo caller, superleader/loop.py:171, calls wake.plan(inbox, rows, me) with no evidence, so no verdict is ever classed, routed or refused in-repo. The live harness already caps and cuts stalls itself: burst/supervisor.py's agent_loop drops a row after two no-change tries per (row, fix, brief) key, and run_agent cuts a silent turn at STALL_S (supervisor.py:47, 7 min) and a refusal loop at RETRY_LOOP_S (supervisor.py:285, 10 min, rc 125), so none of the measured gaps (47 % of seat time left a commit, 41 % went to doors that ended with no change, a good turn's first write at a median 1560 s) is a missing stall module. Retiring it deletes dead code and one dormant import edge; no live path changes.

## OPEN ROWS
- Prior G-line rows that named stall are dropped, not open: G-stall-wire (round 76, removed by feeders cc1821a6 and 90dcd90d) and G-stall-cluster-retire (round 83, removed by feeder 26caff80). The r83 row's claim that superleader/scale_sim.py imports stall is stale: scale_sim.py is no longer on main.
- RUNNER-HOUR-CUT and STATUS-PREFLIGHT touch burst/supervisor.py; this row edits no live file, so it collides with neither. Rounds 74-82 ran other letters' lines.
- No open row names superleader/stall.py, tests/test_stall.py or tests/test_sl_kit_k2_stall_verdict.py.

## DONE WHEN
- superleader/stall.py, tests/test_stall.py and tests/test_sl_kit_k2_stall_verdict.py are deleted; tests/retired_modules.txt gains one line `superleader/stall.py`, union-merged.
- superleader/wake.py no longer imports stall: the try/except import block (wake.py:14/17), _VERDICT_ACTION (:30), _REFUSALS (:39), _evidence_for (:142), _claimed_route (:160), refusals() (:271) and reset_refusals() (:281) are removed, and the module docstring no longer names the STALL-VERDICT routing.
- wake.plan's signature becomes plan(inbox, rows, me): the evidence/now parameters and the verdicts/route/refused keys are removed, and it returns {'answer', 'take', 'hand', 'idle'} with idle = (take is None) and (not answer) — identical behaviour to today's evidence=None path (wake.py:261-264), so superleader/loop.py:171 and tests/test_wake.py see no change.
- tests/test_wake.py is unchanged and passes; tests/test_stall_gap_1219.py and tests/test_stall_work_1220.py are NOT touched — they test burst/supervisor.py's STALL-GAP/STALL-WORK cuts, not superleader/stall.py.
- No test of retired code is edited (both stall test files are deleted), so the builder's commit carries no TEST-CHANGE-OK line; tests/test_validate_next_rows.py is not edited.
- `python3 -m pytest -q` passes whole.

## FILES
- superleader/stall.py (deleted)
- tests/test_stall.py (deleted)
- tests/test_sl_kit_k2_stall_verdict.py (deleted)
- superleader/wake.py (edited)
- tests/retired_modules.txt (edited)

## CHECK
python3 -m pytest -q