# B-fleet-waiting-retire.md: retire the lead-wait slice nothing calls

## INTENT
superleader/fleet_waiting.py finds rows whose newest note is a READY line older than the wait threshold and pulls branch and sha from it, joining superleader.status note extraction with ready_note.parse. Nothing needs it live: its only importer is superleader/fleet_enrich.py (a guarded import at fleet_enrich.py:17-19 and :49), and fleet_enrich itself has no caller in burst/, study/ or .github/. The live harness does not age or list lead waits: burst/supervisor.py works one row per turn and study/worker.py runs study shards, and the measured gaps (47 % of seat-hours left a commit, 41 % went to doors that ended with no change, a good turn's first write at a median 1560 s) are not a missing lead-wait list. Retire it together with its only importer's import.

## OPEN ROWS
- A-fleet-enrich-retire (round 77) names superleader/fleet_enrich.py; that row deletes the importer this row's import removal targets, so the two are disjoint (this row edits fleet_enrich.py, that row deletes it). If A-fleet-enrich-retire lands first, the import is already gone and this row's fleet_enrich.py edit becomes a no-op.

## DONE WHEN
- superleader/fleet_waiting.py, tests/test_fleet_waiting.py and tests/test_fleet_waiting_edge.py are deleted.
- superleader/fleet_enrich.py no longer imports fleet_waiting: its guarded import block resolves to None and the lead_wait_details slice stays empty, with tests/test_fleet_enrich.py still passing.
- docs/howto/fleet-enrich.md no longer mentions fleet_waiting (the "Waiting on the lead" row of its slice table and the fleet_waiting.waiting paragraph are removed).
- `python -m pytest -q tests/` passes whole.

## FILES
- superleader/fleet_waiting.py (deleted)
- tests/test_fleet_waiting.py (deleted)
- tests/test_fleet_waiting_edge.py (deleted)
- superleader/fleet_enrich.py (edited)
- docs/howto/fleet-enrich.md (edited)

## CHECK
python -m pytest -q tests/