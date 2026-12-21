# A-line-exhausted-r154: no A module is left to plan this round

## INTENT
Plan line A for round 154 (kit row t_26122104503298407b) and record that no WIRE or RETIRE brief is left to file: all nine of the line's plannable modules are already off main, each deleted by a landed SL-A retire row (table below) and recorded in tests/retired_modules.txt, so a brief for any of them plans a file that does not exist and is dropped by the feeder. Of the two report modules that survived on main at round 149, superleader/fleet_markdown.py has since been retired on main by its own filed row and superleader/fleet_html.py is held by an open row this round may not name, so every line-A path is gone or held; this file is the round's report, as rounds 149 A and 152 D did before me.

| module | on main now | disposition |
| --- | --- | --- |
| finding_ledger.py | no | no row: off main, retired by 8fa130e2 (row t_26121915114352aead); recorded tests/retired_modules.txt:47 |
| fleet_aging.py | no | no row: off main, retired by 3efae5b6 (row t_2612191145365ccc0b); recorded tests/retired_modules.txt:59 |
| fleet_command.py | no | no row: off main, retired by 9b12e1af (row t_26121900474914f277); recorded tests/retired_modules.txt:50 |
| fleet_data.py | no | no row: off main, retired by f44c3e89 (row t_2612202005134ca018); recorded tests/retired_modules.txt:45; its stale import at examples/howto_fleet.py:24,91 is held by open row t_2612201214274f846d |
| fleet_diff.py | no | no row: off main, retired by 380fcc1e (row t_261219114540c13afc); recorded tests/retired_modules.txt:48 |
| fleet_enrich.py | no | no row: off main, retired by be28296e (row t_26121911454843da3b); recorded tests/retired_modules.txt:56 |
| fleet_files.py | no | no row: off main, retired by 58d4f34a (row t_261219075701203825); recorded tests/retired_modules.txt:5 |
| fleet_orphans.py | no | no row: off main, retired by 123b5058 (row t_261219114551cefb35); recorded tests/retired_modules.txt:53 |
| fleet_rate.py | no | no row: off main, retired by 082b6c8b (row t_261219114554e8cee9); recorded tests/retired_modules.txt:44 |
| fleet_html.py | yes | no row: held now by open row t_261220200608baff10 (SL-A A-fleet_html-retire); never plan a held module |
| fleet_markdown.py | no | no row: retired on main by 4b3305cc (row t_26122020061672ac22, landed 2026-12-21T05:11:16Z, after this brief's HELD NOW snapshot); recorded tests/retired_modules.txt:65 |

Evidence, re-measured 2026-12-21 on this branch's base, HEAD = origin/main = 0255b0e (the round-150 feed commit): `git ls-tree HEAD superleader/` holds 36 files and none of the ten retired paths, and all ten retire commits in the table are ancestors of origin/main (`git merge-base --is-ancestor` holds for each). The brief's bare-word census `git grep -n -w <name> -- burst study .github superleader examples docs evals tests` over all nine names finds no import of any retired module: burst/, study/ and .github/ hold zero hits for every name; superleader/ holds only a docstring word in fleet_html.py:3; superleader/cli.py dispatches none of the names; evals/cases holds zero hits, so no kit-exam case pins a line-A module. Every other hit is bookkeeping (tests/retired_modules.txt), historical-study asserts (tests/test_board_export_fidelity_1210.py:293, tests/test_mirror_sync_cadence.py:462), carrier prose (docs/howto/fleet.md, docs/howto/fleet-enrich.md, docs/research/sl-q14.md, sl-q16.md), or the held-page pin tests/test_docs_landing_events.py:65,114. fleet_html.py stays on main in the 36-file tree; its only imports are its own tests (tests/test_fleet_html.py, tests/test_fleet_html_edge.py) and the held example examples/howto_fleet.py:24,105, and its filed retire row t_261220200608baff10 covers the last live line-A path.

Leftovers no A row can carry this round, for their owners (re-checked at this base): (1) docs/howto/fleet.md and docs/howto/fleet-enrich.md still teach retired fleet_command, fleet_data, fleet_files, fleet_enrich, fleet_rate, fleet_aging and fleet_orphans as live modules, and no test reads either page (the only test hits, tests/test_dispatch_snapshot_timing.py:169 and tests/test_board_export_fidelity_1210.py:95-122, quote the page inside historical study prose); a future docs row should sweep both. (2) tests/test_docs_landing_events.py:53,62,65,114 pins docs/howto/landing-events.md (held by t_2612210022322a79a3) naming fleet_rate and fleet_data under its RETIRED_BUT_STILL_NAMED exemption; the pin goes with that page's holder, outside any A row's FILES.

## OPEN ROWS
- none: no open row touches docs/next_rows/A-line-exhausted-r154.md. HELD NOW (2026-12-21T04:50:26Z) covers line A only through superleader/fleet_html.py (open row t_261220200608baff10) and superleader/fleet_markdown.py (open row t_26122020061672ac22, since landed as 4b3305cc), plus the stale carriers examples/howto_fleet.py (t_2612201214274f846d) and docs/howto/landing-events.md (t_2612210022322a79a3); every other line-A path is off main, so no open row can touch it.

## DONE WHEN
- `python -c "import superleader.brief_lint as b; print(b.lint(open('docs/next_rows/A-line-exhausted-r154.md', encoding='utf-8').read(), repo_root='.'))"` prints an empty list.
- Every line-A module in the table above carries one disposition that matches the commit message: WIRE, RETIRE, or "no row: <one-line reason>", and `git ls-tree HEAD superleader/` lists none of the ten retired paths and exactly one line-A path, superleader/fleet_html.py.
- The full suite at HEAD stays green: `python3 -m pytest -q` passes (this round adds docs prose only).

## FILES
- docs/next_rows/A-line-exhausted-r154.md

## CHECK
python -c "import glob, superleader.brief_lint as b; [print(f, b.lint(open(f, encoding='utf-8').read(), repo_root='.')) for f in sorted(glob.glob('docs/next_rows/*.md'))]"
python3 -m pytest -q tests/test_docs.py
