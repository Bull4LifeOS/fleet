# D-model-filter-retire.md: retire the dead model-constraint filter nothing runs

## INTENT
Retire superleader/model_filter.py, which drops candidate models that fail a task's constraints (modalities, context_limit, combined input-plus-output cost, free flag, raw score) before model_pick.pick ranks the rest. Nothing runs it: no file in superleader/, burst/, study/ or .github/ imports it (git grep -w model_filter finds only its own two test files plus prose mentions in four study-note tests that import landing_runner or zombie, never this module), and its only importer examples/howto_models.py is gone from main, as are leaderboard, model_match, model_score and models_dev (retired by landed rows 6047c49f and 41547d72). The E-cluster retire already landed twice - 41547d72 deleted the scoring pair and rewrote this module's imports, 3c4e2002 added its _model_score = None stub - leaving a filter whose only remaining job is to guard a model_pick the live harness never calls: burst/supervisor.py picks each seat's models from the public data files burst/model_chain.json and burst/free_models.txt before a turn starts. None of the measured seat-time gaps (47 % of seat-hours left a commit, 41 % went to no-change doors, a good turn's first write after a median 1560 s) is a missing model filter. superleader/model_pick.py is deliberately untouched: it is pinned by evals/cases/c11-invented-rule.json and checked by tests/test_exam_c11_invented_rule.py calling model_pick.rule_gate, so retiring it would delete the class-11 invented-rule exam check.

## OPEN ROWS
- E-model_score-cluster-retire (row t_2612190658019c7868, branch tip 02a11093, unmerged): its branch still edits superleader/model_filter.py and model_pick.py, but those edits read the shapes of models_dev and model_score that main already deleted, and the cluster it retires landed via 41547d72 and 3c4e2002 instead. The row is superseded; if the board still counts it open and its FILES name superleader/model_filter.py, this brief overlaps it and is dropped until that row closes - the fleet should close the superseded E row rather than keep a stale filter alive for it.
- D-ledger-retire (row t_2612192126441fb35b, tip 67a04b4b) and the second ledger row (t_2612191256522fa036, tip 4f706fcb), both unmerged: they own superleader/ledger.py and its tests; no file overlap with this row.
- D-loop-meter row (t_261219144147aae7df, tip 47c299ec, unmerged): owns superleader/loop.py and superleader/meter.py, which superleader/cli.py still imports for its wake and meter commands; no file overlap with this row.
- Pending brief D-model-ledger-cluster-retire.md (SL-PLAN round 130, on main, unfiled): its one FILES line names ledger, loop, meter, model_filter and model_pick together, but it fails superleader.brief_lint (missing: INTENT, OPEN, DONE WHEN, FILES - bare labels, no headings), so the feeder drops it, and it would retire exam-pinned model_pick.py, so it can never own this file.
- No other open row or pending brief names superleader/model_filter.py.

## DONE WHEN
- superleader/model_filter.py is deleted; `git grep -n model_filter -- superleader` prints nothing.
- Deleted tests: tests/test_model_filter.py and tests/test_model_filter_edge.py; the four study-note tests that only mention the module in prose (two test_git20 files, test_git21, test_git50) stay green because they import landing_runner or zombie, never this module.
- tests/retired_modules.txt gains exactly one line, superleader/model_filter.py (union-merged); tests/test_validate_next_rows.py is not edited, so `git diff --name-only` lists no test file outside retired_modules.txt.
- `python3 -m pytest -q tests/` passes whole.

## FILES
- superleader/model_filter.py (deleted)
- tests/test_model_filter.py (deleted)
- tests/test_model_filter_edge.py (deleted)
- tests/retired_modules.txt (edited)

## CHECK
python3 -m pytest -q tests/