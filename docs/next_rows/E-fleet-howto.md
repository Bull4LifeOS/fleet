# How to see the fleet, as a docs page

## INTENT
Write `docs/howto/fleet.md` showing a new user how to produce the fleet report from a rows file or a board plus an event log, because `examples/howto_fleet.py` demonstrates in-memory sample data but no page explains `fleet_command`, `fleet_files` or what each report section means, so the fleet view is undiscoverable from the docs. The page follows the shape of docs/howto/landing.md: what the four sections answer (who works on what, what waits on the lead, idle minutes, rows landed per hour), how to run `python3 -m superleader.fleet_command --rows rows.json --events events.jsonl --out DIR` (or `--board` with `--config`), what `fleet.md` and `fleet.html` contain, and the honest limits of the numbers (idle minutes measured idle-event to next start, landed counts from `row_done` events). It names only modules that exist in superleader/ at build time and states plainly that the HTML is one self-contained file with inline CSS and no external scripts.

## OPEN ROWS
Sibling brief E-fleet-enrich.md may add `superleader/fleet_enrich.py` in the same round; name it in the page only if the file exists when this row is built, as docs/howto/landing.md does for its module list. Builds on `superleader/fleet_command.py`, `fleet_files.py`, `fleet_data.py`, `fleet_markdown.py`, `fleet_html.py`, `meter.py` and `events.py`; examples/howto_fleet.py already runs offline with fixed times.

## DONE WHEN
- docs/howto/fleet.md exists, runs 400 to 1200 words, and every `superleader/<name>.py` it names exists on disk.
- The page contains the fleet_command invocation with `--rows`, `--events` and `--out`, names both output files, and describes all four report sections.
- tests/test_docs_fleet.py (new, in the style of tests/test_docs_landing.py) passes and `python3 -m pytest -q` passes in full.

## FILES
- docs/howto/fleet.md (new)
- tests/test_docs_fleet.py (new)

## CHECK
`python3 -m pytest -q tests/test_docs_fleet.py` then `python3 -m pytest -q`
