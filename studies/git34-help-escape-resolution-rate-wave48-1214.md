# SL-GOAL study: git34 HELP escape resolution rate — wave-48 cohort (fill6 cycle466)

Slug: `git34-help-escape-resolution-rate-wave48-1214` · Seat: git34 · Row: `t_2612150027278d565b` (SL-GOAL fill6, cycle466)

Study date: 2026-12-15. Censor clocks: wave-48 probe instant unscanned in this clone (the brief gives probe counts, no probe timestamp; tier B); this row filed 2026-12-15T00:27:27Z (row-id decode, tier D) — ages below are censored at filing, so every age is a lower bound at filing and an upper bound is probe-age + (filing − probe), with that gap unscanned; predecessor clock wave-47 landing window 2026-12-15T00:01:17Z-00:01:26Z (tier B, `studies/git19-blocked-seat-recovery-wave47-1214.md:5`, 2026-12-15). Probe mix claimed26/todo20/blocked15; scoped landed >=1901 (tier B, this brief, 2026-12-15).

FILES: studies/git34-help-escape-resolution-rate-wave48-1214.md (new, this file only)

## STUDY note (FIRST-GO, written before the first edit on this row — the row is a study row, so the note lives on its only file)

The kit names `tools/test_study_door.py` as this note's check; it does not exist in this checkout (measured 2026-12-15, `ls tools/` holds only `study_freshness_check.py`), so per the in-tree precedent (`studies/git19-blocked-seat-recovery-wave47-1214.md:11`, 2026-12-15) the note ships inside the deliverable and no door pass is claimed. DECIDED: no separate gates file — the brief allows only this one new study file, so the gates live in DONE-10/10 below and the CHECK section; an extra file would itself fail DONE WHEN 3.

- **ASKS**: one dated-source study answering the git34 fill6-cycle466 allocation: the HELP escape resolution rate on the wave-48 cohort — of the 15 HELP-blocked rows / 14 seats present at the wave-48 probe, how many resolve (own LANDED flip) by probe, by HELP-age band; what the sole zero-open blocked seat (git34, this seat) and its study-form refill by this row count as; and what handling rule follows, with deciding numbers. Seat git34 itself holds a HELP original and reads zero-open at probe, so this fill is study-only: no blocked row is edited, no engine/bot code changes.
- **BEST**: reuse-after-audit, gap only. Mechanism, bands and endpoints already owned: `studies/git14-help-escape-resolution-rate-wave45-1214.md` (2026-12-14, 0/15 resolved vs 5/14 routed, band stamps), `studies/git19-blocked-seat-recovery-wave47-1214.md` (2026-12-15, the immediately preceding cohort: identical blocked list, 1/14 seat escape-by-land git19, aged-only), `studies/git34-help-escape-resolution-rate-wave41-1214.md` (2026-12-14, in-series predecessor: study-form route labelled, priced mechanisms), `studies/git14-help-escape-resolution-rate-wave32-1214.md` (2026-12-14, the one measured exception 1/15, so no lifetime-0 claim). Gap owned here: nobody has joined the wave-48 probe (claimed26/todo20/blocked15, scoped >=1901, zero-open git5,7,28,32,34,44) to the blocked15 — the first wave-48 reading of B∩zero-open as exactly {git34}, the git19→git34 rotation of the sole zero-open blocked seat and of the doubles list, and the retention of the identical blocked set from wave-47 to wave-48.
- **DATA**: measured 2026-12-15 in this worktree. Tier B = this row's brief (`t_2612150027278d565b`): probe claimed26/todo20/blocked15; blocked15 rows / 14 seats git1,2,9,10,13,14,16,19,21,24,27,34,40,42 HELP originals (cite, do not edit); doubles git1,2,3,9,10,13,14,16,19,21,24,27,40,42; zero-open git5,7,28,32,34,44; scoped landed >=1901. No wave-48 landing set is named in the brief, so a probe route rate is unscanned — only the filing route (this row refilling git34) is observable. Tier M = `git log --all` measured 2026-12-15T00:41Z: 0 commits matching wave48/cycle466. Tier D = row-id filing decode (2026-12-15T00:27:27Z) and stdlib `datetime` interval recomputation this run. Hub `claimed_at`, per-row HELP `at`/ground, per-row LANDED instants and the seat holding the 15th blocked row are unscanned: not in this clone (`burst/supervisor.py:102-106` `notes_of` drops the event `at`).
- **PLAN**: (1) pin B15, zero-open Z6, doubles D14 and their intersections; (2) join B48 to B47 (identical list) and recompute censored HELP ages at filing from the wave-45 band stamps; (3) results tables with n + rates/medians, bounds never points; (4) ranked resolution rule with deciding numbers; (5) limits/unscanned scope; (6) checker sub-agent runs the brief CHECK, the freshness tool and the full suite.
- **DONE-10/10**: this file exists; >=5 dated citations (S1-S15); question, method (row sets + time fields + bands), results tables (n + medians/rates), ranked recipe with deciding numbers, limits stated; `git status` shows only this file; full suite green with the pass count on the RESULT line.

## Question

At the wave-48 probe the board reads claimed26/todo20/blocked15, with 15 HELP-blocked rows on seats git1,2,9,10,13,14,16,19,21,24,27,34,40,42, doubles on git1,2,3,9,10,13,14,16,19,21,24,27,40,42, and zero-open seats git5,7,28,32,34,44 (tier B, this brief, 2026-12-15). What is the HELP escape resolution rate on this wave-48 cohort — how many of those blocked rows have actually resolved (own LANDED flip, per row-id) by probe, by HELP-age band — what does the sole zero-open blocked seat (git34) and its study-form refill by this row count as, and what handling rule follows, with deciding numbers? Sub-questions: (a) is the rate non-zero at probe, or is 0/15 the honest reading? (b) does seat-level routing inflate the row-level rate, and by how much this wave? (c) did the blocked stock change at all since wave-47 (2026-12-15T00:01:17Z-00:01:26Z window)?

Terms, as the tree defines them: a HELP-blocked row has an open HELP ask (`studies/git16-help-escalation-threshold-1210.md:16-24`, 2026-12-10); "open" for a seat is `todo+claimed+running` (`studies/git22-zero-open-seat-detector-1210.md:25`, 2026-12-10), so a blocked row does not count as open and the seat reads zero-open while still holding it. Resolved = the row's own LANDED flip observed per row-id; a new READY, a seat refill and a status relabel are not resolution (`studies/git24-help-escape-resolution-rate-wave6-1214.md`, 2026-12-14; `studies/git14-help-escape-resolution-rate-wave45-1214.md:22`, 2026-12-14). Route = the seat was refilled while its blocked row stayed held; a study-form refill is printed as study-form ROUTE, never as resolution (`studies/git34-help-escape-resolution-rate-wave41-1214.md:22-24`, 2026-12-14).

One-line answer: **the row-level resolution rate at the wave-48 probe is 0/15 = 0% in every HELP-age band, censored — the identical blocked15 set is still listed at probe, so no blocked row had its own LANDED flip by probe. Seat-level recovery observed by filing is 1/14 = 7.1% (git34, the sole zero-open blocked seat, refilled study-form by this row while its blocked row stayed held) — a route, not a resolution; the probe route rate itself is unscanned because the brief names no wave-48 landing set. DECIDED: print RESOLVED / ROUTE / RETAINED as three separate numbers at every probe, label study-form refills as study-form ROUTE, and assign each retained doubled blocked row an explicit row-level escape — ranked recipe rule 1.**

## The board's own goal (quoted, not rewritten by this file)

> "**Done means: a new user, with only Python and git, points the kit at their own repository and their own agents, and a lead agent plans, hands out, checks and lands work without a person in the loop**, using only free infrastructure." — `docs/MASTER_GOAL.md:3-5`, read 2026-12-15.

This study serves that goal through the leader's blocked-row rule: a seat whose row is HELP-blocked must not idle (H01, `burst/KIT_PREAMBLE.txt:19`, read 2026-12-15), and a leader must never read a seat's refill — productive or study-form — as the blocked row's resolution.

## Method

Row sets (all dates 2026-12-15 unless stated; B = brief hub reading, D = `datetime`-derived, recomputed 2026-12-15; M = `git log` measured in clone):

- **Blocked set B15** (this allocation): git1,2,9,10,13,14,16,19,21,24,27,34,40,42 — 14 seats carrying 15 blocked rows (HELP originals, cite-do-not-edit), tier B, at the wave-48 probe. This list is identical, seat for seat, to the wave-47 blocked set at the 2026-12-15T00:01:17Z-00:01:26Z window (`studies/git19-blocked-seat-recovery-wave47-1214.md:15,47`, 2026-12-15) and to the wave-45/wave-46 lists (2026-12-14). Per-row HELP `at`, ground and gate state are unscanned in this clone.
- **Zero-open set Z6** (this brief): git5,7,28,32,34,44 — the six seats emptied by routing-out/lease-expiry that this fill cycle staffs with study rows. **B15 ∩ Z6 = {git34}**, n=1 seat (1/14 = 7.1% of blocked seats). The other five zero-open seats hold no blocked row.
- **Doubles set D14** (this brief): git1,2,3,9,10,13,14,16,19,21,24,27,40,42. **B15 ∩ D14 = 13 seats** (all blocked seats except git34); **B15 \ D14 = {git34}** — the same seat as B15 ∩ Z6. So this wave the three gauges coincide on one seat: B∩zero-open = B\doubles = {git34} (tier D over tier-B lists). "Doubles" semantics are undefined in-clone (precedent `studies/git14-help-escape-resolution-rate-wave45-1214.md:157`, 2026-12-14); only set membership is used.
- **Rotation vs wave-47** (tier B lists, tier D join, 2026-12-15): at wave-47 zero-open was {git4,8,11,19,31} and B∩Z47 = {git19} (`studies/git19-blocked-seat-recovery-wave47-1214.md:47`, 2026-12-15); at wave-48 B∩Z48 = {git34}. The sole zero-open blocked seat rotated git19 -> git34, and the doubles list swapped exactly git19 <-> git34 (wave-47 D included git34, excluded git19; wave-48 D includes git19, excludes git34). git19 landed a replacement row at wave-47 and was refilled, so by wave-48 it carries open rows and reads doubled, not zero-open.
- **Landed set L48**: not named in the brief (tier B absence). Scoped landed >=1901 at wave-48 vs >=1897 at wave-47 is a floor delta of +4 (tier B both, 2026-12-15) — floors, not an exact land count, and the identities of the lands in between are unscanned, so no B∩L route rate at probe is claimed. The only route observable in-clone is by filing: this row (`t_2612150027278d565b`) refills git34 study-form at filing 2026-12-15T00:27:27Z (tier D).
- **Prior cohorts reused as mechanism data, never pooled** (all 2026-12-14 unless noted): wave-45 (0/15 resolved, 5/14 routed), wave-43 (0/15, 3/14), wave-41 git34 (0/13, study-form routes), wave-32 (1/15 measured re-land git34 in 33816 s — the series' one exception), wave-47 (2026-12-15, seat escape-by-land 1/14 git19, row resolution 0/15 — different endpoint label, cited not pooled).

Time fields: `t_HELP` (tier B cohort windows carried from wave-45, never per-row points in this clone) -> `t_escape` (DECIDED / repair / new READY / route) -> `t_LANDED` (unscanned for blocked rows; tier B window only for the wave-47 batch) -> probe (instant unscanned) -> filing 2026-12-15T00:27:27Z (tier D). A leg whose either stamp is absent is censored and reported as `>=`, never interpolated. Board `claimed_at` is unscanned everywhere.

Bands (by HELP age; stamps tier B via wave-45 carriers, ages tier D recomputed at filing 2026-12-15T00:27:27Z, which is exactly the wave-45 probe start 2026-12-14T23:17:13Z + 4214 s):

- **F fresh round-4** (HELP 2026-12-14T08:31:07Z-08:32:53Z): git13,14,16,19,27,42 — age 57274-57380 s (15h54m34s-15h56m20s) at filing, censored. n=6.
- **A aged** (HELP 2026-12-14T08:14Z-08:15Z): git2,10,24 — age 58347-58407 s (16h12m27s-16h13m27s) at filing, censored. n=3.
- **S-only stock-era** (swept 2026-12-14T08:52:39Z, not in F/A): git21,40 — age 56088 s (15h34m48s) at filing, censored. n=2. (The overlapping S band of 11 seats at 56088 s is the wave-45 framing; the non-overlapping decomposition below uses S-only.)
- **E wave-entry**: git1 (HELP window 2026-12-14T13:06Z-13:15Z) age >= 40347 s (>= 11h12m27s); git9 (HELP bounded only by the 2026-12-14T16:58:01Z probe) age >= 26966 s (>= 7h29m26s). n=2.
- **W wave-31-era entry**: git34, HELP instant unscanned (named in the blocked set since wave-31, 2026-12-14). n=1, counted in B15 without an age.
- **U unresolved 15th row**: seat and HELP stamp both unscanned (15 rows on 14 seats forces one doubly-blocked seat; which seat is NIC). n=1, counted without an age.

Non-overlapping decomposition: F 6 + A 3 + S-only 2 + E 2 + W 1 + U 1 = 15 rows. Median: 13 of the 15 rows carry a dated band stamp; their ages order as git9 (>= 26966 s) < git1 (>= 40347 s) < S-only 56088 s (x2) < F 57274-57380 s (x6) < A 58347-58407 s (x3), so the median (7th of 13) lies inside the F window — **median stamped HELP age at filing is in 57274-57380 s** (tier D over tier B; a bound on the median, not a per-row point). Every blocked seat's HELP age at filing is also >= 17161 s (4h46m1s), since all 14 seats were already blocked at the wave-32 latest probe bound 2026-12-14T19:41:26Z (`studies/git19-blocked-seat-recovery-wave47-1214.md:50,69`, 2026-12-15) and filing minus that bound is 17161 s (tier D). Band F at wave-47's window was the same window minus 1570 s (filing − window start, tier D).

## Results

### Table 1 — resolution rate by HELP-age band at the wave-48 probe (ages censored at filing 2026-12-15T00:27:27Z)

| Band | Rows (B15) | n | Resolved (own LANDED flip) by probe | Rate at probe | Route observed by filing | Still blocked at probe |
|---|---|---:|---|---|---|---|
| F fresh round-4 (08:31-08:33Z HELP) | git13,14,16,19,27,42 | 6 | 0 | 0% (censored at 57274-57380 s) | 0 observed | 6 |
| A aged (08:14-08:15Z HELP) | git2,10,24 | 3 | 0 | 0% (censored at 58347-58407 s) | 0 observed | 3 |
| S-only stock-era (swept 08:52:39Z) | git21,40 | 2 | 0 | 0% (censored at 56088 s) | 0 observed | 2 |
| E wave-entry (post-sweep) | git1, git9 | 2 | 0 | 0% (censored at >=40347 s / >=26966 s) | 0 observed | 2 |
| W wave-31-era entry | git34 | 1 | 0 | 0% (age NIC) | 1 study-form (this row refills git34 at filing) | 1 |
| U unresolved 15th row | seat + HELP stamp NIC | 1 | 0 | 0% (age NIC) | 0 observed | 1 |
| **Total B15** | all blocked rows at probe | **15** | **0** | **0/15 = 0%** | **>=1 seat observed** | **15** |

"0 observed" in the route column means no route is named in the brief and no wave-48 landing set exists in this clone — it is an unscanned lower bound (the >=1901 floor rose at least 4 over the wave-47 floor, identities NIC), not proof that no other blocked seat routed between probe and filing. The resolved column is exact at probe: the blocked15 list at probe is by definition the set of rows not yet resolved at probe.

### Table 2 — per-seat read at the wave-48 probe (B15 seats; legs tier B/D)

| Seat (band) | Zero-open? | Double? | Endpoint |
|---|---|---|---|
| git34 (W, age NIC) | yes | no | Route, study-form: refilled by this row at filing while its blocked row stays held; this row lands no resolution |
| git13,14,16,19,27,42 (F, 57274-57380 s) | no | yes | Censored |
| git2,10,24 (A, 58347-58407 s) | no | yes | Censored |
| git21,40 (S-only, 56088 s) | no | yes | Censored |
| git1 (E, >=40347 s) | no | yes | Censored |
| git9 (E, >=26966 s) | no | yes | Censored |
| U 15th row (seat NIC) | unscanned | unscanned | Censored, counted in B15 |

Non-cohort context: the other five zero-open seats (git5,7,28,32,44) hold no blocked row; each is staffed by its own fill6-cycle466 study row (this brief's allocation, 2026-12-15) — refills of free seats, not HELP routes, and not counted in any B15 denominator.

### Table 3 — blocked-stock retention ledger (tier B stamps; 0 exits at every reading)

| Reading | Stock | Interval to wave-48 filing | Retained vs B48 | Entries since previous reading | Exits (row-level) | Source |
|---|---|---|---|---|---|---|
| 2026-12-14T22:47:40Z wave-43 probe | blocked15 / 14 seats | 5987 s (1h39m47s) before filing | 15/15 rows, identical list | 0 | 0 | `studies/git10-help-escape-resolution-rate-wave43-1214.md` (2026-12-14) via wave-45 Table 3 |
| 2026-12-14T23:17:13Z wave-45 probe | blocked15 / 14 seats, identical list | 4214 s (1h10m14s) | 15/15 | 0 | 0 | `studies/git14-help-escape-resolution-rate-wave45-1214.md:30,97` (2026-12-14) |
| 2026-12-14T23:31:55Z wave-46 probe | blocked15, identical list | 3332 s (55m32s) | 15/15 | 0 | 0 | wave-45 persistence leg (tier B, 2026-12-14) |
| 2026-12-15T00:01:17Z wave-47 window | blocked15 / 14 seats, identical list | 1570 s (26m10s) | 15/15 | 0 | 0 | `studies/git19-blocked-seat-recovery-wave47-1214.md:47,57` (2026-12-15) |
| **wave-48 probe (this brief)** | **blocked15 / 14 seats, identical list** | **probe instant unscanned; filing 2026-12-15T00:27:27Z** | **—** | **0** | **0 by probe** | this file (tier B) |

Retention legs (tier D): the blocked stock has held the identical 15 rows / 14 seats from the wave-43 probe 2026-12-14T22:47:40Z through the wave-48 filing — 5987 s at filing, 0 entries, 0 exits. Wave-47's one seat escape-by-land (git19, 2026-12-15T00:01:17Z-00:01:26Z) did not remove git19's blocked row: git19 is still in B48, now doubled. Seat routes rotate (git19 at wave-47 -> git34 at wave-48); the blocked rows themselves do not move.

### Table 4 — wave-48 probe recon (tiers as marked)

| Item | Reading | Tier |
|---|---|---|
| Probe board counts | claimed26 / todo20 / blocked15 (total 61 rows) | B (brief) |
| Blocked share | 15/61 = 24.6% (claimed 26/61 = 42.6%, todo 20/61 = 32.8%) | D (from B counts) |
| Zero-open seats | git5,7,28,32,34,44 (6 seats); B∩Z = {git34} = 1/14 blocked seats = 7.1% | B lists, D intersection |
| Doubles | 14 seats listed; B∩D = 13 blocked seats = 92.9%; B\D = {git34} | B lists, D intersection |
| Sole-gauge identity | B∩zero-open = B\doubles = {git34} (one seat, three lists) | D over B |
| Scoped landed | >=1901 (floor +4 vs wave-47 floor >=1897, 2026-12-15; exact new lands and identities unscanned) | B (briefs) |
| Git clock | 0 commits matching wave48/cycle466 in `git log --all`, measured 2026-12-15T00:41Z — no tier-M wave-48 stamps | M |
| This row | filed 2026-12-15T00:27:27Z (row-id decode of `t_2612150027278d565b`); refills git34 study-form — the one route observed by filing | D |

Deciding numbers (recomputed 2026-12-15):

- **Resolution rate at probe = 0/15 = 0% in every band, censored.** The identical blocked15 set is re-listed at wave-48 probe and was re-listed at wave-47 (2026-12-15) and wave-46 (+882 s after wave-45, 2026-12-14): 0 exits across every reading from 2026-12-14T22:47:40Z to the wave-48 filing. Stamped ages at filing are 26966-58407 s lower bounds with median stamped age in 57274-57380 s; git34 and the 15th row are unstamped. "0 resolved" means "not yet, and no row-level escape mechanism observable in this clone has been applied to any of the 15" — never a lifetime claim (wave-32's measured git34 re-land in 33816 s, `studies/git14-help-escape-resolution-rate-wave32-1214.md`, 2026-12-14, is the standing counterexample).
- **Route observed by filing = 1/14 seats = 7.1%** (git34 study-form, this row); the probe route rate is unscanned (no landing set in the brief). Counting the filing route as a resolution would overstate the rate by 7.1 points this wave (1/14 vs 0/15) — small only because exactly one blocked seat is zero-open; at wave-45 the same error overstated by 35.7 points (5/14, `studies/git14-help-escape-resolution-rate-wave45-1214.md:116`, 2026-12-14).
- **The route-eligible blocked seat rotated.** Wave-47's sole zero-open blocked seat was git19 (it landed a replacement row in the 2026-12-15T00:01:17Z-00:01:26Z window and was refilled cycle464); wave-48's is git34, and the doubles list swapped git19 <-> git34 exactly (tier B lists both waves, 2026-12-15). The refill loop reaches exactly the zero-open blocked seat — 1/1 this wave by filing (study-form), 1/1 at wave-47 by land — and none of the 13 doubled blocked seats in either wave has a route observable here. A zero-open blocked seat is a rotating single-seat slot, not a stock drain.
- **13/14 = 92.9% of blocked seats are doubles at wave-48.** The refill loop structurally cannot reach these seats through the zero-open gauge (kit H01, `burst/KIT_PREAMBLE.txt:19`, read 2026-12-15, frees the seat, not the row); only an explicit per-row escape (DECIDED+re-pass, repair+new-sha READY, FILES parser recompute) can move their rows. Their censored ages (F 57274-57380 s, A 58347-58407 s at filing) have produced 0 exits.
- **Blocked share fell only by denominator.** 15/61 = 24.6% at wave-48 vs 15/62 = 24.2% at wave-47 (claimed22/todo25/blocked15, 2026-12-15) vs 15/59 = 25.4% at wave-45 (2026-12-14): the numerator is 15 at every reading; claimed+todo moved around it. The scoped-landed floor rose >=1897 -> >=1901 (+4 floor delta, identities unscanned) while the blocked stock stayed at 15 — throughput is not recovery.
- **Resolution, when observed historically, is mechanism-shaped** (cited, never pooled): DECIDED+re-pass git36, 1258 s, 11/11 (`studies/help-release-outcomes-1210.md`, 2026-12-11); repair-to-READY git4, 4849 s, still blocked >= 47919 s (`studies/git4-help-ready-landing-1212.md`, 2026-12-12); FILES re-posting 0/7 by >= 82515 s (`studies/git34-pool-health-help-escalation-1212.md`, 2026-12-12). No wave-48 blocked row carries any of these legs in this clone, so no mechanism rate is claimable for B48.

## Findings

F1. **The row-level resolution rate on wave-48 is 0/15 = 0% at probe, in every HELP-age band, censored.** The identical blocked15 set is listed at the wave-48 probe, at wave-47 (2026-12-15T00:01:17Z-00:01:26Z window) and at wave-46; 0 exits from 2026-12-14T22:47:40Z (wave-43) through the wave-48 filing (5987 s, tier D). A probe reading of 0 resolved means "not yet, and no escape mechanism observable in this clone", never "none will resolve".

F2. **Seat-level recovery observed by filing is 1/14 = 7.1% and is a route, not a resolution.** git34 — the only zero-open blocked seat — is refilled study-form by this row while its blocked row stays held. Conflating the gauges would report 7.1% resolved when 0/15 rows landed; at wave-45 the same conflation cost 35.7 points. The probe route rate is unscanned (the brief names no landing set), so 1/14 is an observed lower bound by filing, not an exact probe rate.

F3. **The route-eligible slot rotates; the stock does not drain.** Wave-47's sole zero-open blocked seat was git19 (landed a replacement row in-window, refilled cycle464, doubled by wave-48); wave-48's is git34, with the doubles list swapping git19 <-> git34 exactly. Each wave exactly one blocked seat is reachable by the zero-open refill loop, and reaching it leaves its blocked row in B15 — git19 is the proof: escaped-by-land at wave-47, still blocked at wave-48.

F4. **Landed ≠ zero-open ≠ resolved, again.** git19 landed at wave-47 and reads doubled (not zero-open) at wave-48; git34 reads zero-open at wave-48 with no land of its own named in the brief. "Landed", "seat-free" and "row-resolved" are three different reads (wave-45's git11 break, `studies/git14-help-escape-resolution-rate-wave45-1214.md:118`, 2026-12-14, is the same lesson on the other side).

F5. **13/14 blocked seats are doubled, so stock drain cannot come from the refill loop.** Only git34 is reachable by refill this wave; the other 13 seats' blocked rows (ages censored at 26966-58407 s at filing, median stamped 57274-57380 s) move only by a per-row escape mechanism, none of which is observable for B48 in this clone. DECIDED classification by ground kind is the missing step, not time.

F6. **A study-form refill is a fill (H01) and still only a route.** git34's seat is refilled with a study row — this row — while its blocked row is held with no stamped age. H01 is served (the seat is not idle), but no READY, no sha and no land results: the study-form route is printed on its own label, never merged into RESOLVED and never counted as productive throughput (same reading as wave-41's git34 route, `studies/git34-help-escape-resolution-rate-wave41-1214.md:149`, 2026-12-14).

## Ranked recipe: the wave-48 resolution rule (scored; winner named)

Weights (series weights from `studies/git14-help-escape-resolution-rate-wave45-1214.md:138`, 2026-12-14): row-level correctness 0.30, seat utilisation 0.25, measurability 0.20, cost/safety 0.15, falsifiability 0.10. Scores 1-5.

| Rank | Rule | Row-corr | Util | Meas | Cost | Fals | Weighted |
|---|---|---|---|---|---|---|---|
| 1 (WINNER) | **Three-gauge resolution + row-level escape queue for the doubled seats. At each probe print RESOLVED (blocked rows with their own LANDED flip), ROUTE (seats refilled while the row stayed held, study-form labelled) and RETAINED (B_now ∩ B_prev, ages censored). Refill the zero-open blocked seat under H01 but log it as ROUTE. Then assign each of the 13 doubled retained rows one explicit escape this wake by ground kind: gate-passing -> DECIDED+re-pass (1258 s); real ground -> repair + new-sha READY (4849 s to READY, land still owed); FILES -> parser/brief recompute; never a re-post.** Deciding numbers: 0/15 rows resolved vs >=1/14 seats routed by filing at wave-48; B∩zero-open = B\doubles = {git34} (1/14) vs 13/14 doubled; retention 15/15 with 0 exits from 2026-12-14T22:47:40Z to filing (5987 s); the route slot rotated git19 (wave-47) -> git34 (wave-48) with the doubles swap; 42 route events and 0 exits by the wave-21 probe (2026-12-14). | 5 | 5 | 4 | 4 | 5 | **4.65** |
| 2 | **Mechanism-first classification then escape: quote ground + kind on first HELP; FILES -> parser recompute same wake; real ground -> repair+READY or DECIDED+re-pass; kinds 3-5 -> escalation ladder.** Correct mechanism, but needs per-row grounds, which are unscanned for B48. Adopted as rule 1's next step per row, not instead of it. | 5 | 4 | 3 | 4 | 4 | **4.10** |
| 3 | **Measure-only: per-row HELP->escape clocks with censoring at each probe, bands by age; file nothing extra.** Correct clocks, leaves the zero-open seat idle one filing cycle and the 13 doubled rows untouched. Adopted as rule 1's instrumentation. | 3 | 3 | 5 | 3 | 5 | **3.60** |
| 4 (REJECTED) | **Count the seat route as resolution (report "seat refilled" as resolved).** Against: would report 1/14 (7.1%) resolved against 0/15 rows landed at wave-48, and 5/14 (35.7%) at wave-45 (2026-12-14); git19 escaped-by-land at wave-47 and is still in B48 — the route demonstrably does not close the row. | 1 | 5 | 4 | 2 | 2 | **2.85** |
| 5 (REJECTED) | **Wait for HELP age to elapse / re-post until the row lands.** Against: 0 exits across every reading 2026-12-14T08:34:28Z-2026-12-15 filing with median stamped age now 57274-57380 s; FILES rows 0/7 by 82515 s (2026-12-12); contradicts H01 (`burst/KIT_PREAMBLE.txt:19`, read 2026-12-15). | 1 | 2 | 2 | 5 | 2 | **2.15** |

Arithmetic (weights 0.30/0.25/0.20/0.15/0.10): rule 1 = 1.50+1.25+0.80+0.60+0.50 = 4.65. Rule 2 = 1.50+1.00+0.60+0.60+0.40 = 4.10. Rule 3 = 0.90+0.75+1.00+0.45+0.50 = 3.60. Rule 4 = 0.30+1.25+0.80+0.30+0.20 = 2.85. Rule 5 = 0.30+0.50+0.40+0.75+0.20 = 2.15.

Winner: rule 1. It is the only rule consistent with every dated reading: 0/15 rows resolved at wave-48 probe (tier B, 2026-12-15) with the identical set retained from wave-47 (tier B, 2026-12-15); the single-seat route slot rotating git19 -> git34 with its doubles swap (tier B/D, 2026-12-15); 13/14 doubled blocked seats unreachable by refill (tier B/D, 2026-12-15); and the priced mechanisms (1258 s DECIDED+re-pass 11/11, 2026-12-11; 4849 s repair-to-READY 0/1 landed, 2026-12-12). DECIDED: rule 1, with rule 2's classification as the next step per retained row and rule 3's clocks as its instrumentation.

Measurable check (falsifier for wave-48): at the next probe record per B15 row: HELP `at` (or band/first-seen bound), still-blocked y/n, any row-level escape note, LANDED `at`; and per seat: zero-open flag, doubles membership, refills filed/landed with form label (productive vs study-form). Rule 1 predicts: (a) 0/15 rows resolve by age or re-post alone; (b) git34's blocked row is still held at the next probe even if this study row lands (route, not resolution — the git19 wave-47->48 pattern); (c) the next route-eligible blocked seat is whichever seat next reads zero-open ∩ B, and the stock stays 15 rows unless a row-level escape or a new HELP entry occurs. Three falsifiers: (a) a B15 row gains a LANDED stamp with no escape note on that row between HELP and LANDED — investigate as a phantom resolution (kit S01), not a rule win; (b) git34's blocked row leaves B15 with no escape note — the route was misread as closure and Table 1 must be restated; (c) at two further probes the stock is still 15 with 0 exits while study-form refills continue on the zero-open seat only — rule 1's escape-queue step is not being executed for the 13 doubled seats; fix the assignment step, not the gauge.

## Limits / unscanned scope

- **Hub fields unscanned.** Per-row HELP `at`/ground/round, board `claimed_at`, per-row LANDED instants for all 15 blocked rows, gate states, the wave-48 probe instant, the wave-48 landing set, and the identity of the lands behind the >=1901 floor are hub-side and not in this clone (`burst/supervisor.py:102-106` drops the note `at`; the board DB is gitignored/absent, read 2026-12-15). No wave-48 commit exists in `git log --all` (measured 2026-12-15T00:41Z), so all wave-48 timings are tier B/D only.
- **Probe route rate is unscanned, by filing route is a lower bound.** The brief names no wave-48 landing set (unlike wave-47, whose 5 lands are named). ">=1/14 routed by filing" (git34, this row) is the only observed route; other blocked seats may have routed between probe and filing behind the +4 floor delta (identities NIC) — Table 1's route column is printed as observed, never as exact.
- **Resolved is exact at probe, censored after.** Rows listed blocked at probe have by definition not resolved by probe (0/15 exact). Between probe and filing a row could in principle resolve unobserved; nothing in this clone evidences one, and git34's own blocked row is held at filing (this row is study-only over it).
- **The 15th row's seat is NIC.** 15 rows on 14 seats forces exactly one doubly-blocked seat by arithmetic; no in-clone source names it. If the doubles list is exhaustive for two-row seats, candidates are bounded to the 13 B∩D seats. No per-seat identity is claimed, and git34 (not doubled) cannot be assumed to hold it.
- **"Doubles" semantics are unscanned.** The word is brief-tier and undefined in-clone (precedent `studies/git14-help-escape-resolution-rate-wave45-1214.md:157`, 2026-12-14); whether a doubled seat's second row is todo, claimed, landed or blocked is not read here. Only set membership and the git19<->git34 swap are claimed, without a causal reading of what a double is.
- **Ages are carried bounds, not wave-48 measurements.** Band stamps are tier B from wave-45 carriers (2026-12-14); wave-48 ages are those stamps + 4214 s to filing (tier D). The probe instant is unscanned, so ages at probe are <= the filing ages printed here by the unscanned probe->filing gap. The median is a band-bounded interval (F window), never a per-row point.
- **Small n, censored, endpoints not pooled.** B15 n=15 rows (F 6, A 3, S-only 2, E 2, W 1, U 1); rates are probe-instant readings of 2026-12-15, not fleet constants. Wave-47's 1/14 is a seat escape-by-land in a named window; wave-48's >=1/14 is a study-form refill observed by filing — different endpoints, cited side by side, never pooled into one rate. Historical mechanism cohorts (git36 DECIDED wave, git4, HELP7) price escapes and are never added to B48's denominator.
- **Wave-number collision stated.** This series' wave-48 is the fill-cycle counter of the SL-GOAL help-escape-resolution-rate series (cycle466 fill6); other wave labels name different cohorts.
- **Study only.** Fleet repo only; one new study file; no engine/bot code, no keys, no account ids, no blocked row edited. The five sibling fill6-cycle466 studies (git5,7,28,32,44, this brief's allocation, 2026-12-15) are other rows' files and are not duplicated or reused here.

## Sources (dated; reference date 2026-12-15)

Age classes per `tools/study_freshness_check.py:30,73-78` (read 2026-12-15): tool sources within 60 days of 2026-12-15; method sources within 2 years; proven math any age.

| # | Source | Date | Use |
|---|---|---|---|
| S1 | This row's brief (`t_2612150027278d565b`, SL-GOAL fill6 cycle466; row-id decode filed 2026-12-15T00:27:27Z): probe claimed26/todo20/blocked15; blocked15/14-seat HELP originals git1,2,9,10,13,14,16,19,21,24,27,34,40,42; doubles git1,2,3,9,10,13,14,16,19,21,24,27,40,42; zero-open git5,7,28,32,34,44; scoped landed >=1901 | 2026-12-15 | Tier-B probe, blocked set, doubles, zero-open, intersections, scoped floor |
| S2 | `studies/git19-blocked-seat-recovery-wave47-1214.md:5,15,47,50,57,69` (window 2026-12-15T00:01:17Z-00:01:26Z; probe claimed22/todo25/blocked15; identical blocked list; zero-open git4,8,11,19,31; doubles incl. git34 excl. git19; scoped >=1897; all 14 seats blocked since wave-32 bound 2026-12-14T19:41:26Z) | 2026-12-15 | Predecessor cohort; retention join; rotation base; aged lower bound |
| S3 | `studies/git14-help-escape-resolution-rate-wave45-1214.md:22,30,41-50,97,116-118,138,157` (probe 2026-12-14T23:17:13Z; 0/15 resolved; 5/14 routed; F/A/S/E/W/U bands and stamps; median F window; wave-46 persistence +882 s) | 2026-12-14 | Band stamps; endpoint definitions; retention ledger base; recipe weights |
| S4 | `studies/git10-help-escape-resolution-rate-wave43-1214.md` (probe 2026-12-14T22:47:40Z; blocked15 identical list; 0/15 resolved; 3/14 routed) | 2026-12-14 | Earliest identical-list reading in Table 3 |
| S5 | `studies/git34-help-escape-resolution-rate-wave41-1214.md:12-16,22-24,149` (in-series predecessor; study-form route label; priced mechanisms table) | 2026-12-14 | Study-form ROUTE precedent for git34 |
| S6 | `studies/git14-help-escape-resolution-rate-wave32-1214.md` (1/15 measured re-land git34 in 33816 s vs 0/15 relayed) | 2026-12-14 | Standing counterexample to any lifetime-0 claim |
| S7 | `tests/test_git16_blocked_seat_workload_1214.py:142-146` (carrier stamps: F HELP 2026-12-14T08:31:07Z-08:32:53Z; A HELP 08:14Z-08:15Z) | 2026-12-14 | F/A cohort stamps in-clone |
| S8 | `studies/git16-blocked-seat-recovery-wave33-1214.md:44` (11-seat stock first swept 2026-12-14T08:52:39Z) | 2026-12-14 | S-band stamp |
| S9 | `studies/help-release-outcomes-1210.md` (2026-12-11: git36 HELP 2026-12-10T23:56:10Z -> DECIDED -> LANDED, 1258 s, 11/11 re-passed) | 2026-12-11 | DECIDED+re-pass mechanism leg |
| S10 | `studies/git4-help-ready-landing-1212.md` (2026-12-12: git4 HELP -> READY 4849 s, still blocked >= 47919 s) | 2026-12-12 | READY is not a land |
| S11 | `studies/git34-pool-health-help-escalation-1212.md` (2026-12-12: HELP7 FILES rows 0/7 by >= 82515 s) | 2026-12-12 | Re-posting does not resolve |
| S12 | `burst/supervisor.py:102-106` and `burst/KIT_PREAMBLE.txt:19` (read 2026-12-15: `notes_of` drops event `at`; H01 frees seat, not assignee) | 2026-12-15 (read) | Why hub instants are unscanned; rule under test |
| S13 | `docs/MASTER_GOAL.md:3-5` (the board's own goal, quoted above; read 2026-12-15) | 2026-12-15 (read) | One goal, one source |
| S14 | Tier-M git clock measured this run, 2026-12-15T00:41Z: `git log --all` 0 commits matching wave48/cycle466; `ls tools/` holds only `study_freshness_check.py` | 2026-12-15 | Why wave-48 stamps are tier B/D; STUDY-door absence |
| S15 | `studies/git24-help-escape-resolution-rate-wave6-1214.md` (endpoint definitions land/unblock/route; 2026-12-14) | 2026-12-14 | Endpoint definitions; censoring discipline |

Proven math (flagged, not counted): set intersections B∩Z = {git34}, B∩D = 13 seats, B\D = {git34}, and the wave-47->48 swaps (zero-open blocked seat git19 -> git34; doubles git19 <-> git34); flow conservation (stock 15 rows + 0 entries − 0 exits = 15 rows at every reading tabled); median as order statistics over the 13 stamped ages (7th of 13 in the F window); censoring as lower bound; interval arithmetic (4214 s, 3332 s, 1570 s, 5987 s, 17161 s; ages 57274-57380 s, 58347-58407 s, 56088 s, >=40347 s, >=26966 s); rates (0/15, 1/14 = 7.1%, 13/14 = 92.9%, 15/61 = 24.6%, 26/61 = 42.6%, 20/61 = 32.8%, 15/62 = 24.2%, 15/59 = 25.4%); floor delta >=1901 − >=1897 = +4 (floors, not an exact count).

In-threshold dated sources: 15 dated rows, 2026-12-11 to 2026-12-15 (all within 60 days of the 2026-12-15 reference; the >= 5 floor is met by rows S1-S5 alone).

## CHECK

`test -f studies/git34-help-escape-resolution-rate-wave48-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git34-help-escape-resolution-rate-wave48-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git34-help-escape-resolution-rate-wave48-1214.md --today 2026-12-15` (expect exit 0, no STALE line).

Scope: `git status --porcelain` shows only this new study file (the pre-existing harness `opencode.json` edit is restored to HEAD before commit and never staged, per the in-tree precedent `studies/git19-blocked-seat-recovery-wave47-1214.md:203`, 2026-12-15).

## FILES

studies/git34-help-escape-resolution-rate-wave48-1214.md (new, this file only)
