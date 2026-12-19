# A-fleet-diff-retire.md: retire the unused report-diff slice of the fleet report

## INTENT
superleader/fleet_diff.py compares two fleet_data.collect() report dicts and returns just the differences (rows appeared or vanished, lead waits opened or cleared, rows newly landed, idle-minute movement) plus a markdown rendering, as pure functions over plain dicts. Nothing needs it live and it closes none of the measured gaps (seat-time commit yield, refused-door waste, first-write latency): no module under superleader/, burst/, study/, .github/, examples/ or tools/ imports it (git grep on main shows fleet_diff imported by nobody), superleader/cli.py's dispatch never names it, and the live harness does not diff two fleet reports at a wake. It is a leaf that serves only itself.

## OPEN ROWS
none in git: no committed brief for this module (git log --all --diff-filter=A over docs/next_rows shows no A-fleet-diff-retire brief ever added), so it is treated as unclaimed. The round-72 A-fleet-files-retire brief referenced "open round-70 retire rows" A-fleet-diff-retire/A-fleet-enrich-retire, but no such brief exists in git history; if one is open on the board it supersedes this row and this row should be dropped. A-fleet-files-retire is open but names fleet_files.py, not fleet_diff.py; no FILES overlap.

## DONE WHEN
- superleader/fleet_diff.py, tests/test_fleet_diff.py and tests/test_fleet_diff_edge.py are deleted.
- No import of fleet_diff remains: `git grep -nE "(from|import).*fleet_diff" -- superleader tests` prints nothing (fleet_diff has no importer).
- The full suite stays green: `python -m pytest -q tests/` passes; the only importers of fleet_diff were its own two test files.

## FILES
- superleader/fleet_diff.py (deleted)
- tests/test_fleet_diff.py (deleted)
- tests/test_fleet_diff_edge.py (deleted)

## CHECK
python -m pytest -q tests/
