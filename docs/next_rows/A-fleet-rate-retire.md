# A-fleet-rate-retire.md: retire the unused windowed landed-rate slice nothing calls

## INTENT
superleader.fleet_rate computes true rows-landed-per-hour over a time window (landed_per_hour overall, per_agent per agent) from row_done events. Nothing needs it live: it has no importer under superleader/, burst/, study/, .github/, examples/ or tools/ (only its own tests), superleader/cli.py's dispatch never names it, and the live harness does not compute a windowed landed rate (burst/supervisor.py, study/worker.py). It closes none of the measured gaps (seat-time commit yield, refused-door waste, first-write latency) and serves no live module, so it is retired, not wired. docs/howto/landing-events.md still names it as a fleet log reader, but that page also names live readers (meter, events, landing_events), so only its fleet_rate reader mention is stale and waits for a doc row.

## OPEN ROWS
none: no open row or filed row file names superleader/fleet_rate.py; round-87 areas A covered finding_ledger, fleet_aging and fleet_orphans only, and left fleet_rate untouched.

## DONE WHEN
- superleader/fleet_rate.py, tests/test_fleet_rate.py and tests/test_fleet_rate_edge.py are deleted.
- No import of fleet_rate remains: `git grep -nE "(from|import).*fleet_rate" -- superleader tests` prints nothing.
- The full suite stays green: `python -m pytest -q tests/` passes.

## FILES
- superleader/fleet_rate.py (deleted)
- tests/test_fleet_rate.py (deleted)
- tests/test_fleet_rate_edge.py (deleted)

## CHECK
python -m pytest -q tests/
