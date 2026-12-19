# A-fleet-rate-retire.md: retire the unused landed-rate slice of the fleet report

## INTENT
superleader/fleet_rate.py computes the true rows-landed-per-hour over a chosen window from row_done events, overall and per agent (public landed_per_hour and per_agent), because the fleet report's raw count cannot tell an hour from a week. Nothing needs it live and it closes none of the measured gaps (seat-time commit yield, refused-door waste, first-write latency): its only importer in superleader/ is fleet_enrich.py (a guarded import), and fleet_enrich is itself imported by no module, so fleet_rate serves only a module that is unused. The live harness does not compute a board landed-rate: burst/supervisor.py publishes through the hub API and the engine's runner_goodput meter already measures seat-hours and commits outside this repo, so this slice duplicates a measure that is taken elsewhere and closes no gap.

## OPEN ROWS
- A-fleet-enrich-retire (this round): fleet_enrich.py is fleet_rate's only importer (a guarded import) and is deleted by that row, so after it lands no superleader/ file imports fleet_rate. This row retires fleet_rate together with that importer.
- A-fleet-files-retire is an open row (built on branch t_261219075701203825) but names fleet_files.py, not fleet_rate.py; no FILES overlap. The only other mention of fleet_rate under superleader/ is prose in landing_events.py's docstring, not an import.

## DONE WHEN
- superleader/fleet_rate.py, tests/test_fleet_rate.py, tests/test_fleet_rate_edge.py and tests/audit/test_fleet_rate_audit.py are deleted.
- No import of fleet_rate remains: `git grep -nE "(from|import).*fleet_rate" -- superleader tests` prints nothing (the only importer, fleet_enrich.py, is deleted by A-fleet-enrich-retire; landing_events.py mentions it only in prose).
- The full suite stays green: `python -m pytest -q tests/` passes; no other test imports fleet_rate (its only importers were its own three test files and the guarded fleet_enrich import).

## FILES
- superleader/fleet_rate.py (deleted)
- tests/test_fleet_rate.py (deleted)
- tests/test_fleet_rate_edge.py (deleted)
- tests/audit/test_fleet_rate_audit.py (deleted)

## CHECK
python -m pytest -q tests/
