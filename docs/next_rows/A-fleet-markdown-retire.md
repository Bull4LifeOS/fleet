# A-fleet-markdown-retire.md: retire the unused markdown fleet renderer nothing calls

## INTENT
superleader/fleet_markdown.render turns a normalized fleet report into markdown with the four report sections (who works on what, what waits on the lead, idle minutes, rows landed per hour). Nothing needs it live: it has no importer under superleader/, burst/, study/, .github/, examples/ or tools/ (only its own tests), superleader/cli.py's dispatch never names it, and the live harness does not render a markdown fleet report (burst/supervisor.py, study/worker.py). It closes none of the measured gaps (seat-time commit yield, refused-door waste, first-write latency) and serves no live module, so it is retired, not wired.

## OPEN ROWS
none: no open row or filed row file names superleader/fleet_markdown.py; round-87 areas A covered finding_ledger, fleet_aging and fleet_orphans only, and left fleet_markdown untouched.

## DONE WHEN
- superleader/fleet_markdown.py, tests/test_fleet_markdown.py and tests/test_fleet_markdown_edge.py are deleted.
- No import of fleet_markdown remains: `git grep -nE "(from|import).*fleet_markdown" -- superleader tests` prints nothing.
- The full suite stays green: `python -m pytest -q tests/` passes.

## FILES
- superleader/fleet_markdown.py (deleted)
- tests/test_fleet_markdown.py (deleted)
- tests/test_fleet_markdown_edge.py (deleted)

## CHECK
python -m pytest -q tests/
