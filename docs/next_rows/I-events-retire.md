# I-events-retire.md: retire the kit event log no live writer or reader left

## INTENT
Retire superleader/events.py, the append-only JSONL event log for the kit: five kinds (start, end, idle, row_done, note), one line per event, with append and read over one path. Nothing live writes or reads it. The census grep over burst/, study/ and .github/ names no caller, and its five importers are all kit modules the open rows remove: superleader/cli.py:20 (the wake and meter commands D-loop-meter-retire deletes with loop and meter), loop.py:24 and meter.py:15 (that same row), fleet_data.py:21 (A-fleet-data-cluster-retire) and landing_events.py:24 (C-landing-apply-cluster-retire). The live harness keeps its own evidence outside the kit: burst/supervisor.py logs each turn's door and the seconds to its first worktree change for the engine's runner_goodput meter (the DOOR-YIELD note at :162-166), and study/worker.py posts each result straight out. None of the measured gaps (47 % of seat time left a commit, 41 % went to doors that ended with no change, a good turn's first write at a median 1560 s) is a missing event log, so this retires rather than wires.

## OPEN ROWS
- D-loop-meter-retire (fed dc5caee9, open) owns docs/howto/landing-events.md and tests/test_docs_landing_events.py and drops cli.py's events import (:20) with loop and meter; C-landing-apply-cluster-retire (fed fe840986, open) deletes landing_events.py; A-fleet-data-cluster-retire (fed d89a36d1, open) deletes fleet_data.py. This row builds after those three land, by which time no superleader/ file imports events. It names the two landing-events files because the r7 rule puts a docs page and its doc test that pin a dead module inside the retire row, and tests/test_docs_landing_events.py:12 imports this module, so the suite is red without that edit.
- D-ledger-retire (fed dc5caee9, open) edits tests/test_paths.py to drop ledger; that file also imports events at :4 and holds its two tests, so this row's events edit is line-disjoint from it and builds after it lands.
- No open row names superleader/events.py, tests/test_events.py, tests/test_events_edge.py or tests/audit/test_events_audit.py.

## DONE WHEN
- superleader/events.py, tests/test_events.py, tests/test_events_edge.py and tests/audit/test_events_audit.py are deleted.
- No superleader/ file imports events once the three rows above have landed: `git grep -nE "import (superleader[.])?events|import events as" -- superleader` prints nothing.
- docs/howto/landing-events.md loses only its events.py section (the module line at :8 and the append/read lines at :23-24) and keeps every landing_events section; tests/test_docs_landing_events.py drops the events import at :12 and the KINDS-set assertion at :76 and keeps the rest: `python3 -m pytest -q tests/test_docs_landing_events.py` passes.
- tests/test_paths.py drops events from its import line and removes test_events_write_read_str_and_path and test_events_crlf_same_as_lf: `python3 -m pytest -q tests/test_paths.py` passes.
- tests/retired_modules.txt gains one line (superleader/events.py), union-merged.
- `python3 -m pytest -q tests/` passes whole.
- The build commit carries `TEST-CHANGE-OK: retires events` because tests/test_docs_landing_events.py and tests/test_paths.py are edited rather than deleted.

## FILES
- superleader/events.py (deleted)
- tests/test_events.py, tests/test_events_edge.py, tests/audit/test_events_audit.py (deleted)
- docs/howto/landing-events.md, tests/test_docs_landing_events.py, tests/test_paths.py (edited)
- tests/retired_modules.txt (edited)

## CHECK
python3 -m pytest -q tests/
