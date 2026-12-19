# A-fleet-orphans-retire.md: retire the unused unownable-row detector

## INTENT
superleader/fleet_orphans.py finds board rows that no live agent can own (public orphans and unowned), joining them onto a fleet_data.collect() report. Nothing needs it live: its only importer is its own tests (tests/test_fleet_orphans.py, tests/test_fleet_orphans_edge.py); no module under burst/, study/, .github/, examples/ or tools/ calls it, superleader/cli.py's dispatch never names it, and the live harness does not detect unownable rows for a report. It closes none of the measured gaps (seat-time commit yield, refused-door waste, first-write latency) and serves only itself, so it is retired, not wired.

## OPEN ROWS
- Round-77 areas-A planner filed A-fleet-orphans-retire.md (feed 18ddd5a9); no builder commit has landed it (superleader/fleet_orphans.py still exists), so this row supersedes it by re-filing; the feeder drops the duplicate gracefully.
- A-fleet-enrich-retire (open) imported fleet_orphans as a guarded slice; fleet_enrich is itself unused, so retiring fleet_orphans removes that importer's input and leaves fleet_enrich's own retire row unaffected.

## DONE WHEN
- superleader/fleet_orphans.py, tests/test_fleet_orphans.py and tests/test_fleet_orphans_edge.py are deleted.
- No import of fleet_orphans remains: `git grep -nE "(from|import).*fleet_orphans" -- superleader tests` prints nothing.
- The full suite stays green: `python -m pytest -q tests/` passes; fleet_data.py is left in place because examples/howto_fleet.py still imports it.

## FILES
- superleader/fleet_orphans.py (deleted)
- tests/test_fleet_orphans.py (deleted)
- tests/test_fleet_orphans_edge.py (deleted)

## CHECK
python -m pytest -q tests/