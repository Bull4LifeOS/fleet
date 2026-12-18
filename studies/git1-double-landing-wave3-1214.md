# SL-GOAL study: git1 double landing, wave 3 (2026-12-14) — positions 4 and 10 of 11, 5 lands between

Slug: `git1-double-landing-wave3-1214` · Seat: git1 · This row: `t_261214091933ca317b` (SL-GOAL fill10 cycle385; allocation git1 double-landing-wave3) · Date: 2026-12-14

FILES: studies/git1-double-landing-wave3-1214.md (new; this file only)

Stand-down (`git status --porcelain` measured 2026-12-14 before this write): clean at HEAD `69a590d5a8df` after restoring the pre-existing harness `opencode.json` edit (1 line, present before this row's first edit, outside this brief); the target file was absent from the tree. Prior-round versions of this study rode on superseded bases (reset with their bases); this file is recreated on current HEAD `69a590d5a8df`, not rebased.

## STUDY note (FIRST-GO, 5 parts, written before the first body line)

- **ASKS:** One new file answering, with dated hub/git evidence and a ranked rule: in the wave-3 batch of 2026-12-14 (hub 09:16:11-23Z, tier B), seat git1 landed two rows — what are the mechanics (queue positions, intervening lands, clocks, squash proof) and the outcomes (first-try as far as the clone sees, patch-id equality, zero-open probe)? Deliverable: this file only — question, method (row sets + time fields, bands), results table (n + medians/rates), ranked recipe with deciding numbers, limits/unscanned scope, >=5 dated citations.
- **BEST:** Extend, do not rebuild. Wave-3 cohort definition, per-row table and seat counts are owned by `studies/git13-batch-evidence-signature-1214.md` (2026-12-14: 11 commits, git clock 2026-12-14T09:12:57Z-09:14:13Z, positions 2226-2236 at its freeze, git1 x2 the only double). The double-landing test shape (squash equivalence, intervening lands, two-clock discipline, ranked conclusion) is owned by `studies/git1-double-landing-1212.md` (2026-12-12: pair 26 s git / 28 s hub, 10 intervening, offset 179-182 s n=4) and before it `studies/same-seat-double-landing-1210.md` (2026-12-11: alternating order, seat-grouping refuted). Gap owned here: nobody has recomputed the wave-3 pair + patch-id legs on current HEAD, or priced the 88 s-wide hub-offset bound against the 51 s pair gap.
- **DATA:** Measured 2026-12-14 in this worktree at HEAD `69a590d5a8df` (first-parent 2271 commits, 0 merges), stdlib `datetime` over `git log` subjects/committer times, `git rev-list`, `git diff-tree`, and `git patch-id --stable` per branch tip vs landed squash. Hub batch window and the git1 pair hub stamps `09:16:23/07Z` are tier B from this row's brief (assignment unstated; `07Z` precedes the quoted batch-window start, so no per-row hub time is assigned); probe 2026-12-14T09:19:06Z zero-open for git1 is tier B from the brief. Per-row hub LANDED/READY seconds are not in this clone (`burst/supervisor.py:102-106` `notes_of` drops the event `at`), so hub order inside the batch is NIC. Row-id filing decode (first 12 digits YYMMDDHHMMSS) is tier D.
- **PLAN:** (1) stand-down above; (2) fix the wave-3 cohort by git-clock window and verify the git1 pair positions/ancestry/intervening set; (3) count gaps, filed ages, branch-tip->landed gaps, patch-id legs per row; (4) bound the hub-vs-git offset from window edges only; (5) reconcile against the 2026-12-12 and 2026-12-11 predecessors; (6) ranked recipe by deciding numbers; (7) brief CHECK + freshness + full suite via checker; (8) commit only this file by explicit path.
- **DONE-10/10:** file exists non-empty; brief CHECK dated-count >= 5; question/method/results/ranked-recipe/limits all present with named row ids and timestamps; `git status` shows only this study file; full suite green.

Note on form: the kit preamble names `tools/test_study_door.py` as the FIRST-GO check; that path does not exist in this clone (`tools/` contains only `study_freshness_check.py`, measured 2026-12-14). The house substitute used here and by the sibling 1214 studies is this embedded STUDY note plus the brief CHECK and the freshness tool; no door pass is claimed.

## Question

When one seat lands two rows in one burst-lander batch — git1, rows `t_261214075252c92b7d` and `t_261214075233e6e4d4`, in the wave-3 batch of 2026-12-14 — are the two landings adjacent (seat-grouped) or interleaved, how far apart are they on each clock, what does each landed sha prove about the branch tip it replaced, and which single reporting rule stops the next double landing from being misread as "landed together"?

## Method

Row sets and time fields (all UTC; tier M = measured in-clone git, tier B = brief/hub relayed, tier D = row-id decode, tier NIC = not in clone):

- **Freeze (tier M):** HEAD `69a590d5a8df` (first-parent 2271 commits, 0 merges, measured 2026-12-14). All git counts are recomputed at this freeze; the wave-3 cohort is inside it.
- **Wave-3 cohort W3 (tier M, primary):** the 11 HEAD-lineage commits with committer time 2026-12-14T09:12:57Z-09:14:13Z (span 76 s). This reproduces the cohort in `studies/git13-batch-evidence-signature-1214.md` (2026-12-14) exactly: 11 rows, 10 seats, git1 x2 the only seat with 2 rows. Seat/row join from the subject pattern `(burst agent gitN, row t_...)`.
- **Git1 pair (tier M):** cohort positions 4 and 10 (1-indexed within the 11). Order/ancestry by `git merge-base --is-ancestor` and `git rev-list --count A..B`; intervening lands = the cohort rows between them.
- **Squash proof (tier M):** per row, `git patch-id --stable` of the branch tip (the single `--all` commit naming the row besides the landed squash) vs the landed commit; single-parent and one-file shape from `git rev-list --parents` + `git diff-tree`. Where the tip is absent or the landed form differs, that is reported as its own band, never pooled into the equality rate.
- **Hub leg (tier B/NIC):** batch hub window 2026-12-14T09:16:11Z-09:16:23Z (12 s, proofs PASS) and the brief's pair stamps `09:16:23/07Z` are tier B; per-row hub seconds are NIC (`burst/supervisor.py:102-106` drops event `at`; `superleader/ready_note.py:107-130` parses the LANDED sha but notes never reach git). The hub-vs-git offset is therefore bounded from window edges only, never assigned per row.
- **Queue mechanism (tier M read):** `superleader/landing_queue.py` re-read 2026-12-14 — `enqueue` at `:371`, dequeue `pop(0)` at `:480`; a grep for `enqueued_at` over `superleader/` returns 0 hits (measured 2026-12-14).
- **Comparators (tier M/B predecessors):** `studies/git1-double-landing-1212.md` (2026-12-12 pair: 26 s git, 10 intervening, hub offset 179-182 s n=4) and `studies/same-seat-double-landing-1210.md` (2026-12-11: alternating same-seat order). Filed->commit ages are tier D decode to tier M committer.
- **Bands:** pair vs cohort; filed cohort (07:52Z fill batch n=9 incl. both git1 rows; 08:35Z n=2); patch-id legs (equal / form-converted / tip-absent). Every rate states its denominator; a band with n < 5 is a point, never a headline.

## Results

### The pair in main order: positions 4 and 10, 5 lands between (tier M, freeze HEAD `69a590d5a8df`, 2026-12-14)

| Pos (of 11) | Git commit (UTC) | Seat | Row | Filed (D) | Age at commit (min) | Files | Form |
|---:|---|---|---|---|---:|---:|---|
| 4 (A) | 09:13:16Z `c5af3297c674` | git1 | t_261214075252c92b7d | 07:52:52Z | 80.4 | 1 | plan brief (SL-PLAN round 50) |
| 10 (B) | 09:14:07Z `f57c2ba7aa14` | git1 | t_261214075233e6e4d4 | 07:52:33Z | 81.6 | 1 | kit ref (SL-A C12) |

- `git merge-base --is-ancestor A B` = yes; `git rev-list --count A..B` = 6, so exactly **5 landed commits sit between the pair**: git4 `2d772dfba570`, git9 `6dd546ed8f7c`, git7 `01e42bbc7297`, git5 `eb33780ee3b8`, git14 `25e435d41c97` (all 2026-12-14, tier M).
- Pair gap on the git clock: 09:13:16Z -> 09:14:07Z = **51 s**. Cohort inter-land gaps (n=10): median 6 s, range 3-24 s, span 76 s — the pair gap is **8.5x the median inter-land gap**.
- The pair crosses source types: A is an SL-PLAN round-50 plan brief (`docs/next_rows/G-c14-held-count-only.md`), B is an SL-A C12 kit rule (`skills/superleader/references/cost-routing.md`). Same seat is the only thing the two rows share, as in the 2026-12-12 pair (E2/F2 there).
- Both rows are 07:52Z-filed: ages 80.4 and 81.6 min (tier D->M). Cohort filed->commit median 80.5 min (n=11, range 39.0-81.6); the 07:52Z band median is 80.6 min (n=9) — both git1 rows sit inside their filed band, neither is an outlier.

### Cohort seat counts: git1 is the only double (tier M)

| Reading | n |
|---|---|
| Wave-3 rows | 11 |
| Distinct seats | 10 (git1,3,4,5,6,7,8,9,14,16) |
| Seats with 2 rows in batch | 1 (git1, 2/11 = 18.2% of rows) |
| Seats with 1 row | 9 |
| Adjacent same-seat pairs in cohort order | 0 |

Cohort order (tier M): git6, git8, git3, **git1 (A)**, git4, git9, git7, git5, git14, **git1 (B)**, git16. Whether any non-batch seat doubled outside this window is unscanned (Limits).

### Squash proof per row: patch-id equality, with named exceptions (tier M)

Branch tips present in `--all` for 10/11 rows (each row named in exactly 2 commits: tip + landed squash; git9's row in 1 — the landed squash only).

| Leg | git1 A `t_261214075252c92b7d` | git1 B `t_261214075233e6e4d4` | Cohort (n=11) |
|---|---|---|---|
| Branch tip | `afe8670aa379` 2026-12-14T08:59:57Z | `60999b926161` 2026-12-14T09:06:55Z | 10/11 tips present |
| Landed squash | `c5af3297c674` 2026-12-14T09:13:16Z | `f57c2ba7aa14` 2026-12-14T09:14:07Z | 11/11 single-parent, 1 file (git7: 2 plan briefs) |
| Patch-id equal (tip == landed) | yes (`4afcb2d8004bd180`) | yes (`4ad7c4b08967dfec`) | 9/11 equal incl. both git1 |
| Tip committer -> landed committer | 199 s | 432 s | — |

Named exceptions, not pooled: git16 `t_261214083504254d00` — tip `f4a0faaf5b99` (2026-12-14T08:46:24Z) carries `studies/git16-blocked-seat-workload-1214.md`, landed `5a86dc7231a7` carries the test carrier `tests/test_git16_blocked_seat_workload_1214.py` (the round-form conversion measured in `studies/git13-batch-evidence-signature-1214.md`, 2026-12-14), so patch-ids differ by form, not by content corruption. git9 `t_261214075251352121` — no branch tip in `--all`, squash proof unscanned.

Outcomes for the pair (tier M + tier B probe): both are single-parent one-file squashes naming seat+row in the subject; no commit after either landing names either row in `--all` at freeze HEAD `69a590d5a8df` (each row appears in exactly its tip + squash), so no in-clone FIX follows either landing; the brief's probe at 2026-12-14T09:19:06Z lists git1 zero-open (tier B). Branch-tip committer times are agent commit times, not READY note times — the 199 s / 432 s gaps above are tip->landed git gaps, and READY->LANDED latency remains bounded below by the hub offset, not measured (Limits).

### Two clocks: the hub offset bound is wider than the pair gap (tier B window vs tier M git)

Hub window 2026-12-14T09:16:11Z-09:16:23Z (tier B) minus git committer range 2026-12-14T09:12:57Z-09:14:13Z (tier M), edge-to-edge: offset in **[118, 206] s, width 88 s** (window-midpoint arithmetic 162 s). The brief's pair stamps `09:16:23/07Z` (tier B, assignment unstated) cannot be assigned per row: `07Z` precedes the quoted window start if same-minute, and per-row hub seconds are NIC. The honest statement is the bound, and the bound (88 s wide) is wider than the 51 s pair gap — per-row hub order inside this batch cannot be recovered from the window, only git order (positions 4 and 10) is measured.

Replication against predecessors (all tier M unless noted): 2026-12-12 pair — 26 s git gap, 10 intervening lands, measured hub offset 179-182 s (n=4, brief-quoted pair+endpoint times); 2026-12-11 pair — alternating same-seat order (git47/git7 interleaved). Three waves, three doubles measured, **zero adjacent pairs**: seat-grouping is refuted in every wave where positions are visible, most strongly here (5 intervening lands inside a 51 s wall gap).

### Latency / band table (medians; clocks never pooled)

| Band | n | Median filed->commit (min) | Range (min) | Median inter-land gap (s) |
|---|---:|---:|---:|---|
| git1 pair (A+B) | 2 | 81.0 (point pair) | 80.4-81.6 | pair gap 51 (8.5x cohort median) |
| W3 07:52Z-filed (incl. both git1) | 9 | 80.6 | 80.2-81.6 | — |
| W3 08:35Z-filed | 2 | 39.1 (point pair) | 39.0-39.1 | — |
| W3 all | 11 | 80.5 | 39.0-81.6 | 6 (range 3-24, span 76 s) |

## Findings

1. **Not adjacent, again — now the third wave in a row.** Positions 4 and 10 of 11, 5 other seats' lands between, pair gap 51 s git = 8.5x the cohort median gap (6 s, n=10). If the lander grouped by seat, B would follow A directly. It does not (replication: 2026-12-12, 10 between; 2026-12-11, alternating).
2. **Wall seconds lie about adjacency.** 51 s apart reads as "landed together"; positions say otherwise. The 2026-12-12 pair was worse (26 s, 10 between). Any double-landing claim that quotes seconds without positions/intervening count is mismeasured in both directions.
3. **Both git1 squashes are patch-id-equal to their branch tips** (2/2; cohort 9/11 equal, 1 form-converted git16 md->py, 1 tip-absent git9). The landed sha proves the branch content for the pair; the cohort exceptions are a form leg and an absent-tip leg, not corruption.
4. **The pair crosses source waves** (SL-PLAN plan brief + SL-A kit rule), filed 19 s apart in the same 07:52Z batch, ages 80.4/81.6 min — inside their filed band (median 80.6, n=9). "Same seat" is a queue coincidence, not a batch: per-seat counts that assume one source/release per seat mislabel this pair.
5. **The hub clock cannot order this pair from repo evidence.** Offset bound [118, 206] s is 88 s wide vs a 51 s pair gap; per-row hub seconds are NIC, and the brief's `09:16:23/07Z` stamps are unassigned (07Z precedes the quoted window). Git order is the only measured order; FIFO position fits it trivially, READY-age remains confounded.
6. **No seat key exists in the queue to group by.** Re-read 2026-12-14: dequeue is `pop(0)` (`superleader/landing_queue.py:480`), no `enqueued_at` anywhere in `superleader/` (0 hits). The mechanism that would make grouping or READY-age ordering even expressible is unshipped — unchanged since the 2026-12-11 predecessor ranked it first.

## Ranked recipe (first = do first; deciding numbers)

| Rank | Rule | Deciding numbers |
|---|---|---|
| 1 (WINNER) | **Report every double landing by queue position, never by wall seconds: positions, intervening count, rows-per-seat, and each clock's span named separately.** Retro/checker line per batch: `rows n, seats n, doubles (seat: positions, between k), git span, hub span (tier labeled)`. | This pair: 51 s git apart but positions 4/10 with 5 between; 2026-12-12 pair: 26 s, 10 between; 2026-12-11: alternating. Seconds-only reporting mislabels all three; position reporting mislabels none. |
| 2 | **Treat same-seat rows as independent queue items — no seat grouping, affinity or priority in land order.** | 0 adjacent same-seat pairs in 3 measured waves (2026-12-11 alternating; 2026-12-12 10-between; 2026-12-14 wave-3 5-between). Queue code carries no seat key (`pop(0)`, `superleader/landing_queue.py:480`, read 2026-12-14). |
| 3 | **Stamp `enqueued_at` + snapshot position at enqueue, and log one line per landing (row, landed sha, position); log only, no reorder — then score FIFO vs READY-age inversions on the next double wave.** | Still untestable today: 0 `enqueued_at` hits in `superleader/` (2026-12-14); hub offset bound 88 s wide ([118,206] s) vs 51 s pair gap, so even the observed order has no per-row hub clock to test against. |
| 4 | **Verify each landed sha by patch-id vs its branch tip where the tip exists, and report exceptions by form leg (equal / form-converted / tip-absent) — never one pooled rate.** | git1 pair 2/2 equal; cohort 9/11 equal, git16 form-converted (md tip -> py carrier), git9 tip-absent. A pooled "9/11" reads as 2 failures; the split reads as 0 corruptions. |
| 5 (REJECTED) | **Seat-grouped landing (land a seat's rows adjacently) and any pooled hub-offset constant.** | Grouping: refuted 3/3 waves above. Pooled offset: 179-182 s (2026-12-12, n=4), [118,206] s bound (2026-12-14 wave-3), 107-141 s (overnight wave, via 2026-12-12 predecessor) — wave-specific, and this wave's bound is wider than the pair gap it would be applied to. |

Winner: rule 1. It costs one reporting line and removes the misreading measured in all three waves (seconds-as-simultaneity), while rule 3 remains the builder step that makes the order *predictor* decidable. Rule 4 is zero-cost on legs already near-perfect for the pair (2/2).

Measurable check for the winner (DONE WHEN for its follow-up): at the next wave freeze, the retro output prints per batch: row-bound n, distinct seats, doubles with positions + intervening counts, git-clock span and hub-window span each tier-labeled; a recomputation from git at that HEAD reproduces every position exactly (as positions 4/10 and the 5 intervening shas reproduce here at HEAD `69a590d5a8df`, 2026-12-14).

## Limits / unscanned scope

- **Hub per-row seconds unscanned.** No board DB and no network in this clone; per-row LANDED/READY stamps for the 11 wave-3 rows cannot be read here (`burst/supervisor.py:102-106` drops event `at` at export). The brief's pair stamps `09:16:23/07Z` are tier B with unstated assignment, and `07Z` precedes the quoted batch-window start — reported as-is, never assigned or interpolated. READY->LANDED latency is bounded below by the [118,206] s offset bound, not measured.
- **Doubles outside the batch window unscanned.** Seat counts (git1 x2 the only double, 1/10 seats) cover only the 11 commits in the git-clock window 2026-12-14T09:12:57Z-09:14:13Z. A seat doubling just outside the window, or in the 09:11:45-52Z pulse-release cases (sibling allocation git7), is not counted here.
- **Patch-id legs cover tips present in `--all` at freeze.** git9's tip is absent (squash proof unscanned); git16's landed form (test carrier) differs from its tip form (study md), so its inequality measures form conversion. Branch-local FIX rounds that left no `--all` trace are invisible; "no later row-naming commit" is freeze-bound at HEAD `69a590d5a8df` (2026-12-14).
- **Filed ages are tier D.** Row-id decode gives filing seconds to the row-id generation instant; the 07:52Z band split is corroborated by the sibling briefs (2026-12-14) but per-row decode is not hub-verified in-clone.
- **Small n.** The pair is n=2 rows / 1 double seat; cohort n=11. Rates are points, not headlines — the strength of the verdict is the joint reading with the 2026-12-11 and 2026-12-12 predecessors (3 waves, 0 adjacent pairs).
- **Single batch.** Medians/gaps describe 2026-12-14 wave-3; the portable items are the position-reporting rule, the independent-rows rule, and the form-split patch-id legs, not the 51 s / 6 s numbers.

## Sources (dated; reference date 2026-12-14)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's brief (fill10 cycle385, allocation git1 double-landing-wave3): git1 landed 2 rows 09:16:23/07Z in the 09:16:11-23Z batch, proofs PASS; probe 2026-12-14T09:19:06Z git1 zero-open | 2026-12-14 | tool (row brief) | Hub window, pair stamps (unassigned), zero-open outcome |
| S2 | `git log`/`rev-list`/`diff-tree`/`patch-id` recomputed this run at HEAD `69a590d5a8df` (2271 first-parent commits, 0 merges; W3 11 commits 09:12:57-09:14:13Z; pair positions 4/10, `A..B`=6, gaps median 6 s range 3-24 s; patch-id equal 9/11 incl. both git1, git16 form-converted md->py, git9 tip-absent) | 2026-12-14 | tool (git measurement) | All tier-M counts, legs, medians |
| S3 | `studies/git13-batch-evidence-signature-1214.md:31-32,94-106` (wave-3 cohort definition, 11-row table, git1 pair rows/files, hub window tier B) | 2026-12-14 | tool (git measurement) | Cohort reproduction, per-row table cross-check |
| S4 | `studies/git1-double-landing-1212.md:1-3,152-195,252-290` (2026-12-12 pair: 26 s git / 28 s hub, 10 intervening, offset 179-182 s n=4; ranked winner = stamp `enqueued_at` + landing log) | 2026-12-12 | method | Predecessor pair, replication band |
| S5 | `studies/same-seat-double-landing-1210.md` (2026-12-11: alternating same-seat order, seat-grouping refuted in strict form, FIFO fits trivially) | 2026-12-11 | method | First predecessor wave |
| S6 | `superleader/landing_queue.py:371,480` (`enqueue`, `pop(0)` dequeue) and 0 `enqueued_at` hits over `superleader/`, re-read this run | 2026-12-14 | tool | Queue has no seat key / no stamp (Findings 6, recipe 2-3) |
| S7 | `superleader/ready_note.py:107-130` (`parse` LANDED sha) and `burst/supervisor.py:102-106` (`notes_of` drops event `at`), read this run | 2026-12-14 | tool | Hub per-row leg NIC evidence |
| S8 | `tests/test_git16_blocked_plus_landed_wave3_1214.py` + git16 landed `5a86dc7231a7` (2026-12-14T09:14:13Z) vs tip `f4a0faaf5b99` (2026-12-14T08:46:24Z): md tip -> py carrier form conversion | 2026-12-14 | tool (git measurement) | Patch-id exception leg, named not pooled |

Dated tally: S1-S8 = 8 dated sources, all 2026-12-11 to 2026-12-14, inside the 60-day tool threshold at reference date 2026-12-14 (proven predecessors S4/S5 are methods, inside 2 years).

## CHECK

Brief CHECK: `test -f studies/git1-double-landing-wave3-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git1-double-landing-wave3-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git1-double-landing-wave3-1214.md --today 2026-12-14` (expect exit 0, no STALE line).

Scope: this row's committed diff is only `studies/git1-double-landing-wave3-1214.md`; the harness `opencode.json` edit is restored and never staged.

## FILES

studies/git1-double-landing-wave3-1214.md (new, this file only)
