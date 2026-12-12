# Wave-34 landing at 05:14:18Z: git16 fill16b row — 208 s commit-to-board, 6th of 16 allocated in a compressed 57 s board wave over a 148 s git run

Slug: `git16-wave34-landing-1212` · Date: 2026-12-12 · Seat: git16 ·
Subject row: t_261212041836c3f391 (done 2026-12-12T05:14:18Z, this brief) ·
This row: t_26121205210787591d (SL-GOAL fill16b, cycle143 replacements)

FILES: studies/git16-wave34-landing-1212.md (new; nothing else changed by this row)

## STUDY note (5 parts, before any edit, per FIRST-GO)

- **ASKS:** From this row's brief: the burst_lander landed 25 git rows on
  2026-12-12 (2026-12-12T05:13:55Z-05:14:52Z), zeroing sixteen seats (leader
  probe 2026-12-12T05:20:55Z: OPEN=0 each). Audit git16's landed row
  `t_261212041836c3f391` (done 2026-12-12T05:14:18Z): note chain
  (claim/SEEN/mirror -> READY at/by/sha -> LANDED note sha/at),
  READY->LANDED latency, first-try or FIX-rounds, brief-404/mirror lag if
  any, then >=5 dated sources + ranked conclusion. One new studies file
  only. Stand-down first (Done-when 0): checked 2026-12-12 in this checkout
  — `studies/git16-wave34-landing-1212.md` absent, `studies/*wave34*` = 0
  files, slug free.
- **BEST:** Extend, do not rebuild: the subject row itself landed
  `studies/git16-wave31-landing-1212.md` (2026-12-12, commit `11a0f53`), and
  the wave33 two-clock cohort method is in
  `studies/git5-wave33-landing-1212.md` (2026-12-12). Add only what neither
  measures: whether wave34's board flips keep the tight commit->board band
  wave31 measured (176-185 s, median 179 s), git16's position in the full
  25-commit git run, and the probe->refill leg for a fourth time.
- **DATA:** Measured 2026-12-12 in this worktree at HEAD
  `7b37e40f2c6dad7ae796213c70ba3b337bb9fb43` (committer
  2026-12-12T05:52:54Z): subject commit `11a0f534c10b` (committer
  2026-12-12T05:10:50Z) is single-parent (`6cc55768cf68`), names git16 + the
  subject row id, adds exactly `studies/git16-wave31-landing-1212.md`
  (274 insertions), is an ancestor of HEAD and of `main`, and its blob is
  identical at HEAD (blob `31375647a03b` both sides). The 25 first-parent
  commits `f4ea304727ec..4f6b3fa42f82` are exactly the brief's 25 landed
  rows (tier M subjects). Hub seconds below are tier B (brief-stated); hub
  note seconds are not in this clone (`.gitignore` excludes
  `.superleader/`). `tools/test_study_door.py` does not exist in this
  checkout (only `tools/study_freshness_check.py`), so per in-tree precedent
  this note ships inside the deliverable.
- **PLAN:** (1) stand-down check + predecessor read; (2) replay the subject
  commit and grade every chain leg M (git/code) vs B (brief/hub) vs NIC
  (not in clone); (3) recompute all intervals with stdlib datetime and
  label them derived; (4) tabulate the 16 allocated board seconds, every
  allocated commit->board lag, and the full 25-commit git run;
  (5) >=5 dated sources; (6) ranked conclusion, first = do first.
- **DONE-10/10:** file exists non-empty; brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git16-wave34-landing-1212.md`
  prints >=5; evidence table (row ids + timestamps + LANDED sha) and ranked
  conclusion (first = do first) present; freshness tool exit 0; full suite
  green with pass count; committed diff shows only this studies file (the
  pre-existing harness `opencode.json` edit predates this row, is left
  unstaged, and follows in-tree precedent in being excluded from the commit).

## Question

What does git16's sixth recorded land of the same seat-study lineage
(filed->landed 2297 s, 2322 s, 2399 s, 2943 s, 3388 s, now 3342 s) price
that the first five did not — in particular, is its 208 s between git
commit stamp (2026-12-12T05:10:50Z) and hub flip (2026-12-12T05:14:18Z)
the same tight batch-drain band wave31 measured at 04:12Z on 2026-12-12
(176-185 s), or did the 05:13:55Z-05:14:52Z board wave compress a wider
git run into a narrower flip window?

Freeze times, stated once: hub wave 2026-12-12T05:13:55Z-05:14:52Z (57 s,
25 flips brief-stated; 16 enumerated in this brief, tier B); subject git
committer stamp 2026-12-12T05:10:50Z (tier M, converted from -05:00);
leader probe 2026-12-12T05:20:55Z (tier B); this replay at HEAD `7b37e40f`
on 2026-12-12, repo freeze committer stamp 2026-12-12T05:52:54Z.

## Evidence boundary (read before the tables)

- **In this clone (tier M):** the landed commit, its subject/parent/tree,
  its ancestry to HEAD and `main`, blob identity at HEAD, and the full
  25-commit first-parent run `f4ea304..4f6b3fa` — replayed 2026-12-12.
- **From this brief only (tier B):** every hub second (LANDED flips, the
  05:20:55Z probe, neighbour-row state at freeze: 35 READY rows awaiting
  verdicts, 7 HELP-blocked still blocked, git15 re-offered todo by site
  2026-12-12T05:13:35Z with its pause ask standing and its FIX closed on
  main `3adb381`). The 9 wave flips not allocated to this fill16b cohort
  are not itemised in the brief; their git commits are itemised (tier M)
  and match the 9 non-allocated commits in the 25-run, but their board
  seconds are not reconstructed here. Positions are stated of the
  16 allocated (board) or of the 25 (git), never mixed.
- **Not in clone (NIC):** subject-row claim/SEEN/mirror, READY at/by, and
  any FIX note seconds. `.gitignore` excludes `.superleader/`, so no board
  DB is readable here. No interior note timestamp is invented anywhere
  below; legs that need one are censored, not estimated. No brief-404 or
  mirror-lag leg is stated in the brief for this row, so none is priced.

## Evidence table — subject row note chain, graded per leg

Tiers: M = measured in git/code this round (2026-12-12); B = brief/hub-stated
2026-12-12, not re-measurable in clone; NIC = not in clone.

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| 1 | Row filed `t_261212041836c3f391` | 2026-12-12T04:18:36Z (derived from row id, carrier pattern; same derivation as predecessor `studies/git16-wave31-landing-1212.md:111`) | M-derived | Filing clock of the subject row into the free git16 seat | Who claimed it or when (row 2) |
| 2 | Claim / SEEN / mirror note | second not in clone | NIC (rule: M, `superleader/land_gate.py` `decide()`) | Required gate input shape only | That a checker/leader saw the work, or at what second |
| 3 | READY note (`READY <branch> <sha>`) | second/by not in clone; sha corroborated by row 4 | NIC (form: M, `land_gate.py` `decide()`) | Nothing alone in clone | Its own occurrence/second; the landed commit only corroborates that a matching sha existed to land |
| 4 | Landed commit `11a0f534c10b`, subject names git16 + subject row id, 1 file (`studies/git16-wave31-landing-1212.md`, 274 insertions), single parent `6cc55768cf68` | committer 2026-12-12T05:10:50Z | M | Squash equivalence (below); the subject work landed as exactly its allocated file; 10th of the 25 first-parent commits in the run | Any hub note said READY/SEEN — git carries no notes |
| 5 | Hub LANDED flip for the subject row | 2026-12-12T05:14:18Z | B | Wave position (table below); apparent lag vs row 4 is 208 s (derived M+B) | Git identity — pairing rests on the row id in the commit subject, never on clock proximity |
| 6 | No FIX after the newest READY (K05) | no FIX stated for git16 in brief or git; second NIC | B-negative (rule: M, `land_gate.py` `decide()`) | "None stated" only — the brief names HELP-blocked rows (7) and git41's separate blocked row, not git16 | A per-row first-try PASS: hub FIX seconds are NIC, so first-try is unprovable from this clone |
| 7 | Squash equivalence verdict | replayed 2026-12-12 at HEAD `7b37e40f` | M | Subject names seat+row; 1 file; ancestor of HEAD and `main`; blob at commit == at HEAD (`31375647a03b`, diff 0 lines); single parent; only commit ever touching its file (`git log --all` on it = `11a0f53` alone); the only `git log --grep` hit for the subject row id | The hub LANDED second (row 5) |

Read strictly: rows 4 and 7 are PASS-ID for the subject. Rows 2, 3, 6
(first-try leg) are NIC as occurrences in this clone. Row 5 is the only
landing-second evidence and it is tier B. Any sentence of the form "the
lander saw SEEN at HH:MM:SS" for this row would invent a timestamp; this
study does not write one.

## Chain timeline and intervals (derived 2026-12-12, stdlib datetime)

| Leg | Clocks (UTC) | Interval (computed) | Quality |
|---|---|---|---|
| Filed -> git commit | 2026-12-12T04:18:36Z (derived) -> 05:10:50Z (`11a0f53`) | **3134 s (52m14s)** | Derived filed; measured commit; contains all interior work |
| Git commit -> board landed | 05:10:50Z -> 05:14:18Z | **208 s (3m28s)** | Measured commit; landed tier B — priced leg, and a **lower bound** on READY->landed (READY precedes the commit in this workflow, its second is NIC) |
| Filed -> landed | 04:18:36Z -> 05:14:18Z | **3342 s (55m42s)** | Cf. this seat's prior lands: 2297 s, 2322 s, 2399 s, 2943 s, 3388 s (`studies/git16-wave31-landing-1212.md:109`) — 46 s under the most recent prior; filed->commit is 93.8% of the total |
| Landed -> probe zero | 05:14:18Z -> 05:20:55Z | **397 s (6m37s) elapsed** | Both tier B; proves zero at probe freeze, **not** a zero duration |
| Probe -> refill filed | 05:20:55Z -> 05:21:07Z (this row id `t_26121205210787591d`, derived) | **12 s** | Derived refill clock; the probe trigger priced end-to-end (wave25: 17 s, wave28: 17 s, wave31: 11 s, now 12 s; n=4, no law claimed) |
| Wave position (allocated) | wave open 05:13:55Z <- git16 05:14:18Z -> allocated close 05:14:52Z | **23 s in; 6th of 16 allocated; 34 s before allocated close** | Tier B seconds; never "6th of 25" on the board clock (9 flips unitemised) |
| Wave position (git) | run open 05:09:36Z <- git16 05:10:50Z -> run close 05:12:04Z | **74 s in; 10th of 25 commits; 74 s before run close** | Tier M stamps (table below) |

## Wave structure — the 25-commit git run, and the 16 allocated board flips

The 25 first-parent commits after `f4ea304` up to `4f6b3fa` (tier M,
2026-12-12) are exactly the brief's 25 landed rows by count and subject:
16 allocated to this fill16b cohort plus 9 others (git1/git2/git3/git5/git6
wave33 studies, three SL-PLAN round-31 rows, git11 SL-PLAN). Git run span
2026-12-12T05:09:36Z-05:12:04Z = **148 s**; the 16 allocated board flips
span 2026-12-12T05:13:55Z-05:14:52Z = **57 s** (tier B).

| Pos (of 16 board / of 25 git) | Seat | LANDED (B) | Gap from prev board (s) | Git commit (M, UTC) | Commit->board lag (s) |
|---|---|---|---|---|---|
| 1 / 1 | git43 | 2026-12-12T05:13:55Z | — | 05:09:36Z `7d7ea9b` | 259 |
| 2 / 5 | git44 | 2026-12-12T05:14:06Z | 11 | 05:10:36Z `263e872` | 210 |
| 3 / 6 | git14 | 2026-12-12T05:14:09Z | 3 | 05:10:41Z `c51e579` | 208 |
| 4 / 7 | git48 | 2026-12-12T05:14:11Z | 2 | 05:10:43Z `34d25e5` | 208 |
| 5 / 8 | git42 | 2026-12-12T05:14:13Z | 2 | 05:10:45Z `18b7206` | 208 |
| 6 / 10 | **git16 (subject)** | **2026-12-12T05:14:18Z** | **5** | **05:10:50Z `11a0f53`** | **208** |
| 7 / 11 | git46 | 2026-12-12T05:14:20Z | 2 | 05:10:53Z `a12b573` | 207 |
| 8 / 13 | git47 | 2026-12-12T05:14:25Z | 5 | 05:10:58Z `378c0a9` | 207 |
| 9 / 14 | git50 | 2026-12-12T05:14:28Z | 3 | 05:11:01Z `6c04e9e` | 207 |
| 10 / 16 | git37 | 2026-12-12T05:14:32Z | 4 | 05:11:18Z `61459a3` | 194 |
| 11 / 17 | git36 | 2026-12-12T05:14:34Z | 2 | 05:11:21Z `fee45e2` | 193 |
| 12 / 18 | git38 | 2026-12-12T05:14:37Z | 3 | 05:11:23Z `cb972cf` | 194 |
| 13 / 20 | git45 | 2026-12-12T05:14:41Z | 4 | 05:11:43Z `f9b5843` | 178 |
| 14 / 22 | git33 | 2026-12-12T05:14:46Z | 5 | 05:11:51Z `060ee11` | 175 |
| 15 / 23 | git41 | 2026-12-12T05:14:48Z | 2 | 05:11:54Z `1c48d82` | 174 |
| 16 / 25 | git49 | 2026-12-12T05:14:52Z | 4 | 05:12:04Z `4f6b3fa` | 168 |

Board gaps: min 2, max 11, mean 3.8 s (derived 2026-12-12). Commit->board
lags (n=16): min 168, median 207, mean 199.9, max 259 s — a 91 s band,
not wave31's 9 s band. Git commit order and allocated board order agree
for all 16 (derived) — FIFO held within the allocation. Git16's 208 s is
1 s over the allocated median — queue position, not seat work. The lag
falls in steps (259; 210-208; 207; 194-193; 178-168) exactly where the
git gaps between allocated commits (60 s before git44, 17 s before git37,
20 s before git45, with the 9 non-allocated commits interleaved in the
git run) exceed the compressed board gaps: the board wave compressed a
148 s git run into 57 s, so later commits necessarily show shorter
commit->board lags. The constant-lag reading wave31 supported at 04:12Z
(176-185 s) does not survive this wave; median (207 s vs 179 s) is the
only summary that stayed in the same neighbourhood, and even it moved
+28 s in under an hour on 2026-12-12.

## Findings

1. **Commit->board is a compression artefact, not a constant band.**
   Wave31's allocated commits spanned 44 s and its flips 49 s, so lags
   clustered at 176-185 s. Wave34's allocated commits span 148 s and its
   flips 57 s, so lags spread 168-259 s and decline by step. Quoting
   "git16 took 208 s to land" as seat performance misreads board-batch
   compression as work time — and quoting wave33's tight 124-130 s
   squash->board band (`studies/git5-wave33-landing-1212.md:193-194`) as
   a lander constant would be stale the same way. Report the two spans,
   never the lag alone.
2. **Filed->landed holds near the top of this seat's range; the priced
   leg stays small.** 3342 s total vs 2297 s, 2322 s, 2399 s, 2943 s,
   3388 s on this seat's five earlier recorded lands (46 s under the
   most recent); filed->commit is 3134 s (93.8% of the total) while
   commit->board is 208 s (6.2%). READY->LANDED proper is > 208 s and
   <= 3342 s and its exact value is NIC — the brief's "READY->LANDED
   latency" can only be bounded from this clone, never printed as 208 s.
3. **First-try vs FIX is censored, not negative-proven.** Exactly one
   commit touches each allocated file and the only `git log --grep` hit
   for each allocated row id is that commit (tier M, 16/16 checked
   2026-12-12), and no FIX is stated for git16 in the brief (it notes
   HELP-blocked 7 and git41's separate blocked row as separate rows).
   That is a tier-B negative plus a git-visible single-commit history.
   The hub FIX/SEEN seconds needed for a first-try PASS are NIC.
4. **Refill trigger is again in seconds; the wait is land->probe.**
   Probe 05:20:55Z -> this refill row filed 05:21:07Z (derived) = 12 s,
   fourth measurement of the same shape (wave25: 17 s vs 654 s elapsed
   land->probe; wave28: 17 s vs 165 s; wave31: 11 s vs 331 s; now 12 s
   vs 397 s; descriptive only, n=4). Zero duration remains `>= 0` and
   `<= 397 s` plus the unknown interval to the flip: elapsed is not
   duration.
5. **The 25-run is git-enumerable; the 9 unallocated flips are its
   remainder.** `f4ea304..4f6b3fa` first-parent = 25 commits (tier M),
   matching the brief's 25 flips (tier B) in count, with first git43 =
   first board flip and last git49 = last allocated board flip. Git16 is
   10th of 25 in git order and 6th of 16 allocated in board order — both
   true, on different clocks, and neither may be stated on the other's
   clock.
6. **Neighbour state, cited at freeze only (tier B, brief 2026-12-12):**
   35 READY rows still awaited verdicts; HELP-blocked 7 still blocked
   (git41's blocked row separate from its landed row); git15 re-offered
   todo by site 2026-12-12T05:13:35Z (pause ask stands), its FIX closed
   (main `3adb381`) — evidence only, not touched by this study. None of
   this is re-derived here.

## Sources

| # | Source | Date | Identifier | Age class / used for |
|---|---|---|---|---|
| S1 | This row's brief: subject done 05:14:18Z, wave window 05:13:55-05:14:52Z, 16 allocations, probe 05:20:55Z OPEN=0, neighbour state at freeze | 2026-12-12 | row `t_26121205210787591d` brief (hub, tier B) | tool/data, within 60 d |
| S2 | Predecessor study on this seat (the file the subject row landed): filed->commit->landed chain, 2297 s / 2322 s / 2399 s / 2943 s / 3388 s prior totals, censoring discipline | 2026-12-12 | `studies/git16-wave31-landing-1212.md` at `11a0f53` | tool/data, within 60 d |
| S3 | Measured git replay this round: subject commit `11a0f53` subject/parent/files/blob/ancestry, all 16 allocated commit stamps + lag arithmetic, and the 25-commit run `f4ea304..4f6b3fa` | 2026-12-12 | `git show`/`git log` at HEAD `7b37e40f`, freeze committer 2026-12-12T05:52:54Z | tool/data, within 60 d |
| S4 | Wave33 two-clock cohort study: labelled G/B/D clocks, 124-130 s squash->board band (n=11), READY->LANDED bounding form, separate blocked-row discipline | 2026-12-12 | `studies/git5-wave33-landing-1212.md:88-126,193-194` | tool/data, within 60 d |
| S5 | READY-to-LANDED latency bounds study: READY-wait threshold and why per-row note pairs are required | 2026-12-10 | `studies/ready-to-landed-latency-1210.md:3` | tool/data, within 60 d |
| S6 | Lander wave batching study: batch-drain reading of wave landings | 2026-12-11 | `studies/lander-wave-batching-1210.md:3` | tool/data, within 60 d |
| S7 | Lander proof set: `decide()` newest-READY / sha-prefix / SEEN-in-window / no-later-FIX legs | 2026-12-09 | `superleader/land_gate.py` `decide()` at `2bc5454` (engine 12-09 kit) | tool, within 60 d |
| S8 | Freshness rule applied to S1-S7 (tool 60 d / method 2 y, reference = file Date line) | 2026-12-10 | `tools/study_freshness_check.py:4-8` at `1a4a4c6` | tool, within 60 d |

In-threshold count (S1-S8): 8 dated sources, all within 60 days of
2026-12-12. Interval/gap/lag arithmetic (3134 s, 208 s, 3342 s, 397 s,
12 s, 57 s allocated span, 3.8 s mean board gap, 148 s git run, lag band
168-259 s, median 207 s, mean 199.9 s) was recomputed 2026-12-12 with
stdlib datetime; proven arithmetic, labelled derived, not counted. Hub
note seconds (claim/SEEN/READY/FIX) are NIC wherever graded above.

## Proven math (any age, not counted above)

- Little's law: with one lander serving a batch, a seat's filed->landed
  time is dominated by queue age at batch time; the measurable terms
  here are the 148 s git span, the 57 s board span, and their difference
  appearing as declining commit->board lags — not seat throughput.
- Rule of three: with one wave34 batch (n=16 allocated board flips of
  25), no rate is stated; the 168-259 s lag spread is an observation on
  this batch, not a distribution.

## Ranked conclusion (scored; first = do first)

Criteria (each scored 1-5, 5 best): **CUT** removes minutes from
land->refill or stops a misread queue artefact · **EVID** fits the clocked
evidence above · **COST** cheap to adopt (5 = habit only) · **CHECK**
verifiable from board/git clocks at the next freeze.

| Rank | Rule | CUT | EVID | COST | CHECK | Total |
|---|---|---|---|---|---|---|
| 1 | **Refill on the probe that finds zero, in that same pass.** Priced a fourth time: probe->filed 12 s vs land->probe 397 s elapsed (wave25: 17 s vs 654 s; wave28: 17 s vs 165 s; wave31: 11 s vs 331 s); the wait is detection cadence, not filing. Cohort-wide by construction (16 seats here). | 5 | 5 | 5 | 4 | **19** |
| 2 | **Capture the lander-visible proof at flip time, row-id keyed** (newest READY branch/sha/second, SEEN second, FIX-check, head sha) before the burst branch dies. Without it, rows 2/3/6 above stay NIC for the sixth consecutive land on this seat and first-try can never be proven. | 2 | 5 | 5 | 5 | **17** |
| 3 | **Report commit and board spans separately — (git span, board span, n allocated of N flips), never a lag band alone as a lander constant.** Wave31's 176-185 s band and wave34's 168-259 s spread are the same machine under different span ratios (44/49 s vs 148/57 s); a carried-over constant misprices every seat in the next wave. | 3 | 5 | 5 | 4 | **17** |
| 4 | **State READY->LANDED as a bound when READY is NIC** (`208 s < x <= 3342 s` here), and positions on their own clock ("6th of 16 allocated" board, "10th of 25" git), never mixed. | 1 | 5 | 5 | 4 | **15** |
| 5 | **REJECTED: infer first-try, speed, or causation from lag/position alone.** Lag is compression cadence; FIX absence in clone is a tier-B negative (Finding 3); one seat's six lands cannot carry a fleet law. | 1 | 1 | 2 | 2 | **6** |

**Winner: rule 1 for the action, rule 2 with it for the proof — do 1 first,
ship 2 in the same pass; 3 and 4 as the reading rules, 5 rejected.**
Rules 2 and 3 tie at 17; 2 ranks above 3 because uncaptured hub seconds are
unrecoverable after the wave, while span-separated reading can be applied
retrospectively from git stamps alone.

### First executable step (follow-up builder row)

1. **Red first:** a fixture flip-record asserting the lander emits, per row,
   READY (branch/sha/second), SEEN second, FIX-check result, git commit
   sha/time and hub landed second — and refuses a first-try PASS when any
   leg is absent (Finding 3 censoring). Watch it fail today: no in-tree
   lander record carries hub seconds (`studies/` holds studies, not the
   reporter).
2. **Wire 1+2:** at each probe freeze, file to every zero seat in that pass;
   stamp the flip record above on the row note at flip time.
3. **Verify:** `python3 -m pytest -q` green; at the next freeze, rule 1 is
   proven when probe->filed stays in seconds, rule 3 when reports print
   (git span, board span) re-measured that wave, and rule 2 when
   commit->board separates from READY->landed per row.

## Limits

- Hub note seconds (claim/SEEN/READY/FIX) are NIC in this clone; the
  READY->LANDED leg is bounded (`208 s < x <= 3342 s`), not priced, and
  first-try is a tier-B negative plus a single-commit git history, not a PASS.
- The 9 wave flips outside the 16 allocations have git commits itemised
  (tier M) but board seconds unitemised in the brief; board positions,
  gaps and lags cover the 16 allocated rows only.
- Neighbour-row state (35 READY awaiting verdicts, 7 HELP-blocked, git15
  site re-offer/FIX rows) is brief-relayed at the 05:20:55Z freeze, not
  re-derived.
- One wave, one seat in focus: span/lag boundaries are descriptive of
  2026-12-12, not a lander specification.

## CHECK

```bash
test -s studies/git16-wave34-landing-1212.md && grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git16-wave34-landing-1212.md
python3 tools/study_freshness_check.py studies/git16-wave34-landing-1212.md
git status --porcelain
python3 -m pytest -q
```

prints the dated-line count (>= 5 required; the Sources table alone carries
8 dated rows), freshness exits 0 with no STALE line, status shows only this
file added by this row (plus the pre-existing unstaged harness
`opencode.json` edit, excluded from the commit), and the suite passes with
its count on the READY note.

## Row handoff note

- **Prior work reused:** predecessor study of the subject row itself
  (filed->commit->landed chain, 2297 s / 2322 s / 2399 s / 2943 s / 3388 s
  prior totals, censoring), git5 wave33 study (two-clock cohort method,
  squash->board band, READY bounding form), ready-to-landed latency study
  (READY-wait context), lander wave-batching study, `land_gate.decide()`
  proof set, freshness tool rules. Gap researched: this wave's 16-row
  commit->board spread under span compression (148 s git vs 57 s board),
  git16's 6th-of-16 board / 10th-of-25 git position at 208 s in the
  05:13:55Z-05:14:52Z wave, and the 25-commit run matching the brief's 25.
- **Files:** `studies/git16-wave34-landing-1212.md` (new, this file only).
  No code changed.
- **READY:** branch/sha + CHECK output recorded on the row by the
  supervisor push; the grep count, freshness exit and suite pass count
  are pasted in the row's READY note, not invented here.
