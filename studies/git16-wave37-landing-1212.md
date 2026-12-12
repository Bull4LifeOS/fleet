# Wave-37 landing at 06:19:42Z: git16 fill16b row — 357 s commit-to-board, 16th of 23 allocated in a compressed 348 s git run over a 129 s board wave

Slug: `git16-wave37-landing-1212` · Date: 2026-12-12 · Seat: git16 ·
Subject row: t_26121205210787591d (done 2026-12-12T06:19:42Z, this brief) ·
This row: t_261212062327dc852a (SL-GOAL fill23b, cycle149 replacements)

FILES: studies/git16-wave37-landing-1212.md (new; nothing else changed by this row)

## STUDY note (5 parts, before any edit, per FIRST-GO)

- **ASKS:** From this row's brief: the burst_lander landed 25+ git rows on
  2026-12-12 (done_at 2026-12-12T06:18:08Z-06:20:17Z checker-counted), zeroing
  twenty-three seats (leader probe 2026-12-12T06:23:03Z: OPEN=0 each). Audit
  git16's landed row `t_26121205210787591d` (done 2026-12-12T06:19:42Z): note
  chain (claim/SEEN/mirror -> READY at/by/sha -> LANDED note sha/at),
  READY->LANDED latency, first-try or FIX-rounds, brief-404/mirror lag if
  any, then >=5 dated sources + ranked conclusion. One new studies file only.
  Stand-down first (Done-when 0): checked 2026-12-12 in this checkout —
  `studies/git16-wave37-landing-1212.md` absent, `studies/*wave37*` = 0 files,
  slug free. Red check before writing: the brief CHECK grep on the absent
  file exited 2 (No such file or directory), as expected for a missing
  deliverable.
- **BEST:** Extend, do not rebuild: the subject row itself landed
  `studies/git16-wave34-landing-1212.md` (2026-12-12, commit `bef123b`), and
  the two-clock cohort method is in `studies/git5-wave33-landing-1212.md`
  (2026-12-12). Add only what neither measures: whether wave37's board flips
  keep any stable commit->board band (wave34 already refuted a constant at
  168-259 s), git16's position in the 25-commit git run, and the
  probe->refill leg for a fifth time.
- **DATA:** Measured 2026-12-12 in this worktree at HEAD
  `406e28280acdd68a4f510f0145e637b0b03983a1` (committer
  2026-12-12T06:53:20Z, converted from -05:00): subject commit
  `bef123b5d8d6e934596bb6f789ccb0baaea146f7` (committer
  2026-12-12T06:13:45Z) is single-parent (`3d2b15e83c83`), names git16 + the
  subject row id, adds exactly `studies/git16-wave34-landing-1212.md`
  (323 insertions), is an ancestor of HEAD and of `main` (both at
  `406e2828` at measurement), and its blob is identical at HEAD (blob
  `482a4f96fa6b` both sides). The 25 first-parent commits
  `efb463ecee18..1bea9e646745` (2026-12-12T06:09:55Z-06:15:43Z) contain the
  23 allocated rows plus 2 unallocated (git3 and git6 SL-PLAN round-32 rows).
  Hub seconds below are tier B (brief-stated); hub note seconds are not in
  this clone (`.gitignore` excludes `.superleader/`).
  `tools/test_study_door.py` does not exist in this checkout (only
  `tools/study_freshness_check.py`), so per in-tree precedent this note ships
  inside the deliverable.
- **PLAN:** (1) stand-down check + predecessor read; (2) replay the subject
  commit and grade every chain leg M (git/code) vs B (brief/hub) vs NIC
  (not in clone); (3) recompute all intervals with stdlib datetime and label
  them derived; (4) tabulate the 23 allocated board seconds, every allocated
  commit->board lag, and the full 25-commit git run; (5) >=5 dated sources;
  (6) ranked conclusion, first = do first.
- **DONE-10/10:** file exists non-empty; brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git16-wave37-landing-1212.md`
  prints >=5; evidence table (row ids + timestamps + LANDED sha) and ranked
  conclusion (first = do first) present; freshness tool exit 0; full suite
  green with pass count; committed diff shows only this studies file (the
  pre-existing harness `opencode.json` edit predates this row, is left
  unstaged, and follows in-tree precedent in being excluded from the commit).

## Question

What does git16's seventh recorded land of the same seat-study lineage
(filed->landed 2297 s, 2322 s, 2399 s, 2943 s, 3388 s, 3342 s, now 3515 s)
price that the first six did not — in particular, is its 357 s between git
commit stamp (2026-12-12T06:13:45Z) and hub flip (2026-12-12T06:19:42Z) a
property of git16, or the same span-compression artefact wave34 measured,
now at a wider git span (348 s) compressed into a 129 s board wave?

Freeze times, stated once: hub wave 2026-12-12T06:18:08Z-06:20:17Z (129 s,
23 allocated flips enumerated in this brief, tier B; brief says 25+ rows
checker-counted); subject git committer stamp 2026-12-12T06:13:45Z (tier M,
converted from -05:00); leader probe 2026-12-12T06:23:03Z (tier B); this
replay at HEAD `406e2828` on 2026-12-12, repo freeze committer stamp
2026-12-12T06:53:20Z.

## Evidence boundary (read before the tables)

- **In this clone (tier M):** the landed commit, its subject/parent/tree,
  its ancestry to HEAD and `main`, blob identity at HEAD, and the full
  25-commit first-parent run `efb463e..1bea9e6` — replayed 2026-12-12.
- **From this brief only (tier B):** every hub second (LANDED flips, the
  06:23:03Z probe, neighbour-row state at freeze: ~26 claimed git rows
  remain post-wave on a READY-no-verdict pre-wave snapshot, HELP-blocked 7
  still blocked, git15 row todo re-offered with its FIX closed on main
  `3adb381` and orchestrator resume pending, evidence only). The 2
  unallocated commits in the 25-run (git3, git6 SL-PLAN) have git stamps
  itemised (tier M) but board seconds are not in the brief and are not
  reconstructed here. Positions are stated of the 23 allocated (board) or
  of the 25 (git), never mixed.
- **Not in clone (NIC):** subject-row claim/SEEN/mirror, READY at/by, and
  any FIX note seconds. `.gitignore` excludes `.superleader/`, so no board
  DB is readable here. No interior note timestamp is invented anywhere
  below; legs that need one are censored, not estimated. No brief-404 or
  mirror-lag leg is stated in the brief for the subject row (the brief-404
  note covers other fill16b/fill5b rows; this row's brief was readable), so
  none is priced.

## Evidence table — subject row note chain, graded per leg

Tiers: M = measured in git/code this round (2026-12-12); B = brief/hub-stated
2026-12-12, not re-measurable in clone; NIC = not in clone.

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| 1 | Row filed `t_26121205210787591d` | 2026-12-12T05:21:07Z (derived from row id, carrier pattern; same derivation as predecessor `studies/git16-wave34-landing-1212.md:120`) | M-derived | Filing clock of the subject row into the free git16 seat | Who claimed it or when (row 2) |
| 2 | Claim / SEEN / mirror note | second not in clone | NIC (rule: M, `superleader/land_gate.py` `decide()`) | Required gate input shape only | That a checker/leader saw the work, or at what second |
| 3 | READY note (`READY <branch> <sha>`) | second/by not in clone; sha corroborated by row 4 | NIC (form: M, `land_gate.py` `decide()`) | Nothing alone in clone | Its own occurrence/second; the landed commit only corroborates that a matching sha existed to land |
| 4 | Landed commit `bef123b5d8d6`, subject names git16 + subject row id, 1 file (`studies/git16-wave34-landing-1212.md`, 323 insertions), single parent `3d2b15e83c83` | committer 2026-12-12T06:13:45Z | M | Squash equivalence (below); the subject work landed as exactly its allocated file; 17th of the 25 first-parent commits in the run | Any hub note said READY/SEEN — git carries no notes |
| 5 | Hub LANDED flip for the subject row | 2026-12-12T06:19:42Z | B | Wave position (table below); apparent lag vs row 4 is 357 s (derived M+B) | Git identity — pairing rests on the row id in the commit subject, never on clock proximity |
| 6 | No FIX after the newest READY (K05) | no FIX stated for git16 in brief or git; second NIC | B-negative (rule: M, `land_gate.py` `decide()`) | "None stated" only — the brief names HELP-blocked rows (7) and git13/git28 separate blocked rows, not git16 | A per-row first-try PASS: hub FIX seconds are NIC, so first-try is unprovable from this clone |
| 7 | Squash equivalence verdict | replayed 2026-12-12 at HEAD `406e2828` | M | Subject names seat+row; 1 file; ancestor of HEAD and `main`; blob at commit == at HEAD (`482a4f96fa6b`, diff 0 lines); single parent; only commit ever touching its file (`git log --all` on it = `bef123b` alone); the only `git log --grep` hit for the subject row id | The hub LANDED second (row 5) |

Read strictly: rows 4 and 7 are PASS-ID for the subject. Rows 2, 3, 6
(first-try leg) are NIC as occurrences in this clone. Row 5 is the only
landing-second evidence and it is tier B. Any sentence of the form "the
lander saw SEEN at HH:MM:SS" for this row would invent a timestamp; this
study does not write one.

## Chain timeline and intervals (derived 2026-12-12, stdlib datetime)

| Leg | Clocks (UTC) | Interval (computed) | Quality |
|---|---|---|---|
| Filed -> git commit | 2026-12-12T05:21:07Z (derived) -> 06:13:45Z (`bef123b`) | **3158 s (52m38s)** | Derived filed; measured commit; contains all interior work |
| Git commit -> board landed | 06:13:45Z -> 06:19:42Z | **357 s (5m57s)** | Measured commit; landed tier B — priced leg, and a **lower bound** on READY->landed (READY precedes the commit in this workflow, its second is NIC) |
| Filed -> landed | 05:21:07Z -> 06:19:42Z | **3515 s (58m35s)** | Cf. this seat's prior lands: 2297 s, 2322 s, 2399 s, 2943 s, 3388 s, 3342 s (`studies/git16-wave34-landing-1212.md:118`) — new seat maximum, 127 s over the previous high; filed->commit is 89.8% of the total |
| Landed -> probe zero | 06:19:42Z -> 06:23:03Z | **201 s (3m21s) elapsed** | Both tier B; proves zero at probe freeze, **not** a zero duration |
| Probe -> refill filed | 06:23:03Z -> 06:23:27Z (this row id `t_261212062327dc852a`, derived) | **24 s** | Derived refill clock; the probe trigger priced end-to-end (wave25: 17 s, wave28: 17 s, wave31: 11 s, wave34: 12 s, now 24 s; n=5, no law claimed) |
| Wave position (allocated) | wave open 06:18:08Z <- git16 06:19:42Z -> allocated close 06:20:17Z | **94 s in; 16th of 23 allocated; 35 s before allocated close** | Tier B seconds; never "16th of 25" on the board clock (2 flips unitemised) |
| Wave position (git) | run open 06:09:55Z <- git16 06:13:45Z -> run close 06:15:43Z | **230 s in; 17th of 25 commits; 118 s before run close** | Tier M stamps (table below) |

## Wave structure — the 25-commit git run, and the 23 allocated board flips

The 25 first-parent commits `efb463e..1bea9e6` (tier M, 2026-12-12) are the
brief's "25+ landed" by count and subject: 23 allocated to this fill23b
cohort plus 2 others (git3 SL-PLAN round-32 areas I at 06:11:33Z, git6
SL-PLAN round-32 areas E F at 06:15:23Z). Git run span
2026-12-12T06:09:55Z-06:15:43Z = **348 s**; the 23 allocated board flips
span 2026-12-12T06:18:08Z-06:20:17Z = **129 s** (tier B).

| Pos (of 23 board / of 23 git-alloc) | Seat | LANDED (B) | Gap from prev board (s) | Git commit (M, UTC) | Commit->board lag (s) |
|---|---|---|---|---|---|
| 1 / 1 | git2 | 2026-12-12T06:18:08Z | — | 06:09:55Z `efb463e` | 493 |
| 2 / 2 | git4 | 2026-12-12T06:18:14Z | 6 | 06:10:16Z `1dc31de` | 478 |
| 3 / 3 | git1 | 2026-12-12T06:18:21Z | 7 | 06:10:40Z `b3fad8b` | 461 |
| 4 / 4 | git5 | 2026-12-12T06:18:25Z | 4 | 06:11:06Z `3b9cfcc` | 439 |
| 5 / 5 | git7 | 2026-12-12T06:18:42Z | 17 | 06:12:04Z `204c045` | 398 |
| 6 / 6 | git33 | 2026-12-12T06:18:50Z | 8 | 06:12:15Z `6d693c9` | 395 |
| 7 / 7 | git20 | 2026-12-12T06:18:55Z | 5 | 06:12:21Z `3089598` | 394 |
| 8 / 8 | git32 | 2026-12-12T06:18:58Z | 3 | 06:12:26Z `b3bd1a6` | 392 |
| 9 / 9 | git26 | 2026-12-12T06:19:02Z | 4 | 06:12:39Z `ef4e625` | 383 |
| 10 / 10 | git28 | 2026-12-12T06:19:08Z | 6 | 06:12:45Z `b0fa3ec` | 383 |
| 11 / 11 | git13 | 2026-12-12T06:19:13Z | 5 | 06:12:55Z `8c4b27b` | 378 |
| 12 / 12 | git22 | 2026-12-12T06:19:19Z | 6 | 06:13:11Z `18fd2f1` | 368 |
| 13 / 13 | git12 | 2026-12-12T06:19:27Z | 8 | 06:13:24Z `eea772f` | 363 |
| 14 / 14 | git14 | 2026-12-12T06:19:31Z | 4 | 06:13:31Z `00f91f0` | 360 |
| 15 / 15 | git36 | 2026-12-12T06:19:36Z | 5 | 06:13:38Z `3d2b15e` | 358 |
| 16 / 16 | **git16 (subject)** | **2026-12-12T06:19:42Z** | **6** | **06:13:45Z `bef123b`** | **357** |
| 17 / 17 | git19 | 2026-12-12T06:19:46Z | 4 | 06:13:53Z `ef202ab` | 353 |
| 18 / 18 | git37 | 2026-12-12T06:19:51Z | 5 | 06:14:03Z `9d9e926` | 348 |
| 19 / 19 | git17 | 2026-12-12T06:19:54Z | 3 | 06:14:25Z `9c95806` | 329 |
| 20 / 20 | git34 | 2026-12-12T06:19:58Z | 4 | 06:15:02Z `c07b04c` | 296 |
| 21 / 21 | git23 | 2026-12-12T06:20:06Z | 8 | 06:15:12Z `57ae91f` | 294 |
| 22 / 22 | git39 | 2026-12-12T06:20:15Z | 9 | 06:15:35Z `3cf525b` | 280 |
| 23 / 23 | git40 | 2026-12-12T06:20:17Z | 2 | 06:15:43Z `1bea9e6` | 274 |

Board gaps: min 2, max 17, mean 5.9 s (derived 2026-12-12). Commit->board
lags (n=23): min 274, median 368, mean 372.8, max 493 s — a 219 s band,
strictly decreasing in board order. Git commit order and allocated board
order agree for all 23 (derived) — FIFO held within the allocation. Git16's
357 s is 11 s under the allocated median — queue position, not seat work.
The lag falls monotonically because board gaps (mean 5.9 s) are smaller
than the git gaps they follow (allocated git span 348 s over 22 gaps,
mean 15.8 s): the board wave compressed a 348 s git run into 129 s, so
later commits necessarily show shorter commit->board lags. Neither
wave34's 168-259 s spread nor wave33's 124-130 s band survives this wave
as a constant; this wave37 median (368 s) is +161 s over wave34's (207 s)
under an hour later on 2026-12-12, with the git span doing the moving
(348 s vs 148 s) while the board span only doubled (129 s vs 57 s).

## Findings

1. **Commit->board is a compression artefact, not a constant band —
   third refutation.** Wave31's band was 176-185 s, wave33's 124-130 s,
   wave34's 168-259 s, now wave37's 274-493 s (median 368 s). Each wave's
   lag spread is explained by its own two spans: (44 s git, 49 s board),
   (148 s git, 57 s board), (348 s git, 129 s board). Quoting "git16 took
   357 s to land" as seat performance misreads board-batch compression as
   work time. Report the two spans, never the lag alone.
2. **Filed->landed sets a new seat maximum; the priced leg stays
   secondary.** 3515 s total vs 2297 s, 2322 s, 2399 s, 2943 s, 3388 s,
   3342 s on this seat's six earlier recorded lands (127 s over the
   previous high); filed->commit is 3158 s (89.8% of the total) while
   commit->board is 357 s (10.2%). READY->LANDED proper is > 357 s and
   <= 3515 s and its exact value is NIC — the brief's "READY->LANDED
   latency" can only be bounded from this clone, never printed as 357 s.
3. **First-try vs FIX is censored, not negative-proven.** Exactly one
   commit touches each allocated file and the only `git log --grep` hit
   for each allocated row id is that commit (tier M, 23/23 checked
   2026-12-12), and no FIX is stated for git16 in the brief (it notes
   HELP-blocked 7 and the separate git13/git28 blocked rows). That is a
   tier-B negative plus a git-visible single-commit history. The hub
   FIX/SEEN seconds needed for a first-try PASS are NIC.
4. **Refill trigger is again in seconds; the wait is land->probe.**
   Probe 06:23:03Z -> this refill row filed 06:23:27Z (derived) = 24 s,
   fifth measurement of the same shape (wave25: 17 s vs 654 s elapsed
   land->probe; wave28: 17 s vs 165 s; wave31: 11 s vs 331 s; wave34: 12 s
   vs 397 s; now 24 s vs 201 s; descriptive only, n=5). Zero duration
   remains `>= 0` and `<= 201 s` plus the unknown interval to the flip:
   elapsed is not duration.
5. **The 25-run is git-enumerable; the 2 unallocated flips are its
   interior remainder.** `efb463e..1bea9e6` first-parent = 25 commits
   (tier M), matching the brief's 25+ flips (tier B) in count, with first
   git2 = first board flip (brief: FIRST flip counted) and last git40 =
   last allocated board flip. Git16 is 17th of 25 in git order and 16th
   of 23 allocated in board order — both true, on different clocks, and
   neither may be stated on the other's clock.
6. **Neighbour state, cited at freeze only (tier B, brief 2026-12-12):**
   ~26 claimed git rows remain post-wave (READY-no-verdict pre-wave
   snapshot, cited at the freeze); HELP-blocked 7 still blocked (git13's
   and git28's blocked rows separate from their landed rows; none named
   for git16); git15 row todo re-offered, its FIX closed (main `3adb381`),
   orchestrator resume pending engine — evidence only, not touched by this
   study. None of this is re-derived here.

## Sources

| # | Source | Date | Identifier | Age class / used for |
|---|---|---|---|---|
| S1 | This row's brief: subject done 06:19:42Z, wave window 06:18:08-06:20:17Z, 23 allocations, probe 06:23:03Z OPEN=0, neighbour state at freeze | 2026-12-12 | row `t_261212062327dc852a` brief (hub, tier B) | tool/data, within 60 d |
| S2 | Predecessor study on this seat (the file the subject row landed): filed->commit->landed chain, 2297 s / 2322 s / 2399 s / 2943 s / 3388 s / 3342 s prior totals, censoring discipline | 2026-12-12 | `studies/git16-wave34-landing-1212.md` at `bef123b` | tool/data, within 60 d |
| S3 | Measured git replay this round: subject commit `bef123b` subject/parent/files/blob/ancestry, all 23 allocated commit stamps + lag arithmetic, and the 25-commit run `efb463e..1bea9e6` | 2026-12-12 | `git show`/`git log` at HEAD `406e2828`, freeze committer 2026-12-12T06:53:20Z | tool/data, within 60 d |
| S4 | Wave33 two-clock cohort study: labelled G/B/D clocks, 124-130 s squash->board band (n=11), READY->LANDED bounding form, separate blocked-row discipline | 2026-12-12 | `studies/git5-wave33-landing-1212.md:1-15` | tool/data, within 60 d |
| S5 | READY-to-LANDED latency bounds study: READY-wait threshold and why per-row note pairs are required | 2026-12-10 | `studies/ready-to-landed-latency-1210.md:3` | tool/data, within 60 d |
| S6 | Lander wave batching study: batch-drain reading of wave landings | 2026-12-11 | `studies/lander-wave-batching-1210.md:3` | tool/data, within 60 d |
| S7 | Lander proof set: `decide()` newest-READY / sha-prefix / SEEN-in-window / no-later-FIX legs | 2026-12-12 | `superleader/land_gate.py:110-159` `decide()` | tool, within 60 d |
| S8 | Freshness rule applied to S1-S7 (tool 60 d / method 2 y, reference = file Date line) | 2026-12-12 | `tools/study_freshness_check.py:4-8,30` | tool, within 60 d |

In-threshold count (S1-S8): 8 dated sources, all within 60 days of
2026-12-12. Interval/gap/lag arithmetic (3158 s, 357 s, 3515 s, 201 s,
24 s, 129 s allocated span, 5.9 s mean board gap, 348 s git run, lag band
274-493 s, median 368 s, mean 372.8 s) was recomputed 2026-12-12 with
stdlib datetime; proven arithmetic, labelled derived, not counted. Hub
note seconds (claim/SEEN/READY/FIX) are NIC wherever graded above.

## Proven math (any age, not counted above)

- Little's law: with one lander serving a batch, a seat's filed->landed
  time is dominated by queue age at batch time; the measurable terms
  here are the 348 s git span, the 129 s board span, and their difference
  appearing as declining commit->board lags — not seat throughput.
- Rule of three: with one wave37 batch (n=23 allocated board flips of
  25), no rate is stated; the 274-493 s lag spread is an observation on
  this batch, not a distribution.

## Ranked conclusion (scored; first = do first)

Criteria (each scored 1-5, 5 best): **CUT** removes minutes from
land->refill or stops a misread queue artefact · **EVID** fits the clocked
evidence above · **COST** cheap to adopt (5 = habit only) · **CHECK**
verifiable from board/git clocks at the next freeze.

| Rank | Rule | CUT | EVID | COST | CHECK | Total |
|---|---|---|---|---|---|---|
| 1 | **Refill on the probe that finds zero, in that same pass.** Priced a fifth time: probe->filed 24 s vs land->probe 201 s elapsed (wave34: 12 s vs 397 s; wave31: 11 s vs 331 s); the wait is detection cadence, not filing. Cohort-wide by construction (23 seats here). | 5 | 5 | 5 | 4 | **19** |
| 2 | **Capture the lander-visible proof at flip time, row-id keyed** (newest READY branch/sha/second, SEEN second, FIX-check, head sha) before the burst branch dies. Without it, rows 2/3/6 above stay NIC for the seventh consecutive land on this seat and first-try can never be proven. | 2 | 5 | 5 | 5 | **17** |
| 3 | **Report commit and board spans separately — (git span, board span, n allocated of N flips), never a lag band alone as a lander constant.** Wave34's 168-259 s band and wave37's 274-493 s spread are the same machine under different span ratios (148/57 s vs 348/129 s); a carried-over constant misprices every seat in the next wave. | 3 | 5 | 5 | 4 | **17** |
| 4 | **State READY->LANDED as a bound when READY is NIC** (`357 s < x <= 3515 s` here), and positions on their own clock ("16th of 23 allocated" board, "17th of 25" git), never mixed. | 1 | 5 | 5 | 4 | **15** |
| 5 | **REJECTED: infer first-try, speed, or causation from lag/position alone.** Lag is compression cadence; FIX absence in clone is a tier-B negative (Finding 3); one seat's seven lands cannot carry a fleet law. | 1 | 1 | 2 | 2 | **6** |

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
  READY->LANDED leg is bounded (`357 s < x <= 3515 s`), not priced, and
  first-try is a tier-B negative plus a single-commit git history, not a PASS.
- The 2 wave flips outside the 23 allocations have git commits itemised
  (tier M) but board seconds unitemised in the brief; board positions,
  gaps and lags cover the 23 allocated rows only.
- Neighbour-row state (~26 claimed git rows post-wave, 7 HELP-blocked,
  git15 site re-offer/FIX rows) is brief-relayed at the 06:23:03Z freeze,
  not re-derived.
- One wave, one seat in focus: span/lag boundaries are descriptive of
  2026-12-12, not a lander specification.

## CHECK

```bash
test -s studies/git16-wave37-landing-1212.md && grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git16-wave37-landing-1212.md
python3 tools/study_freshness_check.py studies/git16-wave37-landing-1212.md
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
  / 3342 s prior totals, censoring), git5 wave33 study (two-clock cohort
  method, squash->board band, READY bounding form), ready-to-landed
  latency study (READY-wait context), lander wave-batching study,
  `land_gate.decide()` proof set, freshness tool rules. Gap researched:
  this wave's 23-row commit->board spread under span compression (348 s
  git vs 129 s board), git16's 16th-of-23 board / 17th-of-25 git position
  at 357 s in the 06:18:08Z-06:20:17Z wave, and the 25-commit run matching
  the brief's 25+.
- **Files:** `studies/git16-wave37-landing-1212.md` (new, this file only).
  No code changed.
- **READY:** branch/sha + CHECK output recorded on the row by the
  supervisor push; the grep count, freshness exit and suite pass count
  are pasted in the row's READY note, not invented here.
