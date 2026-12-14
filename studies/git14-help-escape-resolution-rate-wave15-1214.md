# SL-GOAL study: git14 HELP escape resolution rate — wave-15 cohort (fill3-cycle408)

Slug: `git14-help-escape-resolution-rate-wave15-1214` · Seat: git14 · Row: t_261214141057b0899c (SL-GOAL fill3, cycle408)
Study date: 2026-12-14. Censor clocks: hub probe 2026-12-14T14:00:22Z-14:00:26Z (the 3-row landing wave) and the prior probes 2026-12-14T09:19:06Z, 12:16:44Z, 13:17Z used as retention points.

FILES: studies/git14-help-escape-resolution-rate-wave15-1214.md (new, this file only)

## STUDY note (FIRST-GO, written before the first edit on this row)

The kit names `tools/test_study_door.py` as this note's check; it does not exist in
this checkout (measured 2026-12-14, `ls tools/test_study_door.py` = no such file), so
per the in-tree precedent (`studies/git36-lander-sweep-share-1214.md:11-14`, 2026-12-14)
the note ships inside the deliverable and no door pass is claimed.

- **ASKS**: one dated-source study answering the git14 cycle408 allocation: HELP escape
  resolution rate on the wave-15 cohort — of the 13 HELP-blocked rows present at the
  2026-12-14T14:00:22Z-14:00:26Z probe, how many have resolved (own LANDED flip) by the probe,
  by HELP-age band, what the 3-row landing wave (git14 t_261214122042e5a165,
  git39 t_261214100748254e1e, git40 t_26121413205236d85e; proofs PASS) does and does not
  count as, and how the blocked stock moved since the 09:19:06Z, 12:16:44Z and 13:17Z
  probes (no post-probe reading exists in this clone; the falsifier names what the next probe
  must show). Deliverable is this one new study file; no code, no other study touched.
- **BEST**: reuse-after-audit, gap only. Definition and legs already owned:
  `studies/git40-help-escape-resolution-rate-wave12-1214.md` (2026-12-14: probe 13:17Z,
  blocked13, 0/13 resolved, 5/13 routed), `studies/git14-help-escape-resolution-rate-wave8-1214.md`
  (2026-12-14: probe 12:16:44Z, blocked12, 0/12 resolved), `tests/test_git14_blocked_plus_landed_seat_1214.py`
  (2026-12-14: probe 09:19:06Z, blocked11 set, reconstructed blocked9 -> 11 while companions landed),
  `studies/git42-blocked-row-recovery-rate-1214.md` (2026-12-14: recovery counted strictly by
  own LANDED flip) and `studies/git11-claimed-to-land-cycle-time-wave8-1214.md:139` (2026-12-14:
  the fill size is the zero-open count). Gap owned here: nobody has read the wave-15 probe as a
  **retention delta** over the three earlier probes, or joined the zero-open list to the blocked
  list to show that the 2 routed blocked seats are exactly the 2 zero-open blocked seats — the
  refill loop's blind spot.
- **DATA**: measured 2026-12-14 in this worktree at HEAD `df36bff`. Tier B = brief-supplied hub
  readings (probe 14:00:22Z-14:00:26Z; claimed20/todo30/blocked13; doubles list; zero-open
  git14,39,40; 3 landed row ids; scoped landed >=1749, 3 new since 14:00:16Z). Tier M/D =
  git-log commit instants and row-id filed decode recomputed 2026-12-14 with one `datetime`
  script. Per-row HELP `at`/ground, board `claimed_at`, per-seat LANDED seconds and gate states
  are NIC in this clone (`burst/supervisor.py:102-106` drops the event `at`); every blocked-row
  age is therefore a censored bound, never a point.
- **PLAN**: (1) pin B15, L3, zero-open Z and the doubles list; (2) diff B15 against the
  09:19:06Z/12:16:44Z/13:17Z blocked sets and compute retention/exits; (3) results tables with
  n + rates/medians, bounds never points; (4) ranked rule with deciding numbers; (5)
  limits/unscanned scope; (6) checker sub-agent runs the brief CHECK, freshness check and full
  suite.
- **DONE-10/10**: this file exists; question, method (row sets + time fields + bands), results
  tables (n + medians/rates), ranked recipe with deciding numbers, limits/unscanned scope all
  present; >=5 dated citations; `git status` shows only this file; full suite green.

## Question

At the 2026-12-14T14:00:22Z-14:00:26Z probe, 13 rows sit HELP-blocked (git1,2,9,10,13,14,16,
19,21,24,27,40,42) while 3 rows land in the same window (git14, git39, git40). What is the HELP
escape resolution rate on this wave-15 cohort — how many of those 13 rows have actually resolved
(own LANDED flip, per row-id) by the probe, by HELP-age band, and what does the overlap
{git14, git40} count as? Sub-questions: (a) is the resolution rate non-zero at probe, or is
0/13 the honest reading? (b) is the 2/13 route this wave an improvement over wave-12's 5/13,
or a landing-mix artifact? (c) why do exactly these two blocked seats get refilled and the
other eleven never do, and what handling rule follows?

Terms, as the tree defines them: a HELP-blocked row has an open HELP ask
(`studies/git16-help-escalation-threshold-1210.md:16-24`, 2026-12-10, via the git16 carrier);
"open" for a seat is `todo+claimed+running` (`studies/git22-zero-open-seat-detector-1210.md:25`,
2026-12-10), so a blocked row does not count as open and the seat reads zero-open while still
holding it. Recovered = the row's own LANDED flip observed per row-id; a new READY, a seat
taking a replacement row, and a status relabel are not recovery
(`studies/git42-blocked-row-recovery-rate-1214.md`, 2026-12-14).

One-line answer: **the row-level resolution rate at the 2026-12-14T14:00:22Z-14:00:26Z probe is
0/13 = 0% in every HELP-age band, censored; no blocked row has its own LANDED flip in this clone.
The blocked stock is sticky: 11/11 of the 09:19:06Z blocked rows are still blocked 16876 s
(4h41m16s) later, 13/13 of the 13:17Z rows are still blocked 2602 s later, with 0 exits. The
two "escapes" this wave ({git14, git40}) are exactly the two blocked seats that read zero-open:
2/2 zero-open blocked seats were refilled, 0/11 of the rest. That is a route, not a resolution —
counting it would report 2/13 (15.4%) resolved when the truth is 0/13 rows landed. DECIDED:
print RESOLVED / ROUTE / RETAINED on three separate lines; refill zero-open blocked seats under
H01 but close a blocked row only by its own LANDED flip; assign an explicit row-level escape to
the 11 non-zero-open blocked seats, because the refill loop will never reach them.**

## Method

Row sets (all dates 2026-12-14; B = brief hub reading, M = git-log measured in clone, D =
row-id filed-decode, recomputed 2026-12-14):

- **Blocked set B15** (this allocation): git1,2,9,10,13,14,16,19,21,24,27,40,42. n=13, tier B,
  at probe 2026-12-14T14:00:22Z-14:00:26Z.
- **Landed set L3** (this brief): git14 (row t_261214122042e5a165), git39 (t_261214100748254e1e),
  git40 (t_26121413205236d85e). n=3, tier B, LANDED 2026-12-14T14:00:22Z-14:00:26Z; the three
  commits are tier M: 877bc5c, f9f7f59, 8c6a891 at 13:58:05Z-13:58:15Z.
- **Zero-open set Z** (this brief): git14, git39, git40. n=3, tier B, probe instant.
- **Doubles list D** (this brief, "cite, do not edit"): git1,2,5,9,10,13,16,19,21,24,27,42. n=12,
  tier B. Its semantics are undefined in-clone (`studies/git11-claimed-to-land-cycle-time-wave8-1214.md:163`,
  2026-12-14), so it is used only as an exact label set, never as a re-derived count.
- **Intersection I**: B15 ∩ L3 = {git14, git40}, n=2. B15 ∩ Z is the same set, n=2.
  B15 \ Z = B15 \ L3 = {git1,2,9,10,13,16,19,21,24,27,42}, n=11 — the stasis core.
- **Prior blocked sets, used as retention points, not re-derived**:
  - B11 at 2026-12-14T09:19:06Z: git2,10,13,14,16,19,21,24,27,40,42, n=11
    (`tests/test_git14_blocked_plus_landed_seat_1214.py:123`, 2026-12-14).
  - B12 at 2026-12-14T12:16:44Z: B11 ∪ {git1}, n=12
    (`studies/git14-help-escape-resolution-rate-wave8-1214.md:50-55`, 2026-12-14).
  - B13 at 2026-12-14T13:17Z: B11 ∪ {git1, git9}, n=13
    (`studies/git40-help-escape-resolution-rate-wave12-1214.md:52-57,87`, 2026-12-14).

Time fields: `t_HELP` (tier B cohort windows only where quoted) -> `t_escape` (DECIDED / repair /
new READY / route) -> `t_LANDED` (tier B wave window; tier M commit seconds as provenance) ->
probe 2026-12-14T14:00:22Z-14:00:26Z. A leg whose either stamp is absent is censored at the
probe, reported as `>= X s` or as an interval, never interpolated. Board `claimed_at` is
unscanned everywhere.

Bands (by HELP age at the 2026-12-14T14:00:22Z probe; bounds over the 4 s probe window):

- **S short (<2h)**: git1 (first seen blocked at 12:16:44Z, so 6218-16876 s), git9 (first seen
  blocked at 13:17Z, so 2602-6218 s). n=2.
- **F fresh (HELP 08:31:07Z-08:32:53Z)**: git13,14,16,19,27,42. Age 19649-19759 s
  (5h27m29s-5h29m19s). n=6.
- **A aged (HELP 08:14Z-08:15Z)**: git2,10,24. Age 20722-20786 s (5h45m22s-5h46m26s). n=3.
- **X band-stamped**: git21, git40. git40's round-4 stamp is 08:44:34Z -> age 18948-18952 s
  (5h15m48s-5h15m52s); git21 carries a band label only. n=2.
- **N new in wave-15**: none observed (no row blocked after 13:17Z). n=0.

Total 2+6+3+2 = 13. Censoring: every age above is a lower bound at the probe; none of the 13
rows has a row-level LANDED stamp in this clone.

## Results

### Table 1 — resolution rate by HELP-age band at the 2026-12-14T14:00:22Z probe

| Band | Rows (B15) | n | Resolved (own LANDED flip) | Rate | Routed (in L3) | Route rate | Still blocked |
|---|---|---:|---|---:|---|---:|---:|
| S short (<2h) | git1, git9 | 2 | 0 | 0/2 = 0% (censored) | 0 | 0% | 2 |
| F fresh (08:31-08:33Z HELP) | git13,14,16,19,27,42 | 6 | 0 | 0/6 = 0% (censored) | 1 (git14) | 1/6 = 16.7% | 6 |
| A aged (08:14-08:15Z HELP) | git2,10,24 | 3 | 0 | 0/3 = 0% (censored) | 0 | 0/3 = 0% | 3 |
| X band-stamped | git21, git40 | 2 | 0 | 0/2 = 0% (censored) | 1 (git40) | 1/2 = 50% (n=2) | 2 |
| N new in wave-15 | (none) | 0 | 0 | — | 0 | — | 0 |
| **Total B15** | **13 rows** | **13** | **0** | **0/13 = 0%** | **2** | **2/13 = 15.4%** | **13** |

Band route rates are counts over n<=6 and are printed for completeness only; the only stable
reading is the total (2/13) and the zero-open split in Table 3. Median lower-bound HELP age over
the 12 stamped rows (git21 excluded) = 19649 s = 5h27m29s; the median blocked age of the 2 routed
seats = (19649 + 18948)/2 = 19298.5 s = 5h21m38.5s.

### Table 2 — retention ledger: the blocked stock across four probes (entries, exits, rates)

| Probe (2026-12-14) | Blocked set | n | Retained from prior | New | Exits (own LANDED flip) | Resolution since prior | Routed in that wave |
|---|---|---:|---|---:|---:|---|---|
| 09:19:06Z | B11 | 11 | — | — | — | — | 2/11 (git14, git16) |
| 12:16:44Z | B12 = B11 ∪ {git1} | 12 | 11/11 (100%) | +git1 | 0 | 0/11 = 0% (6218 s) | 3/12 (git1, git13, git14)* |
| 13:17:00Z | B13 = B11 ∪ {git1, git9} | 13 | 12/12 (100%) | +git9 | 0 | 0/12 = 0% (3616 s) | 5/13 |
| 14:00:22Z | B13 (same 13) | 13 | 13/13 (100%) | 0 | 0 | 0/13 = 0% (2602 s) | 2/13 (git14, git40) |

Retention legs (D, recomputed 2026-12-14): 09:19:06Z -> 14:00:22Z = 16876 s (4h41m16s), 11/11
retained, +2 entries, 0 exits; 12:16:44Z -> 14:00:22Z = 6218 s (1h43m38s), 12/12 retained, +1
entry, 0 exits; 13:17:00Z -> 14:00:22Z = 2602 s (43m22s), 13/13 retained, 0 entries, 0 exits.
Flow identity: stock 11 -> 13 = entries (+git1, +git9) minus exits (0). The wave-15 landing wave
removed none of them.

*Wave-8's own file states n=2 in §Method (`studies/git14-help-escape-resolution-rate-wave8-1214.md:90-93`)
and 3 in its table and one-line answer; the set arithmetic B12 ∩ L13 = {git1, git13, git14} gives
3, so the 3/12 reading is used and the n=2 line is treated as an erratum in that file (read
2026-12-14). Wave-12 and wave-15 use exact brief lists.

### Table 3 — per-seat endpoint at the 14:00:22Z probe (B15; membership from tier B)

| Seat (band) | Blocked 09:19:06Z | Blocked 12:16:44Z | Blocked 13:17Z | Blocked 14:00:22Z | In L3? | Zero-open? | Endpoint |
|---|---|---|---|---|---|---|---|
| git1 (S) | no | yes | yes | yes | no | no | Retained since 12:16:44Z (>=6218 s) |
| git2 (A) | yes | yes | yes | yes | no | no | Retained 4/4 probes |
| git9 (S) | no | no | yes | yes | no | no | Retained since 13:17Z (2602-6218 s) |
| git10 (A) | yes | yes | yes | yes | no | no | Retained 4/4 probes |
| git13 (F) | yes | yes | yes | yes | no | no | Retained 4/4 probes |
| git14 (F) | yes | yes | yes | yes | **yes** | **yes** | Route: refilled; blocked row held >=5h27m29s |
| git16 (F) | yes | yes | yes | yes | no | no | Retained 4/4 probes |
| git19 (F) | yes | yes | yes | yes | no | no | Retained 4/4 probes |
| git21 (X) | yes | yes | yes | yes | no | no | Retained 4/4 probes |
| git24 (A) | yes | yes | yes | yes | no | no | Retained 4/4 probes |
| git27 (F) | yes | yes | yes | yes | no | no | Retained 4/4 probes |
| git40 (X) | yes | yes | yes | yes | **yes** | **yes** | Route: refilled; blocked row held >=5h15m48s |
| git42 (F) | yes | yes | yes | yes | no | no | Retained 4/4 probes |

Structural split (the finding this study owns): B15 ∩ Z = B15 ∩ L3 = {git14, git40}. Every
zero-open blocked seat (2/2 = 100%) was routed; no other blocked seat (0/11 = 0%) was routed.
The exact hypergeometric probability of this 2-0/0-11 split under random routing is
1/C(13,2) = 1/78 = 1.28% (proven math). All 11 non-routed blocked seats are in the brief's
doubles list D; both routed seats are absent from D. D's semantics are tier B and undefined
in-clone, so the zero-open split is the operative one; the doubles overlap is a corroborating
label relation, not a re-derived definition.

### Table 4 — wave-15 landing composition (3 rows, 14:00:22Z-14:00:26Z)

| Row | Seat | Filed (D) | Commit (M) | Land (B) | Seat in B15? | Zero-open at probe? | Counts as |
|---|---|---|---|---|---|---|---|
| t_261214122042e5a165 | git14 | 2026-12-14T12:20:42Z | 877bc5c, 13:58:15Z | 14:00:22Z-14:00:26Z | yes (F) | yes | Route |
| t_261214100748254e1e | git39 | 2026-12-14T10:07:48Z | f9f7f59, 13:58:05Z | 14:00:22Z-14:00:26Z | no | yes | Free-seat landing |
| t_26121413205236d85e | git40 | 2026-12-14T13:20:52Z | 8c6a891, 13:58:13Z | 14:00:22Z-14:00:26Z | yes (X) | yes | Route |

All 3 landed rows are study rows (HELP-escape wave-8, batch14 pytest variance, HELP-escape
wave-12). The fill that followed allocates exactly one replacement study per emptied seat —
git14, git39, git40 — matching `studies/git11-claimed-to-land-cycle-time-wave8-1214.md:139`
(2026-12-14: fill size = zero-open count). This study is one of those 3 refills, so its own
existence is a route artifact, not evidence that git14's blocked row moved. The three
filed->land legs (5980 s, 13954 s, 2370 s) belong to git39's claimed->land cycle-time row and
are cited as provenance only, not analysed here.

### Table 5 — probe-mix context (tier B; not used in the resolution denominator)

| Probe | claimed | todo | blocked | zero-open | scoped landed |
|---|---:|---:|---:|---|---|
| 13:15:50Z-13:16:37Z (wave-12) | 41 | 9 | 12 | git1,11,13,14,18,29,30,49,50 | >=1821 (10 new since 13:14:06Z) |
| 14:00:22Z (wave-15) | 20 | 30 | 13 | git14,39,40 | >=1749 (3 new since 14:00:16Z) |

Claimed falls 41->20 and todo rises 9->30: a net 21-row claimed->todo shift between the two
probes (41-20 = 30-9 = 21), while blocked rose 12->13 (git9). At a 50-seat fleet with 12 doubles
the capacity is 62 rows, so the 63-row mix leaves at least one row unaccounted (the same
non-closure noted in `studies/git18-seat-claim-age-distribution-wave12-1214.md:149`,
2026-12-14); no causal claim is made from the mix, and it is not part of the resolution rate.

Deciding numbers (recomputed 2026-12-14):

- **Resolution rate at probe = 0/13 = 0% in every band**, censored; median lower-bound HELP age
  19649 s (5h27m29s). No B15 row has a row-level LANDED stamp in this clone.
- **Retention = 11/11 over 16876 s and 13/13 over 2602 s, with 0 exits.** The blocked stock grew
  11 -> 12 -> 13 by entries only; no landing wave removed a row. This is the strongest statement
  the data supports: the stock is not draining.
- **Route is the zero-open set, not a recovery choice.** 2/2 zero-open blocked seats routed vs
  0/11 others (1/78 exact under random routing). The wave-15 route rate (2/13 = 15.4%) is lower
  than wave-12's (5/13 = 38.5%) while both probes read 0/13 resolved: route rate tracks the
  landing mix, not blocked-row progress.
- **The refill loop is blind to blocked-only seats.** A seat holding only a blocked row reads
  exactly like an empty seat to the zero-open meter, so it gets refilled; a seat holding blocked
  plus other work (11/13 here) is never refilled and its blocked row is never scheduled. 84.6%
  of the blocked stock sits in the second class.
- **git14 is the repeated-route case.** It was blocked and landed a companion row at the
  09:16:11Z-09:16:23Z batch (`tests/test_git14_blocked_plus_landed_seat_1214.py:102,122`,
  2026-12-14), and it landed again at 14:00:22Z; between those two observations its blocked row
  persisted 16876 s (4h41m16s). A seat can land row after row while one blocked row stands.

## Findings

F1. **The wave-15 row-level resolution rate is 0/13 = 0% at the 14:00:22Z probe, in every
    HELP-age band, censored.** No blocked row carries a row-level LANDED stamp in this clone.
    The 13 ages (>=5h27m for 9 rows, >=5h15m48s for git40, 1h43m38s-4h41m16s for git1,
    43m22s-1h43m38s for git9, and git21 band-stamped only) are lower bounds. "0 resolved" is
    not "none will resolve"; it is "not yet, and no escape mechanism has been applied to any of
    them in this clone."

F2. **The blocked stock is sticky: entries only, zero exits.** 11/11 rows blocked at 09:19:06Z
    are still blocked 16876 s later; 13/13 blocked at 13:17Z are still blocked 2602 s later.
    The stock rose 11 -> 12 -> 13 by adding git1 and git9 and lost no row, through four probes
    and at least three landing waves. This is a stock-flow identity, not an opinion: a 3-row
    landing wave cannot lower a blocked stock unless one of those rows is a blocked row.

F3. **Route is exactly the zero-open cell.** B15 ∩ L3 = B15 ∩ Z = {git14, git40}: 2/2 zero-open
    blocked seats were refilled and 0/11 non-zero-open blocked seats were. The refill is
    mechanical — the fill allocates one study per zero-open seat, and 3/3 empties were refilled
    — so "routed" cannot be an improvement signal. Reporting it as resolved would overstate the
    truth by 15.4 percentage points (2/13 vs 0/13).

F4. **Route rate is not a recovery metric.** Wave-12 read 5/13 routed and wave-15 reads 2/13,
    a 23-point fall, while both read 0/13 resolved. The difference is the landing mix (14 rows
    in wave-12 vs 3 in wave-15), not blocked-row progress. A leader who watches the route rate
    would read wave-15 as a regression when nothing about the blocked rows changed.

F5. **The refill loop cannot see the 11 rows that need it most.** A blocked-only seat is
    indistinguishable from an empty seat to the zero-open meter, so it gets new work; a seat
    holding blocked plus other open rows (11/13 here, all in the brief's doubles list) is never
    refilled, and no loop in this clone schedules its blocked row. The dominant blocked
    population — 84.6% — is structurally outside the refill path. That is the system gap this
    study names.

F6. **Resolution remains mechanism-shaped, not age-shaped.** Historical measured escapes:
    DECIDED+re-pass 11/11 in 1258 s; repair to READY in 4849 s but 0/1 landed by 47919 s; FILES
    re-posting 0/7 by ~22.9 h. No age band has ever produced a resolution. Wave-15's 5.5 h ages
    are a description of waiting, not a mechanism, and waiting longer is the one rule the data
    keeps rejecting.

## Ranked recipe: the wave-15 triage rule (scored; winner named)

Weights: row-level correctness 0.30, seat utilisation 0.25, measurability 0.20, cost/safety 0.15,
falsifiability 0.10. Scores 1-5.

| Rank | Rule | Row-corr | Util | Meas | Cost | Fals | Weighted |
|---|---|---|---|---|---|---|---|
| 1 (WINNER) | **Persistence + idle-status triage. At each probe print three lines: RESOLVED (blocked rows with their own LANDED flip), ROUTE (seats refilled while the row stayed held), RETAINED (B_now ∩ B_prev). For a retained zero-open seat, refill under H01 but log it as ROUTE. For a retained non-zero-open seat, assign one explicit row-level escape this wake (classify ground: gate-passing -> DECIDED+re-pass; real ground -> repair+READY; FILES -> rewrite), because no refill will reach it. Never add ROUTE to RESOLVED.** Deciding numbers: 11/11 retained over 16876 s with 0 exits; 0/13 resolved; 2/2 zero-open blocked seats routed vs 0/11 others; 11/13 blocked rows sit on seats the refill loop never reaches. | 5 | 5 | 5 | 4 | 5 | **4.85** |
| 2 | **Mechanism-first classification then escape: quote ground + kind on first HELP; FILES -> parser/brief rewrite same wake; real ground -> repair+READY (4849 s) or DECIDED+re-pass (1258 s); kinds 3-5 -> git16 ladder.** Correct mechanism, but needs per-row grounds, which are NIC for B15. Adopted as rule 1's next step for each of the 11 retained rows, not instead of it. | 5 | 4 | 3 | 4 | 4 | **4.10** |
| 3 | **Measure-only: per-row HELP->escape clocks with censoring at each probe, bands by age; file nothing extra.** Correct clocks, leaves seats idle and rows held. Adopted as rule 1's instrumentation. | 3 | 3 | 5 | 3 | 5 | **3.60** |
| 4 (REJECTED) | **Count seat route as resolution ("it landed a replacement, so it is handled").** Against: would report 2/13 (15.4%) resolved against 0/13 rows landed, and wave-12 would have reported 5/13 (38.5%) while the blocked set was unchanged; repeats the seat-vs-row error named in `tests/test_help_blocked_release_1210.py:147` (2026-12-11) and `studies/git27-help-landed-recovery-1214.md` (2026-12-14). | 1 | 5 | 4 | 2 | 2 | **2.85** |
| 5 (REJECTED) | **Wait for HELP age to elapse / re-post count to climb before acting.** Against: 11/11 rows retained 16876 s with 0 exits; 0/7 FILES rows by ~22.9 h; 0/6 fresh rows by 95-201 s; aged seats already held claimed work while blocked. Contradicts H01 (`burst/KIT_PREAMBLE.txt:19`). | 1 | 2 | 2 | 5 | 2 | **2.15** |

Winner: rule 1. It is the only rule consistent with all four dated readings: 0/13 resolved with
2/13 routed and 11/11 retained over 16876 s at the 2026-12-14T14:00:22Z probe; 0/13 with 5/13
routed at 13:17Z; 11/11 retained with 0 exits at 09:19:06Z; and historical escapes only after an
explicit mechanism (1258 s DECIDED+re-pass, 22.9 h of re-posting with 0/7). DECIDED: rule 1,
with rule 2's ground classification applied to the 11 non-zero-open rows this wake and rule 3's
clocks as instrumentation.

Measurable check (falsifier for wave-15): at the next probe record, per B15 row, the seat's
zero-open status, whether the seat was refilled, and whether the blocked row has its own LANDED
flip or a DECIDED/repair note. Rule 1 predicts: (a) refills will continue to land only on
zero-open blocked seats (like git14/git40) and those rows will stay blocked; (b) none of the 11
non-zero-open rows will resolve until a DECIDED/repair note appears on it; (c) the blocked stock
will not fall while exits are 0. Two falsifiers: a B15 row landing with no escape note between
HELP and LANDED is a phantom resolution (kit S01), not a rule win; the 11 non-zero-open rows
gaining no mechanism by the next two probes means rule 1's scheduling step is not being executed
and the same stock will simply persist.

## Limits / unscanned scope

- **Hub fields unscanned.** Per-row HELP `at`/ground/round, board `claimed_at`, per-seat LANDED
  instants inside the 14:00:22Z-14:00:26Z window, and gate states are hub-side and not in this
  clone (`burst/supervisor.py:102-106` drops note `at`; no board export is committed, read
  2026-12-14). Route legs are inside a 4 s window (bounds, never points); no landing order is
  claimed. The tier-M commit instants (13:58:05Z-13:58:15Z) are provenance, not the hub LANDED
  stamp.
- **"Doubles" semantics.** The doubles list is the brief's own label and is undefined in-clone
  (`studies/git11-claimed-to-land-cycle-time-wave8-1214.md:163`, 2026-12-14). The zero-open split
  in Table 3 is computed on the brief's explicit Z set and is the operative reading; the doubles
  overlap is reported as an exact label relation, not as a resolved board state.
- **Entry instants are bounds, not HELP points.** git1 entered B between 09:19:06Z and 12:16:44Z
  (age 6218-16876 s); git9 entered between 12:16:44Z and 13:17Z (age 2602-6218 s). git21's HELP
  stamp is a band label only; its age is unscanned.
- **Wave-14 (13:45Z) is not a usable retention point.** `studies/git13-blocked-seat-recovery-wave14-1214.md`
  (2026-12-14) still carries `[TBD]` in its results tables at HEAD `df36bff` (read 2026-12-14),
  so the blocked set at 13:45Z is unscanned here; the ledger steps 13:17Z -> 14:00:22Z.
- **Wave-8 route count has a known erratum.** That file's §Method says the intersection is n=2
  (lines 90-93) while its table and one-line answer say 3; set arithmetic gives 3. Wave-8 is used
  for its blocked set and retention leg only, not as a route-rate comparison point.
- **No post-probe observation.** The last reading available is 2026-12-14T14:00:22Z-14:00:26Z;
  there is no later probe in this clone, so the wave-15 resolution rate is a probe-instant
  censored reading. The next probe's predictions are stated only as a falsifier, not as data.
- **Probe precision.** The wave-12 point is minute-precision (13:17Z), so the 3616 s and 2602 s
  legs carry ±60 s; the wave-15 window is 14:00:22Z-14:00:26Z (4 s), so its ages carry the 4 s
  window range. Neither changes a rate or the retention verdict.
- **Small n, one morning, censored.** B15 n=13 (S 2, F 6, A 3, X 2), one probe instant; seat
  states between probes are invisible. The 0/13 is a censored lower bound at 5h27m median, not a
  fleet constant or a final rate.
- **Cohorts are not pooled.** The 09:19:06Z, 12:16:44Z, 13:17Z and 14:00:22Z sets are compared by
  set identity across time, not pooled into one denominator; historical mechanisms (DECIDED wave,
  git4, HELP7) price mechanisms only and are never added to B15.
- **Probe mix is context only.** The 21-row claimed->todo move and the 63-vs-62 row-capacity
  mismatch are quoted from tier-B counts and are not used in the resolution rate or the recipe.
- **Out of scope.** The three filed->land cycle legs belong to git39's row; engine/bot code,
  keys, account ids and network are untouched. Fleet repo only; one new study file.

## Sources (dated; reference date 2026-12-14)

Age classes per `tools/study_freshness_check.py` (read 2026-12-14): tool sources within 60 days of
2026-12-14; method sources within 2 years; proven math any age.

| # | Source | Date | Use |
|---|---|---|---|
| S1 | This row's brief (t_261214141057b0899c): probe 2026-12-14T14:00:22Z-14:00:26Z; claimed20/todo30/blocked13; doubles list; zero-open git14,39,40; landed row ids git14 t_261214122042e5a165, git39 t_261214100748254e1e, git40 t_26121413205236d85e; scoped landed >=1749 (3 new since 14:00:16Z) | 2026-12-14 | Tier-B probe, blocked set, zero-open, landing wave |
| S2 | `studies/git40-help-escape-resolution-rate-wave12-1214.md`: probe 13:17Z, blocked13, 0/13 resolved, 5/13 routed, 14-row batch 13:06Z-13:15Z | 2026-12-14 | Prior probe, route-rate comparison |
| S3 | `studies/git14-help-escape-resolution-rate-wave8-1214.md`: probe 12:16:44Z, blocked12 (no git9), 0/12 resolved, batch 12:15:54Z-12:16:44Z | 2026-12-14 | Retention point; wave-8 blocked set |
| S4 | `tests/test_git14_blocked_plus_landed_seat_1214.py:102,122-123,157-174`: probe 09:19:06Z, claimed33/todo7/blocked11, blocked11 list, 09:16:11Z-09:16:23Z batch, git14/git16 blocked+landed, blocked stock 9->11 with no exits | 2026-12-14 | Oldest retention point; repeated-route case |
| S5 | `tests/test_git16_blocked_seat_workload_1214.py`: probe 08:34:28Z, todo10/claimed35/blocked9, F6/A3 cohorts, 0/6 fresh claimed at 95-201 s, 3/3 aged at 1168-1228 s | 2026-12-14 | Cohort bands; seat-free timing |
| S6 | `studies/git27-help-landed-recovery-1214.md`: 5/5 topic seats landed new rows 09:34:04Z-09:34:17Z and stayed in blocked11 at 09:35:45Z | 2026-12-14 | Seat-free is not row-released |
| S7 | `studies/git42-blocked-row-recovery-rate-1214.md`: recovery counted strictly by own LANDED flip; r4 0/6 censored; W11 11/11 in 1258 s; G4 READY in 4849 s, 0/1 landed by 47129 s; HELP7 0/7 by 22.9 h | 2026-12-14 | Resolution definition; historical mechanisms |
| S8 | `studies/help-release-outcomes-1210.md`: DECIDED+re-pass wave, HELP 2026-12-10T23:56:10Z -> DECIDED 00:06:55Z -> LANDED 00:17:08Z (1258 s = 645 + 613) | 2026-12-11 | Historical resolution mechanism |
| S9 | `studies/git40-help-escape-latency-1214.md`: endpoint discipline land/unblock/route; git40 route in 531 s while row stayed blocked >=485 s | 2026-12-14 | Route as false escape |
| S10 | `studies/git11-claimed-to-land-cycle-time-wave8-1214.md:139,163`: fill size = zero-open count; doubles list undefined in-clone | 2026-12-14 | Refill mechanism; doubles caveat |
| S11 | `tests/test_help_blocked_release_1210.py:139,147`: git13 claimed a new row while its prior row stayed blocked; seat-free != row-released | 2026-12-11 | Two-gauge term |
| S12 | `burst/KIT_PREAMBLE.txt:19` (H01): a READY or blocked row frees its seat, not its assignee | 2026-12-14 (read) | Rule under test |
| S13 | `burst/supervisor.py:102-106`: `notes_of` keeps `by`+note, drops the event `at` | 2026-12-14 (read) | Why hub instants are unscanned |
| S14 | `tools/study_freshness_check.py:30,73-78`: age classes (tool 60 d, method 2 y) | 2026-12-10 | Dating rules |
| S15 | `studies/git13-blocked-seat-recovery-wave14-1214.md`: wave-14 results tables carry `[TBD]` at HEAD df36bff | 2026-12-14 (read) | Why 13:45Z is not a retention point |
| S16 | `studies/git18-seat-claim-age-distribution-wave12-1214.md:149,160`: wave-12 probe claimed41/todo9/blocked12; 50-seat/62-slot capacity arithmetic | 2026-12-14 | Probe-mix context; capacity caveat |
| S17 | `git log` in this clone: commits 877bc5c (13:58:15Z), f9f7f59 (13:58:05Z), 8c6a891 (13:58:13Z), 2026-12-14 | 2026-12-14 | Tier-M commit provenance for L3 |

Proven math (flagged, not counted): flow conservation (stock changes only by entries minus exits
on that row); set intersection B15 ∩ L3 = B15 ∩ Z = {git14, git40}; set difference B15 \ Z (11
rows); median of a stated n (19649 s over 12 stamped rows); censoring as lower bound; interval
arithmetic (16876 s, 16880 s, 6218 s, 2602 s, 3616 s, 19649-19759 s, 20722-20786 s, 18948-18952 s,
2/13 = 15.4%, 5/13 = 38.5%, 11/13 = 84.6%, 1/C(13,2) = 1/78 = 1.28%).

In-threshold tally: 17 dated sources, 2026-12-10 to 2026-12-14 (all within 60 days for tool rows;
method rows within 2 years).

## CHECK

```sh
test -f studies/git14-help-escape-resolution-rate-wave15-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git14-help-escape-resolution-rate-wave15-1214.md) -ge 5 && python3 -m pytest -q
```

Freshness: `python3 tools/study_freshness_check.py studies/git14-help-escape-resolution-rate-wave15-1214.md --today 2026-12-14` (expect exit 0, no STALE line).

Scope: `git status --porcelain` shows only this study file added by this row; the pre-existing
harness `opencode.json` edit is restored to HEAD at the end and never staged.

## FILES

studies/git14-help-escape-resolution-rate-wave15-1214.md (new, this file only)
