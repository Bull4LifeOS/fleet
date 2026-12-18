## INTENT
Wire docs/research/sl-q2.md's confirmed evidence-coded stall verdict through the real loop, including verbatim trigger logging and no blanket re-claim; CONFIRMED Source 4 reports no harmful decisions in 91% of unseen incidents and 82% resolved, while Sources 1 and 6 support cause-specific routing rather than one clock.

## OPEN ROWS
none. Landed SL-KIT r1 K2 STALL-VERDICT owns the verdict and wake planner this loop extension reuses.

## DONE WHEN
- Extend `run_once(board, me, inbox=(), events_path=None, evidence=None, now=None)` to pass `evidence` and `now` into `wake.plan` and return its `verdicts`, `route` and `refused` alongside `claimed`. In `test_run_once_returns_the_stall_verdict_from_its_evidence`, plant claimed row `r1` with `session_live=True`, `last_seen_at=900`, `pace_seconds=30` and `now=1000`; assert class `no_progress`, exactly one route with action `answer`, and trigger evidence with `silence_s == 100` and `pace_s == 30`. This fails before the change because `run_once` neither accepts nor forwards the reads.
- Extend `_append_event(events_path, kind, me, row=None, **extra)` to forward structured fields through the existing event API. For every routed intervention, write one existing `note` event containing its target `row`, `verdict`, `action` and verbatim `trigger` evidence; write no intervention event for a refused or healthy row. `test_run_once_logs_the_exact_stall_trigger` reads the log back and asserts the planted `r1 / no_progress / answer / silence_s=100` record. It fails before the change because only start and idle events are logged.
- Make `run_once` claim only a previously unassigned `take`, never re-claim a row already assigned to `me`. `test_run_once_does_not_reclaim_an_assigned_row` plants the stalled assigned row above and asserts no board claim and `claimed is None`; `test_run_once_still_claims_open_work_once` plants an unassigned fitting row and asserts exactly one claim. The assigned case is red on the current blanket re-claim, and the open-row control preserves fleet progress.

## FILES
- superleader/loop.py (extended)
- tests/test_loop.py (extended)

## CHECK
python -m pytest -q tests/test_loop.py
