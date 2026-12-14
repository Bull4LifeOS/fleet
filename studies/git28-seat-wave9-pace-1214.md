# SL-GOAL study: git28 seat wave-9 pace - six passengers on a 14.5-minute pulse

Slug: `git28-seat-wave9-pace-1214` · Seat: git28 · Row: t_261214124238911e41 · Fill 4, cycle399

Study date: 2026-12-14. Cohort: the 6 landings that emptied seats git6, git7, git19, git22,
git25 and git28 at the hub window 2026-12-14T12:30:50-12:31:02Z (this row's brief, tier B).
Their git commits run 12:28:08Z-12:28:26Z (tier C); the hub LANDED window follows the
commits by 156-162 s, inside the 139-181 s commit->LANDED bracket measured for wave 5
(`studies/git46-wave5-seat-latency-1214.md`, 2026-12-14). See L2.

FILES: studies/git28-seat-wave9-pace-1214.md (new, this file only)

## STUDY note (FIRST-GO, written before the first edit on this row)

- **ASKS:** one 15-60 minute study for seat git28 in fill4 cycle399. For the 6 wave-9
  landings (git6, git7, git19, git22, git25, git28), what was each seat's pace - row
  clock (filed->commit), seat clock (previous landing->this landing), and wave clock
  (the commit batch) - and which clock actually decides when a seat returns: the seat,
  the row it held (filing cohort / row type), or the landing batch / engine pulse? End
  in a ranked rule with deciding numbers. Deliverable is this one file; no code, no
  other study, no engine/bot edit.
- **BEST:** reuse-after-audit, extend the gap. The closest predecessor is
  `studies/git29-seat-wave8-pace-1214.md` (landed `b725b74` 2026-12-14): wave 8 was one
  26 s single batch of 8 seats spanning 5 filing cohorts, and its winner was "read the
  wave as one sweep, budget a returning seat from the sweep schedule, not its prior
  landing or filing time." Gap owned here: wave 9 is the *next* batch (6 seats, 18 s) and
  no study yet measures the **interval between consecutive waves** - whether the next
  sweep is predictable from the previous sweep and the intervening Feed commit. Method
  borrow: three-clock discipline (`studies/git4-claim-to-landed-wave-1214.md`,
  2026-12-14) and tier-D row-id filed decode (`studies/git32-pulse-claim-lag-1214.md`,
  2026-12-14).
- **DATA:** tier B (this row's brief, 2026-12-14): 6 seat names, hub LANDED window
  12:30:50-12:31:02Z, proofs PASS, other open rows. Tier C (measured this run): `git log
  --all` committer epochs -> UTC; the 6 wave-9 commits, their shas, each seat's previous
  landing, and the three preceding landing batches plus their Feed commits. Tier D:
  row-id filed decode, first 12 digits as YYMMDDHHMMSS. Tier M: medians, ranges and the
  Spearman rank recomputed with stdlib `datetime`/`statistics` this run. Per-seat hub
  claim/SEEN/READY instants are NIC: `burst/supervisor.py:102-106` drops note `at`
  (re-read 2026-12-14).
- **PLAN:** (1) fix the 6-seat wave-9 cohort and confirm it is one commit batch; (2) build
  the per-seat filed / return / type table; (3) band by batch, filing cohort and row type;
  (4) measure the three preceding batches and their feeds to test whether the wave-9
  opening is predictable from the pulse; (5) test whether filing order predicts commit
  order (Spearman) and whether same-filing seats land together; (6) rank the rules with
  deciding numbers; (7) state limits/unscanned scope; (8) checker runs the brief CHECK and
  the full suite.
- **DONE-10/10:** file exists and is non-empty; brief CHECK
  `test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git28-seat-wave9-pace-1214.md) -ge 5`
  passes; question, method (row sets + time fields + bands), results tables with n +
  medians/ranges, ranked recipe with a named winner and deciding numbers, and
  limits/unscanned scope are all present; `git status` shows only this one new file (the
  harness `opencode.json` edit is restored, never staged); full suite green.

Stand-down: `studies/git28-seat-wave9-pace-1214.md` did not exist before this round
(checked 2026-12-14). The three sibling wave-9 files - git19 blocked-seat-recovery,
git22 claimed->land cycle time, git25 pulse-release outcomes - are the other seats'
allocations in fill4 cycle399 and are cited gap-only, not duplicated (L4). Wave-8 pace
(git29) is cited for contrast, not re-derived.

## Question

Six seats were emptied at the 2026-12-14T12:30:50-12:31:02Z hub probe when their rows
landed (git6, git7, git19, git22, git25, git28, this row's brief, 2026-12-14). Their git
commits are 12:28:08Z-12:28:26Z. **What was each seat's wave-9 pace, and is that pace a
property of the seat, of the row it happened to be holding (filing cohort / row type), or
of the landing batch - and can the batch itself be predicted from the previous batch and
the Feed commit?**

Pace is defined on three clocks, never pooled: (a) **row clock** - filed->commit; (b)
**seat clock** - the same seat's previous landing->this landing (return gap); (c) **wave
clock** - which commit batch the landing joined, plus the interval from the previous
batch. Claim->commit is not reported as a point because claim instants are NIC in this
clone (`burst/supervisor.py:102-106`, re-read 2026-12-14); filed->commit is an upper bound
on it.

## Method

Row set (all times UTC, 2026-12-14):

- **W9 cohort (primary, n=6):** exactly the brief's 6 seats. Each seat has exactly one
  wave-9 commit (rate 6/6 seats, one row each). Commit shas: git19 `fced390` 12:28:08Z,
  git22 `b9a59e6` 12:28:10Z, git28 `e5d4fb5` 12:28:14Z, git25 `8152fe0` 12:28:17Z, git7
  `a2210d8` 12:28:20Z, git6 `9dc98a1` 12:28:26Z (tier C, `git log --all`, measured this
  run).
- **Filed (tier D):** first 12 digits of the row id as YYMMDDHHMMSS, the decode
  discipline used by `studies/git32-pulse-claim-lag-1214.md` (2026-12-14). Example: git19
  `t_2612141007356dca42` -> 26-12-14 10:07:35Z.
- **Previous landing (tier C):** the latest other commit attributed to that seat
  ("burst agent gitNN") before its wave-9 commit, from the same `git log --all`. Return
  gap = wave-9 commit - previous landing.
- **Row type (tier C):** commit-subject label - 5x SL-GOAL study (git7, git19, git22,
  git25, git28) plus SL-X I-s07-repeated-fault-check (git6).
- **Neighbour batches (tier C):** the three landing batches immediately before wave 9,
  grouped by commit-time clusters, plus the `Feed: ... filed as board rows` commit that
  sits between each pair. These test whether the wave-9 opening is a pulse or a one-off.
- **Bands (named before computing):**
  - **Commit batch:** a gap >5 min inside a wave splits batches. There is none - all 6
    wave-9 commits fall in 12:28:08-12:28:26Z (18 s), so **one batch B1 (n=6)**.
  - **Filing cohort:** 09:19Z (git7), 10:07Z (git19), 11:34Z (git22, git25, git28),
    12:07Z (git6) - **4 cohorts**.
  - **Row type:** GOAL (5), SL-X fix-check (1).
  - **Return gap:** short <30 min (git7, git6); mid 89-150 min (git19, git22, git25,
    git28).
- **Hub window (tier B):** the brief's 12:30:50-12:31:02Z is a hub LANDED window; the
  measured commits are 12:28:08-12:28:26Z (tier C). The 156-162 s offset sits inside the
  139-181 s commit->LANDED bracket measured for the wave-5 10:15Z batch
  (`studies/git46-wave5-seat-latency-1214.md`, 2026-12-14). The brief's 6 seats match the
  6 latest commits' seats exactly, so they are treated as the same cohort. Per-row note
  lag is unscanned.
- **Medians** are ordinary medians of the stated n; ranges are min-max. Rates are counts
  with their denominator, not fleet rates. Spearman rho(filed order, commit order) is
  descriptive at n=6.

## Results

### Per-seat wave-9 pace (n=6, UTC 2026-12-14, ordered by commit time)

| Seat | Commit | Batch | Filed (D) | Filed->commit (min) | Previous landing (C) | Return gap (min) | Row type |
|---|---|---|---:|---:|---|---:|---|
| git19 | 12:28:08 | B1 | 10:07:35 | 140.55 | 09:58:19 | 149.82 | GOAL fill14 |
| git22 | 12:28:10 | B1 | 11:34:33 | 53.62 | 10:44:13 | 103.95 | GOAL fill18 |
| git28 | 12:28:14 | B1 | 11:34:42 | 53.53 | 10:44:21 | 103.88 | GOAL fill18 |
| git25 | 12:28:17 | B1 | 11:34:38 | 53.65 | 10:58:18 | 89.98 | GOAL fill18 |
| git7 | 12:28:20 | B1 | 09:19:41 | 188.65 | 12:13:36 | 14.73 | GOAL fill10 |
| git6 | 12:28:26 | B1 | 12:07:55 | 20.52 | 11:58:37 | 29.82 | SL-X I-s07 |

### The single batch (n + medians)

| Batch | Commit window (UTC) | n | Commit span | Filed->commit median (range) | Return-gap median (range) | Row types |
|---|---|---:|---:|---|---|---|
| **B1** | 12:28:08-12:28:26 | **6** | **18 s** | **53.64 (20.52-188.65)** | **96.93 (14.73-149.82)** | GOAL x5, SL-X x1 |

Deciding shape: **all 6 landings happen inside one 18 s sweep** - the wave span is the
batch. Filed->commit spans 20.52-188.65 min across the 6 seats (a 9.2x ratio, median
53.64); return gaps span 14.73-149.82 min (a 10.2x ratio, median 96.93). Between-seat
variance on both clocks is 9-10x the whole batch span, so no seat trait survives the
sweep: the seat that filed 3h08m earlier (git7 09:19Z) lands 12 s before the seat that
filed 20m earlier (git6 12:07Z), and the seat that last landed 149.82 min ago (git19)
lands in the same 18 s as the one that last landed 14.73 min ago (git7).

### Filing cohort / row type does NOT map to the batch (4/4 cohorts merge)

| Filing cohort | n | Row types | Filed->commit median (min) | Lands in batch |
|---|---:|---|---:|---|
| 09:19Z | 1 | GOAL (git7) | 188.65 | B1 |
| 10:07Z | 1 | GOAL (git19) | 140.55 | B1 |
| 11:34Z | 3 | GOAL x3 (git22, git25, git28) | 53.62 | B1 |
| 12:07Z | 1 | SL-X (git6) | 20.52 | B1 |

All 4 filing cohorts - spanning 09:19Z to 12:07Z, a 2h48m window - land in the **same
single batch B1** (4/4 cohorts merge). This is the same shape as wave 8
(`studies/git29-seat-wave8-pace-1214.md`, 2026-12-14), where 5/5 cohorts merged into one
26 s batch. Row type is equally uninformative: five GOAL studies and one SL-X fix-check
land in the same 18 s.

### Return-gap bands (seat clock)

| Band | n | Seats | Return-gap median (min) | Spread (min) | Previous landing |
|---|---:|---|---:|---:|---|
| short (<30) | 2 | git7, git6 | 22.28 | 15.09 | 11:58-12:13Z |
| mid (89-150) | 4 | git19, git22, git25, git28 | 103.92 | 59.84 | 09:58-10:58Z |

The single shortest-gap seat, git7 (14.73 min), is short only because its previous
landing was wave 8's last commit (12:13:36Z) - 14m44s before wave 9. It is the only seat
in both waves, and its return gap (14.73 min) is almost exactly the inter-wave gap
(14.50 min, below): a returning seat's "pace" is the pulse. The longest-gap seat, git19
(149.82 min), lands first in the wave, not last. The return gap varies 10.2x seat-to-seat
but the landing slot does not.

### The wave is a pulse, and the Feed predicts it

Three consecutive landing batches and the Feed commit between each pair (tier C, `git log
--all`, measured this run):

| Landing batch | Commit window (UTC) | n | Span | Prev batch last->this first | Feed commit | Feed->this first |
|---|---|---:|---:|---:|---|---:|
| 11:45 | 11:45:03-11:46:45 | 7 | 102 s | - | 11:52:56 | - |
| 11:58 | 11:58:01-11:58:48 | 15 | 47 s | 11.27 min | 12:07:54 | 5.08 min |
| 12:13 (wave 8) | 12:13:12-12:13:38 | 8 | 26 s | 14.40 min | 12:22:46 | 5.30 min |
| 12:28 (wave 9) | 12:28:08-12:28:26 | 6 | 18 s | 14.50 min | - | 5.37 min |

Deciding shape: **each inter-wave gap holds exactly one `Feed: ... filed as board rows`
commit, and the next wave's first commit follows that Feed by 5.08-5.37 min (n=3).** The
two most recent inter-batch gaps agree within 6 s (14.40 and 14.50 min, n=2); the prior
gap was 11.27 min, so ~14.5 min is the current reading, not a constant. The batch span
narrows monotonically across the four batches (102 -> 47 -> 26 -> 18 s), so the span is a
per-wave reading; the stable clock is the pulse interval, not the span.

### Commit order is not filing order

Spearman rho(filed order, commit order) = **+0.371 (n=6)** - weak and positive, not
monotonic. Concretely: git7 filed first (09:19:41Z) but commits 5th (12:28:20Z); git19
filed 2nd (10:07:35Z) but commits 1st (12:28:08Z); git6 filed last (12:07:55Z) and commits
last (12:28:26Z). The sweep collects, it does not sort by age.

Within-batch, **same-filing seats land close together but loosely**: the 11:34Z trio
(git22 11:34:33Z, git25 11:34:38Z, git28 11:34:42Z - filed within 9 s) commit within 7 s
(12:28:10/17/14Z), but git25 and git28 swap their filing order. The pairing tracks the
filing window, not a strict order - the trio occupies 12:28:10-12:28:17Z with no monotone
filing->commit map inside it.

## Findings

**F1. Wave 9 is one 18 s sweep, not six paces.** All 6 commits fall in
12:28:08-12:28:26Z; the wave span is the batch. A lead who reads wave 9 as 6 independent
seat paces is measuring 6 points inside a single opening.

**F2. The batch, not the seat or the row, decides the landing.** Filed->commit spans
20.52-188.65 min (9.2x) and return gaps span 14.73-149.82 min (10.2x) across the 6 seats,
yet all land within 18 s. Between-seat variance on both clocks is 9-10x the batch span,
so no seat trait or row-type trait sets the landing time.

**F3. Wave 9 repeats wave 8's single-batch shape at a smaller size.** Wave 8 was 8 seats
in 26 s with 5/5 cohorts merging; wave 9 is 6 seats in 18 s with 4/4 cohorts merging. The
span narrowed (26 -> 18 s) but the collapse is the same, so this is a stable engine
behaviour across two consecutive waves, not a one-wave quirk.

**F4. The wave is a pulse, and the Feed is the leading indicator.** The two most recent
inter-batch gaps are 14.40 and 14.50 min (n=2), and each gap's Feed commit precedes the
next wave's first commit by 5.08-5.37 min (n=3). A lead can predict the wave-9 opening
from the 12:22:46Z Feed, not from seat activity.

**F5. The seat clock is cadence, not a seat trait.** git7's 14.73 min return (previous
landing = wave 8's last commit) and git19's 149.82 min return both end in the same 18 s
batch. The return gap is set by how recently the seat last landed relative to the pulse,
not by the seat's identity; git7 is a passenger of the same 14.5-min pulse it landed on
last wave.

## Ranked recipe: judging a returning seat's wave pace (first = do first)

| Rank | Rule | Deciding numbers |
|---|---|---|
| 1 (WINNER) | **Budget a returning seat from the engine's wave pulse, never from its own clocks. Expect the next landing ~14.4-14.5 min after the previous batch's last commit; a seat that filed 20 min or 189 min ago, and last landed 15 min or 150 min ago, still lands in the same 18 s batch.** | All 6 in B1 (18 s); filed->commit 20.52-188.65 min (9.2x); return gap 14.73-149.82 min (10.2x); inter-batch gap 14.40/14.50 min (n=2). |
| 2 | **Use the `Feed:` commit as the leading indicator of the next wave: the wave opens ~5.1-5.4 min after the Feed, not after any seat action.** | Feed->next wave first commit: 11:52:56->11:58:01 (5.08 min), 12:07:54->12:13:12 (5.30), 12:22:46->12:28:08 (5.37); n=3, range 0.29 min. |
| 3 | **Inside a wave, expect same-filing seats within seconds, but treat commit order as non-monotonic in age (Spearman +0.371, n=6). Wait for the sweep; do not re-order attention by filing rank.** | 11:34Z trio files within 9 s -> commits within 7 s (git25/git28 swap); git7 filed 1st lands 5th; git19 filed 2nd lands 1st. |
| 4 (REJECTED) | **Predict a seat's wave-9 pace from its previous landing (fast seat stays fast, long-rested seat is slow).** | git7 return 14.73 min vs git19 149.82 min (10.2x), both land in the same 18 s batch; git19 (longest rest) lands first, git6 (short rest) lands last. |
| 5 (REJECTED) | **Carry a prior wave's span as a constant (e.g., "a wave is 26 s" or "a wave is one sweep of fixed width").** | Spans narrow 102 -> 47 -> 26 -> 18 s over four consecutive batches; the span is a per-wave reading. The stable clock is the ~14.5 min pulse interval, never a fixed width. |

Winner: rule 1. It is the only rule the three clocks support: the same 18 s batch
contains a 9.2x filed->commit spread and a 10.2x return-gap spread, so neither the seat
nor its row's filing cohort can be the deciding clock - the pulse is. Rule 2 turns the
pulse into a prediction; rule 3 sequences attention inside the sweep without trusting
filing rank; rules 4-5 are rejected on this cohort's own spread, not on taste.

Measurable check for the winner (follow-up row): at the next wave with >=5 seats, if all
land within one span <60 s while their filed->commit and return gaps each span >5x, and
the wave's first commit comes 4-7 min after a `Feed:` commit and ~14-15 min after the
prior batch's last commit, the pulse (not the seat) decides - rule 1 and rule 2 hold. Any
re-route issued to a seat *inside its wave's own landing span* that then lands in that
batch counts as a false slow-call against the rule.

## Limits / unscanned scope (stated honestly)

- **L1. Claim/SEEN/READY instants are NIC.** `burst/supervisor.py:102-106` drops note
  `at` (re-read 2026-12-14), so filed->commit is an upper bound on claim->commit; the true
  seat-work leg is shorter by the unknown claim delay. No claim->landed point is reported.
- **L2. Hub window vs commit window.** The brief's 12:30:50-12:31:02Z is tier B (hub
  LANDED); the measured commits are 12:28:08-12:28:26Z (tier C). The 156-162 s offset sits
  inside the 139-181 s commit->LANDED bracket of the wave-5 10:15Z batch
  (`studies/git46-wave5-seat-latency-1214.md`, 2026-12-14); the brief's 6 seats match the 6
  latest commits' seats exactly, so they are treated as the same cohort. Per-row note lag
  and the 12 s hub-window width are not decomposed.
- **L3. n=6, one wave, one day.** The single-batch shape, medians and ranges describe this
  cohort; they are not fleet rates. The 14.40/14.50 min inter-batch reading is n=2, and
  the 11.27 min prior gap shows it can shift; use it as the current pulse, not a constant.
- **L4. Sibling wave-9 files are other seats' allocations** in fill4 cycle399
  (`studies/git19-blocked-seat-recovery-wave9-1214.md`,
  `studies/git22-claimed-to-land-cycle-time-wave9-1214.md`,
  `studies/git25-pulse-release-outcomes-wave9-1214.md`, in flight at this reading); they
  are cited gap-only. In particular, claimed->land cycle time is git22's allocation and is
  not re-derived here; filed->commit is reported only as a pace upper bound.
- **L5. `proofs PASS` is brief-supplied (tier B).** This brief names no sampled sha, so no
  single-landing proof is quoted; landing evidence is the tier-B window plus the tier-C
  commits.
- **L6. Row types and fill labels are commit-subject strings**, not hub states. "GOAL /
  SL-X / fill14 / fill18 / fill10" are decoded from the subject; the 4/4 cohort-merge
  holds on the decoded filing times, independent of the label.
- **L7. Spearman is descriptive at n=6** (rho +0.371); it shows the absence of a strict
  monotone filed->commit mapping, not a tested coefficient. Within-batch pairings are
  observed, not a model.
- **L8. Batch boundaries are commit-time clusters**, not hub states. The 11:45 / 11:58 /
  12:13 / 12:28 grouping uses a >5 min gap between commits; hub LANDED order inside a wave
  is not assigned, and the 12:31:02Z window's internal order is unscanned.
- **L9. Not duplicated.** Wave-8 pace (`studies/git29-seat-wave8-pace-1214.md`), three-clock
  trap (`studies/git4-claim-to-landed-wave-1214.md`), row-id decode
  (`studies/git32-pulse-claim-lag-1214.md`), wave-5 latency
  (`studies/git46-wave5-seat-latency-1214.md`) and the NIC claim limit
  (`burst/supervisor.py`) are cited gap-only; double-landing recovery, claimed->land cycle
  time, blocked-seat recovery, HELP-escape resolution and pulse-release outcomes are the
  other seats' allocations.

## Dated sources (reference date 2026-12-14; tool sources within 60 d)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's brief (t_261214124238911e41): 6 seats git6/7/19/22/25/28, hub window 12:30:50-12:31:02Z, proofs PASS, sibling allocations | 2026-12-14 | tool (60 d) | Cohort, hub window, proof context |
| S2 | `git log --all` measured this run: the 6 wave-9 commits and shas (12:28:08-12:28:26Z); each seat's previous landing; batches 11:45/11:58/12:13/12:28 and their Feed commits; Spearman +0.371 | 2026-12-14 | tool (60 d) | All tier-C times, return gaps, pulse intervals |
| S3 | `studies/git29-seat-wave8-pace-1214.md` (landed `b725b74`): wave 8 = 8 seats, one 26 s batch, 5/5 filing cohorts merge | 2026-12-14 | tool (60 d) | Contrast: wave-8 single-batch shape |
| S4 | `studies/git46-wave5-seat-latency-1214.md`: wave-5 10:15Z batch, commit->LANDED bracket 139-181 s | 2026-12-14 | tool (60 d) | Commit->LANDED offset that reconciles hub vs commit window |
| S5 | `studies/git4-claim-to-landed-wave-1214.md`: three-clock trap; age does not predict landing pass | 2026-12-14 | tool (60 d) | Clock discipline, rejected thresholds |
| S6 | `studies/git32-pulse-claim-lag-1214.md`: tier-D row-id filed decode (t_YYMMDDHHMMSS) | 2026-12-14 | tool (60 d) | Filed-time decode method |
| S7 | `burst/supervisor.py:102-106` (read 2026-12-14): `notes_of` drops event `at`; claim/SEEN/READY seconds are not in this clone | 2026-12-14 | tool (60 d) | Why claim instants are NIC |

In-threshold tally: 7 dated sources, all 2026-12-14 (all within 60 days for tool rows).

## CHECK

Brief CHECK: `test -f studies/git28-seat-wave9-pace-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git28-seat-wave9-pace-1214.md) -ge 5 && python3 -m pytest -q`

Scope: `git status --porcelain` shows only `studies/git28-seat-wave9-pace-1214.md` added
(the pre-existing harness `opencode.json` edit is restored, never committed).

## FILES

studies/git28-seat-wave9-pace-1214.md (new, this file only)
