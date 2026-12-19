# F-review-retire.md: retire the diff reviewer the check pass already covers

## INTENT
Retire superleader/review.py (a fast review of a unified diff that inspects only added lines and names file, line and
rule) because the live harness reviews through its check pass, not through this module: nothing imports it (a census of
main 1cd21c6b found no caller in burst/, study/, .github/ or superleader/), burst/supervisor.py puts the diff review in
the seat's own prompt and sub-agents ("re-read your diff against the brief", burst/supervisor.py:556 and :644), and the
measured evidence says that pass is where landing happens - rows from 29 runner jobs 12-17..18 whose check pass ran to
its limit with sub-agents landed 59 of 68, while rows whose check pass ended early landed 1 of 8 - so the check pass is
NOT a gap and adding this module beside it would shorten nothing that needs shortening. A second, weaker reviewer that
nothing runs is code that gains nothing.

## OPEN ROWS
- I-harden-review (a filed historical round row, landed): hardened review.py earlier in the kit's history; no OPEN row on
  the board names superleader/review.py today, and no filed brief of rounds 67-72 touches it.

## DONE WHEN
- superleader/review.py is deleted and `grep -rn "import review|superleader\.review" superleader/ burst/ study/
  .github/` is empty: nothing imported it before and nothing imports it after.
- Its own test files are deleted with it: tests/test_review.py, tests/test_review_edge.py, tests/test_review_1_7.py,
  tests/test_review_8_14.py, tests/test_git46_review_env_bypass_cycle515_1215.py,
  tests/test_git45_review_env_bypass_conditional_cycle531_1215.py and
  tests/test_git48_review_raising_str_cycle531_1215.py (each imports review or superleader.review).
- `python3 -m pytest -q` passes whole: burst/supervisor.py's prompt-driven review is untouched and
  tests/test_supervisor_*.py stay green.

## FILES
- superleader/review.py (deleted)
- tests/test_review.py, tests/test_review_edge.py, tests/test_review_1_7.py, tests/test_review_8_14.py,
  tests/test_git46_review_env_bypass_cycle515_1215.py, tests/test_git45_review_env_bypass_conditional_cycle531_1215.py,
  tests/test_git48_review_raising_str_cycle531_1215.py (deleted)

## CHECK
python -m pytest -q
