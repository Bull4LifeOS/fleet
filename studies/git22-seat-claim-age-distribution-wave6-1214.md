# git22 seat-claim-age-distribution-wave6 1214: how old are the seats' current claims at the 11:17Z probe, and where should the next fill go?

Study date: 2026-12-14

Slug: `git22-seat-claim-age-distribution-wave6-1214` · Seat: git22 · This row: `t_261214113433dc7df1`
(SL-GOAL fill18 cycle394, allocation git22 seat-claim-age-distribution-wave6) · Subject: the 36 git
seats still holding claimable rows at the 2026-12-14T11:17Z probe, their claim-age ceilings measured
against each seat's last own landing, and the 14 zero-open seats the 14 replacement studies are filed onto.

FILES: studies/git22-seat-claim-age-distribution-wave6-1214.md (new; this row's only changed file)

## STUDY note (FIRST-GO, five parts, written before the first body line)

The kit preamble names `tools/test_study_door.py` as this note's check; that path is absent in this
clone (measured 2026-12-14: `tools/` holds only `study_freshness_check.py`), so the note ships inside
the deliverable, the established pattern of the sibling 2026-12-14 studies, and no door pass is claimed.

- **ASKS:** One new study file for seat git22, fill18 cycle394. Question: at probe
  2026-12-14T11:17Z, after 13 rows landed at hub 10:46-11:15Z (git2,5,21,22,23,24,25,26,28,29,30,49,50),
  what is the distribution of how long the still-loaded seats have held their current claims, which
  seats sit in the tail, and where should the 14 replacement studies be filed? End in a ranked rule
  with deciding numbers. Deliverable: this one file only; no engine/bot code, keys or account ids.
- **BEST:** Reuse-after-audit, extend the gap. Predecessors already settle the claim clocks:
  `studies/git4-claim-to-landed-wave-1214.md` (2026-12-14, the 04:13Z wave's claim-to-LANDED
  distribution and the three-clock trap: filed vs claimed vs landed), `studies/filing-claim-latency-1210.md`
  (2026-12-11, claim-leg splitting) and `studies/git13-claim-latency-scoreband-1214.md` (2026-12-14,
  claim latency by score band). None measures the *current* claims' ages at a probe, nor prices the
  11:17Z empty-vs-loaded split; that is this row's gap. The 14 replacement studies' allocation
  (git1,2,5,21,22,23,24,25,26,28,29,30,49,50) is cited as the fill decision being tested, not duplicated.
- **DATA:** Tier B (this row's brief, 2026-12-14): probe 11:17Z, claimed 34 / todo 8 / blocked 12;
  zero-open git1,2,5,21,22,23,24,25,26,28,29,30,49,50; doubles git3,4,6,7,8,9,10,13,14,16,19,27,40,42;
  blocked git1,2,10,13,14,16,19,21,24,27,40,42 (HELP originals). Tier M (measured this run, stdlib
  `datetime` over `git log --first-parent` at HEAD `f8b0d92`, committer 2026-12-14T11:13:07Z): the 13
  wave-6 study landings 10:43:21Z-11:13:07Z and every seat's last own commit before the probe. Tier D:
  row-id decode (digits = YYMMDDHHMMSS UTC); this row filed 11:34:33Z, 17.5 min after the probe.
  Tier NIC: hub `claimed_at` / reclaim seconds, and the row ids of the 34 claimed rows (no board
  export exists here; `burst/supervisor.py:102-106` `notes_of` drops the event `at`).
- **PLAN:** (1) stand-down check; (2) reconcile the brief's claimed/todo/blocked/double/zero-open
  numbers into seats and rows; (3) compute each loaded seat's claim-age ceiling = 11:17Z − last own
  landing, with the 13 landed rows' filed->land lifetime as the independent cross-check; (4) band the
  36 ceilings against the measured lifetime range; (5) rank the fill/staleness rules with deciding
  numbers; (6) brief CHECK + freshness + full suite via the checker; (7) commit only this file.
- **DONE-10/10:** file non-empty; brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5 (many dated
  citations); question, method (row sets + time fields + bands), results tables (n + medians/rates),
  ranked recipe with deciding numbers, limits/unscanned scope all present; `git status` shows only this
  file added (pre-existing harness `opencode.json` edit restored, never staged); full suite green.

## Stand-down and prior-work check (measured 2026-12-14, before the first body line)

`test -e studies/git22-seat-claim-age-distribution-wave6-1214.md` -> ABSENT before this write;
`git log --all --oneline -- studies/git22-seat-claim-age-distribution-wave6-1214.md` -> 0 lines.
`grep -ril 'claim age|claim-age' studies/` -> no study owns this slug or this question. The nearest
in-tree studies measure a different wave or a different clock (cited above and in Sources); none is
duplicated. The pre-existing harness `opencode.json` modification (present before this row's first
edit, gitignored but tracked at base) is restored before commit and never staged.

## Question

At probe 2026-12-14T11:17Z the git fleet reads **claimed 34 / todo 8 / blocked 12** across 50 seats,
with 14 seats zero-open and 14 seats doubled (brief, tier B). Thirteen rows have just landed at hub
10:46-11:15Z, emptying those seats. So: **for the seats that did *not* just land, how old are their
current claims, which seats sit in the tail, and where should the lead file the next rows — onto the
zero-open seats or onto the already-loaded ones?**

Sub-questions:
- (a) How do the brief's counts reconcile into seats and rows (claimed vs todo vs blocked, singles vs doubles)?
- (b) What is the distribution of claim age at the probe, and which band holds the tail?
- (c) Does the estimated claim age agree with the lifetime of the rows that just landed (the independent check)?
- (d) Ranked rule: fill zero-open first, and when (if ever) should an old claim be re-read or re-routed?

The trap this study avoids: four clocks are not one. **Filed** is a row-id decode; **claimed** is a
hub event not in this clone; **landed** is a git committer time; **seat-last-work** is the seat's last
own commit. Subtracting across them is the error `studies/git4-claim-to-landed-wave-1214.md`
(2026-12-14) names the three-clock trap. This study uses only the seat clock, with the filed clock as
a lower bound and the landed rows as a cross-check, and never pools them into one number.

## Method

**Row sets.**

- **Loaded set L36 (primary), n=36 seats.** Every git seat holding at least one claimable row
  (`todo`/`open`/`claimed`) at the probe. Derived from the brief: 50 seats − 14 zero-open = 36.
  Of the 36, 8 are blocked-and-loaded (git10,13,14,16,19,27,40,42), 6 are non-blocked doubles
  (git3,4,6,7,8,9), and the remaining 22 are singles.
- **Zero-open set Z14, n=14 seats.** git1,2,5,21,22,23,24,25,26,28,29,30,49,50 (brief). 13 of the 14
  are the wave-6 landers; git1 is zero-open while blocked, not because it landed (its last own commit
  is 09:43:40Z, 93.3 min before the probe).
- **Landed set W13, n=13 rows.** The wave-6 study landings on HEAD `f8b0d92`: git2 `t_2612141022257c61cc`,
  git22 `t_26121408531338fad3`, git28 `t_261214085317a77f0c`, git29 `t_261214085319f31ad4`,
  git23 `t_261214085315b8029f`, git30 `t_261214085320635994`, git50 `t_261214103338b66d52`,
  git25 `t_261214103334806a91`, git49 `t_261214103336025625`, git5 `t_2612141033327b169c`,
  git26 `t_261214082405104828`, git21 `t_261214084339ebdc58`, git24 `t_261214082403818f8c`.

**Time fields.**
- Probe instant: 2026-12-14T11:17Z (tier B).
- Seat-last-work `L(seat)`: committer time (UTC) of the seat's most recent first-parent commit on HEAD
  `f8b0d92` (tier M). This is the last row the seat finished/landed; its next claim must start at or
  after it, so **claim-age ceiling = probe − L(seat)** is an upper bound on the true hub claim age.
- Filed `F(row)`: row-id digits as YYMMDDHHMMSS UTC (tier D). Claim cannot predate filing, so the true
  claim age is also ≤ probe − F(row); only the landed rows have their ids in this clone.
- Landed `land(row)`: git committer time of the squash/study commit (tier M). Filed->land is the row's
  observed holding lifetime, the independent cross-check on the ceilings.

**Bands** (keyed to the board's own constant and the measured lifetime range, no new cap invented):
- **Y** ≤ 20 min (`IDLE_S`, `burst/supervisor.py:32`): a seat that landed within one idle timeout.
- **M** 20-60 min: survived one idle timeout but below the measured slow-row cohort.
- **L** 60-111 min: below the slow cohort's median filed->land lifetime (111.1 min).
- **H** 111-169.1 min: inside the slow cohort's observed lifetime range (111.0-169.1 min).
- **X** > 169.1 min: above every row lifetime observed in the 13-row sample.

Medians are ordinary medians of the stated n; bands state their denominators; a band with n<5 is
reported as a point, never a rate.

## Results

### 1. Count reconciliation (the brief's numbers fit 50 seats exactly)

| Seat class | Seats | Claimable rows each | Claimable rows | Blocked rows |
|---|---:|---:|---:|---:|
| Zero-open, landed in wave-6 | 10 (git5,22,23,25,26,28,29,30,49,50) | 0 | 0 | 0 |
| Zero-open, blocked only | 4 (git1,2,21,24) | 0 | 0 | 4 |
| Blocked-and-loaded (doubles) | 8 (git10,13,14,16,19,27,40,42) | 1 | 8 | 8 |
| Non-blocked doubles | 6 (git3,4,6,7,8,9) | 2 | 12 | 0 |
| Non-blocked singles | 22 | 1 | 22 | 0 |
| **Total** | **50** | — | **42 = 34 claimed + 8 todo** | **12** |

The identity holds exactly: 42 claimable + 12 blocked rows across 50 seats, 36 seats holding claimable
rows (8+6+22), 14 doubles (8+6), 14 zero-open (10+4). It also explains the apparent overlap between the
brief's zero-open list and blocked list: the 4 blocked-only seats are zero-open (no claimable row), while
the 8 blocked-and-loaded seats are doubled (one blocked + one claimable) and therefore not zero-open.

### 2. Claim-age ceiling per loaded seat (n=36; probe 11:17Z)

Sorted oldest first. `L` = last own landing (tier M); ceiling = 11:17Z − L.

| Seat | L (UTC, 2026-12-14) | Ceiling (min) | Band |
|---|---|---:|---|
| git20 | 07:59:30 | 197.5 | X |
| git17 | 08:16:07 | 180.9 | X |
| git12 | 08:31:40 | 165.3 | H |
| git15 | 08:31:42 | 165.3 | H |
| git11 | 08:43:50 | 153.2 | H |
| git18 | 08:44:02 | 153.0 | H |
| git6 | 09:12:57 | 124.0 | H |
| git8 | 09:13:00 | 124.0 | H |
| git3 | 09:13:04 | 123.9 | H |
| git4 | 09:13:22 | 123.6 | H |
| git9 | 09:13:29 | 123.5 | H |
| git7 | 09:13:35 | 123.4 | H |
| git47 | 09:44:05 | 92.9 | L |
| git10 | 09:44:07 | 92.9 | L |
| git45 | 09:44:10 | 92.8 | L |
| git42 | 09:44:13 | 92.8 | L |
| git35 | 09:44:16 | 92.7 | L |
| git38 | 09:44:19 | 92.7 | L |
| git44 | 09:44:24 | 92.6 | L |
| git48 | 09:57:56 | 79.1 | L |
| git32 | 09:57:59 | 79.0 | L |
| git39 | 09:58:01 | 79.0 | L |
| git43 | 09:58:03 | 79.0 | L |
| git31 | 09:58:05 | 78.9 | L |
| git37 | 09:58:07 | 78.9 | L |
| git40 | 09:58:09 | 78.8 | L |
| git33 | 09:58:11 | 78.8 | L |
| git36 | 09:58:13 | 78.8 | L |
| git27 | 09:58:15 | 78.8 | L |
| git34 | 09:58:17 | 78.7 | L |
| git19 | 09:58:19 | 78.7 | L |
| git13 | 09:58:21 | 78.7 | L |
| git14 | 09:58:26 | 78.6 | L |
| git41 | 10:13:01 | 64.0 | L |
| git16 | 10:13:05 | 63.9 | L |
| git46 | 10:13:35 | 63.4 | L |

**Summary (n=36):** median **92.65 min**, p25 78.8, p75 123.8, range 63.4-197.5.
**Bands:** Y 0/36 (0.0%); M 0/36 (0.0%); L 24/36 (66.7%); H 10/36 (27.8%); X 2/36 (5.6%).

### 3. Zero-open seats (n=14) for contrast

| Seat | L (UTC, 2026-12-14) | Age since last landing (min) | Why zero-open |
|---|---|---:|---|
| git26 | 11:12:58 | 4.0 | wave-6 lander |
| git21 | 11:13:00 | 4.0 | wave-6 lander |
| git24 | 11:13:07 | 3.9 | wave-6 lander |
| git5 | 10:58:46 | 18.2 | wave-6 lander |
| git49 | 10:58:39 | 18.4 | wave-6 lander |
| git25 | 10:58:18 | 18.7 | wave-6 lander |
| git50 | 10:58:11 | 18.8 | wave-6 lander |
| git30 | 10:44:36 | 32.4 | wave-6 lander |
| git23 | 10:44:29 | 32.5 | wave-6 lander |
| git29 | 10:44:23 | 32.6 | wave-6 lander |
| git28 | 10:44:21 | 32.6 | wave-6 lander |
| git22 | 10:44:13 | 32.8 | wave-6 lander |
| git2 | 10:43:21 | 33.6 | wave-6 lander |
| git1 | 09:43:40 | 93.3 | blocked (not a lander) |

Median 25.6 min (range 3.9-93.3; n=14). Removing the blocked git1 point, the 13 landers span 3.9-33.6 min.

### 4. Independent cross-check: the 13 rows that just landed (n=13)

Filed->land for the wave-6 cohort. This is the actual holding lifetime of rows that finished, measured
on a clock independent of the ceilings above.

| Band | Filed->land | Seats |
|---|---|---|
| Fast (≤30 min) | 20.9, 24.6, 24.7, 25.1, 25.2 | git2, git50, git25, git49, git5 |
| Slow (>90 min) | 111.0, 111.1, 111.1, 111.2, 111.3, 149.3, 168.9, 169.1 | git22, git28, git29, git23, git30, git21, git26, git24 |

n=13, median **111.1 min**, range 20.9-169.1. The distribution is **bimodal with a 85.8-min empty gap**
(25.2 -> 111.0): 5/13 landed in ≤25.2 min (the 10:22-10:33Z-filed fill4/fill2 rows) and 8/13 took
111.0-169.1 min (the 08:24-08:53Z-filed wave-6 studies). Zero rows landed in the 30-90 min window.

### 5. Deciding numbers

1. **Every loaded seat's claim-age ceiling is older than one idle timeout.** 36/36 ceilings are >63 min,
   i.e. 3.2x `IDLE_S` (20 min); 0/36 are in the young (≤20 min) or mid (20-60 min) bands. The 14 free
   seats are the *only* seats younger than 34 min (plus blocked git1).
2. **The ceiling distribution matches the measured row lifetime.** Loaded-seat ceilings: median 92.65 min,
   66.7% in 60-111 min. Just-landed rows: median 111.1 min, 8/13 at 111.0-169.1 min. The loaded seats are
   not anomalously stuck; they are the same long-row population, still running.
3. **Only 2 of 36 seats exceed every lifetime observed today.** git17 (180.9 min) and git20 (197.5 min)
   are the sole H/X-tail seats whose ceiling is above the slow cohort's max 169.1 min; even for them the
   ceiling is an upper bound, not a measured claim age.
4. **Filing is heavily doubled.** The 14 doubles hold 20 of the 42 claimable rows (47.6%): 6 non-blocked
   doubles x 2 + 8 blocked-and-loaded x 1. Mean load is 42/36 = 1.17 claimable rows/seat.
5. **The fill decision the brief already makes is the right one.** The 14 replacement studies are allocated
   to exactly the 14 zero-open seats (git1,2,5,21,22,23,24,25,26,28,29,30,49,50) — i.e. the 14 seats with
   0 claims — and not stacked onto the 36 seats already holding 42 rows.

## Ranked recipe: where the next rows go and when an old claim is a concern

Weights reflect the board's finish line (passing checks and gain on unseen weeks; here, no stalled work
and no double-stacking): fill correctness 0.35, no false stall alarm 0.25, speed to work 0.20, auditability 0.20.
Scores 1-5.

| Rank | Rule | Fill correct | No false alarm | Speed | Auditable | Weighted |
|---|---|---:|---:|---:|---:|---:|
| **1 (WINNER)** | **Fill the zero-open set first; never stack a new row on a loaded seat while a zero-open seat exists.** Deciding numbers: 14 zero-open seats, 0 claims; 36 loaded seats, 42 claimable rows (34 claimed + 8 todo) and no landing in ≥63 min. The brief's 14-study allocation already targets exactly those 14 seats (H01: fill idle seats now). | 5 | 4 | 5 | 4 | **4.55** |
| 2 | **Price a claim by `probe − last own landing`, and only re-read a seat live when its ceiling exceeds the measured slow-row lifetime (169.1 min today).** Do not re-route on the number alone. Deciding numbers: only git17 (180.9) and git20 (197.5) cross 169.1; the other 34/36 are inside the observed 111-169 min lifetime of rows that landed today. Re-read = transcript/writes/mid-turn check, then decide. | 4 | 5 | 3 | 4 | 4.05 |
| 3 | **Attribute a double's ceiling to its older row and treat the second row as queue, not a stall; split/re-brief only if both rows together overrun the measured lifetime.** Deciding numbers: 14 doubles hold 20/42 rows (47.6%); the seat's last landing bounds both claims, so a double is not evidence of two slow rows. | 4 | 4 | 3 | 3 | 3.60 |
| 4 (REJECTED) | **Declare any claim older than 60 min stale and re-route it.** Deciding numbers against: 24/36 loaded seats (66.7%) sit at 60-111 min and the just-landed rows show a 111.1 min median lifetime; a 60-min staleness rule would flag two-thirds of healthy long claims. A 111-min rule would still flag 10/36 seats inside the observed lifetime range. | 1 | 1 | 4 | 3 | 2.05 |

**Winner:** rule 1. It is the only rule that spends the free capacity the probe actually shows (14 seats,
0 claims) instead of moving work between the 36 seats that are already 1.17x loaded. Rule 2 is the
instrument that keeps rule 1 from ignoring a genuinely stuck seat: quote the ceiling, name the two tail
seats, and re-read them live before any re-route. Rule 3 stops a double from being mistaken for a stall.
Rule 4 is rejected on the measured numbers, not on taste.

**Falsifier for the winner:** if filing the 14 studies onto the 14 zero-open seats leaves any of them
zero-open-and-unclaimed at the next probe while a loaded seat still holds >1 claimable row, rule 1's
"fill the free seat first" ordering is wrong and should be re-ranked. (Stacking a second row onto a
loaded seat would move the 42-row load to 43 while a free seat idles — the exact H01 violation.)

## Limits / unscanned scope

- **L1. Claim age is a ceiling, not a point.** Hub `claimed_at`/reclaim seconds are not in this clone
  (`burst/supervisor.py:102-106` drops the event `at`), so the true claim age lies in
  `[0, probe − L(seat)]`. The ceilings are tight only if a seat claims its next row immediately after
  landing (the H01 fill rule); the sibling hub-offset bracket (~145-160 s, `studies/git50-fix-to-landed-wave5-1214.md`,
  2026-12-14) and land-lag add a few minutes of slack, never the order of magnitude that separates the bands.
- **L2. The claimed-vs-todo assignment is not observable.** The brief gives totals (34 claimed / 8 todo) but
  not which seat's row is which. The 36-seat ceiling set is exact; the split of those ceilings between
  actually-claimed rows and todo-queue rows is NIC. At least 34 of 36 seats must hold a claim (6 doubles
  are 1+1, so 28 claims remain for 30 single-row seats => at most 2 singles are todo-only), so the ceiling
  applies to ≥34 seats.
- **L3. No board export and no row ids for the 34 claims.** The clone carries no `.superleader/` state,
  no event log and no JSONL; the probe counts and seat lists are tier B from this row's brief. The row ids
  of the still-claimed rows would be the second lower bound; they are NIC.
- **L4. The 13 landings are git-clock times, the brief's 10:46-11:15Z are hub-clock times.** Git committers
  run 10:43:21Z-11:13:07Z; the sibling study measures a 145-160 s squash->hub offset, which places the hub
  window at ~10:46-11:16Z and is consistent with the brief. The two clocks are never pooled; every
  filed->land number in section 4 uses git times on both ends.
- **L5. `git1` is zero-open by block, not by landing.** Its last commit is 93.3 min old; counting it as a
  "fresh lander" would be wrong, so it is separated in section 3.
- **L6. Seat-last-work could be a READY commit, not a landing.** A seat's last first-parent commit is the
  last row it finished; if a row sat READY before squash, the true claim start is slightly later, which
  only shrinks the true age below the ceiling — it cannot make a young claim look old.
- **L7. n is small and one wave.** 36 ceilings and 13 landed rows on one day; the bands are descriptive of
  2026-12-14, not fleet law. Re-measure before turning 169.1 min into a standing cap — and per the kit,
  do not add a cap the brief did not ask for.
- **L8. Scope.** Fleet repo only; no engine/bot code, no keys, no account ids; this one markdown file only.

## Sources

Reference date: 2026-12-14 (study date above). Tool/model/API sources are within 60 days; method sources within 2 years.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's brief, `t_261214113433dc7df1` (SL-GOAL fill18 cycle394): probe 11:17Z, claimed 34 / todo 8 / blocked 12; zero-open git1,2,5,21,22,23,24,25,26,28,29,30,49,50; doubles git3,4,6,7,8,9,10,13,14,16,19,27,40,42; blocked git1,2,10,13,14,16,19,21,24,27,40,42; landings at 10:46-11:15Z | 2026-12-14 | tool (60 d) | All tier-B counts, seat lists, probe instant |
| S2 | Row-id decode of this row `t_261214113433dc7df1` (digits = YYMMDDHHMMSS UTC) | 2026-12-14 | tool (60 d) | This row filed 11:34:33Z, 17.5 min after the probe |
| S3 | `git log --first-parent` at HEAD `f8b0d92` (committer 2026-12-14T11:13:07Z): 13 wave-6 study landings 10:43:21Z-11:13:07Z; per-seat last own commit | 2026-12-14 | tool (60 d) | Seat-last-work `L`, claim-age ceilings, filed->land lifetimes |
| S4 | `burst/supervisor.py:32-34` — `IDLE_S = 20*60`, `NAP_S = 60`, `AGENT_S = 60*60` | 2026-12-14 | tool (60 d) | Band boundary `IDLE_S` = 20 min; one-turn bound context |
| S5 | `burst/supervisor.py:102-106` — `notes_of` keeps `by` and note text but drops the event `at` | 2026-12-14 | tool (60 d) | Why hub claim seconds are NIC (L1) |
| S6 | `burst/supervisor.py:37-38` — `LIST_STATUS`/`CLAIM_STATUS` (`todo`/`open` claimable) | 2026-12-14 | tool (60 d) | Claimable-row definition in the reconciliation |
| S7 | `studies/git4-claim-to-landed-wave-1214.md` (2026-12-14) — 04:13Z wave claim-to-LANDED distribution; three-clock trap (filed vs claimed vs landed) | 2026-12-14 | tool (60 d) | Clock discipline; the gap this study fills (current claim ages at a probe) |
| S8 | `studies/filing-claim-latency-1210.md` (2026-12-11) — claim-leg splitting; filed/claim clock separation | 2026-12-11 | method (2 y) | Why filed, claimed and landed are not one number |
| S9 | `studies/git13-claim-latency-scoreband-1214.md` (2026-12-14) — claim latency by score band; tier-D/B discipline | 2026-12-14 | tool (60 d) | Prior claim-latency work, cited not duplicated |
| S10 | `studies/git50-fix-to-landed-wave5-1214.md` (2026-12-14) — 145-160 s squash->hub offset bracket; probe/wave discipline | 2026-12-14 | tool (60 d) | Reconciling git landings with the brief's hub window (L4) |
| S11 | `docs/MASTER_GOAL.md:3-5,29-30` — done means a lead plans/hands/checks/lands without a person; Area E asks "who works on what, what waits on the lead" | 2026-12-14 | tool (60 d) | The board's own goal and area this study serves |

In-threshold tally: 11 dated sources, 2026-12-11 to 2026-12-14 (all within 60 days; S8 uses the 2-year method limit).

## CHECK

Brief CHECK:
`test -f studies/git22-seat-claim-age-distribution-wave6-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git22-seat-claim-age-distribution-wave6-1214.md) -ge 5 && python3 -m pytest -q`

Freshness:
`python3 tools/study_freshness_check.py studies/git22-seat-claim-age-distribution-wave6-1214.md` -> exit 0, no STALE line.

Scope:
`git status --porcelain` shows only `studies/git22-seat-claim-age-distribution-wave6-1214.md` added
(pre-existing harness `opencode.json` edit restored, never staged).

## READY

READY burst/t_261214113433dc7df1 <sha filled by the lander after the content commit>
