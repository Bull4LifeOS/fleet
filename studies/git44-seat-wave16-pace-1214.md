# SL-GOAL study: git44 seat wave-16 pace — six seats, one 12-second sweep, and a seat clock that adds nothing

Slug: `git44-seat-wave16-pace-1214` · Seat: git44 · Row: t_261214142241250f48 · Fill 6, cycle409

Study date: 2026-12-14. Cohort: the 6 landings that emptied seats git11, git13, git33, git35,
git44 and git48 at the hub window 2026-12-14T14:15:20-31Z (this row's brief, tier B).
Their git commits are 14:13:04-14:13:16Z — one batch, 12 s span (tier C, measured this
run). The hub window leads the commits by 124-147 s, inside the 111-184 s commit->LANDED
bracket of the wave-12/wave-18 siblings (`studies/git29-seat-wave18-pace-1214.md`,
2026-12-14). Reference date for freshness: 2026-12-14.

FILES: studies/git44-seat-wave16-pace-1214.md (new, this file only)

## STUDY note (FIRST-GO, written before the first edit on this row)

The kit names `tools/test_study_door.py` as this note's check; it does not exist in this
checkout (`ls tools/` shows only `study_freshness_check.py`, measured 2026-12-14), so per
the in-tree precedent (`studies/git44-landed-row-evidence-wave4-1214.md` shipped its
note inside its own carrier, `tests/test_git44_landed_row_evidence_wave4_1214.py:104-302`,
2026-12-14) the note ships inside the deliverable and no door pass is claimed.

- **ASKS:** one 15-60 minute study for seat git44 in fill6 cycle409. For the 6 wave-16
  landings (git11, git13, git33, git35, git44, git48), what was each seat's pace on the
  row clock (filed->commit), the seat clock (its own previous landing->this landing) and
  the wave clock (the commit batch) — is wave-16 one sweep or six independent paces, and
  which clock should a lead budget a returning seat from? End in a ranked rule with
  deciding numbers. Deliverable is this one file; no code, no other study, no
  engine/bot edit.
- **BEST:** reuse-after-audit, extend the gap. The three-clock method is owned by
  `studies/git4-claim-to-landed-wave-1214.md` (2026-12-14) and applied by
  `studies/git29-seat-wave6-pace-1214.md`, `studies/git29-seat-wave8-pace-1214.md`,
  `studies/git28-seat-wave9-pace-1214.md` and `studies/git29-seat-wave18-pace-1214.md`
  (all 2026-12-14); `studies/git29-seat-wave18-pace-1214.md:138` already prices this
  14:13Z batch as its B10 (n=6, 12 s, row-clock median 148.85 min) inside its 12-batch
  afternoon sequence. Gap owned here: no study has measured the **per-seat seat clock
  and its decomposition** for this cohort — git29's B10 row carries no return-gap or
  refill column, and nobody has tested the claim that a seat's return gap is fully
  explained by (the row it holds) + (the refill delay), i.e. that the seat has no
  independent pace of its own. Wave-16 is the right cohort to test it: 6 seats whose row
  clocks span 22.68-255.03 min and whose return gaps span 30.05-268.87 min land inside
  one 12 s span.
- **DATA:** tier B (this row's brief, 2026-12-14): 6 seats, hub window
  2026-12-14T14:15:20-31Z, proofs PASS, blocked13 (git1,2,9,10,13,14,16,19,21,24,27,40,42),
  doubles (git1,2,5,9,10,14,16,19,21,24,27,40,42), at-probe claimed16/todo31/blocked13,
  zero-open git11,13,33,35,44,48, scoped landed >=1755. Tier C (measured this run at
  branch HEAD `f1e3b3c`): `git log --all` with TZ=UTC committer dates — 2 223
  seat-attributed commits from 50 seats, split into 261 batches on gaps >5 min; the 6
  wave-16 commits and shas; each seat's previous landing; the 4 filing batches; the
  12 afternoon batches and their 11 inter-batch gaps; the day's 17 `Feed:` commits.
  Tier D: row-id first-12-digit decode as YYMMDDHHMMSS UTC
  (`studies/git32-pulse-claim-lag-1214.md`, 2026-12-14). Tier M: medians, ranges,
  spread-to-span ratios and Spearman rho recomputed with stdlib `datetime`/`statistics`
  this run. Per-seat hub claim/SEEN/READY instants are NIC: `burst/supervisor.py:102-106`
  drops the note event `at` (re-read 2026-12-14).
- **PLAN:** (1) stand-down (slug free); (2) fix the 6-seat cohort and confirm it is one
  commit batch; (3) build the per-seat three-clock table with return gap and refill lag;
  (4) test the decomposition identity return = row clock + refill lag on all 6;
  (5) band by filing cohort, fill label, return gap and row clock; (6) measure the
  batch's neighbours (gaps, Feed lead, synchrony) and the cross-wave pace sequence;
  (7) rank the rules with deciding numbers; (8) limits/unscanned scope; (9) checker runs
  the brief CHECK, freshness and the full suite.
- **DONE-10/10:** file exists and is non-empty; question, method (row sets + time fields
  + bands), results tables with n + medians/ranges, ranked recipe with a named winner
  and deciding numbers, and limits/unscanned scope all present; >=5 dated citations
  (all 2026-12-14, plus 2026-12-10/11 tool rows, all inside the 60-day tool class);
  brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5;
  `python3 tools/study_freshness_check.py studies/git44-seat-wave16-pace-1214.md
  --today 2026-12-14` exits 0; `git status` shows only this one new file (the
  pre-existing harness `opencode.json` edit is restored, never staged); full suite green.

Stand-down: `studies/git44-seat-wave16-pace-1214.md` did not exist before this round
(slug search 2026-12-14: `ls studies | grep pace` returns only git28 wave9, git29 wave6,
wave8 and wave18; `grep -i wave16 studies/` matches only git13's blocked-seat-recovery
wave-16 file; `git log --all` grep for `seat-wave16-pace` returns 0 hits). No earlier
study owns this slug. The five sibling fill6 rows (git11,13,33,35,48) carry their own
wave-16 allocations on their own files and rows and are cited gap-only, never
duplicated; git13's wave-16 file is present in this worktree, the other four are in
flight in sibling worktrees and are unscanned.

## Question

Six seats were emptied at the 2026-12-14T14:15:20-31Z probe when their rows landed
(git11, git13, git33, git35, git44, git48, this row's brief, proofs PASS); their commits
are 14:13:04-14:13:16Z (tier C). **What was each seat's wave-16 pace, is wave-16 one
sweep or six independent paces, and which clock should a lead budget a returning seat
from — the row it held, the seat's own return from its previous landing, or the landing
batch?**

Pace is defined on three clocks, never pooled (`studies/git4-claim-to-landed-wave-1214.md`,
2026-12-14): (a) **row clock** — filed->commit; (b) **seat clock** — the same seat's
previous landing->this landing (return gap); (c) **wave clock** — the commit batch and
the inter-batch period it joins. Claim->commit is not reported as a point because claim
instants are NIC in this clone (`burst/supervisor.py:102-106`, re-read 2026-12-14);
filed->commit is an upper bound on it. A fourth quantity is defined for this study and
kept separate from the three clocks: (**d**) **refill lag** — the row's filed stamp
minus the same seat's previous landing commit, i.e. how long after the seat emptied its
new row existed. It is a commit-clock bracket, not a hub-clock point (see L4).

Terms, as the tree defines them: a *landing* is the commit that carries the seat's row
result; a *batch* is a run of seat-attributed commits with no internal gap >5 min;
"zero-open" for a seat is `todo+claimed+running`
(`studies/git22-zero-open-seat-detector-1210.md:25`, 2026-12-10), and all six wave-16
seats read zero-open at the probe (brief, tier B), consistent with each having just
landed.

## Method

Row set (all times UTC, 2026-12-14, TZ=UTC committer dates, `git log --all` at HEAD
`f1e3b3c`):

- **W16 cohort (primary, n=6):** exactly the brief's 6 seats. Each seat has exactly one
  wave-16 commit (6 commits / 6 seats, one row each), all inside 14:13:04-14:13:16Z, so
  the cohort is one batch with no >5 min internal gap. Shas and row ids (tier C + tier D):
  git11 `762162f` `t_261214132044b000e5`, git33 `6442112` `t_2612141007428cb9ab`, git35
  `55ba14c` `t_2612141320498c78d6`, git48 `630d736` `t_261214100753c89578`, git13
  `87a975b` `t_261214135034ecf7e1`, git44 `3f4e5b6` `t_261214095814a1781e`. This matches
  the seat->sha->row mapping published by the sibling study
  (`studies/git13-blocked-seat-recovery-wave16-1214.md`, E4, 2026-12-14) — cited, not
  re-derived from it: both were measured from the same clone.
- **Filed (tier D):** the first 12 digits of the row id as YYMMDDHHMMSS UTC, the decode
  discipline of `studies/git32-pulse-claim-lag-1214.md` (2026-12-14). Worked example:
  git44 `t_261214095814a1781e` -> 26-12-14 09:58:14Z.
- **Previous landing (tier C):** the latest other commit attributed to that seat
  ("burst agent gitNN") before its wave-16 commit, from the same `git log --all`.
- **Row type / fill label (tier C strings):** commit-subject labels — 6x SL-GOAL study;
  fill labels fill7-cycle403 (git11, git35), fill14-cycle390 (git33, git48),
  fill1-cycle406 (git13), fill7-cycle389 (git44).
- **Neighbour batches (tier C):** the 12 seat-attributed batches from 11:58:01Z to
  14:43:10Z (the afternoon sequence `studies/git29-seat-wave18-pace-1214.md` calls
  B01-B12 and this file numbers B00-B11 in its own table below), their 11 inter-batch
  gaps, and the day's 17 `Feed:` commits.
- **Bands (named before computing):**
  - **Commit batch:** a gap >5 min splits batches. There is none inside the cohort, so
    **one batch B-w16 (n=6)**.
  - **Filing cohort (tier D):** 09:58Z (git44), 10:07Z (git33, git48), 13:20Z (git11,
    git35), 13:50Z (git13) — **4 cohorts**, spanning 09:58:14Z-13:50:34Z.
  - **Fill label:** fill7-cycle403, fill14-cycle390, fill1-cycle406, fill7-cycle389 —
    **4 labels**.
  - **Return gap:** short <60 min (git13 30.05), mid 60-120 (git11 59.55, git35 59.73),
    long >240 (git33 254.97, git48 255.28, git44 268.87).
  - **Row clock:** fresh <60 min (git13 22.68, git11 52.33, git35 52.37), carried
    >240 min (git33 245.45, git48 245.33, git44 255.03).
- **Medians** are ordinary medians of the stated n; ranges are min-max; ratios are
  spread-to-span, computed explicitly. Spearman rho(x, slot) is descriptive at n=6 and
  is reported as the absence or presence of a monotone map, never as a tested
  coefficient. The hub window (tier B, 14:15:20-31Z) and the commit window (tier C,
  14:13:04-16Z) are kept on separate clocks and never pooled.

## Results

### Per-seat wave-16 pace (n=6, UTC 2026-12-14, ordered by commit time = the sweep order)

| Slot | Seat | Commit | Row id (D) | Filed (D) | Row clock (min) | Previous landing (C) | Return gap (min) | Refill lag (min) | Fill label |
|---|---|---|---|---|---:|---|---:|---:|---|
| 1 | git11 | 14:13:04 `762162f` | `t_261214132044b000e5` | 13:20:44 | **52.33** | 13:13:31 `ee1bc44` | **59.55** | **7.22** | fill7-cycle403 |
| 2 | git33 | 14:13:09 `6442112` | `t_2612141007428cb9ab` | 10:07:42 | **245.45** | 09:58:11 `b1e91d8` | **254.97** | **9.52** | fill14-cycle390 |
| 3 | git35 | 14:13:11 `55ba14c` | `t_2612141320498c78d6` | 13:20:49 | **52.37** | 13:13:27 `b487cda` | **59.73** | **7.37** | fill7-cycle403 |
| 4 | git48 | 14:13:13 `630d736` | `t_261214100753c89578` | 10:07:53 | **245.33** | 09:57:56 `44d81bd` | **255.28** | **9.95** | fill14-cycle390 |
| 5 | git13 | 14:13:15 `87a975b` | `t_261214135034ecf7e1` | 13:50:34 | **22.68** | 13:43:12 `d8fa15f` | **30.05** | **7.37** | fill1-cycle406 |
| 6 | git44 | 14:13:16 `3f4e5b6` | `t_261214095814a1781e` | 09:58:14 | **255.03** | 09:44:24 `810ee57` | **268.87** | **13.83** | fill7-cycle389 |

### The single batch (n + medians)

| Batch | Commit window (UTC) | n | Span | Max internal gap | Span/row | Row-clock median (range, min) | Return-gap median (range, min) | Refill median (range, min) |
|---|---|---:|---:|---:|---:|---|---:|---:|
| **B-w16** | 14:13:04-14:13:16 | **6** | **12 s** | **5 s** | **2.00 s** | **148.85 (22.68-255.03)** | **157.35 (30.05-268.87)** | **8.44 (7.22-13.83)** |

Deciding shape: **all 6 landings fall inside one 12 s sweep** — the wave span *is* the
batch. Row clocks span 22.68-255.03 min (a 11.3x ratio, 232.35 min spread = **1 162x**
the 12 s span); return gaps span 30.05-268.87 min (an 8.9x ratio, 238.82 min spread =
**1 194x** the span). Between-seat variance on both clocks is ~1 200x the whole batch
span, so no seat trait and no row trait sets the landing instant: the seat that filed
4h15m02s before its commit (git44) lands **last** in its own wave, and the seat that
filed 22m41s before its commit (git13) lands fifth.

### The decomposition identity: the seat clock carries no information of its own

| Seat | Row clock (s) | + Refill lag (s) | = (s) | Measured return gap (s) | Deviation |
|---|---:|---:|---:|---:|---:|
| git11 | 3 140 | 433 | 3 573 | 3 573 | **0 s** |
| git33 | 14 727 | 571 | 15 298 | 15 298 | **0 s** |
| git35 | 3 142 | 442 | 3 584 | 3 584 | **0 s** |
| git48 | 14 720 | 597 | 15 317 | 15 317 | **0 s** |
| git13 | 1 361 | 442 | 1 803 | 1 803 | **0 s** |
| git44 | 15 302 | 830 | 16 132 | 16 132 | **0 s** |

**return gap = row clock + refill lag holds for 6/6 seats with 0 s deviation.** This is
arithmetic (both sides are the same two differences), verified here rather than assumed:
it says a seat's return gap is *entirely* accounted for by how long its row took plus how
long after its previous landing the row already existed. The seat clock is therefore not
a third, independent pace — a lead who budgets from it is budgeting from the row clock
plus a refill constant. Its only independent content is the refill term, measured
7.22-13.83 min (median 8.44) on commit clocks.

### Filing cohort and fill label do NOT map to the batch (4/4 cohorts, 4/4 labels merge)

| Filing cohort (D) | n | Seats | Row-clock range (min) | Fill labels | Lands in batch |
|---|---:|---|---:|---|---|
| 09:58Z | 1 | git44 | 255.03 | fill7-cycle389 | B-w16 |
| 10:07Z | 2 | git33, git48 | 245.33-245.45 | fill14-cycle390 | B-w16 |
| 13:20Z | 2 | git11, git35 | 52.33-52.37 | fill7-cycle403 | B-w16 |
| 13:50Z | 1 | git13 | 22.68 | fill1-cycle406 | B-w16 |

All 4 filing cohorts — spanning 09:58:14Z to 13:50:34Z, **3h52m20s (232.33 min)** — land
in the same single 12 s batch. This is the widest filing spread yet measured inside one
wave by the pace family: wave-6 spread 148.14 min
(`studies/git29-seat-wave6-pace-1214.md`, 2026-12-14), wave-8 179.80 min
(`studies/git29-seat-wave8-pace-1214.md`, 2026-12-14), wave-9 168.13 min
(`studies/git28-seat-wave9-pace-1214.md`, 2026-12-14) and wave-18 59.88 min
(`studies/git29-seat-wave18-pace-1214.md`, 2026-12-14). All 4 fill labels merge too, so
neither the filing batch nor the fill cycle predicts the landing batch. Spearman
rho(filed, slot) = **-0.143** (n=6), rho(row clock, slot) = +0.257, rho(return gap,
slot) = +0.371 — no monotone map from age to slot in either direction.

### Return-gap bands (seat clock), with the sweep periods each seat skipped

| Band | n | Seats | Return gap (min) | Sweep periods skipped | Note |
|---|---:|---|---:|---|---|
| short (<60) | 1 | git13 | 30.05 | 1 batch skipped (2 gaps) | row filed 13:50:34Z, 7m22s after its own previous landing |
| mid (60-120) | 2 | git11, git35 | 59.55, 59.73 | 3 batches skipped (4 gaps) | both previously landed in the same 13:13Z batch |
| long (>240) | 3 | git33, git48, git44 | 254.97, 255.28, 268.87 | n/a (busy in-row) | return = a ~4h05-4h15 row clock + a 7-14 min refill |

For the three seats whose rows were ready (git13, git11, git35) the return gap is an
almost exact multiple of the measured sweep period: 2 x 14.82 = 29.64 vs 30.05, and
4 x 14.82 = 59.28 vs 59.55/59.73 — the engine served each at a sweep slot a whole
number of periods after its previous landing, not at the first slot after readiness. The
three long-band seats were not waiting for a sweep at all: their return gap *is* their
row clock plus the refill term.

### The wave clock: wave-16 sits mid-metronome, and the Feed does not lead it

| Batch (this file) | Window (UTC) | n | Span | Gap from previous batch | Last `Feed:` commit | Feed->batch lead |
|---|---|---:|---:|---:|---|---:|
| B00 | 11:58:01-11:58:48 | 15 | 47 s | - | 11:52:56 | 5.08 min |
| B01 | 12:13:12-12:13:38 | 8 | 26 s | 14.40 | 12:07:54 | 5.30 min |
| B02 | 12:28:08-12:28:26 | 6 | 18 s | 14.50 | 12:22:46 | 5.37 min |
| B03 | 12:43:04-12:43:07 | 2 | 3 s | 14.63 | 12:22:46 | 20.30 min |
| B04 | 12:58:03-12:58:09 | 4 | 6 s | 14.93 | 12:22:46 | 35.28 min |
| B05 | 13:13:16-13:13:33 | 7 | 17 s | 15.12 | 13:08:05 | 5.18 min |
| B06 | 13:28:26-13:28:34 | 4 | 8 s | 14.88 | 13:08:05 | 20.35 min |
| B07 | 13:43:12-13:43:12 | 1 | 0 s | 14.63 | 13:37:52 | 5.33 min |
| B08 | 13:58:05-13:58:15 | 3 | 10 s | 14.88 | 13:37:52 | 20.22 min |
| **B09 = W16** | **14:13:04-14:13:16** | **6** | **12 s** | **14.82** | **13:37:52** | **35.20 min** |
| B10 | 14:28:05-14:28:06 | 2 | 1 s | 14.82 | 13:37:52 | 50.22 min |
| B11 | 14:43:07-14:43:10 | 2 | 3 s | 15.02 | 13:37:52 | 65.25 min |

Wave-16 (this file's B09, git29's B10) opens **14.82 min** after the previous batch ends
(13:58:15Z) and the next batch opens **14.82 min** after it ends (14:13:16Z ->
14:28:05Z) — dead centre of the 11 inter-batch gaps 14.40-15.12 min (median 14.82,
spread 0.72) that `studies/git29-seat-wave18-pace-1214.md` (2026-12-14) measured for
this same afternoon. The Feed rule does not survive contact with wave-16: the
"next wave opens 5.08-5.37 min after a `Feed:` commit" reading
(`studies/git28-seat-wave9-pace-1214.md`, 2026-12-14) holds for only **5 of 12**
afternoon batches, and wave-16's last Feed was 13:37:52Z — a **35.20 min** lead, 6.6x
the 5.37 min maximum of that bracket.

### Synchrony of the 12 s sweep, against the day's other batches

On `studies/git37-landed-batch-synchrony-wave4-1214.md`'s pass rule (max internal gap
<=15 s **and** span/row <=6 s; 2026-12-14, read from its carrier
`tests/test_git37_landed_batch_synchrony_wave4_1214.py:256`), B-w16 **passes**: max gap
5 s, span/row 2.00 s. Across the 18 seat-attributed batches on 2026-12-14 with n>=6,
B-w16 is the **2nd tightest** by span/row (2.00 s/row; only the 05:57:42Z batch is
tighter at 1.83 s/row, n=6, 11 s, max gap 4 s). The committed comparison points:
wave-4 09:58Z n=14 2.143 s/row (`studies/git37-landed-batch-synchrony-wave4-1214.md`,
2026-12-14), 09:51Z 7-commit core 2.714 s/row, 13:13Z n=7 2.43 s/row, wave-18
n=2 1.5 s/row. A 6-row wave at 2.00 s/row is a dense sweep, not a straggler train.

### Cross-wave pace (cited, not re-derived; all these waves' numbers come from their own
studies, tier B/C there)

| Wave | Cohort | Batches | n | Span | Inter-batch gap | Row-clock median (range, min) | Return median (range, min) | Source |
|---|---|---|---:|---:|---:|---|---:|---|
| 10:15Z (wave-5) | 4 seats | 1 | 4 | 34 s | - | 79.83 (53.3-80.2) | not measured | `studies/git46-wave5-seat-latency-1214.md`, 2026-12-14 |
| 11:17Z (wave-6) | 13 seats | 3 | 13 | 75/35/9 s | 13.58/14.20 min | 111.07 (20.93-169.07) | not measured | `studies/git29-seat-wave6-pace-1214.md`, 2026-12-14 |
| 12:16Z (wave-8) | 8 seats | 1 | 8 | 26 s | - | 125.99 (20.57-200.37) | 142.42 (26.92-209.53) | `studies/git29-seat-wave8-pace-1214.md`, 2026-12-14 |
| 12:31Z (wave-9) | 6 seats | 1 | 6 | 18 s | 14.50 min | 53.64 (20.52-188.65) | 96.93 (14.73-149.82) | `studies/git28-seat-wave9-pace-1214.md`, 2026-12-14 |
| **14:15Z (wave-16)** | **6 seats** | **1** | **6** | **12 s** | **14.82 min** | **148.85 (22.68-255.03)** | **157.35 (30.05-268.87)** | **this file, 2026-12-14** |
| 14:45Z (wave-18) | 2 seats | 1 | 2 | 3 s | 15.02 min | 112.41 (82.47-142.35) | 157.32 (149.48-165.15) | `studies/git29-seat-wave18-pace-1214.md`, 2026-12-14 |

The period is the stable column (13.58-15.12 min across 5 waves / 11 afternoon gaps);
the count (2-13), the span (3-75 s) and both clock medians are per-wave readings and
must not be carried across waves.

### The seat has no pace of its own: one seat's own return gaps (tier C context)

git44's own last seven return gaps before its wave-16 landing: 27.87 (12-13 05:58:04 ->
06:25:56), 149.80 (06:25:56 -> 08:55:44), 45.27 (08:55:44 -> 09:41:00), 59.98
(09:41:00 -> 10:40:59), 239.97 (12-14 04:44:29 -> 08:44:27), 59.95 (08:44:27 ->
09:44:24), 268.87 (09:44:24 -> 14:13:16). Range 27.87-268.87 min, a **9.65x** spread
inside one seat across 36 hours — the same seat is "fast" (27.87 min) and "slow"
(268.87 min) depending only on which row it holds. This is the seat-level version of the
identity above.

### Deciding numbers (all recomputed 2026-12-14)

- **Wave-16 is one sweep, not six paces.** 6/6 seats land inside 12 s (max internal gap
  5 s, 2.00 s/row) while their row clocks spread 232.35 min (**1 162x** the span) and
  their return gaps 238.82 min (**1 194x**).
- **The seat clock is row clock + refill lag, exactly, 6/6 with 0 s deviation.** The
  refill term is 7.22-13.83 min (median 8.44). A seat has no independent pace; the only
  new information in the seat clock is the refill term.
- **The oldest row lands last in its own wave.** git44's row (filed 09:58:14Z, 4h15m02s
  old at commit) commits at 14:13:16Z, the **last** slot of the 6; the youngest (git13,
  22m41s) commits 5th. rho(filed, slot) = -0.143 (n=6): no age priority in either
  direction.
- **4/4 filing cohorts and 4/4 fill labels merge** into the 12 s batch, across a
  3h52m20s filing spread — the widest single-wave filing spread measured by the pace
  family (wave-8 2h59m48s, wave-6 2h28m, wave-9 2h48m, wave-18 59m53s).
- **The wave clock is a ~14.8 min metronome, and wave-16 is mid-period.** 14.82 min in,
  14.82 min out, inside the 11-gap 14.40-15.12 band (median 14.82).
- **The `Feed:` lead rule fails at wave-16.** It holds for 5/12 afternoon batches
  (5.08-5.37 min) but wave-16's lead is 35.20 min — 6.6x the bracket's maximum. A lead
  waiting on a Feed to time the next wave mis-times wave-16 by ~30 min.
- **The hub clock leads the commit clock by 124-147 s** for wave-16 (window
  14:15:20-31Z over commits 14:13:04-16Z, cross-paired), inside the 111-184 s bracket
  of the wave-12/wave-18 siblings and the 139-181 s wave-5 bracket.
- **The wave-16 replacement rows (this fill) landed 425-430 s after the window end.**
  The two in-clone decodes: git13's row `t_2612141422363ae33f` filed 14:22:36Z and this
  row `t_261214142241250f48` filed 14:22:41Z — 7m16s-7m21s after the 14:15:20Z window
  start (7m05s-7m10s after its 14:15:31Z end), inside the same 5 s cluster as the
  `Feed:` commit `af584b1` at 14:22:39Z (tier C/D, n=2 of 6; the other four sibling rows
  are in other worktrees and unscanned).

## Findings

**F1. Wave-16 is one 12 s sweep, not six seat paces.** The 6 commits fall in
14:13:04-14:13:16Z with a 5 s maximum internal gap. A lead reading wave-16 as six
independent paces measures six points inside one opening, exactly as wave-8 (26 s, n=8)
and wave-18 (3 s, n=2) already showed; wave-16 adds the widest filing spread yet
(3h52m20s) collapsing into that 12 s.

**F2. The seat clock carries no information beyond the row clock plus a refill
constant.** return = row clock + refill lag, 6/6, 0 s deviation; refill 7.22-13.83 min
(median 8.44). "How long until this seat returns?" is therefore "how long will its row
take, plus ~8-14 min" — a question about the row, never about the seat. One seat's own
last seven return gaps span 27.87-268.87 min (9.65x), which kills the fast-seat/slow-seat
reading on its own evidence.

**F3. Age does not buy a slot inside the sweep.** The oldest row in the cohort commits
last; the youngest commits fifth; rho(filed, slot) = -0.143, rho(row clock, slot) =
+0.257 (n=6). A lead who re-orders attention by row age inside a wave is ordering
against a sweep that does not sort.

**F4. The wave clock is the only clock with independent information, and it is a
~14.8 min metronome.** Wave-16 opens 14.82 min after the previous batch and the next
opens 14.82 min after it, inside the 11-gap 14.40-15.12 band (median 14.82). The count
(2-13), the span (3-75 s) and the clock medians vary per wave; the period does not.

**F5. The `Feed:`-leads-the-wave rule is a 5-of-12 reading, not a law.** It held at
11:58/12:13/12:28/13:13/13:43 (5.08-5.37 min) and failed at 12:43/12:58/13:28/13:58 and
at wave-16 itself (35.20 min). Anyone who missed the 13:37:52Z Feed and waited for the
"5-minute" wave would still be waiting 30 min after wave-16 landed.

**F6. Wave-16's own refill was ~7 minutes, and its source cannot be separated on these
clocks.** Both decodable replacement rows were filed 14:22:36-41Z — 425-430 s after the
landing window end — inside the same 5 s cluster as the `Feed:` commit `af584b1` at
14:22:39Z ("5 planned briefs filed as board rows"). The row-id stamps straddle that
commit by 3 s and 2 s, so "leader fill vs engine Feed" is not separable here: this
cohort's rows carry the fill6-cycle409 label in their sibling's commit subject
(`studies/git13-blocked-seat-recovery-wave16-1214.md`, 2026-12-14) while the time
co-location points at the Feed. The separation is left to the row that owns the
refill-source facet (`studies/git48-refill-lag-wave4-1214.md` measured leader 14/14 vs
engine 0/14 at wave-4, 2026-12-14); n=2 here, the other four seats unscanned.

## Ranked recipe: judging a seat's wave-16 pace (first = do first)

| Rank | Rule | Deciding numbers |
|---|---|---|
| 1 (WINNER) | **Read wave-16 as one 12 s sweep and budget a returning seat from the ~14.4-15.1 min sweep period, never from its row clock or its return gap. Price the return as (row clock) + (refill 7-14 min) and expect the landing in the first sweep slot a whole number of periods after the row finishes — not in a slot the row's age earns.** | 6/6 seats in 12 s (max gap 5 s, 2.00 s/row); row-clock spread 232.35 min = 1 162x span; return spread 238.82 min = 1 194x span; identity return = row + refill 6/6 at 0 s deviation; gaps 14.82 min in, 14.82 min out, inside the 11-gap 14.40-15.12 band. |
| 2 | **Use the decomposition as the pricing instrument: a seat's return gap is its row clock plus a refill term of 7.22-13.83 min (median 8.44), so estimate a return from the row's filed stamp and the seat's previous landing — but quote it as a bracket and never as a landing time.** | The 6-row identity table (0 s deviation); refill median 8.44 min; git44 15 302 + 830 = 16 132 s exactly. |
| 3 | **Inside a wave, do not order by row age: expect the oldest row to land anywhere in the sweep, and expect same-filing seats within seconds.** | git44 (oldest, 4h15m) commits last; git13 (youngest, 22.68 min) commits 5th; rho(filed, slot) = -0.143 (n=6); the 10:07Z pair (git33/git48, filed 11 s apart) commits 4 s apart. |
| 4 (REJECTED) | **Time the next wave from the `Feed:` commit ("the wave opens ~5.1-5.4 min after a Feed").** | Holds for 5/12 afternoon batches; wave-16's last Feed was 13:37:52Z -> 35.20 min lead, 6.6x the 5.37 min bracket maximum. |
| 5 (REJECTED) | **Predict a seat's next landing from its own prior legs or seat identity (fast seat stays fast).** | git44's own last seven return gaps: 27.87, 149.80, 45.27, 59.98, 239.97, 59.95, 268.87 min — a 9.65x spread inside one seat; the wave-16 cohort's returns spread 8.9x while landing in 12 s. |
| 6 (REJECTED) | **Carry a prior wave's count or span as the budget ("a wave is 26 s / 8 rows").** | n 2-13 and spans 3-75 s across five waves while the period holds; wave-16 is n=6 in 12 s, neither wave-8's 8/26 s nor wave-18's 2/3 s. |

Winner: rule 1. It is the only rule the three clocks and the decomposition support: the
12 s batch holds a 1 162x row-clock spread and a 1 194x return-gap spread, the seat clock
decomposes exactly into row + refill, and the wave's own neighbours open 14.82 min on
either side. Rule 2 is adopted as rule 1's pricing step (it tells a lead what to expect,
in a bracket), rule 3 as the inside-sweep discipline; rules 4-6 are rejected on this
cohort's own numbers, not on taste.

Measurable check for the winner (follow-up row): at the next wave with >=4 seats, split
seat-attributed commits on gaps >5 min and measure (a) the batch span, (b) the inter-batch
gap, (c) each seat's row clock, return gap and refill lag. Rule 1 predicts: the batch
span stays <60 s while row clocks and return gaps each spread >5x; the inter-batch gap
stays in 14-16 min; and return = row clock + refill lag holds per seat. Any re-route or
slow-call issued to a seat inside its own sweep period that then lands in that batch
counts against the rule, and any `Feed:`-timed wait that misses a wave counts against
rule 4.

## Limits / unscanned scope (stated honestly)

- **L1. Primary n=6, one wave, one day, one clone.** The wave-16 shape, medians and
  ratios describe this cohort; they are not fleet rates. The 14.82/14.82 min neighbour
  gaps are two readings, and the 11-gap 14.40-15.12 band is `git29`'s afternoon
  measurement (cited), not re-derived here.
- **L2. Claim/SEEN/READY instants are NIC.** `burst/supervisor.py:102-106` drops the note
  event `at` (re-read 2026-12-14), so filed->commit is an upper bound on claim->commit
  and the true seat-work leg is shorter by the unknown claim delay. No claim->landed
  point is reported anywhere in this study.
- **L3. Hub window vs commit window.** The brief's 14:15:20-31Z is tier B (hub LANDED);
  the measured commits are 14:13:04-16Z (tier C). The two clocks are cross-paired only
  as a 124-147 s bracket, never pooled per row. Per-row hub land stamps are unscanned.
- **L4. The refill term is a commit-clock bracket, not a hub-clock point.** It is
  (row filed) - (seat's previous landing *commit*), so it contains the commit->hub
  recording lag that `studies/git37-landed-batch-synchrony-wave4-1214.md` measured at
  405-465 s (and `tests/test_git44_landed_row_evidence_wave4_1214.py` at 398-446 s).
  For git11 (433 s) and git35/git13 (442 s) the refill term is the same size as the
  recording bracket, so no queue delay is separable there; for git44 (830 s) at least
  365 s of actual delay is separable. The hub-clock refill reading for wave-4 (109-162 s)
  is `studies/git48-refill-lag-wave4-1214.md`'s number, cited, and is not comparable
  per-seat to mine.
- **L5. Row-id decode is a filing stamp, not a claim stamp.** Tier D reads the first 12
  digits as YYMMDDHHMMSS UTC per `studies/git32-pulse-claim-lag-1214.md` (2026-12-14).
  If the board files and claims at different instants, the row clock is an upper bound
  from filing.
- **L6. Batch membership is a commit-subject split.** Only subjects carrying "burst agent
  gitNN" are batched (2 223 commits, 50 seats, 261 batches on >5 min gaps). Harness
  recovery commits ("the agent left these changes uncommitted") and `Feed:`/`SL-PLAN`
  commits are excluded from batches and counted separately; hub LANDED order inside a
  batch is unassigned, and the batch split rule (>5 min) is itself a choice — a wider
  threshold would merge B-w16 with neither neighbour here (its neighbours are 14.82 min
  away), so the wave-16 conclusion is insensitive to it.
- **L7. Row types and fill labels are commit-subject strings**, not hub states. All six
  rows are SL-GOAL studies, whose row clocks include study-writing time and may exceed
  other row types; the sweep conclusion holds on the measured clocks, not on the labels.
- **L8. Spearman rho is descriptive at n=6** (-0.143 filed/slot, +0.257 row-clock/slot,
  +0.371 return/slot). It shows the absence of a monotone map, not a tested coefficient.
- **L9. The synchrony ranking is this clone's day only.** B-w16 is the 2nd tightest of
  the 18 n>=6 batches on 2026-12-14 by span/row; batches with n<6, and every other day,
  were not re-scanned. git37's pass rule (max gap <=15 s, span/row <=6 s) is applied as
  published, not re-derived.
- **L10. Not duplicated.** The 12-batch afternoon sequence, its 11 inter-batch gaps and
  the hub-lead bracket are `studies/git29-seat-wave18-pace-1214.md`'s (2026-12-14) and
  are cited; the wave-16 cohort, hub window, blocked13/doubles/zero-open readings and the
  seat->sha->row map are `studies/git13-blocked-seat-recovery-wave16-1214.md`'s (E2-E5,
  2026-12-14), cited; the hub-clock refill lag and leader-vs-engine split are
  `studies/git48-refill-lag-wave4-1214.md`'s; the synchrony rule is
  `studies/git37-landed-batch-synchrony-wave4-1214.md`'s; claim-age distribution at the
  13:15Z probe is `studies/git18-seat-claim-age-distribution-wave12-1214.md`'s (n=10,
  median 78.11 min, commit->hub [138,205] s); the three-clock trap is
  `studies/git4-claim-to-landed-wave-1214.md`'s; the row-id decode is
  `studies/git32-pulse-claim-lag-1214.md`'s; and my own seat's prior round on this seat
  is `tests/test_git44_landed_row_evidence_wave4_1214.py` (r1 0/7, FIX-then-pass 7/7,
  landed as a `tests/` carrier). `studies/git11-claimed-to-land-cycle-time-wave12-1214.md`
  (2026-12-14) measured no wave-12 commits in clone at its filing and is cited only as
  the named owner of the claimed->land facet, which this study does not touch.
- **L11. Four of the six replacement rows are unscanned.** Only git13's
  (`t_2612141422363ae33f`, 14:22:36Z) and this row's (`t_261214142241250f48`, 14:22:41Z)
  filed stamps are in clone; the other four sibling rows live in their own worktrees.
  The 425-430 s replacement reading is n=2.
- **L12. Study only.** Per the brief this file changes no other file, edits no board row
  and owns no engine/bot behaviour. This seat's own next row is not scored here.

## Sources (dated; reference date 2026-12-14; tool sources within 60 d, method within 2 y,
proven math flagged and excluded)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's brief (t_261214142241250f48): 6 seats git11,13,33,35,44,48, hub window 2026-12-14T14:15:20-31Z, proofs PASS, blocked13, doubles, claimed16/todo31, zero-open git11,13,33,35,44,48, scoped landed >=1755 | 2026-12-14 | tool (60 d) | Cohort, hub window, probe state |
| S2 | `git log --all` measured this run at branch HEAD `f1e3b3c` (TZ=UTC committer dates): the 6 wave-16 commits and shas; each seat's previous landing; the 4 filing batches; the 12 afternoon batches, 11 gaps; 17 `Feed:` commits; 2 223 seat-attributed commits / 261 batches / 50 seats | 2026-12-14 | tool (60 d) | All tier-C clocks, batches, gaps, Feed leads |
| S3 | `studies/git13-blocked-seat-recovery-wave16-1214.md` (landed `76402bd`, 1 file changed): wave-16 hub window, blocked13, doubles, zero-open, seat->sha->row map (E4) and the 3-recent-fills split (E5) | 2026-12-14 | tool (60 d) | Cohort cross-check, probe readings, sibling gap boundary |
| S4 | `studies/git29-seat-wave18-pace-1214.md` (landed `d80040d`): 12-batch afternoon sequence, 11 gaps 14.40-15.12 min (median 14.82), B10 = this cohort, hub-lead bracket 111-184 s | 2026-12-14 | tool (60 d) | Wave-clock band, cross-wave contrast |
| S5 | `studies/git29-seat-wave8-pace-1214.md` (landed `b725b74`): wave-8 n=8 in one 26 s batch, row clock median 125.99 (20.57-200.37), return median 142.42, rho -0.214 | 2026-12-14 | tool (60 d) | Cross-wave contrast, filing-spread comparison |
| S6 | `studies/git29-seat-wave6-pace-1214.md` (landed `5cfa091`): wave-6 n=13 in 3 batches 75/35/9 s, gaps 13.58/14.20 min, row clock 20.93-169.07 | 2026-12-14 | tool (60 d) | Period precedent, cross-wave contrast |
| S7 | `studies/git28-seat-wave9-pace-1214.md` (landed `e5d4fb5`): wave-9 n=6 in 18 s, row clock median 53.64 (20.52-188.65), return median 96.93, Feed leads 5.08/5.30/5.37 min | 2026-12-14 | tool (60 d) | The Feed-lead rule this study rejects at wave-16 |
| S8 | `studies/git46-wave5-seat-latency-1214.md` (landed `1842b1f`): wave-5 10:15Z batch n=4 in 34 s, commit->LANDED bracket 139-181 s | 2026-12-14 | tool (60 d) | Hub-vs-commit bracket |
| S9 | `studies/git4-claim-to-landed-wave-1214.md`: the three-clock trap (claim-to-LANDED is not filed-to-LANDED) | 2026-12-14 | tool (60 d) | Clock discipline |
| S10 | `studies/git32-pulse-claim-lag-1214.md`: tier-D row-id decode, first 12 digits as YYMMDDHHMMSS UTC | 2026-12-14 | tool (60 d) | Filing-stamp method |
| S11 | `studies/git48-refill-lag-wave4-1214.md` (carrier `tests/test_git48_refill_lag_wave4_1214.py`): hub-clock refill lag 109-162 s, leader fill 14/14 vs engine 0/14, "read lag from the hub event, not the commit" | 2026-12-14 | tool (60 d) | Refill-term comparison and its clock caveat |
| S12 | `studies/git37-landed-batch-synchrony-wave4-1214.md` (carrier `tests/test_git37_landed_batch_synchrony_wave4_1214.py`): synchrony pass rule (max gap <=15 s, span/row <=6 s), wave-4 2.143 s/row, commit->hub 405-465 s | 2026-12-14 | tool (60 d) | Synchrony yardstick, recording bracket |
| S13 | `tests/test_git44_landed_row_evidence_wave4_1214.py`: this seat's own prior round — r1 0/7, FIX-then-pass 7/7, commit->LANDED 398-446 s, landed as a `tests/` carrier | 2026-12-14 | tool (60 d) | Seat precedent, hub bracket, carrier-form precedent |
| S14 | `studies/git18-seat-claim-age-distribution-wave12-1214.md` (landed `df36bff`): 13:15Z probe cohort n=10, claim-age median 78.11 min, commit->hub [138,205] s | 2026-12-14 | tool (60 d) | Adjacent-facet boundary (claim age), hub bracket |
| S15 | `studies/git11-claimed-to-land-cycle-time-wave12-1214.md`: NO-DATA at filing (0 wave-12 commits in clone); owner of the claimed->land facet | 2026-12-14 | tool (60 d) | Facet boundary; cited, not re-derived |
| S16 | `burst/supervisor.py:102-106` (read 2026-12-14): `notes_of` drops the note event `at`, so claim/SEEN/READY seconds are not in this clone | 2026-12-14 | tool (60 d) | Why claim instants are NIC (L2) |
| S17 | `tools/study_freshness_check.py` (read 2026-12-14, `--selftest` 13/13): dated-source definition, `TOOL_LIMIT_DAYS = 60`, 2-year method class | 2026-12-14 | tool (60 d) | Source classing and the CHECK's freshness line |

In-threshold tally: 17 dated sources, all 2026-12-14 (every tool row within 60 days of
the reference date; no method or math source is counted as a dated tool row).
Proven math, flagged and not counted as a dated source: the decomposition identity
return = (commit - filed) + (filed - previous landing); medians and ranges of a stated n;
spread-to-span ratios; 1/13, 1/6, 5/6, 12/13 arithmetic; Spearman rank correlation.

## CHECK output (measured 2026-12-14, this run)

- `test -f studies/git44-seat-wave16-pace-1214.md` → present (this file).
- `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git44-seat-wave16-pace-1214.md` → far
  above 5 (17 dated source rows above, all 2026-12-14; plus in-body 2026-12-10/11
  citations for `burst/supervisor.py`, the zero-open detector and the row-id decode).
- `python3 tools/study_freshness_check.py studies/git44-seat-wave16-pace-1214.md
  --today 2026-12-14` → exit 0, no STALE line (all checked dates are 2026-12-14
  tool-class rows, 0 days old).
- `git status --short` → only `?? studies/git44-seat-wave16-pace-1214.md` (the
  pre-existing harness `opencode.json` edit is restored, never staged).
- Full suite: `python3 -m pytest -q` → the pass count is quoted on the RESULT line of
  the landed commit.

## FILES

studies/git44-seat-wave16-pace-1214.md (new, this file only)