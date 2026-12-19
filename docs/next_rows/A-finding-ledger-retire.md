# A-finding-ledger-retire.md: retire the dead review-finding ledger nothing calls

## INTENT
superleader/finding_ledger.py keeps one JSON store of review findings with stable line-independent ids and later fates, so a finding is tracked to verified, refuted, duplicate or withdrawn, with per-rule precision and silent-miss metrics (public counters). Nothing needs it live: its only import in the whole repo is the function-level import at superleader/review.py:170 inside review_with_ids, a wrapper whose only caller is its own test (tests/test_sl_kit_k14_finding_ledger.py); no module under burst/, study/, .github/, examples/ or tools/ reads or writes a finding ledger, superleader/cli.py's dispatch never names it, and the live harness reviews a diff with pytest and its own rules (burst/supervisor.py), not with this ledger. It closes none of the measured gaps (seat-time commit yield, refused-door waste, first-write latency), so it is retired, not wired.

## OPEN ROWS
none open. The round-70 areas-E-F planner wrote docs/next_rows/F-review-retire.md (added by 71869873, never deleted by a Feed commit, so not an open board row); that brief would delete superleader/review.py wholesale. If it is ever filed it overlaps this row's review.py edit, and this row's smaller edit (removing only the review_with_ids wrapper) must land first. The round-72 A-finding-ledger-retire brief was consumed by feed bbfc60bc; this row re-files it clean.

## DONE WHEN
- superleader/finding_ledger.py and tests/test_sl_kit_k14_finding_ledger.py are deleted.
- superleader/review.py no longer names finding_ledger: the review_with_ids wrapper (its docstring, function-level import and only use, review.py:164-172) is removed, and `git grep -nE "(from|import).*finding_ledger" -- superleader tests` prints nothing.
- review.py's exam-covered behaviour is unchanged: `python -m pytest -q tests/test_review.py tests/test_review_1_7.py tests/test_review_8_14.py tests/test_review_edge.py` passes with the wrapper removal as the only change to review.py.
- The full suite stays green: `python -m pytest -q tests/` passes.

## FILES
- superleader/finding_ledger.py (deleted)
- tests/test_sl_kit_k14_finding_ledger.py (deleted)
- superleader/review.py (review_with_ids wrapper removed)

## CHECK
python -m pytest -q tests/
