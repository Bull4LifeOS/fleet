# SL-GOAL study: git8 double-landing wave37 rework paths and recovery cycle times (2026-12-14)

Slug: `git8-double-landing-wave37-rework-1214` · Seat: git8 · This row: `t_26121420513337c9f5` (SL-GOAL fill2 cycle446; allocation git8 double-landing-wave37-rework) · Date: 2026-12-14

FILES: studies/git8-double-landing-wave37-rework-1214.md (new; this file only)

Scope note: `opencode.json` carries a pre-existing unstaged harness edit in this worktree (1 line, present before this row's first edit). It is not row work, is left untouched, and is not staged by this row (in-tree precedent `studies/git8-double-landing-wave7-rework-1214.md:7`, 2026-12-14).

## STUDY note (FIRST-GO, 5 parts, written before the first body line)

- **ASKS:** One new file answering, with dated hub/git evidence and a ranked rule: for the wave-37 landing of 2026-12-14 — the 3 rows the brief names landed git at 20:46:21-27Z hub (git8 `t_26121418393608b591`, git26 `t_261214190651cf79de`, git1 `t_2612141856288b8c31`; git commits 20:43:35-40Z; proofs PASS; git1 still covered) — did any seat double-land, what rework paths followed (FIX rounds and form changes on the pass rows; refill-and-reclaim legs for the emptied seats afterwards), what were the recovery cycle times, and how does a no-double wave read against the measured doubles (2026-12-12, wave-3, wave-7, wave-29)? Deliverable: this file only — question, method (row sets + time fields, bands), results table (n + medians/rates), ranked recipe with deciding numbers, limits/unscanned scope, >=5 dated citations.
- **BEST:** Reuse, do not rebuild. The five/six-field double-landing reporting form, the tier labels and the pooled bands are owned by `studies/git1-double-landing-wave29-rework-1214.md` (2026-12-14) and `studies/git8-double-landing-wave7-rework-1214.md` (2026-12-14); the "no double landing found" negative-control form by `studies/git34-double-landing-wave4-1214.md` (2026-12-14); the same-seat-double queue law by `studies/same-seat-double-landing-1210.md` (2026-12-10); the row-id decode by `tests/test_fill23_claim_to_land_1210.py:145-151` (2026-12-10). The wave-29 study's own censored refill-landed leg ("> 5293 s") is cleared inside the wave-37 pass and priced here. Gaps only this file fills: (1) wave-37 is the first allocated double-landing wave with zero same-pass doubles in the anchored evening record — nobody has priced a 3-row/3-seat wave against the doubles' bands; (2) git1's W29 censored landed leg resolves at 7100 s, 2.6x the prior series maximum, and it resolves into a no-double wave's third row, not into a double; (3) git8's refill-filed leg (478 s) is the fastest measured refill-filing leg, below the doubles' 546-592 s floor.
- **DATA:** Measured 2026-12-14 in this worktree at freeze HEAD `16bcf3d` (committer 2026-12-14T20:43:40Z); clone-newest `881a973` 21:01:23Z (git1's open-row branch, post-freeze context only). Tier M: `git log --all` / `origin/main --first-parent` committer clocks, `git show --stat`, patch-ids via `git patch-id --stable` on each agent branch commit vs its land commit, path history via `git log -- <path>`. Tier D: row-id filing decodes (first 12 digits as YYMMDDHHMMSS UTC, method `tests/test_fill23_claim_to_land_1210.py:145-151`, 2026-12-10). Tier B: hub LANDED window 20:46:21-27Z, probe readings (claimed22/todo27/blocked15; 15-seat doubles list; zero-open git8, git26), scoped landed >=1831 (3 new since 20:41:29Z) — all from this row's brief. Per-row hub READY/FIX/claimed/LANDED seconds are NIC (`burst/supervisor.py:102-106` `notes_of` drops event `at`), so FIX rounds are in-clone lower bounds and "0 rounds" means "none evidenced". n = 1 no-double wave as the subject; the evening block is n = 9 passes; every rate is a point, never a headline.
- **PLAN:** (1) freeze the wave-37 pass from git (tier M) with row ids and per-row stats; (2) build the evening pass-composition table (rows, seats, doubles, board ages) for waves 29-37 with the wave-id anchors; (3) measure rework: commit count per row, patch-id branch->land, carrier forms, path history; (4) measure recovery: per-seat refill-filed lags, land-leg censors, the git1 carry row, the cleared W29 censor, the fill-batch leg, sweep cadence; (5) reconcile against the doubles series bands; (6) ranked recipe by deciding numbers; (7) hand the brief CHECK, the freshness tool and the full suite to the checker sub-agent; (8) commit only this file by explicit path.
- **DONE-10/10:** file exists non-empty; brief CHECK dated-count >= 5; question/method/results/ranked-recipe/limits all present with named row ids and timestamps; every number traces to a tier label; `git status` shows only this study file as row work (the noted harness artifact aside); full suite green.

Note on form: the kit preamble names `tools/test_study_door.py` as the FIRST-GO check; that path does not exist in this clone (`tools/` holds `study_freshness_check.py` only, measured 2026-12-14). The house substitute used here and by all sibling 1214 studies is this embedded STUDY note plus the brief CHECK and the freshness tool; no door pass is claimed.

## Question

When the wave-37 burst-lander pass of 2026-12-14 lands 3 rows from 3 seats in a 5 s window (git 20:43:35-40Z, hub LANDED 20:46:21-27Z), what rework paths followed — FIX rounds and form changes on the pass rows, and refill-and-reclaim legs for the emptied seats — what were the recovery cycle times, and how does a wave with no same-pass double read against the measured doubles (2026-12-12, wave-3, wave-7, wave-29)? Which single reporting rule keeps a no-double wave from being misread as "the double series stopped being measured", and keeps a double-listed carry seat from being miscounted as a double?

## Method

Row sets and time fields (all UTC; tier M = measured in-clone git, tier B = brief/hub relayed, tier D = row-id decode, tier NIC = not in clone, censored = no resolving instant at freeze):

- **Freeze (tier M):** HEAD `16bcf3d` (committer 2026-12-14T20:43:40Z). Clone-newest is `881a973` 21:01:23Z (git1's open-row branch commit); post-freeze commits are context, labelled, never pooled into a HEAD-frozen table.
- **Wave-37 pass W37 (tier M):** 3 commits, 20:43:35Z-20:43:40Z (5 s window), 3 seats, 0 same-pass doubles: `be74dd5` git8 20:43:35Z, `42d770e` git26 20:43:37Z, `16bcf3d` git1 20:43:40Z. Inter-commit gaps 2 s and 3 s. Hub LANDED window 20:46:21Z-20:46:27Z (6 s, tier B, this row's brief) gives the commit->hub offset bracket [161, 172] s.
- **Pass rows (tier M + D):** git8 `t_26121418393608b591` (filed 18:39:36Z D; carrier `skills/superleader/references/self-improvement-retro.md`, 8+/8-), git26 `t_261214190651cf79de` (filed 19:06:51Z D; carrier `studies/git26-squash-share-wave30-1214.md`, 229 lines; tag fill7-cycle436), git1 `t_2612141856288b8c31` (filed 18:56:28Z D; carrier `studies/git1-double-landing-wave29-rework-1214.md`, 154 lines; tag fill6-cycle435). Each row's agent-side commit is `b1c313f` 20:27:58Z (git8), `da9aea0` 20:39:39Z (git26), `f404373` 20:41:04Z (git1).
- **Rework rounds (tier M):** commits naming each row id in `git log --all`, plus `git patch-id --stable` on the agent branch commit vs the land commit — an identical patch-id means the land carried the agent's content unchanged (clean carry, 0 FIX rounds); a second commit naming the row id means a round reached the branch. "0 rounds" is a lower bound; hub FIX notes are NIC.
- **Evening pass composition (tier M):** every main-line landing pass 18:43:57Z-20:43:40Z, rows/seats/same-seat repeats and per-row board ages = t(land) - t(filed). Wave ids are engine-assigned via allocation slugs and anchored at five measured pairs: wave-29 = the 18:44Z pass (`studies/git1-double-landing-wave29-rework-1214.md`, 2026-12-14), wave-30 = the 18:59Z pass (hub window 19:01:43-19:02:03Z named by `studies/git26-squash-share-wave30-1214.md`, 2026-12-14), wave-32 = the 19:29Z pass (`studies/git2-refill-claim-latency-wave32-1214.md`, 2026-12-14), wave-37 = this pass (this row's brief), wave-7 = the 11:58Z pass (`studies/git8-double-landing-wave7-rework-1214.md`, 2026-12-14). Inside the evening block the nine passes map one-to-one to waves 29-37.
- **Recovery (tier M + D + B):** per emptied seat, the refill row and its filing decode; the fill-batch leg = last land of pass -> first visible refill filed; the carry reading for a seat that lands while holding an open row; the probe instant = this row's own filing decode 20:51:33Z (tier D) with the brief's zero-open/doubles readings around it (tier B).
- **Bands:** per double for the pooled comparison (W1 2026-12-12, D3 wave-3, W7 wave-7, W29 wave-29; the W29 landed leg censored until this pass). No clock is pooled across tiers.

## Results

### 1. The wave-37 pass and its rows (tier M/D; clocks labelled per leg)

| Pass row | Seat | Filed (D) | Landed commit (M) | Filed -> land | Board age at land | FIX rounds (in-clone) | Patch-id branch->land | Carrier form |
|---|---|---|---|---:|---:|---|---|---|
| `t_26121418393608b591` | git8 | 18:39:36Z | `be74dd5` 20:43:35Z | 7439 s (124.0 min) | 124.0 min | 0 (1 commit + clean carry) | `f50dcebc96f4` | kit rule in-place reword, 8+/8- |
| `t_261214190651cf79de` | git26 | 19:06:51Z | `42d770e` 20:43:37Z | 5806 s (96.8 min) | 96.8 min | 0 (1 commit + clean carry) | `b7f85e0cae9a` | study, 229 lines |
| `t_2612141856288b8c31` | git1 | 18:56:28Z | `16bcf3d` 20:43:40Z | 6432 s (107.2 min) | 107.2 min | 0 (1 commit + clean carry) | `275d35f03c0` | study, 154 lines |

Cycle median 6432 s (n=3). Filed order git8 -> git1 -> git26 (gaps 1012 s, 643 s); landing order git8 -> git26 -> git1 — the git1/git26 adjacent pair is inverted (git26 filed 643 s after git1, landed 3 s before it). Filed spread 1635 s (27.2 min) collapses into a 5 s land window: collapse ratio 5/1635 = 0.31%, the tightest measured in the doubles/comparator series (W7 8.5%, W29 27.7%, W1 9.5%). Board-age spread at land is 1633 s (7439 vs 5806 s) yet the lands are 5 s apart. Hub offset bracket [161, 172] s (tier B window 20:46:21-27Z vs tier M commits), the tightest bracket measured (W7 [141, 222] s, W29 [126, 226] s).

### 2. No double: pass composition of the evening block (tier M/D; wave ids anchored)

| Wave (id) | Pass window (git clock) | Rows | Seats | Same-pass doubles | Board ages (min) | Median |
|---|---|---:|---:|---|---|---:|
| 29 | 18:43:57-45:20Z | 6 | 5 | **git1 x2** | 138.0-390.6 | 322.5 |
| 30 | 18:58:45-59:07Z | 7 | 7 | 0 | 19.3-337.9 | 37.6 |
| 31 | 19:14:05-26Z | 8 | 8 | 0 | 53.2-333.6 | 213.7 |
| 32 | 19:29:15-38Z | 8 | 8 | 0 | 22.8-378.1 | 104.4 |
| 33 | 19:43:30-39Z | 4 | 4 | 0 | 36.6-82.4 | 36.8 |
| 34 | 19:58:27-31Z | 3 | 3 | 0 | 97.1-600.3 | 285.0 |
| 35 | 20:13:30-33Z | 3 | 3 | 0 | 39.9-485.6 | 125.4 |
| 36 | 20:28:49Z | 1 | 1 | 0 | 37.4 | 37.4 |
| 37 | 20:43:35-40Z | 3 | 3 | **0** | 96.8-124.0 | 107.2 |

Doubles: 1/9 evening passes (wave-29 only); **0/8 consecutive (waves 30-37)**. Rows-per-pass median 4 (values 1,3,3,3,4,6,7,8,8). No seat on the probe's 15-seat doubles list doubled in any evening pass. Wave-37's median board age 107.2 min is mid-debt for the block (pass medians 36.6-322.5 min): a debt queue, not a fresh batch — the same reading the wave-29 study gave its 384-min pair.

### 3. Rework paths (tier M: commit counts, patch-ids, carrier reads)

| Item | Evidence |
|---|---|
| FIX rounds on the pass | 0/3 in-clone: exactly one agent-side commit plus one land commit per row, and each land's patch-id equals its branch commit's (`f50dcebc96f4`, `b7f85e0cae9a`, `275d35f03c0`) — the lander carried each row's content unchanged. "0" is a lower bound; a hub FIX note that never reached git is NIC (`burst/supervisor.py:102-106`). |
| git8 carrier form | in-place reword of S07 rule 3 in `skills/superleader/references/self-improvement-retro.md` (8+/8-: the rule and its one matching checklist line, the STUDY note slot renewed). Its own note records the pin red on a dropped guarantee and green on restore, and the full suite 5721 passed at that row (`b1c313f`, 2026-12-14). |
| Path history | that path holds 5 lands on 2026-12-14 across 4 seats (git3 06:12:40Z, git6 09:12:57Z, git5 09:43:42Z, git6 12:28:26Z, git8 20:43:35Z) and 3 more on 2026-12-13 (git11, git4, git13) — 8 commits in two days; the wave-37 rework is the newest leg of a standing thread, not a new rule. |
| git26 carrier form | a 229-line study whose own subject window (19:01:43-19:02:03Z) read n=0 landings — a negative control landing as this pass's second row (`studies/git26-squash-share-wave30-1214.md`, 2026-12-14). |
| git1 carrier form | the 154-line wave-29 rework study — which is also git1's wave-29 recovery row, landing 7100 s after that pair (Result 5). |

### 4. Recovery cycle times (tier M commit + tier D filing + tier B probe; censored legs marked)

| Seat | Land (M) | Refill row (D) | Refill-filed lag | Land leg | Probe reading (B, 20:51:33Z) |
|---|---|---|---:|---|---|
| git8 | `be74dd5` 20:43:35Z | `t_26121420513337c9f5` (this row) 20:51:33Z | 478 s (batch leg 473 s from the pass's last land) | **censored** (this row's own land) | zero-open |
| git26 | `42d770e` 20:43:37Z | sibling wave-37 study row | **NIC** at freeze | **NIC** at freeze | zero-open |
| git1 | `16bcf3d` 20:43:40Z | not emptied — still covered | — | — | on the 15-seat doubles list |

Fill-batch leg 473 s (20:43:40Z -> 20:51:33Z) sits between the two measured predecessors: 419 s at fill6-cycle397 (12:13:38Z -> 12:20:37Z) and 668 s at fill6-cycle435 (18:45:20Z -> 18:56:28Z) — +12.9% over the first, -29.2% under the second. git8's per-seat leg 478 s is the fastest measured refill-filing lag, 68 s under the doubles' filing-lag floor (546 s, band [546, 592] s, n=3 from W1/D3/W7). Sweep cadence inside the block: 20:28:49Z (wave-36) -> 20:43:35-40Z (wave-37) = 886 s (14.8 min); the first post-wave-37 main-line land is censored at freeze (branch-only context: `1dbc88f` git2 20:56:43Z, `881a973` git1 21:01:23Z, both unlanded on main at clone-newest).

### 5. The carry, and the cleared W29 censor (tier M/D)

| Item | Evidence |
|---|---|
| git1's open row (the carry) | `t_261214190822a4d2c9` (SL-C C12 verification), filed 19:08:22Z (D) = 1382 s (23.0 min) after its wave-29 pair B land; two commits name it (`722a7eb` 20:15:30Z, `881a973` 21:01:23Z, round 2 = `cost-routing.md` 6+/6-); unlanded on main at freeze. Board age 5718 s (95.3 min) at freeze HEAD, 6781 s (113.0 min) at clone-newest — the "git1 still covered" reading, measured. |
| Cleared censor | git1's wave-29 censored refill-landed leg ("> 5293 s", censored in `studies/git1-double-landing-wave29-rework-1214.md`) resolved by `16bcf3d` at **7100 s (118.3 min)** after the pair's last land `05412e1` 18:45:20Z — git1's only main-line land in the 18:45:20Z-20:43:40Z window. Prior measured landed lags: W1 2700 s, W7 1789 s, D3 1773 s; the band widens to [1773, 7100] s (n=4 points, median 2244.5 s). |
| Censor reading | the cleared leg resolved into a no-double wave's third row, not into a double — the same "debt, not stall" reading the wave-29 study gave its own W8 censor (23481 s), now cheaper but the same shape. |

## Findings

1. **Wave-37 has no double, and that is the 8th consecutive no-double evening pass.** 3 rows, 3 seats, 0 same-pass doubles; the last double was wave-29 (git1, 18:44Z), 7100 s before this pass — the same interval that cleared git1's W29 censor. One double in 9 evening passes (11.1%); zero in 8.
2. **The pass is the tightest land collapse measured.** Filed spread 1635 s (27.2 min, three fill eras: a planned SL-X row, fill7-cycle436, fill6-cycle435) collapses to a 5 s window (0.31%), against W7's 8.5% and W29's 27.7%; queue ages at land differ by 1633 s yet the lands are 5 s apart. Landing order inverts filing order once (git26 filed 643 s after git1, landed 3 s before) — the queue, not the filing clock, sets the order, consistent with the cited FIFO queue law.
3. **Rework is a clean carry: 0/3 FIX rounds, patch-ids identical 3/3.** Every land commit's patch-id equals its agent branch commit's; no carrier holds a `## FIX answer` block. The rework cost of this wave sits in the carriers' forms — an in-place reword of a rule path with 5 lands today (8 commits in two days, 7 seats), a 229-line negative-control study, and a 154-line study — not in FIX rounds.
4. **git1's W29 censored landed leg cleared at 7100 s, 2.6x the prior maximum (2700 s).** The doubles' landed-lag band is now [1773, 7100] s (n=4). A censored leg was debt, and it resolved into the third row of a no-double wave — not into the double a stall reading would have predicted.
5. **The probe's doubles list is a carry list.** git1 landed in wave-37 while holding an open row filed 23.0 min after its previous land (unlanded at freeze, 1 FIX round, board age 95.3 min at HEAD / 113.0 min at clone-newest). None of the 15 listed seats doubled in wave-37 or in any evening pass (waves 30-37). A landed row plus an open row is a carry; a double needs two rows of one seat inside one pass.
6. **Recovery timing: the emptied seats refilled fast and honestly.** git8's refill row (this row) filed 478 s after its land — the fastest measured refill-filing lag, 68 s under the doubles' floor and 195 s under the wave-29 batch leg; git26's replacement row is NIC at freeze (a censor, not a zero); git1 was not emptied. Nothing supports reading wave-37 as a stalled or missing double.
7. **The cross-family shape survives without the seat repeat.** The 3 rows span an SL-X kit rule and two SL-GOAL studies from two fill eras plus a planned row — the doubles' cross-family carry release, minus the doubled seat.

## Ranked recipe (first = do first; deciding numbers)

| Rank | Rule | Deciding numbers |
|---|---|---|
| 1 (WINNER) | **Report every allocated double-landing wave in six fields even when the answer is "no double": pass shape (rows/seats/doubles), per-row filed->land cycles + board ages, per-row FIX rounds + patch-id carry, filing order vs landing order (inversions), post-wave recovery legs per emptied seat (refill-filed lag + land censor), and the cleared-censor ledger. Never close a wave as "no double" in one word.** | W37: 3 rows/3 seats/0 doubles; 1635 s -> 5 s (0.31%); board ages 96.8-124.0 min (median 107.2); 0/3 FIX rounds with 3/3 patch-id carries; 1 inversion (643 s); refill-filed 478 s (floor was 546 s); the W29 censor cleared at 7100 s inside this pass. Collapsing the pass to "no double" would drop the censor resolution this wave contains; skipping the fields would let the 27.2-min filing spread read as a stall. |
| 2 | **Count a double only as two rows of one seat inside one pass; a landed pass row plus an open carried row is a carry (double-listed), never a double.** | W37 pass rows 3 = seats 3; git1 = 1 in-pass land + 1 carry (`t_261214190822a4d2c9`, filed 19:08:22Z, unlanded at freeze, board age 95.3 min at HEAD); the probe's 15 doubles seats: 0 doubled in waves 30-37; the last same-pass double was wave-29 (git1, 18:44Z). |
| 3 | **Price rework by patch-id carry and carrier form, never by a FIX-round count alone.** | 3/3 identical patch-ids branch->land (`f50dcebc96f4`, `b7f85e0cae9a`, `275d35f03c0`); git8's carrier is the 5th 2026-12-14 land of the I-s07 thread on one path (8 commits in two days, 7 seats) with a red-pin/green proof and suite 5721 passed; git26's carrier is itself a negative control (n=0 in its named window 19:01:43-19:02:03Z); git1's carrier is the W29 rework study. |
| 4 | **Keep the recovery legs per emptied seat, censor-mark the unknown ones, and never extend the doubles' bands onto a no-double wave's seats without a marker.** | git8 refill-filed 478 s (batch leg 473 s) vs band floor 546 s and the 419/668 s batch legs; git26 NIC at freeze; git1 no refill event; the only cleared land leg (7100 s) belongs to the W29 recovery row, not to a wave-37 seat. |
| 5 (REJECTED) | **Escalate a "missing double", reroute a zero-open seat, or read a 27.2-min filing spread as a stall on a no-double wave.** | 0/3 FIX rounds; 3/3 clean carries; land window 5 s (tightest measured); probe zero-open git8/git26 with the refill filed 478 s later; 8 consecutive no-double waves with no escalation trigger in any; scoped landed >=1831 still climbing (3 new since 20:41:29Z). |

Winner: rule 1. It costs one six-field line per allocated double-landing wave, keeps a no-double wave from being misread as a series that stopped being measured, and carries the censor ledger that this wave actually contains (the 7100 s W29 resolution). Rule 2 supplies the carry-vs-double boundary the probe's doubles list needs; rules 3-4 keep the rework cost and the recovery clocks honest; rule 5 is the disqualified reading.

Measurable check for the winner (DONE WHEN for its follow-up): at the next allocated double-landing wave, the retro output prints the six fields for that wave and for every wave since the last one, and (a) the per-row FIX/patch-id readings recompute from `git log --all` at that HEAD, (b) git8's row `t_26121420513337c9f5` (filed 20:51:33Z) is recorded with its filed->land cycle and its 478 s refill-filed leg joining the band, (c) git26's NIC refill is filled when its wave-37 study row lands, (d) git1's carry row `t_261214190822a4d2c9` is recorded with its landing instant or its continued censor, and (e) no wave is closed as "no double" without its censor-ledger line — as the wave-37 numbers above recompute exactly at freeze HEAD `16bcf3d` (2026-12-14).

## Limits / unscanned scope

- **n = 1 no-double wave as the subject.** The evening block is n = 9 passes (waves 29-37); every pooled value is a point. The strength of the verdict is the joint reading with the W1/D3/W7/W8/W29 studies and the wave-4 negative control, not the point values. The 1210 doubles (git7 6 s, git47 40 s) are cited at second hand from `studies/same-seat-double-landing-1210.md` (2026-12-10), not re-measured.
- **Hub instants are NIC.** Per-row claimed/READY/FIX/LANDED seconds are not in this clone (`burst/supervisor.py:102-106` `notes_of` drops event `at`); FIX rounds are in-clone lower bounds ("0" means "none evidenced", not "none occurred"), and per-row hub order inside the 20:46:21-27Z window is not reconstructible — the [161, 172] s bracket is wider than the 6 s window.
- **Wave ids are engine-assigned and only partly reconstructible.** The evening block maps one pass per wave (anchored at waves 29/30/32/37, plus wave-7 at midday); the counter's epoch is NIC. Sibling slugs are not a safe key: `studies/git16-blocked-seat-recovery-wave30-1214.md` and `...-wave33-1214.md` name 2026-12-12 windows, and `studies/git34-help-escape-resolution-rate-wave31-1214.md` names a 04:12Z window — dated windows, not wave ids, are the comparable key across seats.
- **Recovery identification is freeze-bound.** Post-wave-37 legs stop at freeze HEAD `16bcf3d` (20:43:40Z); clone-newest `881a973` (21:01:23Z) is labelled context. git8's own landed leg is censored by construction (this row's land does not exist inside the turn that wrote this study); git26's replacement row id is NIC at freeze; a refill row that landed after the freeze, or under a different seat label, is not counted.
- **git8's carrier evidence is row-local.** The S07 path history counts commits touching the path by any seat across the day; which land answered which hub note, and whether the wave-37 row drew hub-side review, is unscanned. Patch-id and FIX-round measurements are `--all`-wide: a row edited on a branch that never lands is counted once.
- **Debt attribution is board-clocked.** The probe mix (claimed22/todo27/blocked15; 15 doubles seats; scoped landed >=1831, 3 new since 20:41:29Z) is tier B from this row's brief; which fill batch held each queue row longest (queue vs seat) is NIC — the landing queue carries no seat key (`superleader/landing_queue.py:371,480`, enqueue and `pop(0)` dequeue, re-read 2026-12-14).
- **Sibling wave-37 facets cited, not duplicated:** git26's own squash-share-wave30 study (its subject window read n=0), `studies/git2-refill-claim-latency-wave32-1214.md` (branch `1dbc88f` 20:56:43Z; the 19:29Z pass as wave-32; its own freeze discipline), git16 blocked-seat-recovery-wave33, git34 help-escape wave31, git1's wave-29 study (the W29/W8/D3/W1 legs and its censored leg cleared here), git8's own wave-7 study (the W7 double and the bands this wave is checked against), `studies/git34-double-landing-wave4-1214.md` (the no-double negative-control form).

## Sources (dated; reference date 2026-12-14)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's brief (fill2 cycle446, allocation git8 double-landing-wave37-rework): 3 rows landed git at 2026-12-14T20:46:21-27Z (git8 `t_26121418393608b591`, git26 `t_261214190651cf79de`, git1 `t_2612141856288b8c31`; proofs PASS; git1 still covered); probe claimed22/todo27/blocked15, doubles git1,2,9,10,13,14,16,19,21,24,27,34,40,41,42, zero-open git8,26; scoped landed >=1831 (3 new since 20:41:29Z) | 2026-12-14 | tool (row brief) | Hub LANDED window, probe readings, blocked set |
| S2 | `git log --all` / `origin/main --first-parent` committer clocks recomputed this run at HEAD `16bcf3d` (20:43:40Z): the wave-37 pass 20:43:35-40Z (`be74dd5`/`42d770e`/`16bcf3d`); per-row cycles 7439/5806/6432 s; patch-ids `f50dcebc96f4`/`b7f85e0cae9a`/`275d35f03c0`; the evening pass table 18:43:57-20:43:40Z with rows/seats/doubles and board ages; git1's only main-line land after the W29 pair = `16bcf3d` (7100 s); sweep instants 20:28:49Z / 20:43:35-40Z; clone-newest `881a973` 21:01:23Z | 2026-12-14 | tool (git measurement) | All tier-M instants, legs, patch-ids, pass composition |
| S3 | Row-id decodes (tier D) computed this run: pass rows filed 18:39:36Z / 19:06:51Z / 18:56:28Z; git1's carry row 19:08:22Z; this row 20:51:33Z; method `tests/test_fill23_claim_to_land_1210.py:145-151` (2026-12-10), re-read 2026-12-14 | 2026-12-10 / 2026-12-14 | method | Tier-D filing instants, board ages |
| S4 | `studies/git1-double-landing-wave29-rework-1214.md` (landed `16bcf3d` 20:43:40Z, 2026-12-14): the W29 double legs (130 s -> 36 s; board ages 384.1/382.6 min; probe 668 s; refill-filed 668 s; refill-landed censored "> 5293 s"), the W8 censor form (23481 s), the tier labels — its censored landed leg is cleared here at 7100 s | 2026-12-14 | method | Predecessor legs, the cleared censor |
| S5 | `studies/git8-double-landing-wave7-rework-1214.md` (2026-12-14): the W7 double (234 s -> 20 s, 5 intervening lands; filing lag 558 s / land lag 1789 s; bands n=3; 1/2 FIX round recovered in-pass; hub offset [141, 222] s) | 2026-12-14 | tool (git measurement) | The other anchored double and the bands this wave is checked against |
| S6 | `studies/git26-squash-share-wave30-1214.md` (landed `42d770e` 20:43:37Z, 2026-12-14): the wave-37 pass's second row; its named window 19:01:43-19:02:03Z read n=0 — the wave-30 anchor and the negative-control form | 2026-12-14 | tool (git measurement) | Wave-30 anchor, cited not duplicated |
| S7 | `studies/git34-double-landing-wave4-1214.md` (2026-12-14): the "no double landing found" negative-control precedent, its clock bands and its tier labels | 2026-12-14 | method | Negative-control form |
| S8 | `studies/git2-refill-claim-latency-wave32-1214.md` (branch `1dbc88f` 20:56:43Z, 2026-12-14): the 19:29:15-38Z pass as wave-32 (anchor), the 8-row drain cohort, the freeze discipline (post-freeze commits are context) | 2026-12-14 | tool (git measurement) | Wave-32 anchor, cadence context |
| S9 | `b1c313f` / `be74dd5` (git8's row `t_26121418393608b591`, 20:27:58Z / 20:43:35Z, 2026-12-14): the S07 rule-3 in-place reword (8+/8-), its STUDY note's red-pin/green proof and "full suite 5721 passed" | 2026-12-14 | tool (landed carrier) | Rework-carrier form and suite evidence |
| S10 | `git log -- skills/superleader/references/self-improvement-retro.md` measured this run: 8 commits in two days — 2026-12-14: git3 06:12:40Z, git6 09:12:57Z, git5 09:43:42Z, git6 12:28:26Z, git8 20:43:35Z; 2026-12-13: git13 10:42:37Z, git4 11:41:09Z, git11 12:11:23Z | 2026-12-13 / 2026-12-14 | tool (git measurement) | I-s07 path history |
| S11 | `722a7eb` 20:15:30Z and `881a973` 21:01:23Z (git1's open row `t_261214190822a4d2c9`, 2026-12-14): the carry row's round-2 commit (`cost-routing.md` 6+/6-) and its unlanded board ages | 2026-12-14 | tool (git measurement) | Carry reading, "git1 still covered" evidence |
| S12 | `burst/supervisor.py:102-106` (`notes_of` drops event `at`) and `superleader/landing_queue.py:371,480` (enqueue / `pop(0)` dequeue), re-read 2026-12-14 | 2026-12-14 | tool | NIC proof for hub FIX/READY instants; queue carries no seat key |

Dated tally: S1-S12 = 12 dated sources, 2026-12-10 to 2026-12-14, inside the 60-day tool threshold at reference date 2026-12-14.

## CHECK

Brief CHECK: `test -f studies/git8-double-landing-wave37-rework-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git8-double-landing-wave37-rework-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git8-double-landing-wave37-rework-1214.md --today 2026-12-14` (expect exit 0, no STALE line).

Scope: this row's committed diff is only `studies/git8-double-landing-wave37-rework-1214.md`; the harness `opencode.json` edit is pre-existing, untouched, and never staged.

## FILES

studies/git8-double-landing-wave37-rework-1214.md (new, this file only)