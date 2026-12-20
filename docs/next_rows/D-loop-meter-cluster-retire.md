# D-loop-meter-cluster-retire.md: retire the lead-wake glue and waste meter nothing live runs

## INTENT
Retire superleader/loop.py (one lead wake end to end against the board) and superleader/meter.py (idle and busy-with-no-gain meters read from an event log) as one dead cluster. Neither is imported by burst/supervisor.py or study/worker.py, and no .github workflow runs them: their only entry points are superleader/cli.py's `wake` and `meter` commands, which no seat runs because seats are driven by agent_loop, plus optional meter fallbacks in three fleet renderer modules that open retire rows already own. The live harness already records what these two would derive: run_row returns one verdict per row, agent_loop tallies verdicts per seat, and cool() rests a refused door per key, so none of the measured gaps (47 % of seat-hours left a commit, 41 % went to no-change doors, a good turn's first write after a median 1560 s) is a missing wake glue or waste meter.

## OPEN ROWS
- t_2612202005134ca018, t_261220200608baff10 and t_26122020061672ac22 own the three fleet renderer modules whose optional meter fallback this cluster would strand; this row edits none of their module files.
- t_261220200755485474 retires the event log both modules import; this row edits that log's test file only.
- t_261220203355e7e9ac already changes the orphan walkthrough example that imports loop; this row deletes that example's test and leaves the example to that row.

## DONE WHEN
- superleader/loop.py and superleader/meter.py are deleted; tests/test_loop.py, tests/test_loop_edge.py, tests/test_cli_wake.py, tests/test_cli_meter.py, tests/test_meter.py, tests/test_meter_edge.py, tests/audit/test_meter_audit.py and tests/test_walkthrough.py are deleted; tests/retired_modules.txt gains one line each for superleader/loop.py and superleader/meter.py.
- superleader/cli.py loses its loop and meter imports, _cmd_meter, _cmd_wake, their two dispatch lines and their names in the help list; `python3 -c "import superleader.cli as c; assert c.main(['--version']) == 0"` passes.
- tests/test_events.py keeps its events tests and loses only its loop and meter import and its four loop/meter tests; `python3 -m pytest -q tests/test_events.py` passes.
- tests/test_fleet_data.py, tests/test_fleet_html_edge.py, tests/test_fleet_markdown_edge.py and tests/test_git5_fleet_data_idle_fast_path_1215.py lose only their meter import and meter cases; each file passes under `python3 -m pytest -q`.
- tests/test_git22_cli_numeric_argv_cycle518_1215.py loses only its meter and wake cases; `python3 -m pytest -q tests/test_git22_cli_numeric_argv_cycle518_1215.py` passes.
- docs/howto/landing-events.md loses every loop.py and meter.py mention (the start and idle kinds become reserved with no emitter, the readers line drops meter, the `python3 -m superleader meter` line goes) while keeping its events.append and events.read documentation; tests/test_docs_landing_events.py maps start and idle to (None, ()) and drops meter.py from its readers assertion; `python3 -m pytest -q tests/test_docs_landing_events.py` passes.
- `python3 -m pytest -q tests/` passes whole.

## FILES
- superleader/loop.py (deleted)
- superleader/meter.py (deleted)
- superleader/cli.py (edited)
- docs/howto/landing-events.md (edited)
- tests/test_loop.py (deleted)
- tests/test_loop_edge.py (deleted)
- tests/test_cli_wake.py (deleted)
- tests/test_cli_meter.py (deleted)
- tests/test_meter.py (deleted)
- tests/test_meter_edge.py (deleted)
- tests/audit/test_meter_audit.py (deleted)
- tests/test_walkthrough.py (deleted)
- tests/test_events.py (edited)
- tests/test_fleet_data.py (edited)
- tests/test_fleet_html_edge.py (edited)
- tests/test_fleet_markdown_edge.py (edited)
- tests/test_git5_fleet_data_idle_fast_path_1215.py (edited)
- tests/test_git22_cli_numeric_argv_cycle518_1215.py (edited)
- tests/test_docs_landing_events.py (edited)
- tests/retired_modules.txt (edited)

## CHECK
python3 -m pytest -q tests/
