## INTENT
Wire superleader/zombie.py into the runner seat loop in burst/supervisor.py: agent_loop currently ends a seat idle after IDLE_S with no workable row, even when open rows remain on the board, so a seat with open work can stop and leave that work stranded. superleader.zombie.gate refuses an idle turn-end when open rows exist (the c07-idle-open-rows exam case), and superleader.zombie.classify flags a dead session still holding a claim; the harness has neither. Measured gap: 41 percent of seat time went to doors that ended with no change and only 47 percent left a commit (engine runner_goodput meter, 24 h to 12-18 16:31Z); ending idle with work open strands rows across re-opens.

## OPEN ROWS
STATUS-PREFLIGHT (engine) and RUNNER-HOUR-CUT (lead) are open on burst/supervisor.py (preflight and run_row/run_agent); this row changes only agent_loop's idle-end return, a different function, and names neither run_row nor run_agent. Hardening rows H-zombie-class and H-zombie-edge (area H, round 11) may be open on tests/test_zombie.py; this row builds on the module they pin and adds the integration test to that same file. No other open row is known to touch tests/test_supervisor*.py.

## DONE WHEN
- burst/supervisor.py's agent_loop, at its idle-end point (the `if not busy and time.time() - quiet_since >= IDLE_S` check), builds a record from the board state (claim None, session_live True, last_seen_at now, open_rows count of rows on the board) and calls superleader.zombie.gate; when the gate refuses, the seat does not end idle but sleeps NAP_S and asks again, so an open row keeps the seat alive. The import follows the file's deferred-import style (as superleader.files_disjoint at supervisor.py:726 and superleader.queue at :1305) so the file still loads standalone in its path-imported tests.
- A new test in tests/test_zombie.py runs the live agent_loop on a planted board: a fake hub serving rows where open rows remain, with run_row stubbed. It asserts the seat does not end idle while open rows exist (no 'idle' return) and does end idle once the board drains, and that a turn that reported progress resets the idle clock so no premature end follows it. The test fails before the change (idle return happens with open rows) and passes after.
- `python -m pytest -q tests/test_zombie.py tests/test_supervisor*.py` passes.

## FILES
- burst/supervisor.py
- superleader/zombie.py
- tests/test_zombie.py

## CHECK
python -m pytest -q tests/test_zombie.py tests/test_supervisor*.py