# SL-GOAL study: git10 HELP escape resolution rate — wave-43 cohort (fill15 cycle458)

Slug: `git10-help-escape-resolution-rate-wave43-1214` · Seat: git10 · Row: `t_261214225353c7e9f2` (SL-GOAL fill15, cycle458)
Study date: 2026-12-14. Censor clocks: hub probe 2026-12-14T22:47:40-48:12Z (tier B, this row's brief); landing batch same window (tier B brief reading; its 15 carrier commits are not git objects in this clone — measured at HEAD a57b216 / 22:58:55Z this run, so no tier-M stamps); this row filed 2026-12-14T22:53:53Z (row-id decode), after the probe window.

FILES: studies/git10-help-escape-resolution-rate-wave43-1214.md (new, this file only)

## STUDY note (FIRST-GO, written before the first edit on this row)

The kit names `tools/test_study_door.py` as this note's check; it does not exist in this checkout (measured 2026-12-14, `ls tools/` holds only `study_freshness_check.py`), so per the in-tree precedent (`studies/git40-help-escape-resolution-rate-wave12-1214.md:8-13`, 2026-12-14) the note ships inside the deliverable and no door pass is claimed.

- **ASKS**: one dated-source study answering the git10 fill15-cycle458 allocation: the HELP escape resolution rate on the wave-43 cohort — of the 15 HELP-blocked rows / 14 seats present at the 2026-12-14T22:47:40-48:12Z probe, how many resolve (own LANDED flip) by probe, by HELP-age band; what the 15-row landing batch that lands in the probe's own window (seats git1,3,4,8,10,11,18,20,21,26,30,35,39,45,48) does and does not count as; and which single handling rule follows with deciding numbers. Deliverable is this one new study file; no code, no other study touched.
- **BEST**: reuse-after-audit, gap only. Mechanism and legs already owned: `studies/git40-help-escape-resolution-rate-wave12-1214.md` (2026-12-14, 0/13 resolved vs 5/13 routed; two-gauge rule), `studies/git10-help-escape-resolution-rate-wave38-1214.md` (2026-12-14, 0/15 resolved vs 3/14 routed; route split 3/3 zero-open vs 0/11; same blocked seat list as wave-43), `studies/git14-help-escape-resolution-rate-wave15-1214.md` (2026-12-14, 0/13 vs 2/13; 2/2 zero-open routed vs 0/11), `studies/git34-help-escape-resolution-rate-wave31-1214.md` (2026-12-14, 0/9 resolved, 2/9 routed {git41,24}), `studies/git42-help-escape-resolution-rate-wave29-1214.md` (2026-12-14, resolution != route; route series), `studies/git24-help-escape-resolution-rate-wave6-1214.md` (2026-12-14, endpoints land/unblock/route). Gap owned here: no prior wave-43 study exists in this clone (grep 2026-12-14: 0 hits for wave-43), so nobody has read the wave-43 probe's blocked15 against its landing batch to give this cohort its resolution rate, and nobody has tied the three blocked-and-zero-open seats {git1, git10, git21} to the batch as a route reading (3/3) against the 11 not-routed blocked seats (0/11).
- **DATA**: measured 2026-12-14 in this worktree at HEAD a57b216 (22:58:55Z). Tier B = brief-supplied hub readings (probe 22:47:40-48:12Z: claimed13/todo22/blocked15; doubles git2,9,10,13,14,16,19,24,27,34,40,42; zero-open git1,3,4,8,10,11,18,20,21,26,30,35,39,45,48; blocked15/14-seat HELP originals git1,2,9,10,13,14,16,19,21,24,27,34,40,42; landing batch seats git1,3,4,8,10,11,18,20,21,26,30,35,39,45,48; scoped landed >=1863, 15 new since 22:41:48Z). Tier M = commit ceiling: `git log --all` since 22:40Z contains no wave-43 carrier commit (row ids t_2612142247xxxx absent), so the batch is tier B only — no filed instants, no per-row landed seconds, no commit->flip legs are measurable here. Tier D = row-id decode (this row filed 22:53:53Z) and stdlib `datetime` arithmetic. Hub `claimed_at`, per-row HELP `at`, per-row LANDED instants and gate states are unscanned: not in this clone (`burst/supervisor.py:102-106` `notes_of` drops the event `at`; `.superleader/` board DB gitignored/absent). Blocked-row resolution is therefore reported as censored bounds, never as points.
- **PLAN**: (1) pin B15 (15 rows / 14 seats), L15 (15 rows, same window) and the zero-open set; intersect them; (2) recompute ages and censoring bounds from the quoted clocks; (3) results tables with n + rates/medians, bounds never points where the stamp is a window; (4) ranked resolution rule with deciding numbers; (5) limits/unscanned scope; (6) checker sub-agent runs the brief CHECK + freshness + suite.
- **DONE-10/10**: this file exists; >=5 dated citations; question, method (row sets + time fields, bands), results tables (n + medians/rates), ranked recipe with deciding numbers, limits stated; `git status --porcelain` shows only this file added by this row (the pre-existing harness `opencode.json` edit is left unstaged and never committed); full suite green.

## Question

At the 2026-12-14T22:47:40-48:12Z probe, 15 rows sit HELP-blocked on 14 seats (git1,2,9,10,13,14,16,19,21,24,27,34,40,42) while 15 rows land in the probe's own window on seats git1,3,4,8,10,11,18,20,21,26,30,35,39,45,48 (proofs PASS; scoped landed >=1863, 15 new since 22:41:48Z). What is the HELP escape resolution rate on this wave-43 cohort — i.e. how many of those 15 blocked rows have actually resolved (own LANDED flip, per row-id) by the probe, by HELP-age band, and what does the overlap {git1, git10, git21} (blocked seats that also landed a row in the batch) count as? Sub-questions: (a) is the resolution rate non-zero at probe, or is 0/15 the honest reading? (b) does seat-level routing inflate the row-level rate, and by how much? (c) what handling rule follows, with deciding numbers?

Terms, as the tree defines them: a HELP-blocked row has an open HELP ask (`studies/git16-help-escalation-threshold-1210.md:16-24`, 2026-12-10); "open" for a seat is `todo+claimed+running` (`studies/git22-zero-open-seat-detector-1210.md:25`, 2026-12-10), so a blocked row does not count as open and the seat reads zero-open while still holding it. Resolved = the row's own LANDED flip observed per row-id; a new READY, a seat taking a replacement row, and a status relabel are not resolution (`studies/git24-help-escape-resolution-rate-wave6-1214.md`, 2026-12-14; `studies/git42-blocked-row-recovery-rate-1214.md`, 2026-12-14). Route = the seat is refilled with a replacement row while the blocked row still stands; "doubles" is this brief's word and is undefined in-clone (precedent: `studies/git11-claimed-to-land-cycle-time-wave16-1214.md:415`, 2026-12-14), so the second row's kind on a doubled seat is unscanned.

One-line answer: **the row-level resolution rate at the 2026-12-14T22:47:40-48:12Z probe is 0/15 = 0% in every HELP-age band, censored; no blocked row has its own LANDED flip in this clone. Seat-level recovery did happen — 3/14 = 21.4% of the blocked seats (git1, git10, git21) landed replacement rows in the batch while their blocked rows stayed held — but that is a route, not a resolution, and counting it as one would report 21.4% resolved when the truth is 0/15 rows landed. The route split is 3/3 = 100% of zero-open blocked seats vs 0/11 = 0% of the rest. DECIDED: print the two gauges side by side (seat-free vs row-held, with route on its own line) and close each blocked row only by its own LANDED flip.**

## Method

Row sets (all dates 2026-12-14; B = brief hub reading, D = `datetime`-derived interval, recomputed 2026-12-14; M = commit ceiling only where noted):

- **Blocked set B15** (this allocation): git1,2,9,10,13,14,16,19,21,24,27,34,40,42 — 14 seats carrying 15 blocked rows, tier B, at probe 22:47:40-48:12Z. Per-row HELP `at`, grounds and gate states are NIC in this clone.
- **Landed batch L15** (this brief): 15 rows landed 2026-12-14T22:47:40-48:12Z on seats git1,3,4,8,10,11,18,20,21,26,30,35,39,45,48 — exactly the brief's zero-open list — tier B, proofs PASS. The batch window coincides with the probe window, so "by the probe" and "in the batch" are the same instant for the route reading; the batch's carrier commits are not git objects in this clone (measured at HEAD a57b216, 22:58:55Z), so no tier-M landed seconds exist here.
- **Intersection I3 = B15 ∩ L15 (seats)**: {git1, git10, git21}, n=3, tier B. These three seats landed a replacement row in the batch while still holding a blocked row — the route reading. They are exactly the blocked seats that are also zero-open: B15 ∩ zero-open = {git1, git10, git21}. The other 12 batch seats (git3,4,8,11,18,20,26,30,35,39,45,48) hold no blocked row — refill only.
- **Complement C11**: B15 seats \ L15 seats = {git2,9,13,14,16,19,24,27,34,40,42}, n=11. These seats did not land in the batch and remain blocked-only at probe.
- **Doubles read** (tier B, semantics unscanned): 12 doubled seats (git2,9,10,13,14,16,19,24,27,34,40,42); B15 ∩ doubles = 12 seats (all blocked seats except git1, git21); B15 \ doubles = {git1, git21} — these two hold exactly one row each (the blocked one) if the doubles list is exhaustive for two-row seats. Arithmetic consequence stated as a bound, not a fact: 15 rows on 14 seats means exactly one blocked seat holds two blocked rows; that seat is NIC, and if the doubles list is exhaustive the candidates are bounded to the 12 blocked ⋂ doubles seats.
- **Prior cohorts reused as mechanism data, never pooled** (all dated 2026-12-14 unless noted): wave-12 (git40, probe 13:17Z, blocked13, 0/13 resolved, 5/13 routed {git2,10,21,24,40}), wave-15 (git14, probe 14:00:22Z-26Z, blocked13, 0/13 resolved, 2/13 routed, route split 2/2 zero-open vs 0/11), wave-29 (git42, probe 18:47:26-43Z, blocked14/13 named, 0/13 named resolved, 3/13 named seats routed {git1,13,42}), wave-31 (git34, probe 04:18:25Z, blocked9, 0/9 resolved, 2/9 routed {git41,24}), wave-32 (git2 brief, blocked15 already), wave-33 (git16, blocked13, 0/13 escaped), wave-38 (git10, probe 21:16:10Z-20Z, blocked15/14 seats — the same list as wave-43 — 0/15 resolved, 3/14 routed {git1,2,10}).

Time fields: `t_HELP` (B; cohort windows or band labels, never per-row points in this clone) -> `t_escape` (DECIDED / repair / new READY / route) -> `t_LANDED` (NIC for blocked rows; tier B window only for the batch) -> probe 22:47:40-48:12Z. A leg whose either stamp is absent is censored at the probe and reported as `>= X s`, never interpolated. Board `claimed_at` is unscanned everywhere.

Bands (by HELP age at the 2026-12-14T22:47:40Z probe window start; ages are lower bounds over the 32 s window, tier D where stamped):

- **F fresh round-4** (HELP 2026-12-14T08:31:07Z-08:32:53Z, tier B via `tests/test_git16_blocked_seat_workload_1214.py:143`): git13,14,16,19,27,42 — age 51287-51393 s (14h14m47s-14h16m33s) at probe, censored.
- **A aged** (HELP 2026-12-14T08:14Z-08:15Z, tier B, same carrier): git2,10,24 — age 52360-52420 s (14h32m40s-14h33m40s) at probe, censored.
- **S stock-era** (the blocked stock first swept 2026-12-14T08:52:39Z, tier B via `studies/git16-blocked-seat-recovery-wave33-1214.md:44`): git2,10,13,14,16,19,21,24,27,40,42 — age 50101-50133 s (13h55m01s-13h55m33s) at probe, censored.
- **E wave-entry** (rows that entered the stock after the 08:52:39Z sweep, tier B via `studies/git16-blocked-seat-recovery-wave33-1214.md:44` and `studies/git40-help-escape-resolution-rate-wave12-1214.md:146`): git1 (newly blocked in wave-12, 13:06Z-13:15Z window — age >= 34360 s, >= 9h32m40s, bounded by the batch end) and git9 (HELP bounded only by the 16:58:01Z probe — age >= 20979 s, >= 5h49m39s).
- **W wave-31-era entry**: git34, named in the blocked set since the fill9-cycle438 brief (tier B, `studies/git3-double-landing-wave31-rework-1214.md:95,152`); its day bracket "blocked interval between land 1 (09:58:17Z) and the rescue (19:21:53Z)" = 33816 s (9h23m36s, tier B, same file:143) is cited, but its per-row HELP instant is NIC, so git34 is counted in B15 without an age.
- **U unresolved 15th row**: seat and HELP stamp both NIC; counted in B15 without an age.

Bands overlap by construction (F/A/E are row-cohort bands; S is the stock-era band those rows sit inside; W and U are entries with no dated cohort stamp). Without double counting, B15's 15 rows decompose as F 6 + A 3 + E 2 + S-only 2 (git21, git40) + W 1 + U 1 = 15, and the 14 seats are the same 15 rows' seats with one seat carrying two rows (see Limits). Band route rates are counts over n<=6, printed for completeness only; the only stable readings are the totals 0/15 and 3/14.

## Results

### Table 1 — resolution rate by HELP-age band at the 2026-12-14T22:47:40-48:12Z probe

| Band | Rows (B15) | n | Resolved (own LANDED flip) by probe | Rate at probe | Routed in batch (B15 ∩ L15 seats) | Rate routed | Still blocked at probe |
|---|---|---:|---|---|---|---|---|
| F fresh round-4 (08:31-08:33Z HELP) | git13,14,16,19,27,42 | 6 | 0 | 0% (censored at 51287-51393 s) | 0 | 0% | 6 |
| A aged (08:14-08:15Z HELP) | git2,10,24 | 3 | 0 | 0% (censored at 52360-52420 s) | 1 (git10) | 1/3 = 33.3% | 3 |
| S stock-era (swept 08:52:39Z) | git2,10,13,14,16,19,21,24,27,40,42 | 11 | 0 | 0% (censored at 50101-50133 s) | 1 (git21) | 1/11 = 9.1% | 11 |
| E wave-entry (post-sweep entries) | git1, git9 | 2 | 0 | 0% (censored at >=34360 s / >=20979 s) | 1 (git1) | 1/2 = 50% | 2 |
| W wave-31-era entry | git34 | 1 | 0 | 0% (age NIC) | 0 | 0% | 1 |
| U unresolved 15th row | seat + HELP stamp NIC | 1 | 0 | 0% (age NIC) | 0 | 0% | 1 |
| **Total B15** | all blocked rows at probe | **15** | **0** | **0/15 = 0%** | **3 seats** | **3/14 seats = 21.4%** | **15** |

### Table 2 — per-seat read at the probe (B15 rows; legs from tier B/D)

| Seat (band) | In L15 batch? | Replacement row filed (D) -> landed (B) | Blocked row still held (B) | Endpoint |
|---|---|---|---|---|
| git1 (E) | yes | filed NIC -> landed in batch window 22:47:40-48:12Z | yes — row held | Route |
| git10 (A) | yes | filed NIC -> landed in batch window 22:47:40-48:12Z | yes — row held; seat also doubled (kind NIC) | Route |
| git21 (S-only) | yes | filed NIC -> landed in batch window 22:47:40-48:12Z | yes — row held | Route |
| git3,4,8,11,18,20,26,30,35,39,45,48 | yes | n/a — hold no blocked row | n/a | Refill only (12 seats) |
| git2 (A) | no | n/a | yes — row held, age 52360-52420 s | Censored |
| git9 (E) | no | n/a | yes — row held, age >= 20979 s | Censored |
| git13,14,16,19,27,42 (F) | no | n/a | yes — rows held, ages 51287-51393 s | Censored |
| git24 (A) | no | n/a | yes — row held, age 52360-52420 s | Censored |
| git27 (F/S) | no | n/a | yes — row held | Censored |
| git34 (W) | no | n/a | yes — row held, age NIC | Censored |
| git40 (S-only) | no | n/a | yes — row held, band label only | Censored |
| U 15th row | no | n/a | yes — row held, seat NIC | Censored |

Replacement-row legs are not measurable here: the batch's filed instants and commit stamps are not in this clone (tier B window only), so no filed->land median is claimed — unlike wave-38's median 7524 s, which cannot be carried. Per-row LANDED instants for any blocked row are NIC; the three routed seats are known to have landed in the batch (tier B), and their blocked rows stayed held (tier B).

### Table 3 — blocked-stock retention ledger (tier B stamps, tier D intervals to probe 22:47:40Z; 0 exits all day)

| Reading | Stock | Interval to probe | Retained | Entries | Exits |
|---|---|---|---|---|---|
| 08:34:28Z carrier probe (`tests/test_git16_blocked_seat_workload_1214.py:142`) | blocked9 | 51192 s (14h13m12s) | count bound only: the next enumerated reading (08:52:39Z, 11 seats) is the first superset identity list; no per-row carry-forward asserted | 9 rows -> 15 rows = +6 entries, 0 exits | 0 |
| 08:52:39Z 11-seat sweep (`studies/git16-blocked-seat-recovery-wave33-1214.md:44`) | blocked11 seats / 11 rows | 50101 s (13h55m01s) | 11/11 retained (same ids enumerated in S) | +3 seats (git1, git9, git34) +1 row (U) -> 14 seats / 15 rows | 0 |
| 09:19:06Z cohort (via `studies/git14-help-escape-resolution-rate-wave15-1214.md:151`) | blocked11 | 48514 s (13h28m34s) | 11/11 | +2 then +2 | 0 |
| 13:17:00Z cohort (`studies/git40-help-escape-resolution-rate-wave12-1214.md`) | blocked13 | 34240 s (9h30m40s) | 13/13 | +2 rows (git34, U) | 0 |
| 16:58:01Z cycle436 probe (`studies/git16-blocked-seat-recovery-wave33-1214.md:44`) | blocked13 | 20979 s (5h49m39s) | 13/13 | +2 rows -> 15 | 0 |
| 19:41:26Z wave-32 brief (`studies/git2-refill-claim-latency-wave32-1214.md:14`) | blocked15 | 11174 s (3h06m14s) | 15/15 | 0 | 0 |
| 21:16:10Z wave-38 probe (`studies/git10-help-escape-resolution-rate-wave38-1214.md`) | blocked15 | 5490 s (1h31m30s) | 15/15 | 0 | 0 |
| Prior printed legs (S3) | blocked11 -> blocked13 | 16876 s (11/11), 6218 s (12/12), 2602 s (13/13) | all retained | +2, +1, 0 | 0 |

### Table 4 — probe recon and batch context (tiers as marked)

| Item | Reading | Tier |
|---|---|---|
| Probe board counts | claimed13 / todo22 / blocked15 | B (brief) |
| Blocked share | 15/50 = 30.0% (claimed+todo+blocked = 13+22+15) | D (from B counts) |
| Landing batch | 15 rows, 22:47:40-48:12Z (same window as the probe), seats git1,3,4,8,10,11,18,20,21,26,30,35,39,45,48; 15 new since 22:41:48Z | B (brief) |
| Scoped landed | >=1863 | B (brief) |
| This row | filed 22:53:53Z (row-id decode of t_261214225353c7e9f2), after the probe window (53:53 > 48:12) — a post-batch fill, not part of L15 | D |

Deciding numbers (recomputed 2026-12-14):

- **Resolution rate at probe = 0/15 = 0% in every band, censored.** No blocked row carries a row-level LANDED stamp in this clone; stamped ages are 50101-52420 s (13h55m-14h34m) and the entry-censored rows are >= 20979 s / >= 34360 s, with git34 and the 15th row uncensored-only-as-NIC. The honest reading is "0 resolved of 15", not a final rate.
- **Seat-level route = 3/14 = 21.4%**, and it is a route, not a resolution. git1, git10 and git21 landed replacement rows in the batch while their blocked rows stayed held — the same two-gauge split as wave-15 (2/13), wave-29 (3/13 named) and wave-38 (3/14). Counting the route as a resolution would overstate the rate by 21.4 percentage points (3/14 vs 0/15).
- **The route is entirely a zero-open-seat phenomenon: 3/3 = 100% of zero-open blocked seats routed, 0/11 = 0% of the rest.** The three blocked seats in the batch are exactly the blocked seats with no open row; the same split was printed at wave-15 (2/2 vs 0/11, `studies/git14-help-escape-resolution-rate-wave15-1214.md:283`, 2026-12-14). The refill loop reaches a blocked seat only when the seat gauge reads zero-open — kit H01's "a READY or blocked row frees its seat, not its assignee" (`burst/KIT_PREAMBLE.txt:19`, read 2026-12-14) works at the seat gauge and never at the row gauge.
- **The batch did not rescue any blocked row by proximity.** The batch's 15 landings fall inside the probe's own window (22:47:40-48:12Z) while all 15 blocked rows stay blocked through it — batch membership is per-row READY state, not seat-neighbourhood; the same observation as the wave-12 batch (14 landings in 9 minutes, 13 blocked rows untouched, `studies/git40-help-escape-resolution-rate-wave12-1214.md:243-247`, 2026-12-14).
- **The blocked stock has never lost a row today.** Across the 08:34:28Z, 08:52:39Z, 09:19:06Z, 13:17:00Z, 16:58:01Z, 19:41:26Z and 21:16:10Z readings the exits column is 0 in every generation; the stock grew 9 rows -> 15 rows by entries only. Blocked share 15/50 = 30.0% at probe. Resolution in this tree has only ever been observed mechanism-shaped, never age-shaped: DECIDED+re-pass 11/11 in 1258 s (2026-12-11, `studies/help-release-outcomes-1210.md`); repair to READY in 4849 s with 0/1 landed within 47919 s (2026-12-12, `studies/git4-help-ready-landing-1212.md`); and FILES re-posting 0/7 by 82515 s (2026-12-12, `studies/git34-pool-health-help-escalation-1212.md`). No age band in the wave-43 cohort has any escape leg yet, so none can be quoted as a rate.
- **Route is the fastest "escape" and the only false one.** The wave-43 routes (git1, git10, git21) free their seats inside the batch window while their blocked rows hold for hours — the same false-escape shape as git40's wave-12 route (531 s, row still blocked >=485 s).

## Findings

F1. **The row-level resolution rate on wave-43 is 0/15 = 0% at the 22:47:40-48:12Z probe, in every HELP-age band, censored.** No blocked row carries a row-level LANDED stamp in this clone. The 13 banded ages (50101-52420 s stamped; >= 20979 / >= 34360 s entry-censored) are lower bounds; none is a duration. A probe reading "0 resolved" means "not yet, and no escape mechanism has been applied", never "none will resolve".

F2. **Seat-level recovery is real and is not row resolution.** 3/14 blocked seats (git1, git10, git21) landed replacement rows in the batch while their blocked rows stayed held — the same two-gauge split as `studies/git27-help-landed-recovery-1214.md` (2026-12-14: 5/5 topic seats landed new rows and stayed in blocked11) and `tests/test_help_blocked_release_1210.py:139,147` (2026-12-11: "seat-free ≠ row-released"). Conflating the gauges would report 21.4% resolved when 0% of rows landed.

F3. **The refill loop only reaches blocked seats through the zero-open gauge.** All three routed seats are exactly the blocked seats in zero-open; the other 11 blocked seats got nothing from the batch (0/11). The batch emptied seats because fifteen filed rows landed in its window — seat recovery is a fill-drain phenomenon, and a blocked row on a zero-open seat is what makes the seat eligible; the row itself is never touched by the loop.

F4. **The batch did not resolve any blocked row by proximity.** Fifteen landings in the probe's own window while all 15 blocked rows stayed blocked through it — a blocked row is passed over regardless of what its seat lands.

F5. **The blocked stock is a growing queue with a zero exit rate, and its share is flat.** 9 rows at 08:34:28Z -> 15 rows at 22:47:40Z (+6 entries, 0 exits): 5 of the entries are identifiable (git1, git9, git34, U and one more within the 13->15 growth), the 2 that grew blocked9 to the 11-seat sweep at 08:52:39Z are NIC. Blocked share 15/50 = 30.0% at probe vs 15/61 = 24.6% at the wave-32 probe (`studies/git10-help-escape-resolution-rate-wave38-1214.md:289`, 2026-12-14) — the stock is not draining at the rate it grows.

F6. **Resolution is mechanism-shaped, and the mechanism must be chosen by ground kind, not by age.** Gate-passing rows resolve via DECIDED+re-pass (1258 s sole leg); real-ground rows reach READY in 4849 s (3.85x) and still may not land (0/1 in 47919 s); FILES rows do not resolve at all by waiting (0/7 by 82515 s). The wave-43 cohort's per-row grounds are NIC, so no mechanism can be assigned to any of the 15 yet — which is itself the finding: classification is the missing step, not time.

## Ranked recipe: the wave-43 resolution rule (scored; winner named)

Weights: row-level correctness 0.30, seat utilisation 0.25, measurability 0.20, cost/safety 0.15, falsifiability 0.10. Scores 1-5.

| Rank | Rule | Row-corr | Util | Meas | Cost | Fals | Weighted |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 (WINNER) | **Two-gauge close with route on its own line: at every probe print (a) seat-free/refilled count and (b) blocked-row count with HELP age censored (`>=`), and resolve each blocked row only by its own LANDED flip; report routed seats (seat refilled, row held) as a third line, never merged.** Deciding numbers: 0/15 rows resolved vs 3/14 seats routed at the 2026-12-14T22:47:40-48:12Z probe; route split 3/3 zero-open blocked seats vs 0/11 others; 13/13 retained over 34240 s at the 13:17Z cohort with 0 exits; blocked rows hold 50101-52420 s while the batch refills 12 free seats in its own window. | 5 | 5 | 4 | 4 | 5 | **4.65** |
| 2 | **Mechanism-first classification then escape: quote ground + kind on first HELP; FILES -> parser recompute/brief rewrite same wake; real ground -> repair+READY (4849 s) or DECIDED+re-pass (1258 s); kinds 3-5 -> the escalation ladder.** Correct mechanism, but needs per-row grounds, which are NIC for B15. Adopted as rule 1's next step for each of the 15, not instead of it. | 5 | 4 | 3 | 4 | 4 | **4.10** |
| 3 | **Measure-only: per-row HELP->escape clocks with censoring at each probe, bands by age; file nothing extra.** Correct clocks, leaves seats idle and rows held. Adopted as rule 1's instrumentation. | 3 | 3 | 5 | 3 | 5 | **3.60** |
| 4 (REJECTED) | **Count the seat route as resolution (report "landed a replacement" as resolved).** Against: would report 3/14 (21.4%) resolved against 0/15 rows landed — a 21.4-point overstatement; repeats the seat-vs-row error named in `studies/git27-help-landed-recovery-1214.md` (2026-12-14) and `studies/git4-help-ready-landing-1212.md` (2026-12-12, READY reached, row never landed, 47919 s). | 1 | 5 | 4 | 2 | 2 | **2.85** |
| 5 (REJECTED) | **Wait for HELP age to elapse / re-post count to climb before acting.** Against: 0 exits across every generation today with the oldest stock at 50101 s; FILES rows 0/7 by 82515 s (2026-12-12); contradicts H01 (`burst/KIT_PREAMBLE.txt:19`, read 2026-12-14). | 1 | 2 | 2 | 5 | 2 | **2.15** |

Winner: rule 1. It is the only rule consistent with all three dated readings: 0/15 rows resolved vs 3/14 seats routed at 22:47:40-48:12Z (B/D, 2026-12-14), the 3/3 vs 0/11 route split (B/D, 2026-12-14, same shape as wave-15's 2/2 vs 0/11), and 0 exits across the whole day's retention ledger (B/D, 2026-12-14). DECIDED: rule 1, with rule 2's classification as the next step per blocked row and rule 3's clocks as its instrumentation.

Measurable check (falsifier for wave-43): for each of the 15 B15 rows record HELP `at` (or band label), seat's next-row filed `at`, board `claimed_at` (or worktree-created proxy, labelled), LANDED `at` (row-level), and still-blocked y/n, in age bands (<30 min, 30-180 min, >180 min). Rule 1 predicts: 0/15 rows resolve by re-post or age alone; the 3 routed seats stay routed with their blocked rows held until a row-level escape mechanism is applied; any B15 row that gains a LANDED stamp does so only after a DECIDED note (gate-passing) or a new-sha READY (real ground), never after a status flip or a re-post. Two falsifiers: (a) a B15 row landing with no escape note between HELP and LANDED — investigate as a phantom resolution (kit S01), not a rule win; (b) the exit column staying 0 at the next two probes while the entry column keeps growing — rule 1's "row-level close" step is then not being executed and the route is being misread as closure (same as git4's 47919 s standing READY).

## Limits / unscanned scope

- **Hub fields unscanned.** Per-row HELP `at`/ground, board `claimed_at`, per-row LANDED instants for all 15 blocked rows, and gate states are hub-side and not in this clone (`burst/supervisor.py:102-106` drops note `at`; `.superleader/` board DB is gitignored/absent, read 2026-12-14). Bands F/A/S/E exist only where a dated tier-B stamp names the row's cohort; git34 and the 15th row are counted in B15 without an age.
- **Batch stamps are not measurable here.** The 15 landing carriers are not git objects in this clone (checked at HEAD a57b216, 22:58:55Z): the batch is tier B only (brief reading window 22:47:40-48:12Z plus the seat list). No filed instants, no per-row landed seconds, and no commit->flip legs exist here, so no replacement-row filed->land median is claimed — wave-38's median 7524 s is not carried.
- **The 15th row's seat is NIC.** 15 rows on 14 seats forces exactly one doubly-blocked seat by arithmetic, but no in-clone source names it; the candidates are bounded to the 12 blocked ⋂ doubles seats if the brief's doubles list is exhaustive for two-row seats. git1 and git21 hold exactly one row each (B15 \ doubles). No per-seat identity is claimed.
- **"Doubles" semantics are unscanned.** The word is brief-tier and undefined in-clone (precedent: `studies/git11-claimed-to-land-cycle-time-wave16-1214.md:415`, 2026-12-14); whether a doubled seat's second row is todo, claimed, landed or blocked is not read here, and the only claims made from it are set bounds (B15 \ doubles = {git1, git21} hold one row each).
- **Small n, one evening, censored.** B15 n=15 rows on 14 seats (F 6, A 3, E 2, W 1, U 1, S 11 overlapping), of which 3 routes and 0 resolutions are observed. Rates are probe-instant readings of 2026-12-14T22:47:40-48:12Z, not fleet constants; seat states between probes are invisible; the 0/15 is a censored lower bound at 50101-52420 s for stamped rows, not a final rate.
- **Cohorts are not pooled.** Wave-12, -15, -29, -31, -32, -33 and -38 are cited as mechanism and retention evidence with their own stamps; their row identities overlap (git1,2,9,10,13,14,16,19,21,24,27,40,42 persist across the day) but their HELP windows differ by hours, and no historical row is added to B15's denominator.
- **No prior wave-43 study exists in this clone** (grep for "wave-43"/"wave43" across studies, 2026-12-14: 0 hits), so this is the first measurement of this facet on wave-43; nothing is duplicated and no sibling's numbers are reused as this cohort's.
- **Proven math (flagged, not counted):** flow conservation (a stock changes only by entries minus exits on that row); ordinary median of a stated n; set intersections B15 ∩ L15 (seats) = {git1, git10, git21}; set difference B15 \ doubles = {git1, git21}; set-difference arithmetic (14 seats - 3 routed = 11); censoring as lower bound; interval arithmetic over the probe window (51287-51393, 52360-52420, 50101-50133, 51192, 50101, 48514, 34240, 20979, 11174, 5490 s); ratios 51192/16876 = 3.03, 15/50 = 30.0%, 3/14 = 21.4%; subtraction across UTC timestamps.

In-threshold tally: 18 dated sources, 2026-12-10 to 2026-12-14 (all within 60 days for tool rows; method rows within 2 years).

## Sources (dated; reference date 2026-12-14)

Age classes per `tools/study_freshness_check.py` (read 2026-12-14): tool sources within 60 days of 2026-12-14; method sources within 2 years; proven math any age.

| # | Source | Date | Use |
|---|---|---|---|
| S1 | This row's brief (t_261214225353c7e9f2, SL-GOAL fill15 cycle458; row-id decode filed 2026-12-14T22:53:53Z): probe 22:47:40-48:12Z (claimed13/todo22/blocked15); doubles git2,9,10,13,14,16,19,24,27,34,40,42; zero-open git1,3,4,8,10,11,18,20,21,26,30,35,39,45,48; blocked15/14-seat HELP originals git1,2,9,10,13,14,16,19,21,24,27,34,40,42; landing batch seats git1,3,4,8,10,11,18,20,21,26,30,35,39,45,48; scoped landed >=1863 (15 new since 22:41:48Z) | 2026-12-14 | Tier-B probe + batch + blocked set + intersection + scoped base |
| S2 | `studies/git40-help-escape-resolution-rate-wave12-1214.md:52,93,137,146` (probe 2026-12-14T13:17Z; blocked13; 0/13 resolved; 5/13 routed {git2,10,21,24,40}; git1 newly blocked in wave-12; ranked rule 4.65) | 2026-12-14 | Wave-12 precedent cohort; two-gauge rule; E band stamp for git1 |
| S3 | `studies/git10-help-escape-resolution-rate-wave38-1214.md:79,157,179-181,231` (probe 2026-12-14T21:16:10Z-20Z; blocked15/14 seats, the same list as wave-43; 0/15 resolved; 3/14 routed {git1,2,10}; route split 3/3 zero-open vs 0/11; retention ledger; this row's share comparison 15/50 = 30.0% vs 15/61 = 24.6%) | 2026-12-14 | Wave-38 precedent cohort (same facet, same seat); retention ledger |
| S4 | `studies/git14-help-escape-resolution-rate-wave15-1214.md:137,151-153,283` (probe 2026-12-14T14:00:22Z-26Z; blocked13; 0/13 resolved; 2/13 routed {git14,40}; retention 11/11 over 16876 s, 6218 s, 2602 s, 0 exits; "2/2 zero-open blocked seats routed vs 0/11 others") | 2026-12-14 | Route-split precedent; retention ledger method |
| S5 | `studies/git42-help-escape-resolution-rate-wave29-1214.md` (probe 2026-12-14T18:47:26-43Z; blocked14 / 13 named seats; 0/13 named resolved; 3/13 named seats routed {git1,13,42}; resolution != route) | 2026-12-14 | Wave-29 precedent cohort; route event series |
| S6 | `studies/git34-help-escape-resolution-rate-wave31-1214.md:53,86-89` (probe 2026-12-14T04:18:25Z; blocked9; 0/9 resolved; 2/9 routed {git41,24}; batch 04:12:13Z-04:13:10Z) | 2026-12-14 | Wave-31 precedent cohort; W band membership for git34 |
| S7 | `studies/git16-blocked-seat-recovery-wave33-1214.md:44,60` (blocked13; 0/13 escaped; E5: 11-seat stock first swept 2026-12-14T08:52:39Z still blocked at the 16:58:01Z cycle436 probe; stock grew 11 -> 13 by two HELP entries git1, git9) | 2026-12-14 | Stock-era band stamps; retention ledger; E band entries |
| S8 | `studies/git3-double-landing-wave31-rework-1214.md:95,143,152` (git9 and git34 named in the blocked-15 set; git34's blocked interval land1 09:58:17Z -> rescue 19:21:53Z; git34's own wave-31 study owns the HELP-escape rate) | 2026-12-14 | git34 membership and bracket |
| S9 | `studies/git24-help-escape-resolution-rate-wave6-1214.md` (escape endpoints land/unblock/route; probe 2026-12-14T11:17Z; 0/12 resolved, 3/12 routed {git2,21,24}) | 2026-12-14 | Endpoint definitions; wave-6 cohort |
| S10 | `tests/test_git16_blocked_seat_workload_1214.py:142-146,179-182` (carrier asserts: probe 2026-12-14T08:34:28Z todo10/claimed35/blocked9, zero-open git13,14,16,19,27,42; fresh cohort HELP 08:31:07Z-08:32:53Z, 0/6 at 95-201 s; aged 3/3 at 1168-1228 s) | 2026-12-14 | F/A cohort stamps in-clone (tier M test carrier) |
| S11 | `studies/help-release-outcomes-1210.md` (2026-12-11: DECIDED+re-pass wave, git36 HELP 2026-12-10T23:56:10Z -> DECIDED 00:06:55Z -> LANDED 00:17:08Z, 1258 s) | 2026-12-11 | Historical resolution mechanism |
| S12 | `studies/git4-help-ready-landing-1212.md` (2026-12-12: git4 HELP 2026-12-11T11:23:39Z -> READY 12:44:28Z, 4849 s; still blocked at 2026-12-12T01:49:57Z, 47919 s) | 2026-12-12 | Real-ground mechanism; READY != landed |
| S13 | `studies/git34-pool-health-help-escalation-1212.md` (2026-12-12: HELP7, 7 FILES rows, rounds 11-15, 0/7 released by 2026-12-12T10:24:31Z, stamped ages 82515-82591 s) | 2026-12-12 | Re-posting does not resolve |
| S14 | `studies/git27-help-landed-recovery-1214.md` (2026-12-14: 5/5 topic seats landed new rows 09:34:04Z-09:34:17Z and stayed in blocked11 at 09:35:45Z) and `tests/test_help_blocked_release_1210.py:139,147` (2026-12-11: "seat-free ≠ row-released") | 2026-12-14 / 2026-12-11 | Two-gauge term |
| S15 | `burst/supervisor.py:102-106` (read 2026-12-14: `notes_of` keeps `by` + note, drops event `at`) | 2026-12-14 (read) | Why hub instants are unscanned |
| S16 | `burst/KIT_PREAMBLE.txt:19` (read 2026-12-14: H01, "a READY or blocked row frees its seat, not its assignee") | 2026-12-14 (read) | The rule under test |
| S17 | `tools/study_freshness_check.py:30,73-78` (read 2026-12-14: 60-day tool window, 2-year method window) | 2026-12-10 | Dating rules |
| S18 | `studies/git11-claimed-to-land-cycle-time-wave16-1214.md:415` (2026-12-14: "'doubles' is the brief's word and is undefined in-clone") | 2026-12-14 | Doubles semantics limitation |

## CHECK

`test -f studies/git10-help-escape-resolution-rate-wave43-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git10-help-escape-resolution-rate-wave43-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git10-help-escape-resolution-rate-wave43-1214.md --today 2026-12-14` (expect exit 0, no STALE line).

Scope: `git status --porcelain` shows only this study file added by this row (the pre-existing harness `opencode.json` edit is left unstaged and never committed, per the in-tree precedent `studies/git10-help-escape-resolution-rate-wave38-1214.md:405-406`, 2026-12-14).

## FILES

studies/git10-help-escape-resolution-rate-wave43-1214.md (new, this file only)
