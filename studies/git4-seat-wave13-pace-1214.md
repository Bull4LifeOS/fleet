# SL-GOAL study: git4 seat wave-13 pace - four seats, one 8 s batch

Slug: `git4-seat-wave13-pace-1214` · Seat: git4 · Row: t_26121413403512e445 · Fill 4, cycle405

Study date: 2026-12-14. Cohort: the four seats emptied when their rows landed at
2026-12-14T13:30:39-46Z (git3, git4, git7) and 2026-12-14T13:30:44Z (git32) (this row's
brief, tier B). Their commits are 2026-12-14T13:28:26-13:28:34Z (tier C, measured this run).

FILES: studies/git4-seat-wave13-pace-1214.md (new, this file only)

## STUDY note (FIRST-GO, 5 parts, written before the first body line)

- **ASKS:** one new file `studies/git4-seat-wave13-pace-1214.md` answering one question: for
  the four wave-13 seats (git3, git4, git7, git32), what was each seat's pace on the three
  clocks - row clock (filed->commit), seat clock (its previous landing -> this landing), wave
  clock (batch span + the engine's landing pulse) - and is that pace a property of the seat, of
  the row it held, or of the landing pulse? Done-when: question, method (row sets + time fields
  + bands), results tables (n + medians/rates), ranked recipe with deciding numbers,
  limits/unscanned scope, >=5 dated citations, only this file changed, brief CHECK and full
  suite green.
- **BEST:** reuse-after-audit, extend the gap. The three-clock pace form is
  `studies/git29-seat-wave6-pace-1214.md` (2026-12-14: three batches 6/4/3, cohort->batch
  13/13). The single-batch law "the batch decides, the seat does not" is
  `studies/git29-seat-wave8-pace-1214.md` (2026-12-14: one 26 s batch, n=8). The pulse
  reading (expect the next batch ~14.4-14.5 min after the previous batch's last commit;
  batch spans 102->47->26->18 s) is `studies/git28-seat-wave9-pace-1214.md` (2026-12-14).
  Clock tiers: `studies/git4-claim-to-landed-wave-1214.md` (2026-12-14, three-clock trap) and
  `studies/git46-wave5-seat-latency-1214.md` (2026-12-14, commit->LANDED 139-181 s bracket).
  This cycle's other seats own their facets and are cited, not duplicated: git3
  double-landing-wave13-rework, git7 claimed-to-land-cycle-time-wave13, git32
  fix-landed-recovery-wave13 (brief, 2026-12-14). Gap owned here: no study measures
  wave-13's per-seat pace on all three clocks, the pulse interval around wave 13 (git28's
  reading is n=2), or these four seats' forward return.
- **DATA:** tier B (this row's brief, 2026-12-14): the four seats, hub LANDED notes
  13:30:39-46Z (git3,4,7) and 13:30:44Z (git32); probe claimed18 / todo31 / blocked13;
  doubles git1,2,5,9,10,13,14,16,19,21,24,27,40,42; zero-open git3,4,7,32; scoped landed
  >=1745 with 3 borderline landings at 13:30Z. Tier C (measured this run, `git log --all`
  committer `%cI` converted to UTC, at HEAD `f1e3b3c`): the four wave-13 commits and their
  shas, each seat's previous landing, the day's landing-batch table 11:45-17:41Z. Tier D
  (row-id decode, first 12 digits as YYMMDDHHMMSS): filed instants. Tier M (this run, stdlib
  `datetime`/`statistics`): legs, gaps, medians, Spearman ranks. Claim instants are NIC:
  `burst/supervisor.py:102-106` drops note `at` (re-read this run), so filed->commit is an
  upper bound on claim->commit and no claim->land point is reported.
- **PLAN:** (1) freeze the wave-13 cohort from the brief + the 13:28Z commits; (2) build the
  per-seat three-clock table (row / seat / wave); (3) measure the wave-13 batch span, the
  commit->LANDED bracket from the brief's hub window, and the pulse intervals into and out of
  wave-13; (4) cross-check the day's batch-span series against git28/git29 readings; (5) test
  the seat clock and row provenance against batch membership; (6) measure the forward return
  with its censor; (7) rank the rules with deciding numbers; (8) state limits/unscanned scope;
  (9) hand the brief CHECK, the freshness tool and the full suite to the checker; commit only
  this file.
- **DONE-10/10:** file exists non-empty; >=5 dated citations (8 below); results tables carry
  n + medians/rates per band; ranked recipe names a winner with deciding numbers;
  limits/unscanned scope stated; brief CHECK, freshness tool (exit 0) and full suite green;
  `git status --porcelain` shows only this studies file added (the pre-existing harness
  `opencode.json` edit, made by the harness to configure this session's agents, is never
  staged and never committed).

Stand-down: `studies/git4-seat-wave13-pace-1214.md` did not exist before this round (checked
2026-12-14). Prior fills are cited gap-only. Note on form: the kit preamble names
`tools/test_study_door.py` as the FIRST-GO check; that path does not exist in this clone
(`tools/` holds only `study_freshness_check.py`), so the house substitute is this embedded
STUDY note plus the brief CHECK and the freshness tool; no door pass is claimed.

## Question

Four seats emptied when their rows landed at 2026-12-14T13:30:39-46Z (git3, git4, git7) and
13:30:44Z (git32) (this row's brief, tier B); their commits are 13:28:26-13:28:34Z (tier C).
**What was each seat's wave-13 pace, and is that pace a property of the seat, of the row it
happened to be holding, or of the engine's landing pulse - and when should a lead expect these
seats' next landings?**

Pace is defined on three clocks, never pooled (the `studies/git29-seat-wave6-pace-1214.md`
form, 2026-12-14): (a) **row clock** - filed->commit; (b) **seat clock** - the same seat's
previous landing -> this landing; (c) **wave clock** - which batch the landing joined, the
batch's span, and the pulse interval between batches. Claim->commit is not reported as a
point because claim instants are NIC (`burst/supervisor.py:102-106`, re-read 2026-12-14).

## Method

Row set (all times UTC, 2026-12-14):

- **Wave-13 cohort (primary, n=4):** exactly the brief's four seats. Each seat has exactly
  one wave-13 commit (4/4 seats, one row each); no seat has a second commit inside the batch.
- **Wave-13 commits (tier C, measured this run at HEAD `f1e3b3c`):** git7 `145de2b`
  13:28:26Z, git3 `a9f85f1` 13:28:30Z, git32 `e40cbf6` 13:28:32Z, git4 `13eb48a` 13:28:34Z.
- **Filed (tier D):** first 12 digits of the row id as YYMMDDHHMMSS (the decode discipline of
  `studies/git32-pulse-claim-lag-1214.md`, 2026-12-14).
- **Previous landing (tier C):** the latest other commit attributed to that seat (subject
  `burst agent gitNN`, or author == seat) before 13:25Z, read from the same `git log --all`.
- **Batches (tier C):** seat-attributed commits on 2026-12-14 split on gaps >5 min; wave-13
  is the 13:28:26-13:28:34Z batch. The pulse interval is previous batch's last commit ->
  batch's first commit (git28's convention).
- **Hub window (tier B):** the brief's 13:30:39-46Z (git3,4,7) and 13:30:44Z (git32); the
  per-seat assignment inside the 13:30:39-46Z window is not given, so commit->LANDED is
  quoted as a window bracket.
- **Bands (named before computing):** batch span in seconds; return-gap bands short <30 min
  / mid 30-90 / long >120 min; filed->commit bands fresh <=30 min / carried >60 min.
- **Censor:** the forward return (this landing -> the seat's next landing) is right-censored
  at the measurement run, which observed the day's latest seat commit at 17:41:51Z.

## Results

### Per-seat wave-13 pace (n=4, UTC 2026-12-14)

| Seat | Commit (C) | sha | Row filed (D) | filed->commit (min) | Previous landing (C) | sha | Return gap (min) | Row content |
|---|---|---|---:|---:|---|---:|---:|---|
| git7 | 13:28:26 | `145de2b` | 13:08:05 | **20.35** | 12:58:07 | `7580c86` | **30.32** | SL-G c14-held-count-on-card |
| git3 | 13:28:30 | `a9f85f1` | 12:22:53 | **65.62** | 13:13:33 | `30de340` | **14.95** | SL-PLAN round 52 (areas A B) |
| git32 | 13:28:32 | `e40cbf6` | 10:07:40 | **200.87** | 09:57:59 | `7aaa4bf` | **210.55** | SL-GOAL study, fill14-cycle390 |
| git4 | 13:28:34 | `13eb48a` | 09:19:36 | **248.97** | 12:43:07 | `8b19f86` | **45.45** | SL-GOAL study, fill10-cycle385 |

Cohort statistics (tier M, this run): filed->commit median **133.25** min, mean 133.95,
range 20.35-248.97 (**12.2x** max/min). Return gap median **37.89** min, mean 75.32, range
14.95-210.55 (**14.1x** max/min).

### The wave-13 batch (tier C + tier B)

| Batch | Commit window (UTC) | Span | n commits | n seats | Hub LANDED (tier B) | commit->LANDED bracket |
|---|---|---:|---:|---:|---|---:|
| Wave-13 | 13:28:26-13:28:34 | **8 s** | 4 | 4 | 13:30:39-46Z (git3,4,7); 13:30:44Z (git32) | **[125, 140] s** |

The bracket is a window bracket: earliest note 13:30:39Z minus latest commit 13:28:34Z =
125 s; latest note 13:30:46Z minus earliest commit 13:28:26Z = 140 s. Per-seat note lags
inside the window are unscanned. The bracket sits inside the day's measured readings
(139-181 s wave-5, `studies/git46-wave5-seat-latency-1214.md`, 2026-12-14; [138, 205] s
wave-12, `studies/git18-seat-claim-age-distribution-wave12-1214.md`, 2026-12-14).

### The landing pulse around wave-13 (tier C, this run)

Pulse interval = previous batch's last commit -> batch's first commit:

| # | Interval (UTC) | last->first (min) | Batch entering |
|---|---|---:|---|
| 1 | 12:13:38 -> 12:28:08 | 14.50 | 12:28 batch (wave 9, git28) |
| 2 | 12:28:26 -> 12:43:04 | 14.63 | 12:43 batch |
| 3 | 12:43:07 -> 12:58:03 | 14.93 | 12:58 batch |
| 4 | 12:58:09 -> 13:09:08 | 10.98 | 13:09-13:13 batch (wave-12 seats per git11's brief) |
| 5 | 13:13:33 -> **13:28:26** | **14.88** | **wave-13 batch** |
| 6 | **13:28:34** -> 13:43:12 | **14.63** | 13:43 batch |
| 7 | 13:43:12 -> 13:58:05 | 14.88 | 13:58 batch |
| 8 | 13:58:15 -> 14:13:04 | 14.82 | 14:13 batch |
| 9 | 14:13:16 -> 14:28:05 | 14.82 | 14:28 batch |
| 10 | 14:28:06 -> 14:43:07 | 15.02 | 14:43 batch |

n=10 intervals, median **14.82** min, range 10.98-15.02; **9/10 inside 14.50-15.02 min**.
Wave-13 sits inside the run on both sides (14.88 in, 14.63 out). git28's wave-9 reading was
14.40/14.50 min (n=2); this run extends the same pulse over 12:28-14:43Z (2026-12-14).

### Batch spans through the day (tier C, this run; prior waves cross-cited)

| Batch (UTC) | Span | n seats | Source |
|---|---:|---:|---|
| 11:45:03-11:46:45 | 102 s | 7 | git28 (2026-12-14) |
| 11:58:01-11:58:48 | 47 s | 14 | git28 (2026-12-14) |
| 12:13:12-12:13:38 | 26 s | 8 | git29 wave-8 (2026-12-14) |
| 12:28:08-12:28:26 | 18 s | 6 | git28 wave-9 (2026-12-14) |
| 12:43:04-12:43:07 | 3 s | 2 | this run |
| 12:58:03-12:58:09 | 6 s | 4 | this run |
| 13:09:08-13:13:33 | 265 s | 8 | this run |
| **13:28:26-13:28:34** | **8 s** | **4** | **this run (wave-13)** |
| 13:43:12 | 0 s | 1 | this run |
| 13:58:05-13:58:15 | 10 s | 3 | this run |
| 14:13:04-14:13:16 | 12 s | 6 | this run |
| 14:28:05-14:28:06 | 1 s | 2 | this run |
| 14:43:07-14:43:10 | 3 s | 2 | this run |

Spans narrowed 102 -> 47 -> 26 -> 18 s through 12:28Z (git28's reading), then stayed
seconds-scale (0-12 s) from 12:43 through 14:43Z with one exception (265 s at
13:09-13:13Z, the pre-wave-12 batch). Wave-13's 8 s is that seconds-scale state, not an
outlier. After 14:43Z the spans widen again (111/165/220 s at 15:26/16:05/16:24Z), so the
seconds-scale run is a window, not a constant.

### Row provenance vs batch membership (tier C + tier D, this run)

Refill lag = previous landing -> this row's filing:

| Seat | Refill lag (min) | Provenance | filed->commit (min) | Batch |
|---|---:|---|---:|---|
| git7 | **+9.97** | fresh refill after its 12:58:07Z landing | 20.35 | wave-13 (8 s) |
| git32 | **+9.68** | fresh refill after its 09:57:59Z landing | 200.87 | wave-13 (8 s) |
| git3 | **-50.67** | backlog row, filed before its 13:13:33Z landing | 65.62 | wave-13 (8 s) |
| git4 | **-203.52** | backlog row, filed before its 12:43:07Z landing | 248.97 | wave-13 (8 s) |

Two fresh refills and two backlog picks share the one 8 s batch (4/4).

### Within-batch order (tier C + tier D, this run)

Filed order: git4 09:19:36 < git32 10:07:40 < git3 12:22:53 < git7 13:08:05. Commit order:
git7, git3, git32, git4 - an exact inversion, Spearman rho = **-1.0** (n=4, descriptive;
n is tiny, and git29/git28 measured sign flips of +0.7/-0.8/-0.5 and +0.371 inside earlier
batches). The batch, not a per-row filing rank, decides landing order.

### Forward return (right-censored, this run)

As of the measurement run (which observed the day's latest seat commit at 17:41:51Z), none of
the four wave-13 seats had landed again: the censor is >= **253.4** min for git7 (oldest
wave-13 commit, 13:28:26Z), while **14 further batches** (13:43:12-17:41:51Z) drained other
seats. git4's next landing is this row's own study commit, which happens after the
measurement run. All four seats were zero-open at the probe (brief, tier B), so their next
landing waits on the next refill, not on queued work.

## Findings

F1. **Wave-13 is one 8 s batch, and the three clocks disagree wildly inside it.** The cohort's
filed->commit spans 20.35-248.97 min (12.2x) and its return gaps 14.95-210.55 min (14.1x);
all four rows land inside 8 s. A lead who reads four seat paces is measuring four points
inside one sweep.

F2. **The pulse sets the pace, not the seat and not the row.** The intervals into and out of
wave-13 (14.88 / 14.63 min) sit inside the day's 12:28-14:43Z run of 14.50-15.02 min (9/10
intervals, median 14.82). The same 8 s batch holds a 20.4-min fresh row and a 249.0-min
backlog row, and a 15.0-min returner and a 210.6-min returner.

F3. **Row provenance does not predict batch membership.** Two fresh refills (git7 +9.97,
git32 +9.68 min after the previous landing) and two backlog picks (git3 -50.67, git4 -203.52
min) share the batch - wave-8's "filing cohort no longer predicts the batch" finding
(`studies/git29-seat-wave8-pace-1214.md`, 2026-12-14) extends to wave-13, against wave-6's
13/13 cohort->batch map (`studies/git29-seat-wave6-pace-1214.md`, 2026-12-14).

F4. **The seat clock is cadence, not a seat trait.** git3's 14.95-min return is a double
landing - corroborated by the brief's doubles list, which names git3 (tier B) - and its rework
paths are the double-landing lane's allocation, not duplicated here. git32's 210.55-min return
lands in the same batch as git7's 30.32-min return: the slowest and fastest returners in the
cohort are separated by 14.1x and land 2 s apart (13:28:30 vs 13:28:32).

F5. **Seconds-scale batches are the pulse's steady state around wave-13.** Spans narrowed
102 -> 47 -> 26 -> 18 s (through 12:28Z, git28) and held 0-12 s from 12:43 to 14:43Z (nine
batches, one 265 s exception); wave-13's 8 s is typical of that run. The run ended after
14:43Z (spans 111/165/220 s at 15:26/16:05/16:24Z), so the narrowing is a window, not a
constant.

F6. **The wave-13 seats did not return inside the clone's window.** No re-landing for any of
the four as of the run (censor >=253.4 min) while 14 later batches drained other seats. The
brief's zero-open list (git3,4,7,32, tier B) is consistent: after wave-13 these seats had no
open row, so the next landing awaits the next refill.

## Ranked recipe: judging seat pace in wave-13 (first = do first)

| Rank | Rule | Deciding numbers |
|---|---|---|
| 1 (WINNER) | **Budget a wave-13 seat's pace from the engine's landing pulse, never from its own clocks: expect the next batch ~14.5-15.0 min after the previous batch's last commit, landing in a seconds-scale span; a seat that filed 20.4 min or 249.0 min ago, and last landed 15.0 or 210.6 min ago, lands in the same batch. Do not call a wave-13 seat slow or re-route its row inside the pulse interval.** | Wave-13: 8 s span with 12.2x row-clock and 14.1x seat-clock spreads. Pulse intervals 14.88 in / 14.63 out; 9/10 midday intervals 14.50-15.02 min (median 14.82, n=10, 2026-12-14). |
| 2 | **Quote the batch with its span and the commit->LANDED bracket; call a wave-13 row slow only after the next pulse misses, i.e. ~15 min past the previous batch's last commit plus the observed bracket.** | Batch spans 0-12 s across 12:43-14:43Z (9 batches). Wave-13 bracket [125, 140] s inside the day's 139-205 s readings (wave-5, wave-12). |
| 3 | **Use the return gap only to order the watch list: a double-landing seat (git3, 14.95 min, on the brief's doubles list) is a queue event, and a long return (git32, 210.55 min) is a carried row; neither is a slow seat.** | Both land in the same 8 s batch, 2 s apart (13:28:30 vs 13:28:32). Return-gap spread 14.1x collapses to one batch. |
| 4 (REJECTED) | **Predict pace from the seat's identity or its previous leg (fast seat stays fast).** | Fastest and slowest returners share the batch (14.95 vs 210.55 min); within-batch commit order is inverse filed order (rho -1.0, n=4). No per-seat rhythm is readable from one wave. |
| 5 (REJECTED) | **Carry wave-6's per-cohort budget (fill15 -> 111.07 min, fill4-cycle393 -> 24.89 min) into wave-13.** | Fresh refills (+9.68/+9.97 min) and 3-4 h backlog rows share wave-13's 8 s batch; cohort predicted the batch 13/13 in wave-6 but 0/4 here (F3). |

Winner: rule 1. It is the only rule the three clocks support inside wave-13: the batch holds
a 12.2x row-clock spread and a 14.1x seat-clock spread, and the pulse interval around
wave-13 matches the day's measured run. Rules 4-5 are rejected on this cohort's own spread,
not on taste. Rule 2 is the instrument that keeps a lead from quoting a false per-seat time.

Measurable check for the winner (follow-up row): at the next batch after this row's filing,
the first commit lands ~14.5-15.0 min after the previous batch's last commit in a
seconds-scale span, and any re-route issued inside that interval for a row that then lands in
the batch counts as a false slow call against the rule.

## Limits / unscanned scope (stated honestly)

- **L1. Claim instants are NIC.** `burst/supervisor.py:102-106` drops note `at` (re-read
  2026-12-14), so filed->commit is an upper bound on claim->commit; the true seat-work leg is
  shorter by the unknown claim delay. No claim->land point is reported.
- **L2. The hub window's per-seat assignment is unscanned.** The brief quotes
  13:30:39-46Z for git3,4,7 as one window and 13:30:44Z for git32; the commit->LANDED bracket
  [125, 140] s is therefore a window bracket, not per-row lags. LANDED notes are HTTP-only in
  this clone (no board export), so all landing-side times here are commits with the hub window
  as a tier-B bracket.
- **L3. n=4, one batch, one day.** Cohort medians, spreads and rates describe this cohort;
  they are not fleet rates. The pulse run (12:28-14:43Z) ended before the run's close, so the
  ~14.8 min reading is that window's, not a constant.
- **L4. The forward return is right-censored.** No re-landing for the four seats inside the
  clone as of the run (latest observed seat commit 17:41:51Z); the censor (>=253.4 min for
  git7) measures the window, and git4's own next landing occurs after the measurement run
  (this row's commit).
- **L5. Seat attribution is subject/author based.** A seat's commit that names neither
  `burst agent gitNN` nor the seat as author would be missed; all four wave-13 seats match,
  and their four previous landings were each verified as the latest prior commit for the seat.
- **L6. Wave numbering is the brief's, and prior studies disagree mildly.** This row's brief
  names the 13:30Z landings wave-13. `studies/git11-claimed-to-land-cycle-time-wave12-1214.md`
  (2026-12-14) names the 13:08-13:13Z seats git3, git11, git18, git31, git35, git36, git40 as
  wave-12; `studies/git18-seat-claim-age-distribution-wave12-1214.md` (2026-12-14) reports a
  10-seat wave-12 cohort at the 13:15:50-13:16:37Z window whose commits are not in this clone.
  This study uses batch positions measured this run plus the brief's wave-13 label and does not
  renumber the day's waves.
- **L7. Not duplicated.** git3 double-landing-wave13-rework, git7
  claimed-to-land-cycle-time-wave13 and git32 fix-landed-recovery-wave13 are this cycle's
  other allocations (brief, 2026-12-14); git3's double landing is cited as corroboration only.
  Wave-8/wave-9/wave-6 pace studies are cited gap-only.
- **L8. "Scoped landed >=1745" is a brief aggregate** (tier B); per-row LANDED notes are not
  readable in this clone, so the count itself is not re-derived here.

## Sources (dated; reference date 2026-12-14)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's brief (t_26121413403512e445, SL-GOAL fill4 cycle405): wave-13 hub landings 13:30:39-46Z (git3,4,7) and 13:30:44Z (git32); probe claimed18/todo31/blocked13; doubles git1,2,5,9,10,13,14,16,19,21,24,27,40,42; zero-open git3,4,7,32; scoped landed >=1745 with 3 borderline landings at 13:30Z; the cycle's other allocations | 2026-12-14 | tool (60 d) | Cohort, hub window, probe and block context |
| S2 | `git log --all` measured this run at HEAD `f1e3b3c` (committer `%cI` to UTC): the four wave-13 commits `145de2b`/`a9f85f1`/`e40cbf6`/`13eb48a` 13:28:26-34Z; previous landings `7580c86` 12:58:07Z, `30de340` 13:13:33Z, `7aaa4bf` 09:57:59Z, `8b19f86` 12:43:07Z; the day's batch table 11:45-17:41Z | 2026-12-14 | tool (60 d) | All tier-C times, legs, gaps, batch spans, pulse intervals |
| S3 | `studies/git28-seat-wave9-pace-1214.md`: inter-wave gaps 14.40/14.50 min (n=2); batch spans 102 -> 47 -> 26 -> 18 s; "budget a returning seat from the engine's wave pulse, never from its own clocks" | 2026-12-14 | tool (60 d) | Pulse-precedent, span-narrowing series, winner-rule lineage |
| S4 | `studies/git29-seat-wave8-pace-1214.md`: wave-8 one 26 s batch n=8; filed->commit 20.57-200.37 min; return gaps 26.92-209.53 min; "the batch decides, the seat does not" | 2026-12-14 | tool (60 d) | Single-batch law, three-clock precedent |
| S5 | `studies/git29-seat-wave6-pace-1214.md`: wave-6 three batches 6/4/3, cohort->batch map 13/13, 93.3% of the wave span between batches | 2026-12-14 | tool (60 d) | Rejected per-cohort budget (rule 5), pace form |
| S6 | `studies/git46-wave5-seat-latency-1214.md`: wave-5 batch 10:13:01-10:13:35Z (34 s); commit->LANDED bracket 139-181 s | 2026-12-14 | tool (60 d) | Commit->LANDED bracket cross-check |
| S7 | `studies/git18-seat-claim-age-distribution-wave12-1214.md`: wave-12 commit->hub-land bracket [138, 205] s; wave-12 probe 13:15:50-13:16:37Z | 2026-12-14 | tool (60 d) | Bracket cross-check, wave-numbering limit |
| S8 | `burst/supervisor.py:102-106` re-read this run: `notes_of` returns `by`/`note` and drops the event `at` | 2026-12-14 | tool (60 d) | Why claim instants are NIC (L1) |

In-threshold tally: 8 dated sources, all 2026-12-14 (tool rows within 60 days).

## CHECK

Brief CHECK: `test -f studies/git4-seat-wave13-pace-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git4-seat-wave13-pace-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git4-seat-wave13-pace-1214.md --today 2026-12-14` (expect exit 0, no STALE line).

Scope: `git status --porcelain` shows only `studies/git4-seat-wave13-pace-1214.md` added (the
pre-existing harness `opencode.json` edit, made by the harness to configure this session's
agents, is never staged and never committed).

## FILES

studies/git4-seat-wave13-pace-1214.md (new, this file only)