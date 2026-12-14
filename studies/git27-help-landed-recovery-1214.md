# SL-GOAL study: git27 help-landed recovery — seats landing a new row while an older row stays HELP-blocked (fill4 cycle387)

Slug: `git27-help-landed-recovery-1214` · Seat: git27 · Row: t_261214093646f118b9 (SL-GOAL fill4 cycle387)
Study date: 2026-12-14. Censor clocks: hub probe 2026-12-14T08:34:28Z and probe 2026-12-14T09:35:45Z.
FILES: studies/git27-help-landed-recovery-1214.md (new, this file only)

## STUDY note (FIRST-GO, written before the first edit on this row)

The kit names `tools/test_study_door.py` as this note's check; it does not exist in
this checkout (measured 2026-12-14, `ls` no such file), so per the in-tree
precedent (`studies/git36-lander-sweep-share-1214.md:11-14`, 2026-12-14) the note
ships inside the deliverable and no door pass is claimed.

- **ASKS**: one dated-source study answering the git27 cycle387 allocation:
  seats landing a NEW row while an older row stays HELP-blocked
  (git27/git13/git19/git2/git10 cases) — the recovery/workload rule. Deliverable
  is this one new study file; no code, no other study touched.
- **BEST**: reuse-after-audit, gap only. The mechanism is already owned: H01
  (`burst/KIT_PREAMBLE.txt:19`, read 2026-12-14), the cohort timing at the
  2026-12-14T08:34:28Z probe (`tests/test_git16_blocked_seat_workload_1214.py:142-146,179-189`),
  the 2026-12-11 precedent (`tests/test_help_blocked_release_1210.py:139,147` via
  that carrier), and HELP durations (`tests/test_git13_help_blocked_durations_1214.py:238-287`).
  Gap owned here: nobody has joined the 09:34:04–17Z landing batch to the
  09:35:45Z blocked list — i.e. read, per seat, "landed the new row AND still
  holds the blocked row" at one probe.
- **DATA**: measured 2026-12-14 in this worktree. Tier B = brief-supplied hub
  readings (this row's brief: 09:34 batch + 09:35:45 probe; sibling briefs quoted
  in the git16/git13/git19 carriers for the 08:34 probe). Tier M/D = reflog
  epochs and row-id filed-decode recomputed 2026-12-14 with one `datetime`
  script. Hub `claimed_at` and per-row HELP `at` are unscanned: not in this clone
  (`burst/supervisor.py:102-106` `notes_of` drops the event `at`).
- **PLAN**: (1) pin the per-seat rows and windows; (2) recompute every leg from
  raw stamps (HELP→probe, probe→filed, filed→branch/commit/landed bounds);
  (3) results tables with n + rates/medians, bounds never points where the hub
  stamp is a window; (4) ranked recovery/workload recipe with deciding numbers;
  (5) limits/unscanned scope; (6) checker sub-agent runs the brief CHECK + suite.
- **DONE-10/10**: this file exists; >=5 dated citations; question, method
  (row sets + time fields, bands), results tables (n + medians/rates), ranked
  recipe with deciding numbers, limits stated; `git status` shows only this
  file; full suite green.

## Question

When a seat's row is HELP-blocked, does the seat recover — take and land other
work while the blocked row stays held — and what workload rule follows? Cases:
git27/git13/git19 (fresh HELP window 2026-12-14T08:31:07Z-08:32:53Z, then in the
batch that LANDED 2026-12-14T09:34:04Z-09:34:17Z) and git2/git10 (aged HELP
2026-12-14T08:14Z-08:15Z, holding claimed fill rows at probe, not in that batch).
Sub-questions: (a) at the closing probe, how many topic seats read
landed-new + still-blocked at once? (b) what are the recovery legs
(HELP→filed, filed→LANDED) per band? (c) does "still blocked" after landing
refute recovery, or is it the expected two-gauge reading?

Terms, as the tree defines them: a HELP-blocked row has an open HELP ask
(`studies/git16-help-escalation-threshold-1210.md:16-24`, 2026-12-10, via the
git16 carrier); "open" for a seat is `todo+claimed+running`
(`studies/git22-zero-open-seat-detector-1210.md:25`, 2026-12-10), so a blocked
row does not count as open and the seat reads zero-open while still holding it.

One-line answer: **yes — recovery is real and lands, and it does not unblock
the old row. At the 2026-12-14T09:35:45Z probe, 5/5 topic seats (git2/git10/
git13/git19/git27) still sat in the blocked11 list, while the 3 fresh seats
among them (git13/git19/git27) had landed their replacement rows 88-101 s
earlier (09:34:04Z-09:34:17Z window); the 2 aged seats (git2/git10) had claimed
other work by 08:34:28Z but are not in that landing batch (their landing leg is
unscanned). DECIDED: treat HELP-blocked as seat-free and file replacement work
at the naming probe, keep the blocked row held on its own gauge, and print both
gauges side by side — ranked recipe rule 1 below.**

## Method

Row sets (all dates 2026-12-14; B = brief hub reading, M = reflog/measured in
clone, D = `datetime`-derived interval, recomputed 2026-12-14):

- **Topic seats T** (this allocation): git27, git13, git19, git2, git10.
  - Fresh band F: git13/git19/git27 — cycle372 HELP rows
    `t_261214065626b39059` (git13, filed 06:56:26Z), `t_2612140656364f033a`
    (git19, filed 06:56:36Z), `t_26121406564998d25c` (git27, filed 06:56:49Z)
    (D from row-id stamps; `tests/test_git16_blocked_seat_workload_1214.py:144`),
    HELP window 2026-12-14T08:31:07Z-08:32:53Z (B, per-row `at` unscanned).
    Replacement rows: git13 `t_261214083501620155` filed 08:35:01Z, git19
    `t_261214083506202a44` filed 08:35:06Z, git27 `t_2612140835084c0c65` filed
    08:35:08Z (D) — all LANDED in the 09:34:04Z-09:34:17Z window (B, per-seat
    LANDED instant unscanned; legs below are bounds over that 13 s window).
  - Aged band A: git2/git10 — HELP 2026-12-14T08:14Z-08:15Z (B), "also hold
    claimed fill rows" at the 08:34:28Z probe (B;
    `tests/test_git16_blocked_seat_workload_1214.py:143,154`). Row ids of the
    HELP rows and of the claimed fill rows: unscanned. Neither seat is in the
    09:34 landing batch (B), so their filed→LANDED leg is unscanned here.
- **Control C**: git36 `t_261214080618b5b3cc` filed 08:06:18Z (D), LANDED in the
  same 09:34:04Z-09:34:17Z window (B), **not** in blocked11 at 09:35:45Z (B).
  git36's earlier cycle372 row LANDED 2026-12-14T08:04:21Z
  (`studies/git36-lander-sweep-share-1214.md:21-23,66-67`) — a different row,
  cited only to keep the two git36 landings separate. C is never pooled into
  band F medians without labelling (filed 29 min earlier than band F).
- **Cohort context**: fresh cohort F6 = git13/14/16/19/27/42 (zero-open at
  08:34:28Z, B); aged cohort A3 = git2/10/24 (claimed fill rows at 08:34:28Z, B).
  Topic T is the subset this allocation names; F6/A3 rates are quoted only where
  the carrier measured them.
- **Precedent P**: git13 zero-open yet claimed a new study row while its prior
  row stayed blocked, snapshot 2026-12-11 (n=1;
  `tests/test_help_blocked_release_1210.py:139,147`).

Time fields: HELP `at` (B, cohort windows only); probe `at` (B:
2026-12-14T08:34:28Z and 2026-12-14T09:35:45Z); filed stamp (D, row-id digits
3-14); branch/commit epochs (M, main-clone reflogs / burst refs in the git16
carrier round-2 addendum, `:209-220`); LANDED `at` (B, 13 s window only for the
09:34 batch; exact per-seat instants unscanned). Board `claimed_at` is unscanned
everywhere — "claimed" rests on tier-B probe readings, "branch created" is a
labelled dispatch proxy, never a claim stamp.

Bands (by HELP→probe elapsed): **F fresh <5 min** at 08:34:28Z (95-201 s);
**A aged 15-25 min** at 08:34:28Z (1168-1228 s); at the closing probe
2026-12-14T09:35:45Z the same seats read F 3772-3878 s and A 4845-4905 s
censored (still blocked, B+D). Censoring: a still-blocked leg is `>=` its age
at the last probe, never a duration (`studies/git8-prefill-row-outcomes-1214.md:58`,
2026-12-14, via the carriers).

## Results

### Per-seat recovery table (topic seats; all legs recomputed 2026-12-14)

| Seat (band) | Older HELP row / window (B/D) | Replacement row filed (D) | In-clone new-row legs (M) | New row LANDED (B) | filed→LANDED leg (s, D bounds) | Still in blocked list at 2026-12-14T09:35:45Z probe (B) |
|---|---|---|---|---|---|---|
| git27 (F) | `t_26121406564998d25c` filed 06:56:49Z; HELP 08:31:07Z-08:32:53Z | `t_2612140835084c0c65` 08:35:08Z (probe+40 s) | burst ref tip `2d3bbac` committer 08:45:48Z (filed+640 s) | 09:34:04Z-09:34:17Z window | 3536-3549 | yes — in blocked11 (blocked age 3772-3878 s) |
| git13 (F) | `t_261214065626b39059` filed 06:56:26Z; HELP same window | `t_261214083501620155` 08:35:01Z (probe+33 s) | branch leg in fill batch, lags 180-224 s set (seat unmapped, see limits) | same window | 3543-3556 | yes — in blocked11 |
| git19 (F) | `t_2612140656364f033a` filed 06:56:36Z; HELP same window | `t_261214083506202a44` 08:35:06Z (probe+38 s) | commits 08:43:01Z (filed+475 s) and `3a5feb06` 09:02:39Z (filed+1653 s) | same window | 3538-3551 | yes — in blocked11 |
| git2 (A) | HELP 08:14Z-08:15Z; row id unscanned | claimed fill row held at 08:34:28Z probe (B; id/filed unscanned) | unscanned | not in 09:34 batch (B) | unscanned | yes — in blocked11 (blocked age 4845-4905 s) |
| git10 (A) | HELP same window; row id unscanned | claimed fill row held at 08:34:28Z probe (B) | unscanned | not in 09:34 batch (B) | unscanned | yes — in blocked11 |
| git36 (C, control) | no HELP hold in either brief | `t_261214080618b5b3cc` 08:06:18Z | unscanned here | same window | 5266-5279 | no — not in blocked11; zero-open (excl.) |

Per-seat LANDED instants inside the 13 s window are unscanned (B): the legs
above are bounds, and no per-seat ordering is claimed from them. git19's last
commit → LANDED window is 1885-1898 s and git27's ref tip → window is
2896-2909 s (D) — commit-to-sweep wait dominates both, as in
`studies/git36-lander-sweep-share-1214.md:135-139` (2026-12-14).

### Cohort rates and medians (n stated on every number)

| Band / cohort | n | HELP→08:34:28Z probe elapsed (s) | Holds other work at 08:34:28Z probe (B) | Lands new row 09:34:04-17Z (B) | Still blocked at 09:35:45Z probe (B) | Median probe→filed (s) | Median filed→LANDED (s, D bounds) |
|---|---:|---|---|---|---|---|---|
| F topic (git13/19/27) | 3 | 95-201 | 0/3 (zero-open cohort F6 0/6) | 3/3 | 3/3 | — (per-seat 33/38/40) | 3544.5 (bounds 3536-3556; midpoints 3542.5/3544.5/3549.5) |
| F6 full fresh (git13/14/16/19/27/42) | 6 | 95-201 | 0/6 | unscanned per-seat here (batch includes F-topic 3) | 6/6 in blocked11 list | 36 (n=5: 33/34/36/38/40, M/D) | unscanned for git14/16/42 |
| A topic (git2/10) | 2 | 1168-1228 | 2/2 claimed (A3 3/3 incl. git24) | 0/2 in batch | 2/2 | unscanned | unscanned |
| C control (git36) | 1 | n/a | n/a | 1/1 | 0/1 | n/a | 5272.5 midpoint (5266-5279) |
| P precedent (git13, 2026-12-11) | 1 | unscanned | claimed new row while prior blocked | claimed by snapshot | prior row still blocked at snapshot | unscanned | unscanned |

Deciding numbers (all recomputed 2026-12-14):

- **Landed-and-still-blocked is the modal reading, not a contradiction.**
  3/3 fresh topic seats landed their replacement row inside 09:34:04Z-09:34:17Z
  and still read blocked at 09:35:45Z (88-101 s after the window) — 5/5 topic
  seats overall. The blocked gauge did not move when the seat gauge did, exactly
  the two-gauge split of `tests/test_help_blocked_release_1210.py:147`
  (2026-12-11): seat-free ≠ row-released.
- **The old rows did not age out during recovery.** Fresh HELP age at the
  closing probe is 3772-3878 s, aged 4845-4905 s, all censored (lower bounds).
  Recovery (filed→LANDED 3536-3556 s, band F) runs *inside* the HELP wait, not
  after it: HELP-window-start→LANDED is 3777 s for band F, of which the seat's
  own filed→LANDED leg is 3536-3549 s.
- **Filing is probe-driven, recovery is seat-driven.** Probe→filed median 36 s
  (n=5, 33-40 s) after the 08:34:28Z probe named the zero-open seats; the
  landed legs then take ~3545 s (band F median of bounds) regardless of the
  old row. Aged seats show the same shape read later: 3/3 claimed at
  1168-1228 s elapsed vs fresh 0/6 at 95-201 s — elapsed time against a
  763.5 s pickup median (cycle372, n=4), not a different seat state
  (`tests/test_git16_blocked_seat_workload_1214.py:186-189`).
- **Blocked stock grew by addition, not by recovery failure.** Blocked share
  9/54 = 16.7% at 08:34:28Z (todo10 claimed35 blocked9, B via carrier) vs
  11/67 = 16.4% at 09:35:45Z (claimed44 todo12 blocked11, B this brief); the
  blocked11 list retains all 9 earlier seats (F6+A3) and adds git21/git40 (D
  set difference of the two B lists). Seats landing new rows did not shrink
  the blocked list — they were never going to (F4 above).

## Findings

F1. **A HELP-blocked seat recovers by claiming new work, and the new work lands
while the HELP row stays held.** git13/git19/git27: filed 08:35:01Z-08:35:08Z,
LANDED 09:34:04Z-09:34:17Z, still blocked11 at 09:35:45Z (B/D, 2026-12-14).
git2/git10 recovered to *claimed* by 08:34:28Z (B, A3 3/3); their landing is
not in the 09:34 batch and is unscanned — claimed ≠ landed, stated, not pooled.

F2. **"Still blocked after landing" refutes nothing.** It is the expected
reading when seat gauge and row gauge are printed apart (2026-12-11 precedent,
n=1; 2026-12-14 topic n=5 still-blocked of 5). A report reading "landed, so the
HELP is handled" conflates the gauges — the same trap named at
`tests/test_help_blocked_release_1210.py:147` (2026-12-11).

F3. **Recovery latency is filed→LANDED ~3.5k s (band F), not HELP-bound.**
Median of bounds 3544.5 s (n=3, range of bounds 3536-3556 s); control git36
5272.5 s midpoint (n=1, filed 08:06:18Z) shows the same sweep window lands
rows filed 29 min apart, so filed→LANDED here mostly measures wait-to-sweep
(commit→hub gaps 1885-2909 s for git19/git27, D). Do not quote it as seat speed.

F4. **Workload capacity is the zero-open gauge, never the blocked count.**
At both probes the filing engine named zero-open seats and filed within
33-40 s (median 36 s, n=5); the blocked list (9 → 11) is a held-row stock on
its own notes. Counting blocked rows as seat workload would have idled
6 zero-open seats at 08:34:28Z and 4 seats (git13/19/27/36 zero-open excl.)
at 09:35:45Z that in fact landed work in between.

## Ranked recipe: the recovery/workload rule (scored; winner named)

Weights: seat utilisation 0.35, gauge correctness 0.25, measurability 0.20,
cost/safety 0.20. Scores 1-5.

| Rank | Rule | Util. | Gauge | Meas. | Cost | Weighted |
|---|---|---|---|---|---|---|
| 1 (WINNER) | **Two-gauge recovery: HELP-blocked = seat-free. At the probe that names a zero-open seat, file replacement work in the same wake; keep the blocked row held on its own notes; print seat gauge and blocked gauge side by side with HELP age censored (`>=`).** Deciding numbers: fresh topic 3/3 landed new rows 09:34:04-17Z while 5/5 topic seats stayed blocked11 at 09:35:45Z (B, 2026-12-14); aged 3/3 claimed at 1168-1228 s (B); probe→filed median 36 s (n=5). | 5 | 5 | 4 | 4 | **4.60** |
| 2 | **Measure-only: per-seat HELP→next-filed→LANDED clocks with censoring at each probe, bands by elapsed; file nothing extra.** Correct clocks, leaves seats idle. Adopted as rule 1's instrumentation, never instead of it. | 3 | 5 | 5 | 3 | **3.90** |
| 3 (REJECTED) | **Wait for the HELP answer / old-row exit before giving the seat other work.** Against: band F would idle 3772-3878 s (censored age at 09:35:45Z) and counting; aged seats already held claimed work at 3/3 while blocked (B, 08:34:28Z); contradicts H01 (`burst/KIT_PREAMBLE.txt:19`). | 1 | 3 | 2 | 5 | **2.50** |
| 4 (REJECTED) | **Auto-release/reassign the blocked row when its seat lands new work, or count it handled.** Against: 5/5 topic seats still blocked 88-101 s after the landing window (B/D); flow conservation — a blocked row exits only on a release event on that row itself (2026-12-11 precedent). | 4 | 1 | 2 | 2 | **2.45** |

Winner: rule 1. It is the only rule consistent with all three dated readings:
0/6 fresh claimed at 95-201 s and 3/3 aged claimed at 1168-1228 s at
08:34:28Z (elapsed, not sealing), 3/3 fresh landed by 09:34:04-17Z, and 5/5
topic seats still blocked at 09:35:45Z (seat-free ≠ row-released). DECIDED:
rule 1, with rule 2's clocks as its instrumentation step.

Measurable check for the winner (next probe): for every HELP-held seat print
HELP `at`, next-row filed `at`, board `claimed_at` (or worktree-created proxy,
labelled), LANDED `at`, and still-blocked y/n, in elapsed bands (<5 min,
5-15 min, >15 min). Rule 1 predicts: seats past 15 min HELP age hold or land
other work whenever claimable rows exist (aged band: 3/3 claimed at
1168-1228 s on 2026-12-14; fresh band may still read zero-open at <5 min
without refuting it, 0/6 at 95-201 s). Two falsifiers: (a) a seat with HELP
age >1228 s, claimable rows on the board, and no other row at two consecutive
probes — investigate as a dead seat (kit S06), not a blocked-seat rule;
(b) git2/git10's claimed rows never appearing LANDED by the next cycle probe —
recovery then holds only to *claimed* for the aged band and rule 1's landing
claim must be downgraded for band A.

## Limits / unscanned scope

- **Hub fields unscanned.** Per-row HELP `at`/ground, board `claimed_at`, and
  per-seat LANDED instants inside the 09:34:04Z-09:34:17Z window are hub-side
  and not in this clone (`burst/supervisor.py:102-106` drops note `at`;
  `.superleader/` board DB is gitignored/absent, read 2026-12-14). All
  09:34-batch legs are therefore 13 s bounds (tier B+D), never points, and no
  per-seat landing order is claimed.
- **Aged-band landing unscanned.** git2/git10 HELP row ids, claimed-row ids,
  and any later landing of those rows are not in this clone and not in the
  09:34 batch (B): band A recovery is evidenced to *claimed* (3/3 at
  08:34:28Z, B), not to LANDED. F1 states this split rather than pooling it.
- **Seat mapping of the fill batch is partial.** In-clone branch legs
  (180-224 s, n=4) exist for the 08:35 batch but seat attribution is verified
  in-clone only where a carrier names it (git27 ref tip, git19 commits, git16
  in the sibling carrier); git13's branch leg is inside the batch range,
  unmapped. Medians are stated with their verified n.
- **Small n, one morning.** Topic n=5 (F=3, A=2), control n=1, precedent n=1
  (2026-12-11). Rates are probe-instant readings of 2026-12-14, not fleet
  constants; seat states between probes are invisible.
- **Filed stamps decoded (D)** from row-id digits, consistent with reflog
  ordering on 2026-12-14, but the authoritative `created_at` is board-side.
- Fleet repo only; one new study file; no engine/bot code, keys or account ids.

## Sources (dated; reference date 2026-12-14)

Age classes per `tools/study_freshness_check.py` (read 2026-12-14): tool
sources within 60 days of 2026-12-14; method sources within 2 years; proven
math flagged and excluded.

| # | Source | Date | Use |
|---|---|---|---|
| S1 | This row's brief (t_261214093646f118b9): 09:34:04-17Z LANDED batch git36 `t_261214080618b5b3cc`, git27 `t_2612140835084c0c65`, git19 `t_261214083506202a44`, git13 `t_261214083501620155`; probe 2026-12-14T09:35:45Z claimed44 todo12 blocked11 (git2,10,13,14,16,19,21,24,27,40,42), zero-open excl. git13/19/27/36 | 2026-12-14 | Tier-B landing batch + closing probe |
| S2 | `tests/test_git16_blocked_seat_workload_1214.py:142-146,153-157,179-189,209-220` — probe 2026-12-14T08:34:28Z (todo10 claimed35 blocked9), cohorts F6/A3, filed→branch medians 191.5/763.5 s, git27 tip `2d3bbac` 08:45:48Z, git19 second commit `3a5feb06` 09:02:39Z | 2026-12-14 | Tier-B/M 08:34 cohorts + new-row legs |
| S3 | `tests/test_git13_help_blocked_durations_1214.py:135-140,262-263,281-283` — R4 HELP window 08:31:07Z-08:32:53Z, aged 08:14-08:15Z, censored ages at probe | 2026-12-14 | HELP windows, censoring |
| S4 | `tests/test_git19_help_note_taxonomy_wave2_1214.py:90-91` — R4-6 row ids, E3 aged cohort git2/git10/git24 separate, never pooled | 2026-12-14 | Row sets F/A |
| S5 | `studies/git36-lander-sweep-share-1214.md:3-5,21-23,64-70,135-139` — git36 row `t_261214080618b5b3cc`, earlier LANDED 08:04:21Z, probe 08:05:43Z, commit→hub gaps | 2026-12-14 | Control C, sweep-wait reading |
| S6 | `tests/test_help_blocked_release_1210.py:123,139,147,165` (via S2) — git13 claimed new row while prior stayed blocked; "seat-free ≠ row-released" | 2026-12-11 | Precedent P, two-gauge term |
| S7 | `burst/KIT_PREAMBLE.txt:19` — H01: "a READY or blocked row frees its seat, not its assignee" | 2026-12-14 (read) | Rule under test |
| S8 | `burst/supervisor.py:102-106` — `notes_of` keeps `by`+note, drops event `at` | 2026-12-14 (read) | Why hub instants are unscanned |
| S9 | `studies/git22-zero-open-seat-detector-1210.md:25,44` + `studies/blocked-to-todo-migration-1210.md:59-73` (via S2) — open = todo+claimed+running; status vs decisive-note gauges | 2026-12-10 / 2026-12-11 | Gauge definitions |

Proven math (flagged, not counted): flow conservation (a stock changes only
by entries minus exits on that row); ordinary median of a stated n; set
difference of the two blocked lists ({git21, git40} added, none removed).

In-threshold tally: 9 dated rows, 2026-12-10 to 2026-12-14 (all within 60 days
for tool rows; method rows within 2 years).

## CHECK

`test -f studies/git27-help-landed-recovery-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git27-help-landed-recovery-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git27-help-landed-recovery-1214.md --today 2026-12-14` (expect exit 0, no STALE line).

Scope: `git status --porcelain` shows only this study file added by this row
(the harness `opencode.json` edit is restored, never staged).

## FILES

studies/git27-help-landed-recovery-1214.md (new, this file only)
