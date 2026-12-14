# git46 fix-to-landed-wave7 1214: FIX->re-READY->LANDED paths on the wave-7 cohort (15 landings, 11:58Z)

Study date: 2026-12-14

Slug: `git46-fix-to-landed-wave7-1214` · Seat: git46 · This row: `t_2612141214002419f6`
(SL-GOAL fill23 cycle396; filed 2026-12-14T12:14:00Z) · Scope: of the fifteen rows that landed git in
the wave-7 batch of 2026-12-14 (git committer window 11:58:01-11:58:48Z, tier M; brief land window
12:01:09-12:01:43Z, tier B), what does a recovery path look like leg by leg (READY round 1 -> FIX ->
re-READY round 2 -> LANDED), which of its legs can wave-7 records still price, and what should a
lead quote instead of the unreadable middle legs? Gap-only against the in-flight wave-7 siblings:
git30 (`fix-landed-recovery-wave7`, landed 11:58:31Z `e2231824f68fdaf617e13d667c8bfd0f1caed533`)
owns the recovery classification (which rows are FIX recoveries, by form, at which round) and its
deciding `files_of` ground; git50 (`fix-to-landed-wave7b`, row `t_261214113449509e6b`) owns the same
leg question on the second cohort and had not landed at this freeze (no
`studies/git50-fix-to-landed-wave7b-1214.md`, checked 2026-12-14); git8 owns double-landing rework,
git12 claimed->land, git15 claim age, git16/git21 HELP escape, git17/git23 verdict timing/order,
git20 pulse releases, git24 READY->LAND, git26 squash share, git41 seat pace, git42 refill latency.
This file owns the path decomposition (the four-state leg model, which legs wave-7 prices, which it
cannot, and the single rule for reading a recovery path without inventing a leg); it cites those
siblings' classifications instead of re-deriving them.

FILES: studies/git46-fix-to-landed-wave7-1214.md (new, this file only)

## STUDY note (five parts, written before the first body line of this row)

- **ASKS:** One new file `studies/git46-fix-to-landed-wave7-1214.md` answering the fill23 cycle396
  git46 allocation: FIX->READY->LANDED paths wave-7 — the leg decomposition of recovery paths on
  the wave-7 cohort. Done-when: question; method (row sets + time fields + bands); results table
  (n + medians/rates); ranked recipe with deciding numbers; limits/unscanned scope; >=5 dated
  citations; full suite green; only this file in the committed diff.
- **BEST:** Reuse, do not rebuild. The predecessor for this exact facet is
  `studies/git50-fix-to-landed-wave6-1214.md` (2026-12-14, wave-6 cohort n=13): it already fixes the
  path-shape census (rounds evidenced per row, 8/13) and states that inter-round intervals are NIC
  for the whole cohort; the leg-scale method it cites (`tests/test_git47_post_fix_ready_quality_1214.py`
  and `tests/test_git39_fix_to_ready_cycle_time_1214.py`, both 2026-12-14) is reused unchanged. The
  wave-7 recovery classification is git30's landed file (2026-12-14); this row cites its 4-row set
  and does not re-derive it. Gap this file fills: no row has modeled a wave-7 recovery as an
  ordered four-state path, measured which legs the wave-7 records still price (round stamps, the
  form-change point, the filed->squash ceiling, the pass rank, the payload size), or priced the
  gap between the wave-7 ceiling and the cited in-recovery leg sum.
- **DATA:** Measured 2026-12-14 in this worktree at HEAD `f1e3b3c` (committer 2026-12-14T16:58:34Z)
  with stdlib `datetime` and `git log`/`git show`. Landing instants are git committer times `%cI`
  converted to UTC (tier M; committer offset -05:00). Filing instants are row-id decodes, first 12
  digits YYMMDDHHMMSS UTC (tier D). Hub FIX and re-READY seconds are not in this clone: no board
  database here and `burst/supervisor.py:102-106` `notes_of` drops the event `at` (read
  2026-12-14) — so the two middle legs are NIC per row and are cited from dated predecessors, never
  imputed. Round evidence is tier Mq: the quoted `[burst_lander round 1]` line inside each landed
  carrier. Branch->squash legs are NIC: 15/15 wave-7 commits are single-parent squashes with 0
  branch-visible refs re-measured this run (agrees with git26, 2026-12-14).
- **PLAN:** (1) fix the wave-7 cohort by the fifteen squashes and the tier-B land window; (2) decode
  row-id filing times and compute filed->squash per row; (3) model each recovery path as
  READY-r1 -> FIX -> re-READY-r2 -> LANDED and mark each leg measurable or NIC; (4) measure the
  readable endpoints: round stamps (Mq), form-change point (Mq), ceiling (D->M), pass rank and
  adjacent gaps (M), carrier payload insertions (M), READY-PATCH terminus state (Mq); (5) census
  path shapes against wave-6 (cited) without pooling; (6) score the ranked recipe; (7) the checker
  sub-agent runs the brief CHECK, freshness and the full suite; (8) commit only this file.
- **DONE-10/10:** this study exists; brief CHECK dated count >= 5; question + method (row sets +
  time fields + bands) present; results table with n + medians/rates (NIC stated where a leg cannot
  be computed); ranked recipe with deciding numbers; limits/unscanned scope stated; freshness exit
  0; only this file in the committed diff; full suite green.

## Question

For the fifteen rows landed in the wave-7 batch of 2026-12-14 (git committer window
11:58:01-48Z, tier M; hub land window 12:01:09-43Z, tier B), what does a FIX->re-READY->LANDED path
look like leg by leg — how many legs, which leg clocks can wave-7 records still price, what did
the path cost as a whole, and where does it end? Which single rule should a lead apply when reading
the next recovery path so the two hub-side legs are neither invented nor ignored?

One-line answer: **every wave-7 recovery is the same four-state path — READY r1 -> FIX ->
re-READY r2 -> LANDED, 4/4 rows, 0/4 with a third leg — but wave-7 records price only its
endpoints: the round stamps, the round-2 form change, a filed->squash ceiling of 9518-12872 s
(median 10616 s), pass ranks 5/7/9/14 of 15 (median 8.0), and carrier payloads of 254-414
insertions; the two middle legs are NIC for 4/4 and are cited at 911 s (FIX->re-READY) + 732 s
(re-READY->LANDED), n=4 each, git47 2026-12-14, a 1643 s in-recovery scale against which the
10616 s ceiling is a 6.5x overread; and 4/4 paths end at READY-PATCH state (commit gauge closed,
deliverable gauge open). DECIDED: read a recovery path as (legs evidenced, form-change point,
cited leg scale, ceiling) and never as one FIX->LANDED point (ranked rule 1).**

## Method

Row sets and time fields (all timestamps UTC; tiers: M = measured in git this run, Mq = quoted
inside a landed carrier, B = brief/hub relayed, D = derived from the row id, NIC = not in clone):

- **Set W7 — wave-7 landed cohort (tier M + D, n=15 rows / 14 seats, 2026-12-14).** The fifteen
  commits on main's first-parent line, 2026-12-14T11:58:01-48Z (converted from `%cI` offset -05:00):
  git9 `23bcb00` 11:58:01Z, git41 `423cf9b` 11:58:04Z, git50 `a05660b` 11:58:05Z, git5 `f7e85c2`
  11:58:15Z, git6 `9ce9007` 11:58:17Z, git2 `dbbd9a9` 11:58:27Z, git15 `664e676` 11:58:29Z, git30
  `e223182` 11:58:31Z, git17 `5b9d886` 11:58:33Z, git26 `547a293` 11:58:35Z, git6 second row
  `02c982e` 11:58:37Z, git21 `4c23860` 11:58:39Z, git23 `d5c86de` 11:58:42Z, git8 `06362ae`
  11:58:45Z, git24 `9634ba6` 11:58:48Z — one per landed row, matching the brief's seat list, with
  git50's short sha equal to the brief's sampled proof `a05660b`. Row ids decode to filed times
  (tier D): git17 08:24:01Z, git15 08:43:38Z, git6 rows 09:19:39Z and 09:23:33Z, git9 09:23:33Z,
  git41 10:22:28Z, git8 09:19:43Z, and the eight fill18 refills git2/5/21/23/24/26/30/50 at
  11:34:28-11:34:49Z. All 15 commits are single-parent (squash form), and each of the 15 row ids is
  named by exactly one commit in `git log --all` with 0 unreachable commits and no ref naming any of
  the 4 recovery ids (re-measured 2026-12-14 at this HEAD).
- **Set F — wave-7 recovery paths (tier Mq, n=4, 2026-12-14).** The four landings git30 classified
  as round-1 FIX recoveries (cited, not re-derived): git6 `t_261214091939141a65`, git15
  `t_2612140843380624d6`, git8 `t_261214091943e44c84`, git17 `t_26121408240197b49c`. Each quotes
  `FIX: changed files outside the brief's FILES: studies/<seat>-<slug>-1214.md [burst_lander round 1]`
  in its landed carrier and survives in its round-2 test-carrier form.
- **Set N — no-FIX landings (tier M + D, n=11).** Nine direct study `.md` files plus two plan/docs
  files; no own-row FIX marker (git30's classification, 2026-12-14).
- **Leg model (bands of one path).** A recovery path is decomposed into four states and three legs:
  `READY-r1` -> (L1: round-1 build, filed->r1-READY, NIC) -> `FIX` -> (L2: FIX->re-READY, NIC) ->
  `re-READY-r2` -> (L3: re-READY->LANDED, NIC) -> `LANDED`, with `filed->LANDED` = L1+L2+L3 +
  sweep-queue wait as the measurable ceiling. Every leg is tagged M / Mq / NIC; no leg is
  interpolated. The path terminus band is the READY-PATCH pin: `xfail(strict=True)` on
  `test_landed_study_file_matches_embedded_text` with the round-1 study inside `STUDY_TEXT`.
- **Bands.** Path shape (two-leg r1->r2 vs >=3 legs vs HELP); delivery form (study `.md` vs test
  carrier vs docs); terminus state (study materialized vs READY-PATCH); pass rank (1-15 in the 47 s
  pass); payload size (commit insertions); filing cohort (08:24-09:23Z carried vs 11:34Z fill18
  fresh). Every rate states its denominator; bands with n < 5 are counts, never headline rates.

## Results table (n + medians/rates)

### Set F — the four recovery paths, leg by leg (tiers stated per cell; 2026-12-14)

| Seat · row | Round stamps (Mq) | L1 filed->r1-READY | L2 FIX->re-READY | L3 re-READY->LANDED | Ceiling filed->LANDED (D->M) | Form-change point (Mq) | Terminus (Mq) |
|---|---|---|---|---|---:|---|---|
| git6 · `t_261214091939141a65` | r1 FIX, r2 carrier | NIC | NIC | NIC | 9518 s (158.6 min) | r2: study `.md` -> test carrier | READY-PATCH (`9ce9007`) |
| git8 · `t_261214091943e44c84` | r1 FIX, r2 carrier | NIC | NIC | NIC | 9542 s (159.0 min) | r2: study `.md` -> test carrier | READY-PATCH (`06362ae`) |
| git15 · `t_2612140843380624d6` | r1 FIX, r2 carrier | NIC | NIC | NIC | 11691 s (194.8 min) | r2: study `.md` -> test carrier | READY-PATCH (`664e676`) |
| git17 · `t_26121408240197b49c` | r1 FIX, r2 carrier | NIC | NIC | NIC | 12872 s (214.5 min) | r2: study `.md` -> test carrier | READY-PATCH (`5b9d886`) |

Path-shape census (n=4): **4/4 two-leg paths (r1 -> FIX -> r2 -> LANDED), 0/4 with a third leg,
0/4 HELP exits, 4/4 with a form change at the re-READY.** Contrast, never pooled: wave-6's 8
evidenced recoveries split round-1 n=5, round-2 n=2, round>=3 n=1 (git24, three rounds plus a HELP
escape) — a two-leg share of 5/8 vs wave-7's 4/4 (`studies/git50-fix-to-landed-wave6-1214.md`,
2026-12-14); wave-5's same-form escalators redrew the ground r1->r3 at a median 2982.5 s span
(`studies/git30-fix-landed-recovery-wave6-1214.md`, 2026-12-14).

### Leg clocks: what wave-7 prices, and the cited scale for the NIC legs (2026-12-14)

| Leg | Wave-7 value (this study) | Predecessor scale (cited, dated) |
|---|---|---|
| L1 filed->READY-r1 | NIC for 4/4 (round-1 files never committed; 0 unreachable objects) | — (filing cohort is D-known: 08:24-09:23Z) |
| L2 FIX->re-READY | NIC for 4/4 (hub seconds; `notes_of` drops `at`) | **911 s median (n=4, 308-1303)**, git47 2026-12-14 |
| L3 re-READY->LANDED | NIC for 4/4; in-clone bound: it ends inside the same 47 s sweep (4/4) | **732 s median (n=4, 553-900)**, git47 2026-12-14 |
| L2+L3 end-to-end | not computable in-clone | **1603 s median (n=4, 1134-2010)**, git47 2026-12-14 |
| Ceiling filed->LANDED | **9518-12872 s, median 10616 s (n=4)** (this study, D->M) | 6664 s median for all 13 wave-6 landings (git50, 2026-12-14) |

The cited in-recovery scale (L2+L3) is 1643 s by leg sum, 1603 s end-to-end (n=4, git47); against
the wave-7 ceiling median of 10616 s the ceiling is a **6.5x overread** of the recovery itself
(10616/1643 = 6.46; end-to-end 10616/1603 = 6.62). The rest of the ceiling is the filing-cohort
wait plus the sweep queue — the same wait the 11 clean landings also pay (fresh refills 1396-1451 s,
median 1437 s; long-lived non-FIX rows 5736-9304 s, median 9268 s; all n as cited from git30's
landed classification and recomputed here from D->M rows).

### Path mechanics inside the 47 s pass (tier M, n=15; 2026-12-14)

| Measure | Value |
|---|---|
| Recovery pass ranks (of 15) | 5, 7, 9, 14 — median 8.0, mean 8.75 |
| Clean-row rank median (n=11, for contrast) | 8.0 |
| Gaps adjacent to recovery commits (s) | 2, 10, 2, 2, 2, 2, 3, 3 — median 2 (whole-pass median 2, max 10) |
| Carrier payload (insertions) | 375, 254, 414, 390 — all four above the 11-row median 198; three of the four largest payloads in the batch are carriers |
| READY-PATCH pins present | 4/4 carriers (`xfail(strict=True)` on `test_landed_study_file_matches_embedded_text`); study paths absent for 4/4 at the freeze |
| Clean landings materialized | 11/11 (9 study `.md` + 2 docs files), per `git show --stat` and filesystem, 2026-12-14 |

The sweep released the four recoveries interleaved with the clean rows at the cohort's own median
rank, with the same inter-commit gaps — the pass is a release, not a rework lane (ordering law
cited to git23, 2026-12-14, Spearman rho = +0.101 for filing order vs land order).

## Findings

F1. **Wave-7 recovery paths are uniform: one FIX round, one form change, four states.** 4/4 paths
    are READY-r1 -> FIX -> re-READY-r2 -> LANDED with the form change at the re-READY, 0/4 with a
    third leg, 0/4 a HELP exit (2026-12-14, tier Mq). The uniform two-leg shape is the cohort's
    path law; wave-6's mixed 5/1/1 round split and wave-5's same-form escalators are the contrast
    cohorts, cited never pooled.
F2. **The middle legs are NIC for 4/4; the endpoints are readable.** Wave-7 records price the round
    stamps (Mq), the form-change point (Mq), the ceiling (D->M, median 10616 s), the pass rank (M,
    median 8.0), the payload size (M, 254-414 insertions) and the terminus state (Mq); the FIX and
    re-READY instants themselves are hub-side and absent from this clone (`notes_of` drops `at`,
    `burst/supervisor.py:102-106`). A wave-7 recovery path is therefore readable in full structure
    and in no middle leg — and saying so is what keeps the next study from imputing one.
F3. **The ceiling is not the path's price.** Filed->LANDED for the 4 recoveries is 9518-12872 s
    (median 10616 s) because it contains the filing wait (carried cohorts, filed 08:24-09:23Z) and
    the sweep queue; the cited in-recovery legs are 911 s + 732 s (n=4 each, git47 2026-12-14), a
    1643 s leg sum the ceiling overreads 6.5x. The 11 clean landings of the same sweep include
    fresh rows at 1396-1451 s and long-lived non-FIX rows at 5736-9304 s, so age separates filing
    cohorts, not recoveries.
F4. **Every wave-7 recovery path ends at READY-PATCH state: the commit gauge closed, the deliverable
    gauge open.** 4/4 carriers keep the `xfail(strict=True)` pin and 4/4 allocated study paths are
    absent at the freeze, while 11/11 clean landings materialized their deliverable (2026-12-14).
    A path that ends READY-PATCH is landed on git and pending on file; the lead's patch-write is the
    last leg of the path, and it is the one leg still open for 4/4 rows.
F5. **The recovery form is the expensive form, and it is priced in payload, not time.** Carrier
    payloads (254-414 insertions, median 382.5) run above the batch median of 198 because the
    round-2 carrier must carry the round-1 study text inside `STUDY_TEXT`; three of the four largest
    payloads in the batch are recovery carriers. A recovery path buys its leg structure with bytes,
    not with an extra clock — which is why the form change, not a shorter interval, is the lever.
F6. **The second-cohort sibling had not landed at this freeze.** No
    `studies/git50-fix-to-landed-wave7b-1214.md` exists and no second-cohort row is in this clone
    (checked 2026-12-14 at HEAD `f1e3b3c`), so every number here is wave-7-only; git50's wave-7b
    numbers, when they land, supersede nothing here but extend the census to n>=8 recovery paths.

## Ranked recipe (scored; winner first = do first; totals descend by rank)

Criteria: **G** = moves the goal (passing + gain on unseen weeks, C6); **M** = measurable next
wave; **D** = decidable from records today; **C** = cost (5 = smallest); **N** = not an unchanged
repeat (S02). Ties break on G.

| Rank | Rule | G | M | D | C | N | Total /25 |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 | **Read every recovery as a four-state path and price it by legs, never as one FIX->LANDED point: quote (rounds evidenced, form-change point, cited leg scale, ceiling) with the middle legs marked NIC while hub FIX/re-READY seconds are absent.** Deciding numbers: wave-7 4/4 paths are r1->FIX->r2->LANDED with L2/L3 NIC for 4/4; the cited legs 911 s + 732 s (n=4 each, git47 2026-12-14) price the recovery at ~1643 s while the ceiling median is 10616 s — a 6.5x overread (10616/1643); clean rows of the same sweep sit at 1396-1451 s and long-lived non-FIX at 5736-9304 s, so the ceiling is a filing-cohort clock. Falsifiable next wave: a hub export carrying FIX and re-READY stamps makes L2/L3 directly computable and this NIC label must be dropped, not kept. | 5 | 5 | 5 | 4 | 5 | 24 |
| 2 | **Treat the form-change point as the path's decisive state: a re-READY that resubmits the round-1 form is a path repeat, not a path step.** Deciding numbers: wave-7 4/4 recoveries changed studies-only `.md` -> test carrier at the re-READY and landed; identical-form repeats 0/8 PASS (8/8 re-FIXed) vs form changes 7/7 PASS (git47 2026-12-14); wave-6's one >=3-leg path (git24) survived by repeating its form three rounds before a HELP escape (git50, 2026-12-14). Falsifiable next wave: an identical-form re-READY that lands on round 2 refutes the split. | 5 | 5 | 5 | 4 | 4 | 23 |
| 3 | **Close a recovery path at the deliverable gauge, not the commit gauge: while the carrier's `xfail(strict=True)` READY-PATCH pin stands, the path's last leg is open even though git shows the land.** Deciding numbers: 4/4 wave-7 carriers keep the pin and 4/4 allocated study paths are absent at the freeze; 11/11 clean landings materialized (2026-12-14); the recovery payload cost of the carrier form is measured in bytes (254-414 insertions vs batch median 198), so the deferred file is a deferral, not a defect. Falsifiable next wave: a carrier whose STUDY_TEXT the lead wrote inside the same sweep, pin removed, closes the leg on the file gauge too. | 4 | 5 | 5 | 4 | 4 | 22 |
| 4 | **Do not reorder the sweep to release recoveries first or last; release each row's re-READY in the pass that holds it.** Deciding numbers: the 4 recoveries landed inside the same 47 s pass at ranks 5/7/9/14 (median 8.0) with adjacent gaps 2-10 s (median 2, the whole-pass median); git23's law for the same sweep: land order carries no round or claim information (Spearman rho +0.101, n=15, 2026-12-14). Falsifiable next wave: a sweep whose recovery commits cluster at the pass start or end. | 3 | 4 | 5 | 5 | 4 | 21 |
| 5 (REJECTED) | **Price a recovery path by its filed->squash ceiling (or rank paths by it) while the middle legs are NIC.** Deciding numbers against: the ceiling median 10616 s overreads the cited leg sum 1643 s by 6.5x; the recovery band 9518-12872 s overlaps the long-lived non-FIX band 5736-9304 s (git41, git9, git6-second) and sits 7.4x above the same-sweep fresh band (1396-1451 s), so ceiling rank would rank filing cohorts, not recoveries. | 1 | 2 | 5 | 5 | 1 | 14 |

**Winner: rule 1 — a recovery path is read by legs and priced by its cited scale, with the middle
legs labelled NIC until the hub export carries them.** It is the only rule that keeps wave-7's own
evidence exact: the structure (4/4 four-state, 4/4 one FIX round) and the endpoints (ceilings,
ranks, payloads, terminus) are measured, and the unreadable middle is cited from dated predecessors
instead of invented. Rule 2 is the recovery action when a FIX is already on the row; rule 3 closes
the open leg the carriers still owe; rule 4 keeps the sweep honest about order; rule 5 is rejected
on the 6.5x overread.

## Limits and unscanned scope

- **L2 (FIX->re-READY) and L3 (re-READY->LANDED) are NIC for all 4 wave-7 recoveries.** No board
  database in this clone; `notes_of` drops the event `at` (`burst/supervisor.py:102-106`, read
  2026-12-14). The 911 s / 732 s / 1603 s figures are git47's wave-5-era set (n=4 each, 2026-12-14),
  cited as scale and never pooled into wave-7 bands.
- **L1 (filed->round-1 READY) is NIC for 4/4.** The round-1 study files were never committed to
  main; 0 branch refs and 0 unreachable commits name any of the 15 row ids (re-measured 2026-12-14).
  Filing instants are row-id decodes (tier D), which is why the ceiling is stated as D->M.
- **The hub land window 12:01:09-43Z is a batch window (tier B), not a per-row LANDED stamp;** the
  git squashes span 11:58:01-48Z, so L3's in-sweep termination is bounded to the same pass, not to a
  second.
- **Recovery counts ride on git30's classification.** The 4-row Set F (git6, git8, git15, git17) is
  that row's landed result (`e223182` 11:58:31Z, 2026-12-14), quoted with its tier-Mq evidence; a
  hub FIX note that left no carrier trace would be invisible to both files, so 4/15 is a lower
  bound on FIX exposure.
- **Small, selected n.** n=4 recovery paths, n=15 landings, one batch, one day. The 4/4 shape rates
  are counts, not fleet prevalence; the cited leg scales are n=4 from an earlier cohort.
- **The second cohort is not in this clone at the freeze.** git50's `fix-to-landed-wave7b` row
  (`t_261214113449509e6b`) had not landed by HEAD `f1e3b3c` (checked 2026-12-14); no wave-7b
  numbers exist here to duplicate or contradict.
- **Payload size measures bytes, not effort.** Insertions are the carrier's delivery-form cost
  (`STUDY_TEXT` carries the round-1 study); no wall-clock per-leg effort is claimed from them.
- **Sibling overlap, bounded.** git30 owns recovery classification and the `files_of` ground;
  git8 double-landing rework, git12 claimed->land, git15 claim age, git16/git21 HELP escape,
  git17/git23 verdict timing/order, git20 pulse releases, git24 READY->LAND, git26 squash share,
  git41 seat pace, git42 refill latency, git50 the second-cohort leg decomposition — cited, not
  duplicated. Their numbers, when they land, supersede the tier-B context here.
- **Blocked rows are cited, not edited.** The brief's blocked-12 seats are boundary only; this
  study adds no row, judge or edit outside `studies/git46-fix-to-landed-wave7-1214.md`.
- Fleet repo only; no engine/bot code, keys or account ids in this file.

## Sources (dated; reference date 2026-12-14)

Age classes per `tools/study_freshness_check.py`: tool/data within 60 days of 2026-12-14, method
within 2 years, proven math flagged and excluded.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's brief (SL-GOAL fill23 cycle396): wave-7 rows git2,5,6x2,8,9,15,17,21,23,24,26,30,41,50 landed git 2026-12-14T12:01:09-43Z; incl. 8 fill18 rows; proof sample git50 `a05660b` | 2026-12-14 | data (0d) | Wave-7 row set, hub land window, proof sample |
| S2 | `git log`/`git show` measured this run at HEAD `f1e3b3c` (committer 2026-12-14T16:58:34Z): fifteen squashes 2026-12-14T11:58:01-48Z with SHAs; 15/15 row ids named by exactly one commit; 0 unreachable commits; 0 refs naming the 4 recovery ids; single-parent 15/15; carrier insertions 254-414 | 2026-12-14 | tool (git measurement) | Tier-M ceilings, pass ranks, payload sizes, closure checks |
| S3 | `studies/git30-fix-landed-recovery-wave7-1214.md` (this repo, landed `e223182` 11:58:31Z): 4/15 evidenced recoveries (git6, git8, git15, git17), round-1 ground, filed->squash ceilings, clean-band ages 1396-1451 s and 5736-9304 s | 2026-12-14 | tool (0d) | Set F classification (cited), cohort ages |
| S4 | `tests/test_git6_sweep_exit_rounds_wave3_1214.py` (row `t_261214091939141a65`): `## FIX answer (burst_lander round 1 ...)`, round-2 carrier, READY-PATCH pin at `tests/test_git6_...:371` | 2026-12-14 | tool (0d) | Recovery path git6 |
| S5 | `tests/test_git8_batch_second_row_survival_1214.py` (row `t_261214091943e44c84`): FIX round 1 quoted, round-2 form change, pin at `tests/test_git8_...:250` | 2026-12-14 | tool (0d) | Recovery path git8 |
| S6 | `tests/test_git15_sweep_batch_composition_1214.py` (row `t_2612140843380624d6`): FIX round 1 quoted, round-2 form change, pin at `tests/test_git15_...:410` | 2026-12-14 | tool (0d) | Recovery path git15 |
| S7 | `tests/test_git17_sweep_landed_latency_1214.py` (row `t_26121408240197b49c`): READY-PATCH carrier, round-1-FIX parser re-measure, pin at `tests/test_git17_...:386` | 2026-12-14 | tool (0d) | Recovery path git17 |
| S8 | `tests/test_git47_post_fix_ready_quality_1214.py` (2026-12-14): FIX->re-READY 911 s (n=4), re-READY->LANDED 732 s (n=4), FIX->LANDED 1603 s (n=4); form changes 7/7 PASS vs identical repeats 0/8 PASS | 2026-12-14 | method | Cited leg scale, form-change split |
| S9 | `tests/test_git39_fix_to_ready_cycle_time_1214.py` (2026-12-14): P13 FIX->READY median 1274 s (n=13), G1 548 s (n=6), G7 1597.5 s (n=4) | 2026-12-14 | method | Independent FIX-leg scale |
| S10 | `studies/git50-fix-to-landed-wave6-1214.md` (2026-12-14): wave-6 path census round-1 n=5 / round-2 n=2 / round>=3 n=1 (git24 + HELP), 8/13 evidenced, inter-round intervals NIC | 2026-12-14 | tool (0d) | Path-shape contrast (never pooled) |
| S11 | `studies/git30-fix-landed-recovery-wave6-1214.md` (2026-12-14): wave-5 Set C FIX->re-READY 1272 s (n=6), final re-READY->LANDED 769 s (n=5), 1-FIX FIX->LANDED 1603 s (n=4); Set D same-form escalators r1->r3 2982.5 s (n=4) | 2026-12-14 | tool (0d) | Predecessor leg scales, escalator contrast |
| S12 | `studies/git23-verdict-wave7-ordering-1214.md` (2026-12-14): pass gaps median 2 s, Spearman rho +0.101 filing vs land order (n=15), 47 s single pass | 2026-12-14 | tool (0d) | Sweep-order law cited for rule 4 |
| S13 | `studies/git26-squash-share-wave7-1214.md` (2026-12-14): 15/15 squash-only, branch-visible 0/15, fresh n=8 median 24.0 min / older n=7 median 158.6 min, batch insertions median 198 | 2026-12-14 | tool (0d) | Squash form (re-measured), payload baseline |
| S14 | `superleader/files_disjoint.py:106` first-token rule; live re-measure 2026-12-14: prose FILES -> `['One']`, seat-prefixed -> `['git15']`, plain path -> the path | 2026-12-14 | tool (0d) | The shared FIX ground behind every path |
| S15 | `burst/supervisor.py:102-106` (`notes_of` drops event `at`) | 2026-12-09 to 2026-12-14 | code | NIC boundary for L2/L3 |

Dated tally: S1-S15 = 15 dated sources inside thresholds at 2026-12-14 (oldest code-class source
2026-12-09, 5 days). Proven math (flagged, not counted): ordinary medians of stated n and stdlib
`datetime` interval arithmetic; every median/ratio above was recomputed 2026-12-14.

## CHECK

Brief CHECK: `test -f studies/git46-fix-to-landed-wave7-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git46-fix-to-landed-wave7-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git46-fix-to-landed-wave7-1214.md --today 2026-12-14` (expect exit 0, no STALE line).

Scope: `git status --porcelain` shows only this new study file; the pre-existing harness
`opencode.json` edit is restored before commit and never staged.

## FILES

studies/git46-fix-to-landed-wave7-1214.md (new, this file only)