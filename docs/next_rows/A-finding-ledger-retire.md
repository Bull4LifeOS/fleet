## INTENT

superleader/finding_ledger.py keeps one JSON store of review findings with
stable line-independent ids and later fates, so a finding can be tracked to
verified, refuted, duplicate or withdrawn with per-rule precision and
silent-miss metrics. Retire it because nothing needs it: its only import in
the whole repo is the function-level import at superleader/review.py:170
inside review_with_ids, a wrapper whose only caller is the module's own test
(tests/test_sl_kit_k14_finding_ledger.py); no module under burst/, study/,
.github/, examples/ or tools/ reads or writes a finding ledger,
superleader/cli.py's dispatch never names it, and the live harness's check
pass reviews a diff with pytest and its own rules (burst/supervisor.py), not
with this ledger — a closed loop with no live caller.

## OPEN ROWS

none filed. The round-70 areas-E-F planner wrote docs/next_rows/F-review-retire.md
on its branch (added by 71869873, never deleted by a Feed commit, so it is not
an open board row), and that brief would delete superleader/review.py
wholesale, a file this row also touches; if it is filed while this row is
open, the two overlap on superleader/review.py and this row's edit (removing
the wrapper) is the smaller one that must land first.

## DONE WHEN

- superleader/finding_ledger.py and tests/test_sl_kit_k14_finding_ledger.py
  are deleted.
- superleader/review.py no longer names finding_ledger: the review_with_ids
  wrapper (review.py:164-172, its docstring, its function-level import and its
  only use) is removed, and
  `git grep -n finding_ledger -- superleader tests` prints nothing.
- superleader/review.py keeps its exam-covered behaviour unchanged:
  `python -m pytest -q tests/test_review.py tests/test_review_1_7.py
  tests/test_review_8_14.py tests/test_review_edge.py
  tests/test_exam_c03_env_bypass.py` passes with the wrapper removal as the
  only change to review.py.
- The full suite stays green: `python -m pytest -q tests/` passes.

## FILES

- superleader/finding_ledger.py
- tests/test_sl_kit_k14_finding_ledger.py
- superleader/review.py

## CHECK

`python -m pytest -q tests/` (the whole suite, per a RETIRE row) and
`git grep -n finding_ledger -- superleader tests` printing nothing.
