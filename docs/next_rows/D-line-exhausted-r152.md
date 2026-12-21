# D-line-exhausted-r152: line D is planned or kept - nothing left to file

## INTENT
Plan line D for round 152 (kit row t_261221035044d1ae6b) and record one disposition per module instead of filing duplicate rows, as rounds 146 D and 149 D did before me: seven of the line's eight plannable modules are already off main, each deleted by a landed SL-D retire commit (table below, all four commits verified ancestors of HEAD 22211eeb), and the one module still on main, superleader/model_pick.py, is KEPT with no row because the kit-exam gate case evals/cases/c11-invented-rule.json (cls 11, invented rule: a new cap or rule added with no owner's word and no self-test) names module "model_pick", function "rule_gate", imported by name through importlib at evals/run_evals.py:828-837 and :988-994, and a census for owner_word and selftest over superleader/, tests/ and evals/ finds that gate only in this module and in its own exam test, so retiring the module deletes the only executable check of that admin rule, and RETIRE-SCOPE's "edit it to a live module" has no target because no other kit module implements an owner-word gate; a WIRE also does not fit, because the runners' model choice is the engine's ONE-chooser chain - burst/free_models.txt and burst/model_chain.json, written by seat_model_sync --chains and read by burst/supervisor.py trial_first (line 618, called at 1793) - so a wire would duplicate a chooser the live harness already has and closes none of the measured gaps (47 % commit rate, 41 % no-change doors, 1560 s first write; the check pass is not a gap and a pick cannot shorten it).

## OPEN ROWS
- none touches this record or names a line-D module by a path it changes: HELD NOW (2026-12-21T03:50:33Z) holds the line's three remaining modules - superleader/ledger.py plus evals/cases/c02-reuse-lookup.json (open row t_261221002222620421), and superleader/loop.py, superleader/meter.py and superleader/cli.py (open row t_2612210022322a79a3) - all held, never planned here; superleader/model_pick.py is named on no open row's paths, and no open row edits docs/next_rows.

## DISPOSITIONS (re-measured live on HEAD 22211eeb, 2026-12-21)
| module | on main | disposition |
| --- | --- | --- |
| leaderboard.py | no | no row: retired on main by 6047c49f (D-leaderboard-cluster-retire, row t_26121914414384e177); recorded tests/retired_modules.txt:15 |
| leaderboard_csv.py | no | no row: retired on main by the same cluster row 6047c49f (t_26121914414384e177); pre-record era, unrecorded |
| lesson_packet.py | no | no row: retired on main by 9d807312 (D-lesson-packet-retire, row t_261219085628b98eab); pre-record era, unrecorded |
| memory_pages.py | no | no row: retired on main by 1845a7a7 (D-memory-pages-retire, row t_2612200341540111d5); recorded tests/retired_modules.txt:16 |
| model_filter.py | no | no row: retired on main by 449edbe0 (D-model-filter-retire, row t_2612201748512c3fec); recorded tests/retired_modules.txt:49 |
| model_match.py | no | no row: retired on main by the same cluster row 6047c49f (t_26121914414384e177); pre-record era, unrecorded |
| model_pipeline.py | no | no row: retired on main by the same cluster row 6047c49f (t_26121914414384e177); pre-record era, unrecorded |
| model_pick.py | yes | no row: KEPT - see INTENT: the c11 gate case pins superleader.model_pick.rule_gate by name and no other executable check of the owner-word/selftest rule exists anywhere in the repo, so a retire deletes the check; the bare-word census over burst/, study/, .github/, superleader/ (cli.py dispatch included), examples/, docs/, evals/ and tests/ finds a caller only in evals/ (the case) and tests/ (its exam test) |

## DONE WHEN
- `python -c "import glob, superleader.brief_lint as b; [print(f, b.lint(open(f, encoding='utf-8').read(), repo_root='.')) for f in sorted(glob.glob('docs/next_rows/*.md'))]"` prints an empty list for every file under docs/next_rows/.
- Every module in the table above carries one disposition that matches the commit message: WIRE, RETIRE, or no row with its reason; `git ls-tree HEAD superleader/` lists none of the seven retired paths and exactly one line-D path, superleader/model_pick.py.
- `python3 -m pytest -q tests/test_exam_c11_invented_rule.py tests/test_model_pick.py tests/test_model_pick_edge.py tests/test_docs.py` passes at HEAD: the c11 replay, the kept module's 20 own tests, and the next_rows directory and leak asserts.

## FILES
- docs/next_rows/D-line-exhausted-r152.md

## CHECK
python -c "import glob, superleader.brief_lint as b; [print(f, b.lint(open(f, encoding='utf-8').read(), repo_root='.')) for f in sorted(glob.glob('docs/next_rows/*.md'))]"
python3 -m pytest -q tests/test_exam_c11_invented_rule.py tests/test_model_pick.py tests/test_model_pick_edge.py tests/test_docs.py
