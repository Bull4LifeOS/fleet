# G-status-retire.md: retire the one-screen status report nothing runs

## INTENT
superleader/status.py turns a list of board rows into a compact fleet report (counts by status, stale READY rows, stuck claims, unassigned agents) and renders it as text, accepting many timestamp keys. Nothing needs it live: it has no importer in burst/, study/ or .github/, and its only importers are superleader/fleet_data.py, fleet_aging.py, zombie.py, fleet_waiting.py and cli.py, none of which is run by the live harness. The live harness performs no status report (burst/supervisor.py works one row per turn and study/worker.py runs shards), and the measured gaps (47 % of seat-hours left a commit, 41 % went to doors that ended with no change, a good turn's first write at a median 1560 s) are not a missing status report, so this dead module and its importers' status slices are retired.

## OPEN ROWS
none among filed rows for the files this row names. A-fleet-aging and A-fleet-data are planned in the A line and B-fleet-waiting-retire in the B line, and may also touch superleader/fleet_aging.py, superleader/fleet_data.py and superleader/fleet_waiting.py; if those rows land first the status import is already gone and this row's edits become no-ops.

## DONE WHEN
- superleader/status.py, tests/test_status.py and tests/test_status_edge.py are deleted.
- superleader/fleet_data.py, superleader/fleet_aging.py, superleader/zombie.py and superleader/fleet_waiting.py no longer import status, keeping their present behaviour, with their tests still passing.
- superleader/cli.py no longer offers the `status` command (or reimplements it without this module), and tests/test_cli_status_board.py is deleted or edited to match.
- docs/howto/fleet.md no longer references superleader/status.py.
- No import of status remains under superleader/: `git grep -n "from superleader import status\|from . import.*status\|import status as" -- superleader` prints nothing.
- `python -m pytest -q tests/` passes whole.

## FILES
- superleader/status.py (deleted)
- tests/test_status.py (deleted)
- tests/test_status_edge.py (deleted)
- superleader/fleet_data.py (edited)
- superleader/fleet_aging.py (edited)
- superleader/zombie.py (edited)
- superleader/fleet_waiting.py (edited)
- superleader/cli.py (edited)
- tests/test_cli_status_board.py (deleted)
- docs/howto/fleet.md (edited)

## CHECK
python -m pytest -q tests/