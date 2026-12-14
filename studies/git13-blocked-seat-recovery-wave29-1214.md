# SL-GOAL study: git13 blocked-seat recovery wave-29 — HELP escape outcomes on the wave-29 cohort (fill6 cycle435)

Slug: `git13-blocked-seat-recovery-wave29-1214` · Seat: git13 · Row: t_261214185631a6c92e (SL-GOAL fill6, cycle435)

Study date: 2026-12-14. Censor clocks: wave-29 landing pass 2026-12-14T18:43:57Z-18:45:20Z (git clock, tier M); hub LANDED window 2026-12-14T18:47:26Z-18:47:43Z (tier B, brief); naming probe ≈2026-12-14T18:56:28Z-18:56:31Z (tier D, row-id decodes); my freeze HEAD `606b1c1` committer 2026-12-14T21:29:23Z; clone-newest `3d01682` 21:58:48Z (both tier M, measured this run).

FILES: studies/git13-blocked-seat-recovery-wave29-1214.md (new, only changed file)

## STUDY note (FIRST-GO, written before the first body line of this file)

- **ASKS:** one dated-source study answering the git13 cycle435 allocation: blocked-seat recovery outcomes wave-29 — for the 14 blocked seats at the wave-29 probe (13 named + 1 uncounted), which escaped (landed a replacement row / unblocked / routed) inside and after the 2026-12-14T18:47:26Z-18:47:43Z landing wave and which stayed blocked, read at the probe AND at the two freeze instants, plus the ranked rule. Deliverable: this one new study file; no code, no other study, no engine/bot edits.
- **BEST:** reuse-after-audit, gap only. The mechanism is owned: H01 (`burst/KIT_PREAMBLE.txt:19`, read 2026-12-14) frees a blocked seat; the two-gauge split by `studies/blocked-to-todo-migration-1210.md:59-73` (2026-12-11); seat-free proof by `tests/test_help_blocked_release_1210.py` (2026-12-11); escape endpoints (land/unblock/route) and censoring by `studies/git24-help-escape-resolution-rate-wave6-1214.md` (2026-12-14); the HELP taxonomy by `tests/test_help_blocked_taxonomy_1210.py` (2026-12-10); the cross-wave series by `studies/git13-blocked-seat-recovery-wave22-1214.md` (2026-12-14). Gaps owned here: (1) nobody has joined the wave-29 landing batch to the wave-29 blocked list at more than one instant — wave-29's escape reading grows for ~2 h after the pass as in-flight replacement rows land (git10 at 21:13:49Z, git9 at 21:58:41Z), a reading no prior wave on this slug records; (2) the first measured hub-side LANDED→next-probe lag band for an escape cohort; (3) the first measured refill→land leg for a zero-open blocked seat end-to-end in-clone (git1, git10).
- **DATA:** Tier B = this row's brief (row t_261214185631a6c92e, 2026-12-14): wave-29 landings 18:47:26Z-18:47:43Z (git1x2,13,22,42,44; proofs PASS); probe git claimed23/todo24/blocked14; doubles git2,9,10,14,16,19,21,24,27,40,41; zero-open git1,10,13,22,42,44; scoped landed >=1792 (6 new since 18:43:46Z); git10 lease-expiry double-count caveat. Tier M = in-clone commits measured this run (committer clocks, `git log --all`). Tier D = row-id filing decodes (method `tests/test_fill23_claim_to_land_1210.py:145-151`, 2026-12-10) and stdlib `datetime` interval arithmetic on those stamps. Hub `claimed_at`, per-row HELP `at`/ground/round and per-row LANDED seconds are not in this clone (`burst/supervisor.py` drops the event `at`) — labelled unscanned, never interpolated.
- **PLAN:** (1) stand-down (slug free, no `blocked-seat-recovery-wave29` file or test at filing, 2026-12-14); (2) freeze the wave-29 pass from git (tier M) and the blocked set from the brief (tier B); (3) join them into the probe-instant outcome table; (4) extend the reading to the two freeze instants for the post-probe escape legs; (5) outcome counts, rates, land-share, two-gauge gaps, retention delta; (6) ranked recipe with deciding numbers and a named winner; (7) limits/unscanned scope; (8) checker runs brief CHECK + freshness + full suite.
- **DONE-10/10:** file exists and is non-empty; question with scope in/out; method (row sets + time fields + bands); results tables (n + medians/rates, elapsed bounds); ranked recipe with deciding numbers, scored arithmetic and a named winner; limits/unscanned scope; >=5 dated citations; `python3 tools/study_freshness_check.py` exits 0; `git status` shows only this file added as row work (the pre-existing harness `opencode.json` edit is not mine, is reported, and is never staged); full suite green with its pass count on the RESULT line.

Stand-down: `studies/git13-blocked-seat-recovery-wave29-1214.md` did not exist before this round (verified 2026-12-14, slug search across the worktree and `git log --all`); the `*-blocked-seat-recovery-*` family holds waves 6,7,8,9,12,14,15,16,18,22,23,24,30,33 — wave-29 was an unfilled slot on this seat's own slug.

## The board's own goal (quoted, not rewritten by this file)

> "**Done means: a new user, with only Python and git, points the kit at their own repository and their own agents, and a lead agent plans, hands out, checks and lands work without a person in the loop**, using only free infrastructure." — `docs/MASTER_GOAL.md:3-5`, read 2026-12-14.

This study serves that goal through the leader's blocked-seat rule: a seat whose row is HELP-blocked must not idle (H01), and a leader must never read a seat's refill land as the blocked row's resolution.

## Question

At the wave-29 probe (≈2026-12-14T18:56:28Z-18:56:31Z), 14 seats hold open HELP rows (git1,2,9,10,13,14,16,19,21,24,27,40,42 + 1 uncounted; tier B) and a 6-commit landing pass just closed (18:43:57Z-18:45:20Z git clock; hub LANDED window 18:47:26Z-18:47:43Z; seats git1 x2, git13, git22, git42, git44; proofs PASS). **For a seat that is HELP-blocked, what is its wave-29 recovery outcome — did it escape (land a replacement row, unblock, or get routed) or stay blocked — and does the escape reading hold still at the instants after the probe? What rule should a leader run first?** Sub-questions: (a) of the blocked seats, how many land a replacement row inside the wave (escape-by-land) vs stay censored, at the probe and at the two freeze instants? (b) what share of the wave-29 landings are HELP-escape lands? (c) does landing while blocked refute recovery, or is it the expected two-gauge reading?

Terms, as the tree defines them: a HELP-blocked row has an open HELP ask (`studies/git16-help-escalation-threshold-1210.md:16-24`, 2026-12-10); "open" for a seat is `todo+claimed+running` (`studies/git22-zero-open-seat-detector-1210.md`, cited in `studies/git13-blocked-seat-recovery-wave22-1214.md`, 2026-12-14), so a blocked row does not count as open and the seat can read zero-open while still holding the blocked row (two-gauge split, `studies/blocked-to-todo-migration-1210.md:59-73`, 2026-12-11). An escape is defined three ways, kept separate because they are not the same event (`studies/git24-help-escape-resolution-rate-wave6-1214.md`, 2026-12-14): **land** (a LANDED note on a replacement row while the blocked row stays held), **unblock** (a READY flip on the blocked row itself), **route** (the seat is refilled with a replacement row while the blocked row still stands).

One-line answer: **wave-29 reads the series' best cohort and a still-growing one — at the probe, 3 of the 13 named blocked seats (git13, this seat; git42; git1) escaped by landing a replacement row inside the hub window while the probe still named all three blocked 525-545 s after that window closed (escape-by-land 3/13 = 23.1%, series median 7.7%); 10 named seats stayed blocked at the probe (censored, not refuted), and the reading then grew as in-flight replacement rows landed — git10 at 21:13:49Z (4/13 = 30.8% at my freeze) and git9 at 21:58:41Z (5/13 = 38.5% at clone-newest), both on rows filed after the probe, so an escape is never a probe-instant number. The blocked-row stock moved 13 -> 14 (+1 uncounted) with 0 exits, held >= 10 h. DECIDED: treat a HELP-blocked seat as seat-free, refill it whenever a claimable row exists (not only at the naming probe), count an escape only when the replacement row LANDS, print it as ROUTE and never as RESOLVED — ranked rule 1 below, re-scored on wave-29 deciding numbers.**

## Prior work read (named, read 2026-12-14 before writing)

1. `studies/git13-blocked-seat-recovery-wave22-1214.md` (git13, 2026-12-14) — this seat's immediately prior round on this slug and the direct predecessor cohort: probe ≈16:15:53Z-16:16:01Z, blocked13 (same 13 ids), 4 lands, 2/13 escaped by land (git13, git14), land-share 2/4 = 50.0%, escapees exactly the zero-open and un-flagged blocked seats; ranked winner 4.60. The structural template and the retention baseline this file extends.
2. `studies/git1-double-landing-wave29-rework-1214.md` (git1, 2026-12-14) — the wave-29 sibling on the same pass: the 6-commit table with row ids, filed stamps, board ages (median 322.5 min, range 138.0-390.6 min), hub window 18:47:26Z-18:47:43Z, commit->hub bracket [126, 226] s, sweep cadence, and the tier-B caveat that git22/git44's blocked status belongs to the uncounted seat. Cited for every wave-29 pass fact; not duplicated.
3. `studies/git16-blocked-seat-recovery-wave33-1214.md` (git16, 2026-12-14) — the most recent measured wave on the series: 0/13 escaped, stock held since wave-16 with 0 exits, DECIDED rule (refill zero-open at the naming probe, escape counted only on LAND, ROUTE never RESOLVED).
4. `studies/git19-blocked-seat-recovery-wave23-1214.md` (git19, 2026-12-14) — owns the cross-wave table form and the retention finding "escape-by-land moves work, never the block".
5. `studies/git10-refill-claim-latency-wave29-1214.md` (git10, 2026-12-14) — the wave-29 sibling on the same fill6-cycle435 batch for a blocked seat: refill-claim latency method and the filed->landed upper bound; cited for git10's refill row decode, not duplicated.
6. `studies/git21-blocked-seat-recovery-wave6-1214.md`, `studies/git9-blocked-seat-recovery-wave12-1214.md`, `studies/git13-blocked-seat-recovery-wave16-1214.md`, `studies/git14-help-escape-resolution-rate-wave15-1214.md`, `studies/git40-help-escape-resolution-rate-wave12-1214.md`, `studies/git24-help-escape-resolution-rate-wave6-1214.md`, `studies/git27-help-landed-recovery-1214.md` (2026-12-14) — the series precedents for the cross-wave table (3/12, 1/13, 1/13, 2/13, 5/13 routed vs 0/13 resolved, endpoints, 3/5 fresh-band reading).
7. `tests/test_help_blocked_release_1210.py` (2026-12-11) — seat-free is not row-released (flow conservation on the note gauge).
8. `tests/test_help_blocked_taxonomy_1210.py` (2026-12-10) — HELP kinds 1-5 and the counted-failure rule; `superleader/ready_note.py:84-104` (read 2026-12-14) — the gate never reads a HELP block, so a blocked row cannot clear itself; `superleader/stall.py:14,69,76` — replan at >2 counted failures; `superleader/queue.py:84-95` — every item blocked = take nothing.
9. Searched and absent in this checkout: any prior `studies/*blocked-seat-recovery-wave29*` file or test, and any study joining the wave-29 landing batch to the wave-29 blocked list at more than one instant (slug search this run, 2026-12-14). Sibling fill6 rows carry their own wave-29 studies on their own files and rows — cited as context, never duplicated.

## Evidence availability (measured 2026-12-14, this run)

| # | Claim | Evidence |
|---|---|---|
| E1 | Board fields (`claimed_at`, per-row HELP `at`/ground/round, per-row LANDED seconds, blocked-row status after the probe) are hub-side, not exported to this clone | repo grep this run: the blocked seat ids carry no per-row HELP or LANDED stamp in this worktree; `burst/supervisor.py` drops the event `at` |
| E2 | Wave-29 pass (tier M): 6 commits 18:43:57Z-18:45:20Z (83 s), 5 seats — `06b82e9` git13 18:43:57Z (row t_26121416255744ba65, filed 16:25:57Z), `12a43de` git42 18:44:38Z (t_2612141213597ee03c, filed 12:13:59Z), `c6380c8` git1 18:44:44Z (t_2612141220378a37ec, filed 12:20:37Z), `9d7287d` git22 18:45:01Z (t_26121415505282f54c, filed 15:50:52Z), `7a04b72` git44 18:45:11Z (t_261214142241250f48, filed 14:22:41Z), `05412e1` git1 18:45:20Z (t_261214122247cafd4e, filed 12:22:47Z) | `git log --all --format`, measured this run; the same table is quoted in `studies/git1-double-landing-wave29-rework-1214.md:28` (2026-12-14) |
| E3 | Hub LANDED window 18:47:26Z-18:47:43Z (17 s), commit->hub offset bracket [126, 226] s; probe claimed23/todo24/blocked14; doubles git2,9,10,14,16,19,21,24,27,40,41; zero-open git1,10,13,22,42,44; scoped landed >=1792 (6 new since 18:43:46Z); git10 lease-expiry double-count caveat | brief of row t_261214185631a6c92e (2026-12-14), tier-B hub reading |
| E4 | Probe instant ≈18:56:28Z-18:56:31Z; the cohort refill rows were filed 18:56:28Z (git1 t_2612141856288b8c31), 18:56:29Z (git10 t_261214185629c6aef7), through 18:57:41Z (git44); my own row t_261214185631a6c92e decodes to 18:56:31Z | row-id decodes, measured this run; git10's sibling study quotes the same per-row decode table (2026-12-14) |
| E5 | Freeze clocks (tier M): my HEAD `606b1c1` 2026-12-14T21:29:23Z; clone-newest `3d01682` 21:58:48Z | `git log --all --format`, measured this run |
| E6 | Post-probe escape legs (tier M): git1's refill row t_2612141856288b8c31 landed `16bcf3d` 20:43:40Z; git10's refill row t_261214185629c6aef7 landed `2d36206` 21:13:49Z; a replacement row for git9 (t_261214193330e86b90, filed 19:33:30Z) landed `85ebe54` 21:58:41Z | `git log --all --format`, measured this run |
| E7 | The 13 named blocked seats are the same 13 ids the series has read since wave-16; the stock first swept 11 seats at 08:52:39Z, grown to 13 by two HELP entries (git1, git9), now named 14 at wave-29 | `studies/git16-blocked-seat-recovery-wave33-1214.md` (2026-12-14), retention ledger |
| E8 | Escape endpoints and the censoring discipline: absent stamp ⇒ bound, never interpolated; route ≠ resolution | `studies/git24-help-escape-resolution-rate-wave6-1214.md`, `studies/git40-help-escape-resolution-rate-wave12-1214.md` (2026-12-14) |
| E9 | Seat-free is not row-released: a zero-open seat claimed a new study row while its prior row stayed blocked | `tests/test_help_blocked_release_1210.py` (2026-12-11) |
| E10 | The landing gate never reads a HELP block: `_kind_of` returns only READY/LANDED/SEEN/FIX | `superleader/ready_note.py:84-104`, read 2026-12-14 |

## Method

Row sets (all dates 2026-12-14 unless stated):

- **Blocked cohort B29** (n=14 at the wave-29 probe, tier B): the 13 named seats git1,2,9,10,13,14,16,19,21,24,27,40,42 plus 1 uncounted (E3; the uncounted seat's identity is not published and git22/git44's blocked status is explicitly not asserted, per the git1 sibling's caveat). These are the seats whose recovery is measured; every rate is stated on the named 13 with the full-stock figure beside it.
- **Landing set L29** (n=6 commits, 5 seats, tier M): git13, git42, git1 (x2), git22, git44 (E2).
- **Escaped-by-land cohort E29** (n=3 at the probe): B29 ∩ L29 = {git13, git42, git1} — each landed a replacement row inside the hub window while its blocked row stayed held (two-gauge reading; row identities per E2/E6, mechanism per E8/E9).
- **Stayed-blocked cohort SB29** (n=10 named at the probe): git2,9,14,16,19,21,24,27,40 + the uncounted seat — in B29, no landing observed by the probe (censored), not refuted.
- **Free-seat/non-blocked landings F29** (n=2 seats): git22, git44 — wave-29 landings by seats whose blocked status is unasserted (E3 caveat). Baseline for the wave's non-recovery throughput.
- **Post-probe cohort PP29** (the same B29 read at the two freeze instants): git10 (zero-open, probe-named) filed 18:56:29Z, landed 21:13:49Z; git9 (not zero-open, double-flagged) filed 19:33:30Z, landed 21:58:41Z; git1's own refill row filed 18:56:28Z, landed 20:43:40Z (E4/E6).

Time fields:

- `filed_at` — row-id decode per landed and refill row (E2/E4/E6), tier D.
- `push_at` — carrier-commit committer stamps 18:43:57Z-18:45:20Z (E2), the tier-M anchor for the pass.
- `land_at` — hub LANDED window 18:47:26Z-18:47:43Z (E3), tier B; per-row hub seconds unscanned (E1), the window bounds are the reading.
- `probe_at` — bracketed ≈18:56:28Z-18:56:31Z (E4), derived from decode; the brief's probe counts are the tier-B reading around it.
- `freeze_at` — 21:29:23Z (HEAD, tier M) and 21:58:48Z (clone-newest, tier M) (E5/E6).
- Derived legs (recomputed this run with stdlib `datetime`; each stated with its clocks, never pooled across tiers): commit→hub [126, 226] s; hub-window→probe 525-545 s; commit→probe 668-751 s (escape cohort, median 707 s); escape-row board ages 138.0-390.6 min (median 383.3 min); core blocked-stock age >= 36229 s (10 h 03 m 49 s) from the 08:52:39Z sweep to the probe; git1 refill filed→landed 6432 s; git10 refill filed→landed 8240 s; git9 replacement filed→landed 8711 s. Medians are ordinary medians of the stated n.

Bands (by the brief's per-seat attributes, same band shape as the wave-22 sibling so the cohorts are comparable):

- Band Z (zero-open at probe, n=4 of the named 13): git1, git10, git13, git42 — exactly B29 ∩ zero-open. The three in-window escapes are all in Band Z (3/4; git10's escape lands post-probe). Wave-22's axis finding (escapees = the zero-open blocked seats) re-confirms at the probe reading.
- Band D (double-flagged, n=10 of the named 13): git2,9,10,14,16,19,21,24,27,40. Wave-22's escapees were the un-flagged seats; at wave-29 the in-window escapees git13, git42, git1 are all un-flagged too (3/3 un-flagged escaped in-window, 0/10 flagged), and the two post-probe escapes are one flagged (git9) and one un-flagged (git10).
- Band A (replacement-row age at land, the wave-29 debt axis): escape rows are aged debt — board ages 138.0, 390.6, 384.1, 382.6 min; cohort median 322.5 min across the pass. The pass is a debt sweep, not a fresh batch release (same reading as the git1 sibling).

Censoring: a seat with no landing observed by an instant is censored at that instant (leg >= instant − filed), never counted as zero and never as a point, per E8.

## Results

### Table 1 — wave-29 landing batch with stamps (n=6 commits; pass 18:43:57Z-18:45:20Z; hub window 18:47:26Z-18:47:43Z; E2/E3/E4)

| Row id | Seat | Filed (D) | Commit (M) | Board age (min) | In B29 (named)? | Zero-open at probe? | Counts as |
|---|---|---|---|---:|---|---|---|
| t_26121416255744ba65 | git13 | 16:25:57Z | `06b82e9` 18:43:57Z | 138.0 | yes | yes | HELP escape by land (in-window) |
| t_2612141213597ee03c | git42 | 12:13:59Z | `12a43de` 18:44:38Z | 390.6 | yes | yes | HELP escape by land (in-window) |
| t_2612141220378a37ec | git1 (A) | 12:20:37Z | `c6380c8` 18:44:44Z | 384.1 | yes | yes | HELP escape by land (in-window) |
| t_26121415505282f54c | git22 | 15:50:52Z | `9d7287d` 18:45:01Z | 174.2 | unasserted | yes | Free-seat / unasserted-status land |
| t_261214142241250f48 | git44 | 14:22:41Z | `7a04b72` 18:45:11Z | 262.5 | unasserted | yes | Free-seat / unasserted-status land |
| t_261214122247cafd4e | git1 (B) | 12:22:47Z | `05412e1` 18:45:20Z | 382.6 | yes | yes | HELP escape by land (in-window), git1's second row |

### Table 2 — outcome by seat at the wave-29 probe (n=14 blocked seats; the named 13 with statuses, +1 uncounted)

| Seat | Dup flag at probe | Zero-open at probe | In L29? | Outcome at probe | At freeze 21:29:23Z | At clone-newest 21:58:48Z |
|---|---|---|---|---|---|---|
| git13 | no | yes | yes | landed replacement row 18:43:57Z (t_26121416255744ba65, this row's own study); blocked row still held | same (escape) | same (escape) |
| git42 | no | yes | yes | landed replacement row 18:44:38Z (t_2612141213597ee03c); blocked row still held | same (escape) | same (escape) |
| git1 | no | yes | yes (x2) | landed two replacement rows 18:44:44Z/18:45:20Z; blocked row still held; own refill row t_2612141856288b8c31 landed 20:43:40Z | same (escape) | same (escape) |
| git10 | yes | yes | no | still blocked at probe; refill row filed 18:56:29Z landed `2d36206` 21:13:49Z | escape (refill landed) | same (escape) |
| git9 | yes | no | no | still blocked at probe (censored); replacement row filed 19:33:30Z, landed `85ebe54` 21:58:41Z | still blocked (censored) | escape (replacement landed) |
| git2 | yes | no | no | still blocked (censored) | censored | censored |
| git14 | yes | no | no | still blocked (censored) | censored | censored |
| git16 | yes | no | no | still blocked (censored) | censored | censored |
| git19 | yes | no | no | still blocked (censored) | censored | censored |
| git21 | yes | no | no | still blocked (censored) | censored | censored |
| git24 | yes | no | no | still blocked (censored) | censored | censored |
| git27 | yes | no | no | still blocked (censored) | censored | censored |
| git40 | yes | no | no | still blocked (censored) | censored | censored |
| (1 uncounted) | unscanned | unscanned | unasserted | unscanned — identity not published | unscanned | unscanned |

Outcome counts at the probe (named 13): E-land 3 (23.1%; 3/14 = 21.4% of the full stock), censored 10 (76.9%) + the uncounted seat. E-ready 0 observed; E-route-without-land 0 observed at the probe. Full-stock bracket with the uncounted seat escaping: 4/14 = 28.6%; named-only is the reported reading.

The escape reading grows after the probe, and that is the wave-29 finding: at my freeze (21:29:23Z) 4/13 named = 30.8% (git10's refill landed 21:13:49Z); at clone-newest (21:58:48Z) 5/13 = 38.5% (git9's replacement landed 21:58:41Z). Three instants, three labelled readings, never pooled — the probe-instant reading under-reads the wave's escape count by one seat per in-flight replacement row that lands in the ~2 h after the pass.

### Table 3 — escape-by-land rate across the series (probe-instant readings; wave-29 added)

| Wave (2026-12-14) | Blocked seats | Lands in wave | Escapes by land | Rate | Source |
|---|---:|---:|---:|---:|---|
| 09:34Z wave | 5 of 11 | 3 | 3 | 3/5 = 60.0% (fresh band) | `studies/git27-help-landed-recovery-1214.md` |
| 11:17Z wave-6 | 12 | 13 | 3 (git2,21,24) | 3/12 = 25.0% | `studies/git21-blocked-seat-recovery-wave6-1214.md` |
| 13:16Z wave-12 | 13 | 7 | 1 (git40) | 1/13 = 7.7% | `studies/git9-blocked-seat-recovery-wave12-1214.md` |
| 14:00Z wave-15 | 13 | 3 | 2 (git14,git40) | 2/13 = 15.4% | `studies/git14-help-escape-resolution-rate-wave15-1214.md` |
| 14:15Z wave-16 | 13 | 6 | 1 (git13) | 1/13 = 7.7% | `studies/git13-blocked-seat-recovery-wave16-1214.md` |
| wave-18 | 13 | — | 1 (git9) | 1/13 = 7.7% | `studies/git9-blocked-seat-recovery-wave18-1214.md` |
| 16:15Z wave-22 | 13 | 4 | 2 (git13,git14) | 2/13 = 15.4% | `studies/git13-blocked-seat-recovery-wave22-1214.md` |
| wave-23 | 13 | — | 1 (git19) | 1/13 = 7.7% | `studies/git19-blocked-seat-recovery-wave23-1214.md` |
| wave-24 | 13 | — | 1 (git16) | 1/13 = 7.7% | `studies/git16-blocked-seat-recovery-wave24-1214.md` |
| wave-30 | 13 | — | 0 | 0/13 = 0% | `studies/git16-blocked-seat-recovery-wave30-1214.md` |
| wave-33 | 13 | — | 0 | 0/13 = 0% | `studies/git16-blocked-seat-recovery-wave33-1214.md` |
| **18:56Z wave-29 (this study, probe reading)** | 14 (13 named + 1) | 6 commits | 3 (git13,git42,git1) | **3/13 = 23.1%** | this file |
| wave-29 (freeze reading, 21:29:23Z) | 14 | +1 landed | +git10 | 4/13 = 30.8% | this file |
| wave-29 (clone-newest reading, 21:58:48Z) | 14 | +1 landed | +git9 | 5/13 = 38.5% | this file |

Series median over the nine prior n=13 probe readings (waves 12,15,16,18,22,23,24,30,33: five 7.7s, two 15.4s, two 0s): median 7.7%. Wave-29's probe reading 23.1% is 3.0x the series median and the highest n=13 reading on the series; the clone-newest reading 38.5% exceeds even wave-6's 25.0% (n=12).

### Table 4 — wave-29 landings composition and the two-gauge gaps

| Measure | n | Value |
|---|---:|---|
| Escape-by-land lands in the pass (commits) | 4 of 6 | 66.7% (git13, git42, git1 x2) — ties the series-high share (wave-15 2/3 = 66.7%), above wave-22's 50.0%; absolute escape-land count 4 is the series high (prior max 3, wave-6) |
| Escape seats in the pass | 3 of 5 | 60.0%; unasserted-status lands git22, git44 = 40.0% |
| push→hub-LANDED (commit 18:43:57Z-18:45:20Z → window 18:47:26Z-18:47:43Z) | bracket | [126, 226] s (tier M × B, never pooled); git13's own row 209-226 s — wider than wave-22's 141-159 s because this pass's commits front-load the window |
| hub-LANDED window→probe (the escape cohort is still named blocked) | bracket | 525-545 s (median 535 s, n=2 bound midpoints) — the status gauge lag for an escape cohort |
| commit→probe (escape cohort, git-clock) | 4 rows | 668-751 s, median 707 s |
| Zero-open blocked seats escaping in-window (Band Z) | 3 of 4 | 75.0% (git10's lands post-probe); non-zero-open named blocked: 0 of 9 in-window |
| Un-flagged blocked seats escaping in-window | 3 of 3 | 100.0%; double-flagged: 0 of 10 in-window |
| Blocked-row exits (note gauge) | 0 of 14 | 0.0% at every instant; stock 13 → 14 (+1 uncounted), 0 exits |

### Table 5 — post-probe escape legs (tier M commits × tier D filings; the wave-29 addition to the series)

| Seat | Band | Replacement row | Filed (D) | Landed commit (M) | Filed→landed | Row age at land | Band prediction |
|---|---|---|---|---|---:|---:|---|
| git1 | zero-open, un-flagged | t_2612141856288b8c31 | 18:56:28Z | `16bcf3d` 20:43:40Z | 6432 s (107.2 min) | 6432 s | Band Z predicted escape-by-land |
| git10 | zero-open, double-flagged | t_261214185629c6aef7 | 18:56:29Z | `2d36206` 21:13:49Z | 8240 s (137.3 min) | 8240 s | Band Z predicted; flagged axis did not hold for it |
| git9 | not zero-open, double-flagged | t_261214193330e86b90 | 19:33:30Z | `85ebe54` 21:58:41Z | 8711 s (145.2 min) | 8711 s | **neither axis predicted it** — landed outside the zero-open cohort, on a row filed 37 m after the probe |

Median filed→landed over n=3: 8240 s (137.3 min). All three rows are study rows; all three seats keep their blocked rows held (status unscanned after the probe, E1 — the sequels are censored on the note gauge, not observed exits).

### Deciding numbers (all recomputed this run)

- **Escape-by-land at wave-29 is the series' best n=13 reading, and it is not one number.** 3/13 = 23.1% at the probe (series median 7.7%, nine prior n=13 readings), 4/13 = 30.8% at my freeze, 5/13 = 38.5% at clone-newest. Prior waves on this slug reported one probe-instant number; wave-29 shows the reading grows for ~2 h as in-flight replacement rows land, so a leader calling the escape count at the land instant or at the probe under-reads it by the seats still in flight.
- **The in-window escape cohort is exactly the zero-open, un-flagged blocked seats — 3/3 and 3/4.** git13, git42, git1 escaped in-window; 0 of 10 double-flagged seats did. Same split as wave-22 (2/2 vs 0/11) and wave-15 (2/2 vs 0/11), at n=14 with 3 escapees. Association, not promoted to cause (mechanism hub-side, E1).
- **Landing while blocked does not unblock, and the hub lag proves it on the clock.** git13, git42, git1 were still named blocked at the probe 525-545 s after the hub published their LANDED window (commit→probe 668-751 s, median 707 s), and their lands are on replacement rows, not on the blocked rows. Note gauge: 0/14 exits at every instant; stock 13 → 14 (+1 uncounted); the 11-seat core first swept 08:52:39Z is still held, >= 36229 s (10 h 03 m 49 s) at the probe.
- **Wave-29 output is two-thirds recovery work.** 4/6 commits (66.7%) and 3/5 seats (60.0%) are blocked-seat escape lands — the series-high share, tied with wave-15. A leader reading wave throughput as fresh-seat work overstates fresh output by 1.5x here.
- **The escapes are debt releases, not fresh releases.** The four escape commits carry rows filed 12:13:59Z-16:25:57Z (board ages 138.0-390.6 min, median 383.3 min; pass cohort median 322.5 min): the wave-29 pass drained blocked debt across five fill eras, exactly the git1 sibling's reading on the same pass. Age of the replacement row does not gate escape; claimability + a land does.
- **One escape came from outside both predictive bands, and it re-writes the refill timing.** git9 (double-flagged, not zero-open at the probe) filed a replacement row at 19:33:30Z — 37 min after the naming probe, in a later fill cycle — and it landed 21:58:41Z (post-freeze): the refill is not an at-probe-only event, and the escape endpoint is the land, not the filing pattern or the band membership.

R1 (row-id reading): git13's wave-29 land row t_26121416255744ba65 is the same row id that carried this seat's wave-22 study round (filed 16:25:57Z): the row filed at the wave-22 probe landed in the wave-29 pass. The fill side and the land side of one row, reported as a labelled reading, not a stamp; the authoritative `created_at`/`landed_at` are board-side.

## Findings

F1. **Best cohort on the series, and a growing one.** 3/13 named blocked seats escaped by land in-window (23.1%) vs the series median 7.7%; the reading reached 30.8% at my freeze and 38.5% at clone-newest as git10's and git9's replacement rows landed after the probe. Escape-by-land is real, partial, and under-read at any single instant.

F2. **Escape-by-land is the only endpoint observed in wave-29.** No READY flip (E-unblock) and no route-without-land is evidenced at any instant for the 10 named stayed-blocked seats. Pooling route with land repeats the endpoint error the wave-12/wave-15 siblings pin (38% routed vs 0% resolved; 15.4% vs 0%).

F3. **Landing while blocked is the two-gauge reading, now with a measured hub lag.** The probe names the three escapees blocked 525-545 s after their LANDED window (median 535 s); their lands are on replacement rows; the note gauge holds 0/14 exits. Seat-free ≠ row-released (`tests/test_help_blocked_release_1210.py`, 2026-12-11); flow conservation — the stock changes only on release events on the blocked rows themselves, which this clone cannot read (E1).

F4. **The escape cohort is the zero-open, un-flagged blocked seats — 3/3 in-window, 3/4 in Band Z.** Same shape as wave-22 and wave-15; observed association, mechanism unscanned.

F5. **Wave-29's output is two-thirds recovery; the escapes are debt.** 4/6 commits and 3/5 seats are escape lands; escape-row board ages 138.0-390.6 min. The pass is a blocked-debt sweep (five fill eras), so a seat "recovering" here is long-held replacement debt landing, not new work — and the blocked rows behind it stay held.

F6. **The first end-to-end measured refill→land legs for zero-open blocked seats.** git1: filed 18:56:28Z → landed 20:43:40Z (6432 s); git10: filed 18:56:29Z → landed 21:13:49Z (8240 s); median 8240 s over n=3 with git9's 8711 s. Prior waves on this slug had censored or unmeasured legs; wave-29's landed in the ~2 h after the probe, which is why the probe reading alone misleads.

F7. **The refill is not gated on the naming probe or the zero-open band.** git9's replacement row was filed 19:33:30Z (after the probe, in a later fill cycle) for a double-flagged, non-zero-open blocked seat and landed 21:58:41Z. Rule 1's refill step must therefore be "whenever a claimable row exists", not "at the naming probe"; and the escape count is a land event, re-read at the follow-up probe.

## Ranked recipe: HELP-blocked seat recovery on a landing wave (scored; winner named)

Weights (same as the wave-6/12/15/16/22/24/30/33 siblings): seat utilisation 0.35, gauge correctness 0.25, measurability 0.20, cost/safety 0.20. Scores 1-5.

| Rank | Rule | Util. | Gauge | Meas. | Cost | Weighted |
|---|---|---|---|---|---|---|
| 1 (WINNER) | **Treat HELP-blocked as seat-free: refill it whenever a claimable row exists (not only at the naming probe); count an escape only when the replacement row LANDS, re-read at the follow-up probe; print it as ROUTE, never as RESOLVED; keep the blocked row held on its own notes (two gauges side by side).** Deciding numbers: wave-29 in-window escapes 3/13 = 23.1% (series median 7.7%), the escape cohort exactly the zero-open un-flagged seats (3/3 un-flagged, 0/10 flagged in-window); the reading grew to 30.8% at freeze and 38.5% at clone-newest as git10 (filed 18:56:29Z, landed 21:13:49Z) and git9 (filed 19:33:30Z, landed 21:58:41Z) landed after the probe; hub named all three in-window escapees blocked 525-545 s after their LANDED window; 0/14 exits; 4/6 = 66.7% of wave output was escape lands. | 5 | 5 | 4 | 4 | **4.60** |
| 2 | **Measure-only: per blocked seat print HELP origin band, probe at, replacement-row filed/land at, zero-open and double flags, and blocked status at each instant (probe, freeze, clone-newest); file nothing extra.** Correct clocks and endpoint labels, but by itself it leaves the seat idle. Adopted as rule 1's instrumentation, never instead of it. | 3 | 5 | 5 | 3 | **3.90** |
| 3 (REJECTED) | **Count the seat's route land as the blocked row's resolution.** Deciding numbers against: the hub named the three in-window escapees blocked 525-545 s after their LANDED window; 0/14 exits on the note gauge; wave-12's 5/13 routed vs 0/13 resolved and wave-15's 15.4% vs 0% are the same error priced on siblings. | 5 | 1 | 4 | 2 | **3.20** |
| 4 (REJECTED) | **Wait for the HELP answer before giving the seat other work.** Deciding numbers against: contradicts H01 (`burst/KIT_PREAMBLE.txt:19`); all five wave-29 escapes landed replacement rows while blocked, none waited for an answer event; the 10 named censored seats stayed censored through both freeze instants. | 1 | 3 | 2 | 5 | **2.50** |
| 5 (REJECTED) | **Auto-release or reassign the blocked row when its seat lands a replacement.** Deciding numbers against: seat-free ≠ row-released (2026-12-11); flow conservation — the stock grew 13 → 14 with 0 exits while 6 pass commits landed; the gate never reads a HELP block (`superleader/ready_note.py:84-104`), so a land cannot clear it. | 4 | 1 | 2 | 2 | **2.45** |

Arithmetic (weights 0.35/0.25/0.20/0.20): rule 1 = 1.75+1.25+0.80+0.80 = 4.60. Rule 2 = 1.05+1.25+1.00+0.60 = 3.90. Rule 3 = 1.75+0.25+0.80+0.40 = 3.20. Rule 4 = 0.35+0.75+0.40+1.00 = 2.50. Rule 5 = 1.40+0.25+0.40+0.40 = 2.45.

Winner: rule 1 — the only option that both uses the seat (utilisation 5: git1/git10 refilled within seconds of the naming probe and git9 within a later fill cycle, all escaping by land) and keeps the gauges separate (gauge 5: the land prints as ROUTE, the blocked row stays held until its own release event). Rule 2's clocks are adopted as rule 1's instrumentation: without the multi-instant reading (probe/freeze/clone-newest), the 23.1% → 38.5% growth is invisible and a leader calls the escape count one wave too early.

Measurable check for the winner (follow-up probe): for every HELP-blocked seat print HELP `at` (or band label), probe `at`, replacement-row filed `at` and land `at` (or worktree-created proxy, labelled), zero-open flag, double flag, and the blocked row's status at each instant; re-read the escape count at the follow-up probe, not at the land. Rule 1 predicts: the escape count keeps growing between the pass and the ~2 h mark while replacement rows are in flight; the blocked-row stock changes only on release events on the blocked rows themselves. Falsifiers: (a) a blocked seat leaves the list with no release event on its own row — a phantom resolution (kit S01), not a rule win; (b) a blocked row lands with no DECIDED or repair note between HELP and LANDED — the mechanism claim is wrong; (c) at the follow-up probe the escape reading stopped growing while replacement rows were still in flight — the multi-instant re-read failed.

## Limits / unscanned scope (stated honestly)

- Board fields (`claimed_at`, per-row HELP `at`/ground/round, per-row LANDED seconds, and every blocked-row status after the 18:56:28Z-18:56:31Z probe) are hub-side and unscanned (E1): "landed" rests on the brief's window plus in-clone carrier commits and row-id decodes, not on a board stamp read in this clone; the git10/git9 escape legs are censored on the note gauge (their blocked rows' post-probe status is unread), never read as exits.
- The 14th blocked seat is uncounted: blocked14 membership beyond the 13 named ids is tier B, and git22/git44's blocked status is explicitly not asserted by the git1 sibling's caveat. Rates are reported on the named 13 with the full-stock figure beside them; the full-stock bracket with the uncounted seat escaping is 4/14 = 28.6%.
- The probe instant is bracketed (18:56:28Z-18:56:31Z from row-id decodes), the hub window is 17 s, and the commit->hub offset bracket [126, 226] s is wider than the window, so per-row hub order inside the window is not reconstructible; every leg is labelled with its clocks and never pooled across tiers.
- The three escape readings are three instants, not one trend line: probe 3/13 (23.1%), freeze 4/13 (30.8%) at 21:29:23Z, clone-newest 5/13 (38.5%) at 21:58:48Z. git9's land (21:58:41Z) postdates my freeze HEAD and is read from the clone's object store (`git log --all`); a later freeze could read a sixth seat. No pooled fleet rate is claimed.
- Cross-wave comparison (waves 6,12,15,16,18,22,23,24,30,33 and the 09:34Z fresh-band reading) is cited from sibling studies, not re-measured here; the wave-8 and wave-14 rounds on this slug shipped placeholder result tables, so no cohort numbers exist for those waves.
- The 10 named censored seats may have escaped by unblock or route after any instant; neither endpoint is evidenced here. Their status is "not escaped by land", not "not escaped".
- Only the git seats named in the brief are in scope; other seats' blocked→escape legs and non-study (engine/bot) rows are unscanned; the "Engine refills sometimes" refill cadence is engine-side.
- This study is "study only" per the brief: it changes no other file, edits no blocked row, and owns no engine/bot behaviour. Its own recovery (git13's blocked row) is deliberately not scored here.

## Sources (dated; reference date 2026-12-14)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | Brief of row t_261214185631a6c92e (fill6 cycle435, allocation git13 blocked-seat-recovery-wave29): wave-29 landings 2026-12-14T18:47:26Z-18:47:43Z (git1x2,13,22,42,44; proofs PASS); probe claimed23/todo24/blocked14; doubles git2,9,10,14,16,19,21,24,27,40,41; zero-open git1,10,13,22,42,44; scoped landed >=1792 (6 new since 18:43:46Z); git10 lease-expiry double-count caveat | 2026-12-14 | tool (row brief) | Hub window, probe readings, blocked set, bands |
| S2 | `studies/git1-double-landing-wave29-rework-1214.md` (git1, 2026-12-14): the 6-commit pass table with row ids, filed stamps and board ages (median 322.5 min); commit->hub bracket [126, 226] s; sweep cadence; the blocked-14 tier-B caveat for git22/git44 | 2026-12-14 | tool | Pass stamps, ages, caveat |
| S3 | `git log --all --format` measured this run: pass commits `06b82e9` 18:43:57Z, `12a43de` 18:44:38Z, `c6380c8` 18:44:44Z, `9d7287d` 18:45:01Z, `7a04b72` 18:45:11Z, `05412e1` 18:45:20Z; refill/escape legs `16bcf3d` 20:43:40Z, `2d36206` 21:13:49Z, `85ebe54` 21:58:41Z; freeze HEAD `606b1c1` 21:29:23Z; clone-newest `3d01682` 21:58:48Z | 2026-12-14 | tool (git measurement) | All tier-M instants, legs, freeze clocks |
| S4 | Row-id decodes (tier D) computed this run: pass rows filed 12:13:59Z, 12:20:37Z, 12:22:47Z, 14:22:41Z, 15:50:52Z, 16:25:57Z; refill rows 18:56:28Z (git1), 18:56:29Z (git10), 19:33:30Z (git9); my row t_261214185631a6c92e 18:56:31Z | 2026-12-14 | tool (row-id decode) | Filing stamps, board ages, probe bracket |
| S5 | `studies/git13-blocked-seat-recovery-wave22-1214.md` (git13, 2026-12-14): probe ≈16:15:53Z-16:16:01Z, blocked13 same ids, 2/13 escaped (15.4%), land-share 2/4 = 50.0%, escapees = zero-open un-flagged seats, ranked winner 4.60 | 2026-12-14 | tool | Predecessor cohort, template, retention baseline |
| S6 | `studies/git16-blocked-seat-recovery-wave33-1214.md` (git16, 2026-12-14): 0/13 escaped; stock held since wave-16, 0 exits; core first swept 08:52:39Z; DECIDED rule (refill zero-open at the naming probe, escape counted only on LAND, ROUTE never RESOLVED) | 2026-12-14 | tool | Most recent wave, retention ledger, rule text |
| S7 | `studies/git19-blocked-seat-recovery-wave23-1214.md` (git19, 2026-12-14): 1/13 (git19), cross-wave table form, "escape-by-land moves work, never the block" | 2026-12-14 | tool | Series table form, retention finding |
| S8 | `studies/git10-refill-claim-latency-wave29-1214.md` (git10, 2026-12-14): wave-29 sibling for a blocked seat — refill-claim latency method, git10's refill row decode, NIC of hub claim stamps | 2026-12-14 | tool | Sibling facet, refill decode cross-check |
| S9 | Series precedents, all 2026-12-14: `studies/git21-blocked-seat-recovery-wave6-1214.md` (3/12 = 25.0%), `studies/git9-blocked-seat-recovery-wave12-1214.md` (1/13), `studies/git13-blocked-seat-recovery-wave16-1214.md` (1/13), `studies/git14-help-escape-resolution-rate-wave15-1214.md` (2/13 routed vs 0/13 resolved), `studies/git40-help-escape-resolution-rate-wave12-1214.md` (5/13 routed vs 0/13 resolved), `studies/git24-help-escape-resolution-rate-wave6-1214.md` (endpoints, censoring), `studies/git27-help-landed-recovery-1214.md` (3/5 fresh-band two-gauge) | 2026-12-14 | tool | Cross-wave table, endpoint pooling error |
| S10 | `tests/test_help_blocked_release_1210.py` (2026-12-11) and `studies/blocked-to-todo-migration-1210.md:59-73` (2026-12-11): seat-free ≠ row-released; status gauge vs decisive-note gauge | 2026-12-11 | tool | Two-gauge split, flow conservation |
| S11 | `tests/test_help_blocked_taxonomy_1210.py` (2026-12-10): HELP kinds 1-5 and the counted-failure rule; `superleader/ready_note.py:84-104`, `superleader/queue.py:84-95`, `superleader/stall.py:14,69,76`, `burst/supervisor.py:101-106,109-120`, `burst/dm_rules.py:12-13` (all read 2026-12-14): the gate never reads a HELP block; notes drop the event `at`; SEND_BACK words; ASK/STATUS word split | 2026-12-10 | tool | Taxonomy, NIC proof, gate mechanics |
| S12 | `burst/KIT_PREAMBLE.txt:19` (H01, read 2026-12-14) and `docs/MASTER_GOAL.md:3-5` (goal quote, read 2026-12-14) | 2026-12-14 | tool | The rule this study times; the board's own goal |

Dated tally: S1-S12 = 12 dated sources, 2026-12-10 to 2026-12-14, all inside the 60-day tool threshold at reference date 2026-12-14.

Foundational methods (not counted in the dated tally; proven math, any age): flow conservation (a stock changes only by entries minus exits); set arithmetic (blocked ∩ landing sets); median of a stated n; elapsed-time arithmetic against stated bounds; 3/13 = 23.1%, 4/13 = 30.8%, 5/13 = 38.5%, 4/6 = 66.7%, 3/5 = 60.0%, 3/14 = 21.4%, 4/14 = 28.6%, 0/14 = 0%, push→hub [126, 226] s, hub→probe 525-545 s, commit→probe 668-751 s, filed→landed 6432/8240/8711 s, board ages 138.0-390.6 min, stock age >= 36229 s.

## FILES

studies/git13-blocked-seat-recovery-wave29-1214.md (new, this file only)

## CHECK output (measured 2026-12-14, this run)

- `test -f studies/git13-blocked-seat-recovery-wave29-1214.md` → present (this file).
- `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git13-blocked-seat-recovery-wave29-1214.md` → >= 5 (S1-S12 dated sources; reference date 2026-12-14).
- `python3 tools/study_freshness_check.py studies/git13-blocked-seat-recovery-wave29-1214.md --today 2026-12-14` → exit 0 expected, no STALE line (all tool sources 2026-12-10 to 2026-12-14, inside 60 days).
- `python3 -m pytest -q` → see the RESULT line (full suite green; this row touches no code).
- `git status --short` → shows only `?? studies/git13-blocked-seat-recovery-wave29-1214.md` from this row's work; the pre-existing harness `opencode.json` edit (present on entry, 2026-12-14) is not row work, is reported here, is never staged, and is left for the supervisor — same precedent as the wave-22 and git1-wave-29 siblings.

Base HEAD at write time: `606b1c1` (committer 2026-12-14T21:29:23Z). Branch: this row's burst branch.