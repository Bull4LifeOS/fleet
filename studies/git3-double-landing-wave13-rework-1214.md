# SL-GOAL study: git3 double-landing wave13 rework paths and recovery cycle times (2026-12-14)

Slug: `git3-double-landing-wave13-rework-1214` · Seat: git3 · This row: `t_26121413403343b279` (SL-GOAL fill4 cycle405; allocation git3 double-landing-wave13-rework) · Study date: 2026-12-14

FILES: studies/git3-double-landing-wave13-rework-1214.md (new; this file only)

Scope note: `opencode.json` carries a pre-existing unstaged harness edit in this worktree (present before this row's first edit). It is not row work, is left untouched, and is not committed by this row (in-tree precedent `studies/overnight-wave-accounting-1210.md:12-15`; the same note as the sibling cycle-405 studies git4/git7/git32).

## STUDY note (FIRST-GO, 5 parts, written before the first body line)

- **ASKS:** one new file answering, with dated hub/git evidence and a ranked rule: git3 landed twice inside 15 minutes straddling wave 13 — row `t_261214091935d7df1d` landed `30de340` 13:13:33Z after a burst_lander round-1 FIX (form change, study -> test carrier), then row `t_2612141222533cda90` landed `a9f85f1` 13:28:30Z first-try in the four-seat 8 s wave-13 batch — what rework path each leg took (FIX rounds, form changes), what the recovery cycle times are (filed gap, land gap, post-double filing lag censor), and how they compare with the measured predecessor doubles W1 2026-12-12 (git1), W3 2026-12-14 (git1), W7 2026-12-14 (git6). Deliverable: this file only — question, method (row sets + time fields, bands), results table (n + medians/rates), ranked recipe with deciding numbers, limits/unscanned scope, >=5 dated citations.
- **BEST:** reuse-after-audit. The double-landing rework form is owned by `studies/git1-double-landing-wave3-rework-1214.md` (2026-12-14; W1/W3 legs and recovery forms) and `studies/git8-double-landing-wave7-rework-1214.md` (2026-12-14; W7 pair, pooled filing/land-lag bands). The wave-13 cohort and git3's 14.95-min return are owned by `studies/git4-seat-wave13-pace-1214.md` (2026-12-14); git3's wave-13 landing's no-FIX evidence and form are owned by `studies/git32-fix-landed-recovery-wave13-1214.md` (2026-12-14). Gap owned here: nobody has tabled git3's two landings as one double with per-row FIX rounds, nor priced its post-double leg against the n=3 recovery band. Cited, not duplicated: W1 2026-12-12 (`studies/git1-double-landing-1212.md`).
- **DATA:** measured 2026-12-14 in this worktree at freeze HEAD `f1e3b3c` (committer 16:58:34Z), stdlib `datetime` over `git log --all` committer clocks (tier M), row-id first-12-digits filing decodes (tier D), FIX/round text read from landed diffs (tier Mq), hub window and probe from the row brief (tier B). git3's two landings: `30de340` 13:13:33Z (row filed 09:19:35Z) and `a9f85f1` 13:28:30Z (row filed 12:22:53Z), both in `git log --all`; zero git3 commits between 13:28:30Z and the freeze (right-censored recovery). Per-row hub READY/FIX/claimed/LANDED seconds are NIC (`burst/supervisor.py:102-106`, `notes_of` drops event `at`, re-read 2026-12-14). n = 1 double (2 rows); the recovery band pools n = 3 doubles from the cited studies; every rate is a point, not a headline.
- **PLAN:** (1) fix the pair from git (tier M/D) and the FIX evidence from the landed diffs (tier Mq); (2) table filed gap, land gap + intervening count, per-row ages and FIX rounds; (3) table the post-double leg as a right-censored censor at the freeze; (4) compare against the W1/W3/W7 bands with the cited medians; (5) ranked recipe with deciding numbers; (6) state limits/unscanned scope (incl. the probe doubles list not naming git3); (7) checker runs the brief CHECK, the freshness tool and the full suite; (8) commit only this file by explicit path.
- **DONE-10/10:** file exists non-empty; question/method/results/ranked-recipe/limits present with named row ids and timestamps; results table carries n + medians/rates; >=5 dated citations in the Sources section (10 below, all 2026-12-12 to 2026-12-14); freshness tool exit 0; brief CHECK (file exists, dated-line count >= 5, `python3 -m pytest -q`) green; committed diff is only this studies file (`opencode.json` left unstaged).

Note on form: `tools/test_study_door.py` (the kit preamble's FIRST-GO door) does not exist in this clone (`tools/` holds only `study_freshness_check.py`, measured 2026-12-14). The house substitute used by the sibling 1214 studies is this embedded STUDY note plus the brief CHECK and the freshness tool; no door pass is claimed.

## Question

git3's wave-13 landing (`t_2612141222533cda90`, `a9f85f1` 13:28:30Z) followed its previous landing (`t_261214091935d7df1d`, `30de340` 13:13:33Z) by 897 s (14.95 min) — two landings straddling the wave-13 batch. What rework path did each leg take (FIX rounds, form changes), what are the recovery cycle times (filed gap 10998 s, land gap 897 s, post-double filing lag right-censored at 12634 s / 210.6 min), and how do they compare with the predecessor doubles W1 2026-12-12, W3 2026-12-14 and W7 2026-12-14? Which single reporting rule keeps a double landing's recovery from being misread as "the seat stalled"?

## Method

Row sets and time fields (all UTC; tier M = measured in-clone git, tier B = brief/hub relayed, tier D = row-id decode, tier Mq = quoted inside a landed diff, tier NIC = not in clone):

- **Set P — git3's double pair (n=2 rows, both seat git3, 2026-12-14):** row A `t_261214091935d7df1d` (filed 09:19:35Z D, landed `30de340` 13:13:33Z M) and row B `t_2612141222533cda90` (filed 12:22:53Z D, landed `a9f85f1` 13:28:30Z M). Row B is git3's wave-13 landing; row A is git3's immediately preceding landing. `git log --all` at freeze contains no other git3 commit between them, and none after row B's land before the freeze (the sibling seat-wave-13 pace study names `30de340` 13:13:33Z as git3's previous landing and flags the 14.95-min return as a double landing).
- **Set W13 — wave-13 batch (n=4 seats, one 8 s batch):** `145de2b` git7 13:28:26Z, `a9f85f1` git3 13:28:30Z, `e40cbf6` git32 13:28:32Z, `13eb48a` git4 13:28:34Z; hub LANDED window 13:30:39-46Z (git3/4/7) and 13:30:44Z (git32, tier B; per-seat assignment inside the window is not given).
- **Set R — post-double recovery (n=0 commits observed):** every git3 commit after `a9f85f1` up to freeze `f1e3b3c` (16:58:34Z): none. The post-double filing lag and next-land leg are right-censored at the freeze (censor 12634 s = 210.6 min).
- **Time fields:** t(filed) = row-id first-12-digits decode (D); t(landed) = committer time (M); age = landed - filed; FIX rounds = evidenced rounds read from the landed carrier text (Mq lower bound); filed gap = t(filed B) - t(filed A); land gap = t(landed B) - t(landed A); intervening = commits between the two lands; post-double filing-lag censor = freeze - t(landed B).
- **Bands:** FIX rounds evidenced {0, 1}; age band fresh <= 60 min / carried > 60 min; land-gap band within-batch <= 60 s / cross-wave > 10 min; recovery band from the cited doubles (n=3): filing lag 546-592 s (median 558 s), land lag 1773-2700 s (median 1789 s).

## Results

### The double pair (tier M/D/Mq; n=2 rows)

| # | Row id | Filed (D) | Landed commit (M, UTC 2026-12-14) | Age filed->landed | FIX rounds (Mq) | Form of the land |
|---|---|---|---|---|---|---|
| A | `t_261214091935d7df1d` | 09:19:35Z | `30de340` 13:13:33Z | 14038 s (234.0 min) | 1 (round-1 send-back, round-1 FIX answer) | study -> test carrier `tests/test_git3_batch_landing_order_wave3_1214.py` (+470) |
| B | `t_2612141222533cda90` | 12:22:53Z | `a9f85f1` 13:28:30Z | 3937 s (65.6 min) | 0 evidenced (0 `burst_lander` strings) | plan-queue doc `docs/next_rows/A-c12-free-is-a-price-not-a-label.md` (+34), first-try |

- Filed gap A->B: 10998 s (183.3 min). Land gap: 897 s (14.95 min), 1 intervening commit (`145de2b` git7 13:28:26Z, 4 s before B). Collapse ratio 897/10998 = 8.2%.
- Age median (n=2): 8987.5 s (149.8 min), range 3937-14038 s (3.6x). Row A is carried (> 60 min); row B is fresh (<= 60 min).
- Row A's FIX round: `FIX: changed files outside the brief's FILES: studies/git3-batch-landing-order-wave3-1214.md [burst_lander round 1]`, answered with `## FIX answer (burst_lander round 1, answered first)` — one evidenced FIX round, form change study -> test carrier, landed as a stand-alone commit (the next commit after it, any seat, is git7's 13:28:26Z, 753 s later).
- Row B's FIX round: none evidenced; "0 rounds" is a lower bound, not a clean rate (hub FIX notes are NIC). Row B is position 2 of 4 in the wave-13 8 s batch; its hub LANDED sits in the brief's 13:30:39-46Z window, a per-row window bracket [129, 136] s vs its git land (D from M+B, never pooled).

### Recovery leg after the double (tier M/D/B; right-censored)

| Leg | Instant | Lag from B's land (13:28:30Z) |
|---|---|---|
| Probe zero-open git3 (B) | 13:30:39Z (tier B) | 129 s (2.2 min) |
| Freeze (right-censor) | 16:58:34Z (`f1e3b3c`, HEAD) | 12634 s (210.6 min) |
| Next git3 land | not observed | censored >= 12634 s |

No git3 commit exists between `a9f85f1` and the freeze: the refill/filing lag and the next-land leg are right-censored at 210.6 min. git3 was zero-open at the probe (brief, tier B), so the next landing awaits the next refill, not queued work. The censor sits far above the cited recovery band (filing lag median 558 s, land lag median 1789 s, n=3) — consistent with a zeroed seat, not a stall.

### Comparison with the measured predecessor doubles (n=3 pooled band; cited, not re-measured)

| Double | Filed gap | Land gap | Intervening | Collapse | FIX rounds (A/B) | Post-double leg |
|---|---|---|---|---|---|---|
| W1 git1 2026-12-12 | 275 s | 26 s | 10 | 9.5% | 0/0 | filing lag 592 s; land lag 2700 s |
| W3 git1 2026-12-14 | 19 s | 51 s | inverted order | - | 0/0 | filing lag 546 s; land lag 1773 s |
| W7 git6 2026-12-14 | 234 s | 20 s | 5 | 8.5% | 1/0 | filing lag 558 s; land lag 1789 s |
| **git3 2026-12-14 (this row)** | **10998 s** | **897 s** | **1** | **8.2%** | **1/0** | **censored >= 12634 s** |

git3's double is a cross-wave double (two waves, 14.95 min apart), not a within-batch double like W1/W3/W7; its filed->landed spread collapses 10998 s -> 897 s (8.2%), inside the W1/W7 collapse band (9.5%/8.5%). Row A drew one evidenced FIX round (like W7's first row); row B was first-try. The post-double leg is censored at 210.6 min, above the band — no re-engagement is measurable at this freeze.

## Findings

1. **The double is cross-wave, not within-batch.** Row A landed at 13:13:33Z outside any batch (next commit 753 s later) and row B landed at 13:28:30Z as position 2 of 4 in wave 13's 8 s batch; 897 s separate them with 1 intervening commit. A within-batch double lands its two rows inside one pass; git3's two landings straddle wave 13, so the recovery lens applies to the post-double leg, not to a second in-pass land.
2. **The queue-age spread collapses on landing, as in W1/W7.** 10998 s filed gap -> 897 s land gap (8.2%), inside the W1 9.5% and W7 8.5% collapse band. Quoting filed->landed (14038 s / 3937 s) as "recovery time" would blame the lander for up to 234.0 min of queue age; the landing clock shows the pair drained in 14.95 min.
3. **Row A paid one FIX round; row B paid none evidenced.** Row A was sent back (round-1 FIX, outside the brief's FILES), answered as round 1, and landed as a test carrier — form change, landed. Row B landed first-try in its allocated plan-doc form (0 `burst_lander` strings; lower bound only). The rework path is form change on the FIXed row, first-try on the clean row: a "clean double" requires 0/0 evidenced rounds.
4. **The post-double leg is censored, not slow.** No git3 commit between 13:28:30Z and the 16:58:34Z freeze; the probe found git3 zero-open at 13:30:39Z (+129 s). The censor (210.6 min) exceeds the cited band (filing lag 546-592 s, land lag 1773-2700 s, n=3) — a zeroed seat awaiting its next refill, not a stalled seat. Calling it a stall would be wrong by at least 10945 s (censor minus the band's max land lag).
5. **Row A landed stand-alone; row B landed inside the batch.** Row A's commit is isolated (no neighboring commits for 753 s either side); row B lands 4 s after git7 and 2 s before git32. Batch membership, not filing age, decides which sweep a row joins: row A filed 09:19:35Z landed 13:13:33Z, row B filed 12:22:53Z landed 13:28:30Z, and both neighbors of B filed later than A yet landed in the same 8 s batch.

## Ranked recipe (first = do first; deciding numbers)

| Rank | Rule | Deciding numbers |
|---|---|---|
| 1 (WINNER) | **Report every double landing as five fields: filed gap (D), land gap + intervening count (M), per-row filed->landed ages (M), per-row FIX rounds evidenced (Mq lower bound), and the post-double leg as filing-lag censor or next-land (M/D). Never collapse the pair to one count, never quote filed->landed as recovery, and never read a censored post-double leg as a stall.** | git3: filed gap 10998 s, land gap 897 s + 1 intervening, ages 14038/3937 s, FIX 1/0 evidenced, censor >= 12634 s; probe +129 s says the seat was free. Collapsing to filed->landed reads up to 234.0 min of queue age as lander speed (Finding 2). |
| 2 | **Count FIX rounds per row before calling a double clean.** Row A: 1 evidenced round (send-back + round-1 FIX answer, test carrier). Row B: 0 evidenced. A double is clean only at 0/0 evidenced rounds; "0 evidenced" is a lower bound, not a clean rate. | FIX 1/0 evidenced; W7's 1/0 shape (its first row FIX-recovered, second first-try) matches; W1/W3 were 0/0. |
| 3 | **Price re-engagement from the cited n=3 band; treat a censored post-double leg as a censor.** Band: filing lag 546-592 s (median 558 s), land lag 1773-2700 s (median 1789 s). git3's post-double leg (censor 12634 s) lies above the band — consistent with zero-open, not with a stall; a stall call would miss by >= 10945 s vs the band's max land lag. | Censor 12634 s vs band max 2700 s; probe +129 s (zero-open). |
| 4 | **Name the rework path as form change, not as a template.** Row A changed form (study -> test carrier) and landed; row B kept its allocated plan-doc form and landed first-try. W1 recovered into a self-audit study, W3 into a rule refinement, W7 into its own rule thread — the form tracks the brief's open work. | Forms: A study->carrier (+470), B plan doc (+34) first-try; predecessor forms cited (git1 wave-3-rework 2026-12-14, git1 double-landing 2026-12-12, git8 wave-7-rework 2026-12-14). |
| 5 (REJECTED) | **Escalate or re-route git3 because it double-landed, or treat the short land gap as a stall.** | Land gap 897 s with 1 intervening commit (the pass kept moving); probe zero-open +129 s; post-double censor is a censor, not evidence of stuck work. All four readings cut against escalation. |

Winner: rule 1. It costs one five-field line per double landing and removes both misreadings measured here (queue age as recovery; censored leg as stall), while rules 2-4 keep the FIX count, the recovery band and the rework form honest. Rule 5 is the disqualified reading.

Measurable check for the winner (DONE WHEN for its follow-up row): at the next double-landing wave the retro prints per double — filed gap (D), land gap + intervening (M), per-row cycles, per-row FIX rounds with carrier lines, post-double filing-lag censor — each tier-labelled; a recomputation from git plus the brief at that HEAD must reproduce every leg exactly (here: 10998 s filed gap, 897 s land gap + 1 intervening, FIX 1/0 evidenced, censor >= 12634 s at freeze 16:58:34Z, 2026-12-14).

## Limits / unscanned scope

- **n = 1 double, 2 rows, one seat, one day.** The 8.2% collapse, the 1/0 FIX split and the medians are points, not fleet rates; no rate here is headline-grade.
- **The probe doubles list does not name git3** (it lists git1,2,5,9,10,13,14,16,19,21,24,27,40,42). git3's double is inferred from git-clock adjacency (13:13:33Z + 13:28:30Z); whether the probe would classify git3 as a double is unscanned. The pair is treated as git3's double landing on the wave-13 orbit, and this mismatch is stated rather than resolved.
- **Wave-12 numbering is not data-backed here.** git11's claimed-to-land-cycle-time-wave12 study returned NO DATA (no commits in its expected 13:15:50-13:16:37Z window); git3's 13:13:33Z landing is "the preceding landing" in this study, not a measured wave-12 member (limit L2 in `studies/git4-seat-wave13-pace-1214.md` documents the same wave-numbering disagreement).
- **Hub FIX/READY/claimed/LANDED per-row seconds are NIC** (`burst/supervisor.py:102-106`, `notes_of` drops event `at`, re-read 2026-12-14); FIX rounds are in-clone lower bounds read from landed diffs, and row B's hub LANDED instant is a window bracket [129, 136] s, never pooled with the git clock.
- **Claim instants are NIC**, so filed->commit is an upper bound on claim->commit; no claim->land point is reported.
- **Post-double recovery is right-censored at freeze `f1e3b3c` (16:58:34Z)**; a git3 landing after the freeze, or under another seat label, is not counted.
- **Fleet repo only; one study file; no engine/bot code, keys or account ids.**

## Sources (dated; reference date 2026-12-14)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's brief (SL-GOAL fill4 cycle405, allocation git3 double-landing-wave13-rework): wave-13 seats git3/4/7/32 emptied; hub land window 2026-12-14T13:30:39-46Z (git3,4,7) and 13:30:44Z (git32); probe claimed18/todo31/blocked13; doubles git1,2,5,9,10,13,14,16,19,21,24,27,40,42; zero-open git3,4,7,32; scoped landed >=1745 with 3 borderline landings at 13:30Z | 2026-12-14 | tool (row brief) | Wave-13 cohort, hub window, probe, doubles list, scope |
| S2 | `git log --all` measured this run at freeze HEAD `f1e3b3c` (committer 2026-12-14T16:58:34Z): git3 landings `30de340` 13:13:33Z (row filed 09:19:35Z) and `a9f85f1` 13:28:30Z (row filed 12:22:53Z); zero git3 commits between them and after `a9f85f1` before the freeze; wave-13 batch `145de2b`/`a9f85f1`/`e40cbf6`/`13eb48a` 13:28:26-34Z | 2026-12-14 | tool (git measurement) | Set P instants, filed decodes, censor, batch membership |
| S3 | `studies/git4-seat-wave13-pace-1214.md` (commit `74b0814`, 2026-12-14): wave-13 cohort table, 8 s batch, git3's previous landing 13:13:33Z and its 14.95-min return flagged as a double landing, probe window 13:30:39-46Z | 2026-12-14 | tool (git measurement) | Wave-13 context; double-landing identification |
| S4 | `studies/git32-fix-landed-recovery-wave13-1214.md` (commit `2b3f437`, 2026-12-14): row B as a no-FIX evidenced landing (0 `burst_lander` strings), plan-queue form, filed 12:22:53Z; wave-13 FIX pair is git4/git32, not git3 | 2026-12-14 | tool (git measurement) | Row B FIX count and form; wave-13 contrast |
| S5 | Commit `30de340` landed text (tier Mq): `FIX: changed files outside the brief's FILES: studies/git3-batch-landing-order-wave3-1214.md [burst_lander round 1]` and `## FIX answer (burst_lander round 1, answered first)`; +470-line test carrier | 2026-12-14 | tool (landed diff) | Row A FIX round 1 and form change |
| S6 | `studies/git8-double-landing-wave7-rework-1214.md` (commit `d0e3856`, 2026-12-14): W7 pair filed gap 234 s / land gap 20 s / 5 intervening, collapse 8.5%; pooled recovery band filing lag 546-592 s (median 558 s), land lag 1773-2700 s (median 1789 s, n=3); W1 printed land lag 2520 s corrected to 2700 s | 2026-12-14 | tool (git measurement) | Predecessor doubles and recovery band |
| S7 | `studies/git1-double-landing-wave3-rework-1214.md` (2026-12-14): W1 probe 581 s / refill 2119 s; W3 probe 299 s / refill 1474 s; recovery forms self-audit study (W1) and rule refinement (W3) | 2026-12-14 | tool (git measurement) | W1/W3 legs and recovery forms |
| S8 | `studies/git1-double-landing-1212.md` (2026-12-12): W1 pair 26 s git gap, 10 intervening | 2026-12-12 | method | W1 mechanics reused, not duplicated |
| S9 | `studies/git11-claimed-to-land-cycle-time-wave12-1214.md` (2026-12-14): wave-12 study returned NO DATA — no commits in the expected 13:15:50-13:16:37Z window | 2026-12-14 | tool | Why row A is not re-numbered as wave-12 data |
| S10 | `burst/supervisor.py:102-106` (`notes_of` drops event `at`), re-read 2026-12-14 | 2026-12-14 | tool | NIC boundary for claim/FIX/READY/LANDED instants |

Dated tally: S1-S10 = 10 dated sources, 2026-12-12 to 2026-12-14, inside the 60-day tool threshold at reference date 2026-12-14. Age medians/collapses are ordinary arithmetic on stated n (proven math, named, not counted).

## CHECK

Brief CHECK: `test -f studies/git3-double-landing-wave13-rework-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git3-double-landing-wave13-rework-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git3-double-landing-wave13-rework-1214.md --today 2026-12-14` (expect exit 0, no STALE line).

Scope: this row's committed diff is only `studies/git3-double-landing-wave13-rework-1214.md`, staged by explicit path; the pre-existing harness `opencode.json` edit is untouched and never staged.

## FILES

studies/git3-double-landing-wave13-rework-1214.md (new, this file only)
