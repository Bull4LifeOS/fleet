# A-line-exhausted-r169: line A planned - all ten modules retired on main, fleet_html held (round 169)

## INTENT
Plan line A for SL-PLAN round 169 (this row, t_2612211106278da8bb), re-measured live on HEAD: of the line's ten plan-able modules - finding_ledger.py, fleet_aging.py, fleet_command.py, fleet_data.py, fleet_diff.py, fleet_enrich.py, fleet_files.py, fleet_markdown.py, fleet_orphans.py, fleet_rate.py - not one is on superleader/ any more. Each was retired by a landed SL-A row and is recorded in tests/retired_modules.txt; per the brief "a module no longer on main is skipped", no WIRE or RETIRE row can be filed for any of them, and superleader/fleet_html.py, the only line-A module left on main, is held by open row t_261220200608baff10 (A-fleet_html-retire) and is never planned. This note is the line's report: one disposition per module (no row: ...) plus the leftover references the bare-word census found, so the engine sees them without a row.

A bare-word census (git grep -n -w <name> -- burst study .github superleader examples docs evals tests) finds no importer of any of the ten in burst/, study/, .github/, evals/ or superleader/: the only executable-looking leftovers are examples/howto_fleet.py:24 (imports fleet_data, fleet_html, fleet_markdown, but nothing runs it - pytest.ini testpaths is tests and no workflow invokes it), the prose pins in docs/howto/fleet.md and docs/howto/fleet-enrich.md (zero test references), and docs/howto/landing-events.md (held by open row t_2612210022322a79a3; tests/test_docs_landing_events.py:65 already whitelists its stale fleet_rate/fleet_data mentions). tests/test_validate_next_rows.py::test_retired_modules_are_really_gone asserts all ten paths are absent from superleader/, and the suite is green with them gone (3538 passed, 486 xfailed on HEAD), so the live harness needs none of them.

## OPEN ROWS
- t_261220200608baff10 (SL-A A-fleet_html-retire) holds superleader/fleet_html.py, the only line-A module still on main; it is not re-planned. t_2612210022322a79a3 (SL-D loop-meter cluster) holds docs/howto/landing-events.md. No open row names any of the ten retired modules, HELD NOW (2026-12-21T11:36:28Z) lists no other line-A path, and docs/next_rows on main holds only README.md, so no filed row names a line-A module either.

## DISPOSITIONS (re-measured live on HEAD)
| module | on main | retired by | disposition |
| --- | --- | --- | --- |
| finding_ledger.py | no | 8fa130e2 (row t_26121915114352aead) | no row: not on main; retired, recorded tests/retired_modules.txt |
| fleet_aging.py | no | 3efae5b6 (row t_2612191145365ccc0b) | no row: not on main; retired, recorded tests/retired_modules.txt |
| fleet_command.py | no | 9b12e1af (row t_26121900474914f277) | no row: not on main; retired, recorded tests/retired_modules.txt |
| fleet_data.py | no | f44c3e89 (row t_2612202005134ca018) | no row: not on main; retired, recorded tests/retired_modules.txt |
| fleet_diff.py | no | 380fcc1e (row t_261219114540c13afc) | no row: not on main; retired, recorded tests/retired_modules.txt |
| fleet_enrich.py | no | be28296e (row t_26121911454843da3b) | no row: not on main; retired, recorded tests/retired_modules.txt |
| fleet_files.py | no | 58d4f34a (row t_261219075701203825) | no row: not on main; retired, recorded tests/retired_modules.txt |
| fleet_markdown.py | no | 4b3305cc (row t_26122020061672ac22) | no row: not on main; retired, recorded tests/retired_modules.txt |
| fleet_orphans.py | no | 123b5058 (row t_261219114551cefb35) | no row: not on main; retired, recorded tests/retired_modules.txt |
| fleet_rate.py | no | 082b6c8b (row t_261219114554e8cee9) | no row: not on main; retired, recorded tests/retired_modules.txt |
| fleet_html.py | yes | - | no row: held by open row t_261220200608baff10, never plan |

## DONE WHEN
- `git ls-tree HEAD -- superleader/` lists none of the ten line-A modules above and does list superleader/fleet_html.py.
- `grep -qxF superleader/fleet_aging.py tests/retired_modules.txt` and the same check for the other nine line-A paths succeed, while `grep -qxF superleader/fleet_html.py tests/retired_modules.txt` fails (fleet_html is held, not retired).
- The lint CHECK below prints an empty problem list for every file under docs/next_rows/, this note included.
- `python3 -m pytest -q` passes: this note adds no code, so the green suite stays green.
- The commit message lists every line-A module with "no row: <one-line reason>" matching this file's DISPOSITIONS table.

## FILES
- docs/next_rows/A-line-exhausted-r169.md

## CHECK
python -c "import glob, superleader.brief_lint as b; [print(f, b.lint(open(f, encoding='utf-8').read(), repo_root='.')) for f in sorted(glob.glob('docs/next_rows/*.md'))]"
python3 -m pytest -q
