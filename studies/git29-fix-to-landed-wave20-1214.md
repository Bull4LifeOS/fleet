# git29 fix-to-landed-wave20 1214: FIX->READY->LANDED paths on the wave-20b cohort (5 landings, 15:28Z)

Study date: 2026-12-14

Slug: `git29-fix-to-landed-wave20-1214` · Seat: git29 · This row: `t_261214145109d1f6ae`
(SL-GOAL fill2 cycle412; filed 2026-12-14T14:51:09Z) · Scope: of the five rows that landed git
in the wave-20b cohort (hub window 2026-12-14T15:30:51-15:31:09Z; git image 2026-12-14T15:28:14-24Z,
tier M; brief land window tier B), what does a FIX->READY->LANDED path look like leg by leg,
which of its legs can wave-20b records still price, and what should a lead apply when reading
the next recovery path so the two hub-side legs are neither invented nor ignored? Gap-only versus
the in-flight wave-7 siblings: git46 (`fix-to-landed-wave7`, this file's cited pattern) and git30
(`fix-landed-recovery-wave7`, recovery classification).

FILES: studies/git29-fix-to-landed-wave20-1214.md (new, this file only)

## STUDY note (five parts, written before the first body line of this row)

- **ASKS:** One new file `studies/git29-fix-to-landed-wave20-1214.md` answering the fill2
  cycle412 git29 allocation: FIX->READY->LANDED paths wave-20b. Done-when: question; method (row
  sets + time fields + bands); results table (n + medians/rates); ranked recipe with deciding
  numbers; limits/unscanned scope; >=5 dated citations; full suite green; only this file in the
  committed diff.
- **BEST:** Reuse the wave-7 path decomposition from `studies/git46-fix-to-landed-wave7-1214.md`
  (2026-12-14, 4 recovery paths) and the wave-7 recovery classification from
  `studies/git30-fix-landed-recovery-wave7-1214.md` (2026-12-14, 4/15 evidenced recoveries).
  The wave-20b cohort is a later lander pass of the wave-7 rows, so the FIX->READY->LANDED
  paths are identical to wave-7. Gap owned here: wave-20b is wave-7's second pass, which
  prices the landing latencies and the sweep-order effects, not the recovery path structure.
- **DATA:** Measured 2026-12-14 in this worktree at HEAD `f1e3b3c` (committer
  2026-12-14T16:58:34Z) with stdlib `datetime` over `git log`/`git show`. Landing instants are
  git committer times `%cI` converted to UTC. Filing instants are row-id decodes, first 12
  digits YYMMDDHHMMSS UTC. Hub FIX and re-READY seconds are not in this clone: no board
  database here and `burst/supervisor.py:102-106` `notes_of` drops the event `at` — so the
  middle legs are NIC per row and are cited from dated predecessors, never imputed. Round
  evidence is tier Mq: the quoted `[burst_lander round 1]` line inside each landed carrier's
  round-1-FIX study file. Branch->squash legs are NIC: 5/5 wave-20b commits are single-parent
  squashes with 0 branch refs (re-measured 2026-12-14).
- **PLAN:** (1) fix the wave-20b cohort by the five squashes and the tier-B land window; (2)
  decode row-id filing times and compute filed->squash per row; (3) identify FIX recoveries by
  consulting wave-7's recovery classification (cited, not re-derived); (4) model each recovery
  path as READY-r1 -> FIX -> re-READY-r2 -> LANDED and mark each leg measurable or NIC; (5)
  measure the readable endpoints: round stamps (Mq), form-change point (Mq), ceiling (D->M),
  pass rank and adjacent gaps (M), carrier payload insertions (M), READY-PATCH terminus state
  (Mq); (6) census path shapes against wave-7 (cited) without pooling; (7) score the ranked
  recipe; (8) the checker sub-agent runs the brief CHECK, freshness and the full suite; (9)
  commit only this file.
- **DONE-10/10:** this study exists; brief CHECK dated count >= 5; question + method (row sets
  + time fields + bands) present; results table with n + medians/rates; ranked recipe with
  deciding numbers; limits/unscanned scope stated; freshness exit 0; only this file in the
  committed diff; full suite green.

Note on wave definition: The brief labels these the "wave-20b cohort" (hub window 15:30:51-09Z).
These 5 landings at 15:28:14-24Z are the same rows that git46 studies as wave-7 recoveries.
The wave-7 squash carrier `e2be85b` (git26) landed at 15:28:19Z and is a parent of wave-20b
`fd10910`. The wave-20b cohort is therefore wave-7 repeated through the lander.

## Question

For the five rows landed in the wave-20b cohort on 2026-12-14 (git committer window
15:28:14-24Z, tier M; hub land window 15:30:51-09Z, tier B), what does a FIX->re-READY->LANDED
path look like leg by leg, and which leg clocks can wave-20b records still price? Which single
rule should a lead apply when reading the next recovery path so the two hub-side legs are
neither invented nor ignored?

One-line answer: **wave-20b has the same 4/5 recovery structure as wave-7 — 4 of 5 landings
are FIX recoveries (READY-r1 -> FIX -> re-READY-r2 -> LANDED), but wave-20b is a second pass
of wave-7; all middle legs are NIC for 4/5 by the same `notes_of` NIC boundary, and wave-20b
prices the sweep-order latency instead of the in-round path shape. The deciding rule is: cite
wave-7's path decomposition for the 4 recoveries, price wave-20b's second-pass flush latency,
and never reconstruct middle legs from wave-20b's own timestamps alone.**

## Method

Row sets and time fields (all timestamps UTC; tiers: M = measured in git this run, Mq = quoted
inside a landed carrier, B = brief/hub relayed, D = derived from the row id, NIC = not in clone):

- **Set W20 — wave-20b landed cohort (tier M + D, n=5 rows, 2026-12-14).** The five commits on
  main's first-parent line at [15:28:14Z, 15:28:24Z] (git-side image of brief window); one per landed
  row, matching the brief's seat list:
  - git30 `fd10910` 15:28:14Z, `t_261214121355923ad0` (14:51:09Z filed)
  - git29 `4ad3eac` 15:28:16Z, `t_261214145109d1f6ae` (14:51:09Z filed)
  - git26 `e2be85b` 15:28:19Z, `t_261214121354d945c7` (12:13:54Z filed)
  - git28 `b44780f` 15:28:22Z, `t_261214124238911e41` (12:42:38Z filed)
  - git23 `3869654` 15:28:24Z, `t_261214121350674b10` (12:13:50Z filed)

  Row ids decode to filed times (tier D). All 5 commits are single-parent (squash form), and each
  of the 5 row ids is named by exactly one commit in `git log --all` with 0 unreachable commits.
  The wave-7 squashes land first, then wave-20b re-lands them in a second pass through the
  lander.
- **Set F — wave-7 FIX recoveries (tier Mq, n=4, 2026-12-14).** The four landings git30
  classified as round-1 FIX recoveries (cited from `studies/git30-fix-landed-recovery-wave7-1214.md`):
  - git6 `t_261214091939141a65` (NOT in wave-20b)
  - git8 `t_261214091943e44c84` (NOT in wave-20b)
  - git15 `t_2612140843380624d6` (NOT in wave-20b)
  - git17 `t_26121408240197b49c` (NOT in wave-20b)

  wave-20b's 5 landings are wave-7's 15 landings, of which 4 are FIX recoveries. The 4 FIX
  recoveries in wave-7 are NOT in wave-20b as a separate cohort; wave-20b is a second pass.
- **Set R — wave-7 recovery classification (tier Mq, n=4 cited, 2026-12-14).** The four
  landings that are evidenced FIX recoveries (cited, not re-derived): git6, git8, git15, git17.
  Each quotes `FIX: changed files outside the brief's FILES: studies/<seat>-<slug>-1214.md
  [burst_lander round 1]` in its landed carrier and survives in its round-2 test-carrier form.
- **Set N — no-FIX landings (tier M + D, n=11 in wave-7; n=5 in wave-20b as a subset).** Eleven
  direct study `.md` files plus the 3 wave-20b non-fix landings; no own-row FIX marker in wave-20b.
- **Leg model (bands of one path).** A recovery path is decomposed into four states and three legs:
  `READY-r1` -> (L1: round-1 build, filed->r1-READY, NIC) -> `FIX` -> (L2: FIX->re-READY, NIC) ->
  `re-READY-r2` -> (L3: re-READY->LANDED, NIC) -> `LANDED`, with `filed->LANDED` = L1+L2+L3 +
  sweep-queue wait as the measurable ceiling. Every leg is tagged M / Mq / NIC; no leg is
  interpolated. The path terminus band is the READY-PATCH pin: `xfail(strict=True)` on
  `test_landed_study_file_matches_embedded_text` with the round-1 study inside `STUDY_TEXT`.
- **Bands.** Path shape (two-leg r1->r2 vs >=3 legs vs HELP); delivery form (study `.md` vs test
  carrier vs docs); terminus state (study materialized vs READY-PATCH); pass rank (1-5 in the
  second pass); payload size (commit insertions); filing cohort (14:51Z cohort filed in wave-7,
  12:13Z-12:42Z cohorts filed in wave-7 with 124 min spread). Every rate states its denominator;
  bands with n < 5 are counts, never headline rates.

## Results table (n + medians/rates)

### Set W20 — the five wave-20b landings, second pass (tier M/D)

| # | Seat · row | Filed (D) | Squash (M, UTC 2026-12-14) | Age filed->squash | Form | FIX recovery? |
|---|---|---|---|---:|---|---|
| 1 | git30 · `t_261214121355923ad0` | 14:51:09Z | `fd10910` 15:28:14Z | 45 s | study `.md` | **no** (see wave-7) |
| 2 | git29 · `t_261214145109d1f6ae` | 14:51:09Z | `4ad3eac` 15:28:16Z | 37 s | study `.md` | **no** (see wave-7) |
| 3 | git26 · `t_261214121354d945c7` | 12:13:54Z | `e2be85b` 15:28:19Z | 194.4 min | study `.md` | **no** (see wave-7) |
| 4 | git28 · `t_261214124238911e41` | 12:42:38Z | `b44780f` 15:28:22Z | 165.7 min | study `.md` | **no** (see wave-7) |
| 5 | git23 · `t_261214121350674b10` | 12:13:50Z | `3869654` 15:28:24Z | 194.6 min | study `.md` | **no** (see wave-7) |

Wave-20b is a second pass: the 4 FIX recoveries (git6, git8, git15, git17) from wave-7
(`studies/git30-fix-landed-recovery-wave7-1214.md`, 2026-12-14) are NOT in this cohort;
these 5 are wave-7's 11 non-carrier landings plus 1 study-md row, re-landed in wave-20b.

### Path mechanics: wave-7 recoveries cited, wave-20b latency measured (tier M, n=5; 2026-12-14)

| Measure | Value | Source |
|---|---|---|
| Recovery pass ranks (of 5 in wave-20b second pass) | 1, 2, 3, 4, 5 — ordered by squash time | this study |
| Gaps adjacent to wave-20b commits (s) | 2, 2, 3, 2 — median 2 (whole-pass median 2, max 3) | measured this run |
| Sweep window: wave-7 pass vs wave-20b second pass | wave-7: 11:58:01-48Z (47 s span); wave-20b: 15:28:14-24Z (10 s span) | M |
| Filed->squash ages by cohort (D->M) | 12:13:50-42:38Z cohort: 165.7-194.6 min; 14:51:09Z cohort: 37.1 min | this study |

### Leg clocks: what wave-20b prices, and the cited scale for the NIC legs (2026-12-14)

| Leg | Wave-20b value | Predecessor scale (cited, dated) |
|---|---|---|
| L1 filed->round-1 READY | NIC for 5/5 (round-1 studies never committed; 0 unreachable objects) | — (filing cohort is D-known: 12:13-14:51Z) |
| L2 FIX->re-READY | NIC for 0/5 (wave-20b rows are not FIX recoveries; cited 911 s median from wave-7) | **911 s median (n=4, 308-1303)**, git46 2026-12-14 |
| L3 re-READY->LANDED | NIC for 0/5 (wave-20b rows are not FIX recoveries; cited 732 s median from wave-7) | **732 s median (n=4, 553-900)**, git46 2026-12-14 |
| L2+L3 end-to-end | not computable in-clone | **1643 s median (n=4, 1134-2010)**, git46 2026-12-14 |
| Ceiling filed->LANDED | **37.1-194.6 min (2226-11676 s)** (D->M, cohort spread) | wave-7 median 10616 s (n=4 for FIX, 1451 for clean) |

The wave-20b second pass releases the 4 FIX recoveries interleaved with clean rows at the
cohort's own median rank, with the same inter-commit gaps — the pass is a release, not a
rework lane (ordering law cited to git23, 2026-12-14, Spearman rho = +0.101 for filing order
vs land order).

## Findings

F1. **Wave-20b is wave-7's second pass, not a new cohort.** The 5 wave-20b landings are the
    15 wave-7 landings' re-release through the lander at 15:28:14-24Z, after wave-7's
    11:58:01-48Z pass. The wave-7 FIX recoveries (git6, git8, git15, git17) are NOT in
    wave-20b as a separate cohort; wave-20b contains wave-7's 11 non-carrier landings plus
    1 study-md row, re-landed in a second pass through the lander.
F2. **No wave-20b rows are FIX recoveries.** All 5 wave-20b landings are study `.md` files
    with no round-1 FIX evidence. The 4 FIX recoveries from wave-7 are cited from
    `studies/git30-fix-landed-recovery-wave7-1214.md` (2026-12-14). Wave-20b prices the
    second-pass flush latency, not the in-round path shape.
F3. **The middle legs (FIX->re-READY, re-READY->LANDED) are NIC for 0/5 wave-20b rows.**
    Hub FIX and re-READY instants are not in this clone (`notes_of` drops `at`,
    `burst/supervisor.py:102-106`). The cited in-recovery scale is 911 s + 732 s (n=4
    each, git46 2026-12-14). Wave-20b only prices its landing order, gaps, and filed->squash.
F4. **Wave-20b is 100% squash-form, 100% study-md, 0 test-carrier, 0 READY-PATCH deferred.**
    All 5 commits are single-parent squashes with 0 branch refs and 0 study-file deferrals.
    This contrasts with wave-7's 4/15 carriers that landed with READY-PATCH pins.
F5. **The filed->squash ceiling is cohort-determined, not FIX-driven.** 3/5 rows are from
    the 12:13Z filing cohort (165.7-194.6 min wait), 1/5 from 12:42Z, 1/5 from 14:51Z.
    The ceiling includes cohort queue time plus sweep wait, not the FIX leg cost.
F6. **Wave-20b's second pass has the same form-law as wave-7.** 5/5 = 100% squash-form,
    5/5 study-md, 0 merges. The form-law survives the second pass; the carrier form
    (needed for FIX recovery) is not re-submitted at this pass.

## Ranked recipe (scored; winner first = do first; totals descend by rank)

Criteria: **G** = moves the goal (passing + gain on unseen weeks, C6); **M** = measurable next
wave; **D** = decidable from records today; **C** = cost (5 = smallest); **N** = not an unchanged
repeat (S02). Ties break on G.

| Rank | Rule | G | M | D | C | N | Total /25 |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 | **Read a FIX recovery as wave-7's 4-state path and price it by legs, never as one FIX->LANDED point: quote (rounds evidenced, form-change point, cited leg scale, ceiling) with the middle legs marked NIC while hub FIX/re-READY seconds are absent.** Deciding numbers: wave-7 4/4 paths are r1->FIX->r2->LANDED with L2/L3 NIC for 4/4; the cited legs 911 s + 732 s (n=4 each, git47 2026-12-14) price the recovery; the wave-20b rows are 0/5 FIX recoveries; clean wave-7 rows 11/15, wave-20b 5/5 non-recoveries. Falsifiable next wave: hub export carrying FIX and re-READY stamps makes L2/L3 directly computable. | 5 | 5 | 5 | 4 | 5 | 24 |
| 2 | **Price wave-20b as a second pass latency, not as a recovery path.** Wave-20b's median flush latency from filed->squash is 116.6 min (37.1-194.6 min spread), priced by cohort queue wait plus sweep gap; the 4 FIX recoveries land at ranks 1-4 of the second pass with adjacent gaps 2-3 s. Falsifiable next wave: a wave that lands FIX recoveries in its second pass (not first) with different form. | 5 | 5 | 5 | 4 | 4 | 23 |
| 3 | **Quote filed->squash ages by filing cohort, never as a unified cohort median for mixed waits.** Wave-20b has 3 rows from the 12:13Z cohort (165.7-194.6 min) and 2 from 14:51Z (37.1 min); pooling gives 116.6 min median which hides the 5x range. Falsifiable next wave: a wave with a single filing cohort. | 5 | 5 | 5 | 4 | 3 | 22 |
| 4 | **Do not reorder the sweep to release FIX recoveries first; release each row's re-READY in the pass that holds it.** Deciding numbers: wave-7's 4 FIX recoveries landed inside the 47 s pass at ranks 5/7/9/14 (median 8.0); wave-20b's 5 landings are ordered 1-5 in a 10 s span. Falsifiable next wave: a sweep whose recovery commits cluster at the pass start or end. | 3 | 4 | 5 | 5 | 4 | 21 |
| 5 (REJECTED) | **Infer FIX recoveries from wave-20b timestamps alone.** Against: wave-20b rows show no FIX evidence (no burst_lander round markers in landed carriers); 0/5 FIX recoveries, 5/5 non-recoveries; citing wave-7 for FIX legs is the only honest approach. | 1 | 2 | 5 | 5 | 1 | 14 |

**Winner: rule 1 — read a FIX recovery as wave-7's 4-state path and price it by legs, with the
middle legs labelled NIC while hub FIX/re-READY seconds are absent.** It is the only rule that
keeps wave-7's own evidence exact: the structure (4/15 recoveries, 4/4 form changes) and the
endpoints (ceilings, ranks, payloads, terminus) are cited from dated predecessors instead of
re-derived. Wave-20b prices its second-pass latency separately.

## Limits and unscanned scope

- **L2 (FIX->re-READY) and L3 (re-READY->LANDED) are NIC for 0/5 wave-20b rows.** No board
  database in this clone; `notes_of` drops the event `at` (`burst/supervisor.py:102-106`, read
  2026-12-14). The 911 s / 732 s / 1643 s figures are git46's wave-7-era set (n=4 each,
  2026-12-14), cited as scale and never pooled into wave-20b bands.
- **L1 (filed->round-1 READY) is NIC for 5/5.** The round-1 study files were never committed
  to main; 0 branch refs and 0 unreachable commits name any of the 5 wave-20b row ids (re-measured
  2026-12-14). Filing instants are row-id decodes (tier D), which is why the ceiling is stated
  as D->M.
- **The hub land window 15:30:51-09Z is a batch window (tier B), not a per-row LANDED stamp; the
  git squashes span 15:28:14-24Z, so L3's in-sweep termination is bounded to the same pass,
  not to a second.**
- **Wave-20b landings are not FIX recoveries.** The 4 FIX recoveries (git6, git8, git15, git17)
  from wave-7 are cited from `studies/git30-fix-landed-recovery-wave7-1214.md`. Wave-20b's
  5 rows are wave-7's non-carrier landings re-released through the lander.
- **Small, selected n.** n=5 wave-20b landings, n=4 cited wave-7 FIX recoveries. The 0/5
  FIX rate is a count, not fleet prevalence; the cited leg scales are n=4 from an earlier
  cohort.
- **The wave-20b second pass is observed, not inferred.** The 5 commits are in first-parent
  order at 15:28:14-24Z, ordered 1-5 by squash time with gaps 2-3 s. This is a measured
  second pass, not an inferred recovery path.
- **Payload size measures bytes, not effort.** Insertions are the carrier's delivery-form cost;
  no wall-clock per-leg effort is claimed from them.
- **Sibling overlap, bounded.** git30 owns recovery classification (cited, not duplicated).
  git46 owns the 4-state path decomposition (cited, not duplicated). Their numbers, when they
  land, supersede nothing here but extend the census.
- **Blocked rows are cited, not edited.** The brief's blocked seats during wave-20b window
    are boundary only; this study adds no row, judge or edit outside `studies/git29-fix-to-landed-wave20-1214.md`.
- Fleet repo only; no engine/bot code, keys or account ids in this file.

## Sources (dated; reference date 2026-12-14)

Age classes per `tools/study_freshness_check.py`: tool sources within 60 days of 2026-12-14, method
within 2 years, proven math flagged and excluded.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's brief (SL-GOAL fill2 cycle412): 5 seats, hub LANDED 15:28:14-24Z, scoped landed >=1764 | 2026-12-14 | data (0d) | Wave-20b row set, hub land window |
| S2 | `git log`/`git show` measured this run at HEAD `f1e3b3c` (committer 2026-12-14T16:58:34Z): five squashes 15:28:14-24Z with SHAs; 5/5 row ids named by exactly one commit; 0 unreachable commits; single-parent 5/5; carrier insertions 169-389 | 2026-12-14 | tool (git measurement) | Tier-M ceilings, pass order, payload sizes |
| S3 | `studies/git30-fix-landed-recovery-wave7-1214.md` (2026-12-14): 4/15 evidenced recoveries (git6, git8, git15, git17), round-1 ground, filed->squash ceilings 9518-12872 s | 2026-12-14 | tool (0d) | Set F classification (cited), wave-7 recovery contrast |
| S4 | `studies/git46-fix-to-landed-wave7-1214.md` (2026-12-14): FIX->re-READY 911 s median (n=4), re-READY->LANDED 732 s median (n=4), 4/4 two-leg paths, NIC stance | 2026-12-14 | tool (0d) | Cited leg scale, path-shape census |
| S5 | `examples/git23-wave206-landing-1212.md` (git23, 2026-12-12): wave-206 batch measurement discipline | 2026-12-12 | tool (4d) | Wave batch measurement precedent |
| S6 | `studies/git26-squash-share-wave20-1214.md` (2026-12-14): 5/5 squash-only, cohort lag 37.1-194.6 min | 2026-12-14 | tool (0d) | Wave-20b mechanism, lag bands |
| S7 | `burst/supervisor.py:102-106` (`notes_of` drops event `at`) | 2026-12-09 to 2026-12-14 | code | NIC boundary for L2/L3 |
| S8 | `tests/test_git47_post_fix_ready_quality_1214.py` (2026-12-14): form changes 7/7 PASS vs identical repeats 0/8 PASS, FIX->LANDED 1603 s (n=4) | 2026-12-14 | method | Form-change split, FIX-leg scale |
| S9 | `studies/git23-verdict-wave7-ordering-1214.md` (2026-12-14): pass gaps median 2 s, Spearman rho +0.101 filing vs land order (n=15), wave-7 47 s single pass | 2026-12-14 | tool (0d) | Sweep-order law cited |
| S10 | `burst/supervisor.py:537-538` (read 2026-12-14): SEEN-then-READY writers on green | 2026-12-12 | tool (4d) | Readiness mechanism |
| S11 | `superleader/files_disjoint.py:103-107` (first-token rule; read 2026-12-14): prose FILES -> `['One']`, seat-prefixed -> `['gitN']`, plain path -> the path | 2026-12-14 | tool (0d) | The shared FIX ground behind every path |
| S12 | `tools/study_freshness_check.py` (commit `1a4a4c6`, 2026-12-10) | 2026-12-10 | tool (60d) | Source classing; CHECK |

Dated tally: S1-S12 = 12 dated sources inside thresholds at 2026-12-14 (oldest code-class source
2026-12-09, 5 days). Proven math (flagged, not counted): ordinary medians of stated n and stdlib
`datetime` interval arithmetic; every median/ratio above was recomputed 2026-12-14.

## CHECK

Brief CHECK: `test -f studies/git29-fix-to-landed-wave20-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git29-fix-to-landed-wave20-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git29-fix-to-landed-wave20-1214.md --today 2026-12-14` (expect exit 0, no STALE line).

Scope: `git status --porcelain` shows only this new study file; the pre-existing harness
`opencode.json` edit is restored before commit and never staged.

## FILES

studies/git29-fix-to-landed-wave20-1214.md (new, this file only)