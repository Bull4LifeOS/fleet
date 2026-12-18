## INTENT
Build superleader/gap_rows.py, the row-generating half of the wake path that docs/research/sl-q21.md's "Take first" names: a seat or the wake loop proposes a board row only by attaching the executable artifact that grounds it (a failing check, a failing run's log line, or a measured capability gap), the row stays claimable only while that artifact still fails and its own DONE WHEN check refuses a known-bad case, and scope-overlapping proposals are refused, so a fleet that runs out of work mines its own verified gaps. The study bounds it: a verification loop lifted its policy from 46.8% to 69.6% then 73.1%, the quality gate kept three of fifteen candidates, and our own measured baseline is 12% of runner seats working because rows come only from the leads.

## OPEN ROWS
none. The collision check this row reuses is files_disjoint.overlaps, the parser superleader/shards.py already imports for the same purpose; board.create and wake.plan are callers of this module, not open rows on it.

## DONE WHEN
- Add `propose(gap, open_rows=(), now=None)` to superleader/gap_rows.py returning `{"row": {...}, "refusal": None}` when admitted and `{"row": None, "refusal": <reason>}` when refused, with reasons `no_grounding` (the gap names no callable check and no `{"module","function"}` gate spec), `artifact_passes` (the grounding check passes now, so there is no gap to fix), and `scope_overlap` (an open row already claims any file the proposal names, read through files_disjoint.overlaps). An admitted row carries the gap's title, intent, DONE WHEN, FILES, CHECK and its grounding artifact's gate spec.
- Add `claimable(row, now=None)` returning `{"claimable": bool, "reason": ...}`, re-running the row's grounding gate and refusing with `artifact_passes` once it passes, and refusing with `known_bad_accepted` when the row's own DONE WHEN check accepts a known-bad case, so a row cannot be claimed on evidence that has stopped failing.
- Expose the module's measure as `counters()` and `reset_counters()` with `mined`, `no_grounding`, `artifact_passes`, `scope_overlap`, `known_bad_accepted` and `claims_refused`, the convention every other kit module in this area follows.
- In `test_propose_admits_three_of_fifteen_grounded_gaps_and_refuses_the_rest_with_reasons`, plant a fleet of fifteen gaps: five with no artifact, four whose check now passes, three whose files overlap an open row, and three grounded, still-failing, non-overlapping ones; assert exactly three rows are admitted with the refusal reasons named for the other twelve, matching the three-of-fifteen operating point the study measured. This test fails before the change because the module does not exist.

## FILES
- superleader/gap_rows.py (new)
- tests/test_gap_rows.py (new)

## CHECK
python -m pytest -q tests/test_gap_rows.py