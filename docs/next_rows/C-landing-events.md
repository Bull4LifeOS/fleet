# Landing outcomes recorded in the event log

## INTENT
Add `superleader/landing_events.py` recording each landing pass outcome into the shared event log so the fleet views see real landed rows, because `loop.py` writes start and idle events while the landing modules never write `row_done` today, leaving `meter`, `fleet_rate` and `fleet_data` reading a log the lander never feeds. `record_results(results, events_path, agent, now=None)` appends one `row_done` event per landed result (row id as `row`) and one `note` event per send_back, conflict, hold or error result carrying `outcome` and `reason` extras, returning counts by kind written. `process_and_record(queue_path, repo, agent, board=None, events_path=None, notes_by_row=None, timeout=None, main_branch=None)` runs one `landing_process.process_queue` pass, records its results and returns `(process_result, counts)`. A missing or None events path writes nothing and returns zero counts; results without a row id are skipped.

## OPEN ROWS
Builds on `superleader/landing_process.py` result dicts (row, status, reason) and `superleader/events.py` (`append`, `read`, KINDS). Fleet readers `superleader/meter.py`, `superleader/fleet_rate.py` and `superleader/fleet_data.py` already consume `row_done`; landed rows leave the queue in one pass, so a landed outcome is recorded once in the normal flow.

## DONE WHEN
- A landed result produces a `row_done` event readable through `events.read` with the given agent and row id; send_back and conflict results produce `note` events carrying their outcome and reason.
- `process_and_record` on an empty queue writes no events and returns zero counts without touching git or the queue file.
- Passing `now` pins event timestamps so tests are deterministic; `python3 -m pytest -q` passes including tests/test_landing_events.py.

## FILES
- superleader/landing_events.py (new)
- tests/test_landing_events.py (new)

## CHECK
`python3 -m pytest -q tests/test_landing_events.py` then `python3 -m pytest -q`
