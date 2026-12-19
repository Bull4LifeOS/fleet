# A-fleet-html-retire.md: retire the unused HTML fleet renderer nothing calls

## INTENT
superleader/fleet_html.render turns a normalized fleet report into one self-contained HTML file with the four report sections (who works on what, what waits on the lead, idle minutes, rows landed per hour). Nothing needs it live: it has no importer under superleader/, burst/, study/, .github/, examples/ or tools/ (only its own tests), superleader/cli.py's dispatch never names it, and the live harness does not render an HTML fleet report (burst/supervisor.py, study/worker.py). It closes none of the measured gaps (seat-time commit yield, refused-door waste, first-write latency) and serves no live module, so it is retired, not wired.

## OPEN ROWS
none: no open row or filed row file names superleader/fleet_html.py; round-87 areas A covered finding_ledger, fleet_aging and fleet_orphans only, and left fleet_html untouched.

## DONE WHEN
- superleader/fleet_html.py, tests/test_fleet_html.py and tests/test_fleet_html_edge.py are deleted.
- No import of fleet_html remains: `git grep -nE "(from|import).*fleet_html" -- superleader tests` prints nothing.
- The full suite stays green: `python -m pytest -q tests/` passes.

## FILES
- superleader/fleet_html.py (deleted)
- tests/test_fleet_html.py (deleted)
- tests/test_fleet_html_edge.py (deleted)

## CHECK
python -m pytest -q tests/
