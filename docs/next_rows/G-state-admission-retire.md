# G-state-admission-retire.md: retire the state-admission envelope nothing runs

## INTENT
superleader/state_admission.py admits or quarantines a hold, cooldown, pin or cache entry by owner, fencing generation, observation and expiry times, dependency versions and a precondition (docs/research/sl-q9.md). Its only importer is superleader/routing.py, which validates a row's optional envelope before its pin can steer the seat (routing.py:93), and routing.py has no caller in burst/, study/, .github/ or superleader/ — only test files import it. Nothing needs it live: the live harness does not admit state envelopes (burst/supervisor.py and study/worker.py do not import it), and the measured gaps (47 percent of seat-hours left a commit, 41 percent went to doors that ended with no change, a good turn's first write at a median 1560 s) are not a missing state admission, so this dead module, its tests and its one routing.py validation call site are retired.

## OPEN ROWS
RUNNER-HOUR-CUT is open on burst/supervisor.py and forbids naming run_row or run_agent; this row touches no file in burst/supervisor.py. No open row names superleader/routing.py, superleader/state_admission.py or the two test files this row deletes (routing.py is unchanged by any open row, and the exam case I-weak-model-route, which imports routing.py only, stays untouched).

## DONE WHEN
- superleader/state_admission.py, tests/test_state_admission.py and tests/test_sl_kit_k3_state_admission.py are deleted.
- superleader/routing.py no longer imports or calls state_admission: the optional envelope validation in the pin path goes away, every other path keeps its present behaviour, `git grep -n "state_admission" -- superleader` prints nothing, and `python -m pytest -q tests/test_routing.py tests/test_routing_edge.py` passes with no test file changed.
- routing.py's docstring no longer claims an envelope is validated by a retired module.
- `python -m pytest -q tests/` passes whole.

## FILES
- superleader/state_admission.py (deleted)
- tests/test_state_admission.py (deleted)
- tests/test_sl_kit_k3_state_admission.py (deleted)
- superleader/routing.py (edited)

## CHECK
python -m pytest -q tests/
