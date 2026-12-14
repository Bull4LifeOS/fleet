# SL-GOAL study: git1 double-landing wave8 rework paths and recovery cycle times (2026-12-14)

Slug: `git1-double-landing-wave8-rework-1214` · Seat: git1 · This row: `t_2612141220378a37ec` (SL-GOAL fill6 cycle397; allocation git1 double-landing-wave8-rework) · Date: 2026-12-14

FILES: studies/git1-double-landing-wave8-rework-1214.md (new; this file only)

Scope note: `opencode.json` carries a pre-existing unstaged harness edit in this worktree (1 line, present before this row's first edit). It is not row work, is left untouched, and is not staged by this row (same precedent as `studies/git1-double-landing-wave3-rework-1214.md:9-11`, 2026-12-14).

## STUDY note (FIRST-GO, 5 parts, written before the first body line)

- **ASKS:** One new file answering, with dated hub/git evidence and a ranked rule: for git1's wave-8 landing (row `t_261214113426eb9afa`, commit `60f464aed8e5`, landed 2026-12-14T12:13:23Z in the 8-row wave-8 batch), what rework paths did the seat take and what were the recovery cycle times — and how do those compare with git1's two earlier double-landing waves (2026-12-12, pair 01:39:50Z + 01:40:16Z) and wave-3 (2026-12-14, pair 09:13:16Z + 09:14:07Z)? Deliverable: question, method (row sets + time fields, bands), results table (n + medians/rates), ranked recipe with deciding numbers, limits/unscanned scope, >=5 dated citations.
- **BEST:** Reuse, do not rebuild. The three-leg recovery reporting rule (probe lag / refill lag / total, never collapsed, never `filed->landed`) and the W1 + W3 legs are owned by `studies/git1-double-landing-wave3-rework-1214.md` (2026-12-14); the W1/W3 double mechanics by `studies/git1-double-landing-1212.md` (2026-12-12) and commit `28b7bca` (2026-12-14); the wave-8 cohort definition (8 commits 12:13:12-12:13:38Z, one per seat, no double inside the pass) by `studies/git11-claimed-to-land-cycle-time-wave8-1214.md:31` (2026-12-14); the commit->hub-land bracket [136, 212] s, sweep cadence and the refill-lag left edge by `studies/git18-seat-claim-age-distribution-wave8-1214.md` (2026-12-14); this row's own mandate by `studies/git29-seat-wave8-pace-1214.md:244-247` (2026-12-14); the same-seat-double ranked law (H1 FIFO + `enqueued_at` stamp) by `studies/same-seat-double-landing-1210.md` (2026-12-12); three-clock trap by `studies/git4-claim-to-landed-wave-1214.md` (2026-12-14). Gaps only this file fills: (1) nobody has priced wave 8 as a *negative control* for the double-landing series (8 seats, 1 commit each, 0 doubles) against the two positive waves; (2) the fill6-cycle397 refill batch (6 sibling rows filed 12:20:37-12:20:46Z) is measured as one cohort with board ages, giving the first priced comparator for a censored next-land leg; (3) git1's full land chain of 2026-12-14 (5 lands + this row) is chained leg by leg, which separates refill-filing lag (engine-timed fill batch) from refill-landed lag (lander sweep); (4) the rework path taxonomy (self-audit study / kit-rule refinement / rework-of-rework / censored) is given measured instances with FIX-round rates for the whole wave-8 cohort (0/8), not just the two pair waves.
- **DATA:** Measured 2026-12-14 in this worktree at HEAD `f1e3b3c` (committer 2026-12-14T16:58:34Z, tier C, `git log --all` this run; committer offsets are -05:00, converted with `--date=format-local:'%Y-%m-%dT%H:%M:%SZ'`). Wave-8 cohort commits 12:13:12-12:13:38Z (tier C), row ids and filing stamps (tier D, row-id decode), the fill6-cycle397 sibling batch and their landing commits (tier C/D), sweep instants after 12:13Z (tier C), FIX-round counts per wave-8 row (tier C, `git log --all | grep -F <row id>`). Tier B (this row's brief, 2026-12-14): hub window 12:15:54-12:16:44Z, zero-open seats git1,11,13,14,18,29, blocked12 set git1,2,10,13,14,16,19,21,24,27,40,42 (HELP originals, cited not edited), landed >= 1723 (8 new since 12:14:06Z), sampled proof PASS `60f464aed8e5` for git1. Derived legs from stdlib `datetime` arithmetic (tier M). Claim and READY instants are NIC: `burst/supervisor.py:102-106` drops note `at` (re-read 2026-12-14).
- **PLAN:** (1) freeze the wave-8 cohort and git1's position in it; (2) chain git1's 2026-12-14 lands and this row into legs (probe / filed / landed / censored); (3) measure the fill6-cycle397 sibling batch board ages as the comparator for a censored leg; (4) measure the post-wave-8 sweep cadence to attribute the landed leg's cause; (5) count FIX rounds per wave-8 row; (6) reconcile against the W1/W3 recovery studies and the wave-8 siblings; (7) rank the recipe with deciding numbers; (8) hand CHECK, freshness and the full suite to the checker sub-agent; (9) commit only this file.
- **DONE-10/10:** file exists non-empty; brief CHECK dated-count >= 5; question/method/results/ranked-recipe/limits all present with named row ids and timestamps; `git status` shows only this study file as row work (the `opencode.json` harness edit is pre-existing, unstaged, documented above); full suite green.

Note on form: the kit preamble names `tools/test_study_door.py` as the FIRST-GO check; that path does not exist in this clone (`tools/` holds `study_freshness_check.py` only, measured 2026-12-14). The house substitute used here and by the sibling 1214 studies is this embedded STUDY note plus the brief CHECK and the freshness tool; no door pass is claimed.

## Question

When git1 lands in the wave-8 batch (2026-12-14T12:13:23Z, `60f464aed8e5`, row `t_261214113426eb9afa`) — a batch in which no seat landed twice, unlike the seat's two earlier double-landing waves — what rework paths and recovery cycle times follow, and which single reporting rule stops that recovery being misread (in either direction: as a stall, or as a fast seat) before the next land exists?

## Method

Row sets and time fields (all UTC; tier M = measured in-clone git, tier B = brief/hub relayed, tier C = git committer clock, tier D = row-id decode, tier NIC = not in clone):

- **Freeze (tier C):** HEAD `f1e3b3c`, committer 2026-12-14T16:58:34Z. The newest commit reachable from any ref in this clone is `42726ed` 2026-12-14T17:41:51Z. Both are quoted wherever a leg is censored.
- **Wave-8 cohort (primary, n=8 rows / 8 seats):** commits 2026-12-14T12:13:12Z-12:13:38Z, exactly one commit per seat, per `studies/git11-claimed-to-land-cycle-time-wave8-1214.md:31` (2026-12-14) and re-measured this run: git3 `30f9010` (row `t_2612140923199bca19`), git1 `60f464a` (`t_261214113426eb9afa`), git13 `e1ad3db` (`t_2612141007305373a8`), git11 `db60ced` (`t_261214115256a41dd3`), git14 `7467154` (`t_261214100731572bf9`), git18 `f7df01e` (`t_261214085312518613`), git7 `75fbe25` (`t_261214092333cb7725`), git29 `5cfa091` (`t_2612141134442eb045`). No seat has two commits in the window: wave-8 is the negative control for the double-landing question.
- **Double-landing waves D1 (comparator, tier M/B) and D3 (comparator, tier M/B):** D1 2026-12-12 pair `e3486638b0cb` 01:39:50Z + `03c3e1340312` 01:40:16Z; D3 2026-12-14 pair `c5af3297c674` 09:13:16Z + `f57c2ba7aa14` 09:14:07Z. Pair gaps 26 s and 51 s (tier M), hub offset bound [118, 206] s for D3 (tier B, commit `28b7bca`, 2026-12-14).
- **Probe (tier B):** zero-open probe for the wave-8 seats inside the hub window 12:15:54-12:16:44Z (50 s, minute precision); git1 named zero-open at that probe by this row's brief. The D1/D3 probe instants (01:49:57Z, 09:19:06Z) are tier B via `studies/git1-double-landing-wave3-rework-1214.md` (2026-12-14).
- **Refill row (tier D):** the first row filed for the seat after the last land, from the row-id decode (first 12 digits after `t_` = YYMMDDHHMMSS UTC). The refill-landed instant is that row's landing commit (tier C), or censored when no landing commit names the row at freeze.
- **Rework rounds (tier C):** count of commands naming each row id in `git log --all`; >1 means a FIX round reached git. "0" is a lower bound: a hub FIX note that never reached git is NIC (`burst/supervisor.py:102-106` drops note `at`).
- **Refill cohort (tier C/D):** the six fill6-cycle397 sibling study rows filed 2026-12-14T12:20:37Z-12:20:46Z (one per emptied wave-8 seat): git1 `t_2612141220378a37ec` (this row), git11 `t_261214122039922eb7`, git13 `t_261214122041c85def`, git14 `t_261214122042e5a165`, git18 `t_261214122044c4784a`, git29 `t_261214122046555ce4`.
- **Sweep instants (tier C):** the first commit of each landing batch after the wave-8 batch, 12:28:08Z onward, used for the lander cadence band.
- **Bands:** per wave for the double-landing comparison (n=2 positive waves + 1 negative control); per sibling row for the refill cohort (n=6, 5 landed + 1 censored); per sweep for the cadence band (n=10 gaps). No rate is pooled across clocks (tier B probe, tier D filing, tier C commit are never added).

## Results

### 1. The three double/recovery legs across the three waves (tier B probe + tier C commit + tier D filing)

| Wave | Last land of wave (UTC, tier C) | Probe zero-open (tier B) | Probe lag | Refill row filed (tier D) | Refill-filing lag after last land | Refill-landed (tier C) | Refill-landed lag | FIX rounds (in-clone) |
|---|---|---|---:|---|---:|---|---:|---:|
| D1 2026-12-12 | `03c3e1340312` 01:40:16Z | 01:49:57Z | 581 s (9.7 min) | `t_26121201500828dac8` 01:50:08Z | 592 s (9.9 min) | `4f01c64c` 02:25:16Z | 2520 s as published (tier B hub) / **2700 s recomputed on the commit clock (45.0 min, tier C)** | 0 |
| D3 2026-12-14 | `f57c2ba7aa14` 09:14:07Z | 09:19:06Z | 299 s (5.0 min) | `t_261214092313937651` 09:23:13Z | 546 s (9.1 min) | `003486d9` 09:43:40Z | 1773 s (29.6 min) | 0 |
| W8 2026-12-14 (negative control) | `60f464a` 12:13:23Z | window 12:15:54-12:16:44Z | **[151, 201] s (2.5-3.4 min)** | `t_2612141220378a37ec` 12:20:37Z (this row) | **434 s (7.2 min)** | **none at freeze: censored > 17111 s at `f1e3b3c` 16:58:34Z, > 19708 s at clone-newest `42726ed` 17:41:51Z** | **censored > 4.75 h** | 0 (1 commit names the row) |

Medians over the two positive double waves: probe lag 440 s, refill-filing lag 569 s, refill-landed lag 2146.5 s as published (tier B hub for D1) / 2236.5 s recomputed on the commit clock (n=2; points, not rates). Wave-8's probe lag [151, 201] s is shorter than both positive waves and its refill-filing lag (434 s) is the shortest of the three — the negative control recovers *faster* on both seat-side legs.

**Clock note on the D1 landed leg (this row's own correction):** the published 2520 s D1 total was computed on the hub-LANDED clock (01:43:16Z + 2520 s = 02:25:16Z, `studies/git1-double-landing-1212.md`, 2026-12-12); recomputed here on the commit clock it is 2700 s (01:40:16Z -> 02:25:16Z, measured 2026-12-14 this run). Both are quoted above and neither is pooled with the 581 s / 592 s legs, which are probe-clock and filing-clock values. The D3 and W8 landed legs in this table are commit-clock only, so the cross-wave landed comparison is stated on the commit clock (2700 / 1773 s D1/D3) and the published 2520 s is carried as a tier-B citation.

### 2. git1's land chain on 2026-12-14, leg by leg (tier C commits + tier D filings)

| # | Land (UTC, tier C) | Row (tier D filing) | Leg from previous land | Filed vs previous land | Recovery form |
|---|---|---|---:|---|---|
| 1 | `c5af3297c674` 09:13:16Z | `t_261214075252c92b7d` 07:52:52Z | — | pre-filed | SL-PLAN round 50 (double pair A) |
| 2 | `f57c2ba7aa14` 09:14:07Z | `t_261214075233e6e4d4` 07:52:33Z | 51 s | pre-filed | SL-A C12 (double pair B) |
| 3 | `003486d9` 09:43:40Z | `t_261214092313937651` 09:23:13Z | 1773 s | +546 s | SL-A rule refinement (`key-is-not-price-proof`) |
| 4 | `28b7bca` 10:35:21Z | `t_261214091933ca317b` 09:33:19Z | 3101 s | **pre-filed by 621 s** | wave-3 mechanics self-audit study |
| 5 | `60f464aed8e5` 12:13:23Z | `t_261214113426eb9afa` 11:34:26Z | 5882 s (98.0 min) | +3545 s (59.1 min) | wave-3 rework study (this seat's wave-8 landing) |
| 6 | **none at freeze (this row)** | `t_2612141220378a37ec` 12:20:37Z | **censored > 17111 s** | **+434 s (7.2 min)** | wave-8 rework study (this row) |

Four refill-filing lags measured in one day: 546 s, 3545 s, 434 s (after lands 2, 4, 5) plus 592 s on 2026-12-12 (after the D1 pair). The spread is 8.2x (434-3545 s) with no change in seat behaviour; the filing instant is set by which fill batch the engine files the row in, and the 11:34Z fill batch is the slow leg (git18:105 measured sweep cadence 14.4-44.9 min in that era).

### 3. Wave-8 cohort composition (tier C, this run) — the negative control

| Field | Value |
|---|---|
| Cohort | 8 commits, 8 seats, 2026-12-14T12:13:12Z-12:13:38Z (26 s span) |
| Doubles inside the pass | **0** (one commit per seat; `studies/git11-claimed-to-land-cycle-time-wave8-1214.md:31`, 2026-12-14) |
| git1 position | 2 of 8 (12:13:23Z; leader `30f9010` 12:13:12Z, 11 s ahead) |
| Inter-commit gaps | 11, 5, 2, 2, 2, 2, 2 s (median 2 s) — a wide batch, not a pair |
| Commits naming each of the 8 rows | exactly 1 each -> **0/8 FIX rounds** for the whole wave-8 cohort |
| git1 board age (filed 11:34:26Z -> commit 12:13:23Z) | 2337 s = 38.95 min (vs 20.6-126.0 min across the cohort, `studies/git11-claimed-to-land-cycle-time-wave8-1214.md`, 2026-12-14) |
| Commit -> hub-land bracket | [151, 201] s for git1's own commit vs the hub window; cohort-wide [136, 212] s (`studies/git18-seat-claim-age-distribution-wave8-1214.md:110`, 2026-12-14) |

### 4. The fill6-cycle397 refill cohort: what a censored leg is worth (tier C/D)

| Seat | Refill row (tier D filing) | Landed commit (tier C) | Board age (filed -> landed) |
|---|---|---|---:|
| git1 | `t_2612141220378a37ec` 12:20:37Z | **none at freeze** | **censored > 16677 s (at its own filing to HEAD)** |
| git11 | `t_261214122039922eb7` 12:20:39Z | `ee1bc44` 13:13:31Z | 3172 s (52.9 min) |
| git13 | `t_261214122041c85def` 12:20:41Z | `d8fa15f` 13:43:12Z | 4951 s (82.5 min) |
| git14 | `t_261214122042e5a165` 12:20:42Z | `877bc5c` 13:58:15Z | 5853 s (97.5 min) |
| git18 | `t_261214122044c4784a` 12:20:44Z | `f46cf2c` 13:13:23Z | 3159 s (52.6 min) |
| git29 | `t_261214122046555ce4` 12:20:46Z | `b725b74` 14:43:07Z | 8541 s (142.3 min) |

Landed sibling board ages (n=5): **median 4951 s (82.5 min)**, range 3159-8541 s (52.6-142.3 min). git1's row is the only censored one, and it is censored *by construction*: its landing commit is produced after this study's own git freeze, because the row's work is this study. Next-land lag after the wave-8 batch end (12:13:38Z) for the 8 seats: git7 882 s, git18 3585 s, git11 3593 s, git3 4492 s, git13 5374 s, git14 6277 s, git29 8969 s — median 4492 s (74.9 min), max 8969 s (149.5 min) — 7/8 seats re-landed; git1 censored.

### 5. The lander sweep that sets the refill-landed leg (tier C, this run)

| Sweep start (UTC) | Gap to previous sweep |
|---|---:|
| 12:28:08Z | — |
| 12:43:04Z | 896 s |
| 12:58:03Z | 899 s |
| 13:13:16Z | 913 s |
| 13:28:26Z | 910 s |
| 13:43:04Z | 878 s |
| 13:58:03Z | 899 s |
| 14:13:04Z | 901 s |
| 14:28:05Z | 901 s |
| 14:43:07Z | 902 s |
| 15:28:14Z | 2707 s |

Sweep cadence over the 9 consecutive post-wave-8 gaps: median 901 s (15.0 min), range 878-913 s, then a 2707 s (45.1 min) gap. The refill-landed leg is a queue property quantised by this cadence (a row waits up to one sweep), not a seat property.

## Findings

1. **Wave 8 is the negative control: no double, faster seat-side legs.** git1 landed once in the 26 s batch (position 2 of 8), and the whole cohort is 1 commit per row (0/8 FIX rounds). Against the two positive double waves the seat-side recovery legs *shortened*: probe lag 581 s (D1) -> 299 s (D3) -> [151, 201] s (W8); refill-filing lag 592 s -> 546 s -> 434 s. The double landing did not slow the seat's own legs in any of the three waves (n=3; points, not rates).
2. **The refill-landed leg is the only one that looks bad, and it is queue-owned.** W8's leg is censored (> 17111 s at HEAD, > 19708 s at clone-newest) while the same filing batch landed in 3159-8541 s (median 4951 s) for its 5 landed siblings. A reader quoting that one number says "git1 has not landed in 4.75 h"; the sweep cadence (median 901 s, range 878-913 s) and the cohort median (4951 s) say the row is queued, and its landing commit is by construction after this study's freeze.
3. **Refill-filing lag is engine-timed, not seat-timed: 8.2x spread with identical seat behaviour.** git1's four measured filings after a landing came in 592, 546, 3545 and 434 s. The 3545 s outlier is the 11:34Z fill batch (59.1 min after the previous land), the same batch git18 measured resolving 14.4 min later than the previous sweep (`studies/git18-seat-claim-age-distribution-wave8-1214.md:105`, 2026-12-14). Any "recovery cycle time" built on filed->landed mixes the fill engine's batch clock into the seat's number.
4. **The rework path after a landing is one of four measured forms, never a fixed template.** P1 self-audit study of the double itself (D1 recovery row `t_26121201500828dac8`; also `28b7bca`, the wave-3 mechanics study); P2 kit-rule refinement (D3 recovery row `003486d9`, `key-is-not-price-proof`); P3 rework-of-rework / meta study (this seat's wave-8 landing `60f464a`, and this row); P4 no land at freeze (the W8 recovery, censored). Filing lag after the probe does not predict the form: 11 s (D1, study) vs 247 s (D3, rule) vs [233, 283] s (W8, meta study).
5. **Zero in-clone FIX rounds on every wave-8 row, and on both double pairs.** 1 commit names each of the 8 cohort rows; the D1/D3 pairs are first-try with patch-id equal 2/2 (`studies/git1-double-landing-wave3-rework-1214.md:53`, 2026-12-14). "Rework" in this evidence means *which row form the seat lands next*, not a FIX/re-READY loop; a hub FIX note that never reached git would be invisible (`burst/supervisor.py:102-106`), so 0 is a lower bound.
6. **A pre-filed parallel row is a different recovery shape from a post-landing refill.** Land 4 (`28b7bca`, 10:35:21Z) belongs to a row filed 621 s *before* land 3 (09:43:40Z) — the seat held two rows in flight. lands 3, 5 and 6 are post-landing refills (+546, +3545, +434 s). The two shapes have different recovery semantics: a pre-filed parallel hides the seat behind a backlog row, a post-landing refill shows it.
7. **The seat is free but not clean.** git1 was zero-open at the wave-8 probe (tier B, this row's brief) while still sitting in the blocked-12 set (git1,2,10,13,14,16,19,21,24,27,40,42, HELP originals; cited, not edited). Recovery of the open-row count is not recovery of the blocked debt; an escape counts only when the replacement row lands (`studies/git13-blocked-seat-recovery-wave8-1214.md`, 2026-12-14).

## Ranked recipe (first = do first; deciding numbers)

| Rank | Rule | Deciding numbers |
|---|---|---|
| 1 (WINNER) | **Report every post-landing recovery as three legs, each tier-labelled: probe lag (last land -> zero-open probe), refill-filing lag (last land -> refill row filed), refill-landed lag (last land -> next land) with an explicit `censored` marker when no landing commit exists at the freeze. Never collapse them into one number, and never quote `filed->landed` (board age) as the recovery cycle time.** | W8: probe [151, 201] s, filing 434 s, landed censored > 17111 s. Collapsing gives "no land in 4.75 h" (a stall call) while the split says "free at +2.5-3.4 min, refill filed at +7.2 min — the fastest filing of the four measured (592/546/3545/434 s)". Board age would give 38.95 min, an unrelated quantity. |
| 2 | **Attribute each leg to its clock before blaming or praising a seat: the probe leg is hub-relayed (tier B), the filing leg is the engine's fill batch (tier D), the landed leg is the lander's sweep (tier C). Cause, not symptom.** | Filing lag 8.2x spread (434-3545 s) at unchanged seat behaviour; sweep cadence median 901 s, range 878-913 s (9 consecutive gaps); refill cohort board ages 3159-8541 s, median 4951 s (n=5 landed). |
| 3 | **Run the double-landing series with a negative control and report the control beside the positives.** A wave with one commit per seat is the measurement that separates "the seat recovered" from "the seat doubled and recovered". | W8: 8 seats / 8 commits / 26 s / 0 doubles / 0 FIX rounds, vs D1 26 s pair gap and D3 51 s pair gap inside 11-13-row cohorts. Seat-side legs shortened 581 -> 299 -> [151, 201] s *without* a double in the last wave. |
| 4 | **Record the recovery row's form and whether it was pre-filed or post-landing; do not infer the form from the lag.** | P1 study (D1, +11 s after probe), P2 rule refinement (D3, +247 s), P3 meta study (W8, [233, 283] s); pre-filed parallel `28b7bca` filed 621 s before its predecessor landed. Form and lag are independent in this evidence. |
| 5 | **Quote FIX rounds as an in-clone lower bound and state the NIC rows separately.** | 0/8 wave-8 rows have >1 commit; D1/D3 pairs first-try (patch-id equal 2/2 each); hub FIX notes NIC (`burst/supervisor.py:102-106`). |
| 6 (REJECTED) | **Read the censored next-land leg as a stalled seat, or read a fast probe/filing leg as a fast seat.** | W8's censored leg (> 17111 s) is queue- and freeze-owned: its own filing batch landed in 3159-8541 s (median 4951 s) and its landing commit is by construction after this study's freeze. The probe/filing legs are the seat's; the landed leg is the lander's. |

Winner: rule 1, with rule 2 as its cause split. One three-field line per landing — probe, filed, landed-with-censor — each tier-labelled, removes the wave-8 misreading measured here (4.75 h as a stall) and the inverse misreading (a 7.2 min filing as a fast seat) at the cost of nothing a git log and a brief do not already carry.

Measurable check for the winner (DONE WHEN for its follow-up): at git1's next landing after freeze, the retro output prints last-land instant, probe instant + lag, refill-filed instant + lag, refill-landed instant + lag with `censored` cleared, and recovery-row form — each tier-labelled; a recomputation from `git log --all` at that HEAD reproduces 151-201 s / 434 s for wave 8 and the W8 refill-landed lag exactly once the landing commit exists.

## Limits / unscanned scope

- **n = 3 waves, n = 2 positive doubles.** Every rate and median here is a two-or-three-point value; nothing is headline-grade. The strength of the verdict is the joint reading with the W1/W3 recovery studies and the wave-8 siblings, not the point values.
- **The wave-8 landed leg is censored, and censored by construction.** This row's own landing commit does not exist inside the turn that wrote this study, so its leg is a lower bound (> 17111 s at HEAD `f1e3b3c`, > 19708 s at clone-newest `42726ed`). The honest comparator is the filing cohort's landed distribution (n=5, median 4951 s, max 8541 s), not a seat claim.
- **Probe and hub instants are tier B.** The 12:15:54-12:16:44Z window is minute-precise; the D1/D3 probes (01:49:57Z, 09:19:06Z) are brief-relayed. Per-row hub READY/FIX seconds are NIC (`burst/supervisor.py:102-106` drops note `at`), so probe lags are brackets, never hub instants.
- **Claim instants are NIC.** No board export and no first-claim reducer in-clone, so the seat-side leg between a refill's filing and its claim is unscanned; the filing lag is an upper bound on the seat's own refill speed, exactly as `studies/git11-claimed-to-land-cycle-time-wave8-1214.md` reports for board age.
- **FIX rounds are in-clone only.** 0/8 counts commits naming a row id in `git log --all`; a hub FIX note that never reached git is invisible, so every "0" is a lower bound.
- **One seat's chain.** The 2026-12-14 chain (lands 1-6) is git1's; whether other seats' wave-8 refills show the same four rework forms is not itemised here (the sibling studies own their seats' facets: cycle time git11, blocked recovery git13, HELP escape git14, claim ages git18, pace git29).
- **Sweep cadence measured after one batch.** The 901 s median covers the 9 gaps 12:28:08Z-14:43:07Z; the 2707 s gap at 15:28:14Z shows the cadence is not a constant, and a sweep can be missed.
- **Blocked-12 debt not analysed here.** git1's presence in the blocked-12 set is cited from this row's brief and from `studies/git13-blocked-seat-recovery-wave8-1214.md`; whether the HELP original was later released is not readable in-clone.
- **Hub order inside the batch is not assigned per row.** The [136, 212] s cohort bracket is wider than the 26 s commit span, so intra-batch hub order is not reconstructible; recovery legs use commit-clock last land and brief-clock probe, two clocks, never pooled.

## Sources (dated; reference date 2026-12-14)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's brief (fill6 cycle397, allocation git1 double-landing-wave8-rework): hub window 2026-12-14T12:15:54-12:16:44Z, 8 landings, zero-open seats git1,11,13,14,18,29, blocked12 set git1,2,10,13,14,16,19,21,24,27,40,42, duplicates git2,4,10,16,19,21,24,27,40,42, landed >= 1723, sampled proof PASS `60f464aed8e5` | 2026-12-14 | tool (row brief) | Tier-B probe window, seat states, wave-8 landing identification |
| S2 | `git log --all --date=format-local:'%Y-%m-%dT%H:%M:%SZ'` recomputed this run at HEAD `f1e3b3c` (committer 2026-12-14T16:58:34Z): wave-8 commits 12:13:12-12:13:38Z with row ids; git1 chain `c5af3297c674` 09:13:16Z, `f57c2ba7aa14` 09:14:07Z, `003486d9` 09:43:40Z, `28b7bca` 10:35:21Z, `60f464a` 12:13:23Z; no git1 commit after 12:13:23Z; 1 commit naming each of the 8 cohort rows; refill siblings `ee1bc44` 13:13:31Z, `d8fa15f` 13:43:12Z, `877bc5c` 13:58:15Z, `f46cf2c` 13:13:23Z; clone-newest `42726ed` 17:41:51Z | 2026-12-14 | tool (git measurement) | All tier-C instants, legs, FIX counts, censoring bounds, sweep instants |
| S3 | Row-id decodes (tier D) computed this run: wave-8 rows filed 11:34:26Z (git1), 11:52:56Z (git11), 10:07:30-31Z (git13, git14), 08:53:12Z (git18), 09:23:19Z (git3), 09:23:33Z (git7), 11:34:44Z (git29); refill batch filed 12:20:37-12:20:46Z; D1 recovery row 01:50:08Z; D3 recovery row 09:23:13Z | 2026-12-14 | tool (row-id decode) | Filing lags, board ages |
| S4 | `studies/git1-double-landing-wave3-rework-1214.md` (2026-12-14): W1/D3 three-leg recovery method and values (581/2119/2520 s, 299/1474/1773 s), 0 in-clone FIX rounds, patch-id 2/2, ranked winner (three legs, never collapsed, never `filed->landed`) | 2026-12-14 | method | Comparator legs and the rule this file extends |
| S5 | `studies/git1-double-landing-1212.md` (2026-12-12): W1 pair 01:39:50Z + 01:40:16Z, 26 s git gap, 10 intervening lands, hub offset 179-181 s, probe 01:49:57Z | 2026-12-12 | tool (git measurement) | D1 mechanics and probe lag |
| S6 | `studies/git11-claimed-to-land-cycle-time-wave8-1214.md` (2026-12-14): wave-8 cohort = 8 commits 12:13:12-12:13:38Z, one per seat, **no seat has two commits in the window**; git1 board age 39.0 min; claim instants NIC | 2026-12-14 | tool (git measurement) | Negative control, cohort definition, board-age comparator |
| S7 | `studies/git18-seat-claim-age-distribution-wave8-1214.md` (2026-12-14): commit->hub-land bracket [136, 212] s; sweep cadence 14.4-44.9 min; refill lag as the age distribution's left edge; git1/git29 resolving one sweep late; zero-open seats at the probe | 2026-12-14 | tool (git measurement) | Bracket, cadence, refill-lag left edge |
| S8 | `studies/git29-seat-wave8-pace-1214.md` (2026-12-14): L4 assigns git1's double-landing wave-8 rework to this allocation and defers its recovery cycle times; L5 names the five sibling wave-8 files as gap-cited; proof PASS `60f464aed8e5` is not a pace measurement | 2026-12-14 | tool (peer study) | Mandate and gap boundary |
| S9 | `studies/git13-blocked-seat-recovery-wave8-1214.md` (2026-12-14): count an escape only when the replacement row lands; zero-open vs blocked debt | 2026-12-14 | method | Finding 7, blocked-debt distinction |
| S10 | `studies/same-seat-double-landing-1210.md` (2026-12-12): same-seat-double ranked law H1 (FIFO queue order, stamp `enqueued_at`, log snapshot position), H4 seat-grouping refuted | 2026-12-12 | method | Double-landing mechanics cited, not rebuilt |
| S11 | `studies/git4-claim-to-landed-wave-1214.md` (2026-12-14): three-clock trap (committer offsets -05:00; an unconverted reading is 5 h wrong); filed-to-commit is an upper bound on claim-to-commit | 2026-12-14 | method | Clock discipline in every leg |
| S12 | `burst/supervisor.py:102-106` (`notes_of` drops event `at`) and `superleader/landing_queue.py:371,480` (enqueue, `pop(0)` dequeue), re-read 2026-12-14: no seat key and no landing stamp in the queue | 2026-12-14 | tool | NIC proof for claim/READY instants; queue has no per-row landing log |

Dated tally: S1-S12 = 12 dated sources, 2026-12-12 to 2026-12-14, inside the 60-day tool threshold at reference date 2026-12-14.

## CHECK

Brief CHECK: `test -f studies/git1-double-landing-wave8-rework-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git1-double-landing-wave8-rework-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git1-double-landing-wave8-rework-1214.md --today 2026-12-14` (expect exit 0, no STALE line).

Scope: this row's committed diff is only `studies/git1-double-landing-wave8-rework-1214.md`; the harness `opencode.json` edit is pre-existing, left unstaged and never staged.

## FILES

studies/git1-double-landing-wave8-rework-1214.md (new, this file only)