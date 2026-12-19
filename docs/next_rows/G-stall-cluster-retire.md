# G-stall-cluster-retire.md: retire the stall verdict and wake action chain nothing runs

## INTENT
superleader/stall.py counts a row's cycles without progress and classifies one claimed row into seat_gone, no_progress, waiting, looping or unknown, and superleader/wake.py routes those verdicts into answer, unblock or stop actions and refuses wakes with no trigger evidence. Nothing needs either live: stall's only importers are superleader/scale_sim.py and wake.py, and wake's only importer is superleader/loop.py, none of which has a caller in burst/, study/ or .github/. The live harness never classifies or routes row stalls (burst/supervisor.py cuts a hung turn at STALL_S and study/worker.py runs shards), so the measured gaps (47 % of seat-hours left a commit, 41 % went to doors that ended with no change, a good turn's first write at a median 1560 s) are not a missing stall verdict, and the cluster retires together.

## OPEN ROWS
none among filed rows for the files this row names. F-scale-sim is planned in the F line and may also touch superleader/scale_sim.py; if that row lands first the stall import is already gone and this row's scale_sim.py edit becomes a no-op. D-loop is planned in the D line and may also touch superleader/loop.py; if that row lands first the wake import is already gone.

## DONE WHEN
- superleader/stall.py and superleader/wake.py are deleted.
- superleader/scale_sim.py no longer imports stall, and superleader/loop.py no longer imports wake, with their tests still passing.
- tests/test_stall.py, tests/test_wake.py, tests/test_wake_edge.py, tests/test_cli_wake.py, tests/test_sl_kit_k2_stall_verdict.py and tests/test_review_1_7.py are deleted or edited so no import of stall or wake remains.
- No import of stall or wake remains under superleader/: `git grep -n "stall\|wake" -- superleader` prints only the words in comments and docstrings.
- `python -m pytest -q tests/` passes whole.

## FILES
- superleader/stall.py (deleted)
- superleader/wake.py (deleted)
- superleader/scale_sim.py (edited)
- superleader/loop.py (edited)
- tests/test_stall.py (deleted)
- tests/test_wake.py (deleted)
- tests/test_wake_edge.py (deleted)
- tests/test_cli_wake.py (deleted)
- tests/test_sl_kit_k2_stall_verdict.py (deleted)
- tests/test_review_1_7.py (edited)

## CHECK
python -m pytest -q tests/