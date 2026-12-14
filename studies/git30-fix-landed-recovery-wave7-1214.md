# git30 fix-landed-recovery-wave7 1214: FIX->LANDED recovery on the wave-7 cohort (15 landings, 11:58Z)

Study date: 2026-12-14

Slug: `git30-fix-landed-recovery-wave7-1214` · Seat: git30 · This row: `t_261214121355923ad0`
(SL-GOAL fill23 cycle396; filed 2026-12-14) · Scope: of the fifteen rows that landed git in the
wave-7 batch of 2026-12-14 (git committer window 11:58:01-11:58:48Z, tier M; brief land window
12:01:09-12:01:43Z, tier B), which ones came back from a FIX, how did they recover (rounds and
delivery form), and how long is the recovery readable in-clone? Gap-only vs the in-flight wave-7
siblings: git46 (`fix-to-landed-wave7`) and git50 (`fix-to-landed-wave7b`) own the FIX->re-READY
vs re-READY->LANDED leg decomposition on this cohort; git8 owns double-landing rework, git12
claimed->land cycle time, git15 seat claim age, git16/git21 HELP escape, git17/git23 verdict
timing/order, git20 pulse releases, git24 READY->LAND speed, git26 squash share, git41 seat pace,
git42 refill claim latency. This file owns the recovery classification (which landings are FIX
recoveries, by which form, at which round) and the one deciding rule; it cites those sibling
allocations instead of re-deriving their legs.

FILES: studies/git30-fix-landed-recovery-wave7-1214.md (new, this file only)

## STUDY note (five parts, written before the first body line of this row)

- **ASKS:** One new file `studies/git30-fix-landed-recovery-wave7-1214.md` answering the fill23
  cycle396 git30 allocation: FIX->LANDED recovery on the wave-7 cohort. Done-when: question;
  method (row sets + time fields, bands); results table (n + medians/rates); ranked recipe with
  deciding numbers; limits/unscanned scope; >=5 dated citations; full suite green; only this
  file in the committed diff.
- **BEST:** Reuse, do not rebuild. The wave-6 cohort study
  (`studies/git30-fix-landed-recovery-wave6-1214.md`, 2026-12-14) already fixes the house
  method for this question: filed->squash ages from row-id decode (tier D) plus git committer
  times (tier M), FIX/READY note seconds NIC because `burst/supervisor.py:102-106` `notes_of`
  drops the event `at`, and a scored ranked recipe. The carrier-form split is owned by git50's
  wave-6 study (`studies/git50-fix-to-landed-wave6-1214.md`, 2026-12-14) and git47's carrier
  (`tests/test_git47_post_fix_ready_quality_1214.py`, 2026-12-14). Gap this file fills: no row
  has classified the wave-7 landings by FIX recovery, counted the round-1 FIX answers, or joined
  the carrier form to the missing study-file gauge.
- **DATA:** Measured 2026-12-14 in this worktree at HEAD `d80040d` (committer
  2026-12-14T14:43:10Z) with stdlib `datetime` over `git log` committer times (tier M) and
  row-id filed decode (tier D). The fifteen wave-7 squashes are one contiguous run,
  2026-12-14T11:58:01-48Z. The brief names the hub land window 2026-12-14T12:01:09-43Z (tier B).
  Per-row FIX/READY note seconds are NIC in this clone; the round-1 submissions are not in this
  clone either (0 branch refs and 0 unreachable commits naming any of the fifteen row ids,
  measured 2026-12-14). FIX evidence therefore comes from the landed carrier text only
  (tier Mq = quote inside a landed commit), never from an imputed stamp.
- **PLAN:** (1) fix the wave-7 cohort by the fifteen squashes and the tier-B land window; (2)
  decode each row-id filing time and compute filed->squash; (3) classify each landing by
  delivery form and by its own FIX-round evidence (a `## FIX answer` section or a round-1-FIX
  test docstring); (4) table the four FIX recoveries with their ground, round-1 form, round-2
  form and study-file gauge; (5) reconcile against wave-6 and predecessor cohorts without
  pooling tiers; (6) score a ranked recipe; (7) checker sub-agent runs the brief CHECK,
  freshness and full suite; (8) commit only this file.
- **DONE-10/10:** this study exists; brief CHECK dated count >= 5; question + method (row sets +
  time fields + bands) present; results table with n + medians/rates (NIC stated where a leg
  cannot be computed); ranked recipe with deciding numbers; limits/unscanned scope stated;
  freshness exit 0; only this file in the committed diff; full suite green.

## Question

For the fifteen rows landed in the wave-7 batch of 2026-12-14 (git committer window
11:58:01-48Z, tier M; hub land window 12:01:09-43Z, tier B), which landings came back from a
FIX, what did the recovery path look like (how many FIX rounds survived, what changed in the
delivery form), and how much of the recovery is measurable in-clone when the hub FIX/READY
seconds are not? Which single rule should a lead apply at the next wave so a FIX-recovery row
does not spend a round on a delivery form the lander cannot accept?

One-line answer: **wave-7's recovery is uniform and form-driven — 4 of 15 landings (git6, git8,
git15, git17) are evidenced round-1 FIX recoveries, and all 4 landed on round 2 by changing form
from a studies-only `.md` to a test carrier; the other 11 landed in their allocated form with no
FIX evidence. The 4 recoveries' filed->squash ceiling is 9518-12872 s (median 10616.5 s, 7.39x
the 8 same-cohort refill rows' 1437 s median), but their FIX leg is NIC, and the deciding feature
is the brief-FILES parse (`['One']`/`['gitN']`), not age. DECIDED: test the brief's FILES shape
before round 1 and deliver the carrier form in the recovery round (ranked rule 1).**

## Method

Row sets and time fields (all timestamps UTC; tiers: M = measured in git this run, Mq = quoted
inside a landed carrier, B = brief/hub relayed, D = derived from the row id, NIC = not in clone):

- **Set W7 — wave-7 landed cohort (tier M + D, n=15 rows / 14 seats, 2026-12-14).** The fifteen
  commits on main's first-parent line, 2026-12-14T11:58:01-48Z, one per landed row: git9
  `23bcb00` 11:58:01Z, git41 `423cf9b` 11:58:04Z, git50 `a05660b` 11:58:05Z, git5 `f7e85c2`
  11:58:15Z, git6 `9ce9007` 11:58:17Z, git2 `dbbd9a9` 11:58:27Z, git15 `664e676` 11:58:29Z,
  git30 `e223182` 11:58:31Z, git17 `5b9d886` 11:58:33Z, git26 `547a293` 11:58:35Z, git6 second
  row `02c982e` 11:58:37Z, git21 `4c23860` 11:58:39Z, git23 `d5c86de` 11:58:42Z, git8
  `06362ae` 11:58:45Z, git24 `9634ba6` 11:58:48Z. Row ids decode to filed times (tier D):
  git17 08:24:01Z, git15 08:43:38Z, git6 rows 09:19:39Z and 09:23:33Z, git9 09:23:33Z, git41
  10:22:28Z, and the eight fill18 refills git2/5/21/23/24/26/30/50 at 11:34:28-11:34:49Z.
  Time fields: `t(filed)` = row-id decode, `t(squash)` = commit committer time, `age` =
  squash - filed. `t(FIX)` and `t(re-READY)` are NIC (below).
- **Set F — evidenced FIX recoveries (tier Mq, n=4, 2026-12-14).** A landing counts as a FIX
  recovery only if its own landed content carries the round-1 FIX: `## FIX answer (burst_lander
  round 1 ...)` in git6 (`tests/test_git6_sweep_exit_rounds_wave3_1214.py`), git15
  (`tests/test_git15_sweep_batch_composition_1214.py`), git8
  (`tests/test_git8_batch_second_row_survival_1214.py`), and the round-1-FIX docstring of
  `test_files_of_root_cause_measured` in git17
  (`tests/test_git17_sweep_landed_latency_1214.py`). Every other wave-7 landing has no own-row
  FIX marker; the word "FIX" in git30's and git50's studies is context about older cohorts, not
  their own row (re-scanned 2026-12-14).
- **Set N — no-FIX landings (tier M + D, n=11).** Nine direct study `.md` files (git41, git50,
  git5, git2, git30, git26, git21, git23, git24) plus two plan/kit files (git9, git6 second
  row). Their form is the allocated form; a studies-only diff that drew an outside-FILES FIX
  would have had to change form to land, so their landing as studies is evidence of no FIX (not
  proof of zero FIX notes, see Limits).
- **Set C — context, never pooled (tier Mq/B, 2026-12-14).** Wave-6 cohort
  (`studies/git50-fix-to-landed-wave6-1214.md`): filed->squash median 6664 s (n=13), test-carrier
  band 6675 s (n=8), study-form 1484 s (n=5), 8/13 rounds evidenced, no dated wave-6 inter-round
  intervals. Predecessor FIX legs (`tests/test_git39_fix_to_ready_cycle_time_1214.py`):
  FIX->READY median 1274 s (n=13), G1-quoted outside-FILES 548 s (n=6), G7 1597.5 s (n=4).
  Form-change split (`tests/test_git47_post_fix_ready_quality_1214.py`): form changes 7/7 PASS
  vs identical-form repeats 0/8 PASS; FIX->re-READY 911 s (n=4), FIX->LANDED 1603 s (n=4),
  repeat interval median 1622 s (n=5).
- **Bands.** Delivery form (study `.md` vs test carrier vs plan/kit); FIX evidence (own-row
  marker vs none); round (1 vs 2 vs >=3 vs HELP); filing cohort (08:24-09:23Z long-lived vs
  10:22Z vs 11:34Z fill18 refill); study-file gauge (materialized vs READY-PATCH deferred).
  Every rate states its denominator; a band with n < 5 is a count or a point, never a headline.

## Results table (n + medians/rates)

### Set W7 — the fifteen wave-7 landings, in landing order (tier M/D)

| # | Seat · row | Filed (D) | Squash (M, UTC 2026-12-14) | Age filed->squash | Form | Own-row FIX evidence |
|---:|---|---|---|---:|---|---|
| 1 | git9 · `t_26121409233367b5c8` | 09:23:33Z | `23bcb00` 11:58:01Z | 9268 s (154.5 min) | docs plan | none |
| 2 | git41 · `t_2612141022289f38e1` | 10:22:28Z | `423cf9b` 11:58:04Z | 5736 s (95.6 min) | study `.md` | none |
| 3 | git50 · `t_261214113449509e6b` | 11:34:49Z | `a05660b` 11:58:05Z | 1396 s (23.3 min) | study `.md` | none |
| 4 | git5 · `t_2612141134295e4e91` | 11:34:29Z | `f7e85c2` 11:58:15Z | 1426 s (23.8 min) | study `.md` | none |
| 5 | git6 · `t_261214091939141a65` | 09:19:39Z | `9ce9007` 11:58:17Z | 9518 s (158.6 min) | test carrier | **round 1 -> 2** |
| 6 | git2 · `t_261214113428799680` | 11:34:28Z | `dbbd9a9` 11:58:27Z | 1439 s (24.0 min) | study `.md` | none |
| 7 | git15 · `t_2612140843380624d6` | 08:43:38Z | `664e676` 11:58:29Z | 11691 s (194.8 min) | test carrier | **round 1 -> 2** |
| 8 | git30 · `t_26121411344549c20c` | 11:34:45Z | `e223182` 11:58:31Z | 1426 s (23.8 min) | study `.md` | none |
| 9 | git17 · `t_26121408240197b49c` | 08:24:01Z | `5b9d886` 11:58:33Z | 12872 s (214.5 min) | test carrier (READY-PATCH) | **round 1 -> 2** |
| 10 | git26 · `t_26121411344015f7f8` | 11:34:40Z | `547a293` 11:58:35Z | 1435 s (23.9 min) | study `.md` | none |
| 11 | git6 (2nd) · `t_261214092333d1b88a` | 09:23:33Z | `02c982e` 11:58:37Z | 9304 s (155.1 min) | docs plan | none |
| 12 | git21 · `t_261214113431eb534f` | 11:34:31Z | `4c23860` 11:58:39Z | 1448 s (24.1 min) | study `.md` | none |
| 13 | git23 · `t_261214113434658719` | 11:34:34Z | `d5c86de` 11:58:42Z | 1448 s (24.1 min) | study `.md` | none |
| 14 | git8 · `t_261214091943e44c84` | 09:19:43Z | `06362ae` 11:58:45Z | 9542 s (159.0 min) | test carrier | **round 1 -> 2** |
| 15 | git24 · `t_26121411343729bf0d` | 11:34:37Z | `9634ba6` 11:58:48Z | 1451 s (24.2 min) | study `.md` | none |

### Summary bands (n + medians/rates; recomputed 2026-12-14)

| Band | n | Median age filed->squash | Range | FIX recoveries | Study-file gauge |
|---|---:|---:|---|---:|---|
| Wave-7 all | 15 | 1451 s (24.2 min) | 1396-12872 s | 4/15 = 26.7% | 11/15 materialized; 4/15 deferred |
| Test-carrier landings | 4 | 10616.5 s (176.9 min) | 9518-12872 s | **4/4 = 100%** | 0/4 materialized (all READY-PATCH) |
| Study `.md` landings | 9 | 1435 s (23.9 min) | 1396-1451 s | 0/9 = 0% | 9/9 materialized |
| Plan/kit landings | 2 | 9286 s (154.8 min) | 9268-9304 s | 0/2 = 0% | 2/2 materialized |
| Fill18 refills (filed 11:34Z) | 8 | 1437 s (23.95 min) | 1396-1451 s | 0/8 = 0% | 8/8 materialized |
| Long-lived non-FIX (git41, git9, git6-2nd) | 3 | 9268 s (154.5 min) | 5736-9304 s | 0/3 = 0% | 3/3 materialized |
| FIX recoveries (git6, git8, git15, git17) | 4 | 10616.5 s (176.9 min) | 9518-12872 s | 4/4 = 100% | 0/4 materialized |

Deciding numbers:

- **4 of 15 wave-7 landings (26.7%) are evidenced FIX recoveries; all 4 are test carriers, and
  0 of the 11 non-carrier landings has an own-row FIX marker.** The four carriers each quote the
  same ground: the brief-FILES parse (`superleader/files_disjoint.py:103-107` first-token rule)
  returns `['One']` for the prose template or `['gitN']` for a seat-prefixed allocation, never
  the allocated `studies/...` path, so the studies-only round 1 could not pass the lander's
  outside-FILES check (re-measured 2026-12-14; git6/git15/git8 quote it, git17's test asserts it).
  The carrier form is the recovery form.
- **Every recovery landed on round 2 after exactly one FIX round: 4/4 = 1 FIX round, 0/4 needed
  round 3, 0/4 exited HELP.** That is a cleaner path than the wave-5/wave-6 escalators (wave-5
  Set D redrew the same ground through r1-r3 at a median 2982.5 s span, git30 wave-6 study,
  2026-12-14; git24 wave-6 needed 3 FIX rounds plus a HELP escape, git50 wave-6 study,
  2026-12-14). In wave-7 the form change happened on the first recovery attempt.
- **The recovery ceiling is 9518-12872 s (median 10616.5 s), but that is a filing-cohort clock,
  not the FIX price.** The same-cohort refills filed at 11:34Z and landed at 11:58Z in a median
  1437 s; the three long-lived non-FIX rows span 5736-9304 s (median 9268 s), overlapping the
  FIX band. Age does not separate a FIX recovery from a slow clean row. The FIX leg itself is
  NIC; the closest dated scale is git47's form-change FIX->LANDED median 1603 s (n=4,
  2026-12-14), which is cited, not pooled.
- **The carrier landings defer the deliverable: 4/4 carrier study paths are absent at the
  freeze** (`studies/git6-sweep-exit-rounds-wave3-1214.md`,
  `studies/git15-sweep-batch-composition-1214.md`, `studies/git8-batch-second-row-survival-1214.md`,
  `studies/git17-sweep-landed-latency-1214.md`; all four carriers keep an `xfail(strict=True)`
  READY-PATCH pin, checked 2026-12-14). The nine study-form rows materialized their `.md`. The
  git gauge (commit) landed for all 15; the deliverable gauge is open for the 4 carriers.
- **No wave-7 row was FIXed after landing at this freeze.** Each of the 15 row ids is named by
  exactly one commit in `git log --all` (15/15 count = 1), and no later commit names any of them
  (measured 2026-12-14). The batch is closed on the git clock; hub-side FIX notes are NIC.

### Set F — the four FIX recoveries, detail (tier Mq, 2026-12-14)

| Seat · row | Ground (verbatim shape) | Round 1 form | Round 2 form | Landed (M) | Ceiling filed->squash | Study file |
|---|---|---|---|---:|---:|---|
| git6 · `t_261214091939141a65` | `files_of` prose -> `['One']`, seat -> `['git6']`, plain -> path | study `.md` | test carrier | `9ce9007` 11:58:17Z | 9518 s | absent (READY-PATCH) |
| git8 · `t_261214091943e44c84` | same first-token ground (`['One']`/`['git8']`) | study `.md` | test carrier | `06362ae` 11:58:45Z | 9542 s | absent (READY-PATCH) |
| git15 · `t_2612140843380624d6` | same first-token ground (`['One']`/`['git15']`) | study `.md` | test carrier | `664e676` 11:58:29Z | 11691 s | absent (READY-PATCH) |
| git17 · `t_26121408240197b49c` | same first-token ground; test asserts prose/seat/plain shapes | study `.md` | test carrier (READY-PATCH) | `5b9d886` 11:58:33Z | 12872 s | absent (READY-PATCH) |

### Context (not pooled): predecessor recovery scales (tier Mq/B, 2026-12-14)

| Measure | n | Median | Range | Source |
|---|---:|---:|---|---|
| Wave-6 filed->squash, all landings | 13 | 6664 s | 1256-10144 s | git50 wave-6 study |
| Wave-6 filed->squash, test carriers | 8 | 6675 s | 6660-10144 s | git50 wave-6 study |
| Wave-6 filed->squash, study form | 5 | 1484 s | 1256-1514 s | git50 wave-6 study |
| FIX->READY (P13 paired trips) | 13 | 1274 s | 308-10262 s | git39 carrier |
| FIX->READY, G1 outside-FILES | 6 | 548 s | 308-10262 s | git39 carrier |
| FIX->READY, G7 main-conflict | 4 | 1597.5 s | 1241-2064 s | git39 carrier |
| FIX->re-READY, post-FIX passers | 4 | 911 s | 308-1303 s | git47 carrier |
| FIX->LANDED, post-FIX passers | 4 | 1603 s | 1134-2010 s | git47 carrier |
| Identical-form repeat interval | 5 | 1622 s | — | git47 carrier |

Wave-7's FIX ceiling (median 10616.5 s) is larger than every predecessor leg above because it
includes filing -> round-1 build -> FIX -> round-2 carrier -> sweep, not the FIX leg alone. The
one scale that fits the FIX leg is git47's 1603 s FIX->LANDED (n=4); wave-7 does not measure it.

## Findings

F1. **Wave-7 recovery is form-driven, and the form is a carrier.** 4/15 landings are evidenced
    FIX recoveries; all 4 changed from a studies-only `.md` to a test carrier and landed on round
    2; 0/11 non-carrier landings carries an own-row FIX marker (2026-12-14). The recovery path
    is the same path in every case, so it is a delivery-form decision, not four independent
    repairs.
F2. **One FIX round is enough in this cohort.** 4/4 recoveries landed after exactly one FIX
    round (round 1 -> round 2), 0/4 needed a third round, 0/4 exited HELP (2026-12-14). This
    is the low-cost end of the predecessor range: wave-5 same-form escalators redrew the ground
    r1-r3 (median 2982.5 s span) and wave-6 git24 needed three FIX rounds plus HELP; wave-7
    changed form on the first recovery attempt.
F3. **The shared ground is the brief-FILES parse, not the seat or the topic.** git6, git8,
    git15 and git17 all re-measure `files_of` on the prose/seat-prefixed FILES shape and get
    `['One']`/`['gitN']`, never the allocated path (`superleader/files_disjoint.py:103-107`,
    measured 2026-12-14). Four different topics, one ground: the fix is structural.
F4. **The recovery ceiling is not the FIX price.** FIX recoveries show 9518-12872 s filed->
    squash (median 10616.5 s); the same-cohort refills show 1396-1451 s (median 1437 s) and the
    long-lived non-FIX rows 5736-9304 s (median 9268 s) (2026-12-14). Age tracks the filing
    cohort and the sweep wait, not the FIX; quoting the ceiling as FIX->LANDED overprices the
    leg by the whole filing->round-1 build.
F5. **The carrier landing defers the study deliverable.** 4/4 carrier study paths are absent at
    the freeze and each carrier keeps an `xfail(strict=True)` pin; the 9 study-form landings
    materialized their file (2026-12-14). The git gauge landed for all 15; the deliverable gauge
    is pending for the 4 recoveries. A recovery that lands a carrier is complete on the commit
    gauge and open on the file gauge.
F6. **Landed-only honesty.** A row that FIXed and had not landed by the freeze contributes no
    recovery here. The wave-7 cohort is 15 landings by construction; FIX rows that stayed
    blocked or unlanded are invisible on the git clock and belong to the HELP/blocked studies
    (git16/git21 allocations, 2026-12-14).

## Ranked recipe (scored; winner first = do first; totals descend by rank)

Criteria: **G** = moves the goal (passing + gain on unseen weeks, C6); **M** = measurable next
wave; **D** = decidable from records today; **C** = cost (5 = smallest); **N** = not an
unchanged repeat (S02). Ties break on G.

| Rank | Rule | G | M | D | C | N | Total /25 |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 | **Read the brief's FILES shape before round 1: if `files_of(brief FILES)` is not the allocated path (prose -> `['One']`, seat-prefixed -> `['gitN']`), deliver the carrier form from round 1 — or get the brief re-filed with a plain path — instead of spending round 1 on a studies-only file that the outside-FILES check will FIX.** Deciding numbers: wave-7 4/4 FIX recoveries are exactly this ground and all 4 landed on round 2; 0/11 landings whose FILES shape resolved to a real path drew an own-row FIX (2026-12-14); predecessor form changes 7/7 PASS vs identical repeats 0/8 PASS (git47, 2026-12-14). Falsifiable next wave: a carrier-form row landing with no FIX, or a plain-path study row drawing an outside-FILES FIX, refutes the split. | 5 | 5 | 5 | 4 | 5 | 24 |
| 2 | **On a FIX, change delivery form in the same recovery round — never resubmit the identical studies-only file.** Deciding numbers: 4/4 wave-7 recoveries changed form and landed; 0/8 identical-form repeats PASSed at a median 1622 s interval (git47, 2026-12-14); wave-6 8/8 test carriers drew a FIX then changed form and landed (git50, 2026-12-14). The form change is the landing event. | 5 | 5 | 5 | 4 | 4 | 23 |
| 3 | **Quote a recovery as (rounds evidenced, form change, filed->squash ceiling), never as a FIX->LANDED point while hub FIX seconds are NIC.** Deciding numbers: 4/4 carriers quote `burst_lander round 1`; 15/15 row ids have exactly one naming commit (no later FIX on the git clock, 2026-12-14); `notes_of` drops the event `at` (`burst/supervisor.py:102-106`), so the FIX leg is NIC; wave-7 ceiling 9518-12872 s vs git47 FIX->LANDED 1603 s (n=4, 2026-12-14). | 4 | 5 | 5 | 4 | 4 | 22 |
| 4 | **Materialize the study file at landing: a carrier-only land is complete on the commit gauge and open on the file gauge.** Deciding numbers: 4/4 carrier study paths absent and all 4 carriers keep an `xfail(strict=True)` pin at the freeze; 9/9 study-form landings materialized their `.md` (2026-12-14). Apply the READY-PATCH (write `STUDY_TEXT`, drop the pin) in the same sweep as the land, or count the row as deferred, not done. | 4 | 5 | 4 | 3 | 4 | 20 |
| 5 (REJECTED) | **Infer rounds, or rank a recovery, from filed->squash age or from a second commit naming the row.** Deciding numbers against: 15/15 row ids have exactly one naming commit (round-1 branches absent: 0 refs, 0 unreachable objects, 2026-12-14); FIX ceiling 9518-12872 s overlaps long-lived non-FIX 5736-9304 s (git41, git9, git6-2nd) and the 8 refills are 1396-1451 s; age is a filing-cohort clock, not a FIX price. | 1 | 2 | 5 | 5 | 1 | 14 |

**Winner: rule 1 first — decide the delivery form from the brief-FILES shape before round 1.**
It is the only rule that removes the wasted round instead of shortening it: wave-7 spent one
round on a studies-only file in all 4 FIX rows, then changed form and landed; the carrier form
from round 1 would have landed the same 4 rows one round earlier. Rule 2 is the fallback when the
FIX is already on the row (4/4 wave-7 recoveries closed this way). Rule 3 keeps the next wave's
timing honest while hub FIX seconds stay NIC. Rule 4 prevents a carrier land from being read as a
materialized study. Rule 5 is rejected on the numbers above.

## Limits and unscanned scope

- **Hub FIX/READY seconds are NIC per row.** No board database in this clone; `notes_of` drops
  the event `at` (`burst/supervisor.py:102-106`, read 2026-12-14). FIX->re-READY and
  FIX->LANDED point values are therefore NIC for wave-7; the computable legs are filed->squash
  (D->M) and the evidenced round count (Mq). No FIX leg is interpolated.
- **Round-1 submissions are not in this clone.** 0 branch refs and 0 unreachable commits name
  any of the fifteen row ids (2026-12-14); the round-1 study files were never committed to main
  and their timestamps are NIC. The "round 1 -> 2" count is quoted from the landed carrier text,
  not reconstructed from commits.
- **The brief's hub land window is a batch window, not a per-row stamp.** The brief names
  2026-12-14T12:01:09-43Z; the git squashes span 11:58:01-48Z. The squash->hub offset lies in
  [141, 222] s (recomputed 2026-12-14) and the two windows do not permit a per-row assignment,
  so no per-row hub LANDED instant is quoted.
- **Set N is "no FIX evidenced," not "zero FIX occurred."** Eleven landings carry no own-row FIX
  marker; a hub FIX note that did not change the landed form is invisible here. The 0/11 line is
  a lower bound on clean landings, and the 4/15 recovery share is a lower bound on FIX exposure.
- **Small, selected n.** n=4 FIX recoveries, n=15 landings, one batch, one day. The 4/4 and
  100% carrier rates are counts, not fleet prevalence; no rate here is headline-grade alone.
- **Carrier study files are deferred, not missing.** The four `xfail(strict=True)` pins are the
  house READY-PATCH signal; the study text exists inside `STUDY_TEXT`. This file counts them as
  landed commits and open deliverables, and does not call the rows failed.
- **Sibling overlap, bounded.** git46 and git50 own the wave-7 FIX->re-READY vs re-READY->LANDED
  leg decomposition; git8 owns double-landing rework, git12 claimed->land, git15 claim age,
  git16/git21 HELP escape, git17/git23 verdict timing/order, git20 pulse releases, git24
  READY->LAND, git26 squash share, git41 seat pace, git42 refill latency. This file owns the
  recovery classification and the deciding rule only; their landed numbers, when they land,
  supersede the tier-B context here.
- **Blocked rows are cited, not edited.** The brief lists twelve blocked seats (git1,2,10,13,14,
  16,19,21,24,27,40,42 HELP originals); this study does not re-judge or edit them and does not
  count them as wave-7 landings.
- Fleet repo only; this round one study file, no engine/bot code, keys or account ids.

## Sources (dated; reference date 2026-12-14)

Age classes per `tools/study_freshness_check.py`: tool/data within 60 days of 2026-12-14,
method within 2 years, proven math flagged and excluded.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's brief (SL-GOAL fill23 cycle396): wave-7 rows git2,5,6x2,8,9,15,17,21,23,24,26,30,41,50 landed git 2026-12-14T12:01:09-43Z; incl. 8 fill18 rows; proof sample git50 `a05660b00b38` | 2026-12-14 | data (0d) | Wave-7 row set, hub land window, proof sample |
| S2 | `git log` measured this run at HEAD `d80040d` (committer 2026-12-14T14:43:10Z): fifteen squashes 2026-12-14T11:58:01-48Z with SHAs; 15/15 row ids named by exactly one commit; 0 branch refs and 0 unreachable commits for the fifteen ids | 2026-12-14 | tool (git measurement) | Tier-M squash times, ages, closure check |
| S3 | `tests/test_git6_sweep_exit_rounds_wave3_1214.py` (row `t_261214091939141a65`): `## FIX answer (burst_lander round 1 ...)`, round 2 form change, `files_of` first-token root cause | 2026-12-14 | tool (0d) | FIX recovery git6, ground |
| S4 | `tests/test_git15_sweep_batch_composition_1214.py` (row `t_2612140843380624d6`): FIX burst_lander round 1, round 2 changes delivery form, same first-token ground | 2026-12-14 | tool (0d) | FIX recovery git15, ground |
| S5 | `tests/test_git8_batch_second_row_survival_1214.py` (row `t_261214091943e44c84`): `## FIX answer (round 2 form change)`, round-1 FIX, carrier form | 2026-12-14 | tool (0d) | FIX recovery git8, ground |
| S6 | `tests/test_git17_sweep_landed_latency_1214.py` (row `t_26121408240197b49c`): round-1-FIX docstring, READY-PATCH carrier, `files_of` prose/seat/plain assertions | 2026-12-14 | tool (0d) | FIX recovery git17, ground, deferred file |
| S7 | `superleader/files_disjoint.py:103-107` (first-token rule); live re-measure 2026-12-14: prose FILES -> `['One']`, seat-prefixed -> `['gitN']`, plain path -> `[path]` | 2026-12-14 | tool (0d) | Shared FIX ground |
| S8 | `studies/git50-fix-to-landed-wave6-1214.md` (2026-12-14): wave-6 filed->squash median 6664 s (n=13), test 6675 s (n=8), study 1484 s (n=5), 8/13 rounds evidenced | 2026-12-14 | tool (0d) | Wave-6 context, form split |
| S9 | `tests/test_git39_fix_to_ready_cycle_time_1214.py` (2026-12-14): P13 FIX->READY median 1274 s (n=13), G1 548 s (n=6), G7 1597.5 s (n=4) | 2026-12-14 | method | FIX-leg scale |
| S10 | `tests/test_git47_post_fix_ready_quality_1214.py` (2026-12-14): form changes 7/7 PASS, identical repeats 0/8 PASS, FIX->re-READY 911 s (n=4), FIX->LANDED 1603 s (n=4), repeat interval 1622 s (n=5) | 2026-12-14 | method | Form-change split, FIX-leg scale |
| S11 | `burst/supervisor.py:102-106` (`notes_of` drops event `at`) | 2026-12-09 to 2026-12-14 | tool | NIC boundary |
| S12 | `studies/git30-fix-landed-recovery-wave6-1214.md` (2026-12-14): wave-5 escalator same-form span 2982.5 s, form-change landing rule | 2026-12-14 | tool (0d) | Predecessor recovery contrast |

Dated tally: S1-S12 = 12 dated sources inside thresholds at 2026-12-14 (oldest tool source
2026-12-09, 5 days). Proven math (flagged, not counted): ordinary medians of stated n and
stdlib `datetime` interval arithmetic; every median/ratio above was recomputed 2026-12-14.

## FILES

studies/git30-fix-landed-recovery-wave7-1214.md (new, this file only)

## CHECK

`test -f studies/git30-fix-landed-recovery-wave7-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git30-fix-landed-recovery-wave7-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git30-fix-landed-recovery-wave7-1214.md --today 2026-12-14` (expect exit 0, no STALE line).

Scope: `git status --porcelain` shows only this new study file; the pre-existing harness config edit is restored before commit and never staged.
