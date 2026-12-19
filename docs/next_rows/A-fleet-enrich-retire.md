# A-fleet-enrich-retire.md: retire the unused slice-joining step of the fleet report

## INTENT
superleader/fleet_enrich.py joins four slices (fleet_rate's windowed landed-per-hour, fleet_waiting's waits, fleet_aging's overdue rows, fleet_orphans' unownable rows) onto a fleet_data.collect() report in one pure function and renders them as markdown. Nothing needs it live and it closes none of the measured gaps (seat-time commit yield, refused-door waste, first-write latency): no module under superleader/, burst/, study/, .github/, examples/ or tools/ imports fleet_enrich (git grep on main shows it imported by nobody), superleader/cli.py's dispatch never names it, and no report path in the live harness calls it. Its own guarded imports of the sibling slices are deleted with it. It is a leaf that serves only itself.

## OPEN ROWS
- Sibling retire rows this round (A-fleet-aging-retire, A-fleet-orphans-retire, A-fleet-rate-retire) delete the modules fleet_enrich imports; fleet_enrich is their only consumer, so those rows retire together with this one and no FILES overlap (each row names only its own module and tests).
- none in git for fleet_enrich itself: no committed brief (git log --all over docs/next_rows shows none). The round-72 A-fleet-files-retire brief referenced "open round-70 retire rows" A-fleet-diff/A-fleet-enrich-retire, but no such brief exists in git; if one is open on the board it supersedes this row and this row should be dropped.

## DONE WHEN
- superleader/fleet_enrich.py, tests/test_fleet_enrich.py, tests/test_git10_fleet_enrich_missing_zero_1215.py and tests/test_git17_fleet_enrich_missing_rate_1215.py are deleted.
- No import of fleet_enrich remains: `git grep -nE "(from|import).*fleet_enrich" -- superleader tests` prints nothing (fleet_enrich has no importer).
- The full suite stays green: `python -m pytest -q tests/` passes; the only importers of fleet_enrich were its own three test files.

## FILES
- superleader/fleet_enrich.py (deleted)
- tests/test_fleet_enrich.py (deleted)
- tests/test_git10_fleet_enrich_missing_zero_1215.py (deleted)
- tests/test_git17_fleet_enrich_missing_rate_1215.py (deleted)

## CHECK
python -m pytest -q tests/
