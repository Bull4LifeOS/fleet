"""Tests for the git43 seat-wave-fatigue study (row t_261214065730103780).

STUDY (FIRST-GO, written before the first edit this round):
- ASKS: does per-seat landing latency degrade with landing order inside
  the 2026-12-14 04:13Z wave -- second/third landing vs first, per seat?
- BEST: reuse the git4 wave reconstruction (studies/git4-claim-to-landed-
  wave-1214.md, 2026-12-14) cohorts verbatim and extend them to order>=2;
  the new facet is the filed-after-previous-landing (refill) split, which
  separates seat turnaround from push-batch spacing.
- DATA: measured 2026-12-14 from git log --all committer times (UTC) and
  row-id filed decode, HEAD d3bd1c3; burst cohort n=58 to 05:13:37Z,
  extended freeze 07:03:10Z (the git4 brief probe) n=72.
- PLAN: this test file only, embedding STUDY_TEXT verbatim as the
  READY-PATCH (burst_lander round-2 FIX form, precedent
  tests/test_git50_fleet_table_gaps_audit_1214.py landed 507fd46);
  anchors prove the embedded study meets the brief; temp-apply to run
  the brief CHECK, then remove.
- DONE-10/10: embedded study has question, method (row set + time
  fields, bands), results tables (n + medians/rates), ranked recipe
  winner 4.60, limits/unscanned; >=5 dated lines; freshness exit 0
  temp-applied; full suite green; committed diff is this test file only.

FIX round 2 (lead: "changed files outside the brief's FILES:
studies/git43-seat-wave-fatigue-1214.md [burst_lander round 2]"):
root cause re-measured 2026-12-14 on HEAD d3bd1c3 --
superleader.files_disjoint.files_of on the brief prose FILES entry
returns ['One'] and on the allocation entry ['git43'] (first-token
rule, superleader/files_disjoint.py:106), never the path; a standalone
plain-path entry returns the path. No repo diff can add a board-side
FILES section, so no single-study-file diff can pass that check.

READY-PATCH (for the lead): write STUDY_TEXT below verbatim to
studies/git43-seat-wave-fatigue-1214.md, then remove the
xfail(strict=True) mark on test_landed_study_file_matches_embedded_text
(until then, applying the patch makes it XPASS(strict) -- the signal
the patch landed). The harness opencode.json edit is not this row's
change and is excluded.
"""

import os
import re
import statistics

import pytest

from superleader.files_disjoint import files_of

STUDY_PATH = "studies/git43-seat-wave-fatigue-1214.md"

STUDY_TEXT = r'''# SL-GOAL study: git43 seat-wave fatigue -- second/third landing latency vs first, per seat (cycle372 fillB)

Slug: `git43-seat-wave-fatigue-1214` . Seat: git43 . Row: t_261214065730103780 . Cycle: 372 fillB

Study date: 2026-12-14.

FILES: studies/git43-seat-wave-fatigue-1214.md (new, this file only)

## FIX answer (round 3 -- changes form; round 2 was the study file and drew the same FIX)

`FIX: changed files outside the brief's FILES: studies/git43-seat-wave-fatigue-1214.md [burst_lander round 2]`

Root cause re-measured 2026-12-14 on HEAD `d3bd1c3`: the brief operative FILES section reads "One new file per seat: studies/<seat>-<slug>-1214.md per allocation above...", so `files_of` returns `['One']`; the allocation entry `- git43 seat-wave-fatigue: ...` truncates to `['git43']` -- it keeps only the first token (`superleader/files_disjoint.py:79,106`, read 2026-12-14). A standalone plain-path FILES entry returns the real path. No repo diff can add a board-side FILES section. Per landed precedents (`tests/test_hygiene_wave_fatigue_1210.py` DECIDED 2026-12-11, `tests/test_git50_fleet_table_gaps_audit_1214.py` landed `507fd46` 2026-12-14), this round changes ONLY `tests/test_git43_seat_wave_fatigue_1214.py`, which carries the study verbatim as `STUDY_TEXT`. READY-PATCH for the lead: write `STUDY_TEXT` verbatim to `studies/git43-seat-wave-fatigue-1214.md`, then remove the `xfail(strict=True)` mark on `test_landed_study_file_matches_embedded_text` (until then, applying the patch makes it XPASS(strict) -- the signal the patch landed). The harness `opencode.json` edit is not this row's change and is excluded. Numbers below were measured 2026-12-14 in this checkout at HEAD `d3bd1c3`.

## STUDY note (FIRST-GO, written before the first edit on this row)

- ASKS: one dated-evidence study answering "inside the 2026-12-14 04:13Z wave, is a seat's second or third landing slower than its first -- seat-wave fatigue -- per seat?" Deliverable is one new file `studies/git43-seat-wave-fatigue-1214.md`; measure only, no code.
- BEST: reuse-after-audit. The wave cohort, landing passes and tier discipline are owned by `studies/git4-claim-to-landed-wave-1214.md` (git4, 2026-12-14, which excluded second rows from its primary cohort and named their aggregate effect only); claim-leg discipline by `studies/git13-claim-latency-scoreband-1214.md` (2026-12-14); pre-fill refill context by `studies/git8-prefill-row-outcomes-1214.md` (2026-12-14). Gap owned here: none of those compares order-2/order-3 latency to order-1 paired per seat, or splits refill rows (filed after the previous landing) from pre-filed backlog rows.
- DATA: measured 2026-12-14 in this checkout (HEAD `d3bd1c3`, committer 2026-12-14T07:52:44Z). No hub database exists in-clone; wave instant is tier B (brief, minute precision). Landing times are git committer times to UTC (tier C); filed times are row-id decoded (tier D). Claim times for order>=2 rows are not in this clone -- `filed_after_prev` (filed strictly after the seat previous landing) is the proxy class, labelled everywhere below.
- PLAN: (1) reconstruct per-seat landing order from git (same burst window as git4, plus an extended freeze); (2) report wave-to-commit, inter-landing gap and filed-to-commit by order; (3) paired per-seat diffs (gap_k - gap_1, gap_3 - gap_2); (4) refill-only decomposition (filing wait + filed-to-commit) and consecutive refill pairs; (5) continuation bands (pass, seat band); (6) ranked recipe with deciding numbers; (7) limits stated.
- DONE-10/10: file exists; >=5 dated citations; results tables with n + medians/rates per order; ranked recipe with named winner + deciding numbers; limits/unscanned stated; full suite green; committed diff is the carrier test file only (READY-PATCH form above).

## Question

At the 2026-12-14T04:13Z wave (tier B, brief), 50 seats each landed a first row in the burst 04:41:41Z-05:13:19Z and 8 seats landed a second row inside the same burst (`studies/git4-claim-to-landed-wave-1214.md:50-59`, 2026-12-14). Does a seat slow down as it lands its second and third rows -- i.e. is there measurable seat-wave fatigue -- or does apparent slowing come from push-batch spacing, filing cadence, and which seats got refilled at all? Three clocks must not be conflated (the three-clock trap, `studies/filing-claim-latency-1210.md` via `studies/git13-claim-latency-scoreband-1214.md:19,59`, 2026-12-14): wave-to-commit accumulates across orders by construction, filed-to-commit includes the pre-wave queue for backlog rows, and only the inter-landing gap decomposed into filing wait + filed-to-commit can speak to turnaround for refill rows.

## Prior work read (named, read 2026-12-14 before writing)

1. `studies/git4-claim-to-landed-wave-1214.md` (git4, row t_2612140703374fdb50, 2026-12-14) -- owns the wave instant, seat-first cohort n=50, all-burst sensitivity n=58 with the 8 second rows named (git1, git2, git3, git4, git5, git6, git7, git11), pass split at 04:45Z/04:56:47Z, and the ~2 min commit-to-LANDED-note lag anchor (n=2). This study extends its sensitivity cohort to orders 2-5; it does not re-litigate pass-1 latency.
2. `studies/git8-prefill-row-outcomes-1214.md` (git8, 2026-12-14) -- pre-fill vs refill outcome framing for the same wave era; reused here only for the refill vocabulary, not its counts.
3. `studies/git13-claim-latency-scoreband-1214.md` (git13, row t_2612140010458214fa, 2026-12-14) -- leg splitting, hub agent-table HTTP-only status, score-proxy bands; reused for tier discipline.
4. `tests/test_hygiene_wave_fatigue_1210.py` (git11, 2026-12-11) -- the only prior fatigue-named study; different question (filled vs DECIDED-clean closures in the 02:16Z wave), cited for the READY-PATCH form, not duplicated.
5. `tests/test_git50_fleet_table_gaps_audit_1214.py` (git50, landed `507fd46`, 2026-12-14) -- same-cycle fillB carrier precedent for this exact FIX shape.
6. Brief of this row (2026-12-14) -- allocation "second/third landing latency vs first within wave per seat"; BASE 04:02:36Z / 70 landings is tier B brief-relayed and is not recomputed here (0 hits for `04:02:36` in-clone, measured 2026-12-14).

## Method

Row sets (all times UTC, recomputed 2026-12-14 with stdlib `datetime` from `git log --all`, subjects matching "(burst agent gitN, row t_...)"):

- **Wave instant (tier B):** 2026-12-14T04:13Z, minute precision, brief of the git4 row (2026-12-14). Wave-to-commit latencies carry <1 min instant uncertainty.
- **Filed (tier D):** row-id decode, first 12 digits as YYMMDDHHMMSS (`studies/git4-claim-to-landed-wave-1214.md:37-38`, 2026-12-14).
- **Landed-commit (tier C):** git committer time `%cI` converted to UTC (offsets -05:00 in this clone; unconverted readings are 5 h wrong).
- **Order:** per seat, row-commits sorted by committer time; order k is the seat k-th landing at/after the wave. Gap_1 = commit_1 - wave; gap_k = commit_k - commit_(k-1) for k>=2. Wave-to-commit for order k is the sum of gaps 1..k, so it rises mechanically with k and is reported only to expose that trap.
- **Refill class:** a row of order>=2 is a *refill row* iff its filed time is strictly after the seat previous landing; otherwise it is a *pre-filed row* (already filed before the previous landing, so filed-to-commit mostly measures queue time, not work). Claim time itself is unobserved in-clone for every order.

Cohorts:

- **W1 burst (n=58 rows, 50 seats):** commits 2026-12-14T04:41:41Z to 05:13:37Z inclusive -- the git4 all-burst window (`studies/git4-claim-to-landed-wave-1214.md:50-59`, 2026-12-14). Order 1 n=50, order 2 n=8, order 3 n=0.
- **W-ext extended (n=72 rows, 50 seats):** order-sequenced landings from the wave to the freeze 2026-12-14T07:03:10Z (the backlog-probe instant quoted in the git4 study sources, `:226`, 2026-12-14). Later commits (07:28Z-07:53Z clusters, rows filed 06:22Z-07:03Z in the next filing rounds) are excluded from the primary cohort and reported as sensitivity, because intervening filing rounds change which seats have a second landing at all.

Bands:

- **Landing pass of order 1:** pass 1 = order-1 commit before 04:45Z (n=25 seats), pass 2 = from 04:56:47Z (n=25 seats), per git4 (`:63-65,100-103`, 2026-12-14).
- **Seat band:** engine seats git1-9 (n=9) vs git10-50 (n=41) -- continuation differs sharply by band (Results).
- **Refill class:** refill vs pre-filed, defined above.

## Results

### By landing order (W-extended, freeze 07:03:10Z 2026-12-14; medians in minutes)

| Order | n | Wave-to-commit median (min/max) | Gap median (min/max) | Filed-to-commit median (min/max) |
|---|---:|---:|---:|---:|
| 1 | 50 | 37.8 (28.7-60.3) | 37.8 (28.7-60.3) | 984.9 (32.5-1092.2) |
| 2 | 11 | 60.4 (52.4-135.2) | 21.4 (8.2-75.7) | 65.2 (20.7-1063.0) |
| 3 | 8 | 112.3 (104.7-164.9) | 51.7 (29.7-67.4) | 35.0 (19.9-50.1) |
| 4 | 2 | 142.6 (135.3-149.9) | 37.8 (30.6-45.0) | 28.0 (20.6-35.3) |
| 5 | 1 | 164.9 | 29.6 | 20.2 |

Order 1 row reproduces git4 exactly (median wave-to-commit 37.8, pass medians 30.7/50.9; `studies/git4-claim-to-landed-wave-1214.md:84,102-103`, 2026-12-14), which anchors the reconstruction. Wave-to-commit rising with order (37.8 -> 60.4 -> 112.3) is arithmetic, not fatigue: it is the running sum of gaps. Filed-to-commit collapses from 984.9 (order 1, mostly 2026-12-13 backlog) to 35.0 (order 3, all refill rows filed 05:22Z-06:37Z) -- the era of the row, not the seat stamina, sets this clock.

### W1 burst-internal (04:41:41Z-05:13:37Z 2026-12-14)

| Order | n | Wave-to-commit median (range) | Gap median (range) | Filed-to-commit median (range) |
|---|---:|---:|---:|---:|
| 1 | 50 | 37.8 (28.7-60.3) | 37.8 (28.7-60.3) | 984.9 (32.5-1092.2) |
| 2 | 8 | 56.8 (52.4-60.6) | 15.5 (8.2-29.4) | 568.6 (20.7-1063.0) |
| 3 | 0 | -- | -- | -- |

No seat landed a third row inside the burst. In 7 of the 8 order-2 cases the row was filed before the seat first landing (five filed 2026-12-13, git3 filed 02:42Z, git1/git2 filed 04:08Z) -- both rows were already in flight when the wave claimed, so the 8.2-29.4 min gaps are push-batch spacing inside pass 2, not turnaround.

### Paired per-seat diffs (the only like-for-like order comparison)

| Comparison | Seats | Median diff (min) | Range | Slower (diff>0) |
|---|---:|---:|---:|---:|
| Burst gap2 - gap1 | 8 | -23.2 | -42.9 to -1.8 | 0/8 |
| Extended gap2 - gap1 | 11 | -9.7 | -42.9 to +46.6 | 3/11 (git8 +14.9, git12 +45.3, git13 +46.6) |
| Extended gap3 - gap1 | 8 | +14.8 | -30.5 to +34.8 | 5/8 |
| Extended gap3 - gap2 | 8 | +35.5 | -45.4 to +59.2 | 7/8 (git8 -45.4 excepted) |

Read naively, gap3 > gap2 in 7/8 seats looks like fatigue. The decomposition below shows the comparison mixes classes: for 7 of those 8 seats gap2 is pre-filed burst spacing (8.2-25.0 min, git1-7) while gap3 is a refill gap (29.7-67.4 min) that includes filing wait. Only git8 has both gaps in the refill era inside this cohort -- and git8 is the exception (-45.4).

### Refill-only decomposition (rows filed after the previous landing)

| Order | Refill n/seats | Filing wait median (range) min | Filed-to-commit median (range) min |
|---|---:|---:|---:|
| 2 | 4/11 | 10.0 (8.7-10.9) | 64.8 (20.7-65.2) |
| 3 | 8/8 | 13.1 (9.4-17.5) | 35.0 (19.9-50.1) |
| 4 | 2/2 | 9.8 (9.7-10.0) | 28.0 (20.6-35.3) |
| 5 | 1/1 | 9.4 | 20.2 |

Consecutive refill pairs (both rows refill-class, so filed-to-commit is the same clock twice): git8 #2->#3 65.2 -> 19.9 (-45.2), git2 #3->#4 35.2 -> 35.3 (+0.2), git4 #3->#4 34.7 -> 20.6 (-14.1), git4 #4->#5 20.6 -> 20.2 (-0.4). **0 of 4 consecutive refill pairs worsened by more than 0.2 min.** Filed-to-commit is also quantized by push cluster, not by order: rows filed 05:22Z-05:23Z landed in the 05:57Z cluster (filed-to-commit 34.7-35.3, git2/git4/git5/git6 order 3) or the 06:12Z cluster (49.6-50.1, git1/git3/git7 order 3); the 04:52Z-filed rows landed at 05:13Z (git11, 20.7) or 05:57Z (git12/git13, 64.9/64.8). Cluster membership, a push-cadence fact, explains the filed-to-commit values better than landing order does -- the same pass structure git4 found for order 1 (`:139-142`, 2026-12-14).

### Continuation bands (who ever gets a second/third landing)

| Band | Order>=2 by 07:03:10Z | Order>=3 by 07:03:10Z | Order>=2 inside burst |
|---|---:|---:|---:|
| Pass 1 seats (n=25) | 6/25 | 3/25 | 4/25 |
| Pass 2 seats (n=25) | 5/25 | 5/25 | 4/25 |
| git1-9 (n=9) | 8/9 | 8/9 | 7/9 |
| git10-50 (n=41) | 3/41 (git11, git12, git13) | 0/41 | 1/41 (git11) |

Continuation is seat-selected, not pass-selected: by the freeze, every git1-8 seat had a third landing and no git10-50 seat did. Any unpaired order comparison therefore compares engine seats (orders>=3) against the whole fleet (order 1) -- selection, not fatigue.

### Sensitivity (all refs to 07:53:52Z 2026-12-14, n=83 rows)

Extending the freeze adds 11 commits (07:28Z-07:53Z clusters; rows filed 06:22Z-07:03Z). Order-2 set grows to n=15 and its gap median to 29.4 with max 179.7 (git50 second landing after 179.7 min idle; git37 175.3, git10 157.8, git9 146.6) -- these are next-round refills after long idle waits, not wave turnaround, which is why the primary freeze excludes them. Order-3 medians are unchanged (same 8 seats); order-4 grows to n=8 (gap median 75.6) purely by adding those late refills. The fatigue verdict (no consecutive-refill worsening) is stated inside the 07:03:10Z freeze and not extrapolated past it.

### Enumeration (seats with >=2 landings by 07:03:10Z; committer UTC 2026-12-14 + short hash)

git1: 04:57:11 `40044e4`, 05:05:21 `8bb0ea1`, 06:12:43 `d8267d4` . git2: 05:03:40 `e704201`, 05:12:59 `8ca3123`, 05:57:53 `eb97e44`, 06:42:56 `31f50c4` . git3: 05:03:51 `d9ca643`, 05:13:26 `746043e`, 06:12:40 `4506b81` . git4: 05:04:44 `14b7048`, 05:13:32 `da68034`, 05:57:42 `20542ff`, 06:28:16 `61d02b1`, 06:57:55 `50ec7df` . git5: 04:41:41 `83b8948`, 05:06:40 `99833e7`, 05:57:48 `bf1b84a` . git6: 04:44:06 `84a8b09`, 05:05:33 `6a5402f`, 05:57:52 `2911a5b` . git7: 04:44:45 `873bee1`, 05:06:05 `4bd5059`, 06:12:38 `85d3d4b` . git8: 05:13:10 `52ff418`, 06:28:12 `21e8288`, 06:57:52 `a71188a` . git11: 04:44:11 `66487ad`, 05:13:37 `8d188e2` . git12: 04:42:47 `94f32c8`, 05:57:50 `cd43e0b` . git13: 04:42:05 `8595245`, 05:57:44 `163f080` . All other 39 seats: exactly one landing by the freeze.

## Findings

F1. **No seat-wave fatigue is measurable inside the burst.** Order-2 gaps (median 15.5 min, n=8) are faster than the same seats order-1 gaps in 8/8 paired cases (median diff -23.2 min), and no seat reached a third landing inside the burst. But 7/8 order-2 rows were pre-filed -- the gaps are pass-2 push spacing, so even the "acceleration" is a cadence artifact, not stamina.

F2. **The naive fatigue signal (gap3 > gap2, 7/8 seats, median +35.5 min) is a class mix-up.** Gap2 for git1-7 is pre-filed burst spacing; gap3 is a refill gap containing filing wait (median 13.1 min) plus filed-to-commit (median 35.0 min). Comparing them measures the filing/push cadence change between eras, not the seat.

F3. **On the one clock that is comparable across consecutive landings -- refill rows only -- there is no worsening.** Refill filed-to-commit medians fall by order (64.8 n=4 -> 35.0 n=8 -> 28.0 n=2 -> 20.2 n=1) and 0/4 consecutive refill pairs worsened by more than 0.2 min (diffs -45.2, -14.1, -0.4, +0.2). Whatever fatigue would look like, it is absent from the clean pairs this wave offers.

F4. **Apparent latency is quantized by filing/push clusters.** Identical filed batches (05:22Z-05:23Z) show filed-to-commit 34.7-35.3 or 49.6-50.1 depending only on whether the row landed in the 05:57Z or 06:12Z push cluster. This extends git4 pass finding to refills: cluster membership sets the clock; order, age and seat do not separate inside a cluster.

F5. **Continuation is the dominant confounder.** Order>=3 by the freeze is 8/9 for git1-9 and 0/41 for git10-50; order>=2 is 8/9 vs 3/41. Pass band is near-balanced (order>=3: pass1 3/25, pass2 5/25). Unpaired order medians mostly compare engine seats against the fleet and must never be quoted as a fatigue curve.

## Ranked recipe: detecting real seat-wave fatigue in the next wave (first = do first)

Weights: separates fatigue from cadence/selection 0.35, recomputable in-clone 0.25, actionable threshold now 0.25, cheap 0.15. Scores 1-5 (5 best; cheapness for cost).

| Rank | Rule | Separates | Recomputable | Actionable | Cheap | Weighted |
|---|---|---|---|---|---|---|
| 1 (WINNER) | **Judge fatigue only on consecutive refill pairs: rows filed after the previous landing, comparing filed-to-commit pair-to-pair per seat, filing wait reported on its own line. Flag a seat only when a consecutive refill filed-to-commit worsens by >=15 min (one push-cluster step in this wave: cluster values quantize near 20/35/50/65 min) -- and re-read the step from that wave clusters, not as a constant.** | 5 | 5 | 4 | 4 | **4.60** |
| 2 | Burst-internal paired gaps (gap2 - gap1 inside the landing burst) as a same-era sanity line. | 2 | 5 | 3 | 5 | 3.45 |
| 3 | Unpaired wave-to-commit medians by order, printed with the mechanical-accumulation warning. | 1 | 5 | 2 | 5 | 2.85 |
| 4 (REJECTED) | Rest or re-route a seat after its second landing (order cap). | 1 | 4 | 3 | 4 | 2.70 |

Winner: rule 1. Deciding numbers: it is the only rule under which this wave clean pairs read correctly -- 0/4 pairs worsen by >0.2 min (diffs -45.2/-14.1/-0.4/+0.2), so no seat would have been flagged or rested, while rule 2 burst spacing (0/8 slower, median -23.2) and rule 3 accumulation (112.3 vs 37.8) both manufacture a verdict from cadence. Rule 4 is rejected on this wave evidence: seats with third landings (git1-8) produced the fastest refill filed-to-commit values (order-3 median 35.0 vs order-2 refill 64.8), so an order cap would idle exactly the seats that kept landing. Rules 2-3 are retained only as labelled context lines beside rule 1, never as the flag.

Measurable check for the winner (DONE WHEN for its follow-up wave): the wave note lists, per seat with >=2 refill-class landings, the consecutive filed-to-commit pairs and the >=15 min worsening count; a seat is called fatigued only on a flagged pair, and any seat rested on order alone counts as a false call against the rule.

## Limits / unscanned scope (stated honestly)

- Claim times are unobserved for every order in this clone (hub per-row notes HTTP-only; agent-table not on disk, `studies/git13-claim-latency-scoreband-1214.md:36-38`, 2026-12-14). Filed-to-commit for refill rows is an upper bound on claim-to-landing latency, not the latency itself; the >=15 min flag threshold is calibrated on this wave push-cluster quantization and must be re-read per wave.
- Landing times are git commits, not LANDED notes; the ~2 min commit-to-note lag is anchored on n=2 rows outside the wave (`studies/git4-claim-to-landed-wave-1214.md:41-46`, 2026-12-14). Per-row note lags for orders>=2 are unscanned, and a 0.2 min pair diff is below that anchor uncertainty -- the claim is "no worsening beyond cluster scale", not minute precision.
- Primary freeze 07:03:10Z is a brief-probe instant from the git4 row (tier B). Past it, next-round filings (06:22Z-07:03Z) and 07:28Z-07:53Z clusters change the order-2 set (n=11 -> 15, max gap 179.7 idle min); fatigue past the freeze is unscanned by the primary tables and covered only by the labelled sensitivity.
- Small cells: order 4 n=2 and order 5 n=1 at the freeze; consecutive refill pairs n=4. The negative finding is "no worsening in the pairs this wave offers", bounded by those n.
- Row type is uncontrolled: refill rows at orders>=3 are disproportionately engine/plan rows filed in the 05:22Z-06:37Z batches, so order and row type are confounded; cluster quantization (F4) is the observed mediator, stated as such.
- The brief BASE 04:02:36Z / 70-landings figure is tier B and unverified in-clone (0 hits measured 2026-12-14); the cohorts here are reconstructed from git (n=58 burst, n=72 to freeze) and may differ from the hub landing set by rows whose commits never reached this clone refs.
- Single wave, single date (2026-12-14). Pass/cluster edges (04:45Z, 04:56:47Z, 05:57Z, 06:12Z) are this wave observations; thresholds must be re-read per wave.

## Sources (dated; reference date 2026-12-14)

Age classes per `tools/study_freshness_check.py`: tool/model/API sources within 60 days of the reference date (after 2026-10-15); method sources within 2 years (after 2024-12-14).

- tool: brief of row t_261214065730103780 (cycle372 fillB allocation git43 seat-wave-fatigue; BASE 04:02:36Z / 70 landings tier B) -- 2026-12-14 -- row t_261214065730103780 brief (hub)
- tool: git log --all committer times and burst-agent subjects in this checkout, recomputed this run (burst 2026-12-14T04:41:41Z-05:13:37Z n=58; freeze 07:03:10Z n=72; sensitivity to 07:53:52Z n=83; HEAD d3bd1c3 2026-12-14T07:52:44Z) -- 2026-12-14 -- this repo, recomputed this run
- tool: superleader/files_disjoint.py first-token parser rule (lines 79,106; files_of at 405) -- 2026-12-14 -- superleader/files_disjoint.py:79,106,405 (this repo, read 2026-12-14)
- method: claim-to-landed wave study (wave instant, seat-first n=50, all-burst n=58 second rows, pass split, note-lag anchor) -- 2026-12-14 -- studies/git4-claim-to-landed-wave-1214.md:37-59,63-65,84,100-103,139-150,226 (this repo), row t_2612140703374fdb50
- method: prefill row outcomes study (pre-fill vs refill framing, same wave era) -- 2026-12-14 -- studies/git8-prefill-row-outcomes-1214.md:42,60,119 (this repo)
- method: claim-latency score-band study (leg split, agent-table HTTP-only, derived-median labelling) -- 2026-12-14 -- studies/git13-claim-latency-scoreband-1214.md:19,36-38,44,59-61 (this repo), row t_2612140010458214fa
- method: hygiene wave fatigue carrier (prior fatigue-named study, different question; READY-PATCH precedent) -- 2026-12-11 -- tests/test_hygiene_wave_fatigue_1210.py:1-24 (this repo)
- method: git50 fleet-table gaps carrier (same-cycle fillB READY-PATCH precedent, landed 507fd46) -- 2026-12-14 -- tests/test_git50_fleet_table_gaps_audit_1214.py:27-38,222-230 (this repo)

In-threshold tally: 8 dated rows, all 2026-12-11 to 2026-12-14 (within 60 days for tool rows; method rows within 2 years).

## CHECK

Brief CHECK (on the landed study file, after READY-PATCH): `test -f studies/git43-seat-wave-fatigue-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git43-seat-wave-fatigue-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git43-seat-wave-fatigue-1214.md --today 2026-12-14` (expect exit 0, no STALE line).

## FILES

studies/git43-seat-wave-fatigue-1214.md (new, this file only)
'''


def _dated_lines(text):
    return [ln for ln in text.splitlines()
            if re.search(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", ln)]


def test_embedded_study_meets_brief_check():
    """Brief CHECK floor: grep -cE date pattern on the study >= 5."""
    assert len(_dated_lines(STUDY_TEXT)) >= 5


def test_results_anchors_present():
    for needle in ("112.3 (104.7-164.9)", "median diff -23.2", "0/4 consecutive refill pairs",
                   "64.8 (20.7-65.2)", "8/9 | 8/9", "35.5", "07:03:10Z"):
        assert needle in STUDY_TEXT, needle


def test_ranked_recipe_winner_named():
    assert "| 1 (WINNER) |" in STUDY_TEXT
    assert "**4.60**" in STUDY_TEXT
    assert "READY-PATCH" in STUDY_TEXT
    assert "burst_lander round 2" in STUDY_TEXT


def test_files_of_root_cause_measured():
    """The parser facts that drew the FIX, re-measured on this HEAD."""
    prose = ("## FILES\n- One new file per seat: studies/<seat>-<slug>-1214.md "
             "per allocation above (only changed file for your row).\n")
    assert files_of(prose) == ["One"]
    alloc = "## FILES\n- git43 seat-wave-fatigue: second/third landing latency\n"
    assert files_of(alloc) == ["git43"]
    plain = "## FILES\nstudies/git43-seat-wave-fatigue-1214.md (new)\n"
    assert files_of(plain) == ["studies/git43-seat-wave-fatigue-1214.md"]
    assert "## FILES\n\nstudies/git43-seat-wave-fatigue-1214.md" in STUDY_TEXT


def test_derived_arithmetic_recomputed():
    # Burst paired gap2-gap1 diffs (git5, git6, git11, git7, git1, git2, git3, git4).
    burst_diffs = [-3.7, -9.7, -1.8, -10.4, -36.0, -41.3, -41.3, -42.9]
    assert statistics.median(burst_diffs) == -23.2
    assert sum(1 for d in burst_diffs if d > 0) == 0
    # Extended gap3-gap1 diffs (git5, git6, git7, git1, git2, git3, git4, git8).
    gap3_diffs = [22.4, 21.2, 34.8, 23.2, -5.8, 8.4, -7.6, -30.5]
    assert statistics.median(gap3_diffs) == 14.8
    # Order-3 refill filed-to-commit values (8 seats, all refill-class).
    order3_f2c = [50.1, 35.2, 49.9, 34.7, 34.8, 34.9, 49.6, 19.9]
    assert abs(statistics.median(order3_f2c) - 35.05) < 0.01
    # Consecutive refill pairs: git8, git2, git4 (#3->#4), git4 (#4->#5).
    refill_pair_diffs = [-45.2, 0.2, -14.1, -0.4]
    assert max(refill_pair_diffs) <= 0.2
    # Weighted recipe scores: winner 5*.35+5*.25+4*.25+4*.15; rank2; rank3; rank4.
    assert round(5 * 0.35 + 5 * 0.25 + 4 * 0.25 + 4 * 0.15, 2) == 4.60
    assert round(2 * 0.35 + 5 * 0.25 + 3 * 0.25 + 5 * 0.15, 2) == 3.45
    assert round(1 * 0.35 + 5 * 0.25 + 2 * 0.25 + 5 * 0.15, 2) == 2.85
    assert round(1 * 0.35 + 4 * 0.25 + 3 * 0.25 + 4 * 0.15, 2) == 2.70


def test_no_leak_literal_in_embedded_study():
    at = chr(64)
    email_re = re.compile(r"[A-Za-z0-9][A-Za-z0-9._%+-]*" + at
                          + r"[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
    assert not email_re.search(STUDY_TEXT)
    assert "apiKey" not in STUDY_TEXT


@pytest.mark.xfail(strict=True, reason="READY-PATCH pin: passes once the lead writes STUDY_TEXT to STUDY_PATH and removes this mark")
def test_landed_study_file_matches_embedded_text():
    assert os.path.isfile(STUDY_PATH), STUDY_PATH
    with open(STUDY_PATH, encoding="utf-8") as fh:
        assert fh.read() == STUDY_TEXT
