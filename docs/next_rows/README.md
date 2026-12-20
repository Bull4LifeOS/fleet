# docs/next_rows/README.md: keep the planner-brief directory on disk

## INTENT
This directory holds the planner briefs the lead's feeder reads after a planner branch lands (docs/MASTER_GOAL.md, "How a planner writes rows"): one file per row, named like C-landing-queue-retire.md. Git keeps no empty directory and the feeder removes every brief it files, so once the last brief is consumed the directory disappears and tests/test_docs.py goes red on its directory assert (main c99d4187, 12-20: the round-129 planner deleted the previous keeper README in 0df0754a and the next feed emptied the directory). This README is the directory's keeper, not a work row: it names no module, and its FILES stay outside the feeder's admitted dirs, so the feeder drops it by its own rule and it never becomes a board row.

## OPEN ROWS
- none: this file touches no source, test or howto page; planner briefs land beside it and are removed by the feeder when filed, which this file alone survives.

## DONE WHEN
- `test -d docs/next_rows` succeeds, so tests/test_docs.py::test_next_rows_a_e_slice_has_no_leak_patterns finds the directory instead of failing on its is_dir assert.
- `python -c "import superleader.brief_lint as b; print(b.lint(open('docs/next_rows/README.md', encoding='utf-8').read()))"` prints an empty list, so the planner CHECK over docs/next_rows/*.md stays clean.

## FILES
- docs/next_rows/README.md
