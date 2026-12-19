# A-fleet-orphans-retire.md: retire the unused orphan-row slice of the fleet report

## INTENT
superleader/fleet_orphans.py finds board rows no live agent can own: rows still claimed or in progress by an agent absent from the roster, and open rows with no owner, returning the problem rows with a reason (public orphans). Nothing needs it live and it closes none of the measured gaps (seat-time commit yield, refused-door waste, first-write latency): its only importer in superleader/ is fleet_enrich.py (a guarded import), and fleet_enrich is itself imported by no module, so fleet_orphans serves only a module that is unused. The live harness does not compare owners against a roster: burst/supervisor.py works one row per turn and study/worker.py runs study shards, and neither lists unownable rows. Retired together with its only importer per the retire-leaves-first rule.

## OPEN ROWS
- A-fleet-enrich-retire (this round): fleet_enrich.py is fleet_orphans' only importer (a guarded import) and is deleted by that row, so after it lands no superleader/ file imports fleet_orphans. This row retires fleet_orphans together with that importer.
- A-fleet-files-retire is an open row (built on branch t_261219075701203825) but names fleet_files.py, not fleet_orphans.py; no FILES overlap.

## DONE WHEN
- superleader/fleet_orphans.py, tests/test_fleet_orphans.py and tests/test_fleet_orphans_edge.py are deleted.
- No import of fleet_orphans remains: `git grep -nE "(from|import).*fleet_orphans" -- superleader tests` prints nothing (the only importer, fleet_enrich.py, is deleted by A-fleet-enrich-retire).
- The full suite stays green: `python -m pytest -q tests/` passes; no other test imports fleet_orphans (its only importers were its own two test files and the guarded fleet_enrich import).

## FILES
- superleader/fleet_orphans.py (deleted)
- tests/test_fleet_orphans.py (deleted)
- tests/test_fleet_orphans_edge.py (deleted)

## CHECK
python -m pytest -q tests/
