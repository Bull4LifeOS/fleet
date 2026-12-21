# A-line-exhausted: no A module is left to plan this round

## INTENT
Plan line A for round 146 and record that it has no row left: nine of its eleven modules are already off main (each retired by a landed SL-A row) and the two that remain, fleet_html.py and fleet_markdown.py, are held by open SL-A retire rows, so no WIRE or RETIRE brief can be written now; this file reports each disposition instead of filing a duplicate row.

| module | on main now | disposition |
| --- | --- | --- |
| finding_ledger.py | no | no row: retired on main by 8fa130e2 (SL-A A-finding-ledger-retire); recorded in tests/retired_modules.txt:45 |
| fleet_aging.py | no | no row: retired on main by 3efae5b6 (SL-A A-fleet-aging-retire); recorded in tests/retired_modules.txt:57 |
| fleet_command.py | no | no row: retired on main by 7bed2d4b (SL-A A-fleet_command-retire); recorded in tests/retired_modules.txt:48 |
| fleet_data.py | no | no row: retired on main by f44c3e89 (SL-A A-fleet_data-retire); recorded in tests/retired_modules.txt:43 |
| fleet_diff.py | no | no row: retired on main by 380fcc1e (SL-A A-fleet-diff-retire); recorded in tests/retired_modules.txt:46 |
| fleet_enrich.py | no | no row: retired on main by be28296e (SL-A A-fleet-enrich-retire); recorded in tests/retired_modules.txt:54 |
| fleet_files.py | no | no row: retired on main by ab1f1d16 (SL-A A-fleet_files-retire); recorded in tests/retired_modules.txt:5 |
| fleet_orphans.py | no | no row: retired on main by 123b5058 (SL-A A-fleet-orphans-retire); recorded in tests/retired_modules.txt:51 |
| fleet_rate.py | no | no row: retired on main by 082b6c8b (A-fleet-rate-retire); recorded in tests/retired_modules.txt:42 |
| fleet_html.py | yes | no row: only docs/howto/fleet.md, examples/howto_fleet.py and tests pin it; held by open row t_261220200608baff10 (SL-A A-fleet_html-retire) |
| fleet_markdown.py | yes | no row: only docs/howto/fleet.md, examples/howto_fleet.py and tests pin it; held by open row t_26122020061672ac22 (SL-A A-fleet_markdown-retire) |

Evidence at HEAD 3ced77e7: `git ls-files superleader/` holds only superleader/fleet_html.py and superleader/fleet_markdown.py of these eleven paths; a bare-word `git grep -n -w` over burst study .github superleader evals examples tests docs/howto finds no import of the retired ones in the live harness, and superleader/cli.py dispatches none of their names. The two live A modules, fleet_html.py and fleet_markdown.py, are read only by docs/howto/fleet.md and examples/howto_fleet.py and are pinned by open SL-A retire rows.

## OPEN ROWS
- none: no open row touches docs/next_rows/A-line-exhausted.md.
- held, so never planned here: t_261220200608baff10 (SL-A A-fleet_html-retire) changes superleader/fleet_html.py; t_26122020061672ac22 (SL-A A-fleet_markdown-retire) changes superleader/fleet_markdown.py; t_2612202005134ca018 (SL-A A-fleet_data-retire) already landed and removed fleet_data.py.

## DONE WHEN
- `python -c "import superleader.brief_lint as b; print(b.lint(open('docs/next_rows/A-line-exhausted.md', encoding='utf-8').read(), repo_root='.'))"` prints an empty list.
- Every A module in the table above has one disposition that matches the commit message: WIRE, RETIRE, or no row with its reason.

## FILES
- docs/next_rows/A-line-exhausted.md

## CHECK
python -c "import glob, superleader.brief_lint as b; [print(f, b.lint(open(f, encoding='utf-8').read(), repo_root='.')) for f in sorted(glob.glob('docs/next_rows/*.md'))]"
python -m pytest -q tests/test_docs.py
