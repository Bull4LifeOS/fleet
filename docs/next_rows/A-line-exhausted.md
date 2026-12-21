# A-line-exhausted: no A module is left to plan this round

## INTENT
Plan line A for round 141 and record that it has no row left: eight of its eleven modules are no longer on main (their retire rows landed) and the three that remain are held by open SL-A retire rows, so every WIRE or RETIRE brief written now would be dropped by the feeder and this file reports each disposition instead of filing a duplicate row.

| module | on main now | disposition |
| --- | --- | --- |
| finding_ledger.py | no | no row: retired earlier (tests/retired_modules.txt:41) |
| fleet_command.py | no | no row: retired earlier (tests/retired_modules.txt:43) |
| fleet_diff.py | no | no row: retired earlier (tests/retired_modules.txt:42) |
| fleet_files.py | no | no row: retired earlier (tests/retired_modules.txt:4) |
| fleet_aging.py | no | no row: not on main |
| fleet_enrich.py | no | no row: not on main |
| fleet_orphans.py | no | no row: retired earlier (tests/retired_modules.txt:46) |
| fleet_rate.py | no | no row: not on main |
| fleet_data.py | yes | no row: held by open row t_2612202005134ca018 |
| fleet_html.py | yes | no row: held by open row t_261220200608baff10 |
| fleet_markdown.py | yes | no row: held by open row t_26122020061672ac22 |

The next A work is not a new brief: when the three held retire rows land, the remaining stale references are docs pages that still name retired modules (docs/howto/fleet.md names fleet_command and fleet_files, docs/howto/fleet-enrich.md names fleet_enrich, fleet_rate, fleet_aging and fleet_orphans), and one follow-up docs row can clean them.

## OPEN ROWS
- none: no open row touches docs/next_rows/A-line-exhausted.md.
- held, so never planned here: t_2612202005134ca018 (fleet_data), t_261220200608baff10 (fleet_html), t_26122020061672ac22 (fleet_markdown).

## DONE WHEN
- `python -c "import superleader.brief_lint as b; print(b.lint(open('docs/next_rows/A-line-exhausted.md', encoding='utf-8').read(), repo_root='.'))"` prints an empty list.
- Every A module in the table above has one disposition that matches the commit message: WIRE, RETIRE, or no row with its reason.

## FILES
- docs/next_rows/A-line-exhausted.md

## CHECK
python -m pytest -q tests/test_docs.py
