# SL-GOAL study: git13 blocked-seat recovery wave-49 — HELP escape outcomes on the wave-49 cohort (fill13 cycle467)

Slug: `git13-blocked-seat-recovery-wave49-1214` · Seat: git13 · Row: t_2612150037211745cf (SL-GOAL fill13, cycle467)

Study date: 2026-12-15. Censor clocks: wave-49 landing window 2026-12-15T00:31:16Z-00:31:43Z (tier B, brief; 27 s, 13 rows, proofs PASS); probe counts at the wave-49 probe (tier B, brief; exact probe instant unscanned in this clone); my row filed 2026-12-15T00:37:21Z (tier D, row-id decode, 338 s after the window end); git clock quiet 2026-12-15T00:29:27Z-00:31:54Z (147 s, tier M, measured this run); branch HEAD `9f8ddf0` committer 2026-12-15T00:29:08Z (tier M, measured this run).

FILES: studies/git13-blocked-seat-recovery-wave49-1214.md (new, only changed file)

## STUDY note (FIRST-GO, written before the first body line of this file)

The kit names `tools/test_study_door.py` as this note's check; it does not exist in this checkout (measured 2026-12-15: `ls tools/` shows only `study_freshness_check.py`), so per the in-tree precedent (`studies/git19-blocked-seat-recovery-wave47-1214.md:11`, 2026-12-15) the note ships inside the deliverable and no door pass is claimed. DECIDED: no separate gates file — the brief allows only this one new study file, so the gates live in DONE-10/10 below and the CHECK section; an extra file would itself fail DONE WHEN 3.

- **ASKS**: one dated-source study answering the git13 fill13-cycle467 allocation: blocked-seat recovery outcomes wave-49 (HELP escape; study only) — for the 14 HELP-blocked seats (15 blocked rows) at the wave-49 probe, which escaped by landing a replacement row inside the wave-49 landing window 2026-12-15T00:31:16Z-00:31:43Z and which stayed blocked, how the escape cohort splits by the probe's zero-open and doubles flags, and the ranked rule with deciding numbers. Deliverable: this one new study file; no code, no engine/bot edits, no other study touched, no edit to any blocked row.
- **BEST**: reuse-after-audit, gap only. The mechanism is owned: H01 (`burst/KIT_PREAMBLE.txt:19`, read 2026-12-15) frees a blocked seat; the two-gauge split by `studies/blocked-to-todo-migration-1210.md:59-73` (2026-12-11); seat-free is not row-released (`tests/test_help_blocked_release_1210.py`, 2026-12-11); escape endpoints (land/unblock/route) and censoring by `studies/git24-help-escape-resolution-rate-wave6-1214.md` (2026-12-14); this seat's own prior round by `studies/git13-blocked-seat-recovery-wave45-1214.md` (2026-12-14); the immediately preceding cohort on the identical blocked list by `studies/git19-blocked-seat-recovery-wave47-1214.md` (2026-12-15). Gap owned here: nobody has joined the wave-49 landing batch (13 lands, 2026-12-15T00:31:16Z-00:31:43Z) to the wave-49 blocked list — the wave-49 HELP-escape outcome table, its flag splits, and the wave-47 -> wave-49 doubles-delta reading. Sibling fill13 rows on this same event (git14 help-escape resolution rate, git16 wave49b, git19 wave49c; allocation in this row's brief, 2026-12-15) own their own files and angles; this file is git13's first-cohort seat-level read and duplicates none of them.
- **DATA**: Tier B = this row's brief (probe: claimed15 todo24 blocked15; doubles git2,3,9,10,21,24,27,34,40,42; zero-open git1,8,11,12,13,14,15,16,17,18,19,20,31; blocked15 rows / 14 seats git1,2,9,10,13,14,16,19,21,24,27,34,40,42 HELP originals; 13 rows landed git at 2026-12-15T00:31:16Z-00:31:43Z, seats git1,8,11,12,13,14,15,16,17,18,19,20,31, proofs PASS; scoped landed >=1914, 13 new since 2026-12-15T00:27:29Z). Tier M = in-clone commits measured 2026-12-15 (0 commits inside the wave-49 hub window; nearest before `e6018bf` 2026-12-15T00:29:27Z, nearest after `62bd8ef` 2026-12-15T00:31:54Z; no carrier commit for any wave-49 row reachable on this branch at HEAD `9f8ddf0`). Tier D = set intersections and `datetime` interval arithmetic recomputed 2026-12-15. Hub `claimed_at`, per-row HELP `at`/ground/round, per-row land stamps and the probe instant are not in this clone (`burst/supervisor.py:102-106` drops the event `at`; `.superleader/` board DB gitignored/absent) — labelled unscanned (NIC), never interpolated.
- **PLAN**: (1) stand-down (slug free); (2) freeze the wave-49 sets from the brief (tier B) and audit the git clock (tier M); (3) join blocked ∩ landed, blocked ∩ zero-open, blocked ∩ doubles; (4) band rates by flag and by HELP-age cohort (lower bounds from the wave-32/wave-47 retention chain); (5) cross-wave table extended through wave-49 with recomputed median; (6) ranked recipe with deciding numbers and a named winner; (7) limits/unscanned scope; (8) checker sub-agent runs the brief CHECK + freshness + full suite.
- **DONE-10/10**: file exists and is non-empty; question, method (row sets + time fields + bands), results table (n + medians/rates), ranked recipe with deciding numbers and a named winner, limits/unscanned scope all present; >=5 dated citations; brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5; `python3 tools/study_freshness_check.py` exits 0; `git status` shows only this file added (harness `opencode.json` edit is pre-existing, never staged); full suite green.

Stand-down: `studies/git13-blocked-seat-recovery-wave49-1214.md` did not exist before this round (verified 2026-12-15; no `blocked-seat-recovery-wave49` file in this worktree). No earlier study owns this slug.

## The board's own goal (quoted, not rewritten by this file)

> "**Done means: a new user, with only Python and git, points the kit at their own repository and their own agents, and a lead agent plans, hands out, checks and lands work without a person in the loop**, using only free infrastructure." — `docs/MASTER_GOAL.md:3-5`, read 2026-12-15.

This study serves that goal through the leader's blocked-seat rule: a seat whose row is HELP-blocked must not idle (H01), and a leader must never read a seat's refill land as the blocked row's resolution.

## Question

At the wave-49 probe (tier B, 2026-12-15), 15 rows sit HELP-blocked on 14 seats (git1,2,9,10,13,14,16,19,21,24,27,34,40,42), and 13 rows have just landed git in a 27 s window (2026-12-15T00:31:16Z-00:31:43Z; seats git1,8,11,12,13,14,15,16,17,18,19,20,31; proofs PASS). **For a seat that is HELP-blocked, what is its wave-49 recovery outcome — did it escape (land a replacement row, unblock, or get routed) or stay blocked — and what rule should a leader run first?** Sub-questions: (a) of the 14 blocked seats, how many land a replacement row inside the wave (escape-by-land) vs stay censored at the probe? (b) does the escape cohort split by the probe's zero-open list and doubles list? (c) is the blocked-row stock itself moved by the wave, or is landing-while-blocked still the two-gauge reading?

Terms, as the tree defines them: a HELP-blocked row has an open HELP ask (`studies/git16-help-escalation-threshold-1210.md:16-24`, 2026-12-10); "open" for a seat is `todo+claimed+running` (`studies/git22-zero-open-seat-detector-1210.md:25`, 2026-12-10), so a blocked row does not count as open and the seat reads zero-open while still holding the blocked row (two-gauge split, `studies/blocked-to-todo-migration-1210.md:59-73`, 2026-12-11). An escape is defined three ways, kept separate because they are not the same event (`studies/git24-help-escape-resolution-rate-wave6-1214.md`, 2026-12-14): **land** (a LANDED event on a replacement row while the blocked row stays held), **unblock** (a READY flip on the blocked row itself), **route** (the seat is refilled with a replacement row while the blocked row still stands). "Doubles" is the brief's word and is undefined in-clone (precedent `studies/git13-blocked-seat-recovery-wave45-1214.md:31`, 2026-12-14), so the second row's kind on a doubled seat is unscanned; only set arithmetic on the flag is claimed here.

One-line answer: **wave-49 escape-by-land ties the strongest probe-instant reading on this slug's series — 5 of 14 blocked seats (git1, git13, git14, git16, git19; 35.7%) landed a replacement row inside the 2026-12-15T00:31:16Z-00:31:43Z window while the probe still named all five blocked (15 blocked rows / 14 seats, the identical list to waves 45 and 47), and the escape cohort is again exactly the blocked seats that are zero-open and exactly the blocked seats that are not doubled (5/5 vs 0/9 on both flags) — but 0 of the 15 blocked rows resolved, the stock held with 0 exits, and no per-row or post-probe leg is measurable in this clone (0 carrier commits in-window; git clock quiet 147 s), so 35.7% is a censored probe reading, not a final rate. DECIDED: treat a HELP-blocked seat as seat-free, refill it whenever a claimable row exists (zero-open, un-doubled seats first, re-read at each probe), count an escape only when the replacement row LANDS and re-read it at the follow-up probe, print it as ROUTE and never as RESOLVED — ranked rule 1 below.**

## Prior work read (named, read 2026-12-15 before writing)

1. `studies/git19-blocked-seat-recovery-wave47-1214.md` (git19, 2026-12-15, read in full this run) — the immediately preceding cohort on the identical 14-seat blocked list: escape-by-land 1/14 = 7.1% (git19 sole escaper), cross-wave median 7.7% over n=10 waves, aged-only cohort >= 4h19m51s. The template and retention baseline this file extends; wave-47's doubles list (14 seats incl. git1,13,14,16) is the delta baseline for Finding F4.
2. `studies/git13-blocked-seat-recovery-wave45-1214.md` (git13, 2026-12-14, read in full this run) — this seat's prior full round on this slug: escape-by-land 5/14 = 35.7% (git13,14,16,24,40), perfect flag coincidence 5/5 vs 0/9 twice over, 0/15 rows resolved, stock-era stamp 2026-12-14T08:52:39Z. Reused for the flag-split comparison and the stock-age baseline.
3. `studies/git19-blocked-seat-recovery-wave32-1214.md` (git19, 2026-12-14) — wave-32 cohort: escape-by-land 3/15 = 20.0% (git2,14,19), fresh band 3/3 vs aged 0/12; blocked15 included git41 (since gone). Cited via `studies/git19-blocked-seat-recovery-wave47-1214.md:32,50` (2026-12-15).
4. `studies/git16-blocked-seat-recovery-wave36-1214.md` (git16, 2026-12-14) — wave-36 cohort: 0/13 escaped; cross-wave table source for waves 12/16/24. Cited via the wave-47 study (2026-12-15).
5. `studies/git21-blocked-seat-recovery-wave6-1214.md` (git21, 2026-12-14) — wave-6 cohort: 3/12 escaped (25.0%). Cited via the wave-47 study (2026-12-15).
6. `studies/blocked-to-todo-migration-1210.md:59-73` (2026-12-11) — owns the status-gauge vs decisive-note split. Reused for the two-gauge reading.
7. `tests/test_help_blocked_release_1210.py` (2026-12-11) — Finding 5: seat-free is not row-released. Reused as the mechanism proof.
8. `studies/git24-help-escape-resolution-rate-wave6-1214.md` (2026-12-14) — owns the escape-endpoint definitions (land/unblock/route) and censoring discipline.

## Evidence availability (measured 2026-12-15, this run unless dated otherwise)

| # | Claim | Evidence |
|---|---|---|
| E1 | Board fields (`claimed_at`, per-row HELP `at`/ground/round, per-row LANDED seconds, per-row filed instants of the 13 wave-49 rows, probe instant) are hub-side, not exported to this clone | `burst/supervisor.py:102-106` drops the event `at`; `.superleader/` gitignored/absent (measured 2026-12-15) |
| E2 | Wave-49 hub facts (tier B): 13 rows landed 2026-12-15T00:31:16Z-00:31:43Z (git1,8,11,12,13,14,15,16,17,18,19,20,31; proofs PASS); probe claimed15/todo24/blocked15; doubles git2,3,9,10,21,24,27,34,40,42; zero-open git1,8,11,12,13,14,15,16,17,18,19,20,31; scoped landed >=1914 (13 new since 2026-12-15T00:27:29Z) | brief of row t_2612150037211745cf (2026-12-15) |
| E3 | Blocked set (tier B): 15 HELP rows on 14 seats git1,2,9,10,13,14,16,19,21,24,27,34,40,42 at the wave-49 probe — the identical seat list to the wave-45 (2026-12-14) and wave-47 (2026-12-15) probes | brief of row t_2612150037211745cf (2026-12-15); `studies/git19-blocked-seat-recovery-wave47-1214.md:15,47` (2026-12-15); `studies/git13-blocked-seat-recovery-wave45-1214.md:15,53` (2026-12-14) |
| E4 | Git clock (tier M): 0 commits dated inside 2026-12-15T00:31:16Z-00:31:43Z; nearest before `e6018bf` 00:29:27Z, nearest after `62bd8ef` 00:31:54Z — a 147 s quiet span containing the whole hub window; no carrier commit for any wave-49 row is reachable on this branch at HEAD `9f8ddf0` (2026-12-15T00:29:08Z) | `git log --all --format`, measured this run |
| E5 | My own row t_2612150037211745cf filed 2026-12-15T00:37:21Z (338 s after the hub window end) — a post-wave-49 refill of the emptied git13 seat, not a wave-49 landing | row-id decode (first 12 digits as YYMMDDHHMMSS UTC, `tests/test_fill23_claim_to_land_1210.py:145-151`, 2026-12-10), measured this run (tier D) |
| E6 | Wave-47 reading (tier B via sibling): escape-by-land 1/14 (git19), blocked15/14 identical list, doubles 14 seats incl. git3 excl. git19, zero-open git4,8,11,19,31, scoped >=1897 | `studies/git19-blocked-seat-recovery-wave47-1214.md:15,47-51` (2026-12-15) |
| E7 | Scoped-landed progression (tier B floors): >=1881 at wave-45 (2026-12-14T23:12:50Z), >=1897 at wave-47 (5 new since 2026-12-14T23:48:41Z), >=1914 at wave-49 (13 new since 2026-12-15T00:27:29Z) | wave-45/wave-47 siblings (2026-12-14/15) + this row's brief (2026-12-15) |

## Method

Row sets (all dates 2026-12-15 unless stated):

- **Blocked cohort B49** (n=15 rows / 14 seats at the wave-49 probe, tier B): git1,2,9,10,13,14,16,19,21,24,27,34,40,42 (E3). These are the seats whose recovery is measured; every seat rate is stated on the 14 seats with the row-gauge figure (0/15 resolved) beside it.
- **Landing set L49** (n=13 rows, 13 seats, tier B): git1,8,11,12,13,14,15,16,17,18,19,20,31 landed 2026-12-15T00:31:16Z-00:31:43Z, proofs PASS (E2). Per-row hub seconds, filed instants and carrier commits are NIC (E1/E4).
- **Escaped-by-land cohort E49** (n=5 seats): B49 ∩ L49 = {git1, git13, git14, git16, git19} — each landed a replacement row inside the hub window while its blocked row stayed held at the probe (two-gauge reading; mechanism per `tests/test_help_blocked_release_1210.py`, 2026-12-11).
- **Stayed-blocked cohort SB49** (n=9 seats): git2,9,10,21,24,27,34,40,42 — in B49, no landing in L49 (censored at the probe), not refuted.
- **Free-seat landings F49** (n=8 seats): git8,11,12,15,17,18,20,31 — wave-49 landings by seats holding no blocked row. Baseline for the wave's non-recovery throughput.
- **Prior cohorts** (mechanism/series data, never pooled into B49's denominator): wave-45 (escape seats {git13,14,16,24,40}, identical blocked list), wave-47 (escape seat {git19}, identical blocked list), wave-32 (escape seats {git2,14,19}, blocked set included git41).

Time fields:

- `land_at` (wave level only) — hub window 2026-12-15T00:31:16Z-00:31:43Z (E2), tier B; per-row hub seconds unscanned (E1/E4), so no per-row ordering, gap or filed->land leg is claimed.
- `probe_at` — unstamped in the brief (NIC); the brief's counts are the tier-B reading around it. The only dated bracket used is window-end -> my filing = 338 s (E5), labelled as a filing lag, never as the probe instant.
- `push_at` (git clock) — absent for wave-49 rows (E4: 147 s quiet span, 0 commits in-window); used only as the NIC proof.
- `filed_at` — decodable only for my own row (E5), tier D.
- Derived legs (recomputed this run with stdlib `datetime`; each stated with its clocks): hub window width 27 s; mean inter-land gap 27/12 = 2.25 s (window bounds only; per-seat median gap unscanned, E4); scoped-delta start 2026-12-15T00:27:29Z -> window start 227 s; wave-47 window start -> wave-49 window start 1799 s; wave-32 latest probe bound 2026-12-14T19:41:26Z -> wave-49 window start 4h49m50s (every B49 seat was already in B32, E3/E6 chain); stock sweep 2026-12-14T08:52:39Z -> wave-49 window start 56317 s (15.64 h). HELP->land legs are therefore guaranteed lower bounds, labelled; per-row `at` is unscanned (E1).

Bands (by the brief's per-seat flags, same shape as the wave-45/wave-47 siblings so the cohorts are comparable):

- Band Z (zero-open at probe): B49 ∩ zero-open = {git1,git13,git14,git16,git19}, n=5 — exactly E49. (Zero-open at wave-49 = L49 exactly; the landed list and the zero-open list coincide seat-for-seat.)
- Band D (doubled at probe): B49 ∩ doubles = {git2,9,10,21,24,27,34,42,40}, n=9; B49 \ doubles = {git1,13,14,16,19}, n=5 — also exactly E49. At wave-49 the three predicates (landed in-window, zero-open, un-doubled) coincide on the blocked seats, as at wave-45; at wave-47 they also coincided but on n=1 (git19 was the sole un-doubled, sole zero-open blocked seat).
- Band A (aged, in blocked stock since wave-32 or earlier): all 14 B49 seats, HELP elapsed at the window >= 4h49m50s (E3 chain). Band F (fresh, HELP inside the wave-49 cycle): n=0 seats. The 15th blocked row (duplicate seat unscanned, E2) cannot be banded and is excluded from seat-level bands.

Censoring: a seat with no landing observed in L49 is censored at the probe (its escape-by-land time is > probe, or never), never counted as zero-duration and never as a point, per `studies/git24-help-escape-resolution-rate-wave6-1214.md` (2026-12-14). Post-probe legs (wave-29's 23.1% -> 38.5% growth, `studies/git13-blocked-seat-recovery-wave45-1214.md:37`, 2026-12-14) are unscanned here (E4), so every wave-49 rate is a probe-instant lower bound on the eventual escape count.

## Results

### Table 1 — outcome by seat at the wave-49 probe (n=14 blocked seats / 15 rows; tier B flags)

| Seat | Zero-open? | Doubled? | In L49? | Outcome at probe |
|---|---|---|---|---|
| git1 | yes | no | yes | **escape-by-land** (replacement row landed in window); blocked row still held |
| git13 | yes | no | yes | **escape-by-land**; blocked row still held |
| git14 | yes | no | yes | **escape-by-land**; blocked row still held |
| git16 | yes | no | yes | **escape-by-land**; blocked row still held |
| git19 | yes | no | yes | **escape-by-land**; blocked row still held |
| git2 | no | yes | no | still blocked (censored) |
| git9 | no | yes | no | still blocked (censored) |
| git10 | no | yes | no | still blocked (censored) |
| git21 | no | yes | no | still blocked (censored) |
| git24 | no | yes | no | still blocked (censored) |
| git27 | no | yes | no | still blocked (censored) |
| git34 | no | yes | no | still blocked (censored) |
| git40 | no | yes | no | still blocked (censored) |
| git42 | no | yes | no | still blocked (censored) |

Outcome counts at the probe: E-land 5/14 seats = 35.7% (row gauge: 0/15 blocked rows resolved = 0%); censored 9/14 = 64.3%. E-unblock (own-row READY flip) 0 observed; route-without-land 0 observed in-window. Self-reading labelled: git13 is in E49 and this study is that seat's post-wave refill (filed 00:37:21Z, E5) — the seat's inclusion rests on the brief's tier-B lists (E2/E3), not on this file.

### Table 2 — escape-by-land rate by probe flag and wave composition

| Band / measure | n | Escaped by land | Rate |
|---|---:|---|---:|
| Zero-open blocked (Band Z) | 5 | 5 | 5/5 = 100.0% |
| Not zero-open blocked | 9 | 0 | 0/9 = 0% (censored) |
| Un-doubled blocked | 5 | 5 | 5/5 = 100.0% |
| Doubled blocked | 9 | 0 | 0/9 = 0% (censored) |
| Aged band A (HELP >= 4h49m50s) | 14 | 5 | 5/14 = 35.7% |
| Fresh band F | 0 | — | no seats |
| **Total B49** | **14 seats / 15 rows** | **5 seats** | **5/14 = 35.7% seats; 0/15 = 0% rows resolved** |
| Wave-49 lands that are HELP-escape lands | 5 of 13 | — | 38.5% (free-seat lands 8/13 = 61.5%) |
| Blocked share at probe | 15 of 54 | — | 15/(claimed15+todo24+blocked15) = 27.8% |

Band sizes n<=9 are printed for completeness; the only stable readings are the flag splits (5/5 vs 0/9, twice over) and the totals. The duplicate 15th blocked row's seat is unscanned (E2), so the seat rate (5/14) is the headline and any row-level escape rate is a bound, not a point.

### Table 3 — escape-by-land across the series (probe-instant readings; denominators as published per wave, never pooled)

| Wave | Blocked seats | Escape-by-land (probe) | Rate | Source |
|---|---:|---|---:|---|
| wave-6 | 12 | 3 (git2,21,24) | 25.0% | `studies/git21-blocked-seat-recovery-wave6-1214.md` (2026-12-14) |
| wave-12 | 13 | 1 (git40) | 7.7% | `studies/git16-blocked-seat-recovery-wave36-1214.md:173` (2026-12-14) |
| wave-16 | 13 | 1 (git13) | 7.7% | `studies/git16-blocked-seat-recovery-wave36-1214.md:172` (2026-12-14) |
| wave-22 | 13 | 2 (git13, git14) | 15.4% | `studies/git19-blocked-seat-recovery-wave32-1214.md:35` (2026-12-14) |
| wave-23 | 13 | 1 (git19) | 7.7% | `studies/git19-blocked-seat-recovery-wave32-1214.md:32` (2026-12-14) |
| wave-24 | 13 | 1 (git16) | 7.7% | `studies/git16-blocked-seat-recovery-wave36-1214.md:93` (2026-12-14) |
| wave-30 | 13 | 0 | 0.0% | `studies/git16-blocked-seat-recovery-wave36-1214.md:171` (2026-12-14) |
| wave-32 | 15 | 3 (git2,14,19) | 20.0% | `studies/git19-blocked-seat-recovery-wave32-1214.md:101` (2026-12-14) |
| wave-36 | 13 | 0 | 0.0% | `studies/git16-blocked-seat-recovery-wave36-1214.md:162` (2026-12-14) |
| wave-45 | 14 | 5 (git13,14,16,24,40) | 35.7% | `studies/git13-blocked-seat-recovery-wave45-1214.md:137` (2026-12-14) |
| wave-47 | 14 | 1 (git19) | 7.1% | `studies/git19-blocked-seat-recovery-wave47-1214.md:126` (2026-12-15) |
| **wave-49** | **14 seats / 15 rows** | **5 (git1,13,14,16,19)** | **35.7% seats (0/15 rows)** | **this file (2026-12-15)** |

Cross-wave median escape-by-land rate = 7.7% (n=11 waves incl. wave-49's 35.7%, median of the stated rates, recomputed 2026-12-15, tier D; the median is unchanged from wave-47's n=10 reading). Wave-49's 35.7% ties wave-45 for the highest probe-instant reading on the series and sits 4.6x the median.

### Table 4 — wave-47 -> wave-49 deltas on the identical blocked list

| Measure | n | Value |
|---|---|---|
| Blocked stock | 15 rows / 14 seats -> 15 / 14 | identical seat lists (E3/E6); 0 entries, 0 exits over the 1799 s window-start interval; core stock age at wave-49 window start 56317 s (15.64 h) from the 2026-12-14T08:52:39Z sweep |
| Doubles list | 14 seats -> 10 seats | dropped git1,13,14,16 (all four escaped at wave-49); git19 was already un-doubled at wave-47 and escaped again; doubled blocked seats 13 -> 9, un-doubled blocked seats 1 -> 5 |
| Un-doubled blocked escape | 1/1 (wave-47) -> 5/5 (wave-49) | the un-doubled cohort grew by exactly the four seats that left the doubles list, and all five escaped in-window |
| Escape-cohort overlap | wave-45 {13,14,16,24,40} ∩ wave-49 {1,13,14,16,19} = {13,14,16} | overlap 3; wave-47's sole escaper git19 is in wave-49's cohort; cumulative distinct escape seats across waves 45+47+49 = 7/14 = 50.0% |
| Scoped landed | >=1897 -> >=1914 | +17 over the wave-47 floor; the wave-49 batch accounts for 13 of them (brief: 13 new since 2026-12-15T00:27:29Z); the remaining 4 lands between the wave-47 base (2026-12-14T23:48:41Z) and 00:27:29Z are unscanned here (E7) |

### Deciding numbers (all recomputed 2026-12-15)

- **Seat escape 5/14 = 35.7%; row resolution 0/15 = 0%.** The same probe that empties five blocked seats by landing replacement rows still lists all 15 blocked rows. Counting the seat route as row resolution would overstate the rate by 35.7 points (5/14) against 0/15 rows — the exact two-gauge split the tree already owns (`tests/test_help_blocked_release_1210.py`, 2026-12-11).
- **Both probe flags coincide perfectly with escape on B49 — 5/5 vs 0/9, twice** (zero-open and un-doubled; the three predicates landed/zero-open/un-doubled are the same 5-seat set). Same coincidence as wave-45 (5/5 vs 0/9) and, on n=1, wave-47 (1/1 vs 0/13): three consecutive waves on the identical blocked list, three perfect flag splits. Association only, never promoted to cause: the mechanism is hub-side (E1), the flags are probe-instant tier-B readings (E2), and the 15th row's seat is NIC.
- **The stock did not move.** Identical 15-row/14-seat lists at waves 45, 47 and 49; 0 exits across all three probes; core held 56317 s (15.64 h) from the 2026-12-14T08:52:39Z sweep to the wave-49 window. Five seats escaped; zero rows left. Escape-by-land moves work, never the block.
- **What changed between wave-47 (1/14) and wave-49 (5/14) is the doubles list, not the blocked list.** The blocked list is byte-identical; the doubles list shrank 14 -> 10 seats, dropping git1,13,14,16 — and those four plus the already-un-doubled git19 are exactly the five escapers. A leader reading only the blocked list sees no change; the flag delta is where the wave-49 cohort appears. (Association on n=14 at two probes; mechanism unscanned, E1.)
- **Recovery concentrates in repeat escapers.** git19 escaped at waves 23, 32, 47 and 49; git13, git14, git16 escaped at waves 45 and 49; git1 routed at wave-43 and escaped at wave-49. Cumulative distinct escape seats across waves 45+47+49 = 7/14 = 50.0% of the blocked seats, with 0/15 rows resolved in every wave. The controllable step is filing replacement work for the zero-open seat, not seat identity.
- **Wave-49 output is over a third recovery work, and zero-open is exactly the landed list.** 5/13 = 38.5% of the wave's lands are HELP-escape lands; the zero-open list (13) and the landed list (13) are the identical seat set — unlike wave-45, where git11 landed but did not read zero-open (`studies/git13-blocked-seat-recovery-wave45-1214.md:146`, 2026-12-14). Reading wave throughput as fresh-seat work overstates it by 1.6x here (13/8).
- **No post-probe growth is measurable this wave.** Wave-29's reading grew 23.1% -> 38.5% over ~2 h on tier-M legs. Wave-49's carrier commits are absent on this branch at HEAD `9f8ddf0` (2026-12-15T00:29:08Z; 0 commits in the 27 s hub window, 147 s git-quiet span, E4), so a second instant cannot be read in-clone. 35.7% is therefore labelled a censored probe-instant lower bound.

## Findings

F1. **Strongest probe-instant escape reading on the series (tied), still censored.** 5/14 blocked seats escaped by land in-wave (35.7%; series median 7.7%, ratio 4.6x; tied with wave-45's 5/14), with 0/15 rows resolved. The reading is a lower bound: post-probe legs are NIC in this clone (E4).

F2. **Escape-by-land is the only endpoint observed in wave-49.** No own-row READY flip (unblock) and no route-without-land is evidenced for any B49 seat at the probe. Pooling route with land repeats the endpoint error the wave-12/wave-15 siblings pin.

F3. **Landing while blocked is the two-gauge reading, at series-high scale.** The probe names all five escapees blocked after their replacement rows landed in-window; the note gauge holds 0/15 exits; stock identical across waves 45, 47 and 49. Seat-free ≠ row-released (`tests/test_help_blocked_release_1210.py`, 2026-12-11); flow conservation — the stock changes only on release events on the blocked rows themselves, which this clone cannot read (E1).

F4. **Both probe flags perfectly predict the in-window escape cohort — third consecutive wave.** Wave-47: 1/1 zero-open un-doubled vs 0/13; wave-49: 5/5 vs 0/9 on both flags; wave-45: 5/5 vs 0/9 on both flags. The wave-47 -> wave-49 change in outcome (1/14 -> 5/14) tracks the doubles-list delta (dropped git1,13,14,16, all escapers) on a byte-identical blocked list. Observed association, mechanism unscanned (E1), and the two flags coincide with each other on B49, so neither flag alone can be credited.

F5. **The escape cohort partially repeats and partially rotates.** Overlap wave-45 ∩ wave-49 = {git13,14,16}; git19 (wave-47's sole escaper) escapes again; git1 is new to the escape set since wave-43. Cumulative distinct escape seats across waves 45+47+49 = 7/14 = 50.0%, 0 rows resolved. The refill rule must key on the current probe's flags, not on last wave's escapees.

F6. **Wave-49 throughput is 38.5% recovery work, and zero-open is exactly the landed list.** 13 of 13 landed seats read zero-open at the probe (no wave-45-style git11 exception). A seat's post-land zero-open reading is exact-set here, but wave-45 proves it is not guaranteed by landing alone.

F7. **The wave-49 measurement ceiling is the hub window itself.** With 0 carrier commits in-clone (147 s quiet span, HEAD `9f8ddf0` 2026-12-15T00:29:08Z), per-row ordering, filed->land legs and post-probe growth are all NIC. Any follow-up read of this cohort needs hub stamps or the pushed carrier commits, re-read at a named later instant.

## Ranked recipe: HELP-blocked seat recovery on a landing wave (scored; winner named)

Weights (same as the wave-6/12/15/16/22/24/29/45/47 siblings on this slug): seat utilisation 0.35, gauge correctness 0.25, measurability 0.20, cost/safety 0.20. Scores 1-5.

| Rank | Rule | Util. | Gauge | Meas. | Cost | Weighted |
|---|---|---|---|---|---|---|
| 1 (WINNER) | **Treat HELP-blocked as seat-free: refill it whenever a claimable row exists, zero-open un-doubled blocked seats first (the current probe's flags, not last wave's escapees); count an escape only when the replacement row LANDS, re-read at the follow-up probe rather than the land instant; print it as ROUTE, never as RESOLVED; keep the blocked row held on its own notes (two gauges side by side).** Deciding numbers: wave-49 escapes 5/14 = 35.7% (series median 7.7%, tied series-high), cohort exactly the zero-open un-doubled blocked seats (5/5 vs 0/9 on both flags, third consecutive perfect split); wave-47 -> wave-49 outcome change tracks the doubles delta on an identical blocked list; 0/15 rows resolved and the stock identical across waves 45/47/49 (0 exits, core 56317 s); 5/13 = 38.5% of wave output was escape lands; post-probe growth NIC here (wave-29 grew 23.1% -> 38.5% on tier-M legs), so the follow-up re-read is mandatory, not optional. | 5 | 5 | 4 | 4 | **4.60** |
| 2 | **Measure-only: per blocked seat print HELP origin band, probe at, replacement-row filed/land at, zero-open and double flags, and blocked status at each instant (probe, follow-up); file nothing extra.** Correct clocks and endpoint labels, but by itself it leaves the seat idle. Adopted as rule 1's instrumentation, never instead of it. | 3 | 5 | 5 | 3 | **3.90** |
| 3 (REJECTED) | **Count the seat's route land as the blocked row's resolution.** Deciding numbers against: would report 5/14 = 35.7% resolved against 0/15 rows landed — a 35.7-point overstatement; the probe still lists all 15 blocked rows after the window; wave-12's 5/13 routed vs 0/13 resolved is the same error priced on a sibling. | 5 | 1 | 4 | 2 | **3.20** |
| 4 (REJECTED) | **Wait for the HELP answer before giving the seat other work.** Deciding numbers against: contradicts H01 (`burst/KIT_PREAMBLE.txt:19`); all five wave-49 escapes landed replacement rows while blocked, none waited for an answer event; the 9 censored seats stayed censored at the probe. | 1 | 3 | 2 | 5 | **2.50** |
| 5 (REJECTED) | **Auto-release or reassign the blocked row when its seat lands a replacement.** Deciding numbers against: seat-free ≠ row-released (2026-12-11); flow conservation — the stock was identical (15 rows/14 seats) across waves 45, 47 and 49 while 12+5+13 rows landed; the gate never reads a HELP block (`superleader/ready_note.py:84-104`), so a land cannot clear it. | 4 | 1 | 2 | 2 | **2.45** |

Arithmetic (weights 0.35/0.25/0.20/0.20): rule 1 = 1.75+1.25+0.80+0.80 = 4.60. Rule 2 = 1.05+1.25+1.00+0.60 = 3.90. Rule 3 = 1.75+0.25+0.80+0.40 = 3.20. Rule 4 = 0.35+0.75+0.40+1.00 = 2.50. Rule 5 = 1.40+0.25+0.40+0.40 = 2.45.

Winner: rule 1 — the only option that both uses the seat (utilisation 5: the five zero-open un-doubled blocked seats are exactly the ones that escaped, and the refill predicate must be re-read each probe because the doubles list itself moved between waves 47 and 49) and keeps the gauges separate (gauge 5: the land prints as ROUTE, the blocked row stays held until its own release event). Rule 2's clocks are adopted as rule 1's instrumentation: without the follow-up re-read, wave-49's 35.7% would be misread as final — wave-29 proved the same cohort shape grows for ~2 h once replacement rows land.

Measurable check for the winner (follow-up probe): for every HELP-blocked seat print HELP `at` (or band label), probe `at`, replacement-row filed `at` and land `at` (or worktree-created proxy, labelled), zero-open flag, double flag, and the blocked row's status at each instant; re-read the escape count at the follow-up probe, not at the land. Rule 1 predicts: (a) the escape count is non-decreasing between the wave-49 probe and the follow-up (wave-29 shape: +2 seats by ~2 h); (b) the next wave's escape cohort is again drawn from that probe's zero-open un-doubled blocked seats, not necessarily from {git1,13,14,16,19}; (c) the blocked-row stock changes only on release events on the blocked rows themselves. Falsifiers: (a) a blocked seat leaves the list with no release event on its own row — a phantom resolution (kit S01), not a rule win; (b) a blocked row lands with no DECIDED or repair note between HELP and LANDED — the mechanism claim is wrong; (c) at the follow-up probe the escape reading is flat while replacement rows for B49 seats are still in flight — the multi-instant re-read failed.

## Limits / unscanned scope (stated honestly)

- Board fields (`claimed_at`, per-row HELP `at`/ground/round, per-row LANDED seconds, per-row filed instants of the 13 wave-49 rows, the probe instant, and every blocked-row status after the probe) are hub-side and unscanned (E1): "landed" rests on the brief's 27 s hub window (tier B) plus set arithmetic, not on a board stamp or carrier commit read in this clone.
- The wave-49 carrier commits are absent on this branch at HEAD `9f8ddf0` (2026-12-15T00:29:08Z): 0 commits inside 2026-12-15T00:31:16Z-00:31:43Z, nearest 00:29:27Z / 00:31:54Z (147 s span, E4). No per-row ordering, no filed->land leg, and no post-probe growth (the wave-29 second/third instants) is measurable here; 35.7% is a censored probe-instant lower bound on the cohort's eventual escape-by-land count, in either direction of revision once hub stamps or pushed commits are read.
- The probe instant is unstamped in the brief: the 338 s window-end -> my-filing interval (E5) is a filing lag, not the probe time, and no hub->probe lag is claimed for wave-49.
- 15 rows on 14 seats forces exactly one doubly-blocked seat by arithmetic, but no in-clone source names it (same bound as waves 43/45/47); if the brief's doubles list is exhaustive for two-row seats, the candidates are bounded to the 9 blocked ∩ doubled seats. Escape rates are therefore stated per seat; the row-gauge figure claimed is 0/15 resolved.
- "Doubles" semantics are unscanned (brief-tier word, undefined in-clone, 2026-12-14 precedent in Prior work): whether a doubled seat's second row is todo, claimed, landed or blocked is not read here; only set bounds on the flag are claimed. The perfect flag coincidence (F4) is an association on n=14 at one probe, with the two flags coinciding on this cohort — neither flag is credited causally, and the mechanism (refill loop eligibility) is hub-side (E1).
- Cross-wave comparison (waves 6-47) is cited from sibling studies with their own denominators and probe shapes, not re-measured here; rates are never pooled across waves, and wave-32's blocked set (includes git41) and wave-29's named-13 denominator differ from B49's 14 seats. Only the median over the cited rates is recomputed (tier D, 2026-12-15).
- The 9 censored seats may escape by unblock, route or land after the probe; neither endpoint is evidenced here. Their status is "not escaped by land in-window", not "not escaped".
- Scoped-landed floors are tier-B readings at different probe instants (E7): the +4 lands between the wave-47 floor base and 2026-12-15T00:27:29Z are unattributed in this clone and no finding rests on them.
- Sibling fill13 studies on this same wave-49 event (git14, git16, git19 and others, allocation in this row's brief) are absent from this checkout at write time; nothing of theirs is duplicated or anticipated, and if their landed files read the same tier-B sets differently, the discrepancy belongs to the follow-up probe, not to silent edit of either file.
- Only the seats named in the brief are in scope; other seats' blocked->escape legs and non-study (engine/bot) rows are unscanned; the "Engine refills sometimes" refill cadence is engine-side.
- This study is "study only" per the brief: it changes no other file, edits no blocked row, and owns no engine/bot behaviour. Its own seat's recovery (git13 in E49, this row as its refill) is reported as a labelled tier-B/D reading (E5, Table 1 note), never scored as proof of the rule.

## Sources (dated; reference date 2026-12-15)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | Brief of row t_2612150037211745cf (fill13 cycle467, allocation git13 blocked-seat-recovery-wave49): 13 rows landed git 2026-12-15T00:31:16Z-00:31:43Z (git1,8,11,12,13,14,15,16,17,18,19,20,31; proofs PASS); probe claimed15/todo24/blocked15; doubles git2,3,9,10,21,24,27,34,40,42; zero-open git1,8,11,12,13,14,15,16,17,18,19,20,31; blocked15/14 HELP originals git1,2,9,10,13,14,16,19,21,24,27,34,40,42; scoped landed >=1914 (13 new since 2026-12-15T00:27:29Z) | 2026-12-15 | tool (row brief) | Hub window, probe readings, blocked set, both flags, scoped base |
| S2 | `studies/git19-blocked-seat-recovery-wave47-1214.md` (git19, 2026-12-15): escape-by-land 1/14 (git19), identical blocked15/14 list, doubles 14 seats, cross-wave median 7.7% n=10, aged >= 4h19m51s | 2026-12-15 | tool | Preceding cohort, retention baseline, doubles delta baseline, template |
| S3 | `studies/git13-blocked-seat-recovery-wave45-1214.md` (git13, 2026-12-14): escape-by-land 5/14 (git13,14,16,24,40), perfect flag coincidence 5/5 vs 0/9, 0/15 resolved, stock sweep 2026-12-14T08:52:39Z | 2026-12-14 | tool | Prior round, flag-split precedent, stock-age baseline |
| S4 | `studies/git19-blocked-seat-recovery-wave32-1214.md` (git19, 2026-12-14): wave-32 window 2026-12-14T19:29:15Z-19:29:38Z, escape seats {git2,14,19}, blocked15 incl. git41 | 2026-12-14 | tool | Wave-32 precedent, retention chain for age lower bound |
| S5 | `studies/git16-blocked-seat-recovery-wave36-1214.md` (git16, 2026-12-14): wave-36 0/13 escaped; cross-wave table waves 12/16/24 | 2026-12-14 | tool | Cross-wave rates |
| S6 | `studies/git21-blocked-seat-recovery-wave6-1214.md` (git21, 2026-12-14): wave-6 3/12 escaped | 2026-12-14 | tool | Cross-wave rates |
| S7 | `studies/git24-help-escape-resolution-rate-wave6-1214.md` (2026-12-14): escape endpoints land/unblock/route; censoring discipline | 2026-12-14 | tool | Endpoint definitions, censoring |
| S8 | `tests/test_help_blocked_release_1210.py` (2026-12-11) and `studies/blocked-to-todo-migration-1210.md:59-73` (2026-12-11): seat-free ≠ row-released; status gauge vs decisive-note gauge | 2026-12-11 | tool | Two-gauge split, flow conservation |
| S9 | `burst/supervisor.py:102-106` (read 2026-12-15): `notes_of` drops the event `at`; `superleader/ready_note.py:84-104` (read 2026-12-14): the gate never reads a HELP block | 2026-12-15 | tool | NIC proof, gate mechanics |
| S10 | `git log --all --format` measured this run: 0 commits in 2026-12-15T00:31:16Z-00:31:43Z; nearest `e6018bf` 00:29:27Z before, `62bd8ef` 00:31:54Z after (147 s span); HEAD `9f8ddf0` 2026-12-15T00:29:08Z | 2026-12-15 | tool (git measurement) | Tier-M quiet span, NIC proof, freeze clock |
| S11 | Row-id decode of t_2612150037211745cf computed this run: filed 2026-12-15T00:37:21Z (338 s after window end); method `tests/test_fill23_claim_to_land_1210.py:145-151` (2026-12-10) | 2026-12-15 | tool (row-id decode) | My filing stamp, refill labelling |
| S12 | `burst/KIT_PREAMBLE.txt:17,19` (FIRST-GO, H01, read 2026-12-15) and `docs/MASTER_GOAL.md:3-5` (goal quote, read 2026-12-15); `tools/study_freshness_check.py` dating rules (60-day tool / 2-year method windows, read 2026-12-15) | 2026-12-15 | tool | The rule this study times; the board's own goal; freshness classes |

Dated tally: S1-S12 = 12 dated sources, 2026-12-10 to 2026-12-15, all inside the 60-day tool threshold at reference date 2026-12-15.

Foundational methods (not counted in the dated tally; proven math, any age): flow conservation (a stock changes only by entries minus exits); set arithmetic (blocked ∩ landing/zero-open/doubles sets); median of a stated n; elapsed-time arithmetic against stated bounds; 5/14 = 35.7%, 5/13 = 38.5%, 8/13 = 61.5%, 9/14 = 64.3%, 15/54 = 27.8%, 0/15 = 0%, hub window 27 s, mean gap 2.25 s, quiet span 147 s, intervals 227 / 338 / 1799 / 56317 s, age lower bound 4h49m50s.

## CHECK (this run, 2026-12-15)

`test -f studies/git13-blocked-seat-recovery-wave49-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git13-blocked-seat-recovery-wave49-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git13-blocked-seat-recovery-wave49-1214.md --today 2026-12-15` (expect exit 0, no STALE line).

Scope: `git status --porcelain` shows only this study file added by this row. The pre-existing harness `opencode.json` modification (present on entry, 2026-12-15, measured before my first edit) is not row work, is reported here, is never staged, and is left for the supervisor — same precedent as the wave-45 and wave-47 siblings.

## FILES

studies/git13-blocked-seat-recovery-wave49-1214.md (new, this file only)

Base HEAD at write time: `9f8ddf0` (committer 2026-12-15T00:29:08Z). Branch: this row's burst branch.
