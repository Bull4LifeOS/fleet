# A-fleet-data-retire.md: retire the unused fleet-report collector nothing calls

## INTENT
superleader/fleet_data.collect normalizes board rows and event-log events into one fleet report (assignments, lead waits, idle minutes, landed per hour, counts, stale claims). Nothing needs it live: it has no importer under superleader/, burst/, study/, .github/, examples/ or tools/ (only its own tests), superleader/cli.py's dispatch never names it, and the live harness does not build a fleet report (burst/supervisor.py, study/worker.py). It closes none of the measured gaps (seat-time commit yield, refused-door waste, first-write latency) and serves no live module, so it is retired, not wired. docs/howto/landing-events.md still names it as a fleet log reader, but that page also names live readers (meter, events, landing_events), so only its fleet_data reader mention is stale and waits for a doc row.

## OPEN ROWS
none: no open row or filed row file names superleader/fleet_data.py; round-87 areas A covered finding_ledger, fleet_aging and fleet_orphans only, and left fleet_data untouched.

## DONE WHEN
- superleader/fleet_data.py, tests/test_fleet_data.py and tests/test_fleet_data_edge.py are deleted.
- No import of fleet_data remains: `git grep -nE "(from|import).*fleet_data" -- superleader tests` prints nothing.
- The full suite stays green: `python -m pytest -q tests/` passes.

## FILES
- superleader/fleet_data.py (deleted)
- tests/test_fleet_data.py (deleted)
- tests/test_fleet_data_edge.py (deleted)

## CHECK
python -m pytest -q tests/
