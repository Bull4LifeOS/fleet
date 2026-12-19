# G-stall-wire

## INTENT

Wire superleader/stall.py into the runner seat loop: agent_loop in burst/supervisor.py counts each turn that ends with no change and, past the module's limit, posts one decided re-plan note on the row. The gap is measured: 41 percent of seat time went to doors that ended with no change and only 47 percent left a commit (engine's runner_goodput meter, 24 h to 12-18 16:31Z), and today a seat drops a row silently after two no-change tries per key, so a row that keeps returning nothing burns seat after seat with nothing that counts across re-opens. stall.update and stall.replan are exactly that counted rule; the runner harness has no such counter.

## OPEN ROWS

RUNNER-HOUR-CUT is open on burst/supervisor.py and owns its row-work and turn functions; this row's only live change is inside agent_loop's verdict-recording block (supervisor.py:1294-1300), a different function, so the files overlap only where that open row allows. No other open row is known to touch tests/test_stall.py.

## DONE WHEN

- burst/supervisor.py's agent_loop keeps one caller-owned stall state beside its tries map and, right after each row's verdict is recorded, calls superleader.stall.update on the row id: a no-change verdict counts one stalled cycle, every other verdict resets the count to zero; when superleader.stall.replan is true it posts one note on the row naming the counted no-change turns (trigger evidence, per the sl-q2 shape stall.py already implements) and resets the count, then claims its next row exactly as before. The import follows the file's own deferred-import style (as with superleader.files_disjoint at supervisor.py:720) so the file still loads standalone in its path-imported tests.
- A new test in tests/test_stall.py runs the live agent_loop on a planted board: a fake hub serving one workable row whose brief revision bumps after each of the first two no-change turns, with the row-work call stubbed to return no change each time. It asserts the re-plan note appears on the third no-change turn and on none before it, and that a turn reporting progress resets the count so no note can follow it. The test fails before the change (no such note is ever posted) and passes after.
- `python -m pytest -q tests/test_stall.py tests/test_supervisor_door_lines_1219.py tests/test_supervisor_door_pulse_1218.py tests/test_supervisor_door_shape_1218.py tests/test_supervisor_door_yield_1218.py tests/test_supervisor_drop_ledger_1218.py tests/test_supervisor_header_cut_1219.py tests/test_supervisor_preflight_1219.py tests/test_supervisor_retry_loop_1218.py` passes.

## FILES

- burst/supervisor.py (agent_loop's verdict-recording block only)
- superleader/stall.py (called, not edited)
- tests/test_stall.py (extended)

## CHECK

`python -m pytest -q tests/test_stall.py tests/test_supervisor_door_lines_1219.py tests/test_supervisor_door_pulse_1218.py tests/test_supervisor_door_shape_1218.py tests/test_supervisor_door_yield_1218.py tests/test_supervisor_drop_ledger_1218.py tests/test_supervisor_header_cut_1219.py tests/test_supervisor_preflight_1219.py tests/test_supervisor_retry_loop_1218.py`
