# Seat re-accumulation: how seats come to hold two open rows while others hold none

Slug: `seat-reaccumulation-1210` · Date: 2026-12-11 · Seat: git9 · Row: `t_26121100123236d260`

FILES: studies/seat-reaccumulation-1210.md (new; nothing else changed)

## STUDY note (5 parts, written before the first edit on this row — the row is a study row, so the note lives on its only file)

- ASKS: one study answering one measured question: at the 2026-12-11T00:06:42Z census, seats git7, git35, git36, git37, git38, git39, git40, git41, git47, git48 and git50 held 2 open rows each while git4, git5, git9 and git46 held 0 — which filer gave each of those seats its second row (leader fill waves, feeder/engine rows, or the blocked-to-todo migration), judged from `created_at`/`created_by` evidence, and what filing-spread rule ranks first so a second row is never filed while a roster seat sits at zero? Done-when: evidence table with row ids + timestamps, >=5 dated sources, a ranked conclusion with the first step first, and the brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/seat-reaccumulation-1210.md` returning >=5.
- BEST: reuse-after-audit. The kit already names every field this attribution needs: row time keys `updated_at`/`created_at`/`claimed_at` first (`superleader/fleet_aging.py:34-35`), the 7 owner keys (`superleader/fleet_aging.py:38-39`), and `created_by` among the actor keys (`superleader/verify_gate.py:35-36,398`). The zero-open question itself is owned by `studies/git22-zero-open-seat-detector-1210.md` (2026-12-10), the pickup join by `studies/git40-burst-pickup-recovery-1210.md` (2026-12-10) and `studies/git26-pickup-starvation-detector-1210b.md` (2026-12-10). No prior study counts second rows per seat or attributes them to a filer; grep on 2026-12-11 over this clone for `reaccumulat`, `00:06:42`, `cycle48` found nothing (see Evidence boundary).
- DATA: measured on this clone at base `2804a73` on 2026-12-11. The census counts exist only in this row's brief (board relayed), not in any repo file: 11 seats x 2 rows = 22 row-holdings, 4 seats x 0, 15 named seats in all (arithmetic run 2026-12-11, `python3 -c`; the roster named in the brief is partial, so no fleet mean is claimed). The board database is absent from this clone (`.superleader/` is gitignored and missing), so no per-row `created_at`/`created_by` value for the 22 holdings can be read here. Every number below that comes from the brief is labelled brief-relayed; every number from this clone carries a file:line or a commit sha.
- PLAN: (1) state the evidence boundary before any attribution; (2) build the per-seat attribution table with the decisive field pattern for each filer class, leaving the filer cell unresolved where the clone holds no value — never inventing one; (3) rank the three filer hypotheses as testable predictions with stated priors; (4) score filing-spread rules and name the winner; (5) checker re-runs the brief CHECK, the freshness check and the full suite.
- DONE-10/10: file exists non-empty; brief CHECK grep count >= 5 dated lines; >=5 dated sources inside thresholds under `## Dated sources` (freshness check exit 0); evidence table carries row ids + at-times; each of the 11 two-row seats is addressed in the attribution table; ranked recipe scores >=3 options with a named winner and a first executable step; `git status --porcelain` shows only this file added (harness dirt in `opencode.json` restored before the check); full suite green with its last line quoted on the row note.

## Question

A seat "re-accumulates a second row" when its open-goal count goes from 1 to 2 (open = todo/open plus the claimed family, the vocabulary of `studies/git22-zero-open-seat-detector-1210.md:25`). The brief's census at 2026-12-11T00:06:42Z (row `t_26121100123236d260`) puts 11 seats at exactly 2 and the four seats whose rows had just landed (git4, git5, git9, git46) at 0. Three filer classes could have produced a second row:

1. **Leader fill wave** — a lead, refilling zero-open seats, filed a new row preset to that seat.
2. **Feeder/engine row** — a bulk feed or engine filing created the row (`created_by` = feeder/engine actor), assigned by `fits`/preset owner.
3. **Blocked-to-todo migration** — the row was filed long before; around 2026-12-11T00:00-00:06Z its status flipped from blocked to todo (the sibling allocation for git46 in this same brief), so no new filing happened at all — the *mover* is the flipper, the *filer* is whoever created the row originally.

The third class is why the question must separate filer from mover: for a migrated row, `created_by` names the original filer and only the status-flip note names the mover. Attributing a migrated second row to "the migration filer" from `created_by` alone would be a category error, and this study scores it separately.

## Evidence boundary (read before the tables)

- **In this clone: no census.** Grep on 2026-12-11 over `studies/`, `docs/`, `superleader/`, `tests/`, `tools/` for `00:06:42`, `cycle48`, `reaccumulat` and the 11-seat list returns no census file; `tools/` holds only `study_freshness_check.py`; `.superleader/` does not exist in this worktree. The clone's studies are all dated 2026-12-10 and predate the census.
- **From the brief only (labelled brief-relayed wherever used):** the 00:06:42Z census itself; the landing wave at 2026-12-11T00:06:22Z-00:06:36Z (five rows) and 2026-12-11T00:07:07Z-00:07:10Z (five rows) from the git5 sibling allocation; the migration window and the open-total accounting from the git46 sibling allocation. These are row-note facts relayed by the row that owns them, the same evidence form predecessors used for board notes (e.g. `tests/test_fill9_landing_recovery_1210.py:29-31,108-109`).
- **Consequence:** this study can attribute the *pattern* (which field combination decides each class, and which class a given timestamp pattern must belong to) and can rank predictions. It cannot honestly name the filer of any one of the 22 holdings, because the 22 row ids and their `created_at`/`created_by` values are not in this clone. The attribution table below therefore carries an explicit `UNRESOLVED from clone` cell per seat instead of a fabricated filer — the live replay in the recipe is the step that fills it.

## Evidence table

| # | Fact | Value | At-time / date | Source form |
|---|---|---|---|---|
| E1 | Seats holding 2 open rows at census | git7, git35, git36, git37, git38, git39, git40, git41, git47, git48, git50 (11 seats, 22 holdings) | 2026-12-11T00:06:42Z | Brief-relayed (this row, `t_26121100123236d260`) |
| E2 | Seats holding 0 at census | git4, git5, git9, git46 (4 seats) | 2026-12-11T00:06:42Z | Brief-relayed (this row) |
| E3 | First landing batch inside the census minute | 5 landings, 2026-12-11T00:06:22Z-00:06:36Z; census falls 6 s after the batch end | 2026-12-11T00:06:22Z | Brief-relayed (git5 sibling allocation) |
| E4 | Second landing batch after census | 5 landings, 2026-12-11T00:07:07Z-00:07:10Z (25 s after census) | 2026-12-11T00:07:07Z | Brief-relayed (git5 sibling allocation) |
| E5 | Blocked-to-todo migration window | 2026-12-11T00:00Z-00:06Z, immediately before the census; HELP-decisive open rows 11 at 2026-12-11T00:09:52Z vs 18 blocked at baseline | 2026-12-11T00:09:52Z | Brief-relayed (git46 sibling allocation) |
| E6 | Open-total accounting identity | open 51 -> 57 (+6) despite 10 landings, so gross inflow (new filings + status flips) over the window = 16 rows (derived: 6 + 10, run 2026-12-11) | window ending 2026-12-11T00:09:52Z | Brief-relayed inputs, arithmetic derived here |
| E7 | Named-roster arithmetic | 11x2 + 4x0 = 22 holdings over 15 named seats; named roster is partial (e.g. git45 appears in neither list), so no fleet mean is claimed | 2026-12-11T00:06:42Z | Derived here from E1+E2 |
| E8 | No census artefact in clone | 0 hits for `00:06:42`/`cycle48`/`reaccumulat` in the clone; no `.superleader/` board file | measured 2026-12-11 | Repo-measured (grep, this run) |
| E9 | Attribution fields the kit already reads | time keys incl. `created_at` (`superleader/fleet_aging.py:34-35`); 7 owner keys (`:38-39`); `created_by` actor key (`superleader/verify_gate.py:35-36,398`); `claimed_at` is read in three places and written by none (`studies/git26-pickup-starvation-detector-1210b.md:99-101`, 2026-12-10) | 2026-12-08 to 2026-12-10 | Repo-measured |

Timing already decides one thing: the census sits *between* the two landing batches (E3, E4). Whatever gave the 11 seats their second rows was already true at 00:06:42Z, before the second batch landed — so the second batch cannot explain E1, and any filing filed in reaction to the first batch had at most a 20 s window (00:06:22Z to 00:06:42Z) to exist. Rows filed after 00:06:42Z are excluded by the clock, not by opinion.

## Prior work read (in-tree, 2026-12-10 unless stated)

1. `studies/git22-zero-open-seat-detector-1210.md:17,25-34,61-78` (commit `e804506`, 2026-12-10) — owns the per-seat open count, the 8-variant claimed vocabulary vs `status`'s 2, and the 7-key owner union. This study reuses that count as the census definition; it does not re-litigate the detector.
2. `studies/git40-burst-pickup-recovery-1210.md:58-62` (commit `34b1237`, 2026-12-10) — detection is a join between supply (unowned open rows) and demand (idle seats). The 2-vs-0 census is that join read per seat; a seat at 2 while another is at 0 is the join failing in the small.
3. `studies/git26-pickup-starvation-detector-1210b.md:53-70,99-101` (commit `ad9017c`, 2026-12-10) — SEAT-starved and FLOW-imbalanced declarations; and the warning that `claimed_at` is read-never-written, so filed-to-claimed latency is not computable from kit data — attribution must use `created_at`, not claim time.
4. `studies/git31-queue-claim-latency-1210.md` (commit `f706bdc`, 2026-12-10) — per-seat fairness metrics (`starvation_count = 0`, seat CV <= 0.25 as named there); the census spread (11 seats at 2, 4 at 0) is a CV the lead can compute at filing time.
5. `studies/git23-open-goal-monitor-1210.md:39-46` (commit `42d31d2`, 2026-12-10) — the board-side >=50 open floor vs the seat-side count, kept apart. This study is seat-side only; E6's gross-inflow identity is the board-side accounting that bounds how many migration/flips could exist.
6. `superleader/queue.py:79-95` (commit `47ae785`, 2026-12-08) — `rank` orders unblocked rows by gain per cost, age tie-break; a blocked row is invisible to `rank` until its status flips, which is exactly the migration mechanism in class 3.
7. `superleader/status.py:405-426` (commit `1d90de8`, 2026-12-08) — `_has_work` counts only `open`/`claimed` and 4 owner keys: a census rebuilt on it alone manufactures false zeros (git22 finding 1-2), so the attribution replay must use the wide vocabulary.

## Attribution: the decision key, then per-seat cells

For any one holding, read the row's own fields live (the board, not this clone) and apply, in order:

| Step | Read | If true | Class |
|---|---|---|---|
| 1 | Status history: a blocked/HELP-decisive note before 2026-12-11T00:06:42Z and a flip to todo inside 2026-12-11T00:00Z-00:06Z | mover = migration; filer = original `created_by` (older than the window) | **C: blocked-to-todo migration** |
| 2 | `created_at` inside a leader fill wave and `created_by` = lead/fill actor, born todo preset to this seat | filed by the refill, not by a feed | **A: leader fill wave** |
| 3 | `created_at` at a feed time (`git log` Feed commits on main) and `created_by` = feeder/engine actor | bulk filing, seat chosen by `fits`/preset | **B: feeder/engine row** |
| 4 | None of the above timestamps fit | the row predates the window with no flip note | unresolved live — record, do not guess |

Per-seat cells (the second row of each seat is the row this key must classify; the first row is not in question):

| Seat | Held at 2026-12-11T00:06:42Z (E1) | Second-row filer | Decisive live fields |
|---|---|---|---|
| git7 | 2 | UNRESOLVED from clone (E8) | `created_at`, `created_by`, flip notes on its second row |
| git35 | 2 | UNRESOLVED from clone | same |
| git36 | 2 | UNRESOLVED from clone | same |
| git37 | 2 | UNRESOLVED from clone | same |
| git38 | 2 | UNRESOLVED from clone | same |
| git39 | 2 | UNRESOLVED from clone | same |
| git40 | 2 | UNRESOLVED from clone | same |
| git41 | 2 | UNRESOLVED from clone | same |
| git47 | 2 | UNRESOLVED from clone | same |
| git48 | 2 | UNRESOLVED from clone | same |
| git50 | 2 | UNRESOLVED from clone | same |

Zero-row seats git4, git5, git9, git46 (E2) need no attribution: their count fell to 0 because their rows landed in the first batch (E3, git5 sibling allocation), and this row itself (`t_26121100123236d260`, git9) is the refill that ends git9's zero — a fill-wave filing (class A) by construction, created after the census. That one attribution is decidable from the row id's own timestamp and allocation text, and it is the only one this clone decides.

## Ranked predictions (priors, stated before the live replay — not findings)

Ranked by what E3-E6 already constrain, to be falsified by the replay tally:

1. **C first — blocked-to-todo migration supplies the largest share of second rows.** Prior reasons: the flip window (E5) ends minutes before the census; E6 proves 16 gross inflows against only 11 second-row seats, so flips alone are numerically sufficient to explain every second row; and a flip needs no filing race inside the 20 s landing window. Falsifier: if fewer than half of the 11 second rows carry a pre-census blocked note with a 00:00-00:06Z flip, C drops below A.
2. **A second — leader fill waves filed some second rows by overshoot.** A fill wave that fires on a stale census (read before the first batch landed, acted on after) files to a seat that is no longer zero. Falsifier: no second row has `created_at` in a fill-wave cluster with a lead `created_by`.
3. **B third — feeder/engine rows preset to already-busy seats.** Bulk feeds file many rows at one timestamp; `fits` routing can land a second row on a seat holding one. Falsifier: no second row's `created_at` coincides with a Feed commit time on main.

## Findings

1. **The census timing excludes the obvious story.** E3+E4 put the census between landing batches; second rows caused by post-landing refills of the first batch had a 20 s window. Any attribution that starts from "the wave landed, then fills overshot" must show `created_at` inside that window or earlier — most candidate mechanisms predate the landings.
2. **Migration is numerically sufficient and temporally adjacent.** E6's 16 gross inflows vs 11 second-row seats (E1) means flips plus new filings together over-cover the seconds; no new filing is required to explain E1. Sufficiency is not attribution — the split is exactly what the replay measures.
3. **Filer and mover are different fields.** For class C, `created_by` will name an old filer while the status-flip note names the mover. Any tally keyed on `created_by` alone mis-files migrated rows under A or B. The decision key above tests the flip first for this reason.
4. **`claimed_at` cannot carry the attribution.** It is read in three modules and written by none (prior work 3), so a replay keyed on claim time would date second rows by when a seat noticed them, not when they were filed. `created_at` plus note timestamps are the only filing-time evidence the kit holds.
5. **A false-zero census manufactures false seconds.** On the 2-status/4-key vocabulary (`superleader/status.py:409,412`), seats holding only a running row or an alias-owned row read as 0, so a lead filling "zero" seats files a second row onto a seat already holding one. The 11-at-2 / 4-at-0 spread is the expected fingerprint of filing against a stale or narrow census — which is why the recipe fixes the census before the filing rule.
6. **Honest negatives.** (a) No row id, `created_at` or `created_by` value for the 22 holdings exists in this clone (E8), so no per-seat filer is claimed. (b) The named roster (15 seats) is partial — git45 and others are in neither list — so no fleet-wide mean, CV or share is computed. (c) E6's 16 is an accounting bound from brief-relayed totals, not a count of flips read from notes.

## Ranked recipe (filing-spread rules, scored; winner first)

Criteria (each 1-5, 5 best): **C1** spread correctness (zero seats filled before any second row) · **C2** attribution auditability (filer vs mover separable later) · **C3** cost (5 = leader-side practice, no new tool) · **C4** false-block safety (5 = never blocks a needed filing) · **C5** testability at the next census.

| Rank | Option | C1 | C2 | C3 | C4 | C5 | Total |
|---|---|---|---|---|---|---|---|
| 1 | **A. Census-before-file: recount per-seat open counts (wide vocabulary) immediately before filing; file to zero-count seats first in gain-per-cost order; record `created_at`/`created_by` class on the filing note** | 5 | 4 | 4 | 4 | 5 | **22** |
| 2 | B. Attribution stamp only: keep current filing order, but stamp every filing with its filer class and every flip with its mover | 2 | 5 | 5 | 5 | 3 | 20 |
| 3 | E. Freeze filings from first landing of a wave until a recount, then resume | 4 | 3 | 3 | 3 | 4 | 17 |
| 4 | C. Round-robin by seat order regardless of counts | 3 | 2 | 5 | 4 | 2 | 16 |
| 5 | D. Gain-per-cost order only, seat counts ignored | 2 | 1 | 5 | 5 | 2 | 15 |

**Winner: Option A (22/25), then B, then E.** A is the only option scoring 5 on spread correctness, and finding 5 is its evidence: the observed 2-vs-0 spread is what filing against a stale or narrow census produces. B ranks second because attribution without a spread rule leaves the next census just as uneven, better labelled. E is a blunt pause that also delays fills to genuinely zero seats (C4 = 3). C spreads by rotation but files blind to landings and migrations. D is connection-blind: `queue.rank` (`superleader/queue.py:79-89`) orders rows, never seats, so it cannot see a second row at all.

### Winner recipe (leader practice for the next fill wave; first step first)

1. **Recount before filing (the winner step).** At filing time, build per-seat open counts with the wide vocabulary — todo/open plus the 8 claimed variants, 7 owner keys — the git22 predicate, not `status._has_work` alone. File the next row only to a seat at 0 while any roster seat is at 0; gain-per-cost decides *which row*, the count decides *which seat class*.
2. **Stamp the filer class.** Each filing note carries its class (A leader fill / B feeder-engine) and, for flips, the mover distinct from `created_by` — so the next census replay (below) is a tally, not archaeology.
3. **Replay after the wave.** Extract the second rows of every seat at 2, classify with the decision key, and publish the tally against the ranked predictions above. A prediction is falsified by its own stated falsifier, not by narrative.

### Measurable check

- Live replay (next census): for the 11 seats at 2, the second row of each is classified A/B/C by the decision key from `created_at`/`created_by`/flip notes; the tally is published with row ids + at-times. Pass condition for the prediction ranking: C's share is the largest of the three classes, or the ranking is revised by the falsifiers stated above — either outcome is recorded, neither tuned after the fact.
- Spread check: at the first census after adopting A, no seat holds 2 while a roster seat holds 0 **for rows filed after adoption** (pre-existing seconds from migrations are excluded by their `created_at`).
- Fixture check for the counter: the git22 fixture (`studies/git22-zero-open-seat-detector-1210.md:66-78`, 2026-12-10) still returns its true zero set under the wide predicate and false zeros under `status._has_work` — the census A depends on is the wide one.

## Dated sources

Reference date 2026-12-11. Thresholds: tool/model/API sources after 2026-10-12 (60 days); method sources after 2024-12-11 (2 years); proven math flagged any age and not counted.

| # | Source | Date | Identifier | Age class |
|---|---|---|---|---|
| 1 | This row's brief census (11 seats at 2, 4 at 0; sibling landing/migration allocations) | 2026-12-11 | row `t_26121100123236d260`, at-time 2026-12-11T00:06:42Z | tool (board relay), within 60d |
| 2 | Zero-open seat detector study (per-seat count, wide vocabulary, fixture) | 2026-12-10 | commit `e804506`, `studies/git22-zero-open-seat-detector-1210.md` | tool, within 60d |
| 3 | Burst pickup recovery study (supply x demand join) | 2026-12-10 | commit `34b1237`, `studies/git40-burst-pickup-recovery-1210.md` | tool, within 60d |
| 4 | Pickup starvation detector study (`claimed_at` read-never-written) | 2026-12-10 | commit `ad9017c`, `studies/git26-pickup-starvation-detector-1210b.md` | tool, within 60d |
| 5 | Queue-claim latency and fairness study (per-seat fairness metrics) | 2026-12-10 | commit `f706bdc`, `studies/git31-queue-claim-latency-1210.md` | tool, within 60d |
| 6 | Open-goal monitor study (board floor vs seat count) | 2026-12-10 | commit `42d31d2`, `studies/git23-open-goal-monitor-1210.md` | tool, within 60d |
| 7 | Fleet row time/owner keys and actor keys the attribution reads | 2026-12-09 | commits `1b0bd68` (`superleader/fleet_aging.py:34-39`), `c319f69` (`superleader/verify_gate.py:35-36,398`) | tool, within 60d |
| 8 | Study-dating spec this file follows | 2026-12-10 | commit `1a4a4c6`, `tests/test_study_freshness_check.py:44-56`, `tools/study_freshness_check.py` | tool, within 60d |

In-threshold dated sources: 8 (rows 1-8).

## Check

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/seat-reaccumulation-1210.md` (must be >= 5).
- Freshness: `python3 tools/study_freshness_check.py studies/seat-reaccumulation-1210.md` (exit 0, reference 2026-12-11).
- Scope: `git status --porcelain` shows only `studies/seat-reaccumulation-1210.md` added.

## Row note

- File: `studies/seat-reaccumulation-1210.md` (new, only file changed on this row besides the harness-restored `opencode.json`).
- First executable step: Option A step 1 — recount per-seat open counts with the wide vocabulary immediately before the next filing, filing to zero-count seats first; then the live replay tally against the ranked predictions (C, then A, then B).
- CHECK output and suite result are quoted on the READY note for row `t_26121100123236d260`.
