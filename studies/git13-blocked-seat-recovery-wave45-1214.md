# SL-GOAL study: git13 blocked-seat recovery wave-45 — HELP escape outcomes on the wave-45 cohort (fill11 cycle461)

Slug: `git13-blocked-seat-recovery-wave45-1214` · Seat: git13 · Row: t_2612142327065fc6da (SL-GOAL fill11, cycle461)

Study date: 2026-12-14. Censor clocks: wave-45 landing window 2026-12-14T23:17:13Z-23:17:45Z (tier B, brief; 32 s, 12 rows, proofs PASS); probe counts at the wave-45 probe (tier B, brief; the probe instant itself carries no stamp in the brief — NIC, see Limits); my row filed 2026-12-14T23:27:06Z (tier D, row-id decode, 561 s after the window end); git clock quiet 2026-12-14T23:14:46Z-23:23:22Z (516 s, tier M, measured this run); freeze HEAD `67b8b52` committer 2026-12-15T00:08:21Z (tier M, measured this run).

FILES: studies/git13-blocked-seat-recovery-wave45-1214.md (new, only changed file)

## STUDY note (FIRST-GO, written before the first body line of this file)

The kit names `tools/test_study_door.py` as this note's check; it does not exist in this checkout (measured 2026-12-14: `ls tools/` holds only `study_freshness_check.py`), so per the in-tree precedent (`studies/git10-help-escape-resolution-rate-wave43-1214.md:10`, 2026-12-14) the note ships inside the deliverable and no door pass is claimed.

- **ASKS:** one dated-source study answering the git13 fill11-cycle461 allocation: blocked-seat recovery outcomes wave-45 (HELP escape; study only) — for the 15 HELP-blocked rows on 14 seats at the wave-45 probe, which seats escaped by landing a replacement row inside the 2026-12-14T23:17:13Z-23:17:45Z wave, which stayed blocked, how the escape cohort splits by the probe's zero-open and doubles flags, and which single handling rule follows with deciding numbers. Deliverable: this one new study file; no code, no other study, no engine/bot edits, and no edit to any blocked row.
- **BEST:** reuse-after-audit, gap only. The mechanism is owned: H01 (`burst/KIT_PREAMBLE.txt:19`, read 2026-12-14) frees a blocked seat ("a READY or blocked row frees its seat, not its assignee"); the two-gauge split by `studies/blocked-to-todo-migration-1210.md:59-73` (2026-12-11); seat-free proof by `tests/test_help_blocked_release_1210.py` (2026-12-11); escape endpoints (land/unblock/route) and censoring by `studies/git24-help-escape-resolution-rate-wave6-1214.md` (2026-12-14); the HELP taxonomy by `tests/test_help_blocked_taxonomy_1210.py` (2026-12-10); this seat's own cross-wave series and multi-instant reading by `studies/git13-blocked-seat-recovery-wave29-1214.md` (2026-12-14); the immediately preceding cohort on the identical blocked list by `studies/git10-help-escape-resolution-rate-wave43-1214.md` (2026-12-14). Gaps owned here: (1) nobody has joined the wave-45 landing batch to the wave-45 blocked list — first-cohort seat-level escape-by-land count for wave-45, kept separate from git14's row-level resolution-rate angle, git16's second-cohort and git40's third-cohort re-reads on this same fill (allocation, this row's brief, 2026-12-14); (2) unlike wave-29, the wave-45 carrier commits are not in this clone (`git log --all` quiet 516 s across the hub window, measured this run), so the post-probe multi-instant growth wave-29 measured (23.1% -> 38.5%) is censored here and must be labelled, not assumed; (3) the wave-43 -> wave-45 retention delta on an identical 14-seat list, and the rotation of the escape cohort between those two waves.
- **DATA:** Tier B = this row's brief (row t_2612142327065fc6da, 2026-12-14): 12 rows landed git at 2026-12-14T23:17:13Z-23:17:45Z (git11,12,13,14,15,16,23,24,25,40,47,49; proofs PASS; git11 still covered); at probe git claimed27/todo17/blocked15; doubles git1,2,3,4,8,9,10,19,21,27,34,42; zero-open git12,13,14,15,16,23,24,25,40,47,49; blocked15/14 seats (HELP originals) git1,2,9,10,13,14,16,19,21,24,27,34,40,42; scoped landed >=1881 (12 new since 2026-12-14T23:12:50Z). Tier M = in-clone commits measured this run (`git log --all`, committer clocks converted to UTC): no commit inside the wave-45 hub window; nearest before `8c1347a` 2026-12-14T23:14:46Z, nearest after `681d812` 2026-12-14T23:23:22Z (516 s quiet span containing the whole 32 s window); freeze HEAD `67b8b52` 2026-12-15T00:08:21Z. Tier D = row-id filing decode of my own row (2026-12-14T23:27:06Z; method `tests/test_fill23_claim_to_land_1210.py:145-151`, 2026-12-10) and stdlib `datetime` interval arithmetic, recomputed this run. Hub `claimed_at`, per-row HELP `at`/ground/round, per-row LANDED seconds, per-row filed instants for the 12 wave-45 rows, and the probe instant are not in this clone (`burst/supervisor.py:102-106` `notes_of` drops the event `at`; `.superleader/` board DB gitignored/absent) — labelled unscanned (NIC), never interpolated.
- **PLAN:** (1) stand-down (slug free, no `blocked-seat-recovery-wave45` file in this checkout at filing, 2026-12-14); (2) freeze the wave-45 sets from the brief (tier B) and audit the git clock (tier M); (3) join blocked ∩ landed, blocked ∩ zero-open, blocked ∩ doubles; (4) band rates by flag and by HELP-age cohort (stamps carried from the wave-43 sibling, shifted by recomputed intervals); (5) series table extended with waves 38/43/45 and the wave-43 -> wave-45 retention/rotation delta; (6) ranked recipe with deciding numbers and a named winner; (7) limits/unscanned scope; (8) checker sub-agent runs the brief CHECK + freshness + full suite.
- **DONE-10/10:** file exists and is non-empty; question with scope in/out; method (row sets + time fields + bands); results tables (n + medians/rates, elapsed bounds); ranked recipe with deciding numbers, scored arithmetic and a named winner; limits/unscanned scope; >=5 dated citations; brief CHECK green; `python3 tools/study_freshness_check.py` exits 0; `git status` shows only this file added as row work (the pre-existing harness `opencode.json` edit is not mine, is reported, and is never staged); full suite green with its pass count on the RESULT line.

Stand-down: `studies/git13-blocked-seat-recovery-wave45-1214.md` did not exist before this round (verified 2026-12-14, slug search across the worktree); grep for `wave45`/`wave-45` across `studies/` at entry returned 0 hits — wave-45's own probe numbers exist only as this row's brief (tier B), and everything else below is cited from named in-clone files or measured this run.

## The board's own goal (quoted, not rewritten by this file)

> "**Done means: a new user, with only Python and git, points the kit at their own repository and their own agents, and a lead agent plans, hands out, checks and lands work without a person in the loop**, using only free infrastructure." — `docs/MASTER_GOAL.md:3-5`, read 2026-12-14.

This study serves that goal through the leader's blocked-seat rule: a seat whose row is HELP-blocked must not idle (H01), and a leader must never read a seat's refill land as the blocked row's resolution.

## Question

At the wave-45 probe (tier B, 2026-12-14), 15 rows sit HELP-blocked on 14 seats (git1,2,9,10,13,14,16,19,21,24,27,34,40,42), and 12 rows have just landed git in a 32 s window (2026-12-14T23:17:13Z-23:17:45Z; seats git11,12,13,14,15,16,23,24,25,40,47,49; proofs PASS). **For a seat that is HELP-blocked, what is its wave-45 recovery outcome — did it escape (land a replacement row, unblock, or get routed) or stay blocked — and what rule should a leader run first?** Sub-questions: (a) of the 14 blocked seats, how many land a replacement row inside the wave (escape-by-land) vs stay censored at the probe? (b) does the escape cohort split cleanly by the probe's zero-open list and doubles list? (c) is the blocked-row stock itself moved by the wave, or is landing-while-blocked still the two-gauge reading?

Terms, as the tree defines them: a HELP-blocked row has an open HELP ask (`studies/git16-help-escalation-threshold-1210.md:16-24`, 2026-12-10); "open" for a seat is `todo+claimed+running` (`studies/git22-zero-open-seat-detector-1210.md:25`, 2026-12-10), so a blocked row does not count as open and the seat can read zero-open while still holding the blocked row (two-gauge split, `studies/blocked-to-todo-migration-1210.md:59-73`, 2026-12-11). An escape is defined three ways, kept separate because they are not the same event (`studies/git24-help-escape-resolution-rate-wave6-1214.md`, 2026-12-14): **land** (a LANDED event on a replacement row while the blocked row stays held), **unblock** (a READY flip on the blocked row itself), **route** (the seat is refilled with a replacement row while the blocked row still stands). "Doubles" is the brief's word and is undefined in-clone (precedent `studies/git11-claimed-to-land-cycle-time-wave16-1214.md:415`, 2026-12-14), so the second row's kind on a doubled seat is unscanned; only set arithmetic on the flag is claimed here.

One-line answer: **wave-45 escape-by-land is the strongest probe-instant reading on this slug's n=14 series — 5 of 14 blocked seats (git13, git14, git16, git24, git40; 35.7%) landed a replacement row inside the 2026-12-14T23:17:13Z-23:17:45Z window while the probe still named all five blocked (15 blocked rows / 14 seats, unchanged from wave-43), and the escape cohort is exactly the blocked seats that are zero-open and exactly the blocked seats that are not doubled (5/5 vs 0/9 on both flags) — but 0 of the 15 blocked rows resolved, the stock held with 0 exits, and unlike wave-29 no post-probe growth is measurable in this clone (0 carrier commits in-window; git clock quiet 516 s), so 35.7% is a censored probe reading, not a final rate. DECIDED: treat a HELP-blocked seat as seat-free, refill it whenever a claimable row exists (zero-open, un-doubled seats first), count an escape only when the replacement row LANDS and re-read it at the follow-up probe, print it as ROUTE and never as RESOLVED — ranked rule 1 below.**

## Prior work read (named, read 2026-12-14 before writing)

1. `studies/git13-blocked-seat-recovery-wave29-1214.md` (git13, 2026-12-14) — this seat's immediately prior full round on this slug: probe reading 3/13 = 23.1%, growing to 4/13 = 30.8% at freeze and 5/13 = 38.5% at clone-newest as replacement rows landed after the probe; in-window escapees exactly the zero-open un-flagged seats (3/3 vs 0/10); hub lag 525-545 s; ranked winner 4.60. The structural template, series table and retention baseline this file extends — and the contrast case for censoring: wave-29's legs were tier-M measurable, wave-45's are not.
2. `studies/git10-help-escape-resolution-rate-wave43-1214.md` (git10, 2026-12-14) — the preceding cohort on the identical 14-seat blocked list: probe 2026-12-14T22:47:40Z-22:48:12Z, blocked15, resolution 0/15, routed 3/14 seats {git1, git10, git21}, route split 3/3 zero-open vs 0/11, HELP-age bands F/A/S/E/W/U with stamped ages. Cited for every band stamp and the wave-43 comparison; its row-level resolution denominator is not reused as this file's seat-level denominator.
3. `studies/git19-blocked-seat-recovery-wave32-1214.md` (git19, 2026-12-14) — wave-32 cohort on this slug's family: escape-by-land seats {git2, git14, git19} of blocked15, landing window 2026-12-14T19:29:15Z-19:29:38Z with tier-M carrier commits in-clone. Cited as the last wave-32-length precedent; not pooled (its blocked set includes git41, since gone from the list).
4. `studies/git16-blocked-seat-recovery-wave33-1214.md` (git16, 2026-12-14) — owns the stock-era stamp: the 11-seat core first swept 2026-12-14T08:52:39Z, still held with 0 exits at its probe.
5. `studies/git31-verdict-cluster-timing-wave46b-1214.md` (git31, 2026-12-14) — the successor cohort (wave-46b, hub 2026-12-14T23:31:55Z-23:32:20Z) and the in-tree precedent for a hub window with a quiet git clock: per-row commits NIC, aggregate window quoted, finer claims labelled NIC. The same discipline governs wave-45 here.
6. `studies/git24-help-escape-resolution-rate-wave6-1214.md` (2026-12-14) — escape endpoints (land/unblock/route) and the censoring discipline; `studies/git40-help-escape-resolution-rate-wave12-1214.md` (2026-12-14) — route ≠ resolution (5/13 routed vs 0/13 resolved).
7. `tests/test_help_blocked_release_1210.py` (2026-12-11) — seat-free is not row-released (flow conservation on the note gauge).
8. `tests/test_help_blocked_taxonomy_1210.py` (2026-12-10) — HELP kinds 1-5 and the counted-failure rule; `superleader/ready_note.py:84-104` (read 2026-12-14) — the gate never reads a HELP block, so a blocked row cannot clear itself; `burst/supervisor.py:102-106` (read 2026-12-14) — `notes_of` drops the event `at`, which is why per-row hub instants are NIC in this clone.
9. Sibling fill11 rows on this same wave-45 event (git12 claimed-to-land, git14 HELP-escape resolution rate, git15 claim-age, git16 blocked-seat recovery wave45b, git23 verdict ordering, git24 ready-to-land, git25 seat pace, git40 blocked-seat recovery wave45c, git47/git49 verdict clusters; allocation in this row's brief, 2026-12-14) — each owns its own file and angle; this file is git13's first-cohort seat-level escape read and duplicates none of them. Their files were absent from this checkout at write time (grep `wave45` = 0 hits in `studies/`, measured 2026-12-14) and are cited by allocation only.

## Evidence availability (measured 2026-12-14, this run unless dated otherwise)

| # | Claim | Evidence |
|---|---|---|
| E1 | Board fields (`claimed_at`, per-row HELP `at`/ground/round, per-row LANDED seconds, per-row filed instants of the 12 wave-45 rows, probe instant) are hub-side, not exported to this clone | `burst/supervisor.py:102-106` drops the event `at`; `.superleader/` gitignored/absent (measured 2026-12-14) |
| E2 | Wave-45 hub facts (tier B): 12 rows landed 2026-12-14T23:17:13Z-23:17:45Z (git11,12,13,14,15,16,23,24,25,40,47,49; proofs PASS; git11 still covered); probe claimed27/todo17/blocked15; doubles git1,2,3,4,8,9,10,19,21,27,34,42; zero-open git12,13,14,15,16,23,24,25,40,47,49; scoped landed >=1881 (12 new since 23:12:50Z) | brief of row t_2612142327065fc6da (2026-12-14) |
| E3 | Blocked set (tier B): 15 HELP rows on 14 seats git1,2,9,10,13,14,16,19,21,24,27,34,40,42 at the wave-45 probe — the identical seat list to the wave-43 probe of 2026-12-14T22:47:40Z | brief of row t_2612142327065fc6da (2026-12-14); `studies/git10-help-escape-resolution-rate-wave43-1214.md:20-24` |
| E4 | Git clock (tier M): 0 commits dated inside 2026-12-14T23:17:13Z-23:17:45Z; nearest before `8c1347a` 23:14:46Z, nearest after `681d812` 23:23:22Z — a 516 s quiet span containing the whole hub window; no carrier commit for any wave-45 row is reachable in this clone at freeze HEAD `67b8b52` (2026-12-15T00:08:21Z) | `git log --all --format`, measured this run |
| E5 | My own row t_2612142327065fc6da filed 2026-12-14T23:27:06Z (561 s after the hub window end) — a post-wave-45 refill of the emptied git13 seat, not a wave-45 landing | row-id decode, measured this run (tier D) |
| E6 | HELP-age band stamps (tier B via the wave-43 sibling): F fresh round-4 HELP 08:31:07-08:32:53Z; A aged HELP 08:14-08:15Z; S stock-era swept 08:52:39Z; E entries git1, git9 with entry-censored ages | `studies/git10-help-escape-resolution-rate-wave43-1214.md:41-46` (2026-12-14) |
| E7 | Scoped-landed progression (tier B floors): >=1792 at wave-29 (2026-12-14T18:56Z), >=1815 at wave-32 (19:41:26Z), >=1863 at wave-43 (22:47:40Z), >=1881 at wave-45 probe (12 new since 23:12:50Z) | `studies/git13-blocked-seat-recovery-wave29-1214.md:51`, `studies/git19-blocked-seat-recovery-wave32-1214.md` (E2), `studies/git10-help-escape-resolution-rate-wave43-1214.md:103`, this row's brief (all 2026-12-14) |

## Method

Row sets (all dates 2026-12-14 unless stated):

- **Blocked cohort B45** (n=15 rows / 14 seats at the wave-45 probe, tier B): git1,2,9,10,13,14,16,19,21,24,27,34,40,42 (E3). These are the seats whose recovery is measured; every seat rate is stated on the 14 seats with the row-gauge figure (0/15 resolved) beside it.
- **Landing set L45** (n=12 rows, 12 seats, tier B): git11,12,13,14,15,16,23,24,25,40,47,49 landed 2026-12-14T23:17:13Z-23:17:45Z, proofs PASS (E2). Per-row hub seconds, filed instants and carrier commits are NIC (E1/E4).
- **Escaped-by-land cohort E45** (n=5 seats): B45 ∩ L45 = {git13, git14, git16, git24, git40} — each landed a replacement row inside the hub window while its blocked row stayed held at the probe (two-gauge reading; mechanism per `tests/test_help_blocked_release_1210.py`, 2026-12-11).
- **Stayed-blocked cohort SB45** (n=9 seats): git1,2,9,10,19,21,27,34,42 — in B45, no landing in L45 (censored at the probe), not refuted.
- **Free-seat landings F45** (n=7 seats): git11,12,15,23,25,47,49 — wave-45 landings by seats holding no blocked row. Baseline for the wave's non-recovery throughput.
- **Prior cohorts** (mechanism/series data, never pooled into B45's denominator): wave-29 (probe 3/13 named, freeze 4/13, clone-newest 5/13), wave-32 (escape seats {git2,14,19}), wave-38 (routed 3/14 {git1,2,10}), wave-43 (routed 3/14 {git1,10,21}, identical blocked list).

Time fields:

- `land_at` (wave level only) — hub window 2026-12-14T23:17:13Z-23:17:45Z (E2), tier B; per-row hub seconds unscanned (E1/E4), so no per-row ordering, gap or filed->land leg is claimed.
- `probe_at` — unstamped in the brief (NIC); the brief's counts are the tier-B reading around it. The only dated bracket used is window-end -> my filing = 561 s (E5), labelled as a filing lag, never as the probe instant.
- `push_at` (git clock) — absent for wave-45 rows (E4: 516 s quiet span, 0 commits in-window); used only as the NIC proof, exactly as the wave-46b sibling does for its window (`studies/git31-verdict-cluster-timing-wave46b-1214.md`, 2026-12-14).
- `filed_at` — decodable only for my own row (E5), tier D.
- Derived legs (recomputed this run with stdlib `datetime`; each stated with its clocks): hub window width 32 s; scoped-delta start 23:12:50Z -> window start 263 s; wave-43 probe start 22:47:40Z -> wave-45 window start 1773 s; stock sweep 08:52:39Z -> wave-45 window start 51874 s; window end -> my filing 561 s. HELP-age bands at the wave-45 window start are the wave-43 sibling's stamped ages (E6) shifted by 1773 s (tier D interval), reported as lower-bound ranges, with the median over the 11 stamped rows (band midpoints) stated in Table 2.

Bands (by the brief's per-seat flags, same shape as the wave-29/wave-43 siblings so the cohorts are comparable):

- Band Z (zero-open at probe): B45 ∩ zero-open = {git13,git14,git16,git24,git40}, n=5 — exactly E45.
- Band D (doubled at probe): B45 ∩ doubles = {git1,2,9,10,19,21,27,34,42}, n=9; B45 \ doubles = {git13,14,16,24,40}, n=5 — also exactly E45. At wave-45 the three predicates (landed in-window, zero-open, un-doubled) coincide on the blocked seats; at wave-43 they did not (git10 routed while doubled).
- Band A/F/S/E (HELP-age cohorts, E6): F n=6, A n=3, S-only n=2 (git21, git40), E n=2 (git1, git9), W n=1 (git34, age NIC), U n=1 (15th row, seat + stamp NIC) — decomposition carried from the wave-43 sibling, ages shifted +1773 s.

Censoring: a seat with no landing observed in L45 is censored at the probe (its escape-by-land time is > probe, or never), never counted as zero-duration and never as a point, per `studies/git24-help-escape-resolution-rate-wave6-1214.md` (2026-12-14). Post-probe legs (wave-29's 23.1% -> 38.5% growth) are unscanned here (E4), so every wave-45 rate is a probe-instant lower bound on the eventual escape count.

## Results

### Table 1 — outcome by seat at the wave-45 probe (n=14 blocked seats / 15 rows; tier B flags, tier D ages)

| Seat | HELP-age band | Zero-open? | Doubled? | In L45? | Outcome at probe |
|---|---|---|---|---|---|
| git13 | F | yes | no | yes | **escape-by-land** (replacement row landed in window); blocked row still held |
| git14 | F | yes | no | yes | **escape-by-land**; blocked row still held |
| git16 | F | yes | no | yes | **escape-by-land**; blocked row still held |
| git24 | A | yes | no | yes | **escape-by-land**; blocked row still held |
| git40 | S-only | yes | no | yes | **escape-by-land**; blocked row still held |
| git1 | E | no | yes | no | still blocked (censored) |
| git2 | A | no | yes | no | still blocked (censored) |
| git9 | E | no | yes | no | still blocked (censored) |
| git10 | A | no | yes | no | still blocked (censored) |
| git19 | F | no | yes | no | still blocked (censored) |
| git21 | S-only | no | yes | no | still blocked (censored) |
| git27 | F | no | yes | no | still blocked (censored) |
| git34 | W | no | yes | no | still blocked (censored; age NIC) |
| git42 | F | no | yes | no | still blocked (censored) |

Outcome counts at the probe: E-land 5/14 seats = 35.7% (row gauge: 0/15 blocked rows resolved = 0%); censored 9/14 = 64.3%. E-unblock (own-row READY flip) 0 observed; route-without-land 0 observed in-window. Self-reading labelled: git13 is in E45 and this study is that seat's post-wave refill (filed 23:27:06Z, E5) — the seat's inclusion rests on the brief's tier-B lists (E2/E3), not on this file.

### Table 2 — escape-by-land rate by probe flag and HELP-age band (ages at wave-45 window start 23:17:13Z, tier D shift of E6 stamps)

| Band | n (seats) | Escaped by land | Rate | HELP-age lower bound at window start |
|---|---:|---:|---:|---|
| Zero-open blocked (Band Z) | 5 | 5 | 5/5 = 100.0% | — (mixed F/A/S-only) |
| Not zero-open blocked | 9 | 0 | 0/9 = 0% (censored) | — |
| Un-doubled blocked | 5 | 5 | 5/5 = 100.0% | — |
| Doubled blocked | 9 | 0 | 0/9 = 0% (censored) | — |
| F fresh round-4 (HELP 08:31-08:33Z) | 6 rows | 3 (git13,14,16) | 3/6 = 50.0% | 53060-53166 s (14.74-14.77 h) |
| A aged (HELP 08:14-08:15Z) | 3 rows | 1 (git24) | 1/3 = 33.3% | 54133-54193 s (15.04-15.05 h) |
| S-only stock-era (swept 08:52:39Z) | 2 rows | 1 (git40) | 1/2 = 50.0% | 51874-51906 s (14.41-14.42 h) |
| E wave-entry | 2 rows | 0 | 0.0% (censored) | git1 >= 36133 s; git9 >= 22752 s |
| W + U (git34 + 15th row) | 2 rows | 0 | 0.0% (ages NIC) | NIC |
| **Total B45** | **14 seats / 15 rows** | **5 seats** | **5/14 = 35.7% seats; 0/15 = 0% rows resolved** | **median stamped age (n=11 rows, band midpoints) 53113 s (14.75 h)** |

Band sizes n<=6 are printed for completeness; the only stable readings are the flag splits (5/5 vs 0/9, twice over) and the totals. Median stamped HELP age is a lower bound over stated band ranges, not a measured per-row duration.

### Table 3 — escape-by-land across the series (probe-instant readings; denominators as published per wave, never pooled)

| Wave (2026-12-14) | Blocked seats | Escape-by-land (probe) | Rate | Source |
|---|---:|---|---:|---|
| waves 12,16,18,23,24 (five readings, n=13) | 13 | 1 each | 1/13 = 7.7% | `studies/git13-blocked-seat-recovery-wave29-1214.md:126-141` |
| wave-15, wave-22 (n=13) | 13 | 2 each | 2/13 = 15.4% | same table |
| wave-29 probe (n=13 named) | 13 named | 3 (git13,42,1) | 3/13 = 23.1% | same table |
| wave-29 freeze / clone-newest (post-probe legs, tier M) | 13 named | 4 / 5 | 30.8% / 38.5% | same table |
| wave-30, wave-33 (n=13) | 13 | 0 | 0% | same table |
| wave-38 probe (n=14) | 14 | 3 routed (git1,2,10) | 3/14 = 21.4% | `studies/git10-help-escape-resolution-rate-wave43-1214.md:35` |
| wave-43 probe (n=14) | 14 | 3 routed (git1,10,21) | 3/14 = 21.4% | `studies/git10-help-escape-resolution-rate-wave43-1214.md:24,62` |
| **wave-45 probe (n=14, this study)** | **14** | **5 (git13,14,16,24,40)** | **5/14 = 35.7%** | this file (tier B sets, E2/E3) |

Series median over the nine prior n=13 probe readings (waves 12,15,16,18,22,23,24,30,33): 7.7% (recomputed this run). Wave-45's 35.7% is 4.6x that median and the highest probe-instant reading on the series; it exceeds wave-29's probe reading (23.1%) by 12.6 points but sits below wave-29's post-probe-grown 38.5% — and wave-45 has no measurable post-probe legs in this clone (E4), so whether its reading would also grow toward ~38% is unscanned, not asserted either way.

### Table 4 — wave-45 composition, two-gauge gaps and the wave-43 -> wave-45 retention delta

| Measure | n | Value |
|---|---:|---|
| Escape-by-land lands in the wave | 5 of 12 | 41.7% of wave output was blocked-seat replacement lands (git13,14,16,24,40); free-seat lands 7/12 = 58.3% (git11,12,15,23,25,47,49) |
| Landed seats that are zero-open | 11 of 12 | L45 \ zero-open = {git11} ("still covered", E2); zero-open \ L45 = {} — the zero-open list is exactly the landed list minus git11 |
| Row-gauge resolutions | 0 of 15 | 0/15 = 0% at the probe in every HELP-age band; blocked15 still listed after the window (E3) |
| Blocked stock, wave-43 -> wave-45 | 15 rows / 14 seats -> 15 / 14 | identical seat lists; 0 entries, 0 exits over the 1773 s probe-start interval; core stock age at wave-45 window start 51874 s (14.41 h) from the 08:52:39Z sweep |
| Blocked share at probe | 15 of 59 | 15/(claimed27+todo17+blocked15) = 25.4% (wave-43: 15/50 = 30.0%; wave-38: 15/61 = 24.6%) |
| Escape-cohort rotation wave-43 -> wave-45 | disjoint | wave-43 routed {git1,10,21}; wave-45 escaped {git13,14,16,24,40}; intersection empty; cumulative distinct escape seats across the two waves 8/14 = 57.1% |
| Scoped landed | >=1881 | +18 over the wave-43 floor >=1863 (2026-12-14T22:47:40Z); the brief's own delta is 12 new since 23:12:50Z, window start 263 s later |

### Deciding numbers (all recomputed this run)

- **Seat escape 5/14 = 35.7%; row resolution 0/15 = 0%.** The same probe that empties five blocked seats by landing replacement rows still lists all 15 blocked rows. Counting the seat route as row resolution would overstate the rate by 35.7 points (5/14) against 0/15 rows landed — the wave-43 error (21.4 points) at larger scale, and the exact two-gauge split the tree already owns (`tests/test_help_blocked_release_1210.py`, 2026-12-11).
- **Both probe flags coincide perfectly with escape on B45 — 5/5 vs 0/9, twice.** B45 ∩ zero-open = B45 \ doubles = B45 ∩ L45 = {git13,14,16,24,40}. This is stronger than wave-43, where the flags diverged (git10 routed while doubled; route split 3/3 zero-open vs 0/11 but doubles split imperfect), and stronger than wave-29's in-window reading (3/3 un-flagged, 0/10 flagged). Association only, never promoted to cause: the mechanism is hub-side (E1), the flags are probe-instant tier-B readings (E2), and the 15th row's seat is NIC, so one blocked seat's flag values are carried by seat, not by row.
- **The stock did not move.** Identical 15-row/14-seat lists at wave-43 (2026-12-14T22:47:40Z) and wave-45 (window start +1773 s), 0 exits all day, core held 51874 s (14.41 h) from the 08:52:39Z sweep to the wave-45 window, median stamped HELP age 53113 s. Five seats escaped; zero rows left. Escape-by-land moves work, never the block (the wave-23 sibling's finding, re-confirmed at n=14).
- **The escape cohort rotates; it does not repeat.** Wave-43's routed seats {git1,10,21} and wave-45's {git13,14,16,24,40} are disjoint: across two waves 1773 s apart, 8/14 = 57.1% of blocked seats have landed a replacement row while 0/15 rows resolved. A leader who only refills yesterday's escape seats misses this wave's cohort entirely — the refill predicate is the probe's flags, not last wave's outcome.
- **Wave-45 output is two-fifths recovery work, and the zero-open list is the landed list minus one.** 5/12 = 41.7% of the wave's lands are HELP-escape lands; 11 of the 12 landed seats are exactly the zero-open list, the exception being git11 ("still covered by prior studies", E2) — the one landed seat whose post-land gauge does not read zero-open. Reading wave throughput as fresh-seat work overstates it by 1.7x here (12/7).
- **No post-probe growth is measurable this wave — and that absence is itself the wave-29 lesson.** Wave-29's reading grew 23.1% -> 38.5% over ~2 h on tier-M legs (git10 21:13:49Z, git9 21:58:41Z). Wave-45's carrier commits are absent at freeze `67b8b52` (2026-12-15T00:08:21Z; 0 commits in the 32 s hub window, 516 s git-quiet span, E4), so a second and third instant cannot be read in-clone. 35.7% is therefore labelled a censored probe-instant lower bound; claiming it as the wave's final escape rate would repeat, in reverse, the single-instant error wave-29 corrected.

## Findings

F1. **Strongest probe-instant escape reading on the series, still censored.** 5/14 blocked seats escaped by land in-wave (35.7%; series n=13 median 7.7%, ratio 4.6x; wave-43 and wave-38 both 21.4%), with 0/15 rows resolved. The reading is a lower bound: post-probe legs are NIC in this clone (E4), unlike wave-29 where they added two seats over ~2 h.

F2. **Escape-by-land is the only endpoint observed in wave-45.** No own-row READY flip (unblock) and no route-without-land is evidenced for any B45 seat at the probe. Pooling route with land repeats the endpoint error the wave-12/wave-15 siblings pin (38% routed vs 0% resolved; 15.4% vs 0%).

F3. **Landing while blocked is the two-gauge reading, now at series-high scale.** The probe names all five escapees blocked after their replacement rows landed in-window; the note gauge holds 0/15 exits; stock identical wave-43 -> wave-45. Seat-free ≠ row-released (`tests/test_help_blocked_release_1210.py`, 2026-12-11); flow conservation — the stock changes only on release events on the blocked rows themselves, which this clone cannot read (E1).

F4. **Both probe flags perfectly predict the in-window escape cohort this wave — 5/5 zero-open, 5/5 un-doubled, 0/9 on each complement.** Same axis as waves 15/22/29/38/43, cleanest yet; observed association, mechanism unscanned (E1), and the flags coincide with each other on B45, so neither flag alone can be credited.

F5. **The escape cohort rotates between consecutive waves.** Wave-43 {git1,10,21} and wave-45 {git13,14,16,24,40} are disjoint (cumulative 8/14 = 57.1% of seats routed across the pair, 0 rows resolved). The refill rule must key on the current probe's flags, not on which seats escaped last wave.

F6. **Wave-45 throughput is 41.7% recovery work, and zero-open is the landed list minus git11.** 11 of 12 landed seats read zero-open at the probe; the sole exception, git11, is brief-labelled "still covered". A seat's post-land zero-open reading is not guaranteed by landing alone.

F7. **The wave-45 measurement ceiling is the hub window itself.** With 0 carrier commits in-clone (516 s quiet span, freeze 2026-12-15T00:08:21Z), per-row ordering, filed->land legs and post-probe growth are all NIC — the wave-46b discipline applies. Any follow-up read of this cohort needs hub stamps or the pushed carrier commits, re-read at a named later instant.

## Ranked recipe: HELP-blocked seat recovery on a landing wave (scored; winner named)

Weights (same as the wave-6/12/15/16/22/24/29 siblings on this slug): seat utilisation 0.35, gauge correctness 0.25, measurability 0.20, cost/safety 0.20. Scores 1-5.

| Rank | Rule | Util. | Gauge | Meas. | Cost | Weighted |
|---|---|---|---|---|---|---|
| 1 (WINNER) | **Treat HELP-blocked as seat-free: refill it whenever a claimable row exists, zero-open un-doubled blocked seats first (the current probe's flags, not last wave's escapees); count an escape only when the replacement row LANDS, re-read at the follow-up probe rather than the land instant; print it as ROUTE, never as RESOLVED; keep the blocked row held on its own notes (two gauges side by side).** Deciding numbers: wave-45 escapes 5/14 = 35.7% (series median 7.7%), cohort exactly the zero-open un-doubled blocked seats (5/5 vs 0/9 on both flags); 0/15 rows resolved and the stock identical wave-43 -> wave-45 (0 exits, core 51874 s); escape cohort rotated disjoint from wave-43's {git1,10,21}; 5/12 = 41.7% of wave output was escape lands; post-probe growth NIC here (wave-29 grew 23.1% -> 38.5% on tier-M legs), so the follow-up re-read is mandatory, not optional. | 5 | 5 | 4 | 4 | **4.60** |
| 2 | **Measure-only: per blocked seat print HELP origin band, probe at, replacement-row filed/land at, zero-open and double flags, and blocked status at each instant (probe, follow-up); file nothing extra.** Correct clocks and endpoint labels, but by itself it leaves the seat idle. Adopted as rule 1's instrumentation, never instead of it. | 3 | 5 | 5 | 3 | **3.90** |
| 3 (REJECTED) | **Count the seat's route land as the blocked row's resolution.** Deciding numbers against: would report 5/14 = 35.7% resolved against 0/15 rows landed — a 35.7-point overstatement; the probe still lists all 15 blocked rows after the window; wave-12's 5/13 routed vs 0/13 resolved is the same error priced on a sibling. | 5 | 1 | 4 | 2 | **3.20** |
| 4 (REJECTED) | **Wait for the HELP answer before giving the seat other work.** Deciding numbers against: contradicts H01 (`burst/KIT_PREAMBLE.txt:19`); all five wave-45 escapes landed replacement rows while blocked, none waited for an answer event; the 9 censored seats stayed censored at the probe. | 1 | 3 | 2 | 5 | **2.50** |
| 5 (REJECTED) | **Auto-release or reassign the blocked row when its seat lands a replacement.** Deciding numbers against: seat-free ≠ row-released (2026-12-11); flow conservation — the stock was identical (15 rows/14 seats) across waves 43 and 45 while 12+15 rows landed; the gate never reads a HELP block (`superleader/ready_note.py:84-104`), so a land cannot clear it. | 4 | 1 | 2 | 2 | **2.45** |

Arithmetic (weights 0.35/0.25/0.20/0.20): rule 1 = 1.75+1.25+0.80+0.80 = 4.60. Rule 2 = 1.05+1.25+1.00+0.60 = 3.90. Rule 3 = 1.75+0.25+0.80+0.40 = 3.20. Rule 4 = 0.35+0.75+0.40+1.00 = 2.50. Rule 5 = 1.40+0.25+0.40+0.40 = 2.45.

Winner: rule 1 — the only option that both uses the seat (utilisation 5: the five zero-open un-doubled blocked seats are exactly the ones that escaped, and the refill predicate must be re-read each probe because the cohort rotates) and keeps the gauges separate (gauge 5: the land prints as ROUTE, the blocked row stays held until its own release event). Rule 2's clocks are adopted as rule 1's instrumentation: without the follow-up re-read, wave-45's 35.7% would be misread as final — wave-29 proved the same cohort shape grows for ~2 h once replacement rows land.

Measurable check for the winner (follow-up probe): for every HELP-blocked seat print HELP `at` (or band label), probe `at`, replacement-row filed `at` and land `at` (or worktree-created proxy, labelled), zero-open flag, double flag, and the blocked row's status at each instant; re-read the escape count at the follow-up probe, not at the land. Rule 1 predicts: (a) the escape count is non-decreasing between the wave-45 probe and the follow-up (wave-29 shape: +2 seats by ~2 h); (b) the next wave's escape cohort is again drawn from that probe's zero-open un-doubled blocked seats, not necessarily from {git13,14,16,24,40}; (c) the blocked-row stock changes only on release events on the blocked rows themselves. Falsifiers: (a) a blocked seat leaves the list with no release event on its own row — a phantom resolution (kit S01), not a rule win; (b) a blocked row lands with no DECIDED or repair note between HELP and LANDED — the mechanism claim is wrong; (c) at the follow-up probe the escape reading is flat while replacement rows for B45 seats are still in flight — the multi-instant re-read failed.

## Limits / unscanned scope (stated honestly)

- Board fields (`claimed_at`, per-row HELP `at`/ground/round, per-row LANDED seconds, per-row filed instants of the 12 wave-45 rows, the probe instant, and every blocked-row status after the probe) are hub-side and unscanned (E1): "landed" rests on the brief's 32 s hub window (tier B) plus set arithmetic, not on a board stamp or carrier commit read in this clone.
- The wave-45 carrier commits are absent at freeze HEAD `67b8b52` (2026-12-15T00:08:21Z): 0 commits inside 2026-12-14T23:17:13Z-23:17:45Z, nearest 23:14:46Z / 23:23:22Z (516 s span, E4). No per-row ordering, no filed->land leg, and no post-probe growth (the wave-29 second/third instants) is measurable here; 35.7% is a censored probe-instant lower bound on the cohort's eventual escape-by-land count, in either direction of revision once hub stamps or pushed commits are read.
- The probe instant is unstamped in the brief: the 561 s window-end -> my-filing interval (E5) is a filing lag, not the probe time, and no hub->probe lag (wave-29: 525-545 s) is claimed for wave-45.
- 15 rows on 14 seats forces exactly one doubly-blocked seat by arithmetic, but no in-clone source names it (same bound as wave-43); if the brief's doubles list is exhaustive for two-row seats, the candidates are bounded to the 9 blocked ∩ doubled seats. Band rates are therefore stated per seat for flags and per row only within the wave-43 sibling's band decomposition (E6), whose W/U rows carry no age.
- "Doubles" semantics are unscanned (brief-tier word, undefined in-clone, 2026-12-14 precedent in Prior work #8): whether a doubled seat's second row is todo, claimed, landed or blocked is not read here; only set bounds on the flag are claimed. The perfect flag coincidence (F4) is an association on n=14 at one probe, with the two flags coinciding on this cohort — neither flag is credited causally, and the mechanism (refill loop eligibility) is hub-side (E1).
- git11 landed in-wave but does not read zero-open at the probe ("still covered by prior studies", E2); the reason is unscanned and no claim is made from it beyond the set difference L45 \ zero-open = {git11}.
- Cross-wave comparison (waves 6,12,15,16,18,22,23,24,29,30,32,33,38,43) is cited from sibling studies with their own denominators and probe shapes, not re-measured here; rates are never pooled across waves, and wave-32's blocked set (includes git41) and wave-29's named-13 denominator differ from B45's 14 seats.
- The 9 censored seats may escape by unblock, route or land after the probe; neither endpoint is evidenced here. Their status is "not escaped by land in-window", not "not escaped".
- Sibling fill11 studies on this same wave-45 event (git14, git16, git40 and others, allocation in this row's brief) were absent from this checkout at write time; nothing of theirs is duplicated or anticipated, and if their landed files read the same tier-B sets differently, the discrepancy belongs to the follow-up probe, not to silent edit of either file.
- Only the seats named in the brief are in scope; other seats' blocked->escape legs and non-study (engine/bot) rows are unscanned; the "Engine refills sometimes" refill cadence is engine-side.
- This study is "study only" per the brief: it changes no other file, edits no blocked row, and owns no engine/bot behaviour. Its own seat's recovery (git13 in E45, this row as its refill) is reported as a labelled tier-B/D reading (E5, Table 1 note), never scored as proof of the rule.

## Sources (dated; reference date 2026-12-14)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | Brief of row t_2612142327065fc6da (fill11 cycle461, allocation git13 blocked-seat-recovery-wave45): 12 rows landed git 2026-12-14T23:17:13Z-23:17:45Z (git11,12,13,14,15,16,23,24,25,40,47,49; proofs PASS; git11 still covered); probe claimed27/todo17/blocked15; doubles git1,2,3,4,8,9,10,19,21,27,34,42; zero-open git12,13,14,15,16,23,24,25,40,47,49; blocked15/14 HELP originals git1,2,9,10,13,14,16,19,21,24,27,34,40,42; scoped landed >=1881 (12 new since 2026-12-14T23:12:50Z) | 2026-12-14 | tool (row brief) | Hub window, probe readings, blocked set, both flags, scoped base |
| S2 | `studies/git13-blocked-seat-recovery-wave29-1214.md` (git13, 2026-12-14): probe 3/13 = 23.1%, freeze 4/13, clone-newest 5/13; series table waves 12-33; hub lag 525-545 s; ranked winner 4.60 | 2026-12-14 | tool | Predecessor cohort, series, multi-instant shape |
| S3 | `studies/git10-help-escape-resolution-rate-wave43-1214.md` (git10, 2026-12-14): probe 2026-12-14T22:47:40Z-22:48:12Z, identical blocked15/14 list; 0/15 resolved, 3/14 routed {git1,10,21}; HELP-age bands F/A/S/E/W/U with stamped ages; scoped >=1863 | 2026-12-14 | tool | Preceding cohort, band stamps, retention delta, rotation |
| S4 | `studies/git19-blocked-seat-recovery-wave32-1214.md` (git19, 2026-12-14): wave-32 window 2026-12-14T19:29:15Z-19:29:38Z, escape seats {git2,14,19}, tier-M carrier commits in-clone | 2026-12-14 | tool | Wave-32 precedent (measurable-legs contrast) |
| S5 | `studies/git16-blocked-seat-recovery-wave33-1214.md` (git16, 2026-12-14): 11-seat stock first swept 2026-12-14T08:52:39Z, 0 exits; core retention ledger | 2026-12-14 | tool | Stock-era stamp, retention baseline |
| S6 | `studies/git31-verdict-cluster-timing-wave46b-1214.md` (git31, 2026-12-14): wave-46b hub window 2026-12-14T23:31:55Z-23:32:20Z with 0 in-window commits; nearest-commit bracket method; NIC labelling discipline | 2026-12-14 | tool | Successor cohort; quiet-git-clock method |
| S7 | `studies/git24-help-escape-resolution-rate-wave6-1214.md` (2026-12-14) and `studies/git40-help-escape-resolution-rate-wave12-1214.md` (2026-12-14): escape endpoints land/unblock/route; route ≠ resolution (5/13 routed vs 0/13 resolved at wave-12) | 2026-12-14 | tool | Endpoint definitions, censoring, two-gauge error |
| S8 | `tests/test_help_blocked_release_1210.py` (2026-12-11) and `studies/blocked-to-todo-migration-1210.md:59-73` (2026-12-11): seat-free ≠ row-released; status gauge vs decisive-note gauge | 2026-12-11 | tool | Two-gauge split, flow conservation |
| S9 | `tests/test_help_blocked_taxonomy_1210.py` (2026-12-10): HELP kinds 1-5 and the counted-failure rule; `superleader/ready_note.py:84-104` (read 2026-12-14): the gate never reads a HELP block; `burst/supervisor.py:102-106` (read 2026-12-14): `notes_of` drops the event `at` | 2026-12-10 | tool | Taxonomy, NIC proof, gate mechanics |
| S10 | `git log --all --format` measured this run: 0 commits in 2026-12-14T23:17:13Z-23:17:45Z; nearest `8c1347a` 23:14:46Z before, `681d812` 23:23:22Z after (516 s span); freeze HEAD `67b8b52` 2026-12-15T00:08:21Z | 2026-12-14 | tool (git measurement) | Tier-M quiet span, NIC proof, freeze clock |
| S11 | Row-id decode of t_2612142327065fc6da computed this run: filed 2026-12-14T23:27:06Z (561 s after window end); method `tests/test_fill23_claim_to_land_1210.py:145-151` (2026-12-10) | 2026-12-14 | tool (row-id decode) | My filing stamp, refill labelling |
| S12 | `burst/KIT_PREAMBLE.txt:19` (H01, read 2026-12-14) and `docs/MASTER_GOAL.md:3-5` (goal quote, read 2026-12-14); `tools/study_freshness_check.py` dating rules (60-day tool / 2-year method windows, read 2026-12-14) | 2026-12-14 | tool | The rule this study times; the board's own goal; freshness classes |

Dated tally: S1-S12 = 12 dated sources, 2026-12-10 to 2026-12-14, all inside the 60-day tool threshold at reference date 2026-12-14.

Foundational methods (not counted in the dated tally; proven math, any age): flow conservation (a stock changes only by entries minus exits); set arithmetic (blocked ∩ landing/zero-open/doubles sets); median of a stated n; elapsed-time arithmetic against stated bounds; 5/14 = 35.7%, 5/12 = 41.7%, 15/59 = 25.4%, 3/13 = 23.1%, 0/15 = 0%, hub window 32 s, quiet span 516 s, intervals 263 / 561 / 1773 / 51874 s, stamped-age median 53113 s.

## CHECK (this run, 2026-12-14)

`test -f studies/git13-blocked-seat-recovery-wave45-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git13-blocked-seat-recovery-wave45-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git13-blocked-seat-recovery-wave45-1214.md --today 2026-12-14` (expect exit 0, no STALE line).

Scope: `git status --porcelain` shows only this study file added by this row. The pre-existing harness `opencode.json` modification (present on entry, 2026-12-14, measured before my first edit) is not row work, is reported here, is never staged, and is left for the supervisor — same precedent as the wave-29 and wave-43 siblings.

## FILES

studies/git13-blocked-seat-recovery-wave45-1214.md (new, this file only)

Base HEAD at write time: `67b8b52` (committer 2026-12-15T00:08:21Z). Branch: this row's burst branch.
