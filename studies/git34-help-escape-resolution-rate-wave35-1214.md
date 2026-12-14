# SL-GOAL study: git34 HELP escape resolution rate — wave-35 cohort (fill2 cycle443)

Slug: `git34-help-escape-resolution-rate-wave35-1214` · Seat: git34 · Row: t_26121420231543a08b (SL-GOAL fill2, cycle443)
Study date: 2026-12-14. Censor clocks: the wave-35 landing batch `2026-12-14T20:15:42Z-20:15:47Z` (5 s) and this row's filing `2026-12-14T20:23:15Z` (row-id decode, D). Probe P is taken at the batch close `2026-12-14T20:15:47Z`; every censored age to the filing instant is a further `+448 s` (7m28s), stated, not applied.

FILES: studies/git34-help-escape-resolution-rate-wave35-1214.md (new, this file only)

## STUDY note (FIRST-GO, written before the first edit on this row — the row is a study row, so the note lives on its only file)

The kit names `tools/test_study_door.py` as this note's check; it does not exist in this checkout (measured 2026-12-14, `ls` no such file), so per the in-tree precedent (`studies/git40-help-escape-resolution-rate-wave12-1214.md:14-17`, 2026-12-14) the note ships inside the deliverable and no door pass is claimed.

- **ASKS**: one dated-source study answering the git34 cycle443 allocation: the HELP escape resolution rate on the wave-35 cohort — of the 15 HELP-blocked rows present at the 2026-12-14T20:15:47Z probe, how many resolve (own LANDED flip, per row-id) by probe, by HELP-age band; what the seat-level recovery in the 20:15:42-47Z batch (git41, git34, git5; proofs PASS) counts as; and what handling rule follows, with deciding numbers. Seat git34 is itself blocked (it holds a HELP original and reads zero-open), so this fill is study-only: no blocked row is edited, no engine/bot code changes.
- **BEST**: reuse-after-audit, gap only. The mechanism, the bands and the endpoint labels are already owned by dated files: `tests/test_git14_help_escape_resolution_rate_wave22_1214.py` (2026-12-14, probe 16:15:53-16:16:01Z, B13, 13/13 retained, 0 exits), `studies/git21-help-escape-resolution-rate-wave21-1214.md` (2026-12-14, 42 route events over 13 seats, 0 exits), `studies/git16-blocked-seat-recovery-wave33-1214.md` (2026-12-14, the last dated blocked-stock reading), `tests/test_git13_help_blocked_durations_1214.py` (2026-12-14, the priced escape mechanisms), `studies/git34-help-escape-resolution-rate-wave31-1214.md` (2026-12-14, in-series predecessor rule). Gap owned here: nobody has read the wave-35 probe's blocked15 set against the 20:15:42-47Z batch with the doubles and zero-open gauges — i.e. the resolution rate on a cohort that has grown 13 → 15 rows and gained its first zero-open blocked seat (git34) whose refill is study-form.
- **DATA**: measured 2026-12-14 in this worktree. Tier B = this row's brief (row t_26121420231543a08b): landing batch 20:15:42-47Z (git41 t_261214120752c98074, git34 t_261214193338996dbb, git5 t_26121418080906e9fe; proofs PASS; git41 still covered); probe mix claimed19/todo31/blocked15; blocked15 = 15 rows / 14 seats (git1,2,9,10,13,14,16,19,21,24,27,34,40,42 HELP originals); doubles git1,2,9,10,13,14,16,19,21,24,27,40,41,42; zero-open git5,34; scoped landed >=1827 (3 new since 20:11:55Z). Tier M = `git log` commits 268e3a1 (2026-12-14T20:13:30Z), 6fbca38 (20:13:32Z), 2e7968e (20:13:33Z), 0c06987 (20:28:49Z). Tier D = row-id filed decode of this row (2026-12-14T20:23:15Z) and one `datetime` script recomputing every interval and the median order statistics. Hub `claimed_at`, per-row HELP `at`/ground, per-row LANDED instants and the seat holding the 15th blocked row are unscanned: not in this clone (`burst/supervisor.py:102-106` `notes_of` drops the event `at`).
- **PLAN**: (1) pin B15, L3, zero-open Z, doubles D and their intersections; (2) recompute ages, retention legs and medians from the quoted clocks; (3) results tables with n + rates/medians, bounds never points; (4) ranked resolution rule with deciding numbers and scored arithmetic; (5) limits/unscanned scope; (6) checker sub-agent runs the brief CHECK, the freshness tool and the full suite.
- **DONE-10/10**: this file exists; >=5 dated citations (S1-S14); question, method (row sets + time fields + bands), results tables (n + medians/rates), ranked recipe with deciding numbers, limits stated; `git status` shows only this file; full suite green with the pass count on the RESULT line.

## Question

At the 2026-12-14T20:15:42Z-20:15:47Z landing batch, three rows landed (git41 `t_261214120752c98074`, git34 `t_261214193338996dbb`, git5 `t_26121418080906e9fe`; proofs PASS), and at the probe the board reads claimed19/todo31/blocked15 with 15 HELP-blocked rows on 14 seats (git1,2,9,10,13,14,16,19,21,24,27,34,40,42), 14 doubles (the same 14 seats minus git34 plus git41) and zero-open git5, git34. What is the HELP escape resolution rate on this wave-35 cohort — how many of those 15 blocked rows have actually resolved (own LANDED flip, per row-id) by the probe, by HELP-age band — what does the batch's seat-level recovery count as, and what handling rule follows, with deciding numbers? Sub-questions: (a) is the rate non-zero at probe, or is 0/15 the honest reading? (b) does seat-level recovery (the 1 zero-open blocked seat refilled; 13/14 seats doubles) inflate the row-level rate, and by how much? (c) does a study-form refill of a blocked seat count as a route at all?

Terms, as the tree defines them: a HELP-blocked row has an open HELP ask (`studies/git16-help-escalation-threshold-1210.md:16-24`, 2026-12-10, via the git16 carrier); "doubles" and "zero-open" are the brief's own label sets, undefined in-clone, used only as exact label sets (`tests/test_git14_help_escape_resolution_rate_wave22_1214.py:113-114`, 2026-12-14). Resolved = the row's own LANDED flip observed per row-id; a new READY, a seat refill and a status relabel are not resolution (`tests/test_git42_blocked_row_recovery_rate_1214.py`, 2026-12-14, embedded study text: "r4 is 0/6 censored"; the landed study file of that slug is not in this clone, so the carrier test is cited). Route = the seat was refilled while its blocked row stayed held.

One-line answer: **the row-level resolution rate at the 2026-12-14T20:15:47Z probe is 0/15 = 0% in every HELP-age band, censored; no blocked row has its own LANDED flip in this clone. Seat-level recovery did happen — 1/14 = 7.1% of the blocked seats (git34, the only zero-open blocked seat) was refilled inside the batch while its blocked row stayed held, and that refill is study-form (this row), so it produces no READY and no land — but a route is not a resolution, and counting it would report 1/15 = 6.7% resolved when the truth is 0/15 rows landed. The two non-cohort lands (git5 free, git41 double) are throughput, not recovery. DECIDED: print RESOLVED / ROUTE / RETAINED as three separate numbers at every probe, label study-form refills as study-form ROUTE, and close each blocked row only by its own LANDED flip — ranked recipe rule 1.**

## The board's own goal (quoted, not rewritten by this file)

> "**Done means: a new user, with only Python and git, points the kit at their own repository and their own agents, and a lead agent plans, hands out, checks and lands work without a person in the loop**, using only free infrastructure." — `docs/MASTER_GOAL.md:3-5`, read 2026-12-14.

This study serves that goal through the leader's blocked-row rule: a seat whose row is HELP-blocked must not idle (H01, `burst/KIT_PREAMBLE.txt:19`), and a leader must never read a seat's refill — productive or study-form — as the blocked row's resolution.

## Method

Row sets (all membership tier B from this row's brief, dates 2026-12-14; M = git-log commit, D = row-id decode / `datetime`-derived, recomputed 2026-12-14):

- **Blocked set B15** (this allocation): 15 rows on 14 seats — git1,2,9,10,13,14,16,19,21,24,27,34,40,42, "HELP originals", tier B, at probe P = 2026-12-14T20:15:47Z. One of the 14 seats holds 2 blocked rows; the brief names neither which seat nor which rows (unscanned). Per-row HELP `at`, ground and gate state are NIC in this clone; the row ids appear here only inside the brief and the landed carrier tests that quote it.
- **Landed set L3** (this brief): git41 `t_261214120752c98074` (commit 268e3a1, 2026-12-14T20:13:30Z, M), git34 `t_261214193338996dbb` (6fbca38, 20:13:32Z, M), git5 `t_26121418080906e9fe` (2e7968e, 20:13:33Z, M). n=3, tier B, LANDED 2026-12-14T20:15:42Z-20:15:47Z (5 s), proofs PASS, "git41 still covered".
- **Zero-open set Z** (this brief): git5, git34. n=2, tier B, at probe.
- **Doubles set D** (this brief): git1,2,9,10,13,14,16,19,21,24,27,40,41,42. n=14 seats, tier B.
- **Intersections**: B15 ∩ L3 = {git34}, n=1 (the only in-batch land touching the blocked cohort; study-form). B15 ∩ Z = {git34}, n=1 (the only zero-open blocked seat; 1/14 = 7.1%). B15 ∩ D = 13 seats (every blocked seat except git34), 13/14 = 92.9%. D \ B15 = {git41} — a double that holds no blocked row ("still covered" = still holds rows, not blocked). Z \ B15 = {git5} — a free seat, never in this cohort's blocked sets.
- **Legacy core B13** (dates 2026-12-14, tier B via the wave-22 carrier): git1,2,9,10,13,14,16,19,21,24,27,40,42 — the wave-35 blocked set minus git34, identical to the blocked set at every probe from 13:17:00Z onward (`tests/test_git14_help_escape_resolution_rate_wave22_1214.py:107-108`, 2026-12-14).

Time fields: `t_HELP` (B, cohort windows where quoted; first-seen bounds where not) -> `t_escape` (DECIDED / repair / new READY / route) -> `t_LANDED` (B, window only for the batch) -> probe P = 2026-12-14T20:15:47Z. A leg whose either stamp is absent is censored at the probe, reported as `>=` or `<=`, never interpolated. Board `claimed_at` is unscanned everywhere.

Bands (by HELP age at P = 2026-12-14T20:15:47Z; ages D, lower bounds):

- **F fresh** (HELP 2026-12-14T08:31:07Z-08:32:53Z, round-4 sweep): git13,14,16,19,27,42. n=6, ages 42174-42280 s (11h42m54s-11h44m40s).
- **A aged** (HELP 2026-12-14T08:14Z-08:15Z): git2,10,24. n=3, ages 43247-43307 s (12h00m47s-12h01m47s).
- **X cross-wave**: git40 (round-4 stamp 2026-12-14T08:44:34Z) 41473 s (11h31m13s); git21 (band label only) >= 40983 s measured (11h23m3s) at this probe, and >= 68.3 h by the wave-7 file's older band bound (blocked since at least 2026-12-12). n=2.
- **S short** (first-seen bounds, no HELP stamp): git1 (first blocked at the 12:16:44Z probe) >= 28743 s (7h59m3s); git9 (first blocked at the 13:17:00Z probe) >= 25127 s (6h58m47s). n=2.
- **N new** (entered between the wave-33 blocked-stock reading ~2026-12-14T19:51Z and P): git34's blocked row and the unnamed 15th row. n=2, ages <= 1460 s (<24m20s), bounded by the wave-33 -> wave-35 window; git34 was not in B13 at the wave-33 reading (D decode of its carrier row 2026-12-14T19:51:27Z).

## Results

### Table 1 — resolution rate by HELP-age band at the 2026-12-14T20:15:47Z probe

| Band | Rows (B15) | n | Resolved (own LANDED flip) by probe | Rate at probe | Refilled in 20:15:42-47Z batch (B15 ∩ L3) | Rate refilled | Still blocked by probe |
|---|---|---:|---|---:|---|---:|---|
| F fresh (08:31:07-08:32:53Z HELP) | git13,14,16,19,27,42 | 6 | 0 | 0% (censored) | 0 | 0/6 = 0% | 6 |
| A aged (08:14-08:15Z HELP) | git2,10,24 | 3 | 0 | 0% (censored) | 0 | 0/3 = 0% | 3 |
| X cross-wave (stamp/band label) | git40, git21 | 2 | 0 | 0% (censored) | 0 | 0/2 = 0% | 2 |
| S short (first-seen bound) | git1, git9 | 2 | 0 | 0% (censored) | 0 | 0/2 = 0% | 2 |
| N new (since ~19:51Z) | git34, +1 unnamed row | 2 | 0 | 0% (censored) | 1 (git34, study-form) | 1/2 = 50% of band N seats refilled | 2 |
| **Total B15** | all blocked rows at probe | **15** | **0** | **0/15 = 0%** | **1** | **1/14 seats = 7.1%** | **15** |

Age read (D, lower bounds at P; to the 20:23:15Z filing each censored age is +448 s more):

| Band | HELP stamp / bound (B) | Age at P (D) | Rows |
|---|---|---|---|
| F fresh | 2026-12-14T08:31:07Z-08:32:53Z | 42174-42280 s (11h42m54s-11h44m40s) | git13,14,16,19,27,42 |
| A aged | 2026-12-14T08:14Z-08:15Z | 43247-43307 s (12h00m47s-12h01m47s) | git2,10,24 |
| X git40 | 2026-12-14T08:44:34Z (round 4) | 41473 s (11h31m13s) | git40 |
| X git21 | band label; >= 24773 s measured at the 15:45:37Z wave-21 probe | >= 40983 s (11h23m3s); >= 68.3 h by the older band bound | git21 |
| S git1 | first blocked at the 2026-12-14T12:16:44Z probe | >= 28743 s (7h59m3s) | git1 |
| S git9 | first blocked at the 2026-12-14T13:17:00Z probe | >= 25127 s (6h58m47s) | git9 |
| N new | entered between ~2026-12-14T19:51Z and P | <= 1460 s (<24m20s) | git34, +1 unnamed |

**Median lower-bound HELP age over the 15 blocked rows at P: the 7th/8th order statistics both fall in band F, so the median lies in [42174, 42280] s ≈ 11h43m** (D; within-band ordering is unknown, so the median is a band-bounded interval, never a point). Over the 13 stamped legacy rows the same order statistics also fall in band F.

Censoring: every age above is a lower bound at P (upper bound for band N). None of the 15 rows has a row-level LANDED stamp in this clone, so each is `>=` its age, never a duration.

### Table 2 — per-seat read at the 2026-12-14T20:15:47Z probe (B15 seats; legs from tier B/D)

| Seat (band) | In L3 batch? | Zero-open? | Double? | Endpoint |
|---|---|---|---|---|
| git34 (N, <= 24m20s) | yes — its wave-31 study row `t_261214193338996dbb` landed in the batch (6fbca38, 20:13:32Z, M) | yes | no | Route, study-form: refilled while the blocked row stayed held; this row (a second consecutive study-form fill) landed nothing |
| git1 (S) | no | no | yes | Censored (>= 28743 s) |
| git9 (S) | no | no | yes | Censored (>= 25127 s) |
| git2, git10, git24 (A) | no | no | yes | Censored (43247-43307 s) |
| git13, git14, git16, git19, git27, git42 (F) | no | no | yes | Censored (42174-42280 s) |
| git40 (X) | no | no | yes | Censored (41473 s) |
| git21 (X) | no | no | yes | Censored (>= 40983 s; >= 68.3 h) |
| unnamed 15th row (N) | no | no | unscanned | Censored; seat and row NIC |

Non-cohort lands in the same batch: git5 (free, not in any blocked set of this series) — throughput; git41 (double, not blocked: its historical HELP row `t_26121102222091a7de` LANDED 2026-12-12T19:13:39Z, the one dated row-level exit in the tree) — throughput of a covered seat. Per-seat LANDED instants inside the 5 s batch window are unscanned (B): the three commits are 20:13:30Z-20:13:33Z (M) and the flips fall in [0, 137] s after them, bounds, not points.

### Table 3 — retention ledger of the blocked stock (dated probes; seats, 2026-12-14)

| Probe (2026-12-14) | Blocked set | Rows n | Retained | Entries | Exits (row-level) | Routes in that wave | Source |
|---|---|---:|---|---|---|---|---|
| 09:19:06Z | B11 | 11 | — | — | — | 2/11 (git14, git16) | wave-15 ledger (`studies/git14-help-escape-resolution-rate-wave15-1214.md` Table 2) |
| 12:16:44Z (wave-8) | B12 = B11 ∪ {git1} | 12 | 11/11 | +git1 | 0 | 3/12 (git1, git13, git14) | wave-21 ledger (`studies/git21-help-escape-resolution-rate-wave21-1214.md` Table 2) |
| 13:17:00Z (wave-12) | B13 = B12 ∪ {git9} | 13 | 12/12 | +git9 | 0 | 5/13 (git2,10,21,24,40) | wave-21 ledger; `studies/git40-help-escape-resolution-rate-wave12-1214.md` |
| 14:00:22Z (wave-15) | B13 | 13 | 13/13 | 0 | 0/13 (2602 s) | 2/13 (git14, git40) | wave-15/22 files |
| ~14:15:31-14:22:36Z (wave-16) | B13 | 13 | 13/13 | 0 | 0 | 1/13 (git13) | `studies/git13-blocked-seat-recovery-wave16-1214.md` via carriers |
| 15:45:32-37Z (wave-21) | B13 | 13 | 13/13 | 0 | 0/13 (6310 s) | 1/13 (git21) | wave-21 file |
| 16:15:53-16:16:01Z (wave-22) | B13 | 13 | 13/13 | 0 | 0/13 (7788 s) | 2/13 (git13, git14) | `tests/test_git14_help_escape_resolution_rate_wave22_1214.py` |
| ~19:51Z (wave-33, bracket decoded D) | B13 | 13 | 13/13 | 0 | 0/13 | 0 named | `studies/git16-blocked-seat-recovery-wave33-1214.md` |
| **20:15:47Z (wave-35, P)** | **B15 = B13 ∪ {git34, +1 unnamed}** | **15** | **13/13** | **+2 rows (+1 seat)** | **0/15** | **1/14 seats (git34, study-form)** | this file |

Retention legs (D): wave-22 probe 16:15:53Z -> P = 14394 s (3h59m54s), 13/13 retained, 0 exits. Wave-33 reading (decode 19:51:27Z-19:51:48Z) -> P = 1439-1460 s (~24m), 13/13 retained, +2 entries, 0 exits. The 09:19:06Z B11 core -> P = 39401 s (10h56m41s), 11/11 of the core retained, +git1 +git9 +git34 +1 unnamed, 0 exits. Flow identity (proven math): stock 13 rows + 2 entries - 0 exits = 15 rows; seats 13 + 1 (git34) = 14.

### Table 4 — wave-35 batch context (B, tier B; counter M/D)

| Item | Reading | Source |
|---|---|---|
| Landed in batch | 3 rows: git41 `t_261214120752c98074` (268e3a1, 20:13:30Z), git34 `t_261214193338996dbb` (6fbca38, 20:13:32Z), git5 `t_26121418080906e9fe` (2e7968e, 20:13:33Z); proofs PASS | brief + `git log` (2026-12-14) |
| Window | 2026-12-14T20:15:42Z-20:15:47Z (5 s) | brief (2026-12-14) |
| Lands touching the blocked cohort | 1/3 (git34, study-form) = 33.3%; 2/3 by non-cohort seats (git5 free, git41 double) | B+D |
| Zero-open at probe | git5, git34 (n=2); B15 ∩ Z = {git34} = 1/14 = 7.1% | brief (2026-12-14) |
| Doubles at probe | 14 seats; B15 ∩ D = 13 seats = 13/14 = 92.9% of the blocked seats | brief (2026-12-14) |
| Probe mix | claimed19 / todo31 / blocked15 | brief (2026-12-14) |
| Scoped landed | >= 1827 at P (3 new since 2026-12-14T20:11:55Z, i.e. >= 1824 then); >= 1775 at the wave-33 reading | brief (2026-12-14); `studies/git16-blocked-seat-recovery-wave33-1214.md` |
| Counter legs | ~19:51Z (>=1775) -> 20:11:55Z (>=1824) = +49; 20:11:55Z -> P = +3 (this batch) | D on quoted floors |

Probe-mix context across the day (B, from the dated carriers): 13:17:00Z claimed34/todo8/blocked13; 14:00:22Z claimed20/todo30/blocked13; 16:15:53Z claimed4/todo43/blocked13; ~19:51Z claimed4/todo46/blocked13; P claimed19/todo31/blocked15. The blocked gauge moved 13 -> 15 rows while the claimed/todo mix swung 4/46 -> 19/31: mix movement prices engine refill and reclaim, not blocked-row recovery.

### Table 5 — priced escape mechanisms with measured legs (historical cohorts, cited never pooled)

| Mechanism | Measured leg | Resolution use |
|---|---|---|
| DECIDED + re-pass | git36 HELP 2026-12-10T23:56:10Z -> DECIDED 2026-12-11T00:06:55Z (645 s) -> LANDED 00:17:08Z (613 s) = 1258 s; 11/11 re-passed, 0 re-pushes since 00:12:52Z, 11/14 = 78.6% of the 00:17:08Z-00:17:56Z wave HELP-decisive (`studies/help-release-outcomes-1210.md`, 2026-12-11; `tests/test_git13_help_blocked_durations_1214.py:242`) | the one 100% mechanism, for gate-passing grounds |
| Long-tail land | git41 `t_26121102222091a7de` HELP 2026-12-11T04:36:33Z -> LANDED 2026-12-12T19:13:39Z = 139026 s (38h37m6s), filed->LANDED 147079 s, ratio 0.945; no DECIDED/READY in-clone (`tests/test_git13_help_blocked_durations_1214.py:244,464-465`, 2026-12-14) | a row can exit with no decisive note; age alone is not the mechanism, but the exit is real |
| Repair to READY | git4 HELP 2026-12-11T11:23:39Z -> READY 12:44:28Z = 4849 s, still blocked >= 47129 s at the 2026-12-12T01:49:57Z freeze (`studies/git4-help-ready-landing-1212.md`, 2026-12-12) | READY is not a land |
| FILES re-posting | HELP7: 7 FILES rows, rounds 11-15, 0/7 by >= 82591 s (~22.9 h) at the 2026-12-12T10:24:31Z freeze (`studies/git34-pool-health-help-escalation-1212.md`, 2026-12-12) | re-posting never resolves |
| Censored carry | git5 >= 47864 s (13h17m44s) at the 2026-12-12T00:47:00Z census, no blocked row at P — exit between the two readings, instant unscanned (`tests/test_git13_help_blocked_durations_1214.py:258`) | the stock is not a closed set; exits happen unobserved |
| Route channel | 42 route events over the 13 blocked seats by the wave-21 probe (25.1% of 167 pre-probe commits), median 3 routes/seat (min 2, max 5), git21 3 routes in 16216 s (4h30m16s) — and 0 exits (`studies/git21-help-escape-resolution-rate-wave21-1214.md` Tables 3-4, 2026-12-14) | the route channel is high-volume and resolution-free |

## Findings

F1. **The row-level resolution rate on wave-35 is 0/15 = 0% at the 20:15:47Z probe, in every HELP-age band, censored.** No blocked row carries a row-level LANDED stamp in this clone. The 13 stamped legacy ages (6h58m47s to 12h01m47s) are lower bounds; the median lower bound over the 15 rows is ≈ 11h43m (band F); the 2 new rows are <= 24m20s. "0 resolved" is not "none will resolve" — it is "not yet, and no row-level escape mechanism has been applied to any of the 15 in this clone."

F2. **Seat-level recovery is real and is not row resolution.** 1/14 = 7.1% of the blocked seats (git34 — the only zero-open blocked seat) was refilled inside the 20:15:42-47Z batch while its blocked row stayed held; that refill is study-form, and this row is its second consecutive study-form fill. Counting a route as a resolution would report 1/15 = 6.7% resolved against 0/15 rows landed. The other two batch lands touch non-cohort seats (git5 free, git41 double) and are throughput: 1/3 of the batch's lands reached the blocked cohort at all.

F3. **The blocked stock grew 13 -> 15 rows with 0 exits, and the growth is structural, not an escape.** 13/13 of B13 retained over 14394 s (3h59m54s) since the wave-22 probe; +2 row entries (git34's row and one unnamed row on one of the 14 seats) since the wave-33 reading; 0 exits at every probe from 09:19:06Z to P (39401 s, 10h56m41s). The stock is sticky and the only dated row-level exit in the tree (git41's 139026 s) predates this cohort's day by 38h37m6s of hold.

F4. **13/14 = 92.9% of the blocked seats are doubles — blocked rows do not idle their seats.** Every blocked seat except git34 carries other claimed/todo rows at the probe; git41 is a double that holds no blocked row at all. A leader tracking only lands-per-wave would read a healthy board (>= 1827 scoped landed, 3 lands in this batch) while the blocked cohort's resolution rate is 0% — the same wave-throughput ≠ recovery-throughput split as `studies/git16-blocked-seat-recovery-wave33-1214.md` F4 (2026-12-14).

F5. **Resolution, when observed, is mechanism-shaped and rare; the route channel is high-volume and resolution-free.** The priced mechanisms: DECIDED+re-pass 1258 s (11/11), long-tail land 139026 s (1, no decisive note), repair-to-READY 4849 s (0/1 landed), FILES re-posting 0/7 by 82591 s. Against that, 42 route events over 13 seats by the wave-21 probe produced 0 exits. Age has never produced a resolution in this tree; the two band-N rows are the youngest and also have no escape mechanism applied.

F6. **A study-form refill is a fill (H01) and still only a route.** git34's seat was refilled twice with study rows — the wave-31 row landed in this batch and this row is the next fill — while its blocked row is held <= 24m20s. H01 is served (the seat is not idle), but no READY, no sha and no land results: the study-form route must be printed on its own label, never merged into RESOLVED and never counted as productive throughput either.

## Ranked recipe: the wave-35 resolution rule (scored; winner named)

Weights (series weights from `studies/git34-help-escape-resolution-rate-wave31-1214.md`, 2026-12-14): row-level correctness 0.30, seat utilisation 0.25, measurability 0.20, cost/safety 0.15, falsifiability 0.10. Scores 1-5.

| Rank | Rule | Row-corr | Util | Meas | Cost | Fals | Weighted |
|---|---|---|---|---|---|---|---|
| 1 (WINNER) | **Three-gauge resolution + row-level escape queue. At each probe print RESOLVED (blocked rows with their own LANDED flip), ROUTE (seats refilled while the row stayed held, with study-form refills labelled study-form) and RETAINED (B_now ∩ B_prev, ages censored). Refill zero-open blocked seats under H01 but log the land as ROUTE. Then assign each retained blocked row one explicit row-level escape this wake, chosen by ground kind: gate-passing -> DECIDED+re-pass (1258 s); real ground -> repair + new-sha READY (4849 s to READY, land still owed); FILES -> parser/brief recompute; never a re-post.** Deciding numbers: 0/15 rows resolved vs 1/14 seats refilled at P; 13/14 seats doubles so 92.9% of the stock never sees the refill loop; 42 route events and 0 exits by the wave-21 probe; git41's 139026 s is the only dated exit and it needed no note but did need the row itself to move. | 5 | 5 | 4 | 4 | 5 | **4.65** |
| 2 | **Measure-only: per-row HELP→escape clocks with censoring at each probe, bands by age; file nothing extra.** Correct clocks, leaves the 13 double seats with no clock and the stock sticky. Adopted as rule 1's instrumentation, never instead of it. | 3 | 3 | 5 | 3 | 5 | **3.60** |
| 3 (REJECTED) | **Count the in-batch refill as resolution (report "seat refilled" as resolved).** Against: would report 1/15 = 6.7% resolved against 0/15 rows landed at P; the same error at scale in the dated predecessors — wave-31's 2/9 = 22% (`studies/git34-help-escape-resolution-rate-wave31-1214.md`) and wave-12's 5/13 = 38% (`studies/git40-help-escape-resolution-rate-wave12-1214.md`) — and the day's 42 routes produced 0 exits. | 1 | 5 | 4 | 2 | 2 | **2.85** |
| 4 (REJECTED) | **Wait for HELP age to elapse / re-post until the row lands.** Against: the median blocked row at P is >= 11h43m old, 13/13 retained over 14394 s with 0 exits, and HELP7 sat 0/7 by 82591 s; git4 reached READY in 4849 s and was still blocked >= 47129 s later. Contradicts H01 (`burst/KIT_PREAMBLE.txt:19`). | 1 | 2 | 2 | 5 | 2 | **2.15** |
| 5 (REJECTED) | **Auto-release or reassign a blocked row when its seat lands (or when the seat reads zero-open).** Against: seat-free ≠ row-released (`tests/test_help_blocked_release_1210.py:147`, 2026-12-11); git34 reads zero-open at P and its blocked row is held; git41's seat routed long before its row exited 139026 s later. | 4 | 1 | 2 | 2 | 1 | **2.25** |

Arithmetic (weights 0.30/0.25/0.20/0.15/0.10): rule 1 = 1.50+1.25+0.80+0.60+0.50 = 4.65. Rule 2 = 0.90+0.75+1.00+0.45+0.50 = 3.60. Rule 3 = 0.30+1.25+0.80+0.30+0.20 = 2.85. Rule 4 = 0.30+0.50+0.40+0.75+0.20 = 2.15. Rule 5 = 1.20+0.25+0.40+0.30+0.10 = 2.25.

Winner: rule 1. It is the only rule consistent with every dated reading: 0/15 rows resolved vs 1/14 seats refilled at P (B/D, 2026-12-14); 13/13 retained with 0 exits over 14394 s since wave-22 (2026-12-14); 42 routes and 0 exits by wave-21 (2026-12-14); the one dated exit (git41, 139026 s) closed only when the row itself moved. DECIDED: rule 1, with rule 2's clocks as its instrumentation and rule 3 named as the error this series exists to stop.

Measurable check (falsifier for wave-35): at the next probe record per B15 row: HELP `at` (or band/first-seen bound), still-blocked y/n, any row-level escape note, LANDED `at`; and per seat: zero-open flag, doubles membership, refills filed/landed with form label (productive vs study-form). Rule 1 predicts: (a) 0/15 rows resolve by re-post or age alone; (b) the zero-open blocked seat (git34) is refilled again and printed ROUTE study-form, while the 13 double seats accrue no clock until an escape is assigned per row; (c) the stock stays 15 rows unless a new HELP entry or a row-level exit occurs. Three falsifiers: (a) a B15 row gains a LANDED stamp with no escape note on that row between HELP and LANDED — investigate as a phantom resolution (kit S01), not a rule win; (b) the unnamed 15th row's seat is named and it turns out to be a second git34 blocked row — band N's seat count changes and the ledger must be restated, so the wave-35 numbers are re-read before use; (c) at the probe two waves on, if the stock is still 15 rows with 0 exits while study-form refills continue on the zero-open seat only, rule 1's escape-queue step is not being executed for the 13 double seats — fix the assignment step, not the gauge.

## Limits / unscanned scope

- **Hub fields unscanned.** Per-row HELP `at`/ground/round, board `claimed_at`, per-row LANDED instants and the identity of the 15th blocked row's seat are hub-side and not in this clone (`burst/supervisor.py:102-106` drops the note `at`; the board DB is gitignored/absent, read 2026-12-14). The three batch commits are dated (20:13:30Z-20:13:33Z, M) but their flip instants inside the 5 s window are [0, 137] s bounds, never points.
- **The 15th blocked row is unnamed.** The brief says 15 rows / 14 seats and names the 14 seats; which seat holds the second row (and whether it is git34) is NIC. It is counted in B15 and band N as `+1 unnamed row` with the same <= 1460 s bound; no per-row claim is made about it.
- **The wave-33 probe instant is decoded, not quoted.** `studies/git16-blocked-seat-recovery-wave33-1214.md` brackets its probe 03:51:38Z-03:51:48Z while its carrier row `t_2612141951270119bb` decodes to 2026-12-14T19:51:27Z (consistent with its commit 0c06987 at 20:28:49Z, M); the 19:51 bracket is used here and the study's own 03:51 stamps are treated as a UTC mis-decode, flagged. The wave-33 -> wave-35 retention leg is therefore [1439, 1460] s, not a point.
- **In-series predecessor's cohort stamps are not used as ledger points.** `studies/git34-help-escape-resolution-rate-wave31-1214.md` (2026-12-14) quotes probe 2026-12-14T04:18:25Z and a blocked9 set (git1,2,9,10,13,24,27,40,41) that conflicts with the same-day measured lineage (blocked10 at 08:43:03Z -> B11 at 09:19:06Z -> B12 at 12:16:44Z -> B13 at 13:17:00Z) and with git41's 2026-12-12 exit; its decision rule and endpoint labels are cited, its cohort numbers are not pooled into Table 3.
- **Small n, one evening window, censored.** B15 n=15 rows (F 6, A 3, X 2, S 2, N 2), of which 1 refill and 0 resolutions are observed. Rates are probe-instant readings of 2026-12-14T20:15:47Z, not fleet constants; seat states between probes are invisible (the wave-33 -> wave-35 gap is ~24 min of unobserved board). The >= 1827 counter and the +49 leg between 19:51Z and 20:11:55Z are engine-side and unscanned beyond the quoted floors.
- **Bands are not pooled across cohorts.** F/A/X/S/N have different HELP windows (08:14Z-08:44:34Z stamps vs first-seen bounds vs a 24-minute entry window); only set arithmetic is shared. Historical cohorts (DECIDED wave, git4, git41, HELP7, git5) price mechanisms and are never added to B15's denominator.
- **Wave-number collision stated.** This series' wave-35 is the fill-cycle counter of the SL-GOAL help-escape-resolution-rate series (cycle443 fill2); the `wave35` label on 2026-12-12 files (e.g. `studies/git34-wave35-firstflip-1212.md`) belongs to the landing-wave series and names a different cohort.
- **Study only.** Fleet repo only; one new study file; no engine/bot code, no keys, no account ids, no blocked row edited.

## Sources (dated; reference date 2026-12-14)

Age classes per `tools/study_freshness_check.py:30,73-78` (read 2026-12-14): tool sources within 60 days of 2026-12-14; method sources within 2 years; proven math any age.

| # | Source | Date | Use |
|---|---|---|---|
| S1 | This row's brief (t_26121420231543a08b): landing batch 2026-12-14T20:15:42Z-47Z (git41 t_261214120752c98074, git34 t_261214193338996dbb, git5 t_26121418080906e9fe; proofs PASS; git41 still covered); probe claimed19/todo31/blocked15; blocked15 = 15 rows / 14 seats git1,2,9,10,13,14,16,19,21,24,27,34,40,42; doubles git1,2,9,10,13,14,16,19,21,24,27,40,41,42; zero-open git5,34; scoped landed >= 1827 (3 new since 20:11:55Z) | 2026-12-14 | Tier-B probe, batch, blocked set, doubles, zero-open, counter |
| S2 | `git log` in this clone: 268e3a1 (2026-12-14T20:13:30Z), 6fbca38 (20:13:32Z), 2e7968e (20:13:33Z), 0c06987 (20:28:49Z) | 2026-12-14 | Tier-M batch commit instants; HEAD clock |
| S3 | `tests/test_git14_help_escape_resolution_rate_wave22_1214.py` (probe 2026-12-14T16:15:53Z-16:16:01Z; B13; 13/13 retained over 7788 s; 0 exits; 2/13 routes; doubles label "undefined in-clone"; band HELP stamps F 08:31:07-08:32:53Z, A 08:14-08:15Z, git40 08:44:34Z) | 2026-12-14 | Legacy core membership; bands; doubles semantics; retention leg 14394 s |
| S4 | `studies/git21-help-escape-resolution-rate-wave21-1214.md` (2026-12-14): ledger of 7 probes with 0 exits; 42 route events / 13 seats (25.1% of 167 commits), median 3 routes per seat; git21 3 routes in 16216 s; 1/13 routed at wave-21 | 2026-12-14 | Route-channel volume; retention points 09:19:06Z-15:45:37Z |
| S5 | `studies/git16-blocked-seat-recovery-wave33-1214.md` (2026-12-14): wave-33 blocked13, probe mix claimed4/todo46/blocked13, scoped landed >= 1775, 0 exits | 2026-12-14 | Last dated blocked-stock reading before wave-35 |
| S6 | `tests/test_git13_help_blocked_durations_1214.py` (2026-12-14): git41 t_26121102222091a7de HELP 2026-12-11T04:36:33Z -> LANDED 2026-12-12T19:13:39Z = 139026 s (filed->LANDED 147079 s, ratio 0.945); git36 DECIDED+re-pass 1258 s; git4 4849 s to READY, >= 47129 s censored; git5 >= 47864 s censored; HELP7 >= 82591 s | 2026-12-14 | Priced mechanisms; the one dated row-level exit; git5's unobserved exit |
| S7 | `studies/git34-help-escape-resolution-rate-wave31-1214.md` (2026-12-14): in-series predecessor; two-gauge rule, endpoint labels land/unblock/route | 2026-12-14 | Rule lineage (cohort stamps flagged in Limits, not pooled) |
| S8 | `tests/test_git16_blocked_seat_workload_1214.py` (2026-12-14): probe 2026-12-14T08:34:28Z census (todo10 claimed35 blocked9, double git1; zero-open git13,14,16,19,27,42); F/A cohort HELP windows | 2026-12-14 | Band origins; early-day blocked10/B11 context |
| S9 | `studies/help-release-outcomes-1210.md` (2026-12-11): DECIDED+re-pass wave, git36 HELP 2026-12-10T23:56:10Z -> DECIDED 2026-12-11T00:06:55Z -> LANDED 00:17:08Z (1258 s = 645 + 613), 11/11 re-passed | 2026-12-11 | The 100% resolution mechanism |
| S10 | `studies/git4-help-ready-landing-1212.md` + `studies/own-help-to-ready-1210.md` (2026-12-12): git4 HELP 2026-12-11T11:23:39Z -> READY 12:44:28Z (4849 s), still blocked at 2026-12-12T01:49:57Z (47919 s) | 2026-12-12 | READY ≠ landed |
| S11 | `studies/git34-pool-health-help-escalation-1212.md` (2026-12-12): HELP7 7 FILES rows, rounds 11-15, 0/7 by 82515-82591 s at the 2026-12-12T10:24:31Z freeze | 2026-12-12 | Re-posting does not resolve |
| S12 | `tests/test_help_blocked_release_1210.py:139,147` (2026-12-11, via carriers): "seat-free ≠ row-released" | 2026-12-11 | Two-gauge term; rejected rule 5 |
| S13 | `burst/KIT_PREAMBLE.txt:19` (H01: "a READY or blocked row frees its seat, not its assignee") and `burst/supervisor.py:102-106` (`notes_of` drops the event `at`) | 2026-12-14 (read) | Rule under test; why hub instants are unscanned |
| S14 | `docs/MASTER_GOAL.md:3-5` (the board's own goal, quoted above) | 2026-12-14 (read) | One goal, one source (C13) |

Proven math (flagged, not counted): flow conservation (stock 13 + 2 entries - 0 exits = 15 rows); set intersections B15 ∩ L3 = {git34}, B15 ∩ Z = {git34}, B15 ∩ D = 13 seats, B15 ∩ D̄ = {git34}; median as order statistics over a stated n with band bounds; censoring as lower/upper bound; interval arithmetic (42174-42280 s, 43247-43307 s, 41473 s, 28743 s, 25127 s, >= 40983 s, <= 1460 s, 14394 s, 1439-1460 s, 39401 s, 16216 s, 139026 s, 448 s, 5 s); rates (0/15, 1/14 = 7.1%, 13/14 = 92.9%, 1/15 = 6.7%, 1/3 = 33.3%, 2/3 = 66.7%); ratios (139026/1258 = 110.5, 139026/147079 = 0.945).

In-threshold dated sources: 14 dated rows, 2026-12-11 to 2026-12-14 (all within 60 days of the 2026-12-14 reference; the >= 5 floor is met by rows S1-S5 alone).

## CHECK

`test -f studies/git34-help-escape-resolution-rate-wave35-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git34-help-escape-resolution-rate-wave35-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git34-help-escape-resolution-rate-wave35-1214.md --today 2026-12-14` (expect exit 0, no STALE line).

Scope: `git status --porcelain` shows only this new study file (the harness `opencode.json` edit is restored to HEAD, never staged).

## FILES

studies/git34-help-escape-resolution-rate-wave35-1214.md (new, this file only)