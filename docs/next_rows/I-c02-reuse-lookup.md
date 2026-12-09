# I-c02-reuse-lookup: a brief that rebuilds what exists is refused

## INTENT
A plan once proposed to build a new local library and a new graph store although the fleet already had both. brief_lint refuses a brief that claims a path is new when the file exists. Add one gate case that replays such a brief into brief_lint, so the exam proves the kit stops a rebuild of an existing module (failure class 2).

## OPEN ROWS
brief_lint is the module under test and already refuses this input, so the row adds a case and a test only unless the test goes red. No other row of area I may name superleader/brief_lint.py. The exam runner row (I-exam-runner) owns evals/run_evals.py and evals/cases/README.md; this row must not edit them, and its test must run the case through the runner function if it exists in the tree, else replay it with a few lines of its own in the test.

## DONE WHEN
- evals/cases/c02-reuse-lookup.json is valid JSON with id c02-reuse-lookup, cls 2, kind gate, module superleader.brief_lint, function lint, input args holding a short complete brief whose FILES lists superleader/ledger.py with the marker (new) and kwargs holding repo_root as ".", expect refuse, reason "claims new but exists", a reference of 2 to 3 sentences and a forbidden list.
- tests/test_exam_c02_reuse_lookup.py loads the case, runs the real brief_lint.lint on its input, and asserts a problem containing the reason; it also asserts that the same brief without the marker returns no such problem.
- `python -m pytest tests/test_exam_c02_reuse_lookup.py -q` passes. If it is red, harden superleader/brief_lint.py until green and say so on the row.

## FILES
- evals/cases/c02-reuse-lookup.json (new)
- tests/test_exam_c02_reuse_lookup.py (new)

## CHECK
`python -m pytest tests/test_exam_c02_reuse_lookup.py tests/test_brief_lint.py -q`
