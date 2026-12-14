# SL-GOAL study: git8 double-landing wave7 rework paths and recovery cycle times (2026-12-14)

Slug: `git8-double-landing-wave7-rework-1214` · Seat: git8 · This row: `t_2612141213382acc93` (SL-GOAL fill23 cycle396; allocation git8 double-landing-wave7-rework) · Date: 2026-12-14

FILES: studies/git8-double-landing-wave7-rework-1214.md (new; this file only)

Scope note: `opencode.json` carries a pre-existing unstaged harness edit in this worktree (1 line, the harness model swap, present before this row's first edit). It is not row work, is left untouched, and is not committed by this row (in-tree precedent `studies/overnight-wave-accounting-1210.md:12-15`).

## STUDY note (FIRST-GO, 5 parts, written before the first body line)

- **ASKS:** One new file answering, with dated hub/git evidence and a ranked rule: for the wave-7 double landing of 2026-12-14 (git6 lands two rows in one 15-commit pass: `t_261214091939141a65` landed `9ce9007` 11:58:17Z and `t_261214092333d1b88a` landed `02c982e` 11:58:37Z), what rework paths followed — on the pair itself (FIX rounds, form changes) and for the seat afterwards (refill-and-reclaim legs) — what were the recovery cycle times, and how do they compare with the two measured predecessor doubles (2026-12-12 and the 2026-12-14 wave-3 pair)? Deliverable: this file only — question, method (row sets + time fields, bands), results table (n + medians/rates), ranked recipe with deciding numbers, limits/unscanned scope, >=5 dated citations.
- **BEST:** Reuse, do not rebuild. The wave-7 pass (15 commits, 11:58:01-48Z), the hub LANDED window 12:01:09-43Z, and the 4/15 FIX recoveries (git6, git8, git15, git17; all test carriers; exactly one FIX round each) are owned by `studies/git30-fix-landed-recovery-wave7-1214.md` (2026-12-14) and `studies/git12-claimed-to-land-cycle-time-wave7-1214.md` (2026-12-14, which names git6 the only repeat seat, 234 s filed / 20 s landed). Predecessor double-landing rework legs and forms are owned by `studies/git1-double-landing-wave3-rework-1214.md` (2026-12-14) and `studies/git1-double-landing-1212.md` (2026-12-12); the 1210 same-seat doubles by `studies/same-seat-double-landing-1210.md` (2026-12-10). Row-id filing decode method: `tests/test_fill23_claim_to_land_1210.py:147-149`. Gap owned here: nobody has priced the wave-7 double's rework path (the FIX-recovered first row of the pair) and its recovery cycle times (filing lag, land lag, recovery-row form) as one table, nor recomputed the predecessor next-land median with the W1 leg error fixed, nor traced the recovery row to the double's own plan batch.
- **DATA:** Measured 2026-12-14 in this worktree at freeze HEAD `bc4c772` (committer 2026-12-14T12:08:42-05:00), stdlib `datetime` over `git log --all` committer clocks (tier M) for the whole pass and every git6/git4/git1 commit named, row-id filing decodes (tier D), patch-ids via `git patch-id --stable`, and FIX-round evidence read from landed carrier text (tier Mq). The hub LANDED window 12:01:09-43Z, the probe readings, and scoped landed >=1715 (15 new since 11:52:33Z) are tier B from this row's brief. Per-row hub READY/FIX/claimed/LANDED seconds are not in this clone (`burst/supervisor.py:102-106` `notes_of` drops event `at`), so recovery is reported as git-clock + decode brackets, never as a hub instant. n = 1 wave-7 double; pooled medians use n = 3 doubles (2 seats, 2 days); rates are points, not headlines.
- **PLAN:** (1) fix the 15-commit pass from git (tier M) and the git6 pair with row ids; (2) measure pair mechanics: filed gap, land gap, positions, intervening count, patch-ids, per-row cycles; (3) read FIX evidence in the landed carriers of both pair rows (tier Mq lower bound); (4) measure post-double legs: recovery-row filing decode, next git6 lands, teammate spillover from the plan batch; (5) recompute predecessor legs from git + the cited studies, flagging the W1 printed total; (6) pool filing-lag and land-lag bands n=3; (7) ranked recipe by deciding numbers; (8) brief CHECK + freshness + full suite via the checker; (9) commit only this file by explicit path.
- **DONE-10/10:** file exists non-empty; brief CHECK dated-count >= 5; question/method/results/ranked-recipe/limits all present with named row ids and timestamps; `git status` shows only this study file as row work (the noted harness artifact aside); full suite green.

Note on form: the kit preamble names `tools/test_study_door.py` as the FIRST-GO check; that path does not exist in this clone (`tools/` contains only `study_freshness_check.py`, measured 2026-12-14). The house substitute used here and by the sibling 1214 studies is this embedded STUDY note plus the brief CHECK and the freshness tool; no door pass is claimed.

## Question

When one seat (git6) lands two rows inside one burst-lander wave — the 15-commit wave-7 pass of 2026-12-14 — what rework paths follow (FIX rounds and form changes on the pair itself; refill-and-reclaim legs for the seat afterwards), what are the recovery cycle times, and how do they compare with the two measured predecessor doubles (2026-12-12 and the 2026-12-14 wave-3 pair)? Which single reporting rule keeps the next double landing's recovery from being misread as "the seat stalled"?

## Method

Row sets and time fields (all UTC; tier M = measured in-clone git, tier B = brief/hub relayed, tier D = row-id decode, tier Mq = quoted inside landed carrier text, tier NIC = not in clone):

- **Freeze (tier M):** HEAD `bc4c772` (committer 2026-12-14T12:08:42-05:00). All git times are recomputed from git-clock committer times at this freeze.
- **Wave-7 pass W7 (tier M, 2026-12-14):** 15 commits 11:58:01Z-11:58:48Z (47 s window) across 14 seats: `23bcb00` git9 11:58:01Z, `423cf9b` git41 11:58:04Z, `a05660b` git50 11:58:05Z, `f7e85c2` git5 11:58:15Z, `9ce9007` git6 11:58:17Z, `dbbd9a9` git2 11:58:27Z, `664e676` git15 11:58:29Z, `e223182` git30 11:58:31Z, `5b9d886` git17 11:58:33Z, `547a293` git26 11:58:35Z, `02c982e` git6 11:58:37Z, `4c23860` git21 11:58:39Z, `d5c86de` git23 11:58:42Z, `06362ae` git8 11:58:45Z, `9634ba6` git24 11:58:48Z. Fill tags of the 15: 8 fill18-cycle394 (git5, git2, git30, git26, git21, git23, git24, git50), 2 fill10-cycle385 (git6 r1, git8), 2 fill9 (git15, git17), 1 fill4-cycle392 (git41), 2 SL-PLAN (git9, git6 r2).
- **Double pair (tier M + D):** git6 rows `t_261214091939141a65` (filed 09:19:39Z D, `9ce9007` 11:58:17Z, SL-GOAL study git6 sweep-exit-rounds-wave3 [fill10-cycle385], carrier `tests/test_git6_sweep_exit_rounds_wave3_1214.py`) and `t_261214092333d1b88a` (filed 09:23:33Z D, `02c982e` 11:58:37Z, SL-PLAN round 51 (areas I), carriers `docs/next_rows/I-s03-unready-brief.md` + `docs/next_rows/I-s07-repeated-fault-check.md`).
- **Rework rounds (tier Mq):** a pair row with a `## FIX answer` block in its landed carrier drew a FIX round; "0 rounds" is a lower bound. Hub FIX notes are NIC.
- **Post-double recovery (tier M + D):** first git6 commit after the last pair land (`9dc98a1` 12:28:26Z, row `t_2612141207556e773d` filed 12:07:55Z); second visible at freeze (`f1e3b3c` 16:58:34Z, row `t_261214122253aaa8c1` filed 12:22:53Z); teammate spillover `8b19f86` git4 12:43:07Z (row `t_2612140923233cd693` filed 09:23:23Z); same-allocation earlier land `5fc2f27` 09:12:57Z (row `t_26121407524458cc57` filed 07:52:44Z).
- **Predecessors (tier M + B, cited):** W1 2026-12-12 git1 pair `e3486638b0cb` 01:39:50Z + `03c3e1340312` 01:40:16Z, probe 01:49:57Z B, next land `4f01c64` 02:25:16Z; W3 2026-12-14 git1 pair `c5af3297c674` 09:13:16Z + `f57c2ba7aa14` 09:14:07Z, probe 09:19:06Z B, next land `003486d9` 09:43:40Z (both recovery shas re-verified at freeze).
- **Hub bracket (tier B):** LANDED window 12:01:09Z-12:01:43Z per this row's brief; endpoints vs git clock give the offset bracket [141, 222] s (recomputed; matches `studies/git30-fix-landed-recovery-wave7-1214.md`).
- **Bands:** per double (n=3 pooled doubles, W1/W3/W7; every rate is a point). The strength of the verdict is the joint reading of the three doubles plus the sibling wave-7 studies.

## Results

### The wave-7 double landing (tier M/D; clocks labelled per leg)

| Pair row | Filed (D) | Landed commit (M) | Filed -> land | Pass position | FIX rounds (Mq) | Carrier form |
|---|---|---|---:|---|---:|---|
| `t_261214091939141a65` | 09:19:39Z | `9ce9007` 11:58:17Z | 9518 s (2 h 38 m) | 5 / 15 | 1 (round 1 -> 2) | test carrier, 375 lines |
| `t_261214092333d1b88a` | 09:23:33Z | `02c982e` 11:58:37Z | 9304 s (2 h 35 m) | 11 / 15 | 0 evidenced | 2 plan docs |

Filed gap 234 s; land gap 20 s (5 intervening lands); collapse ratio 20/234 = 8.5%. Queue age at land differs 214 s (9518 vs 9304 s) yet the lands are 20 s apart. Patch-ids distinct 2/2 (`067f7a1b653b` vs `efeaa6fd432c`): two real rows, not a re-land. The pair spans two allocation families (fill10-cycle385 study + SL-PLAN row), as both predecessor pairs did.

### Pair rework: the first row's FIX round (tier Mq)

| Item | Evidence |
|---|---|
| Send-back | `tests/test_git6_sweep_exit_rounds_wave3_1214.py:62`: "`FIX: changed files outside the brief's FILES: studies/git6-sweep-exit-rounds-wave3-1214.md [burst_lander round 1]`" (landed in `9ce9007`, 2026-12-14) |
| Recovery | same carrier lines 58-72: round 2 landed the brief-FILES test form (375 lines); the study `.md` was dropped |
| Cost | the FIX-recovered row still landed inside the same pass (position 5 of 15, window 47 s); no extra recovery pass is visible in-clone; the FIX leg itself is hub-side NIC |
| Cohort shape | 4/15 pass rows show the same one-round FIX -> test-carrier recovery (git6, git8, git15, git17; `studies/git30-fix-landed-recovery-wave7-1214.md`, 2026-12-14) — including git8's own row `t_261214091943e44c84` filed 09:19:43Z (4 s after the pair's first row, same fill10-cycle385 tag), landed `06362ae` 11:58:45Z, `tests/test_git8_batch_second_row_survival_1214.py:31` "`## FIX answer (round 2 form change)`" |

### Recovery legs per double (tier M + D; probe legs tier B; clocks never pooled)

| Double | Last land of pair (M) | Recovery row filed (D) | Filing lag (s) | Next land of seat (M) | Land lag (s) | Recovery form |
|---|---|---|---:|---|---:|---|
| W1 2026-12-12 git1 | `03c3e1340312` 01:40:16Z | `t_26121201500828dac8` 01:50:08Z | 592 (9.9 min) | `4f01c64` 02:25:16Z | 2700 (45.0 min) | self-audit study of the double (`studies/git1-double-landing-1212.md`) |
| W3 2026-12-14 git1 | `f57c2ba7aa14` 09:14:07Z | `t_261214092313937651` 09:23:13Z | 546 (9.1 min) | `003486d9` 09:43:40Z | 1773 (29.6 min) | SL-A rule refinement (`skills/superleader/references/cost-routing.md`) |
| W7 2026-12-14 git6 | `02c982e` 11:58:37Z | `t_2612141207556e773d` 12:07:55Z | 558 (9.3 min) | `9dc98a1` 12:28:26Z | 1789 (29.8 min) | re-filed same-allocation rule row (I-s07), deepening `skills/superleader/references/self-improvement-retro.md` 4+/4- -> 6+/6- |
| Band (n=3) | — | — | **546-592 s, median 558** | — | **1773-2700 s, median 1789** | never a fixed template |

W1's land lag is recomputed here as 2700 s (581 s probe lag + 2119 s refill, both tier B/cited); the predecessor printed 2520 s (42.0 min), which its own legs refute (581 + 2119 = 2700); W3's 1773 s reproduces exactly (299 + 1474). With the correction the pooled median is 1789 s, not 2146.5 s.

### Post-double path detail (tier M/D)

| Leg | Instant | Lag from last pair land |
|---|---|---:|
| Recovery row filed (tier D decode) | 12:07:55Z | 558 s |
| Recovery row landed `9dc98a1` | 12:28:26Z | 1789 s |
| Second visible post-double land `f1e3b3c` (SL-PLAN round 52 areas E F) | 16:58:34Z | 17997 s (freeze-bound) |
| Teammate spillover `8b19f86` git4 (SL-X I-s03-unready-brief, from the pair's plan batch) | 12:43:07Z | 2670 s |
| Same-allocation earlier land `5fc2f27` (row `t_26121407524458cc57`, filed 07:52:44Z, 4+/4-) | 09:12:57Z | -9940 s (before the pair) |

The recovery land deepens the seat's own thread: same allocation (I-s07-repeated-fault-check), same file, a larger edit (4+/4- -> 6+/6-), 11729 s after the first I-s07 land. Both plan docs the pair re-lands (`docs/next_rows/I-s03-unready-brief.md`, `docs/next_rows/I-s07-repeated-fault-check.md`) have 74 commits each since 2026-12-10 — the plan batch is a standing re-issue, and git4's I-s03 land (2670 s after the pair) shows the recovery path is not seat-private.

### Cohort / probe context (tier M/B/D)

| Item | Value |
|---|---|
| Pass window (15 commits) | 11:58:01Z-11:58:48Z, 47 s |
| Hub LANDED window (tier B, brief) | 12:01:09Z-12:01:43Z; offset bracket vs git clock [141, 222] s |
| Probe (this row's filing decode, tier D) | 12:13:38Z: git6 a single-row hold (absent from the brief's doubles list); 10 of the 14 pass seats zero-open; scoped landed >=1715 (15 new since 11:52:33Z, tier B) |

## Findings

1. **The wave-7 double is the third measured same-seat same-pass double, and the tightest.** Land gaps: W1 26 s, W3 51 s, W7 20 s (the 1210 doubles, cited at second hand, were 6 s and 40 s). The pair spans two allocation families, as both predecessors did — a double is a cross-family carry release, not a batch artifact.
2. **Filing spread collapses on landing.** 234 s -> 20 s (8.5%) mirrors W1's 275 s -> 26 s (9.5%): the seat drained both carried rows in one 47 s pass with 5 intervening lands, and queue ages at land differ by 214 s. W3 is the counter-shape (19 s filed -> 51 s landed, order inverted): when the pass is busy, the pass sets the gap, not the queue.
3. **This pair drew rework the predecessors did not.** W7's first row returned through a lander FIX round (1 -> 2, send-back for landing outside the brief's FILES) and recovered by form change (study -> 375-line test carrier), still landing in-pass at position 5/15; the second row was first-try. W1 and W3 pairs were first-try with 0 in-clone rounds. A "double landed clean" claim needs the per-row FIX count.
4. **The post-double rework path is a deepening of the seat's own thread.** The recovery row re-files an allocation the seat landed 3 h 15 m earlier (11729 s) and enlarges the same file (4+/4- -> 6+/6-). Forms across doubles: W1 self-audit study, W3 rule refinement, W7 rule deepening — the form tracks the brief's open work, never a fixed recovery template.
5. **Recovery timing is stable: ~9 min to re-engage, ~30 min to next land.** Filing lag [546, 592] s (median 558 s, spread 46 s); land lag [1773, 2700] s (median 1789 s; W7 = 1789 s, 0.9% over W3). Two seats, two days, three doubles: a double landing is followed by a refill inside 10 minutes, not a stall.
6. **The predecessor W1 land lag is mis-stated.** 581 + 2119 = 2700 s, printed 2520 s; W3 reproduces exactly. The corrected pooled median (1789 s) is what the next double's retro should check against.
7. **The recovery path is not seat-private.** The pair's second land re-issued the I-s03/I-s07 plan docs; git4 landed the companion I-s03 row 2670 s after the pair's last land (cycle 11984 s). The double's plan batch is the recovery source for its neighbors too.
8. **By the probe the carry had drained.** At this row's filing decode (12:13:38Z, tier D), git6 is a single-row hold, not in the doubles list, and 10 of 14 pass seats are zero-open. The double was a release event; an escalation read on it would have been wrong.

## Ranked recipe (first = do first; deciding numbers)

| Rank | Rule | Deciding numbers |
|---|---|---|
| 1 (WINNER) | **Report every double landing as five fields: filed gap (D), land gap + intervening count (M), per-row filed->land cycles, FIX rounds per row (Mq lower bound), post-double legs (filing lag D, land lag M). Never collapse to one "double" count, and never quote filed->landed as recovery.** | W7: 234 s -> 20 s (8.5%; W1 9.5%); filing lag 558 s inside the [546, 592] s band (n=3); land lag 1789 s vs median 1789 s. Collapsing reads the 20 s gap as a stall (5 intervening lands say otherwise); quoting 9518/9304 s cycles would blame the lander for 2.5 h of queue age. |
| 2 | **Count the pair's FIX rounds before calling the double clean.** W7 r1: one FIX round, form change study -> test carrier, landed in-pass (5/15). | 1/2 vs W1 0/2 and W3 0/2; recovered carrier 375 lines (`tests/test_git6_sweep_exit_rounds_wave3_1214.py:62`); 4/15 same-shape recoveries in the pass (git30, 2026-12-14). |
| 3 | **Expect the recovery row ~9 min after the last pair land and its land ~30 min after, as a deepening of the seat's own thread.** Check the recovery row's allocation and file against the seat's earlier lands before calling it new work. | Filing lag band 546-592 s (n=3); W7 recovery = same allocation re-filed 11729 s later, same file 4+/4- -> 6+/6-. |
| 4 | **Price the double's plan batch as the recovery source for teammates; keep it gap-only from the sibling plan/claim studies.** | Plan docs re-landed 74x each since 2026-12-10 (path-level); git4's companion land 2670 s after the pair's last land, cycle 11984 s. |
| 5 (REJECTED) | **Escalate or reroute a doubled seat, or read a short land gap as a stall.** | Pass window 47 s with 5 intervening lands; refill at 1789 s (band median 1789 s, n=3); probe at 12:13:38Z shows a single-row hold. All four readings cut against escalation. |

Winner: rule 1. It costs one five-field line per double landing and removes both misreadings measured across the three doubles (seconds-as-stall, and filed->landed-as-recovery), while rule 2 supplies the FIX count that made W7's double different from its predecessors. Rules 3-4 keep the recovery form and its provenance honest; rule 5 is the disqualified reading.

Measurable check for the winner (DONE WHEN for its follow-up): at the next double-landing wave, the retro output prints per double: filed gap, land gap + intervening count, per-row cycles, per-row FIX rounds with carrier lines, filing lag and land lag — each tier-labelled; a recomputation from git + the brief at that HEAD reproduces every leg exactly (as 234/20 s here, and the 546-592 s filing band across W1/W3/W7, reproduce, 2026-12-14).

## Limits / unscanned scope

- **n = 1 double in wave-7.** Pooled medians use n = 3 doubles (git1 x2 days, git6); every rate is a point. The 1210 doubles (git7 6 s, git47 40 s) are cited at second hand from `studies/same-seat-double-landing-1210.md` (2026-12-10), not re-measured.
- **Hub instants are NIC.** Per-row claimed/READY/FIX/LANDED seconds are not in this clone (`burst/supervisor.py:102-106` `notes_of` drops event `at`). FIX rounds are in-clone lower bounds read from landed carrier text (tier Mq); "0 rounds" means "none evidenced", not "none occurred". The hub LANDED window 12:01:09-43Z is a batch window (tier B) with offset bracket [141, 222] s; per-row hub order inside the pass is NIC.
- **Filing instants are row-id decodes (tier D)**, method `tests/test_fill23_claim_to_land_1210.py:147-149` (2026-12-10), not hub filing events.
- **Recovery identification is freeze-bound.** Post-double legs stop at freeze HEAD `bc4c772` (committer 2026-12-14T12:08:42-05:00); `f1e3b3c` 16:58:34Z is the last visible git6 land. A recovery row that landed after the freeze, or under a different seat label, is not counted.
- **Sibling facets cited, not duplicated:** `studies/git12-claimed-to-land-cycle-time-wave7-1214.md` (2026-12-14, claimed->land cycles; git6 the only repeat seat), `studies/git30-fix-landed-recovery-wave7-1214.md` (2026-12-14, the 4 FIX recoveries in detail), git46/git50 fix-to-landed-wave7 paths (in flight at filing), git16 companion-landed-twice (2026-12-14), git20 pulse-release outcomes, git21 HELP-escape rate, git15 seat-claim age, git17/git23 verdict timing, git26 squash share, git41 seat pace, git24 READY->land speed, git42 refill latency.
- **The probe doubles list (git1,2,3,4,7,10,13,14,19,27,40) is brief-relayed (tier B);** whether any of them lands a double in a later wave is unscanned here.
- **W3's inverted land order** (later-filed row landed first) is git-clock measured inside the predecessor study; hub queue order is NIC.
- **Plan-doc counts are path-level** (74 commits touch each path since 2026-12-10); which rounds changed which bullet is unscanned.

## Sources (dated; reference date 2026-12-14)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's brief (fill23 cycle396, allocation git8 double-landing-wave7-rework): 15 rows landed git at 2026-12-14T12:01:09-43Z (git2,5,6x2,8,9,15,17,21,23,24,26,30,41,50; 8 fill18 rows; git50 proof `a05660b00b38` PASS); probe: git6 a single hold, 10/14 pass seats zero-open; scoped landed >=1715 (15 new since 11:52:33Z) | 2026-12-14 | tool (row brief) | Hub window, probe context, pass seat list |
| S2 | `git log --all` committer clocks recomputed this run at HEAD `bc4c772`: the 15-commit pass 11:58:01-48Z; git6 pair `9ce9007` 11:58:17Z + `02c982e` 11:58:37Z; next git6 lands `9dc98a1` 12:28:26Z and `f1e3b3c` 16:58:34Z; git4 `8b19f86` 12:43:07Z; git8 `06362ae` 11:58:45Z; patch-ids `067f7a1b653b`/`efeaa6fd432c` | 2026-12-14 | tool (git measurement) | All tier-M instants, legs, patch-ids |
| S3 | `tests/test_fill23_claim_to_land_1210.py:147-149` (row-id first-12-digits decode), re-read 2026-12-14 | 2026-12-10 | method | Tier-D filing instants |
| S4 | `studies/git1-double-landing-wave3-rework-1214.md` (2026-12-14): W1/W3 legs 581/299 s probe, 2119/1474 s refill, recovery forms; its W1 land lag printed 2520 s, refuted by its own legs (581+2119=2700) — corrected here | 2026-12-14 | tool (git measurement) | Predecessor legs and forms, corrected |
| S5 | `studies/git1-double-landing-1212.md` (2026-12-12): W1 pair rows, git lands 01:39:50Z/01:40:16Z, hub LANDED notes 01:42:49Z/01:43:17Z, 26 s git gap, 10 intervening | 2026-12-12 | method | W1 mechanics reused |
| S6 | `studies/same-seat-double-landing-1210.md` (2026-12-10): git7 pair 6 s, git47 pair 40 s, cycle49 window 00:17:08-56Z (48 s), 14 rows | 2026-12-10 | method | 1210 double scales, cited |
| S7 | `studies/git12-claimed-to-land-cycle-time-wave7-1214.md` (2026-12-14): git6 the only repeat seat, filed 234 s / landed 20 s apart, 15-row per-row table | 2026-12-14 | tool (git measurement) | Double identification, cited not duplicated |
| S8 | `studies/git30-fix-landed-recovery-wave7-1214.md` (2026-12-14): 4/15 FIX recoveries (git6, git8, git15, git17), all test carriers, exactly one FIX round each; hub offset [141, 222] s | 2026-12-14 | tool (git measurement) | FIX cohort shape, offset bracket |
| S9 | `tests/test_git6_sweep_exit_rounds_wave3_1214.py:58-72` (landed in `9ce9007`, 2026-12-14): the round-1 FIX send-back and the round-2 test-carrier form | 2026-12-14 | tool (landed carrier) | Pair rework evidence (tier Mq) |
| S10 | `tests/test_git8_batch_second_row_survival_1214.py:31` (landed in `06362ae`, 2026-12-14): "`## FIX answer (round 2 form change)`" for git8's own pass row | 2026-12-14 | tool (landed carrier) | Same-shape cohort recovery |
| S11 | `git log -- docs/next_rows/I-s07-repeated-fault-check.md docs/next_rows/I-s03-unready-brief.md` (74 commits each since 2026-12-10; re-issued by `02c982e` 2026-12-14), measured 2026-12-14 | 2026-12-10 / 2026-12-14 | tool (git measurement) | Plan-batch re-issue and teammate spillover |
| S12 | `burst/supervisor.py:102-106` (`notes_of` drops event `at`) and `superleader/files_disjoint.py:103-107` (FILES first-token parse), re-read 2026-12-14 | 2026-12-14 | tool | NIC boundary for hub FIX/READY instants |

Dated tally: S1-S12 = 12 dated sources, 2026-12-10 to 2026-12-14, inside the 60-day tool threshold at reference date 2026-12-14.

## CHECK

Brief CHECK: `test -f studies/git8-double-landing-wave7-rework-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git8-double-landing-wave7-rework-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git8-double-landing-wave7-rework-1214.md --today 2026-12-14` (expect exit 0, no STALE line).

Scope: this row's committed diff is only `studies/git8-double-landing-wave7-rework-1214.md`; the harness `opencode.json` edit is pre-existing, untouched, and never staged.

## FILES

studies/git8-double-landing-wave7-rework-1214.md (new, this file only)