# A-fleet-aging-retire.md: retire the unused row-aging slice of the fleet report

## INTENT
superleader/fleet_aging.py ages every open row (open, claimed, in progress, blocked, under review) from the newest note time or the row's own timestamps, exposing ages() oldest-first and overdue() past a threshold (public API), because status.py only ages READY waits and stale claims. Nothing needs it live and it closes none of the measured gaps (seat-time commit yield, refused-door waste, first-write latency): its only importer in superleader/ is fleet_enrich.py (a guarded import, lines 17 and 19), and fleet_enrich is itself imported by no module, so fleet_aging serves only a module that is unused. The live harness does not age rows: burst/supervisor.py works one row per turn and study/worker.py runs study shards, and neither reads row ages. Retired together with its only importer per the retire-leaves-first rule.

## OPEN ROWS
- A-fleet-enrich-retire (this round): fleet_enrich.py is fleet_aging's only importer (a guarded import) and is deleted by that row, so after it lands no superleader/ file imports fleet_aging. This row retires fleet_aging together with that importer.
- A-fleet-files-retire is an open row (built on branch t_261219075701203825) but names fleet_files.py, not fleet_aging.py; no FILES overlap.

## DONE WHEN
- superleader/fleet_aging.py, tests/test_fleet_aging.py and tests/test_fleet_aging_edge.py are deleted.
- No import of fleet_aging remains: `git grep -nE "(from|import).*fleet_aging" -- superleader` prints nothing once A-fleet-enrich-retire has landed, because its only superleader/ matches (fleet_enrich.py:17,19,49) are all inside fleet_enrich.py, which that row deletes. The sole remaining tests/ match is prose at tests/test_git42_change_point_standdown_study_1215.py:104, a study note that names fleet_aging as a future integration point and does not import it; that file is not in this row's FILES.
- The full suite stays green: `python -m pytest -q tests/` passes; no other test imports fleet_aging (its only importers were its own two test files and the guarded fleet_enrich import).

## FILES
- superleader/fleet_aging.py (deleted)
- tests/test_fleet_aging.py (deleted)
- tests/test_fleet_aging_edge.py (deleted)

## CHECK
python -m pytest -q tests/
