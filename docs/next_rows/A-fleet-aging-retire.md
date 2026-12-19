# A-fleet-aging-retire.md: retire the unused row-aging slice of the fleet report

## INTENT
superleader/fleet_aging.py ages every open row from its newest (or first) note, reporting overdue rows against a threshold (public ages and overdue). Nothing needs it live: it has no importer under superleader/, burst/, study/, .github/, examples/ or tools/ (only its own tests), superleader/cli.py's dispatch never names it, and the live harness does not age rows for a report (burst/supervisor.py, study/worker.py). It closes none of the measured gaps (seat-time commit yield, refused-door waste, first-write latency) and serves no live module, so it is retired, not wired.

## OPEN ROWS
- Round-77 areas-A planner filed A-fleet-aging-retire.md (feed 18ddd5a9); no builder commit has landed it (superleader/fleet_aging.py still exists), so this row supersedes it by re-filing; the feeder drops the duplicate gracefully.
- A-fleet-enrich-retire (open) imported fleet_aging as a guarded slice; fleet_enrich is itself unused, so retiring fleet_aging removes the last consumer's input and leaves fleet_enrich's own retire row unaffected.

## DONE WHEN
- superleader/fleet_aging.py, tests/test_fleet_aging.py and tests/test_fleet_aging_edge.py are deleted.
- No import of fleet_aging remains: `git grep -nE "(from|import).*fleet_aging" -- superleader tests` prints nothing.
- The full suite stays green: `python -m pytest -q tests/` passes.

## FILES
- superleader/fleet_aging.py (deleted)
- tests/test_fleet_aging.py (deleted)
- tests/test_fleet_aging_edge.py (deleted)

## CHECK
python -m pytest -q tests/