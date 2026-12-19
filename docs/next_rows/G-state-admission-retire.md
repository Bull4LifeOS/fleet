# G-state-admission-retire.md: retire the state-admission envelope nothing runs

## INTENT
superleader/state_admission.py admits or quarantines a hold, cooldown, pin or cache entry by owner, fencing generation, observation and expiry times, dependency versions and a precondition, copying Selective skill maintenance and GATE-DT. Nothing needs it live: its only importer is superleader/routing.py, which has no caller in burst/, study/ or .github/, and the live harness never admits state envelopes (burst/supervisor.py and study/worker.py do not import it). The measured gaps (47 % of seat-hours left a commit, 41 % went to doors that ended with no change, a good turn's first write at a median 1560 s) are not a missing state admission, so this dead module and its tests are retired.

## OPEN ROWS
none among filed rows for the files this row names. D-routing is planned in the D line and may also touch superleader/routing.py; if that row lands first the state_admission import is already gone and this row's routing.py edit becomes a no-op.

## DONE WHEN
- superleader/state_admission.py and tests/test_state_admission.py and tests/test_sl_kit_k3_state_admission.py are deleted.
- superleader/routing.py no longer imports state_admission and keeps its present behaviour, with `python -m pytest -q tests/test_routing.py` passing with no test file changed.
- No import of state_admission remains under superleader/: `git grep -n "state_admission" -- superleader` prints nothing.
- `python -m pytest -q tests/` passes whole.

## FILES
- superleader/state_admission.py (deleted)
- tests/test_state_admission.py (deleted)
- tests/test_sl_kit_k3_state_admission.py (deleted)
- superleader/routing.py (edited)

## CHECK
python -m pytest -q tests/