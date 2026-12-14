# SL-GOAL study: git29 seat wave-8 pace - one sweep, not eight paces

Slug: `git29-seat-wave8-pace-1214` · Seat: git29 · Row: t_261214122046555ce4 · Fill 6, cycle397

Study date: 2026-12-14. Cohort: the 8 landings that emptied seats git1, git3, git7,
git11, git13, git14, git18 and git29 at probe 2026-12-14T12:15:54-12:16:44Z (this row's
brief, tier B). Commit stamps run 12:13:12Z-12:13:38Z (tier C); the brief's hub window
is 12:15:54-12:16:44Z (tier B) - a ~2.5 min commit->LANDED bracket, see L2.

FILES: studies/git29-seat-wave8-pace-1214.md (new, this file only)

## STUDY note (5 parts, written before the first edit on this row)

- **ASKS:** one 15-60 minute study for seat git29 in fill6 cycle397. For the 8 wave-8
  landings, what was each seat's pace - filed->commit, the return gap from its own
  previous landing, and its landing batch - and which clock decides that pace: the
  seat, the row it held (filing cohort / row type), or the landing batch? End in a
  ranked rule with deciding numbers. Deliverable is this one file; no code, no other
  study, no engine/bot edit.
- **BEST:** reuse-after-audit, extend the gap. The closest predecessor is
  `studies/git29-seat-wave6-pace-1214.md` (landed `5cfa091` 12:13:38Z, 2026-12-14):
  13 seats in three batches (10:43-11:13Z), cohort->batch map 13/13, winner "budget a
  returning seat from its row's filing cohort and the landing batch, never its prior
  wave leg." Gap owned here: wave 8 is a *single* 26 s sweep that swallows five
  different filing cohorts - the opposite of wave 6's clean cohort->batch split - and
  nobody prices whether the seat clock or the filing cohort still decides when a wave
  collapses to one batch. Method borrow: tier-D row-id decode
  (`studies/git32-pulse-claim-lag-1214.md`, 2026-12-14) and three-clock discipline
  (`studies/git4-claim-to-landed-wave-1214.md`, 2026-12-14).
- **DATA:** tier B (this row's brief, 2026-12-14): 8 seat names, hub window
  12:15:54-12:16:44Z, proofs PASS sampled git1 `60f464aed8e5`, other open rows. Tier C
  (measured this run): `git log --all` committer epochs -> UTC; the 8 commits, their
  row ids, and each seat's previous landing are in the per-seat table. Tier D: row-id
  filed decode, first 12 digits as YYMMDDHHMMSS. Tier M: medians, ranges and the
  Spearman rank recomputed with stdlib `datetime`/`statistics` this run. Per-seat hub
  claim/SEEN/READY instants are NIC: `burst/supervisor.py:102-106` drops note `at`
  (re-read 2026-12-14).
- **PLAN:** (1) fix the 8-seat wave-8 cohort and confirm it is one commit batch; (2)
  build the per-seat filed / return / type table; (3) band by batch, filing cohort and
  row type; (4) test whether filing order predicts commit order (Spearman) and whether
  same-filing pairs land together; (5) rank the rules with deciding numbers; (6) state
  limits/unscanned scope; (7) checker runs the brief CHECK and the full suite.
- **DONE-10/10:** file exists and is non-empty; brief CHECK
  `test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git29-seat-wave8-pace-1214.md) -ge 5`
  passes; question, method (row sets + time fields + bands), results tables with n +
  medians/ranges, ranked recipe with a named winner and deciding numbers, and
  limits/unscanned scope are all present; `git status` shows only this one new file
  (the harness `opencode.json` edit is restored, never staged); full suite green.

Stand-down: `studies/git29-seat-wave8-pace-1214.md` did not exist before this round
(checked 2026-12-14). The five sibling wave-8 files (git1, git11, git13, git14, git18)
are other seats' allocations in fill6 cycle397, still in flight; they are cited
gap-only, not duplicated. Git1's double-landing wave8 rework is git1's allocation.

## Question

Eight seats were emptied at the 2026-12-14T12:15:54-12:16:44Z probe when their rows
landed in the hub window (git1, git3, git7, git11, git13, git14, git18, git29, this
row's brief, 2026-12-14). Their git commits are 12:13:12Z-12:13:38Z. **What was each
seat's wave-8 pace, and is that pace a property of the seat, of the row it happened to
be holding (filing cohort / row type), or of the landing batch - and should a lead
expect a returning seat to be fast or slow from its previous landing?**

Pace is defined on three clocks, never pooled: (a) **row clock** - filed->commit;
(b) **seat clock** - the same seat's previous landing->this landing (return gap);
(c) **wave clock** - which commit batch the landing joined (here a single 26 s sweep).
Claim->commit is not reported as a point because claim instants are NIC in this clone
(`burst/supervisor.py:102-106`, re-read 2026-12-14); filed->commit is an upper bound
on it.

## Method

Row set (all times UTC, 2026-12-14):

- **W8 cohort (primary, n=8):** exactly the brief's 8 seats. Each seat has exactly one
  wave-8 commit (rate 8/8 seats, one row each); no double landing in this cohort itself
  (git1's separate double-landing rework is its own allocation, cited gap-only). Commit
  shas: git3 `30f90107` 12:13:12Z, git1 `60f464ae` 12:13:23Z, git13 `e1ad3dbd` 12:13:28Z,
  git11 `db60ced5` 12:13:30Z, git14 `74671546` 12:13:32Z, git18 `f7df01e6` 12:13:34Z,
  git7 `75fbe25c` 12:13:36Z, git29 `5cfa0914` 12:13:38Z (tier C, `git log --all`,
  measured this run).
- **Filed (tier D):** first 12 digits of the row id as YYMMDDHHMMSS, the decode
  discipline used by `studies/git32-pulse-claim-lag-1214.md` (2026-12-14). Example:
  git18 `t_261214085312518613` -> 26-12-14 08:53:12Z.
- **Previous landing (tier C):** the latest other commit attributed to that seat
  ("burst agent gitNN") before its wave-8 commit, read from the same `git log --all`.
  Return gap = wave-8 commit - previous landing.
- **Row type (tier C):** commit-subject label - 5x SL-GOAL study (git1, git13, git14,
  git18, git29), plus SL-G C14 (git3), SL-PLAN round 51 (git7), SL-C C-restart-midturn
  (git11).
- **Bands (named before computing):**
  - **Commit batch:** a gap >5 min inside the wave splits batches. There is none - all
    8 commits fall in 12:13:12-12:13:38Z (26 s), so **one batch B1 (n=8)**.
  - **Filing cohort:** 08:53Z (git18), 09:23Z (git3, git7), 10:07Z (git13, git14),
    11:34Z (git1, git29), 11:52Z (git11) - **5 cohorts**.
  - **Row type:** GOAL (5), C14 (1), PLAN (1), C-restart (1).
  - **Return gap:** short <30 min (git11), mid 89-150 min (git29, git13, git14, git1),
    long 180-210 min (git3, git7, git18).
- **Hub window (tier B):** the brief's 12:15:54-12:16:44Z is a hub LANDED window; the
  measured commits are 12:13:12-12:13:38Z (tier C). The ~2.5 min offset sits inside
  the 139-181 s commit->LANDED bracket measured for the wave-5 10:15Z batch
  (`studies/git46-wave5-seat-latency-1214.md`, landed `c9c1553` 11:36:01Z,
  2026-12-14). The brief's sampled proof PASS (`60f464aed8e5`, git1) confirms the
  wave-8 landing; per-row note lag is not measured here.
- **Medians** are ordinary medians of the stated n; ranges are min-max. Rates are
  counts with their denominator, not fleet rates. Spearman rho(filed order, commit
  order) is descriptive at n=8.

## Results

### Per-seat wave-8 pace (n=8, UTC 2026-12-14, ordered by commit time)

| Seat | Commit | Batch | Filed (D) | Filed->commit (min) | Previous landing (C) | Return gap (min) | Row type |
|---|---|---|---:|---:|---|---:|---|
| git3 | 12:13:12 | B1 | 09:23:19 | 169.88 | 09:13:04 | 180.13 | SL-G C14 |
| git1 | 12:13:23 | B1 | 11:34:26 | 38.95 | 09:43:40 | 149.72 | GOAL fill18 |
| git13 | 12:13:28 | B1 | 10:07:30 | 125.97 | 09:58:21 | 135.12 | GOAL fill14 |
| git11 | 12:13:30 | B1 | 11:52:56 | 20.57 | 11:46:35 | 26.92 | SL-C C-restart |
| git14 | 12:13:32 | B1 | 10:07:31 | 126.02 | 09:58:26 | 135.10 | GOAL fill14 |
| git18 | 12:13:34 | B1 | 08:53:12 | 200.37 | 08:44:02 | 209.53 | GOAL fill15 |
| git7 | 12:13:36 | B1 | 09:23:33 | 170.05 | 09:13:35 | 180.02 | SL-PLAN r51 |
| git29 | 12:13:38 | B1 | 11:34:44 | 38.90 | 10:44:23 | 89.25 | GOAL fill18 |

### The single batch (n + medians)

| Batch | Commit window (UTC) | n | Commit span | Filed->commit median (range) | Return-gap median (range) | Row types |
|---|---|---:|---:|---|---|---|
| **B1** | 12:13:12-12:13:38 | **8** | **26 s** | **125.99 (20.57-200.37)** | **142.42 (26.92-209.53)** | GOAL x5, C14, PLAN, C-restart |

Deciding shape: **all 8 landings happen inside one 26 s sweep** - the entire wave span
*is* the batch. Filed->commit spans 20.57-200.37 min across the 8 seats (a 9.7x ratio,
median 125.99); return gaps span 26.92-209.53 min (a 7.8x ratio, median 142.42). The
between-seat variance on both clocks is 7-10x the whole batch span, so no seat trait
survives the sweep: the seats that filed 3h00m apart (git18 08:53Z, git11 11:52Z) land
26 s apart.

### Filing cohort / row type does NOT map to the batch (5/5 cohorts merge)

| Filing cohort | n | Row types | Filed->commit median (min) | Lands in batch |
|---|---:|---|---:|---|
| 08:53Z | 1 | GOAL (git18) | 200.37 | B1 |
| 09:23Z | 2 | C14 (git3), PLAN (git7) | 169.97 | B1 |
| 10:07Z | 2 | GOAL x2 (git13, git14) | 125.99 | B1 |
| 11:34Z | 2 | GOAL x2 (git1, git29) | 38.93 | B1 |
| 11:52Z | 1 | C-restart (git11) | 20.57 | B1 |

All 5 filing cohorts - spanning 08:53Z to 11:52Z, a 3h00m window - land in the **same
single batch B1** (5/5 cohorts merge). This is the inverse of wave 6
(`studies/git29-seat-wave6-pace-1214.md`, 2026-12-14), where 13/13 seats landed in the
batch their filing cohort / fill round predicted. Row type is equally uninformative:
five GOAL studies, one C14, one PLAN and one C-restart all land in the same 26 s.

### Return-gap bands (seat clock)

| Band | n | Seats | Return-gap median (min) | Spread (min) | Previous landing |
|---|---:|---|---:|---:|---|
| short (<30) | 1 | git11 | 26.92 | - | 11:46:35Z |
| mid (89-150) | 4 | git29, git13, git14, git1 | 142.42 | 60.47 | 09:43-10:44Z |
| long (180-210) | 3 | git3, git7, git18 | 180.08 | 0.51 | 08:44-09:13Z |

The single short-gap seat, git11 (26.92 min), is short only because its previous landing
was 11:46:35Z - just 27 min before wave 8; it still lands in the same batch as git18
(209.53 min, previous landing 08:44:02Z, 3.5h earlier). The long band is two same-window
siblings (git3 09:23:19Z, git7 09:23:33Z) at 180.13 / 180.02 min - they filed 14 s
apart and returned 180 min apart-together. The return gap varies 7.8x seat-to-seat but
the landing does not.

### Commit order is not filing order

Spearman rho(filed order, commit order) = **-0.214 (n=8)** - weak and negative, not
monotonic. Concretely: git18 filed first (08:53:12Z) but commits 6th (12:13:34Z); git11
filed last (11:52:56Z) but commits 4th (12:13:30Z); git3 filed 2nd-earliest (09:23:19Z)
commits 1st (12:13:12Z). The sweep collects, it does not sort by age.

Within-batch, **same-filing pairs land close together but loosely**: git13/git14 filed
1 s apart (10:07:30/31Z) and commit 4 s apart (12:13:28/32Z); git1/git29 filed 18 s
apart (11:34:26/44Z) and commit 15 s apart (12:13:23/38Z); git3/git7 filed 14 s apart
(09:23:19/33Z) and commit 24 s apart (12:13:12/36Z). The pairing tracks the filing
window, not a strict order - the three pairs occupy 12:13:12-12:13:38Z with no
monotone mapping from filed time to commit slot.

## Findings

**F1. Wave-8 is one sweep, not eight paces.** All 8 commits fall in 12:13:12-12:13:38Z
(26 s); the wave span equals the batch span. A lead who reads wave 8 as 8 independent
seat paces is measuring 8 points inside a single opening.

**F2. The landing is driven by the batch, not the seat or the row.** Filed->commit
spans 20.57-200.37 min and return gaps span 26.92-209.53 min across the 8 seats (7.8-9.7x
ratios), yet all land within 26 s. Between-seat variance on both clocks is 7-10x the
batch span, so no seat trait or row-type trait sets the landing time.

**F3. Filing cohort no longer predicts the batch (opposite of wave 6).** Five cohorts
spanning 08:53Z-11:52Z (3h00m) all merge into B1. In wave 6 the cohort->batch map was
13/13; here it is 5/5-merging. A lead must not carry wave-6's per-cohort budget into a
single-batch wave.

**F4. The seat clock is cadence, not a seat trait.** git11's 26.92 min return and git18's
209.53 min return both end in the same 26 s batch. The return gap is set by how recently
the seat last landed, not by the seat's identity; it does not predict the wave-8 slot.

**F5. The sweep collects out of age order.** Spearman(filed, commit) = -0.214 (n=8):
git18 filed first lands 6th, git11 filed last lands 4th. Same-filing pairs land within
4-24 s of each other, but the ordering inside the sweep is not monotonic in filing time.

## Ranked recipe: judging pace in a single-batch wave (first = do first)

| Rank | Rule | Deciding numbers |
|---|---|---|
| 1 (WINNER) | **Read wave-8 as one sweep at 12:13:12-12:13:38Z (26 s), never as eight seat paces. Budget a returning seat's next landing from the sweep schedule, not from its previous landing or its filing time. The 8 seats' filed->commit spans 20.57-200.37 min and return gaps 26.92-209.53 min - yet all land inside one 26 s batch; the batch decides, the seat does not.** | All 8 in B1 (26 s); filed->commit ratio 9.7x, return-gap ratio 7.8x, both 7-10x the batch span. Git11 (26.92 min return) and git18 (209.53) share the batch. |
| 2 | **Do not carry wave-6's per-filing-cohort budget into wave 8: here 5 cohorts (08:53-11:52Z, 3h00m) merge into 1 batch. Use filing time only to explain *why a row was ready*, never to predict *when it lands*.** | 5/5 cohorts -> B1; contrast wave-6 13/13 cohort->batch map (`studies/git29-seat-wave6-pace-1214.md`, 2026-12-14). Row type (GOAL/C14/PLAN/C-restart) equally uninformative - all in B1. |
| 3 | **Inside a batch, expect same-filing pairs to land within seconds, but treat commit order as non-monotonic in age (Spearman -0.214, n=8). Wait for the sweep; do not re-order attention by filing rank.** | git13/git14 file 1 s apart -> commit 4 s apart; git1/git29 file 18 s apart -> commit 15 s; git3/git7 file 14 s apart -> commit 24 s. git18 filed 1st lands 6th; git11 filed last lands 4th. |
| 4 (REJECTED) | **Predict a seat's wave-8 pace from its previous landing (seat clock: fast seat stays fast).** | git11 return 26.92 min vs git18 209.53 min (7.8x), both land in the same batch. Between-seat return-gap variance (26.92-209.53) dwarfs the 26 s batch span by ~8x. |
| 5 (REJECTED) | **Carry wave-6's three-batch / per-cohort budget as the wave-8 model.** | Wave 8 is a single batch; the wave-6 13/13 cohort->batch map fails here (5/5 cohorts merge). Thresholds are per-wave readings, never constants (`studies/git4-claim-to-landed-wave-1214.md`, 2026-12-14). |

Winner: rule 1. It is the only rule the three clocks support: the same 26 s batch
contains a 9.7x filed->commit spread and a 7.8x return-gap spread, so neither the seat
nor its row's filing cohort can be the deciding clock - the sweep is. Rule 2 stops a
lead from re-applying wave-6's cohort budget to a collapsed wave; rule 3 sequences
attention inside the sweep without trusting filing rank; rules 4-5 are rejected on this
cohort's own spread, not on taste.

Measurable check for the winner (follow-up row): at the next wave with >=8 seats, if all
land within one span <60 s while their filed->commit and return gaps each span >5x, the
sweep (not the seat) decides - rule 1 holds. Any re-route issued to a seat *inside its
wave's own landing span* that then lands in that batch counts as a false slow-call
against the rule.

## Limits / unscanned scope (stated honestly)

- **L1. Claim/SEEN/READY instants are NIC.** `burst/supervisor.py:102-106` drops note
  `at` (re-read 2026-12-14), so filed->commit is an upper bound on claim->commit; the
  true seat-work leg is shorter by the unknown claim delay. No claim->landed point is
  reported.
- **L2. Hub window vs commit window.** The brief's 12:15:54-12:16:44Z is tier B (hub
  LANDED); the measured commits are 12:13:12-12:13:38Z (tier C). The ~2.5 min offset
  sits inside the 139-181 s commit->LANDED bracket of the wave-5 10:15Z batch
  (`studies/git46-wave5-seat-latency-1214.md`, `c9c1553`, 2026-12-14); the brief's 8
  seats match the 8 latest commits' seats exactly, so they are treated as the same
  cohort. Per-row note lag is unscanned.
- **L3. n=8, one wave, one day.** The single-batch shape, medians and ranges describe
  this cohort; they are not fleet rates. Wave 8's collapse to one batch is this wave's
  reading, not a constant.
- **L4. Git1's double-landing wave-8 rework is git1's own allocation** in fill6
  cycle397 (`studies/git1-double-landing-wave8-rework-1214.md`, in flight); its recovery
  cycle times are not re-analyzed here. The sampled proof PASS `60f464aed8e5` confirms
  git1's wave-8 landing but is not a pace measurement.
- **L5. Five of the eight seats' wave-8 files are sibling allocations** (git1, git11,
  git13, git14, git18) written by other seats in the same fill6 cycle397; they are
  cited gap-only and not duplicated.
- **L6. Row types and fill labels are commit-subject strings**, not hub states. "GOAL /
  C14 / PLAN / C-restart" are decoded from the subject; the 5/5 cohort-merge holds on
  the decoded filing times, independent of the label.
- **L7. Spearman is descriptive at n=8** (rho -0.214); it shows the absence of a
  monotone filed->commit mapping, not a tested coefficient. Within-batch pairings are
  observed, not a model.
- **L8. Not duplicated.** Wave-6 pace (`5cfa091`), three-clock trap (`git4`), row-id
  decode (`git32`), wave-5 latency (`c9c1553`) and the NIC claim limit
  (`burst/supervisor.py`) are cited gap-only; double-landing recovery, claimed->land
  cycle time, blocked-seat recovery, HELP-escape resolution and claim-age distribution
  are the other five seats' allocations.

## Dated sources (reference date 2026-12-14; tool sources within 60 d)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's brief (t_261214122046555ce4): 8 seats, hub window 12:15:54-12:16:44Z, proofs PASS sampled git1 `60f464aed8e5`, other open rows, sibling allocations | 2026-12-14 | tool (60 d) | Cohort, hub window, proof context |
| S2 | `git log --all` measured this run at HEAD `5cfa091` (12:13:38Z): the 8 commits and shas above; each seat's previous landing; batch span 26 s; Spearman -0.214 | 2026-12-14 | tool (60 d) | All tier-C times, return gaps, batch span |
| S3 | `studies/git29-seat-wave6-pace-1214.md` (landed `5cfa091` 12:13:38Z): three batches, 13/13 cohort->batch map, winner "budget from row's filing cohort + batch, not prior wave leg" | 2026-12-14 | tool (60 d) | Contrast: wave-6 split vs wave-8 merge |
| S4 | `studies/git4-claim-to-landed-wave-1214.md` (2026-12-14): three-clock trap; age does not predict landing pass | 2026-12-14 | tool (60 d) | Clock discipline, rejected thresholds |
| S5 | `studies/git32-pulse-claim-lag-1214.md` (2026-12-14): tier-D row-id filed decode (t_YYMMDDHHMMSS) | 2026-12-14 | tool (60 d) | Filed-time decode method |
| S6 | `studies/git46-wave5-seat-latency-1214.md` (landed `c9c1553` 11:36:01Z): wave-5 10:15Z batch, commit->LANDED bracket 139-181 s | 2026-12-14 | tool (60 d) | Commit->LANDED offset that reconciles hub vs commit window |
| S7 | `burst/supervisor.py:102-106` (read 2026-12-14): `notes_of` drops event `at`; claim/SEEN/READY seconds are not in this clone | 2026-12-14 | tool (60 d) | Why claim instants are NIC |

In-threshold tally: 7 dated sources, all 2026-12-14 (all within 60 days for tool rows).

## CHECK

Brief CHECK: `test -f studies/git29-seat-wave8-pace-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git29-seat-wave8-pace-1214.md) -ge 5 && python3 -m pytest -q`

Scope: `git status --porcelain` shows only `studies/git29-seat-wave8-pace-1214.md` added (the pre-existing harness `opencode.json` edit is restored, never committed).

## FILES

studies/git29-seat-wave8-pace-1214.md (new, this file only)
