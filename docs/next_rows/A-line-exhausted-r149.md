# A-line-exhausted-r149: no A module is left to plan this round

## INTENT
Plan line A for round 149 (kit row t_2612210250319a0e79) and record that no
WIRE or RETIRE brief is left to file: all nine of the line's plannable
modules are already off main, each deleted by a landed SL-A retire row and
recorded in tests/retired_modules.txt (table below), and the two fleet-report
modules that survive on main, superleader/fleet_html.py and
superleader/fleet_markdown.py, are each held by an open row this round may
not name (HELD NOW: t_261220200608baff10 and t_26122020061672ac22), so a
brief for any line-A module plans a dead or held path and the feeder drops
it. This file records the dispositions instead of filing duplicate rows, as
the rounds-146..149 C and D reports did before me.

| module | on main now | disposition |
| --- | --- | --- |
| finding_ledger.py | no | no row: off main, retired by 8fa130e2 (row t_26121915114352aead); recorded tests/retired_modules.txt:45 |
| fleet_aging.py | no | no row: off main, retired by 3efae5b6 (row t_2612191145365ccc0b); recorded tests/retired_modules.txt:57 |
| fleet_command.py | no | no row: off main, retired by 9b12e1af (row t_26121900474914f277); recorded tests/retired_modules.txt:48 |
| fleet_data.py | no | no row: off main, retired by f44c3e89 (row t_2612202005134ca018); recorded tests/retired_modules.txt:43; its only surviving reference is the stale import at examples/howto_fleet.py:24, whose feeder contract tests/test_howto_fleet.py the same retire deleted, and the example file is held by open row t_2612201214274f846d |
| fleet_diff.py | no | no row: off main, retired by 380fcc1e (row t_261219114540c13afc); recorded tests/retired_modules.txt:46 |
| fleet_enrich.py | no | no row: off main, retired by be28296e (row t_26121911454843da3b); recorded tests/retired_modules.txt:54 |
| fleet_files.py | no | no row: off main, retired by 58d4f34a (row t_261219075701203825); recorded tests/retired_modules.txt:5 |
| fleet_orphans.py | no | no row: off main, retired by 123b5058 (row t_261219114551cefb35); recorded tests/retired_modules.txt:51 |
| fleet_rate.py | no | no row: off main, retired by 082b6c8b (row t_261219114554e8cee9); recorded tests/retired_modules.txt:42 |
| fleet_html.py | yes | no row: held now by open row t_261220200608baff10 (SL-A A-fleet_html-retire); never plan a held module |
| fleet_markdown.py | yes | no row: held now by open row t_26122020061672ac22 (SL-A A-fleet_markdown-retire); never plan a held module |

Evidence, measured 2026-12-21 at this branch's base (main tip 22211eeb, the
round-149 feed commit; origin/main is this same commit): `git ls-tree HEAD
superleader/` holds 42 files and none of the nine retired paths, and each of
the nine retire commits in the table is an ancestor of HEAD (`git
merge-base --is-ancestor` holds for all nine). The bare-word census `git
grep -n -w -e <name> -- burst study .github superleader examples docs evals
tests` over all nine names: burst/, study/ and .github/ hold zero hits for
every name; superleader/ holds none but docstring prose in the two held
survivors (superleader/fleet_html.py:3, superleader/fleet_markdown.py:3)
and no dispatch string in superleader/cli.py; evals/cases/*.json holds zero
hits, so no kit-exam case pins a line-A module; tests/test_validate_next_rows.py
keeps no manifest block naming any of the nine (its SL-10..SL-19 blocks name
landing_*/worktree modules only); docs hits are stale prose only
(docs/howto/fleet.md, docs/howto/fleet-enrich.md, docs/howto/landing-events.md,
docs/research/sl-q14.md, sl-q16.md); docs/next_rows on main holds only
README.md, so no filed row file names any of the nine, and no open SL- row
in the lead's HELD NOW list names a plannable line-A path. The full suite
at the base reports 4016 passed, 11 skipped, 581 xfailed in 133s
(`python3 -m pytest -q`, measured this turn).

Leftovers no A row can carry this round, for their owners: (1)
docs/howto/fleet.md and docs/howto/fleet-enrich.md still teach retired
fleet_command, fleet_data, fleet_files, fleet_enrich, fleet_rate,
fleet_aging and fleet_orphans as live modules, and no test pins either
page; a future docs row (the r7 feeder admits howto pages only in
*-retire.md row files) should sweep both. (2)
tests/test_docs_landing_events.py:114-115 pins docs/howto/landing-events.md
(held by t_2612210022322a79a3) as naming superleader/fleet_rate.py and
superleader/fleet_data.py under its RETIRED_BUT_STILL_NAMED exemption; the
pin goes with the page's holder, and that test is outside any A row's FILES.

## OPEN ROWS
- none: no open row touches docs/next_rows/A-line-exhausted-r149.md or names
  a plannable line-A module. HELD NOW (2026-12-21T03:50:33Z) covers the two
  surviving fleet-report modules, superleader/fleet_html.py (open row
  t_261220200608baff10) and superleader/fleet_markdown.py (open row
  t_26122020061672ac22), plus the stale-reference carriers
  examples/howto_fleet.py (t_2612201214274f846d) and
  docs/howto/landing-events.md (t_2612210022322a79a3), so none of the line's
  eleven modules is plannable this round.

## DONE WHEN
- `python -c "import superleader.brief_lint as b; print(b.lint(open('docs/next_rows/A-line-exhausted-r149.md', encoding='utf-8').read(), repo_root='.'))"` prints an empty list.
- Every line-A module in the table above carries one disposition that matches the commit message: WIRE, RETIRE, or "no row: <one-line reason>", and `git ls-tree HEAD superleader/` lists none of the nine retired paths.
- The full suite at HEAD stays green: `python3 -m pytest -q` reports 4016 passed, 11 skipped, 581 xfailed (measured 2026-12-21 at base 22211eeb; the file adds docs prose only).

## FILES
- docs/next_rows/A-line-exhausted-r149.md

## CHECK
python -c "import glob, superleader.brief_lint as b; [print(f, b.lint(open(f, encoding='utf-8').read(), repo_root='.')) for f in sorted(glob.glob('docs/next_rows/*.md'))]"
python3 -m pytest -q tests/test_docs.py tests/test_validate_next_rows.py
