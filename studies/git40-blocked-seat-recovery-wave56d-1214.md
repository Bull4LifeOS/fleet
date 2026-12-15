# SL-GOAL study: git40 blocked-seat recovery wave-56d — HELP escape outcomes on the wave-56 landing wave, fourth cohort (fill24 cycle477)

Slug: `git40-blocked-seat-recovery-wave56d-1214` · Seat: git40 · Row: t_261215022808775cfb (SL-GOAL fill24, cycle477)

Study date: 2026-12-15. Censor clocks: wave-56 landing window 2026-12-15T02:17:27Z–02:18:24Z (23 rows landed git, hub tier B, proofs PASS; plus git1 routing-out); floor base 2026-12-15T02:17:25Z; my row filed 2026-12-15T02:28:08Z (tier-D row-id decode; 584 s after the window end, 641 s after its start); in-clone HEAD `59f18ce` committer 2026-12-14T21:39:30-05:00 = 2026-12-15T02:39:30Z (tier M, measured this run); scoped landed >=1983 (23 new since 2026-12-15T02:17:25Z, tier B).

FILES: studies/git40-blocked-seat-recovery-wave56d-1214.md (new, only changed file)

## STUDY note (FIRST-GO, written before the first body line of this file)

The kit names `tools/test_study_door.py` as this note's check; it does not exist in this checkout (measured 2026-12-15: `ls tools/test_study_door.py` → no such file, only `tools/study_freshness_check.py`), so per the in-tree precedent (`studies/git21-blocked-seat-recovery-wave55-1214.md:11`, 2026-12-15) the note ships inside the deliverable and no door pass is claimed. DECIDED: no separate gates file — the brief allows only this one new study file, so the gates live in DONE-10/10 below and the CHECK section; an extra file would itself fail DONE WHEN 3.

- **ASKS**: one dated-source study answering the git40 fill24-cycle477 allocation: blocked-seat recovery outcomes wave-56 fourth cohort (HELP escape; study only) — for the 14 HELP-blocked seats (15 blocked rows) at the wave-56 probe, which escaped (landed a replacement row / unblocked / routed) inside the 2026-12-15T02:17:27Z–02:18:24Z window and which stayed blocked, how that splits by zero-open/doubles flags and HELP-age bands, how wave-56 rotates against wave-55, what git40's own ledger reads at its sixth evidenced escape, and the ranked rule with deciding numbers. Deliverable: this one new study file; no code, no engine/bot edits, no other study touched, no edit to any blocked row.
- **BEST**: reuse-after-audit, gap only. The mechanism is owned: H01 (`burst/KIT_PREAMBLE.txt:19`, read 2026-12-15) frees a blocked seat; the two-gauge split by `studies/blocked-to-todo-migration-1210.md:59-73` (2026-12-11); seat-free is not row-released (`tests/test_help_blocked_release_1210.py`, 2026-12-11); escape endpoints (land/unblock/route) and censoring by `studies/git24-help-escape-resolution-rate-wave6-1214.md` (2026-12-14); the landing-wave template and this seat's own chain (#1 wave-12 … #5 wave-51, median gap 11215 s) by `studies/git40-blocked-seat-recovery-wave51e-1214.md` (2026-12-15); the immediately preceding landing probe (land 2/14 {git21,git24}, 0/15 rows, byte-identical doubles run, three follow-up predictions) by `studies/git21-blocked-seat-recovery-wave55-1214.md` (2026-12-15), whose predictions are tested here. Gap owned here: nobody has read the wave-56 window as a blocked-seat recovery outcome — the 23 lands at 2026-12-15T02:17:27Z–02:18:24Z (brief, 2026-12-15) joined against the blocked ∩ zero-open and blocked ∩ doubles sets, the wave-55→56 rotation, and git40's escape #6. Sibling fill24 rows on this same window (git1,2,4–9,11,13,19,20,32,34,35,39,42,43,45,46,47,49,50; allocation in this row's brief, 2026-12-15) own their own files and angles; this file is git40's fourth-cohort seat-level read and duplicates none of them.
- **DATA**: Tier B = this row's brief (2026-12-15: 23 rows landed git 2026-12-15T02:17:27Z–02:18:24Z on git2,4,5,6,7,8,9,11,13,19,20,32,34,35,39,40,42,43,45,46,47,49,50, proofs PASS, plus git1 routing-out; probe claimed27/todo0/blocked15; doubles git2,3,10,14,16,21,24,27; zero-open git1,4,5,6,7,8,9,11,13,19,20,32,34,35,39,40,42,43,45,46,47,49,50; blocked15 rows / 14 seats git1,2,9,10,13,14,16,19,21,24,27,34,40,42 HELP originals — cite, do not edit; scoped landed >=1983, 23 new since 2026-12-15T02:17:25Z). Tier M = in-clone commits measured 2026-12-15 (`git log --all --grep=wave56` → 0 hits; HEAD `59f18ce` committer 2026-12-15T02:39:30Z). Tier D = set intersections and `datetime`/`statistics` arithmetic recomputed 2026-12-15. Hub `claimed_at`, per-row HELP `at`/ground/round, per-row LANDED seconds inside the 57 s window, row identity of the 23 lands, and the exact probe instant are not in this clone (`burst/supervisor.py:102-106` drops the event `at`; `.superleader/` board DB gitignored/absent) — labelled unscanned (NIC), never interpolated.
- **PLAN**: (1) stand-down (slug free, verified 2026-12-15: no `*wave56*` file in `studies/`); (2) freeze B56 and the landed set from the brief (tier B) and audit the git clock (tier M); (3) join blocked ∩ landed, blocked ∩ zero-open and blocked ∩ doubles; (4) outcome and band tables (n + medians/rates), fifteenth-row caveat; (5) extend the cross-wave table through wave-56 with the recomputed median, test wave-55's follow-up predictions seat-level, and extend git40's ledger to escape #6; (6) ranked recipe with deciding numbers and a named winner; (7) limits/unscanned scope; (8) checker sub-agent runs the brief CHECK + freshness + full suite.
- **DONE-10/10**: file exists and is non-empty; question, method (row sets + time fields + bands), results table (n + medians/rates), ranked recipe with deciding numbers and a named winner, limits/unscanned scope all present; >=5 dated citations; brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5; `python3 tools/study_freshness_check.py` exits 0; `git status` shows only this file added by this row (pre-existing harness `opencode.json` modification excepted, never staged — see CHECK); full suite green.

Stand-down: `studies/git40-blocked-seat-recovery-wave56d-1214.md` did not exist before this round (verified 2026-12-15; no `*wave56*` study file in this worktree). Suffix `d` denotes the fourth parallel cohort on the wave-56 event (git9 wave56 first, git13 wave56b second, git19 wave56c third, this file fourth, per the brief allocation 2026-12-15) — not a later wave.

## The board's own goal (quoted, not rewritten by this file)

> "**Done means: a new user, with only Python and git, points the kit at their own repository and their own agents, and a lead agent plans, hands out, checks and lands work without a person in the loop**, using only free infrastructure." — `docs/MASTER_GOAL.md:3-5`, read 2026-12-15.

This study serves that goal through the leader's blocked-seat rule: a seat whose row is HELP-blocked must not idle (H01), and a leader must never read a seat's replacement landing as the blocked row's resolution.

## Question

At the wave-56 probe (tier B, 2026-12-15), 15 rows sit HELP-blocked on 14 seats (git1,2,9,10,13,14,16,19,21,24,27,34,40,42 — the identical list read at waves 45, 47, 49, 50, 51, 53 and 55), claimed27/todo0/blocked15, 23 seats read zero-open, 8 seats read doubled, and 23 rows landed at 2026-12-15T02:17:27Z–02:18:24Z (proofs PASS) plus git1 routing-out. **For a seat that is HELP-blocked, what is its wave-56 recovery outcome — did it escape (land a replacement row, unblock, or get routed) inside the window or stay blocked — and what rule should a leader run first?** Sub-questions: (a) of the 14 blocked seats, how many land a replacement row in-window (escape-by-land) vs stay censored, and does the landed cohort break wave-55's perfect flag coincidence? (b) how does the escape cohort split by the probe's zero-open list, doubles list and carried HELP-age bands? (c) how does wave-56 rotate against wave-55 (land 2/14, predictions at `studies/git21-blocked-seat-recovery-wave55-1214.md:208`, 2026-12-15), and what does git40's own ledger read at its sixth evidenced escape?

Terms, as the tree defines them: a HELP-blocked row has an open HELP ask (`studies/git16-help-escalation-threshold-1210.md:16-24`, 2026-12-10); "open" for a seat is `todo+claimed+running` (`studies/git22-zero-open-seat-detector-1210.md:25`, 2026-12-10), so a blocked row does not count as open and the seat reads zero-open while still holding the blocked row (two-gauge split, `studies/blocked-to-todo-migration-1210.md:59-73`, 2026-12-11). An escape is defined three ways, kept separate because they are not the same event (`studies/git24-help-escape-resolution-rate-wave6-1214.md`, 2026-12-14): **land** (a LANDED event on a replacement row while the blocked row stays held), **unblock** (a READY flip on the blocked row itself), **route** (the seat is refilled with a replacement row while the blocked row still stands). "Doubles" is the brief's word and is undefined in-clone (precedent `studies/git13-blocked-seat-recovery-wave45-1214.md:31`, 2026-12-14), so the second row's kind on a doubled seat is unscanned; only set arithmetic on the flag is claimed here.

One-line answer: **wave-56 lands 7 of 14 blocked seats (50.0%: git2,9,13,19,34,40,42) plus git1 routing-out — 8/14 = 57.1% seat-freed — while 0 of 15 blocked rows resolve; the wave-53/55 perfect flag coincidence breaks for the first time on a landing wave, by exactly one seat per flag (zero-open blocked land 6/7 with git1 route-only, non-zero-open land 1/7 = git2, a doubled seat that landed yet is not zero-open; the two flags still coincide with each other on the blocked seats); wave-55's predictions (a) count non-decreasing (2 → 7) and (b) cohort follows the rotated zero-open un-doubled set (directionally holds: {git21,git24} repeat nothing, 6 of the new set land) hold, (c) stock moves only on release events holds (identical list, eighth consecutive read probe); cross-wave median stays 14.3% (n=18); git40 escapes for the sixth evidenced time, gap bracket [4451, 4559] s, median gap now 6321.5 s (n=5). DECIDED: treat a HELP-blocked seat as seat-free, refill zero-open un-doubled blocked seats first at the naming probe, count an escape only when the replacement row LANDS (print git1-class routings as ROUTE, never pooled into the land rate), re-read at the follow-up probe, log a per-seat escape counter — ranked rule 1 below.**

## Prior work read (named, read 2026-12-15 before writing)

1. `studies/git21-blocked-seat-recovery-wave55-1214.md` (git21, 2026-12-15, read in full this run) — the immediately preceding landing probe on the identical blocked list: land 2/14 {git21,git24}, 0/15 rows, zero-open == landed (8/8), doubles 13 seats, cross-wave median 14.3% (n=17), predictions (a)/(b)/(c) at `:208` tested here. Template and delta baseline.
2. `studies/git40-blocked-seat-recovery-wave51e-1214.md` (git40, 2026-12-15, read in full this run) — this seat's own ledger: escapes #1 wave-12, #2 wave-15, #3 wave-28, #4 wave-45, #5 wave-51 (window 2026-12-15T01:02:25Z–01:03:16Z); gaps midpoints 2680.5 / 16109 / 17316 / 6321.5 s, median 11215 s (n=4). Extended here to #6.
3. `studies/git21-blocked-seat-recovery-wave53-1214.md` (git21, 2026-12-15, via S2) — the first probe where zero-open == landed read post-land; origin of wave-55's repeated pair.
4. `studies/blocked-to-todo-migration-1210.md:59-73` (2026-12-11) — owns the status-gauge vs decisive-note split. Reused for the two-gauge reading.
5. `tests/test_help_blocked_release_1210.py` (2026-12-11) — seat-free is not row-released. Reused as the mechanism proof.
6. `studies/git24-help-escape-resolution-rate-wave6-1214.md` (2026-12-14) — owns the escape-endpoint definitions (land/unblock/route) and censoring discipline.

## Evidence availability (measured 2026-12-15, this run unless dated otherwise)

| # | Claim | Evidence |
|---|---|---|
| E1 | Board fields (`claimed_at`, per-row HELP `at`/ground/round, per-row LANDED seconds inside the 57 s window, row identity of the 23 lands, the exact probe instant) are hub-side, not exported to this clone | `burst/supervisor.py:102-106` drops the event `at` (re-read this run); `.superleader/` gitignored/absent (measured 2026-12-15) |
| E2 | Wave-56 hub facts (tier B): 23 rows landed git 2026-12-15T02:17:27Z–02:18:24Z on git2,4,5,6,7,8,9,11,13,19,20,32,34,35,39,40,42,43,45,46,47,49,50 (proofs PASS) plus git1 routing-out; probe claimed27/todo0/blocked15; doubles git2,3,10,14,16,21,24,27; zero-open git1,4,5,6,7,8,9,11,13,19,20,32,34,35,39,40,42,43,45,46,47,49,50; scoped landed >=1983 (23 new since 2026-12-15T02:17:25Z) | brief of row t_261215022808775cfb (2026-12-15) |
| E3 | Blocked set (tier B): 15 HELP rows on 14 seats git1,2,9,10,13,14,16,19,21,24,27,34,40,42 at the wave-56 probe — the identical seat list to waves 45, 47, 49, 50, 51, 53 and 55 | brief of row t_261215022808775cfb (2026-12-15); `studies/git21-blocked-seat-recovery-wave55-1214.md:29,63` (2026-12-15) |
| E4 | Git clock (tier M): `git log --all --grep=wave56` → 0 hits; HEAD `59f18ce` committer 2026-12-15T02:39:30Z — no carrier commit for any wave-56 land is named wave56 in this clone, so per-seat land ordering inside the window is NIC here and none is invented | `git log --all`, measured this run |
| E5 | My own row t_261215022808775cfb filed 2026-12-15T02:28:08Z (584 s after the window end, 641 s after its start) — a wave-56 refill filing for the emptied, HELP-blocked git40 seat, in flight at filing | row-id decode (first 12 digits as YYMMDDHHMMSS UTC, `tests/test_fill23_claim_to_land_1210.py:147`, 2026-12-10), measured this run (tier D) |
| E6 | Wave-55 reading (tier B via sibling): land 2/14 {git21,git24}, 0/15 rows resolved, doubles 13 seats, zero-open == landed 8 seats, scoped >=1960, median 14.3% (n=17), predictions at :208, HELP bands/median-age carry at :82,127 | `studies/git21-blocked-seat-recovery-wave55-1214.md:33,113-127,151,208` (2026-12-15) |
| E7 | git40 ledger through #5 (tier B/M via sibling): escapes waves 12/15/28/45/51; gap midpoints 2680.5 / 16109 / 17316 / 6321.5 s, median 11215 s (n=4); age stamps sweep 2026-12-14T08:52:39Z / round-4 2026-12-14T08:44:34Z; censored at waves 53 and 55 (not in either landed pair) | `studies/git40-blocked-seat-recovery-wave51e-1214.md:162-171` (2026-12-15); `studies/git21-blocked-seat-recovery-wave55-1214.md:92-105` (2026-12-15) |

## Method

Row sets (all dates 2026-12-15 unless stated):

- **Blocked cohort B56** (n=15 rows / 14 seats at the wave-56 probe, tier B): git1,2,9,10,13,14,16,19,21,24,27,34,40,42 (E3). The duplicate 15th blocked row sits on one of these 14 seats; which seat is unscanned (E1). Every seat rate is stated on the 14 seats with the row-gauge figure (0/15 resolved) beside it.
- **Landing set L56** (n=23 seats, tier B): git2,4,5,6,7,8,9,11,13,19,20,32,34,35,39,40,42,43,45,46,47,49,50 — seats whose rows landed git in 2026-12-15T02:17:27Z–02:18:24Z, proofs PASS (E2). Row identity per land is NIC (E1/E4); seat-level landing is the tier-B reading, no per-seat ordering inside the 57 s window is claimed.
- **Zero-open set Z56** (n=23 seats, tier B): git1,4,5,6,7,8,9,11,13,19,20,32,34,35,39,40,42,43,45,46,47,49,50 — equals (L56 − {git2}) ∪ {git1 routing-out} (tier D): 22 of 23 landed seats are zero-open, git2 landed but is not zero-open, and the one zero-open non-landed seat is the routing-out git1. Zero-open is therefore **not** byte-identical to landed at wave-56, unlike waves 53/55.
- **Doubles set D56** (n=8 seats, tier B): git2,3,10,14,16,21,24,27 (E2).
- **Escaped-by-land cohort E56** (n=7 seats): B56 ∩ L56 = {git2,git9,git13,git19,git34,git40,git42}. Escape = a replacement row landed on the seat while the blocked row stays held (0/15 rows resolved, E3).
- **Routed-only seat R56** (n=1): git1 — blocked, zero-open, un-doubled, routing-out (E2), not landed in-window. Kept apart from E56 throughout; seat-freed = E56 ∪ R56 (n=8).
- **Stayed-blocked cohort SB56** (n=6 seats neither landed nor routed): git10,14,16,21,24,27 — in B56, no land and no routing evidenced in the window (censored for both endpoints at this probe), not refuted.
- **Prior cohorts** (never pooled into B56's denominator): wave-45 {git13,14,16,24,40}, wave-47 {git19}, wave-49 {git1,13,14,16,19}, wave-51 {git9,13,14,16,19,34,40,42}, wave-53 {git21,git24}, wave-55 {git21,git24} (E6/E7).

Time fields:

- `land_at` (wave level only) — window 2026-12-15T02:17:27Z–02:18:24Z, span 57 s over 23 lands (mean gap 57/22 ≈ 2.59 s between successive land stamps as bracketed, tier D; per-seat stamps NIC, E1/E4).
- `probe_at` — unstamped in the brief (NIC); counts are the tier-B reading around it. Dated brackets (tier D): floor base 2026-12-15T02:17:25Z → window start 2 s; window end → my filing 584 s; wave-55 window end 2026-12-15T02:01:15Z → wave-56 window start 972 s.
- `filed_at` — decodable only for my own row (E5), tier D.
- Derived legs (recomputed this run with stdlib `datetime`): stock sweep 2026-12-14T08:52:39Z (wave-45 era) → wave-56 window start 62688 s (17h24m48s); wave-32 latest probe bound 2026-12-14T19:41:26Z → window start 23761 s (every B56 seat was already in the wave-32 blocked set per the wave-51 chain, E7, so HELP→land legs are guaranteed lower bounds ≥23761 s). Carried median stamped HELP age (E6): >=62955 s at the wave-55 window end 2026-12-15T02:01:15Z (n=11), shifted by the recomputed 972 s / 1029 s to the wave-56 window start/end = ≥63927 s / ≥63984 s (tier-D shift, labelled bound).

Bands (by the brief's per-seat flags, then by carried HELP-age cohort — same shape as the wave-45/47/49/50/51/53/55 siblings so cohorts are comparable):

- Band Z (zero-open at probe): B56 ∩ Z56 = {git1,git9,git13,git19,git34,git40,git42}, n=7 — 6 landed + git1 routed. B56 \ Z56 = {git2,git10,git14,git16,git21,git24,git27}, n=7 — 1 landed (git2).
- Band D (doubled at probe): B56 ∩ D56 = {git2,git10,git14,git16,git21,git24,git27}, n=7 — 1 landed (git2); B56 \ D56 = {git1,git9,git13,git19,git34,git40,git42}, n=7 — 6 landed + git1 routed. On B56 the two flags still coincide exactly (zero-open ⇔ un-doubled, complements of 7), but neither coincides with landing: the deviations are git2 (doubled/non-zero-open yet landed) and git1 (zero-open/un-doubled yet route-only) — one seat breaking each flag split.
- Band F/A/S/E/W (HELP-age cohorts carried from wave-45, E6): F n=6 (git13,14,16,19,27,42), A n=3 (git2,10,24), S-only n=2 (git21,40), E n=2 (git1,9), W n=1 (git34, age NIC). The 15th blocked row (duplicate seat unscanned, E2) cannot be banded and is excluded from seat-level bands.

Censoring: a seat with no landing observed in the window is censored at the probe (its escape-by-land time is > window end, or never), never counted as zero-duration and never as a point, per `studies/git24-help-escape-resolution-rate-wave6-1214.md` (2026-12-14). A landed seat is likewise censored for the unblock/row-resolution endpoint until its blocked row itself releases. Post-probe legs are unscanned here (E4), so the wave-56 rate is a probe-instant reading.

## Results

### Table 1 — outcome by seat at the wave-56 probe (n=14 blocked seats / 15 rows; tier B flags)

| Seat | HELP-age band | Zero-open? | Doubled? | Landed in window? | Outcome at probe |
|---|---|---|---|---|---|
| git2 | A | no | yes | yes (E2) | **escaped by land (seat gauge)** — the one doubled/non-zero-open escaper; blocked row still held |
| git9 | E | yes | no | yes | **escaped by land**; blocked row still held |
| git13 | F | yes | no | yes | **escaped by land**; blocked row still held |
| git19 | F | yes | no | yes | **escaped by land**; blocked row still held |
| git34 | W | yes | no | yes | **escaped by land**; blocked row still held (age NIC) |
| git40 | S-only | yes | no | yes | **escape-by-land #6 on its own ledger**; blocked row still held (this study is that seat's wave-56 refill, E5 — self-reading labelled) |
| git42 | F | yes | no | yes | **escaped by land**; blocked row still held |
| git1 | E | yes | no | no — routing-out (E2) | **routed only (seat-freed, not landed)**; blocked row still held |
| git10 | A | no | yes | no | still blocked (censored) |
| git14 | F | no | yes | no | still blocked (censored) |
| git16 | F | no | yes | no | still blocked (censored) |
| git21 | S-only | no | yes | no | still blocked (censored) |
| git24 | A | no | yes | no | still blocked (censored) |
| git27 | F | no | yes | no | still blocked (censored) |

Non-blocked landed seats in the same window (not in B56): git4,5,6,7,8,11,20,32,35,39,43,45,46,47,49,50 — 16/23 lands (69.6%) on seats with no HELP-blocked row.

Outcome counts at the probe: E-land 7/14 seats = 50.0% (row gauge: 0/15 blocked rows resolved = 0%; seat-freed incl. route 8/14 = 57.1%); censored for land 7/14 = 50.0%, of which route-only 1 (git1) and neither 6/14 = 42.9%. E-unblock (own-row READY flip) 0 observed. Self-reading labelled: git40 is in E56 and this study is that seat's wave-56 refill (filed 02:28:08Z, E5) — the seat's inclusion rests on the brief's tier-B lists (E2/E3), not on this file.

### Table 2 — probe-endpoint rate by flag and HELP-age band (land and route kept apart)

| Band / measure | n | Landed (seat gauge) | Routed only | Rate |
|---|---:|---:|---:|---|
| Zero-open blocked (Band Z) | 7 | 6 | 1 (git1) | land 6/7 = 85.7%; freed 7/7 = 100.0% |
| Not zero-open blocked | 7 | 1 (git2) | 0 | land 1/7 = 14.3% (censored 6/7) |
| Un-doubled blocked | 7 | 6 | 1 (git1) | land 6/7 = 85.7%; freed 7/7 = 100.0% |
| Doubled blocked | 7 | 1 (git2) | 0 | land 1/7 = 14.3% (censored 6/7) |
| F (fresh round-4) | 6 | 3 (git13,19,42) | 0 | land 3/6 = 50.0% |
| E (wave-entry) | 2 | 1 (git9) | 1 (git1) | land 1/2 = 50.0%; freed 2/2 = 100.0% |
| A (aged) | 3 | 1 (git2) | 0 | land 1/3 = 33.3% |
| S-only (stock-era) | 2 | 1 (git40) | 0 | land 1/2 = 50.0% |
| W (git34, age NIC) | 1 | 1 (git34) | 0 | land 1/1 = 100.0% |
| **Total B56** | **14 seats / 15 rows** | **7 seats** | **1 seat (git1)** | **land 7/14 = 50.0% seats; freed 8/14 = 57.1%; 0/15 = 0% rows resolved** |
| Blocked share at probe | 15 of 42 | — | — | 15/(claimed27+todo0+blocked15) = 35.7% |

Band sizes n<=7 are printed for completeness; the stable readings are the totals and the (now imperfect) flag splits — 6/7 vs 1/7 on land, 7/7 vs 1/7 on freed, twice over. The duplicate 15th blocked row's seat is unscanned (E2), so the seat rate (land 7/14) is the headline and any row-level landed rate is a bound, not a point. HELP→land lower bound: every B56 seat ≥23761 s (wave-32 bound), so the cohort median HELP→land lower bound is likewise ≥23761 s (n=14, tier D); carried median stamped HELP age ≥63927 s at the window start / ≥63984 s at the window end (n=11, tier-D shift, E6). Window geometry: 23 lands in 57 s (mean gap ≈2.59 s), 2 s after the 2026-12-15T02:17:25Z floor base — a batch stamp, not an organic spread; per-seat order inside the window is NIC (E4).

### Table 3 — escape endpoints across the series (probe-instant readings; denominators as published per wave, never pooled)

| Wave | Blocked seats | Escape-by-land (probe) | Land rate | Source |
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
| wave-43 | 14 | 3 (git1,10,21) | 21.4% | `studies/git21-blocked-seat-recovery-wave43-1214.md:99` (2026-12-14) |
| wave-45 | 14 | 5 (git13,14,16,24,40) | 35.7% | `studies/git13-blocked-seat-recovery-wave45-1214.md:137` (2026-12-14) |
| wave-47 | 14 | 1 (git19) | 7.1% | `studies/git19-blocked-seat-recovery-wave47-1214.md:126` (2026-12-15) |
| wave-49 | 14 seats / 15 rows | 5 (git1,13,14,16,19) | 35.7% seats (0/15 rows) | `studies/git13-blocked-seat-recovery-wave49-1214.md:139` (2026-12-15) |
| wave-50 | 14 seats / 15 rows | 0 evidenced (route 2: git21,24) | 0.0% seats (0/15 rows) | `studies/git21-blocked-seat-recovery-wave50-1214.md:143` (2026-12-15) |
| wave-51 | 14 seats / 15 rows | 8 (git9,13,14,16,19,34,40,42) | 57.1% seats (0/15 rows) | `studies/git40-blocked-seat-recovery-wave51e-1214.md:147` (2026-12-15) |
| wave-53 | 14 seats / 15 rows | 2 (git21,24) | 14.3% seats (0/15 rows) | `studies/git21-blocked-seat-recovery-wave53-1214.md:145` (2026-12-15) |
| wave-55 | 14 seats / 15 rows | 2 (git21,24) | 14.3% seats (0/15 rows) | `studies/git21-blocked-seat-recovery-wave55-1214.md:149` (2026-12-15) |
| **wave-56** | **14 seats / 15 rows** | **7 (git2,9,13,19,34,40,42) + route git1** | **50.0% seats (0/15 rows)** | **this file (2026-12-15)** |

Cross-wave median escape-by-land rate = 14.3% (n=18 waves incl. wave-56's 50.0%, median of the stated rates, recomputed 2026-12-15, tier D) — unchanged from wave-55's 14.3% (n=17): the 9th and 10th of 18 sorted rates are both 14.3%. Wave-56's 50.0% is the second-highest rate on an n=14 denominator in the series (after wave-51's 57.1%) and about 3.5x that median (50.0/14.3). Waves 52/54 blocked-seat facets remain unscanned (E6 chain) and are absent from the median, not read as 0% (see Limits). Rates are never pooled across waves.

### Table 4 — wave-55 -> wave-56 deltas on the identical blocked list, and git40's own ledger extension

| Measure | n | Value |
|---|---|---|
| Blocked stock | 15 rows / 14 seats -> 15 / 14 | identical seat lists (E3/E6) at an **eighth** consecutive read probe (waves 45, 47, 49, 50, 51, 53, 55, 56 read; wave-52 blocked facet and wave-54 unscanned); 0 entries, 0 exits across the read probes; core stock age at the wave-56 window start 62688 s (17h24m48s) from the 2026-12-14T08:52:39Z sweep |
| Probe counts | claimed43/todo1/blocked15 -> claimed27/todo0/blocked15 | total 59 -> 42 (−17); blocked unchanged at 15 (share 25.4% -> 35.7% with no new blocked seat) |
| Doubles list | 13 seats -> 8 seats | dropped exactly {git1,9,13,19,34,40,42} (the B56∩Z set); added exactly {git21,24} (the wave-53/55 landed pair, both censored at wave-56); retained git2,3,10,14,16,27. Blocked∩doubles 12 -> 7 |
| Zero-open list | 8 landed seats (Z55 == L55) -> 23 seats ((L56−{git2}) ∪ {git1}) | **no longer byte-identical to landed** — first break in the waves-53/55 pattern: a landed seat (git2, doubled) reads non-zero-open, and a route-only seat (git1) reads zero-open |
| Endpoint at probe | land 2/14, unblock 0/14 -> land 7/14, route-only 1/14 (git1), unblock 0/14 | wave-55 prediction (a) holds (count non-decreasing: 2 -> 7); prediction (b) holds directionally (cohort follows the rotated set, {git21,git24} land nothing, but git2 lands outside the zero-open un-doubled set and git1 inside it only routes) |
| Escape-cohort overlap | wave-55 {21,24} ∩ wave-56 {2,9,13,19,34,40,42} = ∅ | **disjoint** — rotation, not the wave-53→55 exact repeat; cumulative distinct escape-by-land seats across waves 45+47+49+51+53+55+56 = {1,2,9,13,14,16,19,21,24,34,40,42} = 12/14 = 85.7% (wave-56 adds git2, its first land in the waves-45+ span); never in that span: {git10,git27} |
| Scoped landed | >=1960 -> >=1983 (+23) | floor rises by exactly the brief's 23 wave-56 lands since 2026-12-15T02:17:25Z (E2); the interval between the wave-55 probe and that floor base is unscanned here — floors are minima, not counts (see Limits) |
| Window geometry | 26 s span, 8 lands, mean gap ≈3.71 s -> 57 s span, 23 lands, mean gap ≈2.59 s | same batch-stamp shape at wave-51 scale (23 lands); wave-55 window end -> wave-56 window start = 972 s |

| git40 reading | Window / probe (UTC) | Endpoint | Age bracket (sweep 08:52:39Z / round-4 08:44:34Z stamps) | Gap from prior escape |
|---|---|---|---|---|
| wave-51 #5 | 2026-12-15T01:02:25Z–01:03:16Z (tier B, cited E7) | escape-by-land | 58186-58237 s / 58671-58722 s (cited) | #4→#5 6280-6363 s (cited) |
| waves 53/55 | 2026-12-15 (cited E6/E7) | retained (censored; doubled, not landed) | ≥58186 s onward (sweep-basis bracket, cited E7) | — |
| **wave-56 #6** | **window 2026-12-15T02:17:27Z–02:18:24Z (tier B)** | **escape-by-land (this file's seat)** | **62688-62745 s / 63173-63230 s** | **#5→#6 4451-4559 s (midpoint 4505 s)** |

Ledger statistics updated (tier D over stated legs): evidenced escapes on the git40 chain = 6 by wave-56, 0 own-row resolutions across all readings; gaps n=5, midpoints 2680.5 / 16109 / 17316 / 6321.5 / 4505 s → **median gap 6321.5 s, mean 9386.4 s** (hub-window basis; the #5 leg's basis caveat is cited at E7). The #5→#6 gap (4451-4559 s) is the second-shortest on the chain; median recurrence fell from 11215 s (n=4, cited) to 6321.5 s (n=5) on one new leg — recurrence on this chain is volatile, not settled. Blocked row: 0 own-LANDED flips; age at escape #6 bracket [62688, 63230] s sits below the carried cohort median lower bound ≥63984 s at the window end — again, the escaper is not the oldest row. "#6" is a lower bound on its own chain over the read series (waves 52/54 unscanned, E6), not a fleet rank claim.

Rotation on the identical list (land endpoint, tiers as cited): wave-45 {13,14,16,24,40}, wave-47 {19}, wave-49 {1,13,14,16,19}, wave-51 {9,13,14,16,19,34,40,42}, wave-53 {21,24}, wave-55 {21,24}, wave-56 {2,9,13,19,34,40,42}. Occurrence counts in that span: git13/git19 ×4; git14/git16/git24/git40 ×3; git9/git21/git34/git42 ×2; git1/git2 ×1; git10/git27 ×0. No seat lands at every wave; the repeat core is two seats, and the two never-landers are both doubled at wave-56.

### Deciding numbers (all recomputed 2026-12-15)

- **Seat land 7/14 = 50.0%; seat-freed 8/14 = 57.1%; row resolution 0/15 = 0%.** The same probe that lands replacement rows on seven blocked seats (and routes an eighth) still lists all 15 blocked HELP originals (E3). Pooling git1's route into the land rate would print 57.1% against a true land rate of 50.0% — a 7.1-point overstatement on endpoint pooling alone, before the 57.1-point two-gauge gap to 0/15 rows (`tests/test_help_blocked_release_1210.py`, 2026-12-11; `studies/blocked-to-todo-migration-1210.md:59-73`, 2026-12-11).
- **The flag coincidence breaks — by one seat per side.** Zero-open blocked land 6/7 (85.7%) vs non-zero-open 1/7 (14.3%); un-doubled identical. git2 (doubled, non-zero-open) landed, so a doubled flag no longer predicts staying at a landing probe; git1 (zero-open, un-doubled) only routed, so the zero-open un-doubled set predicts freed (7/7) better than landed (6/7) this wave. Association only: flags are post-window probe readings and zero-open is partly constructed from the landed/emptied lists (see Limits).
- **"Landed ⇒ zero-open" is refuted at wave-56.** 22/23 landed seats are zero-open, but git2 landed and reads non-zero-open (E2, tier D) — consistent with a doubled seat holding a second open row after its replacement landed ("open" = todo+claimed+running, 2026-12-10). Waves 53/55's Z == L identity was a property of those waves' allocations, not of the flags.
- **Wave-55's predictions: (a) holds, (b) holds directionally with its first imperfection, (c) holds.** (a) Seat-land count non-decreasing: 2 → 7. (b) Cohort follows the rotated zero-open un-doubled set, not {git21,git24}: the wave-53/55 pair lands nothing (both doubled, non-zero-open, censored), 6 of the new 7-seat set land and the 7th routes — but git2 lands from outside the set, so the predicate is now a 6/7-plus-1/outside reading, not an exact set identity. (c) Blocked stock changes only on release events: identical 15/14 lists, 0 exits, eighth consecutive read probe, core held 62688 s.
- **The stock did not move — eighth consecutive read probe.** Identical 15-row/14-seat lists at waves 45, 47, 49, 50, 51, 53, 55 and 56 (wave-52 blocked facet and wave-54 unscanned); 0 exits across the read probes. Twelve distinct seats have escaped-by-land cumulatively across waves 45+47+49+51+53+55+56 (12/14 = 85.7%); zero rows have left. Routing and seat lands move work, never the block.
- **Rotation is total again, and the doubles list carries it.** Wave-56's landed cohort is disjoint from wave-55's {git21,git24}; the doubles list drops exactly the 7 zero-open blocked seats and re-adds exactly {git21,git24}. A leader reading only the blocked list sees no change across eight probes; the flag delta is the only place the cohort turns over.
- **Age does not gate landing this wave.** Landed seats span every HELP-age band (F 3/6, A 1/3 incl. the doubled exception git2, S-only 1/2, E 1/2, W 1/1) while the fresh F band still censors 3/6 (git14,16,27 — all doubled). With band n≤6, no band rate ranks bands; the flag set, not the band, is the landing predicate at this probe.
- **Median escape-by-land is unmoved by a 50.0% wave — 14.3% (n=17 → n=18).** Both middle rates of the extended panel are 14.3% (tier-D recompute over Table 3, 2026-12-15). Wave-56's own 50.0% equals wave-51's scale minus one seat (8 vs 7 lands on the same denominator) and is not an outlier against the series high.

## Findings

F1. **Wave-56 prints seat lands and one route, not row recovery.** 7/14 blocked seats land a replacement row (50.0%), 1 more routes (git1; freed 8/14 = 57.1%), 0/15 blocked rows resolve, 0/14 unblock at the probe. The reading is censored on the row endpoint: every escaped seat's blocked row still stands (E3).

F2. **Three endpoints, kept apart, are what make wave-56 readable.** Land 7, route-only 1, unblock 0. Pooling route into land overstates the land rate by 7.1 points (57.1% vs 50.0%); pooling seat-lands into row resolutions overstates by 50.0 points against 0/15 rows. The separation is the finding, not bookkeeping.

F3. **Landing while blocked is the two-gauge reading, eighth read probe running.** The probe names all eight freed seats blocked after their lands/route; the note gauge holds 0/15 exits; stock identical across waves 45, 47, 49, 50, 51, 53, 55 and 56. Seat-free ≠ row-released (`tests/test_help_blocked_release_1210.py`, 2026-12-11); flow conservation — the stock changes only on release events on the blocked rows themselves, which this clone cannot read (E1).

F4. **Both probe flags still coincide with each other but no longer perfectly with landing — first imperfect landing wave in the read series.** Waves 45/49/51/53/55 printed exact flag↔land identities on the blocked cohort; wave-56 prints 6/7 vs 1/7 twice (land) and 7/7 vs 1/7 (freed). The deviations are named seats, not noise to average away: git2 landed doubled/non-zero-open, git1 routed zero-open/un-doubled. A leader quoting "zero-open un-doubled blocked seats escaped 7/7" at wave-56 must say freed-by-land-or-route, and must disclose git2 outside the set.

F5. **Wave-55's follow-up predictions hold, with (b) losing its exactness.** (a) Non-decreasing seat-land count: 2 → 7. (c) Stock moves only on release events: stock unchanged. (b) Cohort follows the rotated set rather than repeating {git21,git24}: holds as direction (disjoint cohort, pair censored) and fails as set identity (git2 outside, git1 route-only inside). The predicate survived rotation and gained its first priced exceptions.

F6. **"Zero-open == landed" was an allocation property, not a flag meaning.** Waves 53/55 read the identity twice; wave-56 breaks it on both sides (git2 landed-not-zero-open, git1 zero-open-not-landed, E2). The pre-land reading of zero-open remains wave-51's emptied-seat list; at wave-56 zero-open is again a post-window probe reading, so neither flag is credited causally — the follow-up re-read with per-seat stamps remains the evidence (F4).

F7. **git40's sixth evidenced escape shortens its recurrence again.** Gap #5→#6 bracket [4451, 4559] s (midpoint 4505 s), the second-shortest on the chain; median gap 11215 s (n=4, cited) → 6321.5 s (n=5). The seat escaped at age [62688, 63230] s, below the carried cohort median bound ≥63984 s, with zero own-row flips across all six readings. A boolean "escaped" gauge would hide all of this (E7).

F8. **The wave-56 measurement ceiling is per-row stamps, wave-52's blocked facet, and wave-54.** With 0 wave56 commits in `--all` (E4) and waves 52/54 unscanned in the chain, per-seat ordering inside the 57 s window, filed→land legs per row, the >=1960→>=1983 interval lands, and any git40 escape at waves 52/54 are all NIC. Any follow-up read of this cohort needs hub stamps or the pushed carrier commits, re-read at a named later instant.

## Ranked recipe: HELP-blocked seat recovery on a landing probe (scored; winner named)

Weights (same as the wave-6/12/15/16/22/24/29/43/45/47/49/50/51/53/55 siblings on this slug): seat utilisation 0.35, gauge correctness 0.25, measurability 0.20, cost/safety 0.20. Scores 1-5.

| Rank | Rule | Util. | Gauge | Meas. | Cost | Weighted |
|---|---|---|---|---|---|---|
| 1 (WINNER) | **Treat HELP-blocked as seat-free: refill it whenever a claimable row exists, zero-open un-doubled blocked seats first (the current probe's flags, not last wave's escapees); count an escape only when the replacement row LANDS — print a routing-only seat (wave-56's git1) as ROUTE and never pool it into the land rate — and re-read at the follow-up probe rather than the route or land instant; print a seat's replacement land as SEAT-LAND, never as RESOLVED; keep the blocked row held on its own notes (two gauges side by side); log a per-seat escape counter.** Deciding numbers: wave-56 lands 7/14 = 50.0% of blocked seats with 0/15 rows resolved (series land median 14.3%, n=18); freed incl. route is 8/14 = 57.1%, so endpoint separation moves the headline by 7.1 points this wave alone; the landed cohort is disjoint from wave-55's pair and follows the rotated flags with exactly two priced exceptions (git2 in from doubled, git1 route-only inside the set — F4/F5); blocked list identical at an eighth read probe (0 exits, core 62688 s); 16/23 window lands fell on non-blocked seats, so the blocked-seat escape is the subset the follow-up re-read exists to isolate; git40 counter = 6 evidenced, median gap 6321.5 s (n=5). | 5 | 5 | 4 | 4 | **4.60** |
| 2 | **Measure-only: per blocked seat print HELP origin band, probe at, replacement-row filed/land at, zero-open and double flags, per-seat escape counter, and blocked status at each instant (probe, follow-up); file nothing extra.** Correct clocks and endpoint labels, but by itself it leaves the seat idle. Adopted as rule 1's instrumentation, never instead of it. | 3 | 5 | 5 | 3 | **3.90** |
| 3 (REJECTED) | **Count the seat's route filing (or pool ROUTE into SEAT-LAND) as a land/escape of the row.** Deciding numbers against: would report 8/14 = 57.1% landed against a true 7/14 = 50.0% land rate and 0/15 blocked rows resolved; the probe still lists all 15 blocked HELP originals after the window; at wave-51 the same pooling error would overstate rows by 57.1 points. | 5 | 1 | 4 | 2 | **3.20** |
| 4 (REJECTED) | **Wait for the HELP answer before giving the seat other work.** Deciding numbers against: contradicts H01 (`burst/KIT_PREAMBLE.txt:19`, 2026-12-15); all seven wave-56 land escapes and git1's routing happened while blocked, aged ≥23761 s each, none waited for an answer event; the 6 neither-landed-nor-routed seats stayed censored at the probe. | 1 | 3 | 2 | 5 | **2.50** |
| 5 (REJECTED) | **Auto-release or reassign the blocked row when its seat lands a replacement row.** Deciding numbers against: seat-free ≠ row-released (2026-12-11); flow conservation — the stock was identical (15 rows/14 seats) across waves 45, 47, 49, 50, 51, 53, 55 and 56 while 12 distinct seats escaped-by-land; the gate never reads a HELP block (`superleader/ready_note.py:84-104` recognises READY/LANDED/SEEN/FIX, no HELP kind — via `studies/git21-blocked-seat-recovery-wave50-1214.md:194`, 2026-12-15), so a seat land cannot clear it. | 4 | 1 | 2 | 2 | **2.45** |

Arithmetic (weights 0.35/0.25/0.20/0.20): rule 1 = 1.75+1.25+0.80+0.80 = 4.60. Rule 2 = 1.05+1.25+1.00+0.60 = 3.90. Rule 3 = 1.75+0.25+0.80+0.40 = 3.20. Rule 4 = 0.35+0.75+0.40+1.00 = 2.50. Rule 5 = 1.40+0.25+0.40+0.40 = 2.45.

Winner: rule 1 — the only option that both uses the seat (utilisation 5: wave-56's cohort rotated completely off wave-55's pair onto the new flags, F5, and the refill predicate must be re-read each probe because the doubles list rotated again, 13 → 8 seats) and keeps the gauges separate (gauge 5: wave-56 is the first landing wave where pooling route into land OR doubled-flag into staying would misstate a named seat — git1 and git2 respectively — so ROUTE vs SEAT-LAND printing is load-bearing, not cosmetic). Measurability stays 4 (waves 51/53/55 scored 4): wave-56 evidences the land and route legs at seat level (E2) — but only at seat level: per-seat stamps inside the 57 s window and row identity remain NIC (E1/E4), so the follow-up re-read stays mandatory, not optional. Rule 2's clocks are adopted as rule 1's instrumentation.

Measurable check for the winner (follow-up probe): for every HELP-blocked seat print HELP `at` (or band label), probe `at`, replacement-row filed `at` and land `at` (or worktree-created proxy, labelled), zero-open flag, double flag, cumulative escape counter, and the blocked row's status at each instant; re-read the escape count at the follow-up probe, not at the route filing or the seat land. Rule 1 predicts: (a) the seat-land escape count is non-decreasing between the wave-56 probe and the follow-up (route git1 lands or stays printed as ROUTE until it does); (b) if the doubles list rotates again, the next landed/routed cohort follows the new zero-open un-doubled set rather than repeating {git2,9,13,19,34,40,42} — waves 51 and 56 are the rotation precedents (doubles 13 → 7 seats at wave-51, 13 → 8 at wave-56); (c) the blocked-row stock changes only on release events on the blocked rows themselves. Falsifiers: (a) a blocked seat leaves the list with no release event on its own row — a phantom resolution (kit S01), not a rule win; (b) git1's routing is ever printed as landed without a LANDED event on its replacement row — endpoint pooling, the F2 error; (c) a doubled blocked seat escapes while zero-open un-doubled seats with filed replacement work stay censored at two consecutive probes — rule 1's refill predicate is wrong for that seat (wave-56's single git2 land does not meet this bar).

## Limits / unscanned scope (stated honestly)

- Board fields (`claimed_at`, per-row HELP `at`/ground/round, per-row LANDED seconds inside the 57 s window, row identity of the 23 lands, refill filing stamps beyond my own row, the probe instant, and every blocked-row status after the probe) are hub-side and unscanned (E1): "landed on the seat" rests on the brief's tier-B window list (E2) plus set arithmetic, not on a board stamp or carrier commit read in this clone.
- **No wave-56 carrier commit is reachable under a wave56 name in this clone** (E4: 0 `--grep=wave56` hits in `--all`; HEAD `59f18ce` committer 2026-12-15T02:39:30Z). Per-seat ordering inside the 57 s window, per-row filed→land legs, and whether the landed rows on the seven escaped seats are their refill rows are therefore NIC; all confirmations are seat-level only.
- **Wave-54 is unscanned (absent everywhere in the wave-55 chain) and wave-52's blocked-seat facet is unscanned.** The "eighth consecutive read probe" claim covers waves 45, 47, 49, 50, 51, 53, 55 and 56 as read in this series' files — hub probes between wave-55 and wave-56 may have read the same or a different blocked list. For the same reason waves 52/54 are absent from Table 3's median, never read as 0%; git40's "#6" is its sixth evidenced escape in the read series, a lower bound over waves 52/54; and the scoped-floor interval between the wave-55 reading (>=1960) and 2026-12-15T02:17:25Z is unscanned: the >=1983 floor (E2) is a tier-B minimum at the wave-56 probe, not a count, and no finding rests on the +23 delta beyond "23 new since 02:17:25Z per the brief".
- The probe instant is unstamped in the brief: the 584 s window-end → my-filing interval (E5) is a filing lag, not the probe time, and no hub→probe lag is claimed for wave-56. Flag timing (pre-land predictor vs post-land reading) is therefore unscanned for wave-56 — which is why F4/F6 credit the flags with association only.
- 15 rows on 14 seats forces exactly one doubly-blocked seat by arithmetic, but no in-clone source names it (same bound as waves 43/45/47/49/50/51/53/55); if the brief's doubles list is exhaustive for two-row seats, the candidates are bounded to the 7 blocked ∩ doubled seats. Escape rates are therefore stated per seat; the row-gauge figure claimed is 0/15 resolved.
- "Doubles" semantics are unscanned (brief-tier word, undefined in-clone, 2026-12-14 precedent in Prior work): whether a doubled seat's second row is todo, claimed, landed or blocked is not read here; the doubles list's shrinkage wave-55→56 (13 → 8 seats overall; blocked∩doubles 12 → 7) is reported as set arithmetic only, not interpreted as a mechanism. The brief's doubles list includes git3 (not blocked); no finding rests on git3.
- Cross-wave comparison (waves 6-55) is cited from sibling studies with their own denominators and probe shapes, not re-measured here; rates are never pooled across waves, landing-wave and refill-wave endpoints are never pooled (Table 3/4), and wave-32's blocked set (includes git41) differs from B56's 14 seats. Only the median over the cited land rates is recomputed (tier D, 2026-12-15).
- The 6 neither-landed-nor-routed seats may escape by unblock, route or land after the probe; their status is "not freed at this probe", not "not escaped". The 7 landed seats' and git1's blocked rows may yet release; their status is "seat landed/routed, row censored", not "resolved".
- Sibling fill24 studies on this same wave-56 window (git1,2,4,5,6,7,8,9,11,13,19,20,32,34,35,39,42,43,45,46,47,49,50, allocation in this row's brief) are absent from this checkout at write time (no `*wave56*` file in `studies/`, measured 2026-12-15); nothing of theirs is duplicated or anticipated, and if their landed files read the same tier-B sets differently, the discrepancy belongs to the follow-up probe, not to silent edit of either file.
- Only the seats named in the brief are in scope; other seats' blocked→escape legs and non-study (engine/bot) rows are unscanned; the cadence that produced the 57 s batch window is supervisor-side.
- This study is "study only" per the brief: it changes no other file, edits no blocked row, and owns no engine/bot behaviour. Its own seat's recovery (git40 in E56, this row as its wave-56 refill) is reported as a labelled tier-B/D reading (E5, Table 1 note), never scored as proof of the rule.

## Sources (dated; reference date 2026-12-15)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | Brief of row t_261215022808775cfb (fill24 cycle477, allocation git40 blocked-seat-recovery-wave56d): 23 rows landed git 2026-12-15T02:17:27Z–02:18:24Z on git2,4,5,6,7,8,9,11,13,19,20,32,34,35,39,40,42,43,45,46,47,49,50 (proofs PASS) plus git1 routing-out; probe git claimed27 todo0 blocked15; doubles git2,3,10,14,16,21,24,27; zero-open git1,4,5,6,7,8,9,11,13,19,20,32,34,35,39,40,42,43,45,46,47,49,50; blocked15/14 HELP originals git1,2,9,10,13,14,16,19,21,24,27,34,40,42; scoped landed >=1983 (23 new since 2026-12-15T02:17:25Z) | 2026-12-15 | tool (row brief) | Probe readings, blocked set, both flags, landed set, scoped base |
| S2 | `studies/git21-blocked-seat-recovery-wave55-1214.md` (git21, 2026-12-15): land 2/14 {git21,git24}, 0/15 rows resolved, doubles 13, zero-open == landed 8 seats, scoped >=1960, median 14.3% (n=17), predictions at :208, HELP bands/median-age carry at :82,127 | 2026-12-15 | tool | Preceding probe, delta baseline, predictions under test, template |
| S3 | `studies/git40-blocked-seat-recovery-wave51e-1214.md` (git40, 2026-12-15): own-seat ledger escapes #1 wave-12, #2 wave-15, #3 wave-28, #4 wave-45, #5 wave-51 (window 2026-12-15T01:02:25Z–01:03:16Z); gaps midpoints 2680.5 / 16109 / 17316 / 6321.5 s, median 11215 s (n=4); sweep/round-4 stamps 2026-12-14T08:52:39Z / 08:44:34Z | 2026-12-15 | tool | git40 ledger predecessor, age stamps, gap legs |
| S4 | `studies/git21-blocked-seat-recovery-wave53-1214.md` (git21, 2026-12-15, via S2): land 2/14 {git21,git24}, 0/15 rows, zero-open == landed 8 seats, scoped >=1951 | 2026-12-15 | tool | Origin of the repeated pair, post-land zero-open precedent |
| S5 | `studies/git24-help-escape-resolution-rate-wave6-1214.md` (2026-12-14): escape endpoints land/unblock/route; censoring discipline | 2026-12-14 | tool | Endpoint definitions, censoring |
| S6 | `tests/test_help_blocked_release_1210.py` (2026-12-11) and `studies/blocked-to-todo-migration-1210.md:59-73` (2026-12-11): seat-free ≠ row-released; status gauge vs decisive-note gauge | 2026-12-11 | tool | Two-gauge split, flow conservation |
| S7 | `studies/git16-help-escalation-threshold-1210.md:16-24` (2026-12-10, re-read this run): a row is HELP-blocked while a HELP ask is open | 2026-12-10 | tool | HELP-blocked term |
| S8 | `burst/supervisor.py:102-106` (re-read 2026-12-15): `notes_of` drops the event `at` | 2026-12-15 | tool | NIC proof |
| S9 | `git log --all` measured this run: 0 hits for `--grep=wave56`; HEAD `59f18ce` committer 2026-12-15T02:39:30Z; no `*wave56*` study file in `studies/`; `ls tools/test_study_door.py` → absent | 2026-12-15 | tool (git measurement) | Tier-M absence proof, freeze clock, slug stand-down |
| S10 | Row-id decode of t_261215022808775cfb computed this run: filed 2026-12-15T02:28:08Z (584 s after the window end); method `tests/test_fill23_claim_to_land_1210.py:147` (2026-12-10) | 2026-12-15 | tool (row-id decode) | My filing stamp, refill labelling |
| S11 | `burst/KIT_PREAMBLE.txt:19` (H01, read 2026-12-15) and `docs/MASTER_GOAL.md:3-5` (goal quote, read 2026-12-15) | 2026-12-15 | tool | The rule this study times; the board's own goal |

Dated tally: S1-S11 = 11 dated sources, 2026-12-10 to 2026-12-15, all inside the 60-day tool threshold at reference date 2026-12-15.

Foundational methods (not counted in the dated tally; proven math, any age): flow conservation (a stock changes only by entries minus exits); set arithmetic (blocked ∩ landed/zero-open/doubles sets); median of a stated n; elapsed-time arithmetic against stated bounds; 7/14 = 50.0%, 8/14 = 57.1%, 6/7 = 85.7%, 1/7 = 14.3%, 7/23 = 30.4%, 16/23 = 69.6%, 12/14 = 85.7%, 0/15 = 0%, 15/42 = 35.7%, 3/6 = 50.0%, 1/3 = 33.3%, 1/2 = 50.0%, intervals 2 / 57 / 584 / 641 / 972 / 23761 / 62688 s, mean window gap 57/22 ≈ 2.59 s, age lower bounds 23761 s (6h36m01s) and 17h24m48s (62688 s), carried median-age shifts 62955 + 972 = 63927 s and 62955 + 1029 = 63984 s, git40 gap legs 4451-4559 s (midpoint 4505 s), median gap 6321.5 s (n=5), mean gap 9386.4 s (n=5).

## CHECK (this run, 2026-12-15)

`test -f studies/git40-blocked-seat-recovery-wave56d-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git40-blocked-seat-recovery-wave56d-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git40-blocked-seat-recovery-wave56d-1214.md --today 2026-12-15` (expect exit 0, no STALE line).

Scope: `git status --porcelain` shows only this study file added by this row. The pre-existing harness `opencode.json` modification (present on entry, 2026-12-15, measured before my first edit) is not row work, is reported here, is never staged, and is left for the supervisor — same precedent as the wave-51/wave-53/wave-55 siblings.

## FILES

studies/git40-blocked-seat-recovery-wave56d-1214.md (new, this file only)

Base HEAD at write time: `59f18ce` (committer 2026-12-15T02:39:30Z). Branch: this row's burst branch.
