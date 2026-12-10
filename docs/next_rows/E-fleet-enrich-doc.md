## INTENT
Document the enriched fleet slices so a lead can read rate, waits, overdue and orphans from one report.

## OPEN ROWS
fleet_enrich joins fleet_rate, fleet_waiting, fleet_aging and fleet_orphans onto the collected report.

## DONE WHEN
- docs/howto/fleet-enrich.md (new) names each slice and the function that produces it.
- docs/howto/fleet-enrich.md (new) shows one example call and all six section headings.
- `python3 -m pytest -q` passes (the new doc adds no code).

## FILES
- docs/howto/fleet-enrich.md (new)

## CHECK
python3 -m pytest -q
