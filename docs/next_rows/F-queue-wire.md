# F-queue-wire.md: wire the gain-per-cost rank into the runner seat's row pick

## INTENT
Wire superleader/queue.py (ranks a lead's open work by gain per cost: queue.value is score over cost, unscored rows
count 0) into burst/supervisor.py's agent_loop because the live harness picks rows in board order and never ranks them:
agent_loop (burst/supervisor.py:1223) builds its todo list in hub.rows() order (:1242-1247) and takes todo[0] at :1271,
so a seat with scarce hours works whatever the board listed first instead of the biggest gain per cost - part of why only
47% of the 139.7 measured seat-hours left a commit while 41% went to doors that ended with no change. The row changes ONE
live file, burst/supervisor.py, adding one module-level helper pick_first(todo) that orders the todo entries by
superleader.queue.value of their row dicts, and calling it at the one named place (the todo[0] pick at :1271); rows the
board does not score keep today's exact board order (value 0 for all, stable sort), so the change can never reorder work
the board has not estimated.

## OPEN ROWS
- RUNNER-HOUR-CUT (open, a lead seat on burst/supervisor.py): it forbids WIRE rows naming run_row or run_agent; this row
  names neither - its one live call site is agent_loop's todo pick at burst/supervisor.py:1271 and its helper
  pick_first, which run_row (:1286) and run_agent only consume as callers of agent_loop's choice.
- E-q14-span-fit-experiment, F-q16-keep-two-ledgers, D-q11-outbox-driver, G-q17-rule-door-retire (open research rows):
  they extend scale_sim, pass_ledger, outbox and rule_ledger; none touches burst/supervisor.py, superleader/queue.py or
  this row's test file, so the FILES stay disjoint.

## DONE WHEN
- burst/supervisor.py's agent_loop calls the new pick_first(todo) at the todo[0] pick (burst/supervisor.py:1271), and
  pick_first imports superleader.queue lazily (the same guarded style as the files_of import at :720) and falls back to
  todo[0] in board order when the kit is absent, so a broken import can never stop a seat.
- In tests/test_supervisor_pick_order.py (new), the live function runs on planted cases: a todo list whose board-first
  entry carries score 2 cost 1 and whose second entry carries score 9 cost 1 returns the second entry (gain per cost 9
  beats 2), a blocked-flagged entry is never picked, and a todo of two unscored entries and a one-entry todo return
  exactly today's board-order choice - each assertion fails before the change (no pick_first, todo[0] wins) and passes
  after it.
- `python -m pytest -q tests/test_queue.py tests/test_supervisor_pick_order.py tests/test_supervisor_*.py` passes:
  queue.py's own ranking tests stay green untouched and the existing supervisor tests (retry loop, door lines, header
  cut, preflight) stay green with the reordered pick.

## FILES
- burst/supervisor.py (pick_first helper added, one call site at the :1271 pick)
- superleader/queue.py (unchanged: the module the helper calls)
- tests/test_queue.py (unchanged: queue.py's regression file)
- tests/test_supervisor_pick_order.py (new)

## CHECK
python -m pytest -q tests/test_queue.py tests/test_supervisor_pick_order.py tests/test_supervisor_*.py
