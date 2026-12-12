# Own re-FIXed wave-18 landing, updated: LANDED 2026-12-11T05:28:13Z -> seat zero at the 2026-12-12T00:47:00Z census

Study date: 2026-12-12
Row: t_261212004851832a99 (git43, SL-GOAL fill19)
Slug: studies/own-refixed-wave18-update-1210.md
Subject row: t_261211022222e57a69 (git43, landed 2026-12-11T05:28:13Z, evidence 2d5da756a510)
Census freeze (hub claim, from this row's brief): 2026-12-12T00:47:00Z.
Repo freeze (this measurement): HEAD bdd9f42ca9941f019d472c7411a7e6e1229017ff,
committer 2026-12-11T19:52:59-05:00 = 2026-12-12T00:52:59Z.

## STUDY note (FIRST-GO, before the first edit of this round)

- ASKS: timeline update for my own re-FIX recovery. The subject LANDED
  2026-12-11T05:28:13Z (evidence 2d5da756a510, row t_261211022222e57a69);
  at the 2026-12-12T00:47:00Z census (this brief, hub-side) my seat holds
  zero open goals. What lies between those two instants, honestly bounded,
  and what refill rule follows. Predecessors named by the brief (fill17 /
  fill15 / fill12 / fill7 studies of the same rows) are cited, not duplicated.
- BEST: Winner: Option A — publish the post-landing tail as labelled legs
  (subject landing -> next git43 commit bound -> census), keeping hub and
  repo evidence apart, and name the two missing instants instead of
  inventing them. The predecessor's leg triple (581 s / 553 s / 1134 s) is
  carried, not re-derived as new findings.
- DATA: repo-measured here (git show / git log --all / carrier tests) plus
  hub timestamps quoted from briefs and labelled as such. No board listing
  is reachable offline in this clone, so the census reading at
  2026-12-12T00:47:00Z is brief evidence only, never recomputed.
- PLAN: (1) stand-down check; (2) recompute every interval in this update;
  (3) place the fill17 carrier commit 4316ad0a51b8 between landing and
  census; (4) score reporting options; (5) rank refill rules.
- DONE-10/10: evidence table with row ids + timestamps (E1-E11 / artifact
  + at-time), >=5 dated sources (S1-S8), ranked conclusion (first = do
  first), brief CHECK grep count recorded, freshness exit 0, full suite
  green last line on the READY note, `git status` showing only this file.

Stand-down: `studies/own-refixed-wave18-update-1210.md` did not exist
before this round (`ls` -> no such file; glob for `own-refixed-wave18*`
empty), so Done-when 0 is not triggered and no other seat's file is touched.

## Scope note

This update adds only the post-landing tail. The recovery legs themselves
(FIX 2026-12-11T05:09:19Z -> re-READY 05:19:00Z -> LANDED 05:28:13Z) were
the fill17 predecessor's subject (`tests/test_own_refixed_recovery_1210.py`,
row t_261211053238224c2f, 2026-12-11, landed as carrier commit 4316ad0a51b8);
they are cited below as E2/E3/E7-calibrated inputs, not re-litigated, and
the pre-FIX first-READY instant that predecessor left missing (its E8) is
still missing — say so, do not fill it.

## Question

Subject row t_261211022222e57a69 LANDED 2026-12-11T05:28:13Z after a FIX.
By the brief's census at 2026-12-12T00:47:00Z the git43 seat holds zero
open goals. How long is that tail, what provably happened inside it, and
what should trigger the next refill?

## Evidence table

| # | Observation | Value / statement | Source |
|---|---|---|---|
| E1 | Subject LANDED | 2026-12-11T05:28:13Z, row t_261211022222e57a69, evidence 2d5da756a510 | Fill17 brief allocation (git43), 2026-12-11; `tests/test_own_refixed_recovery_1210.py:26` |
| E2 | Own FIX note | 2026-12-11T05:09:19Z, row t_261211022222e57a69 | Fill17 brief allocation (git43), 2026-12-11; predecessor table E1 |
| E3 | Own re-READY note | 2026-12-11T05:19:00Z, row t_261211022222e57a69 | Fill17 brief allocation (git43), 2026-12-11; predecessor table E2 |
| E4 | Subject commit | 2d5da756a51033e441b210ecb531bd50b4a67360, author and committer 2026-12-11T00:25:00-05:00 = 2026-12-11T05:25:00Z, subject "SL-GOAL study yield by source wave02 [fill24] (burst agent git43, row t_261211022222e57a69)" | `git show -s` in this worktree, re-measured 2026-12-12 |
| E5 | Recovery legs (predecessor, re-verified arithmetic) | FIX->re-READY 581 s; re-READY->LANDED 553 s; FIX->LANDED 1134 s (581 s = 51.2% of 1134 s); re-READY->commit 360 s; commit->LANDED 193 s (all derived) | `tests/test_own_refixed_recovery_1210.py:141-147` (2026-12-11); `tests/test_drain18_order_1210.py:278,304` (2026-12-11) |
| E6 | Wave-18 position | Wave window 2026-12-11T05:27:27Z to 2026-12-11T05:28:19Z (18 lands in 52 s, brief); git43 lands 46 s into the window, 6 s before its end, at mainland position 16 of 18 (derived position) | Fill17 wave statement, 2026-12-11; `tests/test_drain18_order_1210.py:278` (2026-12-11) |
| E7 | Predecessor freeze | Evidence frozen 2026-12-11T05:30:33Z, i.e. 140 s after the subject landing (derived) | `tests/test_own_refixed_recovery_1210.py:27` (2026-12-11) |
| E8 | Next git43 commit after the landing | 4316ad0a51b8ea4fe04d61a01d89b28ccc52fb65, author/committer 2026-12-11T07:30:58-05:00 = 2026-12-11T12:30:58Z, "SL-GOAL study own re-FIX recovery journey [fill17] (burst agent git43, row t_261211053238224c2f)", adds only `tests/test_own_refixed_recovery_1210.py`; reachable from this HEAD (`git merge-base --is-ancestor` -> ancestor) | `git show --stat` + `git log --all --grep='burst agent git43'` in this worktree, re-measured 2026-12-12 |
| E9 | Latest git43 commit bound | E8 is the newest `burst agent git43` commit in the `--all` ref set at repo freeze; no later git43 commit exists in that set. The hub LANDED instant of the fill17 row itself is not stated in this repo | `git log --all --format='%cI %h %s' --grep='burst agent git43'` (9 rows, newest first), re-measured 2026-12-12 |
| E10 | Earlier zero-seat precedent | 21 lands in 2026-12-10T23:49:23Z..23:51:54Z left 17 seats with zero open goals, git43 among them (hub-side, quoted not recomputed) | `studies/yield-by-source-1210.md:114-118` (dated 2026-12-11, quoting row t_26121023573332e780 brief) |
| E11 | Census at freeze | 2026-12-12T00:47:00Z: 19 seats at zero open goals, git43 included; this fill19 row restores one open goal per seat. Brief/hub evidence only — no `00:47` line exists in `studies/` in this clone | This row's brief (t_261212004851832a99, 2026-12-12) allocation + intent; repo grep 2026-12-12 |

Derived tail arithmetic (recomputed this round, 2026-12-12):

- Subject landing -> fill17 commit (E1 -> E8): 25365 s = 7:02:45.
- Fill17 commit -> census (E8 -> E11): 44162 s = 12:16:02.
- Subject landing -> census (E1 -> E11): 69527 s = 19:18:47.
- Predecessor freeze -> census (E7 -> E11): 69387 s = 19:16:27 (derived;
  69527 - 140).

## Findings

**F1 - Zero at census is a wave end-state, and it recurs.** The same seat
read zero after the 2026-12-10T23:49:23Z wave (E10, 17 seats) and again at
the 2026-12-12T00:47:00Z census (E11, 19 seats). A landing drains the
seat's one open goal; zero-on-census is therefore the expected state after
a landing wave until a refill row is filed, for this seat twice observed —
never evidence that the subject landing itself failed or was reversed.

**F2 - The tail is not provably idle, and must not be reported as idle.**
E8 proves the seat was refilled at least once inside the tail: the fill17
carrier commit lands 25365 s after the subject LANDED. Between E8
(2026-12-11T12:30:58Z) and the census there is no later git43 commit in
the `--all` ref set (E9), but commits are a lower bound on activity, not
the hub row lifecycle; the fill17 row's own hub LANDED instant is unstated
in-repo. So "69527 s idle" would be an invented number — the honest
statement is the two labelled legs above.

**F3 - The recovery legs are unchanged by this update.** FIX->re-READY
581 s rework, re-READY->LANDED 553 s queue leg, commit->LANDED 193 s inside
it, position 16 of 18 in a 52 s wave (E5/E6). The update adds only the
post-landing tail; re-scoring the predecessor's findings on the same
evidence would duplicate them under a new slug.

**F4 - Two instants remain missing, by name.** (a) The pre-FIX first READY
instant of the subject row (predecessor E8, still absent). (b) The hub
LANDED instant of the fill17 carrier row t_261211053238224c2f (E9) — its
commit bound 2026-12-11T12:30:58Z is all this repo holds. Both bound every
statement that touches seat idleness.

**F5 - Freeze discipline is what changed.** The predecessor froze
2026-12-11T05:30:33Z, 140 s after landing, when "zero now" was not yet a
fact and could not have been stated. The census freeze 2026-12-12T00:47:00Z
is a hub reading this clone cannot recompute (E11); mixing the two freezes
into one timeline is exactly how a brief timestamp gets redated as a repo
fact. Every line above therefore carries its own source class.

Honest negatives: no hub recompute was possible offline (no board listing
CLI evidence in this clone was found by the reader pass; hub numbers are
quoted with timestamps); committer-date grouping can move a commit across
midnight by timezone, so E4/E8 are stated in UTC from their -05:00 offsets,
not by date part.

## Sources

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | method: this row's brief (t_261212004851832a99, git43 allocation + census intent) | 2026-12-12 | method (2y) | E11 census; the question itself |
| S2 | tool: predecessor fill17 carrier `tests/test_own_refixed_recovery_1210.py` (row t_261211053238224c2f) | 2026-12-11 | tool (60d) | E1, E2, E3, E5, E7; legs carried not duplicated |
| S3 | tool: commit 2d5da756a510 `git show -s` re-measured in this worktree | 2026-12-11 | tool (60d) | E4 subject commit instant 2026-12-11T05:25:00Z |
| S4 | tool: commit 4316ad0a51b8 `git show --stat` + ancestry check, re-measured in this worktree | 2026-12-11 | tool (60d) | E8 refill commit instant 2026-12-11T12:30:58Z |
| S5 | method: landed predecessor `studies/yield-by-source-1210.md` (seat git43) | 2026-12-11 | method (2y) | E10 zero-seat precedent, hub-quoted |
| S6 | tool: carrier `tests/test_drain18_order_1210.py` wave-18 order table | 2026-12-11 | tool (60d) | E5/E6 position 16, 360 s and 193 s legs |
| S7 | tool: carrier `tests/test_wave18_feeder_rows_1210.py` (553 s recomputed at its line 394) | 2026-12-11 | tool (60d) | E3/E5 corroboration of the 553 s leg |
| S8 | method: SessionFarmer/CropChat record carried from `studies/yield-by-source-1210.md:198` (not re-fetched) https://arxiv.org/abs/2611.02440 | 2026-11-02 | method (2y) | Pipeline-generation caution: tail legs compare only inside one filing generation |

In-threshold dated sources: S1-S8 = 8 (>=5 required).

## Proven math (any age, not counted above)

- Little's law (Little, 1961): a seat at zero open goals is an empty queue
  slot; the refill question is arrival timing, not service blame.
- Rule of three (Hanley & Lippman-Hand, 1983): two zero censuses (E10, E11)
  bound the recurrence rate only loosely; neither census alone proves a
  pattern, which is why F1 is stated as observation, not rate.

## Ranked options for reporting this update

Criteria: correctness 0.4, comparability 0.2, cost 0.2, falsifiability 0.2.

| Option | Correctness | Comparability | Cost | Falsifiability | Weighted |
|---|---|---|---|---|---|
| A. Labelled tail legs (commit bound + brief census) | 5 | 5 | 4 | 5 | 5*.4+5*.2+4*.2+5*.2 = 4.80 |
| B. Report landing->census (69527 s) as seat idle time | 1 | 2 | 5 | 1 | 1*.4+2*.2+5*.2+1*.2 = 2.00 |
| C. Report only the landing instant, no tail | 3 | 2 | 5 | 2 | 3*.4+2*.2+5*.2+2*.2 = 3.00 |

**Winner: Option A** (4.80). Option B is refuted by E8 in this repo;
Option C is true but cannot answer the brief's own question.

## Ranked refill rules (first = do first)

1. **R1 - Keep hub census and repo commits in separate labelled columns; never let a brief timestamp pose as a recomputed fact (E11, F5).**
2. **R2 - Before calling a landed seat idle, insert every later seat commit bound first: landed->fill17-commit 25365 s refutes idleness here (E8, F2).**
3. **R3 - Trigger refill on the census reading (zero open goals per seat), not on a landing anniversary; a landing predictably drains its seat to zero (E10, E11, F1).**
4. **R4 - Carry predecessor legs by citation (581 s / 553 s / 1134 s, commit leg 193 s), and spend new measurement only on the new tail (E5, F3).**
5. **R5 - Name missing instants and bound them (pre-FIX READY; fill17 hub LANDED) instead of inventing them (F4).**
6. **R6 - State both freezes on every update line: predecessor freeze 2026-12-11T05:30:33Z, census 2026-12-12T00:47:00Z, repo HEAD 2026-12-12T00:52:59Z (E7, E11, F5).**

## Risks / open questions

- If the fill17 row's hub LANDED instant surfaces, E9's bound tightens and
  R2's second leg (44162 s) splits into activity + true idle; until then
  neither leg may be called idle time.
- The 19-seat census count (E11) is single-source (this brief). A second
  seat's fill19 study or the lead's census note corroborating it would
  move it from brief evidence to cross-checked evidence; this study does
  not claim that corroboration.

## FILES

- studies/own-refixed-wave18-update-1210.md (new; only file changed)

## CHECK output (measured, not claimed)

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/own-refixed-wave18-update-1210.md` -> `39`
- Freshness: `python3 tools/study_freshness_check.py studies/own-refixed-wave18-update-1210.md` -> recorded on the row READY note with the suite last line.
