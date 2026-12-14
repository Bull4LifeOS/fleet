# git32 fix-landed-recovery-wave32-1214: FIX->LANDED recovery on the wave-32 cohort (25 commits 2026-12-12T04:24:18Z-04:25:00Z; git32's own row first flip, LANDED 04:26:47Z) — 0/25 landings carry FIX evidence in-clone; the era's evidenced FIX recoveries all closed BEFORE the block

Study date: 2026-12-14

Slug: `git32-fix-landed-recovery-wave32-1214` · Seat: git32 · This row: `t_26121419413441d81d`
(SL-GOAL fill8-cycle439) · Scope: of the burst_lander wave named wave-32 by the fill22
(cycle138) brief — 25 commits 2026-12-12T04:24:18Z-04:25:00Z off base `3adb38101f92`
(2026-12-12T04:14:26Z), 22 allocated seats with hub LANDED seconds
2026-12-12T04:26:47Z-04:27:41Z (tier B) plus 3 unallocated commits (hub seconds NIC) —
which of those landings came back from a FIX, what the recovery path cost, and how much
of the recovery is measurable in-clone when the hub FIX/READY seconds are not. Gap-only
vs the in-flight cycle439 siblings: git2 (refill-claim-latency), git12
(claimed-to-land-cycle-time), git14 (help-escape-resolution-rate), git17
(verdict-cluster-timing), git19 (blocked-seat-recovery), git47 (verdict-ordering), git49
(verdict-cluster) — their allocations are cited, not re-derived. This file owns the FIX
recovery classification of the wave-32 cohort, including the era's evidenced FIX
recoveries that closed in the run-up to the block.

FILES: studies/git32-fix-landed-recovery-wave32-1214.md (new; this file only)

## STUDY note (FIRST-GO, written before the first body line of this row)

- **ASKS:** One new file `studies/git32-fix-landed-recovery-wave32-1214.md` answering the
  fill8-cycle439 git32 allocation: FIX->LANDED recovery on the wave-32 cohort. Done-when:
  question; method (row sets + time fields, bands); results table (n + medians/rates);
  ranked recipe with deciding numbers; limits/unscanned scope; >=5 dated citations; full
  suite green; only this file in the committed diff.
- **BEST:** Extend, do not rebuild. The house method for this exact question is fixed by
  this seat's predecessor studies `studies/git32-fix-landed-recovery-wave27-1214.md` and
  `studies/git32-fix-landed-recovery-wave13-1214.md` (both 2026-12-14): fix the cohort by
  squash commits, decode row ids for filed times, read FIX rounds only from each landing's
  own quoted evidence (tier Mq) or the brief's allocation (tier B), never impute a stamp.
  The wave-32 cohort's own landings are already replayed by the landed sibling studies
  `studies/git32-wave32-firstflip-1212.md` (git32's row) and
  `studies/git49-wave32-landing-1212.md` (full 22-row cohort table), both 2026-12-12 —
  this file re-measures the FIX gauges on the same segment (0/25 quoted round markers,
  one commit per row id, 0 unreachable objects) and adds what none of them classifies:
  the era's evidenced FIX recoveries that closed in the run-up (git43 generation-1 and
  generation-2, git14 round-2, git15 WORKFLOW-PATCH) as the era's recovery price, kept in
  their own census and never pooled into wave-32's 25.
- **DATA:** Measured 2026-12-14 in this worktree at HEAD `0c06987476aad`
  (committer 2026-12-14T20:28:49Z, tier M). Wave-32 segment
  `3adb38101f92..8cf267b4dfc5` = 25 commits, 2026-12-12T04:24:18Z-04:25:00Z (tier M,
  converted from -05:00 stamps). Each of the 25 row ids resolves to exactly one commit in
  all refs; `git fsck --unreachable` = 0 commits; 0/25 landed diffs quote a
  `burst_lander round` marker (all measured 2026-12-14). Hub LANDED seconds for the 22
  allocated rows are tier B (fill22 brief as quoted by the landed wave-32 studies). Per-row
  FIX/re-READY seconds are NIC (`burst/supervisor.py:102-106` `notes_of` drops the event
  `at`). Era recoveries: git14 row `t_2612120048395b90af` landed commit `22575e3c6fb1`
  committer 2026-12-12T02:09:21Z (tier M) with brief-stated FIX 01:39:21Z, re-READY
  02:00:02Z, LANDED 02:12:51Z; git15 row `t_261212021054a428f4` fix commit `405c3d3`
  author 2026-12-12T03:32:21Z / committer 03:33:12Z (tier M), WORKFLOW-PATCH proof
  04:01:19Z and FIX row DONE at fleet main `3adb381` (tier B, quoted by
  `studies/git16-wave31-landing-1212.md:175` and `studies/git19-wave31-landing-1212.md:182`).
- **PLAN:** (1) fix the wave-32 cohort by the segment replay and decode every filed time;
  (2) run the four in-clone FIX gauges over the 25 lands; (3) grade the era's evidenced
  recoveries as their own set with tiers, and reconcile against the priced FIX carriers
  without pooling tiers; (4) table wave-32 legs (filed->commit, commit->hub, clusters);
  (5) score a ranked recipe; (6) checker sub-agent runs the brief CHECK, the freshness
  tool and the full suite; (7) commit only this file.
- **DONE-10/10:** this study exists; brief CHECK dated count >= 5; question + method (row
  sets + time fields + bands) present; results table with n + medians/rates; ranked recipe
  with deciding numbers; limits/unscanned scope stated; freshness exit 0; only this file in
  the committed diff; full suite green with its last line carried on the row.

## Question

For the wave-32 cohort (the 25-commit burst_lander wave of 2026-12-12T04:24:18Z-04:25:00Z
named wave-32 by the fill22/cycle138 brief, 22 allocated seats flipped LANDED
04:26:47Z-04:27:41Z, base `3adb38101f92`), which landings came back from a FIX
(FIX->LANDED recovery), what did each recovery path cost, and how much of the recovery is
measurable in-clone when the hub FIX/READY seconds are not? Which single rule should a lead
apply at the next wave so that a FIX-recovery row is priced correctly and a clean wave is
not misread as a fleet-wide FIX rate?

One-line answer: **0 of the 25 wave-32 landings carry any own-row FIX evidence in this clone
(0/25 quoted round markers; 25/25 row ids resolve to exactly one commit; 0 unreachable
objects; the fill22 brief names no FIX round for any of the 22 allocated rows), and the
wave-32 era's four evidenced FIX recoveries all closed BEFORE the block — the last of them
(git15's WORKFLOW-PATCH row) closed at fleet main `3adb381`, the wave's own base, 592 s
before the first wave-32 commit. DECIDED: price a wave's expected FIX load from its run-up
recovery cluster, never from the wave's own 0/25, and at the first FIX change delivery form
— git14's rebase-append recovery (FIX->LANDED 2010 s, one round) is the era's priced
instance, while identical resubmitters are 0/8 PASS (ranked rule 1).**

## Method

Row sets and time fields (all timestamps UTC; tiers: M = measured in git this run
2026-12-14, Mq = quoted inside a landed diff or landed study, B = brief/hub-relayed,
D = derived by row-id decode or stdlib `datetime` from labelled inputs, NIC = not in clone):

- **Set W32 - the wave-32 cohort (tier M + D + B, n=25).** The 25 commits of segment
  `3adb38101f92..8cf267b4dfc5` (tier M; `git rev-list --count` = 25, 2026-12-12T04:24:18Z
  first `eef03fdcb580`, 04:25:00Z last `8cf267b4dfc5`). 22 rows are allocated seats with
  brief hub LANDED seconds (tier B, 2026-12-12); 3 are unallocated commits (git8 SL-PLAN
  `f3920975ff9d`, git2-wave30 `cf2d564018d6`, git9 SL-PLAN `ab61862c2769`) with hub seconds
  NIC. Time fields: `t(filed)` = row-id decode (tier D), `t(commit)` = git committer
  converted to UTC (tier M), `t(hub LANDED)` = brief allocation (tier B), `t(FIX)` and
  `t(re-READY)` = NIC per row (below). Bands: filing cluster (03:16Z n=4; 03:23Z n=1;
  03:40-41Z n=16; 03:51-53Z n=4); allocated vs unallocated; delivery form (single allocated
  study file vs plan doc). Every rate states its denominator; a band with n < 5 is a count,
  never a headline.
- **Set FIXE - the era's evidenced FIX recoveries (tier M + Mq + B, n=4 lands, all closed
  before the wave-32 block).** git43 generation-1 row `t_261211022222e57a69` (FIX
  2026-12-11T05:09:19Z -> re-READY 05:19:00Z -> LANDED 05:28:13Z, legs 581/553/1134 s,
  quoted by `studies/git43-refix-landing-1212.md` E5 via
  `tests/test_own_refixed_recovery_1210.py:141-147`); git43 generation-2 update row
  `t_261212004851832a99` LANDED 2026-12-12T01:27:34Z (45 s into the 01:26:49Z wave); git14
  round-2 row `t_2612120048395b90af` (filed 00:48:39Z, FIX 01:39:21Z main-conflict,
  re-READY 02:00:02Z sha `fe332e260daa`, landed commit `22575e3c6fb1` 02:09:21Z tier M,
  LANDED 02:12:51Z; legs 3042/1241/769/210/2010 s, quoted by
  `studies/git14-round2-recovery-1212.md` 2026-12-12); git15 WORKFLOW-PATCH row
  `t_261212021054a428f4` (filed 02:10:54Z, paused with a FIX row claimed by engine_helper2
  at the 2026-12-12T03:16:09Z freeze, fix commit `405c3d3` author 03:32:21Z / committer
  03:33:12Z tier M, WORKFLOW-PATCH proof 04:01:19Z, FIX row DONE at fleet main `3adb381`).
- **Set PRICE - priced FIX-recovery cycle times (tier Mq, 2026-12-14; context, never
  pooled with W32).** git47 carrier: FIX->re-READY 911 s (n=4; 308, 581, 1241, 1303),
  re-READY->LANDED 732 s (n=4; 553, 695, 769, 900), FIX->LANDED 1603 s (n=4; 1134, 1208,
  1998, 2010), identical resubmit intervals 1622 s (n=5; 1173-1822). git39 carrier:
  FIX->READY 1274 s (n=13), outside-FILES 548 s (n=6), main-conflict 1597.5 s (n=4). git27
  carrier: FIX->READY 547.5 s, FIX->LANDED 1112.5 s (n=2 timed pairs). git20: round-3
  escalators 5/43, all resubmitters; carrier 31/33 = 93.9% vs study-form 0/9.
- **Set NEAR - the nearest FIX wave (tier Mq, 2026-12-11).** The 2026-12-11 lander FIX
  wave 03:12:28-03:34:39Z drew 39 brief-FIXed rows; 17 fill-tagged recovery commits are
  visible, 9 of them landed inside the FIX window 03:21:54-03:26:08Z, 8 more at
  03:56:36-04:22:18Z (4 explicitly round-3); git23 FIX 03:13:34Z -> round-2 READY
  03:24:14Z (640 s) — all quoted by `studies/fix-wave-triage-1210.md` (2026-12-11).
- **Bands.** FIX evidence: own-row quoted marker vs none (Set W32); recovery form: form
  changed vs identical resubmission (Sets FIXE/PRICE); recovery leg split: builder
  (FIX->re-READY) vs lander (re-READY->LANDED, commit->LANDED).

## Results table (n + medians/rates)

### Set W32 - the wave-32 cohort, re-measured 2026-12-14 (tiers M/D/B)

Filed = row-id decode (D). Commit = committer UTC (M). Lag = hub LANDED (B) - commit (D).
`*` = unallocated commit, hub second NIC, lag n/p.

| Pos | Seat · row | Filed (D) | Commit (M, UTC 2026-12-12) | Filed->commit (D) | Hub LANDED (B) | Lag s (D) | FIX evidence in-clone |
|---|---|---|---|---|---|---|---|
| 1 | git32 · `t_261212034058a4668c` | 03:40:58Z | `eef03fdcb580` 04:24:18Z | 2600 s | 04:26:47Z | 149 | none |
| 2 | git28 · `t_2612120340551d629f` | 03:40:55Z | `8e9677b4184f` 04:24:20Z | 2605 s | 04:26:49Z | 149 | none |
| 3 | git45 · `t_261212031639b09eeb` | 03:16:39Z | `54610a3ac622` 04:24:23Z | 4064 s | 04:26:52Z | 149 | none |
| 4 | git38 · `t_261212034109382733` | 03:41:09Z | `43a710ae7098` 04:24:25Z | 2596 s | 04:26:54Z | 149 | none |
| 5 | git31 · `t_261212032350e26cd6` | 03:23:50Z | `10432f788464` 04:24:27Z | 3637 s | 04:26:57Z | 150 | none |
| 6 | git39 · `t_261212034110b27b45` | 03:41:10Z | `95fc788ee170` 04:24:28Z | 2598 s | 04:26:59Z | 151 | none |
| 7 | git13 · `t_2612120340424554d2` | 03:40:42Z | `dbef623261f5` 04:24:30Z | 2628 s | 04:27:01Z | 151 | none |
| 8 | git43 · `t_261212034114dec1d1` | 03:41:14Z | `cf96fd002011` 04:24:31Z | 2597 s | 04:27:03Z | 152 | none |
| 9 | git49 · `t_261212034117ccb77c` | 03:41:17Z | `ff3039e403dc` 04:24:33Z | 2596 s | 04:27:07Z | 154 | none |
| 10 | git50 · `t_2612120341191072d9` | 03:41:19Z | `4890b430ebe5` 04:24:35Z | 2596 s | 04:27:09Z | 154 | none |
| 11 | git8* · `t_261212035314ef4d4a` | 03:53:14Z | `f3920975ff9d` 04:24:37Z | 1883 s | n/p | n/p | none |
| 12 | git44 · `t_26121203163756b585` | 03:16:37Z | `fad9ff4e5aef` 04:24:38Z | 4081 s | 04:27:14Z | 156 | none |
| 13 | git2* · `t_2612120351486f3969` | 03:51:48Z | `cf2d564018d6` 04:24:40Z | 1972 s | n/p | n/p | none |
| 14 | git9* · `t_261212035314a0cd39` | 03:53:14Z | `ab61862c2769` 04:24:41Z | 1887 s | n/p | n/p | none |
| 15 | git26 · `t_26121203405299e613` | 03:40:52Z | `cad1420e865e` 04:24:43Z | 2631 s | 04:27:20Z | 157 | none |
| 16 | git11 · `t_26121203162220a405` | 03:16:22Z | `9b8a6fe7bcc3` 04:24:45Z | 4103 s | 04:27:22Z | 157 | none |
| 17 | git40 · `t_26121203411262ee7d` | 03:41:12Z | `90e104939f7c` 04:24:46Z | 2614 s | 04:27:25Z | 159 | none |
| 18 | git30 · `t_26121203405700a6ce` | 03:40:57Z | `b08d92ba955b` 04:24:48Z | 2631 s | 04:27:27Z | 159 | none |
| 19 | git27 · `t_261212034054ccbf4f` | 03:40:54Z | `b9cc0787b66a` 04:24:50Z | 2636 s | 04:27:29Z | 159 | none |
| 20 | git46 · `t_26121203411518712e` | 03:41:15Z | `e762be171e6b` 04:24:52Z | 2617 s | 04:27:31Z | 159 | none |
| 21 | git25 · `t_261212034050ff8ec3` | 03:40:50Z | `f1afd6ccb7ca` 04:24:53Z | 2643 s | 04:27:33Z | 160 | none |
| 22 | git35 · `t_2612120341036bbef7` | 03:41:03Z | `3a34c2609f4d` 04:24:55Z | 2632 s | 04:27:35Z | 160 | none |
| 23 | git29 · `t_261212035155d89d48` | 03:51:55Z | `3035305c6ebf` 04:24:56Z | 1981 s | 04:27:37Z | 161 | none |
| 24 | git12 · `t_2612120316244d1f68` | 03:16:24Z | `e3556857f259` 04:24:58Z | 4114 s | 04:27:39Z | 161 | none |
| 25 | git23 · `t_261212034046e95c76` | 03:40:46Z | `8cf267b4dfc5` 04:25:00Z | 2654 s | 04:27:41Z | 161 | none |

### Summary bands (recomputed 2026-12-14; every median over its stated n)

| Band | n | Median | Range | Rate |
|---|---|---|---|---|
| W32 evidenced FIX recoveries | 25 lands | **0** | 0 | **0/25 = 0% (lower bound)** |
| W32 row ids with >1 commit (all refs) | 25 | **0** | 0 | 25/25 exactly one commit |
| W32 unreachable commits (fsck) | clone | **0** | 0 | — |
| W32 filed->commit, 22 allocated | 22 | 2629.5 s | 2596-4114 s | — |
| W32 filed->commit, all 25 | 25 | 2617 s | 1883-4114 s | — |
| W32 commit->hub lag, 22 allocated | 22 | 156.5 s | 149-161 s (rising) | — |
| W32 filed->hub total, 22 allocated | 22 | 2783.5 s | 2142-4275 s | — |
| Filing cluster A (03:16Z: git11/12/44/45) | 4 | 4092 s | 4064-4114 s | — |
| Single 03:23Z (git31) | 1 | 3637 s | — | count |
| Filing cluster B (03:40-41Z) | 16 | 2615.5 s | 2596-2654 s (**58 s spread**) | — |
| Filing cluster C (03:51-53Z) | 4 | 1929.5 s | 1883-1981 s | — |

Deciding numbers:

- **Wave-32 is clean on every in-clone FIX gauge: 0/25.** 0/25 landed diffs quote a
  `burst_lander round` marker; 25/25 row ids resolve to exactly one commit across all
  refs; `git fsck --unreachable` returns 0 commits; and the fill22 brief names no FIX
  round for any of the 22 allocated rows (quoted by `studies/git49-wave32-landing-1212.md`
  E6, `studies/git26-wave32-landing-1212.md` E8, `studies/git23-wave32-lastflip-1212.md`
  evidence row 10, and `studies/git32-wave32-firstflip-1212.md` E9, all 2026-12-12).
- **The era's evidenced FIX recoveries closed before the block, in a 2 h 47 min run-up.**
  git43 generation-2 update LANDED 2026-12-12T01:27:34Z; git12's zero-recovery landing
  LANDED 01:42:47Z (probe 01:49:57Z OPEN=0, 21 seats); git14 round-2 LANDED 02:12:51Z
  (FIX->LANDED 2010 s); git15's WORKFLOW-PATCH proof 04:01:19Z with the FIX row DONE at
  fleet main `3adb381` (in-clone `3adb38101f92` committer 04:14:26Z, tier M) — the wave's
  own segment base, 592 s before the first wave-32 commit (D).
- **git32's own wave-32 landing is first-try on the git gauge and bounded on the hub
  gauge.** Filed 03:40:58Z -> commit `eef03fdcb580` 04:24:18Z (2600 s) -> hub 04:26:47Z
  (149 s) -> total 2749 s; READY->LANDED is bracketed (149, 2749] by the gate shape, never
  a point (predecessor rule, 2026-12-12).
- **The filed->commit spread is a filing-cohort clock, not recovery depth.** 1883-4114 s
  across the wave decomposes into four filing clusters (medians 4092 / 3637 / 2615.5 /
  1929.5 s) with only a 58 s spread inside the 16-row 03:40-41Z cluster — most variance is
  when rows were filed, not how long any builder or recovery took (D).
- **The lag ramp is arithmetic, not a service time.** Lags rise 149 -> 161 s (+12 s)
  because the hub span (54 s) exceeds the git span (42 s); the identity lag-end minus
  lag-start = hub span minus git span holds exactly (firstflip/git49, 2026-12-12). No
  wave-32 number prices recovery.

### Set FIXE - the era's evidenced recoveries (tiers M/Mq/B; the recovery price for the wave-32 era)

| Row | Seat · gen | Filed (D) | FIX (B) | re-READY (B) | Commit (M) | LANDED (B) | FIX->READY | READY->LANDED | FIX->LANDED | commit->LANDED |
|---|---|---|---|---|---|---|---|---|---|---|
| `t_261211022222e57a69` | git43 gen-1 | 2026-12-11T02:22:22Z | 05:09:19Z | 05:19:00Z | n/p (rebase) | 05:28:13Z | 581 s | 553 s | 1134 s | 193 s |
| `t_261212004851832a99` | git43 gen-2 update | 00:48:51Z | none evidenced | — | n/p | 01:27:34Z | — | — | — | 158 s |
| `t_2612120048395b90af` | git14 round-2 | 2026-12-12T00:48:39Z | 01:39:21Z (main-conflict) | 02:00:02Z (sha `fe332e260daa`) | `22575e3c6fb1` 02:09:21Z | 02:12:51Z | 1241 s | 769 s | 2010 s | 210 s |
| `t_261212021054a428f4` | git15 WORKFLOW-PATCH | 2026-12-12T02:10:54Z | <= 03:16:09Z (FIX claimed at freeze, B) | n/p | `405c3d3` author 03:32:21Z / committer 03:33:12Z | proof 04:01:19Z; DONE at fleet main `3adb381` 04:14:26Z | <= 972 s (freeze bound) | n/p | n/p | n/p |

Legs for git14 are quoted from its landed study (2026-12-12): filed->FIX 3042 s, builder
leg FIX->re-READY 1241 s = 61.7% of FIX->LANDED, lander leg READY->LANDED 769 s = 38.3%
(of which the lander replay stamp is 210 s). For git15 the FIX instant is bounded, not
stamped: the 2026-12-12T03:16:09Z freeze already showed the row paused with a FIX row
claimed by engine_helper2 (`studies/git11-wave28-firstflip-1212.md` E11, tier B), and the
fix commit's author stamp is 03:32:21Z (tier M), so FIX->answer <= 972 s on that bound and
<= 4887 s from filing (D).

### Context (not pooled): priced recovery scales and their overlap with Set FIXE

| Measure | n | Median (s) | Range (s) | Source |
|---|---|---|---|---|
| FIX->LANDED, post-FIX passers | 4 | 1603 | 1134-2010 | git47 carrier (2026-12-14) |
| FIX->re-READY, passers | 4 | 911 | 308-1303 | git47 carrier |
| re-READY->LANDED, passers | 4 | 732 | 553-900 | git47 carrier |
| Identical resubmit intervals | 5 | 1622 | 1173-1822 | git47 carrier |
| FIX->READY, overall | 13 | 1274 | — | git39 carrier (2026-12-14) |
| FIX->READY, outside-FILES ground | 6 | 548 | 308-10262 | git39 carrier |
| FIX->READY, main-conflict ground | 4 | 1597.5 | — | git39 carrier |
| FIX->READY / FIX->LANDED, timed pairs | 2 | 547.5 / 1112.5 | 441-1125 s | git27 carrier (2026-12-14) |
| Round-3 escalators (outside-FILES) | 43 events | 5 reached round 3, all resubmitters | carrier 31/33 = 93.9% vs study-form 0/9 | git20 (2026-12-14) |

Overlap stated before use: git14's 1241 s (FIX->re-READY) and 2010 s (FIX->LANDED) and
git43 generation-1's 581 s and 1134 s ARE values inside git47's priced n=4 — the era's
recoveries are already counted there. The two sets are reconciled by citation, never
summed; no wave-32 leg enters any median above.

## Findings

F1. **Wave-32 landed 25/25 rows with zero evidenced FIX recoveries — a clean cohort on
    every in-clone gauge.** 0/25 landed diffs quote a round marker, 25/25 row ids have
    exactly one commit in all refs, 0 unreachable objects exist, and the wave's own brief
    names no FIX round for any allocated row (four independent quotes, 2026-12-12; all
    re-measured 2026-12-14). The recovery share for the cohort is 0/25 = 0% as a lower
    bound, never as a measured fleet FIX rate.
F2. **The era's FIX recoveries are a run-up cluster, not a wave property.** Four evidenced
    recoveries closed between 2026-12-12T01:27:34Z and 04:14:26Z — git43 generation-2
    (LANDED 01:27:34Z), git12 zero-recovery (LANDED 01:42:47Z), git14 round-2 (LANDED
    02:12:51Z, FIX->LANDED 2010 s) and git15 WORKFLOW-PATCH (proof 04:01:19Z, DONE at
    `3adb381`) — and the wave-32 block began 592 s after the last of them, off that very
    base commit. One dated era (2026-12-12 morning), so this is a re-checkable instance,
    not a rate.
F3. **git14's round-2 is the era's fully-graded recovery and it is already inside the
    priced n=4.** Its chain (filed 00:48:39Z -> FIX 01:39:21Z -> re-READY 02:00:02Z ->
    commit 02:09:21Z -> LANDED 02:12:51Z) splits 3042/1241/769/210/2010 s with the builder
    leg at 61.7%; its 1241 s and 2010 s appear verbatim in git47's Set P values, and
    git43 generation-1's 581 s / 1134 s likewise. Citing the priced medians (1603 s n=4;
    1274 s n=13) is the recovery price for this era; re-pooling would double-count.
F4. **git15's recovery is bounded, not stamped, and its brief pairing is topic-level.** The
    FIX instant is <= 2026-12-12T03:16:09Z (freeze, B) against the fix commit's author
    stamp 03:32:21Z (M), so FIX->answer <= 972 s; the brief's "FIX closed on fleet main
    `3adb381`" does not survive row-id pairing — `3adb38101f92` (committer 04:14:26Z, M)
    names row `t_261210102432740d25` (a hygiene sweep), while the FIX row's own commit
    `405c3d3` (author 03:32:21Z) names `t_261212021054a428f4`. `studies/git42-wave34-landing-1212.md`
    E10 flagged the same contradiction (2026-12-12); this study re-measures it.
F5. **git32's own wave-32 landing carries no recovery depth.** Filed 03:40:58Z -> commit
    04:24:18Z (2600 s) -> hub 04:26:47Z (149 s): the 2600 s is cluster-B cohort time (58 s
    spread across the 16 rows filed 03:40:42-03:41:19Z), the 149 s is the batch lag, and
    READY->LANDED stays bracketed (149, 2749]. Nothing in the row measures a FIX round.
F6. **"No FIX evidenced" is not "zero FIX occurred".** Hub FIX/re-READY seconds are NIC per
    row (`burst/supervisor.py:102-106` `notes_of` drops the event `at`), so a hub FIX that
    did not change the landed form is invisible in-clone; the 0/25 line is a lower bound on
    clean landings and on FIX exposure alike, and the 3 unallocated commits' hub seconds
    are NIC (n/p), never borrowed.
F7. **Form change at the first FIX is the only recovery lever with repeat evidence.**
    git14 changed form on a main-conflict FIX (rebase-and-append, landed base preserved)
    and landed on round 2 (FIX->LANDED 2010 s); git43 generation-1 likewise rebased
    (581/553/1134 s). Against it: identical-form resubmissions are 0/8 PASS vs form changes
    7/7 PASS (git47), round-3 escalators are 5/43 and all resubmitters (git20), and this
    seat's own wave-13 identical resubmission paid a third round (`studies/git32-fix-landed-recovery-wave13-1214.md`,
    2026-12-14).

## Ranked recipe (scored; winner first = do first; totals descend by rank)

Criteria: **G** = moves the goal (passing + gain on unseen weeks, C6); **M** = measurable
next wave; **D** = decidable from records today; **C** = cost (5 = smallest); **N** = not
an unchanged repeat (S02). Ties break on G.

| Rank | Rule | G | M | D | C | N | Total /25 |
|---|---|---|---|---|---|---|---|
| 1 | **At the first FIX, change delivery form — never resubmit the identical form.** Deciding numbers: the era's passing recoveries all changed form (git14 rebase-append, FIX->LANDED 2010 s, one round; git43 gen-1 581/553/1134 s), while identical resubmissions are 0/8 PASS vs form changes 7/7 PASS (git47, 2026-12-14) and 5/43 round-3 escalators are all resubmitters (git20, 2026-12-14); this seat's wave-13 identical resubmission paid round 3 (2026-12-14). Falsifiable next wave: an identical resubmission that passes, or a form-change recovery that needs round 3, refutes it. | 5 | 5 | 5 | 4 | 5 | 24 |
| 2 | **Price a wave's expected FIX load from its run-up recovery cluster, never from the wave's own 0/25.** Deciding numbers: four evidenced recoveries closed 2026-12-12T01:27:34Z-04:14:26Z and wave-32 then landed 0/25 FIX-evidenced (hub FIX seconds NIC, so 0/25 is a lower bound); the nearest FIX wave before it drew 39 FIXes on 2026-12-11T03:12:28-03:34:39Z (fix-wave-triage). A clean wave's recovery share measures the wave, not the fleet. | 5 | 4 | 4 | 4 | 5 | 22 |
| 3 | **Quote a recovery as split, tiered legs — filed->FIX, FIX->re-READY, READY->LANDED, commit->LANDED — never one merged number.** Deciding numbers: git14 3042/1241/769/210 s with the builder leg at 61.7% of FIX->LANDED; git43 gen-1 581/553/360/193 s; git15 bounded at <= 972 s FIX->answer. One merged "recovery took 2010 s" credits or blames the wrong seat (git14 study finding 2, 2026-12-12). | 4 | 5 | 5 | 4 | 5 | 23 |
| 4 | **Keep the era's FIX recoveries in their own census — none is a wave-32 landing.** Deciding numbers: git14's row (filed 00:48:39Z) LANDED 02:12:51Z, 2 h 11 m 27 s before the first wave-32 commit; git15's fix commit 03:33:12Z. Counting them inside wave-32 would move n (25 -> 29), the lag ramp (149-161 s over a 42 s git span) and the recovery share (0/25 -> 4/29) at once. | 4 | 4 | 5 | 4 | 4 | 21 |
| 5 | **Export the gate legs with the wave readout: `claimed_at` plus note `at` epochs, row-id keyed.** Deciding numbers: `notes_of` drops the event `at` (`burst/supervisor.py:102-106`), so every era FIX instant is tier B or a bound; git14 lost claim/SEEN/first-READY/FIX-author to NIC and its READY sha object is absent from the clone (2026-12-12). With the export, rules 2-3 become one-line readouts instead of replays. | 4 | 5 | 4 | 3 | 5 | 21 |
| 6 (REJECTED) | **Infer FIX rounds, or rank a recovery, from filed->commit age.** Deciding numbers against: the wave's 1883-4114 s spread is four filing clusters (medians 4092/3637/2615.5/1929.5 s) with a 58 s spread inside one cluster — a filing-cohort clock, not a FIX price; git14's filed->FIX 3042 s and git43 gen-1's 10017 s both ended in one-round recoveries. | 1 | 2 | 5 | 5 | 1 | 14 |

**Winner: rule 1 first — change delivery form at the first FIX.** Rule 2 is the wave-32
addition: a clean cohort's 0/25 must not be read as the fleet's FIX rate when the era's
recoveries closed in the run-up and hub FIX seconds are NIC. Rule 3 keeps the next wave's
recovery timing honest per seat; rule 4 protects both censuses; rule 5 removes the NIC
boundary that forced every bound in this study.

## Limits and unscanned scope

- **Hub FIX/re-READY/LANDED seconds are tier B or NIC per row.** No board database in this
  clone (`.gitignore` excludes `.superleader/`); `notes_of` keeps only `by`+`note` and drops
  the event `at` (`burst/supervisor.py:102-106`, re-read 2026-12-14). Wave-32's hub LANDED
  seconds are the fill22 brief's values as quoted by the landed wave-32 studies, never
  re-measured here; git14's and git15's FIX/READY instants are brief-relayed. No FIX leg is
  interpolated.
- **The run-up cluster is one era, n=4 evidenced recoveries on the morning of 2026-12-12.**
  The "recoveries close before a clean wave" reading (F2) is a single dated instance,
  re-checkable next wave; it is not a rate and not a fleet law.
- **git15's FIX instant is bounded (<= 03:16:09Z, B), not stamped**, and the brief's
  "FIX closed on fleet main `3adb381`" is a topic-level pairing that row-id measurement
  contradicts (F4); the row's orchestrator resume stayed pending engine at the freeze and
  is cited, not judged.
- **Era recovery submissions are not in this clone.** git14's READY sha object
  `fe332e260daa` is absent and its branch ref is gone (2026-12-12 M-negative, quoted); the
  round count for the era rows rests on quoted study text, not reconstructed commits.
- **The 3 unallocated wave-32 commits (git8, git2, git9) have hub seconds NIC**; their
  lags are n/p and no hub stamp is invented for them. The 22-row allocated cohort is the
  only one with brief hub seconds.
- **Overlap with the priced carriers is stated, not pooled.** git14's 1241 s / 2010 s and
  git43 gen-1's 581 s / 1134 s are inside git47's n=4; the medians are cited, never
  re-averaged with wave-32 rows.
- **Sibling overlap, bounded.** git12 owns claimed-to-land cycle time on this cohort, git17
  and git49 own verdict timing inside it, git47 owns verdict ordering, git2 owns refill
  claim latency, git14 and git19 own their blocked-seat facets; prior fills in flight are
  gap-only vs landed rows. This file owns the FIX recovery classification for wave-32 and
  the era's run-up recoveries, and cites those allocations.
- **Blocked rows are cited, not edited.** The brief lists fifteen blocked rows / fourteen
  seats (git1,2,9,10,13,14,16,19,21,24,27,34,40,42 HELP originals) at probe 2026-12-14;
  this study does not re-judge them and does not count them as wave-32 landings.
- **Scoped landed >= 1815 is stated, not scanned** (brief, 2026-12-14); every count above
  is true only at its stated freeze (HEAD `0c06987476aad`, 2026-12-14T20:28:49Z).
- Fleet repo only; this round one study file, no engine/bot code, keys or account ids.

## Sources (dated; reference date 2026-12-14)

Age classes per `tools/study_freshness_check.py`: tool/data within 60 days of 2026-12-14,
method within 2 years; proven math (medians of stated n, `datetime` interval arithmetic)
flagged and excluded from the tally.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's brief (SL-GOAL fill8-cycle439, allocation git32 fix-landed-recovery-wave32): wave-32 seats git2,12,14,17,19,32,47,49 with no git landing since BASE (limit100-verified); probe git claimed16 todo30 blocked15; scoped landed >= 1815 | 2026-12-14 | data (0d) | row set, scope, sibling allocation |
| S2 | Git replay measured this run at HEAD `0c06987476aad` (2026-12-14): segment `3adb38101f92..8cf267b4dfc5` = 25 commits, 2026-12-12T04:24:18Z-04:25:00Z; one commit per each of the 25 row ids across all refs; `git fsck --unreachable` = 0 commits; 0/25 landed diffs quote a round marker; `405c3d3` author 03:32:21Z / committer 03:33:12Z and `3adb38101f92` committer 04:14:26Z both resolve as ancestors of HEAD | 2026-12-14 | tool (git measurement) | W32 table, FIX gauges, git15 commits |
| S3 | `studies/git32-wave32-firstflip-1212.md` (git32's own wave-32 row `t_261212034058a4668c`): chain filed 03:40:58Z -> commit 04:24:18Z -> hub 04:26:47Z, 149-161 s lag ramp, span identity +12 s = 54-42, -05:00 conversion trap, READY block 04:39:18-04:39:35Z, no FIX named for the row | 2026-12-12 | tool (0d) | git32 row legs, lag arithmetic, first-try reading |
| S4 | `studies/git49-wave32-landing-1212.md` (22-row cohort table; E6 first-try quoting the fill22 brief's only FIX mention, the git15 evidence-only line; stage legs 2596/154/2750 s) | 2026-12-12 | tool (0d) | cohort table cross-check, brief FIX quote |
| S5 | `studies/git23-wave32-lastflip-1212.md` and `studies/git26-wave32-landing-1212.md` (evidence rows 10 / E8: brief names no FIX for git23/git26; single-commit history) | 2026-12-12 | tool (0d) | brief FIX quote, cross-seat first-try |
| S6 | `studies/git14-round2-recovery-1212.md` (row `t_2612120048395b90af`: FIX 01:39:21Z main-conflict, re-READY 02:00:02Z, commit `22575e3c6fb1` 02:09:21Z, LANDED 02:12:51Z; legs 3042/1241/769/210/2010 s; READY sha object absent) | 2026-12-12 | tool (0d) | Set FIXE git14 chain, era recovery price |
| S7 | `studies/git43-refix-landing-1212.md` (two-generation FIX chain: gen-1 FIX 2026-12-11T05:09:19Z -> re-READY 05:19:00Z -> LANDED 05:28:13Z, legs 581/553/1134/360/193 s via `tests/test_own_refixed_recovery_1210.py:141-147`; gen-2 LANDED 2026-12-12T01:27:34Z) | 2026-12-12 | tool (0d) | Set FIXE git43 chains |
| S8 | `studies/git16-wave31-landing-1212.md:175` and `studies/git19-wave31-landing-1212.md:182` (brief-relayed: git15 WORKFLOW-PATCH proof landed 2026-12-12T04:01:19Z, FIX row `t_261212021054a428f4` DONE at fleet main `3adb381`, orchestrator resume pending) and `studies/git11-wave28-firstflip-1212.md` E11 (2026-12-12T03:16:09Z freeze: git15 row paused with a FIX row claimed by engine_helper2) | 2026-12-12 | tool (0d) | Set FIXE git15 bounds |
| S9 | `studies/git42-wave34-landing-1212.md` E10 (2026-12-12): brief's `3adb381` pairing to the FIX row does not survive row-id pairing; `3adb38101f92` names row `t_261210102432740d25` | 2026-12-12 | tool (0d) | F4 contradiction, re-measured S2 |
| S10 | `studies/fix-wave-triage-1210.md` (2026-12-11 FIX wave: 39 brief-FIXed rows 03:12:28-03:34:39Z; 17 visible recoveries, 9 in-window 03:21:54-03:26:08Z; git23 FIX->READY 640 s) | 2026-12-11 | tool (0d) | Set NEAR, FIX-wave cadence |
| S11 | `tests/test_git47_post_fix_ready_quality_1214.py` (FIX->re-READY 911 s n=4; re-READY->LANDED 732 s n=4; FIX->LANDED 1603 s n=4; repeats 1622 s n=5; form changes 7/7 PASS vs identical 0/8 PASS) and `tests/test_git39_fix_to_ready_cycle_time_1214.py` (FIX->READY 1274 s n=13; outside-FILES 548 s n=6; main-conflict 1597.5 s n=4) | 2026-12-14 | tool (0d) | Set PRICE medians, form-change rule |
| S12 | `studies/git32-fix-landed-recovery-wave27-1214.md` and `studies/git32-fix-landed-recovery-wave13-1214.md` (this seat's predecessor method and the wave-13 identical-resubmission round-3 instance) and `burst/supervisor.py:102-106` (`notes_of` drops `at`, re-read 2026-12-14) | 2026-12-14 | tool (0d) | method, NIC boundary, rule-1 evidence |

Dated tally: S1-S12 = 12 dated sources inside thresholds at 2026-12-14 (oldest
2026-12-11, 3 days). Proven math (flagged, not counted): medians of stated n and stdlib
`datetime` interval arithmetic; every median/ratio above was recomputed 2026-12-14.

## CHECK

Brief CHECK: `test -f studies/git32-fix-landed-recovery-wave32-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git32-fix-landed-recovery-wave32-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git32-fix-landed-recovery-wave32-1214.md --today 2026-12-14` (expect exit 0, no STALE line).

Scope: the committed diff is only `studies/git32-fix-landed-recovery-wave32-1214.md`,
staged by explicit path; the pre-existing harness `opencode.json` edit is not mine, is not
restored and is never staged.

## FILES

studies/git32-fix-landed-recovery-wave32-1214.md (new, this file only)