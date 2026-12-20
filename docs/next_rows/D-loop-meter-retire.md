# D-loop-meter-retire.md: retire the lead-wake glue and waste meter nothing runs live

## INTENT
Retire superleader/loop.py (one wake of a lead end to end against the board) and superleader/meter.py (waste meters from an event log) as a dead cluster. Neither is called by the live harness: burst/supervisor.py and study/worker.py never import them. The only superleader/ importer is superleader/cli.py, which exposes `wake` and `meter` commands that no live seat runs (seats are driven by burst/supervisor.py's agent_loop, not by cli wake); examples/walkthrough.py also imports loop but is an orphan demo no test runs (examples/ is not a feeder-admitted path), so it stays untouched by this row. The live harness already records seat activity and verdicts per row (run_row returns 'ready'/'red'/'nothing'/'cooling' and agent_loop tallies them), and cooling per key rests refused doors, so neither a lead-wake glue module nor a waste meter over an event log closes any measured gap (47 % of seat-hours left a commit, 41 % went to no-change doors, a good turn's first write after a median 1560 s). The docs/howto/landing-events.md page and its test pin both modules and are edited with them.

## OPEN ROWS
none (no open row names superleader/loop.py or superleader/meter.py on main).

## DONE WHEN
- superleader/loop.py and superleader/meter.py are deleted; `git grep -nE "import (loop|meter)\b" -- superleader` prints nothing.
- superleader/cli.py loses the loop and meter imports (lines 21-22), the events import (line 20), _cmd_meter (line 215), _cmd_wake (line 321) and their two dispatch lines (lines 593-596); `python3 -c "import superleader.cli as c; assert c.main(['--version']) == 0"` passes.
- superleader/fleet_data.py, superleader/fleet_html.py and superleader/fleet_markdown.py drop their guarded `from . import meter` imports; the meter-monkeypatch tests that target them are removed.
- docs/howto/landing-events.md keeps its landing_events sections and loses every loop.py and meter.py mention (the two loop rows of its event-kind table become reserved rows, the readers line drops meter, the `from superleader import fleet_rate, meter` example, the meter.summary calls and the `superleader meter` command line); tests/test_docs_landing_events.py changes only its EXPECTED map ("start" and "idle" to (None, ())) and drops only "meter.py" from its readers assertion.
- Deleted tests: tests/test_loop.py, tests/test_loop_edge.py, tests/test_cli_wake.py, tests/test_cli_meter.py, tests/test_meter.py, tests/test_meter_edge.py, tests/audit/test_meter_audit.py, tests/test_walkthrough.py.
- tests/test_events.py keeps its six events tests and loses only its loop and meter import and its four loop/meter tests (test_loop_events_path_writes_start_on_claim, test_loop_events_path_writes_idle_when_idle, test_loop_events_path_none_writes_nothing, test_meter_idle_minutes_reads_file_written_by_events).
- tests/test_fleet_html_edge.py loses only its two meter-monkeypatch tests (test_meter_failure_is_tolerated, test_meter_bad_return_is_tolerated); tests/test_fleet_markdown_edge.py loses only the meter part of test_injected_failures_do_not_crash.
- tests/test_git5_fleet_data_idle_fast_path_1215.py keeps its _idle_minutes_fast pins with the meter comparisons replaced by the same inline values; tests/test_git22_cli_numeric_argv_cycle518_1215.py loses only its seven meter/wake test functions and keeps its six status and unknown-command tests.
- examples/walkthrough.py stays an orphan demo no test runs, because examples/ is not a path the feeder admits in FILES; its `loop` import becomes a dangling name only if the module is gone, which is the same status the row already accepts for examples/.
- tests/retired_modules.txt gains two lines `superleader/loop.py` and `superleader/meter.py`.
- `python3 -m pytest -q tests/` passes whole.

## FILES
- superleader/loop.py (deleted)
- superleader/meter.py (deleted)
- superleader/cli.py (edited)
- superleader/fleet_data.py (edited)
- superleader/fleet_html.py (edited)
- superleader/fleet_markdown.py (edited)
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
- tests/test_fleet_html_edge.py (edited)
- tests/test_fleet_markdown_edge.py (edited)
- tests/test_git5_fleet_data_idle_fast_path_1215.py (edited)
- tests/test_git22_cli_numeric_argv_cycle518_1215.py (edited)
- tests/test_docs_landing_events.py (edited)
- tests/retired_modules.txt (edited)

## CHECK
python3 -m pytest -q tests/
