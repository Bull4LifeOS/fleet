# A-line-exhausted-r159: no line-A module is left to plan this round

## INTENT
Plan line A (superleader/) for SL-PLAN round 159 (kit row t_261221070535671a91) and record that no WIRE or RETIRE brief is left to file. The plannable line-A modules - finding_ledger, fleet_aging, fleet_command, fleet_data, fleet_diff, fleet_enrich, fleet_files, fleet_markdown, fleet_orphans, fleet_rate - are all absent from main and recorded in tests/retired_modules.txt, retired by earlier SL-A rows; a module no longer on main is skipped. The one surviving module, superleader/fleet_html.py, is held now by open row t_261220200608baff10 (SL-A A-fleet_html-retire) and may not be named. Filing a brief for any line-A module would plan a dead or held path, which the feeder drops, so this file records the dispositions instead of filing duplicate rows.

## OPEN ROWS
none: no open row touches docs/next_rows/A-line-exhausted-r159.md; line-A modules are all retired or held (fleet_html held by open row t_261220200608baff10; stale fleet_data reference in examples/howto_fleet.py held by open row t_2612201214274f846d), so none of the line's eleven modules is plannable this round.

## DONE WHEN
- `git cat-file -e main:superleader/<name>.py` fails for each of the ten plannable line-A modules, and each path is listed in tests/retired_modules.txt.
- `git ls-tree HEAD superleader/` lists only superleader/fleet_html.py among the eleven line-A modules.
- `python -c "import superleader.brief_lint as b; print(b.lint(open('docs/next_rows/A-line-exhausted-r159.md', encoding='utf-8').read(), repo_root='.'))"` prints an empty list.
- The full suite stays green: `python3 -m pytest -q`.

## FILES
- docs/next_rows/A-line-exhausted-r159.md

## CHECK
python -c "import glob, superleader.brief_lint as b; [print(f, b.lint(open(f, encoding='utf-8').read(), repo_root='.')) for f in sorted(glob.glob('docs/next_rows/*.md'))]"
python3 -m pytest -q
