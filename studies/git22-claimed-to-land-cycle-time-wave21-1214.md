# SL-GOAL study: git22 claimed-to-land cycle time wave21 - the slowest pass on record (3/3 rows >=180.7 min board age)

Slug: `git22-claimed-to-land-cycle-time-wave21-1214` · Seat: git22 · Row: t_26121415505282f54c (SL-GOAL fill3 cycle418) · Cycle: wave21 analysis

Study date: 2026-12-14 (scan clock 2026-12-14T18:14Z, HEAD `f1e3b3c` committer 2026-12-14T16:58:34Z).

FILES: studies/git22-claimed-to-land-cycle-time-wave21-1214.md (new, this file only)

## STUDY note (FIRST-GO, written before the first edit on this row)

- ASKS: the brief empties seats git21, git22, git38 after 3 rows landed git 2026-12-14T15:45:32-37Z (git21 t_261214121349b39b52 fill23-cycle396, git22 t_261214124235a79d47 fill4-cycle399, git38 t_2612140958097cbf00 fill7-cycle389, proofs PASS). Answer with dated hub evidence and a ranked rule: **what is the wave-21 cohort's filed->commit distribution, and does the wave-9 clocking rule survive a pass whose rows are all slow?** This seat owns claimed->land cycle time per wave (waves 6, 8, 9 already filed by git5, git11, git22); git11's wave-12 filed a NO-DATA file. I do not duplicate: git26 READY->LAND, git23/git49 verdict timing, git28 squash share, git21/git13 blocked recovery, git24 HELP escape, git2 refill-claim latency, git1 double-landing, git48 refill lag. Deliverable is this one new file; no code, no other study touched.

- BEST: reuse-after-audit. The three-clock split (filed tier D / commit tier C / hub window tier B) and the committed "-05:00 offset must be converted" discipline are owned by `studies/git22-claimed-to-land-cycle-time-wave9-1214.md:36-42` (2026-12-14) and `studies/git11-claimed-to-land-cycle-time-wave8-1214.md` (2026-12-14); the empty fast/slow zone, its climb (~14 min per wave step) and the "medians flip with the straddling cluster, use band medians" rejection are `studies/git22-...-wave9-1214.md:120-162` (2026-12-14); wave-6's cohort set is `studies/git5-claimed-to-land-cycle-time-wave6-1214.md` (2026-12-14). Gap owned here: wave-21 is the fourth independently-filed cohort to test that rule, and the first with no fast row at all - no existing file measures it.

- DATA: measured this run at 2026-12-14T18:14Z from `git log main --format=%ct|%s` (Tier C: committer epoch, the clone offset is -05:00, converted to UTC) joined seat-first with row-id filing decode (Tier D: `t_` + 12 digits as YYMMDDHHMMSS UTC, encoding validated at `tests/test_fill23_claim_to_land_1210.py:147,197`, 2026-12-11 - 2 of 2 wave-21 row ids matched exactly one commit each, subject naming seat and row). Wave-21 = 3 commits at 15:43:16-24Z on exactly the brief's 3 seats; hub LANDED window 15:45:32-37Z is Tier B. Day context = the 222 row commits on main that were filed and committed 2026-12-14 (recomputed). Claim instants: NIC for 3/3 rows.

- PLAN: (1) reconstruct the wave-21 cohort from git and check it against the brief's 3 seats and hub window; (2) compute filed->commit per row and band it; (3) build the day's distribution to place the pass in context; (4) tabulate the six measured passes of the day with n, median, commit span and commit->note bracket; (5) derive rules, ranking the surviving wave-9 rule against a slow-only pass; (6) state limits/unscanned scope; (7) checker runs the brief CHECK, the freshness check and the full suite.

- DONE-10/10: 1 study file, new only (git status shows nothing else staged/committed by me); question/method/results/recipe/limits all present; >=5 dated citations; every number carries tier and source; no code, no board, no keys.

## Question

Seats git21, git22, git38 emptied after 3 rows landed git 2026-12-14T15:45:32-37Z. **What did those 3 rows' filed->commit cycles actually measure - the distribution, not one mean - and does the wave-9 classification rule (board age at the pass, cut re-read per pass, never a carried constant) survive the first pass on record with no fast row in it?**

## Method

Row sets: the wave-21 cohort is the set of commits on `main` whose subject names one of the brief's 3 seats AND one of the brief's 3 row ids; the day context set is every `SL-GOAL study`/`SL-X`/`SL-PLAN` commit on main carrying a `t_` row id, filed and committed on 2026-12-14.

Time fields (tiers fixed before results):

| Field | Tier | How read | Note |
|---|---|---|---|
| Filed | D | row-id `t_YYMMDDHHMMSS...` -> UTC second | fixed at filing, in-clone, exact to the second; encoding validated 2026-12-11 (`tests/test_fill23_claim_to_land_1210.py:147,197`) |
| Landed-commit | C | `git log --format=%ct` committer epoch -> UTC | clone offset is -05:00; an unconverted read is 5 h wrong (`studies/git22-...-wave9-1214.md:36-42`, 2026-12-14) |
| Hub LANDED window | B | this row's brief: 2026-12-14T15:45:32-37Z, 5 s wide | quoted as a bracket only |
| Claim instant | NIC | `burst/supervisor.py:102-106` drops event `at` | present for 0/3 rows, read this run |

So the measured cycle is **filed->commit**, an upper bound on claimed->land; the commit->hub leg is reported as its own bracket, never folded into a point.

Bands (fixed before results, same bins as wave-6/8/9): A <20 min, B 20-60, C 60-120, D 120-200, E >=200 min, on board age = landed-commit - filed. Derived stats are labelled derived; the quantile method is Python `statistics.quantiles(n=4, method='exclusive')` on the published per-row table.

## Results

### Wave-21 cohort (n=3, seats git21/git22/git38 - the brief's exact set)

| Seat | Row id | Fill / cycle | Slug of the landed row | Filed (D) | Landed-commit (C, sha) | Board age (min) | Band |
|---|---|---|---|---|---|---:|---|
| git21 | t_261214121349b39b52 | fill23 cycle396 | git21 help-escape-resolution-rate-wave7 | 2026-12-14T12:13:49Z | 2026-12-14T15:43:16Z `c606878` | 209.4 (3 h 29 m 27 s) | E |
| git22 | t_261214124235a79d47 | fill4 cycle399 | git22 claimed-to-land-cycle-time-wave9 | 2026-12-14T12:42:35Z | 2026-12-14T15:43:19Z `59fc6b2` | 180.7 (3 h 00 m 44 s) | D |
| git38 | t_2612140958097cbf00 | fill7 cycle389 | git38 double-landing-wave4 | 2026-12-14T09:58:09Z | 2026-12-14T15:43:24Z `c3841c3` | 345.2 (5 h 45 m 15 s) | E |

Derived, n=3: median 209.4 min; mean 245.1 min; range 180.7-345.2 (spread 164.5 min, ratio 1.91); 3/3 rows in bands D+E, 0 in A/B/C. Commit window 8.0 s (15:43:16-24Z) against a 164.5-min age spread. Cohort check: 3 commits, one per seat, seats exactly {git21, git22, git38} = the brief's seats - a reconstruction, not a hub join.

### Wave-21 inside the day (n=222 row commits filed and committed 2026-12-14)

Day board ages (filed->commit, derived): min 19.9, q25 52.8, **median 80.2**, q75 140.6, max 345.2 min. Band counts: A 1, B 76, C 81, D 39, E 25; 35% of rows land within 60 min. Wave-21's median (209.4) is **2.6x the day median**; all 3 of its rows sit in the day's slowest 29% (bands D+E, 64/222); its git38 row (345.2 min) is the day's oldest row in this clone.

### Six measured passes of 2026-12-14 (this run; `main` scan clock 2026-12-14T18:14Z)

| Pass (commit window, UTC) | n | Board age min-max | Median | Median class | Commit span | Hub window (Tier B) | Commit->note bracket s |
|---|---:|---|---:|---|---:|---|---|
| 10:58:11-46Z (fill4 cycle393) | 4 | 24.6-25.2 | 25.1 | real cluster | 35.0 | NIC in brief | - |
| 11:58:01-48Z (wave-7) | 15 | 23.3-214.5 | 24.2 | real cluster | 47.0 | NIC in brief | - |
| 12:13:12-38Z (wave-8) | 8 | 20.6-200.4 | 126.0 | gap value | 26.0 | 12:15:54-12:16:44Z (cited) | 136-212 (`studies/git11-...-wave8-1214.md`, 2026-12-14) |
| 12:28:08-26Z (wave-9) | 6 | 20.5-188.7 | 53.6 | real cluster | 18.0 | 12:30:50-12:31:02Z (cited) | 144-174 (`studies/git22-...-wave9-1214.md:132`, 2026-12-14) |
| 14:43:07-10Z (wave-18) | 2 | 82.5-142.3 | 112.4 | gap value | 3.0 | 14:45:01Z (cited) | 128-141 bracket, n=2 pass |
| **15:43:16-24Z (wave-21)** | 3 | **180.7-345.2** | **209.4** | gap value (all slow) | 8.0 | **15:45:32-37Z (brief)** | **128-141, this run** |

Rates: 1 slow-only pass out of 6 measured (16.7%); 0 of 5 prior passes had min board age above 82.5 min. Wave-21's commit->note bracket (128-141 s, 15:45:32-15:43:24 min-leg / 15:45:37-15:43:16 max-leg) sits inside the 115-212 s union of 4 dated anchors, so the cohort reconstruction to the brief's window holds and wave-21 is not a different pass mislabelled.

Refill anchor measured this run: the wave-21 seats' replacement row (this row, t_26121415505282f54c, fill3 cycle418) was filed 2026-12-14T15:50:52Z, **315 s (5 m 15 s)** after the hub window closed at 15:45:37Z; git21/22/38 are zero-open at the next probe (brief).

## Findings

F1. **Wave-21 is the slowest pass on record and the first with no fast row.** Min board age 180.7 min is 7.3x the fastest prior pass's minimum (24.6 min at the 10:58Z pass, all 4 rows in band B) and sits above wave-9's fast max (53.7) by 127.0 min. Median 209.4 vs day median 80.2 (n=222): this pass is not a random draw from the day's distribution - a day pass drawn from the day bands would put ~70% of rows under 120 min, and wave-21 put 0%.

F2. **A slow-only pass carries no information about the cut.** With 3/3 rows in D+E there is no fast/slow separation to re-read: any cut from 0 to 180.7 min classifies wave-21 identically. The usable cut is the previous pass's (wave-9: fast max 53.7, slow floor 140.6, empty zone width 86.9 min, `studies/git22-...-wave9-1214.md:140-146`), and wave-21 is consistent with it rather than testing it. The next pass is the test, not this one.

F3. **The pass absorbs whatever is READY; age does not choose it.** An 8.0-second commit window carried a 164.5-min spread (180.7-345.2), and the three rows came from three different fills (cycle389, cycle396, cycle399) spanning 2 h 44 m 26 s of filing breadth (09:58:09-12:42:35Z). Filing stamp orders inside the pass: git21 (filed 12:13:49) committed 3 s before git22 (12:42:35), matching filing order. It does not predict the wait across passes - the 11:34Z batch moved 1.38x between wave-8 and wave-9 (cited), and this cohort's three fills land simultaneously despite a 5 h 45 m oldest row.

F4. **The bound is loose exactly where it matters.** Claim instants are NIC for 3/3 rows, so 180.7-345.2 min are upper bounds on claimed->landed. A row claimed 30 min before its pass has a true cycle 30 min shorter than the values above (git22's bound would fall 180.7 -> 150.7). The slow rows' point values do not survive the missing leg, but the banding (all three in D+E) survives any claim dwell shorter than 60.7 min - see limits.

F5. **The cohort median is a gap value here, not a number to plan from.** 209.4 min straddles nothing - all 3 rows are slow and the fastest is 40.1 min above the carried slow floor (140.6). This repeats wave-9's rejection of cohort medians (rule 7 there) at a fourth filing and is the reason the recipe sizes by band.

## Ranked recipe: sizing and calling a wave row's cycle (first = do first)

| Rank | Rule | Deciding numbers |
|---|---|---|
| 1 (WINNER) | **Read a wave row's cycle as the bound filed->commit (tier D/C), classify it against the *previous* pass's fast/slow zone when the pass is slow-only, and re-derive the zone only on a pass that contains both a fast and a slow row. Re-route a slow row only after its pass's hub window plus the commit->note lag closes with no landing.** | Wave-21 n=3: all slow (180.7/209.4/345.2), its minimum 7.3x the fastest prior pass's minimum (24.6); its 8.0-s commit span vs 5-s hub window (lag 128-141 s) confirms the pass identity. On a slow-only pass every cut 0-180.7 min scores the same, so the previous zone (wave-9: 53.7 fast max, 140.6 slow floor) is the only discriminating rule and wave-21 is consistent with it. |
| 2 | **Treat a slow-only pass as evidence of a backlog, not of a slower fleet, and re-check the engine's fill/claim loop before the row.** | Wave-21's 3 rows came from fills 389/396/399 (spread 5 h 45 m) - the pass drained aged rows from three generations, and the seats were refilled 315 s after the hub window closed. An engine that claims but does not hand (H01) shows exactly this signature: aged READY rows, a tight commit window, zero-open seats at the probe. |
| 3 | **Split and label the legs in every report: filed->commit (measured bound), commit->hub note (bracket, its own table), claimed->landed (unmeasurable while claim `at` is dropped). Never quote one point.** | 4 dated anchors bracket the note leg at 115-212 s; wave-21's own bracket is 128-141 s. Claim `at` is NIC for 3/3 rows (`burst/supervisor.py:102-106`, read 2026-12-14); the fix is to write `at` on the start event at `superleader/loop.py:189` and read it back, owned as a debt, not worked around. |
| 4 | **Use the filing stamp to order a pass, never to forecast a wait across passes.** | Wave-21: filing order = commit order (git21 12:13:49 -> git22 12:42:35 -> commits 3 s apart, oldest 15:43:16); yet filing breadth 2 h 44 m 26 s collapsed into an 8.0-s commit window. Cited cross-wave moves: 1.38x (11:34Z batch, wave-8->9), 1.80x (08:53Z batch, wave-6->8). |
| 5 | **Place a pass against the day distribution before believing its median, and quote band counts, not the median, when n<=3.** | Day n=222: median 80.2, 35% <=60 min, bands B 76 / C 81 / D 39 / E 25. Wave-21 median 209.4 = 2.6x the day median; its band story (0/3 fast) is the claim, its median is not. |
| 6 (REJECTED) | **Carry the wave-21 median (209.4) or any constant slow cut into the next pass.** | A constant is a wave-9 rejection re-litigated: the fast edge climbed 25.2 -> 39.0 -> 53.7 across waves 6/8/9 (~14 min per step) and wave-21's slow floor is 140.6+; a row aged 54-68 min at the next pass is the predicted misclassification. |
| 7 (REJECTED) | **Count the pass as 3 successes (3 landed, proofs PASS) without the bound label.** | The count shipped is 3; the measured cycle is 180.7-345.2 min of board age with 0 fast rows - the same commit window. A count without the band turns the slowest pass on record into a green tick, which is the C14 failure this kit stops. |

Winner: rule 1. It is the only rule that stays discriminating on a pass whose own rows cannot discriminate, and it re-uses the one clock that is fixed at filing and readable in-clone. Rules 2-5 instrument and sequence it; 6-7 fail on this cohort's own numbers.

Measurable check for the follow-up row: at the next pass that contains at least one row with board age <=60 min, the pass's own fast/slow zone is re-read from that pass (not carried), any row inside the zone is not re-routed inside the zone, and the first re-route issued after the window+lag closes lands only past the pass's observed max. Record whether the wave-21 slow floor (140.6, carried) or a re-read floor is what the next pass supports.

## Limits / unscanned scope (stated honestly)

- **Claim instants are NIC for 3/3 rows.** `burst/supervisor.py:102-106` drops event `at` (read 2026-12-14); every cycle here is filed->commit, an upper bound. Band membership is robust to any claim dwell shorter than 60.7 min (git21 stays in E, git22 in D, git38 in E); the point values are not, and no per-row claimed->landed is claimed anywhere in this file.
- **Landing times are git commits, not LANDED notes.** Wave-21's hub window is 5 s wide against an 8.0-s commit window, so per-row note anchoring is impossible from the brief; 128-141 s is a bracket. The hub window itself is Tier B from this row's brief.
- **The cohort is a git reconstruction on `main`, not a hub join.** No board export exists in this clone. A row claimed in the 15:43Z pass that landed in a later pass, or a seat whose row landed on a branch not yet on main, would be invisible. **Unscanned scope:** waves 11, 13, 17, 19, 20 have no roster in this clone; landings after main HEAD `f1e3b3c` (committer 2026-12-14T16:58:34Z, scan clock 18:14Z) are outside this scan - `git log --all` shows branch landings at 2026-12-14T16:05:20Z (wave-17), 17:58:36Z (wave-7 study), 18:01:04Z (wave-20 study) from other seats' worktrees, none of them wave-21 rows.
- **Offset discipline.** The clone's committer offset is -05:00; all Tier C times here are converted to UTC. One cited prior study read the offset unconverted and its filing column is 5 h off; that divergence is noted, not copied.
- **The day distribution (n=222) is a same-filed-and-same-committed-day set**, not a board census: it excludes rows filed before 2026-12-14 and landed on it (the wider 259-row set has median 93.9 min, max 1092.2 min - both stated, neither used as the denominator for wave-21's placement).
- **The wave-21 hub window and the seat list come from the brief (Tier B).** If the hub recorded a different pass under that window this study would mislabel, but the seat match (3/3) and the 128-141 s lag class make it unlikely. The brief's blocked-13 and doubles lists are cited, not adjudicated, and not edited.

## Sources (dated; reference date 2026-12-14)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| 1 | `git log main --format=%ct\|%s`: wave-21 commits `c606878` (git21, committer 2026-12-14T15:43:16Z), `59fc6b2` (git22, 15:43:19Z), `c3841c3` (git38, 15:43:24Z), -05:00 offset converted | 2026-12-14 | tool | Cohort, filed->commit values |
| 2 | Brief of row t_26121415505282f54c: hub LANDED window 2026-12-14T15:45:32-37Z, seats git21/22/38, fill/cycle per row, proofs PASS | 2026-12-14 | tool | Cohort definition, note-lag bracket, refill probe |
| 3 | `studies/git22-claimed-to-land-cycle-time-wave9-1214.md:36-42,120-162` (wave-9 cohort, zones, medians-rejection) | 2026-12-14 | method | Clock tiers, carried zone, recipe skeleton |
| 4 | `studies/git11-claimed-to-land-cycle-time-wave8-1214.md:56-63` (wave-8 cohort and 136-212 s note bracket) | 2026-12-14 | method | Comparative pass |
| 5 | `studies/git5-claimed-to-land-cycle-time-wave6-1214.md` (wave-6 cohort, first zone estimate) | 2026-12-14 | method | Comparative pass, band bins |
| 6 | `burst/supervisor.py:102-106` (read 2026-12-14): `notes_of` keeps `by`/`note`, drops `at` | 2026-12-14 | tool | Claim leg NIC, 3/3 rows |
| 7 | `superleader/loop.py:186-194` (read 2026-12-14): `board.claim` + `_append_event(..., 'start', ...)` + WAKE note | 2026-12-14 | tool | Where the missing claim clock would be written |
| 8 | `tests/test_fill23_claim_to_land_1210.py:147,197` (filed 2026-12-11): row-id `t_YYMMDDHHMMSS` decode validation | 2026-12-11 | method | Tier D encoding, in 60-day threshold |
| 9 | This row's own id t_26121415505282f54c decoded to 2026-12-14T15:50:52Z, main HEAD `f1e3b3c` committer 2026-12-14T16:58:34Z | 2026-12-14 | tool | Refill latency 315 s, scan clock |

In-threshold tally: 9 dated sources (8 on 2026-12-14, 1 on 2026-12-11), all inside the 60-day tool threshold; the study file itself carries 2026-12-14 dates on 20+ lines.

## CHECK

Brief CHECK:
`test -f studies/git22-claimed-to-land-cycle-time-wave21-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git22-claimed-to-land-cycle-time-wave21-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git22-claimed-to-land-cycle-time-wave21-1214.md --today 2026-12-14` (expect exit 0, no STALE line).

Scope: `git status --porcelain` shows only `studies/git22-claimed-to-land-cycle-time-wave21-1214.md` added; the pre-existing harness `opencode.json` edit (present before this row's first edit, restored, never committed) is the only other worktree entry and is not part of this row.

## FILES

studies/git22-claimed-to-land-cycle-time-wave21-1214.md (new, this file only)