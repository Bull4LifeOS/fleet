# D-loop-meter-retire.md: retire the lead wake and the event-log meter the harness runs neither of

## INTENT
Retire superleader/loop.py (one wake of a lead: read the assigned and open rows,
wake.plan, claim the row it takes, post one WAKE note) and superleader/meter.py
(the waste meters over the kit's own events log: idle minutes, busy-with-no-gain
agents, one summary line per agent). They are the writer and reader of one event log
only the kit's CLI touches: outside tests their only callers are cli.py's wake and
meter commands (imports at cli.py:21-22, the events import those two commands use at
:20, _cmd_meter :215, _cmd_wake :321, dispatch :593-596), and no workflow, supervisor
or worker line runs that CLI (superleader_burst.yml runs python3 burst/supervisor.py,
study_workers.yml runs python3 study/worker.py, superleader_tests.yml runs pytest and
the supervisor selftest). The live harness already does both jobs: each runner seat
claims, works and posts in its own continuous loop (agent_loop reads the board at
burst/supervisor.py:1492, runs each row via run_row at :1170), and the fleet's waste
meters come from the supervisor's own per-turn log lines (the first-write line at
:1339 and the verdict tallies in agent_loop) that the engine's runner_goodput tool
reads (supervisor.py:162-164) - the 47 %, 41 % and 1560 s numbers were measured with
neither module. One row carries both modules because both retire through the same
cli.py edit.

## OPEN ROWS
- The board is not readable from this worktree (no .superleader config on disk, gh is
  not authenticated), the same situation rounds 83, 86 and 90 recorded. This row
  re-files the loop-meter retire so a dropped brief still yields a row; if an open
  row already names superleader/loop.py or superleader/meter.py the feeder drops this
  brief as a duplicate.
- none among filed rows for the files this row names. The fed E-model-score-retire
  brief (round 70, feed 32535e18) deletes models_dev.py, whose guarded meter block
  (models_dev.py:24-29) ends in the `_meter = None` fallback for an absent
  module, so this row does not touch that file. The fed A retire briefs (rounds 72
  and 77) name only fleet_aging, fleet_diff, fleet_enrich, fleet_orphans, fleet_rate
  and fleet_files, disjoint from this row's fleet_data.py, fleet_html.py and
  fleet_markdown.py edits.
- RUNNER-HOUR-CUT (open, a lead seat on burst/supervisor.py) names neither run_row
  nor run_agent; this row's edits are cli/fleet_data/fleet_html/fleet_markdown only.

## DONE WHEN
- superleader/loop.py and superleader/meter.py are deleted; cli.py loses the loop and
  meter imports (:21-22), the events import (:20), _cmd_meter (:215), _cmd_wake (:321)
  and their two dispatch lines (:593-596); `python3 -c "import superleader.cli as c;
  assert c.main(['--version']) == 0"` passes, and `git grep -nE "import (loop|meter)\b"
  -- superleader` prints nothing.
- superleader/fleet_data.py keeps its report shape and computes both sections itself:
  idle_minutes from its own _idle_minutes_fast twin (fleet_data.py:386-396) at every
  log size, and busy_no_gain with its own window scan (start/end activity inside the
  hours window with no row_done), removing the _meter_mod import block (:29-34) and
  both call sites (:534-558); tests/test_fleet_data.py keeps its assertions with the
  meter import and its two meter-oracle asserts replaced by the same values inline
  (a planted two-agent log returns idle {'a': 10.0, 'b': 5.0}; empty inputs return
  idle {} and busy []).
- superleader/fleet_html.py drops its guarded meter import (:14-16) and the
  idle-from-events fallback (:382-383); superleader/fleet_markdown.py drops its
  guarded meter import (:13-15) and its meter.idle_minutes fallback block (:397-420);
  models_dev.py is untouched.
- The howto pin goes with them: docs/howto/landing-events.md keeps its landing_events
  sections and loses every loop.py and meter.py mention (the two loop rows of its
  event-kind table become reserved rows like the end row, the readers line, the
  `from superleader import fleet_rate, meter` example, the meter.summary calls and
  the `superleader meter` command line); tests/test_docs_landing_events.py changes
  only its EXPECTED map ("start" and "idle" to (None, ())) and drops only "meter.py"
  from its readers assertion, keeping every landing_events test green.
- tests/test_loop.py, tests/test_loop_edge.py, tests/test_cli_wake.py,
  tests/test_cli_meter.py, tests/test_meter.py, tests/test_meter_edge.py,
  tests/audit/test_meter_audit.py and tests/test_walkthrough.py are deleted;
  tests/test_events.py keeps its six events tests and loses only its loop and meter
  import and its four loop/meter tests; tests/test_fleet_html_edge.py loses only its
  two meter-monkeypatch tests; tests/test_fleet_markdown_edge.py loses only the meter
  part of test_injected_failures_do_not_crash; tests/test_git5... keeps its
  _idle_minutes_fast pins with inline values; tests/test_git22... loses only its seven
  meter/wake test functions, keeping six status and unknown-command tests.
- tests/retired_modules.txt gains two lines `superleader/loop.py` and
  `superleader/meter.py`.
- `python -m pytest -q` passes whole.

## FILES
- superleader/loop.py, superleader/meter.py (deleted)
- superleader/cli.py, superleader/fleet_data.py, superleader/fleet_html.py,
  superleader/fleet_markdown.py, docs/howto/landing-events.md (edited)
- tests/test_loop.py, tests/test_loop_edge.py, tests/test_cli_wake.py,
  tests/test_cli_meter.py, tests/test_meter.py, tests/test_meter_edge.py,
  tests/audit/test_meter_audit.py, tests/test_walkthrough.py (deleted)
- tests/test_events.py, tests/test_fleet_data.py, tests/test_fleet_html_edge.py,
  tests/test_fleet_markdown_edge.py, tests/test_git5_fleet_data_idle_fast_path_1215.py,
  tests/test_git22_cli_numeric_argv_cycle518_1215.py, tests/test_docs_landing_events.py
  (edited)
- tests/retired_modules.txt (edited)

## CHECK
python -m pytest -q