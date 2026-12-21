# D-line-exhausted-r157: line D is planned or kept - nothing left to file

## INTENT
Plan line D for round 157 (this kit row t_261221060635717f28) and record one disposition per module instead of filing duplicate rows, as rounds 146 D, 149 D, 152 D and 154 D did before me; this is the fifth area-D planner round to find the line empty, which is itself the finding for the engine: the round table keeps re-assigning an area whose only unretired module is kept and whose two remaining names are held, so a D planner seat burns an hour re-reporting. Every fact below is re-measured live on HEAD f9f17c1d (2026-12-21): seven of the line's eight plannable modules are off main, each deleted by a landed SL-D retire commit whose ancestry at HEAD was verified (table below), and the one module still on main, superleader/model_pick.py, is KEPT with no row: the kit-exam gate case evals/cases/c11-invented-rule.json (cls 11, invented rule: a new cap or rule written with no owner's word and no self-test) names module "model_pick", function "rule_gate", imported by dotted name through importlib in evals/run_evals.py's gate runner, and a live census of owner_word over superleader/, burst/, study/, evals/, tests/, examples/ and docs/howto/ returns exactly three files - model_pick.py, the case and its exam test - so retiring the module deletes the only executable check of that admin rule, and RETIRE-SCOPE's "edit it to a live module" has no target because no other kit module implements an owner-word gate. A WIRE does not fit either: the runners' model choice is the engine's ONE-chooser chain, burst/free_models.txt and burst/model_chain.json read by burst/supervisor.py free_models (line 66), load_chain (557), load_trials (608) and chain_for (633), so a wire would duplicate a chooser the live harness already has and closes none of the measured gaps (47 % commit rate, 41 % no-change doors, 1560 s first write; the check pass is not a gap). superleader/loop.py and superleader/meter.py are HELD NOW (2026-12-21T06:06:26Z) by open row t_2612210022322a79a3 (SL-D CLI, D-loop-meter-cluster-retire.md) along with superleader/cli.py, so they are never planned here; the line's plannable remainder is exactly the eight modules dispositioned below.

## OPEN ROWS
- t_2612210022322a79a3 (SL-D CLI, D-loop-meter-cluster-retire.md) still changes the line's two held modules superleader/loop.py and superleader/meter.py plus superleader/cli.py and docs/howto/landing-events.md: held paths, never planned here, so the line's plannable remainder is exactly the eight modules dispositioned below; superleader/model_pick.py is named on no open row's paths and no filed row file under docs/next_rows/ names any line-D module (the directory holds only its README keeper).

## DISPOSITIONS (re-measured live on HEAD f9f17c1d, 2026-12-21)
| module | on main | disposition |
| --- | --- | --- |
| leaderboard.py | no | no row: retired on main by 6047c49f (D-leaderboard-cluster-retire, row t_26121914414384e177); recorded tests/retired_modules.txt:15 |
| leaderboard_csv.py | no | no row: retired on main by the same cluster row 6047c49f (t_26121914414384e177); pre-record era, unrecorded |
| ledger.py | no | no row: retired on main by d8782c33 (D-ledger-retire, row t_261221002222620421, landed after r152 measured it held); recorded tests/retired_modules.txt:64 |
| lesson_packet.py | no | no row: retired on main by 9d807312 (D-lesson-packet-retire, row t_261219085628b98eab); pre-record era, unrecorded |
| memory_pages.py | no | no row: retired on main by 1845a7a7 (D-memory-pages-retire, row t_2612200341540111d5); recorded tests/retired_modules.txt:16 |
| model_filter.py | no | no row: retired on main by 449edbe0 (D-model-filter-retire, row t_2612201748512c3fec); recorded tests/retired_modules.txt:54 |
| model_pipeline.py | no | no row: retired on main by the same cluster row 6047c49f (t_26121914414384e177); pre-record era, unrecorded |
| model_pick.py | yes | no row: KEPT - see INTENT: the c11 gate case pins superleader.model_pick.rule_gate by name and the owner_word census finds the rule's executable check only in that module, its case and its exam test, so a retire deletes the check; a bare-word census over burst/, study/, .github/, superleader/ (cli.py dispatch included), examples/, docs/, evals/ and tests/ finds a caller only in evals/ (the case) and tests/ (its exam test and edge tests) |

## DONE WHEN
- `python -c "import glob, superleader.brief_lint as b; [print(f, b.lint(open(f, encoding='utf-8').read(), repo_root='.')) for f in sorted(glob.glob('docs/next_rows/*.md'))]"` prints an empty list for every file under docs/next_rows/.
- Every module in the table above carries one disposition that matches the commit message: WIRE, RETIRE, or no row with its reason; `git ls-tree HEAD superleader/` lists none of the seven retired paths and exactly one line-D path, superleader/model_pick.py.
- `grep -rln --exclude-dir=__pycache__ owner_word superleader/ burst/ study/ evals/ tests/ examples/ docs/howto/` returns exactly superleader/model_pick.py, evals/cases/c11-invented-rule.json and tests/test_exam_c11_invented_rule.py: the kept gate has no other executable carrier.
- `python3 -m pytest -q tests/test_exam_c11_invented_rule.py tests/test_model_pick.py tests/test_model_pick_edge.py tests/test_docs.py` passes at HEAD: the c11 replay, the kept module's own tests, and the next_rows directory asserts.

## FILES
- docs/next_rows/D-line-exhausted-r157.md

## CHECK
python -c "import glob, superleader.brief_lint as b; [print(f, b.lint(open(f, encoding='utf-8').read(), repo_root='.')) for f in sorted(glob.glob('docs/next_rows/*.md'))]"
python3 -m pytest -q tests/test_exam_c11_invented_rule.py tests/test_model_pick.py tests/test_model_pick_edge.py tests/test_docs.py
