## INTENT
Wire superleader/stall.py into the runner seat loop: agent_loop in burst/supervisor.py keeps one caller-owned stall count beside its tries map and, past the module's limit of two no-change turns (STALL_LIMIT at stall.py:28), posts one decided re-plan note on the row and resets the count. The gap is measured: 41 percent of seat time went to doors that ended with no change and only 47 percent left a commit (engine's runner_goodput meter, 24 h to 12-18 16:31Z), and today a seat drops a row silently after two no-change tries per key, so a row that keeps returning nothing burns seat after seat with nothing that counts across re-opens. stall.update and stall.replan are exactly that counted rule; the runner harness has no such counter.

## OPEN ROWS
RUNNER-HOUR-CUT is open on burst/supervisor.py and owns its row-work and turn functions (run_row, run_agent); this row's only live change is inside agent_loop's verdict-recording block (burst/supervisor.py:1411-1414), a different function, so it names neither of those. No other open row is known to touch tests/test_stall.py.

## DONE WHEN
- burst/supervisor.py's agent_loop keeps one caller-owned stall state beside its tries map (initialized at supervisor.py:1347) and, right after each row's verdict is recorded in the stats block (supervisor.py:1411-1414), calls superleader.stall.update on the row id: a 'nothing' verdict (the no-change verdict run_row returns at supervisor.py:1195) counts one stalled cycle, every other verdict resets the count to zero; when superleader.stall.replan is true it posts one note on the row naming the counted no-change turns and resets the count, then claims its next row exactly as before. The import follows the file's own deferred-import style (as with superleader.files_disjoint at supervisor.py:726 and superleader.queue at :1305) so the file still loads standalone in its path-imported tests.
- A new test in tests/test_stall.py runs the live agent_loop on a planted board: a fake hub serving one workable row whose brief_rel bumps after each of the first two no-change turns, with run_row stubbed to return 'nothing' each time. It asserts the re-plan note appears on the third no-change turn and on none before it, and that a turn reporting progress resets the count so no note can follow it. The test fails before the change (no such note is ever posted) and passes after.
- `python -m pytest -q tests/test_stall.py tests/test_supervisor*.py` passes.

## FILES
- burst/supervisor.py
- superleader/stall.py
- tests/test_stall.py

## CHECK
python -m pytest -q tests/test_stall.py tests/test_supervisor*.py
