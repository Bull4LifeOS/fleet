# Fleet report data collector

INTENT: Collect board rows and event-log events into one normalized fleet report data structure so markdown and html renderers share one source of truth. It computes assignments, lead waits, idle minutes, busy agents, and rows landed per hour using meter and status, with pure functions and no network.

OPEN ROWS: Builds on superleader/board.py, superleader/events.py, superleader/meter.py and superleader/status.py; no other E brief exists yet. Later E briefs import this module and must tolerate its absence with pytest.importorskip.

DONE WHEN:
- tests/test_fleet_data.py passes with collect handling empty inputs, missing events, and mixed board shapes
- idle minutes and rows landed per hour match meter and a hand count
- report data is JSON serializable and stable for equal inputs

FILES:
- superleader/fleet_data.py (new)
- tests/test_fleet_data.py (new)

CHECK: `python3 -m pytest tests/test_fleet_data.py -q`
