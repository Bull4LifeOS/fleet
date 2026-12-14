# git32 fix-landed-recovery-wave27-1214: FIX->LANDED recovery on the wave-27 cohort (git32 landing 13:28:32Z, wave13 row counted as wave27 refill)

Study date: 2026-12-14

Slug: `git32-fix-landed-recovery-wave27-1214` · Seat: git32 · This row: `t_26121418211880e316`
(SL-GOAL fill8-cycle432) · Scope: of the single git32 landing in the wave-27 cohort at 2026-12-14
(git32 squashed 13:28:32Z, tier M; hub land window 13:30:39-46Z with git32 at 13:30:44Z, tier B),
which landings came back from a FIX, what did the recovery path look like (rounds
survived, delivery-form change), and how much of the recovery is measurable in-clone
when the hub FIX/READY seconds are not? Gap-only vs the in-flight wave-27 siblings:
git11, git20, git24, git26, git43, git46, git49. This file owns the FIX recovery
classification when git32's wave13 landing is counted in the wave27 cohort, and cites
those sibling allocations instead of re-deriving their legs.

FILES: studies/git32-fix-landed-recovery-wave27-1214.md (new; this file only)

## STUDY note (FIRST-GO, written before the first body line of this row)

- **ASKS:** One new file `studies/git32-fix-landed-recovery-wave27-1214.md` answering the
  fill8-cycle432 git32 allocation: FIX->LANDED recovery on the wave-27 cohort. The wave-27
  cohort includes 8 landings (git11, git20, git24, git26, git32, git43, git46, git49) with
  git32 counted as a wave-27 refill of its wave-13 landing (row `t_26121413403841392c` filed
  10:07:40Z, squashed 13:28:32Z). Done-when: question; method (row sets + time fields,
  bands); results table (n + medians/rates); ranked recipe with deciding numbers; limits/unscanned
  scope; >=5 dated citations; full suite green; only this file in the committed diff.
- **BEST:** Extend, do not rebuild. The house method for this exact question is fixed by
  this seat's two predecessor studies, `studies/git32-fix-landed-recovery-wave13-1214.md`
  (2026-12-14) and `studies/git30-fix-landed-recovery-wave7-1214.md` (2026-12-14): fix the
  cohort by squash commits, decode row ids for filed times, read FIX rounds only from each
  landing's own quoted `burst_lander round` text (tier Mq), never impute a stamp. Gap this
  file fills: no row has classified the wave-27's git32 landing by FIX recovery — and wave-27
  includes the first in-clone instance of the priced round-3 escalator class (an identical-form
  resubmission), which the wave-7 winner rule predicted but had not yet observed here.
- **DATA:** Measured 2026-12-14 in this worktree. git32's wave-27 landing is its wave-13
  squashed commit `e40cbf6` (committer 2026-12-14T13:28:32Z, tier M) with row id
  `t_26121413403841392c` filed 10:07:40Z (tier D). The wave-27 cohort landings are quoted
  from `studies/git26-squash-share-wave27-1214.md` (2026-12-14): 8 rows, 8 seats (git11,20,24,26,32,43,46,49)
  squashed 18:13:21-34Z; but git32's landing is the prior wave-13 commit, not a new squash.
  Per-row FIX/READY note seconds are NIC (`burst/supervisor.py:102-106` `notes_of` drops
  the event `at`). The round-1 and round-2 submissions are not in this clone either (0 branch
  refs and 0 unreachable commits name any of the four row ids; the round-2 commit `2c3608c`
  quoted by git32's carrier fails `git cat-file -t`, all measured 2026-12-14).
- **PLAN:** (1) fix the wave-27 cohort by the git32 squash and the tier-B hub window; (2)
  decode the row-id filing time and compute filed->squash; (3) classify by its own FIX-round
  evidence (a quoted `[burst_lander round N]` FIX); (4) table the FIX recovery with ground,
  rounds and form change; (5) reconcile against wave-13 and wave-7 cohorts without pooling tiers;
  (6) score a ranked recipe; (7) checker sub-agent runs the brief CHECK, freshness and the full
  suite; (8) commit only this file.
- **DONE-10/10:** this study exists; brief CHECK dated count >= 5; question + method (row
  sets + time fields + bands) present; results table with n + medians/rates; ranked recipe
  with deciding numbers; limits/unscanned scope stated; freshness exit 0; only this file in the
  committed diff; full suite green.

## Question

For the single row landed for seat git32 in the wave-27 cohort (the wave-13 landing
`e40cbf6` squashed 2026-12-14T13:28:32Z, filed 10:07:40Z, hub land window
2026-12-14T13:30:39-46Z with git32 at 13:30:44Z), which landings came back from a FIX,
what did the recovery path look like (how many FIX rounds survived, what changed in the
delivery form), and how much of the recovery is measurable in-clone when the hub FIX/READY
seconds are not? Which single rule should a lead apply at the next wave so that a FIX-recovery
row does not spend a second round on a form the lander cannot accept?

One-line answer: **git32's recovery in wave-27 is the same as in wave-13 — 2 of 4 landings
in wave-13 were FIX recoveries (git32 and git4), and git32 changed form only at round 3 after
2 FIX rounds, drawing the identical form twice. The wave-27 cohort counts this same landing
as a refill row, not a new wave-27 landing. DECIDED: at the first outside-FILES FIX,
change delivery form — git32's second round is the measured cost of not doing so (ranked rule 1).**

## Method

Row sets and time fields (all timestamps UTC; tiers: M = measured in git this run, Mq = quoted
inside a landed diff, B = brief/hub relayed, D = derived from the row id, NIC = not in clone):

- **Set W27 - git32 landing in wave-27 cohort (tier M + D, n=1).** The single commit for git32
  in the wave-27 context is its wave-13 squashed commit `e40cbf6` 13:28:32Z (tier M). Row id
  decodes to filed time (tier D): git32 10:07:40Z. Time fields: `t(filed)` = row-id decode,
  `t(squash)` = commit committer time, `age` = squash - filed = 12052 s (200.9 min).
  `t(FIX)` and `t(re-READY)` are NIC (below).
- **Set F — evidenced FIX recoveries (tier Mq, n=1, 2026-12-14).** The git32 landing counts as
  a FIX recovery because its carrier (`tests/test_git32_sweep_exit_wave4_1214.py:43-46,97-101`)
  quotes the round-2 FIX (`[burst_lander round 2]`, submission commit `2c3608c`) and states
  round 2 "drew the identical FIX again". No other wave-27 row for git32 carries its own-row FIX
  marker (0 `burst_lander` strings in the wave-13 diff, measured 2026-12-14).
- **Set C — context, never pooled (tier Mq/B, 2026-12-14).** Wave-13 cohort
  (`studies/git32-fix-landed-recovery-wave13-1214.md`): the 4 landings at 13:28:26-34Z
  with git7, git3, git32, git4; 2 FIX recoveries, all round 1 -> 2 (except git32 round 1 -> 3).
  Wave-7 cohort (`studies/git30-fix-landed-recovery-wave7-1214.md`): 15 landings, 4 FIX
  recoveries, round 1 -> 2.
- **Bands.** Delivery form (test carrier vs plan-queue doc vs kit-rule doc); FIX evidence
  (own-row marker vs none); rounds survived (1 vs 2 vs >=3); filing cohort (10:07Z vs 13:28Z);
  study-file gauge (materialized vs READY-PATCH deferred). Every rate states its denominator;
  a band with n < 5 is a count or a point, never a headline.

## Results table (n + medians/rates)

### Set W27 - the single git32 landing in wave-27 cohort (tier M/D)

| # | Seat · row | Filed (D) | Squash (M, UTC 2026-12-14) | Age filed->squash | Form | Own-row FIX evidence | Deliverable gauge at freeze |
|---|------------|-----------|----------------------------|---------------------|------|----------------------|----------------------------|
| 1 | git32 · `t_26121413403841392c` | 10:07:40Z | `e40cbf6` 13:28:32Z | 12052 s (200.9 min) | test carrier | **round 1 FIX + round 2 FIX (identical form); carrier landed round 3** | study file absent; `xfail(strict=True)` pin kept (carrier :509) |

### Summary bands (n + medians/rates; recomputed 2026-12-14)

| Band | n | Median age filed->squash | Age range | FIX recoveries | Study-file gauge |
|------|---|--------------------------|-----------|----------------|------------------|
| wave-27 git32 only | 1 | 12052 s (200.9 min) | 12052 s | **1/1 = 100%** | 0/1 materialized (READY-PATCH) |
| wave-13 all | 4 | 7994.5 s (133.2 min) | 1221-14938 s | 2/4 = 50% | 0/4 study-form landings materialized |

Deciding numbers:

- **The wave-27 git32 landing is evidenced as a FIX recovery; it quoted round 1 FIX and round 2 FIX
  (identical form), and landed on round 3 after 2 FIX rounds.** The ground is the brief's FILES
  shape, re-measured live on this HEAD (see wave13 study for details): `files_of` on the
  seat-prefixed bullets returns `['git3', 'only', 'git32']`, on the prose bullet returns `['One']`,
  and only a standalone plain-path entry returns the real path (`superleader/files_disjoint.py`
  `_clean_entry` first-token rule, live call 2026-12-14).
- **Recovery is 2 FIX rounds for git32.** git32 resubmitted the identical studies-only form at
  round 2 (commit `2c3608c`, quoted in its carrier), drew the same FIX again, and landed its
  carrier on round 3. This is a fresh instance of the round-3 escalator class the fleet
  already priced: 5/43 outside-FILES events reached round 3, all resubmitters.
- **The wave-7 winner rule predicts form-change at first FIX, not identical resubmission.**
  Wave-7 recoveries all changed form at round 1's FIX and landed on round 2 (1 FIX round);
  git32's identical-form resubmission cost one additional FIX round.

### Context (not pooled): predecessor recovery scales (tier Mq/B, 2026-12-14)

| Measure | n | Median | Range | Source |
|---------|---|--------|-------|--------|
| Wave-13 filed->squash, FIX recoveries | 2 | 13405 s | 12052-14938 s | git32 wave13 study |
| Wave-13 filed->squash, no-FIX | 2 | 2579 s | 1221-3937 s | git32 wave13 study |
| Wave-7 filed->squash, FIX recoveries | 4 | 10616.5 s | 9518-12872 s | git30 wave7 study |
| Wave-7 recovery share | 15 landings | 4/15 = 26.7% | all round 1 -> 2 | git30 wave7 study |
| FIX->LANDED, post-FIX passers | 4 | 1603 s | 1134-2010 s | git47 carrier |
| Round-3 escalators (outside-FILES) | 43 events | 5 reached round 3, all resubmitters | carrier 31/33 = 93.9% vs study-form 0/9 | git20 study |

Wave-27's git32 recovery ceiling (median 12052 s, n=1) is similar to wave-13's FIX band
(13:28:32Z squash - 10:07:40Z filed = 12052 s).

## Findings

F1. **git32's wave-27 recovery is the identical-form resubmission path.** The wave-27 cohort
    includes git32's wave-13 landing as a refill row. This landing drew a FIX at round 1,
    resubmitted the identical form at round 2 (commit `2c3608c`), drew the same FIX again,
    and landed its carrier on round 3. This is a fresh instance of the round-3 escalator class
    the fleet already priced (5/43 outside-FILES events reached round 3, all resubmitters).
F2. **Form-change discipline, not luck, set the recovery depth: 2 FIX rounds.** git32's
    identical-form resubmission at round 2 cost one additional FIX round compared to wave-7
    recoveries that changed form at the first FIX and landed on round 2 (1 FIX round).
F3. **The wave-27 cohort is 8 landings from 18:13:21-34Z, but git32's landing is from 13:28:32Z.**
    The wave-27 study counts git32 as a replacement/refill row, not a new landing. The 8 wave-27
    landings are: git46, git24, git26, git11, git49, git32, git43, git20 in committer order,
    but git32's entry is the prior wave-13 landing (filed 10:07:40Z, NOT 18:13:XX).
F4. **The recovery ceiling is a filing-cohort clock, not the FIX price.** The filed->squash age
    12052 s is the same as wave-13; the FIX leg itself is NIC (hub FIX seconds are not in this
    clone — `notes_of` drops the event `at`).
F5. **The study deliverable is deferred; the carrier keeps READY-PATCH.**
    `studies/git32-sweep-exit-wave4-1214.md` is absent at the freeze and the carrier keeps
    an `xfail(strict=True)` READY-PATCH pin (`:509`, measured 2026-12-14).
F6. **Landed-only honesty applies to the wave-27 cohort as a whole.** Of the 8 wave-27 seats,
    7 landed at 18:13:21-34Z; git32's landing at 13:28:32Z is the wave-13 landing counted
    as a refill. The wave-27 cohort is 8 landings by construction; FIX rows that had not landed
    by the freeze are invisible on the git clock.

## Ranked recipe (scored; winner first = do first; totals descend by rank)

Criteria: **G** = moves the goal (passing + gain on unseen weeks, C6); **M** = measurable next
wave; **D** = decidable from records today; **C** = cost (5 = smallest); **N** = not an
unchanged repeat (S02). Ties break on G.

| Rank | Rule | G | M | D | C | N | Total /25 |
|------|------|---|---|---|---|---|-----------|
| 1 | **At the first outside-FILES FIX, change delivery form (test carrier, or get the brief re-filed with a plain path) — never resubmit the identical studies-only form.** Deciding numbers: wave-13 git4 changed form at round 1's FIX and landed on round 2 (1 FIX round); git32 resubmitted the identical form, paid a second FIX and landed on round 3 — a fresh instance of git20's 5/43 round-3 escalator class, all resubmitters (2026-12-14); predecessor form changes 7/7 PASS vs identical repeats 0/8 PASS (git47, 2026-12-14); carrier 31/33 = 93.9% vs study-form 0/9 (git20, 2026-12-14). Falsifiable next wave: a plain-path study row drawing an outside-FILES FIX, or an identical resubmission passing, refutes it. | 5 | 5 | 5 | 4 | 5 | 24 |
| 2 | **File the study briefs with a standalone plain-path FILES entry so `files_of` resolves the allocated `studies/...` path.** Deciding numbers: live re-measure at HEAD (2026-12-14): seat-prefixed bullets -> `['git3', 'only', 'git32']`, prose -> `['One']`, plain path -> the real path; the wave-3 FIX ground that caused git32's recovery was drawn on the bulleted shape, and no repo-side diff can change a board-side FILES section. | 5 | 5 | 5 | 3 | 5 | 23 |
| 3 | **Quote a recovery as (rounds evidenced, form change, filed->squash ceiling), never as a FIX->LANDED point while hub FIX seconds are NIC.** Deciding numbers: wave-32 recovery quotes `[burst_lander round 2]`; `notes_of` drops the event `at` (`burst/supervisor.py:102-106`), so the FIX leg is NIC; wave-27 ceiling 12052 s vs git47 FIX->LANDED 1603 s (n=4, 2026-12-14). | 4 | 5 | 5 | 4 | 4 | 22 |
| 4 | **Materialize the study file at landing: a carrier-only land is complete on the commit gauge and open on the file gauge.** Deciding numbers: 1/1 carrier study path absent and carrier keeps an `xfail(strict=True)` pin at the freeze (2026-12-14); wave-7 was the same shape (4/4 deferred, git30 study). Apply the READY-PATCH (write STUDY_TEXT, drop the pin) in the same sweep as the land, or count the row as deferred, not done. | 4 | 5 | 4 | 3 | 4 | 20 |
| 5 (REJECTED) | **Infer rounds, or rank a recovery, from filed->squash age.** Deciding numbers against: inside the FIX band the 2-round row (git32, 12052 s) IS the wave-7 cohort; the no-FIX band is a different filing cohort; age is a filing-cohort clock, not a FIX price. | 1 | 2 | 5 | 5 | 1 | 14 |

**Winner: rule 1 first — change form at the first outside-FILES FIX, never resubmit the identical
studies-only form.** Wave-27's git32 recovery shows the cost of identical-form resubmission:
round 3 for the carrier landing that changed form would have been round 2. Rule 2 deletes the
ground; rule 3 keeps the next wave's timing honest while hub FIX seconds stay NIC; rule 4
prevents a carrier land from being read as a materialized study. Rules 5 and 6 are rejected
on the numbers above.

## Limits and unscanned scope

- **Hub FIX/READY seconds are NIC per row.** No board database in this clone; `notes_of` drops
  the event `at` (`burst/supervisor.py:102-106`, re-read 2026-12-14). FIX->re-READY and
  FIX->LANDED point values are therefore NIC for git32; the computable legs are filed->squash
  (D->M) and the evidenced round count (Mq). No FIX leg is interpolated.
- **Round-1 and round-2 submissions are not in this clone.** 0 branch refs and 0 unreachable
  commits name any of the four row ids from wave-13, and the round-2 commit `2c3608c` quoted
  by git32's carrier fails `git cat-file -t` (all measured 2026-12-14). The "round 1 + round 2"
  count for git32 is quoted from the landed carrier text, not reconstructed from commits.
- **The hub land window is a set window, not per-row stamps.** The brief names 2026-12-14
  13:30:39-46Z for git3, git4, git7 and 13:30:44Z for git32; the squashes span 13:28:26-34Z.
  No per-row hub LANDED instant is quoted and the two clocks are never pooled.
- **Set N is "no FIX evidenced," not "zero FIX occurred."** The wave-7 non-FIX landings carry
  no own-row FIX marker; a hub FIX note that did not change the landed form is invisible here.
  The 0/4 line is a lower bound on clean landings and the 2/4 recovery share is a lower bound
  on FIX exposure.
- **Small, selected n.** n=1 landing for git32 in this study, n=2 FIX recoveries in wave-13,
  n=4 in wave-7. The 100% recovery rate, the 12052 s age and the 2 FIX rounds are counts,
  not fleet prevalence; no rate here is headline-grade alone.
- **The wave-27 scope is stated, not scanned.** The wave-27 brief reports scoped landed >= 1786
  with 8 landings from 18:13:21-34Z; but git32's landing is from 13:28:32Z, counted as a
  refill row. The 7 new wave-27 landings (excluding git32's wave-13 landing) are not
  resolvable in-clone, so the wave-27 cohort here is the one landing for the wave-27 study.
- **Sibling overlap, bounded.** git3 (`double-landing-wave13-rework`), git4 (`seat-wave13-pace`)
  and git7 (`claimed-to-land-cycle-time-wave13`) own their own angles on the wave-13 cohort;
  git26 (`squash-share-wave27`) owns the wave-27 cohort composition; this file owns the FIX
  recovery classification for git32's wave-27 entry and cites those allocations.
- **Blocked rows are cited, not edited.** The brief lists twelve blocked seats (git1,2,10,13,14,
  16,19,21,24,27,40,42 HELP originals) at probe 2026-12-14; this study does not re-judge them
  and does not count them as wave-27 landings.
- Fleet repo only; this round one study file, no engine/bot code, keys or account ids.

## Sources (dated; reference date 2026-12-14)

Age classes per `tools/study_freshness_check.py`: tool/data within 60 days of 2026-12-14, method
within 2 years, proven math flagged and excluded.

| # | Source | Date | Class | Used for |
|---|--------|------|-------|----------|
| S1 | This row's brief (SL-GOAL fill8-cycle432, allocation git32 fix-landed-recovery-wave27): wave-27 seats git11,20,24,26,32,43,46,49 land window 18:16:10-31Z, probe 18:21Z, scoped landed >= 1786 | 2026-12-14 | data (0d) | wave-27 row set, hub window |
| S2 | `git log --all` measured this run (git32's wave-13 squashed `e40cbf6` 13:28:32Z): row `t_26121413403841392c` filed 10:07:40Z, age 12052 s; 0 branch refs for the row ids; `git cat-file -t 2c3608c` fatal | 2026-12-14 | tool (git measurement) | Tier-M landing, age, closure check |
| S3 | `tests/test_git32_sweep_exit_wave4_1214.py` (row `t_2612141007408c761b`, landed `e40cbf6`): round-2 FIX `[burst_lander round 2]`, submission `2c3608c` "drew the identical FIX again"; `files_of` first-token root cause; `xfail(strict=True)` pin `:509` | 2026-12-14 | tool (0d) | FIX recovery git32, rounds, ground, deferred file |
| S4 | `tests/test_git4_wave3_seat_latency_1214.py` (row `t_261214091936d15d74`, landed `13eb48a`): round-1 FIX `[burst_lander round 1]`, round 2 delivered as the READY-PATCH carrier; `xfail(strict=True)` pin `:647` | 2026-12-14 | tool (0d) | FIX recovery git4, round, ground, deferred file |
| S5 | `studies/git26-squash-share-wave27-1214.md` (2026-12-14): wave-27 cohort 8 landings git11,20,24,26,32,43,46,49 from 18:13:21-34Z; git32's row is wave-13 `t_26121413403841392c` | 2026-12-14 | tool (0d) | wave-27 cohort, sibling allocations |
| S6 | `studies/git32-fix-landed-recovery-wave13-1214.md` (2026-12-14): wave-13 4 landings, 2 FIX recoveries, git32 round 1+2 FIX, carrier landed round 3 | 2026-12-14 | tool (0d) | wave-13 recovery baseline |
| S7 | `burst/supervisor.py:102-106` (`notes_of` drops the event `at`), re-read 2026-12-14 | 2026-12-09 to 2026-12-14 | tool | NIC boundary |

Dated tally: S1-S7 = 7 dated sources inside thresholds at 2026-12-14 (oldest tool source
2026-12-09, 5 days). Proven math (flagged, not counted): ordinary medians of stated n and stdlib
`datetime` interval arithmetic; every median/ratio above was recomputed 2026-12-14.

## CHECK

Brief CHECK: `test -f studies/git32-fix-landed-recovery-wave27-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git32-fix-landed-recovery-wave27-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git32-fix-landed-recovery-wave27-1214.md --today 2026-12-14` (expect exit 0, no STALE line).

Scope: the committed diff is only `studies/git32-fix-landed-recovery-wave27-1214.md`, staged by
explicit path; the pre-existing harness `opencode.json` edit is not mine, is not restored and is
never staged.

## FILES

studies/git32-fix-landed-recovery-wave27-1214.md (new, this file only)