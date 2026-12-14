# SL-GOAL study: post-land refill source/timing after the 2026-12-14 10:15Z landings — probe-coupled filing in 27 s, engine Feed cadence median 1 795.5 s (git2, fill4 cycle392)

Slug: `git2-post-land-refill-source-wave-1214`. Seat: git2. Row: t_2612141022257c61cc. Cycle: 392 fill4. Study date: 2026-12-14.

FILES: studies/git2-post-land-refill-source-wave-1214.md (new, this file only)

## STUDY note (FIRST-GO, written before the first edit on this row)

- ASKS: `post-land-refill-source-wave` — after the four seats emptied at the zero-open probe on 2026-12-14T10:21:58Z (their rows landed git at 2026-12-14T10:15:54Z–10:16:02Z), refill source/timing: engine Feed vs leader post-probe census, lag measured; gap-only against the git25 in-flight refill study (wave-5 slice only, cite it, do not re-derive it). Deliverable is one new file `studies/git2-post-land-refill-source-wave-1214.md`; no engine/bot code, no other study touched.
- BEST: reuse-after-audit. The refill-lag decomposition (final spell to probe, probe to filing) is owned by `tests/test_git38_zero_seat_refill_lag_1214.py` (cycle372, 2026-12-14) and `tests/test_git48_landed_seat_refill_lag_1214.py` (cycle382, 2026-12-14); the filer-attribution key (`created_at`/`created_by` classes A/B/C) is owned by `studies/seat-reaccumulation-1210.md` (2026-12-11); the wave-cohort re-baseline lesson is owned by `tests/test_git25_backlog_clear_rate_1214.py` (2026-12-14). Gap owned here: no prior study prices the 2026-12-14T10:15:54Z–10:16:02Z four-seat landing window, the 2026-12-14T10:21:58Z probe, or the wave-5 refill filings that follow them.
- DATA: measured 2026-12-14 in this checkout from `git log` on `origin/main` (committer stamps converted to UTC, tier M) and row-id prefix decodes `t_YYMMDDHHMMSS` = filed second UTC (tier D, method of `studies/git13-claim-latency-scoreband-1214.md`, 2026-12-14). Hub facts (landing window 2026-12-14T10:15:54Z–10:16:02Z, probe 2026-12-14T10:21:58Z, 4/4 seats allocated refill rows) are brief-stated, tier B, labelled wherever used. Hub per-row claim/SEEN/READY/LANDED seconds and `created_by` are not in this clone (`burst/supervisor.py:102-106` drops note `at`; `studies/seat-reaccumulation-1210.md:9-11,63-65`, 2026-12-11) — per-row filer is therefore reported as ranked pattern, never as clone-proven fact.
- PLAN: (1) read prior work named below; (2) define trigger/refill/precedent row sets + lag bands; (3) compute filed-to-commit and filed-to-LANDED brackets for the 4 landed rows, landing-to-probe and probe-to-filing legs for the refill slice, and the 2026-12-14 engine `Feed:` gap distribution from committer stamps; (4) rank leader-census vs engine-Feed source by deciding numbers, stating the NIC cell honestly; (5) state limits/unscanned scope; (6) checker runs the brief CHECK and the full suite.
- DONE-10/10: file exists; >=5 dated citations; results table with n + medians/rates per band; ranked recipe with named winner + deciding numbers; limits/unscanned stated incl. git25 gap-only; `git status` shows only this file (pre-existing harness edit to `opencode.json` restored before commit); full suite green.

## Question

Four seats (git41 row t_261214085327f928b9, git16 row t_2612140919480f6366, git2 row t_2612140853071cbe0f, git46 row t_261214085330401fab) landed git inside 8 s on 2026-12-14T10:15:54Z–10:16:02Z (brief, tier B; proofs PASS). At the next zero-open probe, 2026-12-14T10:21:58Z, all four seats were empty (brief allocation, tier B) and each was allocated a replacement study row in fill4 cycle392. This row (git2, t_2612141022257c61cc) decodes to filed 2026-12-14T10:22:25Z — 27 s after that probe.

So: which source refilled the emptied seats — a leader post-probe census batch, or the periodic engine `Feed:` — how long did each leg take (landing → probe → filing), and what should the refill rule be so the next emptied seat is refilled by the fast leg, not the slow one?

Scope is gap-only against git25: `tests/test_git25_backlog_clear_rate_1214.py` (2026-12-14) owns the wave-drain/refill-cohort decomposition for the earlier 2026-12-14 waves. This study re-derives none of it; it prices only the wave-5 slice (2026-12-14T10:15:54Z → 2026-12-14T10:22:25Z) and the engine cadence that day.

## Prior work read (named, read 2026-12-14 before writing)

1. `tests/test_git48_landed_seat_refill_lag_1214.py:307-328` (cycle382, 2026-12-14) — probe → filing 46 s (n=1, t_261214084349bcf052 after probe 2026-12-14T08:43:03Z); engine `Feed:` gaps on 2026-12-14 median 1 795.5 s, range 901–2 716 s in its window. Reused for the probe-coupled band and Feed-cadence band.
2. `tests/test_git38_zero_seat_refill_lag_1214.py:237-248` (cycle372, 2026-12-14) — probe → filing 83 s (n=1, t_261214065720e96931 after probe 2026-12-14T06:55:57Z); median final spell to probe 7 122 s (n=42). Reused for the same decomposition and its precedent cell.
3. `studies/seat-reaccumulation-1210.md:63-65,98,109` (2026-12-11) — filer classes: A leader fill wave (`created_at` in fill wave + lead `created_by`), B feeder/engine (`created_at` at a `Feed:` commit + feeder `created_by`), C migration; winner = census-before-file. Reused as the source-attribution key (its C-class warning: filer ≠ mover).
4. `tests/test_git25_backlog_clear_rate_1214.py:202-207,246-247,279` (2026-12-14) — batches 4–7 are round-48 refill rows filed 2026-12-14T05:23:01Z after the wave, not slow drain; re-baseline the denominator per filed cohort. Reused gap-only: wave-5 landings must not be read as refill rows draining.
5. `studies/zero-seat-recovery-1210.md` (2026-12-12) — zero duration set by refill-wave cadence; event-triggered census-before-file scored 4.70 vs periodic wave 3.95. Reused for the ranked recipe shape.
6. `studies/git13-claim-latency-scoreband-1214.md:49-57` (2026-12-14) — row-id filed-time parsing (`t_2612140010458214fa` = filed 2026-12-14T00:10:45Z). Reused for tier-D filed stamps.
7. `burst/supervisor.py:102-106` (re-read 2026-12-14) — `notes_of` keeps only `{by, note}`, drops event `at`. Reused for the hub-seconds NIC boundary.

## Method

Row sets (all 2026-12-14, UTC):

- **Set A — trigger landings (n=4)** layered: git41 t_261214085327f928b9, git16 t_2612140919480f6366, git2 t_2612140853071cbe0f, git46 t_261214085330401fab. Filed stamps tier D (id prefix), commit stamps tier M (`git log origin/main`, committer date → UTC), hub LANDED tier B (brief window 2026-12-14T10:15:54Z–10:16:02Z; per-seat order inside the 8 s window unassigned — reported as brackets, never pooled across clocks).
- **Set B — wave-5 refill filings**: brief allocation states 4/4 emptied seats received a fill4-cycle392 row (git2 this row, git16/git41/git46 companions, tier B). In-clone measurable filing stamps: n=1 — this row only (t_2612141022257c61cc = filed 2026-12-14T10:22:25Z, tier D). Sibling worktrees on this runner were listed 2026-12-14: the only `t_26121410*` directory is this row's, so the other three filing seconds are NIC in-clone and are never invented.
- **Set C — precedents (dated, not re-measured)**: probe → filing exact cells 83 s (cycle372, 2026-12-14T06:55:57Z probe, `tests/test_git38_zero_seat_refill_lag_1214.py:241`), 46 s (cycle382, 2026-12-14T08:43:03Z probe, `tests/test_git48_landed_seat_refill_lag_1214.py:312`); engine `Feed:` committer stamps on `origin/main` for 2026-12-14, re-measured here (tier M).

Time fields: `filed_at` (tier D), `commit_at` (tier M), hub `LANDED_at` (tier B, window only), probe instant (tier B, 2026-12-14T10:21:58Z; precedents tier B in their carriers). Legs: filed→commit (M clock), filed→LANDED (D→B bracket), commit→LANDED (M→B bracket), landing→probe and probe→filing (B→B / B→D).

Bands (named before computing):

| Band | Definition | Reading |
|---|---|---|
| Probe-coupled | probe → filing < 120 s | filing executed by whoever ran the probe |
| Landing-cluster → probe | window end → probe < 600 s | probe phase lag after a landing cluster |
| Engine-cadence | consecutive `Feed:` gaps, 2026-12-14 | periodic feeder clock, unrelated to probes |

Censoring: Set B filings for git16/git41/git46 are right-censored in-clone (allocated per brief, stamps NIC) — coverage is reported as brief 4/4 with measurable 1/4, never as 1/4 filed.

## Results

### R1 — The trigger batch (Set A, n=4, measured 2026-12-14)

| Seat / row | Filed (D) | Commit (M) | Filed→commit (s) | Filed→LANDED bracket, window 10:15:54–16:02Z (s) | Commit→LANDED bracket (s) |
|---|---|---|---:|---:|---:|
| git2 t_2612140853071cbe0f | 2026-12-14T08:53:07Z | 2026-12-14T10:13:17Z (cc3b768) | 4 810 | 4 967–4 975 | 157–165 |
| git41 t_261214085327f928b9 | 2026-12-14T08:53:27Z | 2026-12-14T10:13:01Z (81d7642) | 4 774 | 4 947–4 955 | 173–181 |
| git46 t_261214085330401fab | 2026-12-14T08:53:30Z | 2026-12-14T10:13:35Z (69a590d) | 4 805 | 4 944–4 952 | 139–147 |
| git16 t_2612140919480f6366 | 2026-12-14T09:19:48Z | 2026-12-14T10:13:05Z (81c9d9e) | 3 197 | 3 366–3 374 | 169–177 |
| **Median (n=4)** | — | — | **4 789.5** | **4 949.5** (midpoints 3 370–4 971) | **139–181 overall** |

Commit→LANDED brackets (139–181 s) sit in the precedent band 115–121 s (`studies/git8-prefill-row-outcomes-1214.md:81-84`, 2026-12-14) widened by the unassigned 8 s window — the two clocks are close but never pooled below.

### R2 — The refill slice (Set B): landing → probe → filing

| Leg | n | Value (s) | Tier / source |
|---|---:|---:|---|
| Landing window span | 4 | 8 | B (2026-12-14T10:15:54Z–10:16:02Z, brief) |
| Window end → probe 2026-12-14T10:21:58Z | 4 (bracket 356–364) | 356 | B→B |
| Seat-seconds emptied→probe | 4 | ≈1 440 (23.7–24.3 seat-min) | B, arithmetic |
| Probe → this filing 2026-12-14T10:22:25Z | 1 measurable | **27** | B→D (t_2612141022257c61cc) |
| Window start → this filing | 1 measurable | 391 | B→D |
| Window end → this filing | 1 measurable | 383 | B→D |
| Seats allocated a refill row | 4/4 brief; 1/4 measurable in-clone | 100% brief / 25% measurable | B / (team probe 2026-12-14T10:21:58Z; sibling list 2026-12-14) |

Decomposition: of the 383 s from window-end to this filing, 356 s (92.9%) is landing→probe phase and 27 s (7.1%) is probe→filing execution. Same shape as the precedents: cycle372 filed in 83 s after its probe while the median final spell to that probe was 7 122 s (n=42, 2026-12-14, `tests/test_git38_zero_seat_refill_lag_1214.py:215-221`); cycle382 filed in 46 s (`tests/test_git48_landed_seat_refill_lag_1214.py:312`, 2026-12-14).

Probe-coupled precedent pool, exact cells only: 83 s (n=1, 2026-12-14T06:55:57Z probe), 46 s (n=1, 2026-12-14T08:43:03Z probe), 27 s (n=1, 2026-12-14T10:21:58Z probe) — median 46 s, range 27–83 s, all three inside the <120 s probe-coupled band.

### R3 — Engine cadence that day (Set C, tier M, re-measured 2026-12-14)

`Feed:` committer stamps on `origin/main`, 2026-12-14 UTC (n=11 stamps, n=10 gaps):

04:09:01Z, 04:52:59Z, 05:22:50Z, 06:07:41Z, 06:22:42Z, 06:37:44Z, 07:07:28Z, 07:52:44Z, 08:22:44Z, 09:23:26Z, 09:52:41Z (last: `201e8ad`, "0 planned briefs filed, 1 dropped").

Gaps (s): 2 638, 1 791, 2 691, 901, 902, 1 784, 2 716, 1 800, 3 642, 1 755 — **median 1 795.5 s (≈29.9 min), range 901–3 642 s (15.0–60.7 min), n=10**. This matches the cycle382 window read (median 1 795.5 s, `tests/test_git48_landed_seat_refill_lag_1214.py:323-328`, 2026-12-14) on a longer stamp list.

Two consequences for source attribution:

- The last engine feed before the wave fired at 2026-12-14T09:52:41Z, 1 393 s before the landing window opened and 1 757 s before the probe — and filed 0 briefs (1 dropped). No engine filing is visible in-clone for this slice.
- A hypothetical engine filing at this row's filed second (2026-12-14T10:22:25Z) would sit 1 784 s after that last feed — inside the cadence band, near its median. **Gap timing alone therefore does not exclude the engine.** The deciding evidence is the probe coupling: a feed filing would have to land within 27 s after the probe by phase coincidence — ≈27/1 795.5 ≈ 1.5% of a median feed cycle — whereas a post-probe census filing predicts seconds-scale lag by construction (precedent cells 27–83 s, R2).

### R4 — Source verdict (pattern-ranked, per-row filer NIC in-clone)

| Candidate source | Prediction | Observed 2026-12-14 | Fit |
|---|---|---|---|
| Leader post-probe census batch | filing seconds after probe; 4 seats batched at one probe | probe→filing 27 s (n=1 measurable); 4/4 seats allocated at the 2026-12-14T10:21:58Z probe (brief) | **Best fit** |
| Engine `Feed:` | filing at a feed stamp; gap in 901–3 642 s band | hypothetical gap 1 784 s fits band, but requires 1.5%-phase coincidence 27 s after the probe; no `Feed:` commit at ~10:22Z visible in clone tip (origin/main tip 2026-12-14T10:13:35Z, 69a590d) | Possible, not supported |
| Unrelated periodic census | filing lag set by census phase, not probe | would not explain 27 s coupling three cycles running (83 s 06:55:57Z, 46 s 08:43:03Z, 27 s 10:21:58Z probes) | Rejected as primary |

Per `studies/seat-reaccumulation-1210.md:63-65` (2026-12-11), the deciding fields are `created_at` + `created_by` (lead/fill actor ⇒ class A; feeder actor at a `Feed:` stamp ⇒ class B). Neither field for the wave-5 refill rows is readable in this clone; the verdict above is therefore a ranked pattern with its falsifier named: a `Feed:` commit stamped ~2026-12-14T10:22Z on main, or feeder `created_by` on t_2612141022257c61cc, would flip the ranking to engine.

## Findings

F1. **Wave-5 refill was probe-coupled, like its precedents.** Probe→filing 27 s (n=1, tier B→D, filed 2026-12-14T10:22:25Z) joins 83 s (2026-12-14T06:55:57Z probe) and 46 s (2026-12-14T08:43:03Z probe): pooled median 46 s, all <120 s. Execution after a probe is seconds in three independent cycles.

F2. **The lag was phase, not execution.** Landing→probe took 356 s (92.9% of the 383 s window-end→filing leg, n=4 bracket). Refill speed for emptied seats is set by how soon a census/probe runs after landing — the same conclusion as cycle372 (median final spell 7 122 s, n=42) and cycle382, here on a 6-minute phase instead of hours.

F3. **Engine timing cannot be excluded by gap, only by coupling.** Hypothetical feed gap 1 784 s sits at the 2026-12-14 median (1 795.5 s, n=10). Any future source claim that cites only "filing arrived ~30 min after the last feed" is non-deciding; the probe-coupling cell (<120 s, 1.5% phase coincidence) is the deciding number.

F4. **Coverage in-clone is 1/4 measurable, 4/4 brief-stated.** Only git2's refill stamp (2026-12-14T10:22:25Z) is readable here; the git16/git41/git46 companion stamps are NIC in-clone (other runners, listed 2026-12-14). Rates must carry both denominators or they fabricate a 75% refill failure.

F5. **Wave-5 slice obeys the git25 re-baseline rule.** Per `tests/test_git25_backlog_clear_rate_1214.py:246-247` (2026-12-14), refill rows filed after a wave are a new cohort: the 4 landings in 2026-12-14T10:15:54Z–10:16:02Z close the trigger cohort; the refill cohort opens at filing (measurable point 2026-12-14T10:22:25Z), 383 s after window end. Judging "wave-5 landed rows" against refill filing time would mix cohorts.

## Ranked recipe (winner named; deciding numbers cited)

Weights: refill latency after a seat empties 0.40, source measurability 0.25, no-duplicate safety 0.20, simplicity 0.15. Scores 1–5.

| Rank | Rule | Latency | Meas. | No-dup | Simple | Weighted |
|---|---|---|---|---|---|---:|
| 1 (WINNER) | **Event-triggered census-before-file: on each landing batch, re-count open rows per seat immediately, then file refill rows to zero-open seats in gain order at the probe moment (do not wait for the next feed or next scheduled census). Stamp `created_at`/`created_by` class on every filing.** Deciding numbers: probe→filing 27 s this slice (2026-12-14T10:22:25Z filing), precedents 83 s (2026-12-14T06:55:57Z) and 46 s (2026-12-14T08:43:03Z), pooled median 46 s (n=3) vs engine median gap 1 795.5 s (n=10, 2026-12-14) — the triggered leg is ~39× faster than waiting one feed cycle; landing→probe phase (356 s here, median 7 122 s cycle372) is the only remaining lag, and triggering on the landing removes it. Same winner as `studies/seat-reaccumulation-1210.md:109` (2026-12-11) and `studies/zero-seat-recovery-1210.md` scored 4.70 (2026-12-12). | 5 | 4 | 5 | 4 | **4.60** |
| 2 | **Periodic leader census batch (this cycle's shape): probe on a schedule, file to zero seats in seconds.** Deciding numbers: executed in 27 s (n=1, 2026-12-14) but phase-bound — landing→probe 356 s here vs 7 122 s median final spell at cycle372 (n=42, 2026-12-14T06:55:57Z probe). Correct source, wrong trigger. | 3 | 4 | 4 | 5 | 3.75 |
| 3 | **Engine `Feed:` only.** Deciding numbers: median gap 1 795.5 s, max 3 642 s (n=10, 2026-12-14); last pre-wave feed 2026-12-14T09:52:41Z filed 0 (1 dropped) with four seats about to empty — a feed-only rule refills an emptied seat after a median ~30 min, ~39× the triggered leg. Keep as backstop for seats no census covers, never as the refill path. | 2 | 5 | 3 | 5 | 3.40 |
| 4 (REJECTED) | **Wait for the next wave/probe tick without a landing trigger.** Deciding numbers against: zero-seat durations reach 1 143.1–1 168.4 min when refill waits on wave cadence (`studies/zero-seat-recovery-1210.md`, 2026-12-12); even this fast slice burned 356 s (24.0 seat-min, n=4) on phase alone. | 1 | 2 | 2 | 4 | 1.90 |

Measurable check for the winner (follow-up row's DONE WHEN): at the next landing batch, for every seat emptied, a refill row is filed <120 s after the landing-triggered census (probe-coupled band, R2), with filer class stamped; assert refill coverage = emptied seats (denominator read live at that census, both brief and measurable counts reported per F4).

## Limits / unscanned scope (stated honestly)

- **Hub seconds NIC in-clone.** Per-seat LANDED order inside 2026-12-14T10:15:54Z–10:16:02Z, and all claim/SEEN/READY stamps, are unassigned/unreadable here (`burst/supervisor.py:102-106`, re-read 2026-12-14); brackets are used throughout and never pooled across the D/M/B clocks.
- **Per-row filer NIC in-clone.** `created_by`/`created_at` for t_2612141022257c61cc and its three companions are not in this clone (`.superleader/` gitignored and absent; key definitions `studies/seat-reaccumulation-1210.md:43`, 2026-12-11). R4 is a ranked pattern; its falsifier (a `Feed:` commit ~2026-12-14T10:22Z on main, or feeder `created_by`) is stated and checkable after the next push reaches this clone — origin/main tip here is 2026-12-14T10:13:35Z (69a590d), before the window.
- **Refill filing stamps n=1 of 4 measurable.** git16/git41/git46 companion row ids and filed seconds are NIC in-clone (sibling listing 2026-12-14 shows only this row's `t_26121410*` worktree). Batch-spread stats (precedent: 26–104 s, n=32 at cycle372) cannot be computed for wave-5 here.
- **git25 in-flight refill study not in this clone.** Searched 2026-12-14: no git25 refill-source-wave file exists in this checkout; the landed git25 evidence is `tests/test_git25_backlog_clear_rate_1214.py` (2026-12-14), cited gap-only per F5. If the in-flight study lands later with hub stamps, R2/R4 cells should be re-read against it — the 27 s / 1 795.5 s deciding numbers are the cells it would have to move.
- **Feed list is one day.** n=10 gaps on 2026-12-14 only (range 901–3 642 s); the 1.5% coincidence figure assumes uniform feed phase within a median cycle — an order-of-magnitude argument, not a probability proof.
- **Unscanned:** hub board counts at the 2026-12-14T10:21:58Z probe beyond the brief's four named seats (brief context: claimed 23 / todo 29 / blocked 11 fleet-wide at probe, tier B — cited, not re-counted); the 11 HELP-blocked originals (cited per brief, not edited or re-judged); any refill rows for seats other than the four emptied ones.

## Sources (dated; ≥5 required)

| # | Source | Date | Tier | Used for |
|---|---|---|---|---|
| S1 | Brief of row t_2612141022257c61cc (landings 2026-12-14T10:15:54Z–10:16:02Z, probe 2026-12-14T10:21:58Z, allocation) | 2026-12-14 | B | Set A window, Set B coverage, probe instant |
| S2 | Row-id decode t_2612141022257c61cc = filed 2026-12-14T10:22:25Z; Set A filed stamps 2026-12-14T08:53:07Z/08:53:27Z/08:53:30Z/09:19:48Z | 2026-12-14 | D | probe→filing 27 s; filed→LANDED brackets |
| S3 | `git log origin/main` commits cc3b768, 81d7642, 69a590d, 81c9d9e at 2026-12-14T10:13:17Z/10:13:01Z/10:13:35Z/10:13:05Z | 2026-12-14 | M | filed→commit median 4 789.5 s (n=4) |
| S4 | `git log origin/main --grep=^Feed:` stamps 2026-12-14T04:09:01Z–09:52:41Z (n=11, gaps n=10 median 1 795.5 s) | 2026-12-14 | M | engine cadence band, R3/R4 |
| S5 | `tests/test_git38_zero_seat_refill_lag_1214.py:215-221,241` (probe 2026-12-14T06:55:57Z, filing 83 s, final-spell median 7 122 s n=42) | 2026-12-14 | B/M carrier | precedent cell, phase decomposition |
| S6 | `tests/test_git48_landed_seat_refill_lag_1214.py:307-328` (probe 2026-12-14T08:43:03Z, filing 46 s, Feed median 1 795.5 s) | 2026-12-14 | B/M carrier | precedent cell, Feed band cross-check |
| S7 | `tests/test_git25_backlog_clear_rate_1214.py:202-207,246-247` (round-48 refills filed 2026-12-14T05:23:01Z) | 2026-12-14 | M carrier | gap-only cohort rule, F5 |
| S8 | `studies/seat-reaccumulation-1210.md:43,63-65,109` (filer classes A/B/C, census-before-file winner) | 2026-12-11 | key | source-attribution key, recipe rank 1 |
| S9 | `studies/zero-seat-recovery-1210.md` (event-triggered 4.70 vs periodic 3.95; zero spells 1 143.1–1 168.4 min) | 2026-12-12 | prior | recipe ranks 1/4 |
| S10 | `studies/git8-prefill-row-outcomes-1214.md:81-84` (commit→LANDED 115–121 s) | 2026-12-14 | B/M | commit→LANDED bracket plausibility |
| S11 | `burst/supervisor.py:102-106` (`notes_of` drops `at`) | 2026-12-14 | code | hub-seconds NIC boundary |
| S12 | `studies/git13-claim-latency-scoreband-1214.md:49-57` (row-id filed-time parsing) | 2026-12-14 | D method | tier-D stamps |

## FILES

- git2: studies/git2-post-land-refill-source-wave-1214.md (new, only changed file)

## CHECK

`test -f studies/git2-post-land-refill-source-wave-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git2-post-land-refill-source-wave-1214.md) -ge 5 && python3 -m pytest -q`
