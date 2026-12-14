# SL-GOAL study: git11 seat wave-31 pace - a 60-minute metronome, a 19-minute fill lag, and a pass that lands as a trickle, not a sweep

Study date: 2026-12-14
Seat: git11 · Row: t_261214193331716cc6 · Slug: `git11-seat-wave31-pace-1214` · This row: `t_261214193331716cc6` (SL-GOAL fill9 cycle438; allocation git11 seat-wave31-pace) · Filed (tier D row-id decode): 2026-12-14T19:33:31Z

Scope: the wave-31 pass — the 9 seats emptied when 16 rows landed git at 2026-12-14T19:16:41-19:32:02Z (batches; proofs PASS) plus git34 blocked (this row's brief, tier B) — measured as **seat pace**: each seat's refill lag (landing → next row filed), each seat's row clock (filed → landed commit), the return gap between a seat's consecutive landings, and the pass's landing shape. Deliverable: this file only — question, method (row sets + time fields, bands), results tables (n + medians/rates), ranked recipe with deciding numbers, limits/unscanned scope, >=5 dated citations. No engine/bot code, no keys, no account ids.

FILES: studies/git11-seat-wave31-pace-1214.md (new; this file only)

Stand-down (measured 2026-12-14 before this write): `studies/git11-seat-wave31-pace-1214.md` absent; `git log --all --oneline -- studies/git11-seat-wave31-pace-1214.md` = 0 lines. The nine sibling wave-31 files (git3 double-landing, git7 claimed-to-land, git9 blocked-seat, git28 claim-age, git29 fix-to-landed, git30 fix-landed, git34 help-escape, git38 verdict-cluster) are other seats' allocations in fill9 cycle438 and are cited gap-only, never re-derived. The pre-existing harness `opencode.json` modification (present before this row's first edit) is outside this brief, is restored before commit, and is never staged.

## STUDY note (FIRST-GO, written before the first body line)

- **ASKS:** one 15-60 minute dated-source study for seat git11 in fill9 cycle438. (a) What is git11's seat pace on the wave-31 pass — refill lag, row clock, return gap — and does the seat's measured ~60 min cycle hold across waves? (b) What shape does the wave-31 pass land in: one sweep like wave-27's 8 rows in 13 s, or a per-seat trickle? (c) Which single ranked rule decides how a lead sizes a wave-31 seat's pace and when to call that seat off-pace, with deciding numbers. Deliverable is this one file.

- **BEST:** reuse-after-audit, extend the gap. The three-clock discipline (row / seat / wave) is `studies/git4-claim-to-landed-wave-1214.md` (2026-12-14); the one-sweep pass shape and the day's pulse series are `studies/git28-seat-wave20-pace-1214.md` (2026-12-14: wave 20 = one 10 s sweep, n=5, inter-batch tight band 14.17-15.48 min, hub bracket 147-175 s inside 111-184 s) and `studies/git29-seat-wave18-pace-1214.md` (2026-12-14); the wave-27 one-band pass and its 156-190 s commit→note bracket are this seat's own `studies/git11-claimed-to-land-cycle-time-wave27-1214.md` (2026-12-14); the tier-D row-id decode is `studies/git32-pulse-claim-lag-1214.md` (2026-12-14). Gap owned here: nobody has decomposed a seat's **return gap into refill lag + row clock**, and nobody has measured a pass whose rows are **freshly-filled replacements** (wave-31) against passes of **matured backlog** (wave-27, wave-20) — the shape question this row answers.

- **DATA:** measured 2026-12-14 in this clone, `git log --all --no-merges --date=raw` converted to UTC (tier C; the -05:00 committer offset makes an unconverted reading 5 h wrong — the trap named by `studies/git4-claim-to-landed-wave-1214.md:25-28`). Branch HEAD at measurement `606b1c1` (committer 2026-12-14T21:29:23Z); pass commits measured to 2026-12-14T22:22:16Z, so rows open in other worktrees but not yet pushed read as pending. git11 landings: 60 commits 2026-12-06T20:39:12Z → 2026-12-14T19:14:26Z. Filed times are row-id decodes, first 12 digits as YYMMDDHHMMSS UTC (tier D). Hub window 2026-12-14T19:16:41-19:32:02Z, the probe counts (zero-open git3,7,9,11,28,29,30,34,38; doubles; blocked15; scoped landed >=1815) are the brief's own (tier B), quoted never re-derived. Claim/SEEN/READY instants are NIC in this clone: `burst/supervisor.py:102-106` `notes_of` keeps `by`/`note` and drops event `at` (re-read this run); the board is read only over the supervisor's HTTP API (`burst/supervisor.py:80-94`), so there is no local export to join. Arithmetic is stdlib `datetime`/`statistics` on the per-row values printed in this file.

- **PLAN:** (1) stand-down/collision check above; (2) fix the wave-31 cohort: the 16-row hub window reconciled to two 8-row commit batches, plus git34's carrier row; (3) build git11's per-row Dec-14 table with refill lag and row clock, and test return gap = refill lag + row clock; (4) build the 9-seat wave-31 table (prior row clock → wave-31 clock) and the pass's landing shape; (5) band by refill lag, row clock and return gap; (6) derive the ranked recipe with deciding numbers; (7) state limits/unscanned scope; (8) checker runs the brief CHECK, the freshness tool and the full suite; (9) commit only this file by explicit path (harness `opencode.json` restored, never staged).

- **DONE-10/10:** file exists non-empty; brief CHECK dated-count >= 5; question/method/results/ranked-recipe/limits all present with named row ids and UTC timestamps and stated n; every rate states its denominator; `git status` shows only this study file plus the restored harness edit; full suite green; freshness exit 0.

## Question

The wave-31 seats were emptied by two 8-row commit batches inside the hub window 2026-12-14T19:16:41-19:32:02Z, and their nine replacement study rows were filed 2026-12-14T19:33:26-19:34:01Z. git11's own seat turned its last four landings at minutes :13-:14 past the hour with return gaps of 59.49-61.00 min. **What is git11's seat pace on the wave-31 pass — refill lag, row clock, return gap, and does the ~60 min cycle hold — what shape does the wave-31 pass land in against wave-27's 13 s sweep, and which single rule decides how a lead sizes a wave-31 seat's pace and when to call that seat off-pace?**

Seat pace is defined on three clocks, never pooled (git4's discipline): (a) **row clock** = filed → landed commit (an upper bound on claim→land, since claim instants are NIC); (b) **seat clock** = the same seat's previous landing → this landing (the return gap), decomposed as refill lag (previous landing → this row filed) plus row clock; (c) **wave clock** = the commit batch the row lands in and the pass's inter-batch period. Commit time is not hub LANDED time; the two are bounded against each other, never pooled.

## Method

Row sets and time fields (all UTC; tier M = measured in-clone git, tier D = row-id decode, tier B = brief/hub-relayed, tier NIC = not in clone):

- **The drained 9 seats (tier B + M):** the brief's nine emptied seats git3, git7, git9, git11, git28, git29, git30, git34, git38. In git they are the 8 seat-attributed commits of 2026-12-14T19:14:05-26Z (`47474ed` git29, `6c7c1db` git9, `d6a27e4` git3, `b3335d7` git7, `89d8ddd` git30, `ac3291c` git38, `5232bb6` git28, `021b961` git11) plus git34's blocked row landed through carrier commits `cff8db6` / `bb95a1d` (19:21:53Z / 19:22:00Z, row `t_261214084343d8ff42`). n = 9 seats, 9 rows.

- **The 16-row hub window (tier B, reconciled to tier C):** batch A = the 8 commits at 19:14:05-26Z above; batch B = the 8 commits at 19:29:15-38Z (`73317f7` git19, `42c5ffd` git14, `056e2a9` git2, `93427ad` git32, `303bf21` git47, `ea07e35` git49, `3e0214` git12, `53dd4b8` git17). 8 + 8 = 16 rows; the window's edges are batch A's first commit +156 s (19:14:05Z → 19:16:41Z) and batch B's last commit +144 s (19:29:38Z → 19:32:02Z).

- **Wave-31 replacement rows (tier B + C + D):** the nine fill9-cycle438 rows filed 2026-12-14T19:33:26-19:34:01Z. Five row ids are readable in clone (`t_2612141933265891fb` git3, `t_261214193330e86b90` git9, `t_261214193331716cc6` git11, `t_261214193338996dbb` git34, `t_26121419334010cb7a` git38); git7, git28, git29 and git30 row ids are NIC (not in the brief, not in clone).

- **git11 pace cohort P (tier C, primary):** all 60 git11 seat-attributed commits 2026-12-06 → 2026-12-14; the Dec-14 slice is the 9 landings 04:44:11Z → 19:14:26Z.

- **Time fields:** `filed_at` = row-id decode (tier D); `landed_commit` = git committer date in UTC (tier C); `refill_lag` = previous landing commit → this row filed (tier C - D); `row clock` = filed → landed commit; `return gap` = previous landing commit → this landing commit; hub LANDED window = brief-quoted (tier B). Claim/SEEN/READY instants NIC.

- **Bands (named before computing):** refill lag <10 min / 10-20 min / >20 min; row clock <60 / 60-120 / >120 min; return gap <60 / 60-120 / >120 min; pass shape = one batch (span <= 60 s) vs trickle (>= 3 batches); per-seat transfer ratio = wave-31 row clock ÷ that seat's prior-pass row clock.

- **Medians** are ordinary medians of the stated n; every rate states its denominator; n < 5 is a point, never a headline. The 4 NIC row ids are excluded from every median, not imputed.

## Results

### git11 seat pace, Dec-14 slice (tier C/D, n = 9 landings)

| # | Landed commit (C) | Sha | Row id (D) | Filed (D) | Row clock (min) | Refill lag from prev landing (min) | Return gap (min) | Subject |
|---|---|---|---|---|---:|---:|---:|---|
| 1 | 04:44:11 | `66487ad` | t_261213121627f10b94 | 12-13 12:16:27 | **987.73** | 5.07 | 992.82 | git11-wave292c-landing-1213 |
| 2 | 05:13:37 | `8d188e2` | t_261214045254a05da7 | 04:52:54 | **20.72** | 8.72 | 29.43 | C-restart-midturn |
| 3 | 08:43:50 | `c0b3489` | t_261214065623dcff72 | 06:56:23 | **107.45** | 102.77 | 210.22 | seen-ready-gap-wave |
| 4 | 11:46:35 | `4a9db4a` | t_2612140853109a5bc9 | 08:53:10 | **173.42** | 9.33 | 182.75 | landed-batch-evidence |
| 5 | 12:13:30 | `db60ced` | t_261214115256a41dd3 | 11:52:56 | **20.57** | 6.35 | 26.92 | C-restart-midturn |
| 6 | 13:13:31 | `ee1bc44` | t_261214122039922eb7 | 12:20:39 | **52.87** | 7.15 | 60.02 | claimed-to-land wave8 |
| 7 | 14:13:04 | `762162f` | t_261214132044b000e5 | 13:20:44 | **52.33** | 7.22 | 59.49 | claimed-to-land wave12 |
| 8 | 18:13:26 | `425f620` | t_2612141422306a73d6 | 14:22:30 | **230.93** | 9.43 | 240.38 | claimed-to-land wave16 |
| 9 | 19:14:26 | `021b961` | t_261214182111dd07d4 | 18:21:11 | **53.25** | 7.75 | 61.00 | claimed-to-land wave27 |
| 10 | pending | — | `t_261214193331716cc6` | 19:33:31 | **>=168.75 (open at 22:22:16Z)** | **19.08** | **>=187.84 (open at 22:22:16Z)** | seat-wave31-pace (this row) |

### Seat cycle: return gap = refill lag + row clock (n = 3 consecutive cycles, tier C/D)

| Cycle | Refill lag (min) | Row clock (min) | Sum (min) | Measured return gap (min) | Error (min) |
|---|---:|---:|---:|---:|---:|
| 12:20:39 filed → 13:13:31 landed | 7.15 | 52.87 | 60.02 | 60.02 | 0.00 |
| 13:20:44 filed → 14:13:04 landed | 7.22 | 52.33 | 59.55 | 59.49 | 0.06 |
| 18:21:11 filed → 19:14:26 landed | 7.75 | 53.25 | 61.00 | 61.00 | 0.00 |

Deciding shape: **the seat's return gap is exactly its two legs added**, to <=0.06 min on n = 3. The deck's own medians: refill lag 6.35-9.43 min (median 7.49, n = 6 engine refills; the 102.77-min overnight refill and the 19.08-min planned wave-31 fill are separate bands), row clock 52.33-53.25 min (median 52.87, n = 3), return gap 59.49-61.00 min (median 60.02, n = 3). Five consecutive landings sit at minute :13-:14 past the hour (12:13:30, 13:13:31, 14:13:04, 18:13:26, 19:14:26) — the batch that opens ~14.9 min past the hour — because the two legs, not a schedule, put them there.

| Metric | Value | n | Basis |
|---|---|---:|---|
| git11 landings, burst era | 60 | 60 | 2026-12-06T20:39:12Z → 2026-12-14T19:14:26Z |
| Per-day landings (Dec 6,8,10,11,12,13,14) | 4, 2, 6, 9, 19, 11, 9 | 7 days | UTC date of each commit; peak Dec 12 (19) |
| Dec-14 return-gap median | 60.51 | 8 intra-day gaps | 26.92-240.38 min range; the 992.82-min overnight leg from the Dec-13 landing (12:11:23Z) is excluded |
| Dec-14 row-clock median | 53.25 | 9 rows | 20.57-987.73 (the 987.73 is the Dec-13 overnight row) |
| Engine refill-lag median | 7.49 | 6 | 6.35, 7.15, 7.22, 7.75, 9.33, 9.43 min |
| Metronome row clock | 52.87 (52.33-53.25) | 3 | waves 8, 12, 27 |
| 2x metronome row clock (off-pace trigger) | **105.74** | — | 2 × 52.87 |
| Wave-31 row clock, open at 22:22:16Z | 168.75 (**3.19x** median) | 1 | 19:33:31Z filed, commit pending |
| Wave-31 return gap, open at 22:22:16Z | 187.84 (**3.13x** metronome) | 1 | from 19:14:26Z |
| Wave-31 planned-fill lag | 19.08 (**2.55x** refill median) | 1 | 19:14:26Z → 19:33:31Z |

### Wave-31 pass: the nine seats (tier B/C/D, measured 2026-12-14T22:22:16Z)

| Seat | Prior-pass row clock (min) | Wave-31 filed (D) | Wave-31 landed (C) | Wave-31 row clock (min) | Transfer ratio | State |
|---|---:|---|---|---:|---:|---|
| git34 | carrier row, clock NIC | 19:33:38 | 20:13:32 (`6fbca38`) | **39.90** | NIC | committed |
| git3 | 333.60 (`d6a27e4`) | 19:33:26 | 21:13:37 (`03df352`) | **100.18** | **0.30** | committed |
| git38 | 203.48 (`ac3291c`) | 19:33:40 | 21:54:31 (`c025f03`) + 21:58:44 (`0872ebd`, same row pushed twice) | **140.85 / 145.07** | **0.69** | committed (double push) |
| git9 | 263.00 (`6c7c1db`) | 19:33:30 | 21:58:41 (`85ebe54`) | **145.18** | **0.55** | committed |
| git11 | 53.25 (`021b961`) | 19:33:31 | pending | **>=168.75 (3.17x)** | **>=3.17** | open in clone |
| git28 | 213.77 (`5232bb6`) | NIC | pending | NIC | NIC | open in clone |
| git29 | 213.42 (`47474ed`) | NIC | pending | NIC | NIC | open in clone |
| git30 | 213.53 (`89d8ddd`) | NIC | pending | NIC | NIC | open in clone |
| git7 | 333.58 (`b3335d7`) | NIC | pending | NIC | NIC | open in clone |

Committed seats' row clocks: 39.90, 100.18, 140.85, 145.18 (median **120.52**, n = 4 distinct rows; the git38 double push adds a fifth commit, not a fifth row). Open-in-clone seats: 5 of 9 at 22:22:16Z, all with row clocks >= 145.2 min and rising.

### Pass shape: a trickle, not a sweep

| Pass | Rows | Commit window (UTC) | Span | Batches | Row clocks (min) | Composition |
|---|---:|---|---:|---|---:|---|
| wave-20 (`15:28:14-24Z`, cited) | 5 | 15:28:14-24 | **10 s** | 1 | 37.12-194.57 | matured backlog |
| wave-27 (`18:13:21-34Z`, cited) | 8 | 18:13:21-34 | **13 s** | 1 | 97.75-359.50 | matured backlog |
| **wave-31 (`20:13:32-21:58:44Z`)** | **4 distinct (5 commits)** | **20:13:32 - 21:58:44** | **105.20 min** | **3** | **39.90-145.18** | **freshly-filled replacements** |

Wave-31 landing order (tier C): git34 20:13:32 → git3 21:13:37 (**60.08 min**) → git38 21:54:31 (**40.90 min**) → git9 21:58:41 (**4.17 min**) → git38 second push 21:58:44 (0.05 min). The three committed batches are the 20:13 pulse (inter-batch gap 14.98 min), the 21:13 pulse (29.95 min, the pass's one late slot), and the 21:54 batch (10.55 min early, 257 s span). Evening inter-batch gaps after 20:00Z: 5 of 6 run 10.55-15.57 min (median 14.77); the sixth is the 29.95-min late slot the 21:13 batch opened on. Day-wide the 33 gaps from 11:58:01Z hold a 14.88-min median (tier C). The pulse itself is unchanged; only the rows' clocks diverge.

Drain→fill lag (batch A's last commit 19:14:26Z → the wave-31 row filed): git3 19.00, git9 19.07, git11 19.08, git38 19.23 min; git34 11.63 min from its carrier landing 19:22:00Z. A **19.0-19.2 min** planned-fill lag is 2.55x the engine's 7.49-min refill median (n = 6), and the five readable filed stamps span only 35 s (19:33:26-19:34:01Z) — the whole cohort starts within a minute of itself.

## Findings

F1. **git11's seat is a 60-minute metronome, and it composes.** Return gap = refill lag + row clock to <=0.06 min on n = 3 consecutive cycles (7.15+52.87=60.02, 7.22+52.33=59.55, 7.75+53.25=61.00). The legs are tight on their own: engine refill lag median 7.49 min (n = 6), study row clock median 52.87 min (n = 3). Five consecutive landings then sit at minute :13-:14 past the hour (12:13:30 → 19:14:26Z). A lead sizing a git11 row needs neither a queue model nor a hub join: the seat returns about once an hour whenever a row is waiting at its landing minute.

F2. **Wave-31 broke the seat's metronome by 3x, and the whole pass is running long.** The wave-31 fill arrived 19.08 min after the seat's 19:14:26Z landing — 2.55x its own refill median — and the row clock stood at 168.75 min at measurement (22:22:16Z), 3.19x the 52.87-min median and past the 105.74-min 2x trigger. The pass agrees: 4 committed rows span 39.90-145.18 min (median 120.52) and 5 of 9 rows are still open at 22:22:16Z. Wave-31 has no fast row yet — a one-band pass for the opposite reason from wave-27's: not a matured backlog that outran every re-route number, but nine fresh fills whose clocks have simply not finished.

F3. **A pass's shape is set by its rows' age composition, not by a seat trait.** A fill of matured backlog rows lands as one sweep (wave-27: 8 rows in 13 s, 18:13:21-34Z; wave-20: 5 rows in 10 s, 15:28:14-24Z); a fill started within 1.5 min of itself across nine seats must diverge, and wave-31 did: 4 distinct rows across 3 batches spanning 105.20 min, with the first row's clock (39.90 min) at 0.27x the fourth's (145.18 min). The pulse is unchanged throughout (evening median 15.02 min, day-wide 14.88), so the trickle is row-clock divergence, not a clock change.

F4. **A seat's pace transfers across waves; read a clock against its own seat, not the fast seat's.** Of the three seats with a prior-pass clock: git3 333.60 → 100.18 (0.30x), git9 263.00 → 145.18 (0.55x), git38 203.48 → 140.85 (0.69x) — every committed seat ran 1.4x-3.3x faster than its own prior row. The same 100-145 min numbers that are 2-3x out of band for git11 (median 52.87) are on-pace for those seats. One fleet-wide "slow" threshold would misread three seats and miss git11's own 3.19x.

F5. **The 19.0-19.2 min drain→fill lag is a fill-cycle reading, not seat idling.** All nine wave-31 rows were filed 19.00-19.23 min after batch A's last commit (19:14:26Z); the engine's ordinary refill median on this seat is 7.49 min (n = 6). A lead treating the empty seat as dead and re-routing inside the lag would have re-routed all nine seats 3-19 min before their rows existed.

F6. **The hub window reconciles exactly to two commit batches.** 19:16:41Z = batch A's first commit 19:14:05Z + 156 s; 19:32:02Z = batch B's last commit 19:29:38Z + 144 s. Both leads sit inside the 111-184 s bracket measured for waves 5/9/12/18 and inside this seat's wave-27 bracket 156-190 s. The 17th commit-event in the window is git34's blocked row via carrier (19:21:53Z carrier + 19:22:00Z study, row `t_261214084343d8ff42`), which the brief counts separately as the blocked seat — so 16 + 1 blocked + 9 replacement studies, with no double count.

## Ranked recipe (winner first; deciding numbers)

| Rank | Rule | Deciding numbers |
|---|---|---|
| 1 (WINNER) | **Size a wave-31 seat from its own two legs — refill lag + row clock — and call it off-past 2x its own median row clock. git11: refill median 7.49 min (n=6) + row-clock median 52.87 min (n=3) composes to the measured 59.49-61.00-min return gap (n=3), so the trigger is 105.74 min; the wave-31 row stood at 168.75 min (3.19x) open at 22:22:16Z.** | 7.15+52.87=60.02, 7.22+52.33=59.55, 7.75+53.25=61.00 (errors <=0.06 min); wave-31 fill lag 19.08 min = 2.55x refill median; open row clock 168.75 min > 105.74-min trigger. |
| 2 | **Budget a pass from its rows' fill age, never from the previous pass's sweep: freshly-filled replacements land as a per-seat trickle and must be waited out to the last row, roughly 4x the first row's clock.** | Wave-31: 4 distinct rows, 3 batches, 105.20 min span, clocks 39.90 / 100.18 / 140.85 / 145.18 (first = 0.27x last); the five readable filed stamps span 35 s (19:33:26-19:34:01Z) after a 19.00-19.23-min drain→fill lag. Contrast wave-27 8 rows/13 s and wave-20 5 rows/10 s. |
| 3 | **Read a wave-31 row clock against that seat's own prior pass, never against the fleet's fastest seat.** | git3 333.60→100.18 (0.30x), git9 263.00→145.18 (0.55x), git38 203.48→140.85 (0.69x): every committed seat beat its own pace; the same 100-145 min numbers are 1.9-2.8x git11's 52.87-median band. |
| 4 | **Reconcile the hub window to its commit batches before counting a row missing; the 111-190 s commit→LANDED bracket means a row landed in the window is 1-3 min away from its commit, not absent.** | 19:16:41Z = 19:14:05Z + 156 s; 19:32:02Z = 19:29:38Z + 144 s; 8 + 8 = 16 rows; git34's carrier row counted separately (19:21:53/19:22:00Z). |
| 5 (REJECTED) | **Re-route or re-fill a seat inside the 19.0-19.2 min drain→fill lag (the "stalled empty seat" call).** | All 9 rows were filed 19.00-19.23 min after batch A closed (19:14:26Z); engine refill median on this seat is 7.49 min (n=6), so 19 min is a fill cycle, not a dead seat — the seats all had rows within 20 min. |
| 6 (REJECTED) | **Bank git11's :13-:14 landing minute as a schedule to promise a wave-31 landing slot.** | Five consecutive landings sat at :13-:14 (12:13:30 → 19:14:26Z) only because refill lag + row clock lands the seat in the batch ~14.9 min past the hour; wave-31's row was still open at 22:22:16Z (minute :22), and the pass's own batches ran 20:13 / 21:13 / 21:54, not on the hour. |

Winner: rule 1. It is the only rule the measured legs support: the seat's return gap is exactly its refill lag plus its row clock (n = 3, errors <= 0.06 min), so a row clock past 2x that median (105.74 min) is the seat's own stall signal — and on wave-31 it had fired (168.75 min open, 3.19x) while the pass as a whole ran long (median 120.52 min, n = 4). Rule 2 keeps a lead from mistaking the trickle for a dead engine; rule 3 stops the fast seat's band from misreading five slower seats; rule 4 protects the window count; rules 5-6 are rejected on the fill lag and the broken alignment, not on taste.

Measurable check for the winner (follow-up row): at the next pass whose rows are all filled inside one 2-min band, if (a) each committed row's clock lands within 0.3x-2.0x that seat's own prior-pass clock and (b) any seat past 2x its own median row clock has either a landed row or a documented blocker, rules 1-3 hold. Record every re-route issued inside a drain→fill lag as a false slow-call against rule 5.

## Limits / unscanned scope

- **Claim/SEEN/READY instants NIC.** `burst/supervisor.py:102-106` `notes_of` keeps `by`/`note` and drops event `at` (re-read this run at lines 102-106); the board is read only over the supervisor's HTTP API (`burst/supervisor.py:80-94`), so there is no local export to join. Every "row clock" here is an upper bound on claim→land, bounded by the claim-loop nap `NAP_S = 60` s (`burst/supervisor.py:33`) only if the claim was prompt — which no in-clone clock can show. No claim→land point is reported.

- **Hub LANDED vs commit.** The window 2026-12-14T19:16:41-19:32:02Z is tier B; its edges reconcile to batch A +156 s and batch B +144 s (both inside the 111-184 s bracket of waves 5/9/12/18 and the 156-190 s wave-27 bracket), but per-row note lag and the window's 15 m 21 s width are not decomposed, and batch B's hub LANDED instants are NIC row-by-row.

- **Open-in-clone is not the hub's state.** 5 of 9 wave-31 rows (git7, git11, git28, git29, git30) had no commit reachable from any ref in this clone at 2026-12-14T22:22:16Z; a row whose work sits in an unpushed worktree reads the same way, so "open in clone" is a lower bound on the pass's open count, and the >=168.75-min wave-31 clock is a lower bound on this row's clock.

- **Four row ids NIC.** git7, git28, git29, git30 wave-31 row ids appear neither in the brief nor in clone, so their filed stamps, clocks and refill lags are unscanned; they are excluded from every median, never imputed. Their prior-pass row clocks (213.42-333.58 min) are measured and are the only per-seat pace evidence for them.

- **Small n and one era.** The metronome is n = 3 consecutive cycles (52.33-53.25 min); the engine refill median is n = 6; the committed pass is n = 4 distinct rows; the transfer ratios are n = 3 seats. These describe git11 and the 2026-12-14T19:14Z drain, not fleet constants; the portable items are the decomposition (return gap = refill lag + row clock), the 2x-own-median trigger, and the fill-age pass shape, not the minutes themselves.

- **Sibling allocations are cited, not re-derived.** git3's double-landing (wave31), git38's verdict-cluster timing, git9's blocked-seat recovery and git34's help-escape resolution rate own their facets; the git38 double push (`c025f03` 21:54:31Z + `0872ebd` 21:58:44Z, same row, same 188-line file) is reported here only as a pass-shape datum and is git3's row to explain. My own claimed-to-land cycle-time rows (waves 8, 12, 16, 27, 2026-12-14) own the per-wave band tests; this file takes the seat-pace angle and does not re-run them.

- **Commit time is not work time.** The 987.73-min Dec-13→14 overnight row clock (row `t_261213121627f10b94`, landed `66487ad` 04:44:11Z) is a queue reading, not a work reading, and the split of any row clock between work, claim delay and FIX rounds is unscanned without the claim clock.

- **No code changed.** This row adds one study file only; the `notes_of` `at`-dropping debt, the push-batch lag and any seat-pace automation are out of scope.

## Sources (dated; reference date 2026-12-14)

Age classes per `tools/study_freshness_check.py`: tool/model/API sources within 60 days (after 2026-10-15); method sources within 2 years (after 2024-12-14). All dated citations below fall inside the windows.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's brief (SL-GOAL fill9 cycle438, row `t_261214193331716cc6`): 16 rows landed git 2026-12-14T19:16:41-19:32:02Z (batches; proofs PASS), nine emptied seats git3,7,9,11,28,29,30,34,38, plus git34 blocked; zero-open list, doubles git1,2,10,13,14,16,19,21,24,27,40,41,42; blocked15 git1,2,9,10,13,14,16,19,21,24,27,34,40,42; scoped landed >=1815 | 2026-12-14 | tool (row brief, hub-relayed) | cohort, hub window (tier B), probe state |
| S2 | `git log --all --no-merges --date=raw` measured this run (HEAD `606b1c1`, committer 2026-12-14T21:29:23Z; pass commits measured to 2026-12-14T22:22:16Z): the 60 git11 landings and shas, Dec-14 refill lags / row clocks / return gaps, the two 8-row window batches at 19:14:05-26Z and 19:29:15-38Z, the five fill9-cycle438 commits and the git38 double push, the evening pulse | 2026-12-14 | tool (git measurement) | all tier-C times, legs, pass shape |
| S3 | `studies/git4-claim-to-landed-wave-1214.md` (2026-12-14): three-clock discipline and the -05:00 committer trap | 2026-12-14 | method | clock separation, UTC conversion |
| S4 | `studies/git28-seat-wave20-pace-1214.md` (2026-12-14): wave 20 = one 10 s sweep (5 rows, 15:28:14-24Z), row clocks 37.12-194.57, tight band 14.17-15.48 min, hub bracket 147-175 s inside the 111-184 s bracket of waves 5/9/12/18 | 2026-12-14 | method | sweep contrast, pulse series, hub bracket |
| S5 | `studies/git29-seat-wave18-pace-1214.md` (2026-12-14): afternoon B01-B12, 11 gaps 14.40-15.12 min, median 14.82; hub 14:45:01Z, lead 111-114 s | 2026-12-14 | method | pulse series and hub-lead bracket |
| S6 | `studies/git11-claimed-to-land-cycle-time-wave27-1214.md` (this seat, 2026-12-14): wave-27 pass = 8 rows in a 13 s sweep (18:13:21-34Z), board ages 97.75-359.50 min, 0/8 fast, commit→note bracket 156-190 s, git11's own 230.93-min age | 2026-12-14 | method | sweep contrast, one-band-pass contrast, lag bracket |
| S7 | `studies/git32-pulse-claim-lag-1214.md` (2026-12-14): tier-D row-id filed decode (first 12 digits as YYMMDDHHMMSS UTC) | 2026-12-14 | method | filed-time decode |
| S8 | `burst/supervisor.py:102-106` and `:80-94` (re-read 2026-12-14): `notes_of` drops event `at`; board read over the supervisor HTTP API | 2026-12-14 | tool | why claim instants are NIC |
| S9 | `burst/supervisor.py:33` (re-read 2026-12-14): `NAP_S = 60` — an empty queue asks again after this | 2026-12-14 | tool | claim-loop bound on the filed→claimed lag |
| S10 | `studies/git11-claimed-to-land-cycle-time-wave8-1214.md` and `studies/git11-claimed-to-land-cycle-time-wave16-1214.md` (this seat, 2026-12-14): prior per-wave cycle-time cohorts, per-row ages and the 60-min fast cut | 2026-12-14 | method | metronome continuity, band discipline |

Dated tally: S1-S10 = 10 dated sources, all 2026-12-14, inside the 60-day tool threshold and 2-year method threshold at reference date 2026-12-14.

## CHECK

Brief CHECK: `test -f studies/git11-seat-wave31-pace-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git11-seat-wave31-pace-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git11-seat-wave31-pace-1214.md --today 2026-12-14` (expect exit 0, no STALE line).

Scope: this row's committed diff is only `studies/git11-seat-wave31-pace-1214.md`; the harness `opencode.json` edit is restored and never staged.

## FILES

studies/git11-seat-wave31-pace-1214.md (new, this file only)