# A-line-exhausted-r165: no line-A module is left to plan this round

## INTENT
Plan line A for SL-PLAN round 165 (kit row t_261221093836badf75, brief r7): find each of the eleven line-A modules - finding_ledger, fleet_aging, fleet_command, fleet_data, fleet_diff, fleet_enrich, fleet_files, fleet_markdown, fleet_orphans, fleet_rate and fleet_html - on main, decide WIRE or RETIRE for each, and file one brief per decision. The ten plannable modules are absent from main and already retired by earlier SL-A rows (tests/retired_modules.txt), so a module no longer on main is skipped and no row is filed for them. superleader/fleet_html.py is held now by open row t_261220200608baff10 (SL-A A-fleet_html-retire), so this round may not name it. Result: no WIRE or RETIRE brief is left to file for line A; this file records the disposition instead of filing duplicate rows the feeder would drop.

## OPEN ROWS
none: no open row touches docs/next_rows/A-line-exhausted-r165.md; line-A modules are all retired or held (fleet_html held by open row t_261220200608baff10), so none of the line's eleven modules is plannable this round and no WIRE or RETIRE row is filed for any of them.

## DONE WHEN
- `git cat-file -e HEAD:superleader/finding_ledger.py` (and the same for fleet_aging, fleet_command, fleet_data, fleet_diff, fleet_enrich, fleet_files, fleet_markdown, fleet_orphans, fleet_rate) fails, so each of the ten plannable line-A modules is absent from main, and `tests/retired_modules.txt` lists superleader/<name>.py for each of them.
- `git ls-tree HEAD superleader/` lists superleader/fleet_html.py as the only one of the eleven line-A modules still present on main.
- `python -c "import glob, superleader.brief_lint as b; [print(f, b.lint(open(f, encoding='utf-8').read(), repo_root='.')) for f in sorted(glob.glob('docs/next_rows/*.md'))]"` prints an empty problem list for every file under docs/next_rows/, including the new brief.
- The full suite stays green: `python3 -m pytest -q`.

## FILES
- docs/next_rows/A-line-exhausted-r165.md

## CHECK
python -c "import glob, superleader.brief_lint as b; [print(f, b.lint(open(f, encoding='utf-8').read(), repo_root='.')) for f in sorted(glob.glob('docs/next_rows/*.md'))]"
python3 -m pytest -q
