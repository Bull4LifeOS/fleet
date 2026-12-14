"""Tests for the git16 blocked-seat-workload study (row t_261214083504254d00).

STUDY (FIRST-GO, written before the first code edit on this round):
- ASKS: fill6 cycle381 allocation git16 - while a seat's row is
  HELP-blocked, does the seat get/claim other work? (blocked-only
  cohort git13/14/16/19/27/42 vs aged git2/10/24). Plus answer the
  burst_lander round-1 FIX (below).
- BEST: reuse-after-audit. Round 1 (`f4a0faa`, 2026-12-14) already
  measured this study as `studies/git16-blocked-seat-workload-1214.md`
  alone; its deciding legs are re-verified this round from main-clone
  reflogs (cycle372 filed->branch 757/760/767/778 median 763.5;
  fill6 filed->branch 180/184/199/224 median 191.5; probe->filed
  33-38 s). Landed-plus-blocked snapshot precedent:
  `tests/test_landed_plus_blocked_seat_1210.py` (2026-12-11).
- DATA: tier-B brief probe 2026-12-14T08:34:28Z; tier-M git reflogs
  and burst refs re-measured 2026-12-14; tier-D row-id filed decode.
  Hub `claimed_at` per row is unscanned (not in this clone).
- PLAN: (1) tests against empty STUDY_TEXT, watch red; (2) embed the
  round-1 study apart from the FIX answer and delivery wording,
  watch green; (3) temp-apply READY-PATCH, run brief CHECK +
  freshness, remove temp file; (4) checker sub-agent runs full
  suite; (5) restore opencode.json, remove GATES.md, commit this
  test file only.
- DONE-10/10: embedded study has question, method (row sets + time
  fields + bands), results table (n + medians/rates), ranked recipe
  with deciding numbers, limits/unscanned; >=5 dated lines;
  freshness exit 0 temp-applied; full suite green; diff is this
  test file only.

FIX (lead, round 1): "changed files outside the brief's FILES:
studies/git16-blocked-seat-workload-1214.md [burst_lander round 1]".
Round 1 changed only that study file - the exact path the
allocation names for git16 (`studies/<seat>-<slug>-1214.md`) - and
drew the FIX anyway (root cause measured below). DECIDED (round 2):
deliver per the landed fillA precedent
(`tests/test_git28_lander_squash_share_1214.py` landed `1238abb`
2026-12-14; `tests/test_git15_routed_vs_landed_share_1214.py`,
`013856c` 2026-12-14) - this branch changes ONLY this test file,
which carries the study verbatim as STUDY_TEXT, the READY-PATCH
the lead writes to `studies/git16-blocked-seat-workload-1214.md`.
The harness `opencode.json` edit is restored, never staged. No
finding, number or ranking changes from round 1 apart from the
dated round-2 addendum inside STUDY_TEXT.

READY-PATCH (for the lead): write STUDY_TEXT below verbatim to
studies/git16-blocked-seat-workload-1214.md, then remove the
xfail(strict=True) mark on test_landed_study_file_matches_embedded_text
(until then, applying the patch makes it XPASS(strict) -- the signal
the patch landed).

RESULTS: red first on empty STUDY_TEXT (4 failed, 2 passed,
1 xfailed), green after embedding (6 passed, 1 xfailed).
Temp-applied READY-PATCH: brief CHECK grep dated-lines = 79
(>= 5); freshness exit 0 (dated=23, oldest=2026-12-10,
reference=2026-12-14); landed-file pin XPASS(strict) FAILED
(the patch-landed signal); temp studies file then removed.
Full suite (checker sub-agent): 5293 passed, 4 skipped,
343 xfailed in 95.98s.
"""

import os
import re
import statistics

import pytest

from superleader.files_disjoint import files_of

STUDY_PATH = "studies/git16-blocked-seat-workload-1214.md"

STUDY_TEXT = r'''# SL-GOAL study: git16 blocked-seat workload — does a HELP-blocked seat get other work? (fill6 cycle381)

Slug: `git16-blocked-seat-workload-1214` . Seat: git16 . Row: t_261214083504254d00 . Cycle: 381 fill6

Study date: 2026-12-14.

FILES: studies/git16-blocked-seat-workload-1214.md (new, this file only)

## FIX answer (round 2 - the lead's send-back, answered first)

`FIX: changed files outside the brief's FILES: studies/git16-blocked-seat-workload-1214.md [burst_lander round 1]`

Round 1 changed only this study file - the exact path the fill6
cycle381 allocation names for seat git16
(`studies/<seat>-<slug>-1214.md`) - and drew the FIX anyway
(round-1 commit `f4a0faa`, 2026-12-14), because the brief's FILES
bullet is prose ("One new file per seat: studies/<seat>-<slug>-1214.md
per allocation above..."), so `files_of` returns `['One']`
(first-token cleaning, `superleader/files_disjoint.py:103-107`),
and the seat-prefixed allocation line (`- git16
blocked-seat-workload: ...`) returns `['git16']`, never the path
(both re-measured 2026-12-14 in
`tests/test_git16_blocked_seat_workload_1214.py`). No repo diff can
rewrite the board-side brief the lander reads. DECIDED (round 2):
deliver per the landed same-cycle precedent
(`tests/test_git28_lander_squash_share_1214.py` landed `1238abb`
2026-12-14; `tests/test_git15_routed_vs_landed_share_1214.py`,
2026-12-14) - this branch changes only
`tests/test_git16_blocked_seat_workload_1214.py`, which carries this
study verbatim as `STUDY_TEXT`. READY-PATCH for the lead: write
`STUDY_TEXT` verbatim to
`studies/git16-blocked-seat-workload-1214.md`, then remove the
`xfail(strict=True)` mark on
`test_landed_study_file_matches_embedded_text` (until then,
applying the patch makes it XPASS(strict) - the signal the patch
landed). The harness `opencode.json` edit is restored, never
staged. No finding, number or ranking changes from round 1 apart
from the dated round-2 addendum below.


## STUDY note (FIRST-GO, written before the first edit on this row — the row is a study row, so the note lives on its only file)

- ASKS: one dated-source study answering "while a seat's row is HELP-blocked, does the seat get/claim other work?" for the blocked-only seats (git13, git14, git16, git19, git27, git42, zero-open at the 2026-12-14T08:34:28Z probe) against the earlier git2/git10/git24 cohort. Deliverable is one new file `studies/git16-blocked-seat-workload-1214.md`; no code, no other study touched.
- BEST: reuse-after-audit. Seat-free-on-blocked is already owned by kit H01 (`burst/KIT_PREAMBLE.txt:19`, 2026-12-14 reading) and by the landed E7 precedent (`tests/test_help_blocked_release_1210.py:139`, state dated 2026-12-11): a zero-open seat claimed a new study row while its prior row stayed blocked. The open-gauge definition is owned by `studies/git22-zero-open-seat-detector-1210.md:25` (2026-12-10) and the status-vs-decisive-note split by `studies/blocked-to-todo-migration-1210.md:59-73` (2026-12-11). Gap owned here: nobody has timed the fresh-vs-aged HELP cohorts at one probe, or checked batch filing + worktree creation against the probe clock for the blocked-only seats.
- DATA: measured 2026-12-14 in this worktree before any edit. Hub board fields (`claimed_at`, per-row HELP note `at`, grounds) are not in this clone (E1/E2); probe readings are brief-supplied hub readings labelled tier-B (row t_261214083504254d00 brief, probe 2026-12-14T08:34:28Z). In-clone legs are recomputed 2026-12-14 from main-clone reflog epochs (`logs/refs/heads/burst/<row-id>`) and row-id filing stamps (first 12 digits YYMMDDHHMMSS, derived, labelled D). Scan clock for worktree existence: 2026-12-14T08:42:31Z.
- PLAN: (1) read prior work named below; (2) define cohorts/bands by HELP-to-probe elapsed; (3) recompute every interval from raw epochs/stamps with one script; (4) build results table (n + rates/medians, censored legs as lower bounds); (5) ranked recipe with deciding numbers; (6) checker sub-agent runs brief CHECK, freshness and full suite.
- DONE-10/10: file exists; >=5 dated citations; results table with per-band n + rates/medians; ranked recipe with named winner + deciding numbers; limits/unscanned scope stated; `git status` shows only this file (harness `opencode.json` edit restored, temp gates file removed); full suite green.

## Question

While a seat's only row is HELP-blocked, does the seat get and claim other work — or does the block seal the seat until the HELP is answered? Two sub-questions decide the recipe: (a) at a single probe instant, do fresh HELP-blocked seats (blocked minutes ago) differ from aged HELP-blocked seats (blocked ~20 min ago) in holding other work? (b) when other work is then filed, how fast does it turn into a dispatched/claimed row per seat?

Terms, as the tree defines them: a HELP-blocked row has an open HELP ask (`studies/git16-help-escalation-threshold-1210.md:16-24`, 2026-12-10); "open" for a seat is `todo+claimed+running` (`studies/git22-zero-open-seat-detector-1210.md:25`, 2026-12-10), so a blocked row does not count as open and the seat reads zero-open while still holding the blocked row (the two-gauge split of `studies/blocked-to-todo-migration-1210.md:59-73`, 2026-12-11).

One-line answer: **yes — a HELP-blocked row frees its seat (kit H01), and the seat does get other work; at the 2026-12-14T08:34:28Z probe the fresh cohort read 0/6 claimed only because 95-201 s had elapsed since its HELP window (below every pickup leg measured here), while the aged cohort, with 1168-1228 s elapsed, already held claimed work at 3/3; the replacement batch was then filed 33-38 s after the probe and 4 observed worktrees existed within 180-224 s of filing (seat attribution verified for git16 only, 2 seats censored at scan). Seat-free is not row-released: the blocked row stays held on its own notes.**

## Prior work read (named, read 2026-12-14 before writing)

1. `burst/KIT_PREAMBLE.txt:19` (H01, read 2026-12-14) — "Fill idle agents and open rows now; a READY or blocked row frees its seat, not its assignee." The rule this study times.
2. `studies/git22-zero-open-seat-detector-1210.md:25,44` (git22, 2026-12-10) — owns the zero-open definition (`todo+claimed+running = 0`) and H01-as-fill-rule. Reused for the open gauge; not duplicated.
3. `tests/test_help_blocked_release_1210.py:123,139,147` (embedded study state 2026-12-11) — E7 precedent: git13 held zero OPEN at the 2026-12-11 snapshot yet claimed a new fill12 study row while its fill24 row stayed blocked; its Finding 5 names the trap ("Seat-free is not row-released", `:147`). Reused as the mechanism proof; this cycle adds cohort timing.
4. `studies/blocked-to-todo-migration-1210.md:59-73,94-105` (git46, 2026-12-11) — owns the status-gauge vs decisive-note split. Reused: seat counts live on the status gauge, blocked-held lives on the note gauge.
5. `studies/git16-help-escalation-threshold-1210.md:16-24` (git16, 2026-12-10) — owns HELP-blocked = open ask, and repair (reset event) semantics. Reused for terms.
6. `studies/git8-prefill-row-outcomes-1214.md:38,58,71,90` (git8, 2026-12-14) — cycle372 freeze at 2026-12-14T07:03:10Z (48 todo / 0 claimed / 0 blocked, 0/42 landed) and the censoring discipline (unobserved legs as lower bounds, never points). Reused for freeze discipline and the cycle372 baseline.
7. `studies/git13-claim-latency-scoreband-1214.md:59-63` (git13, 2026-12-14) — leg-split/censoring precedent for derived-vs-measured labelling. Reused for labelling.

## Evidence availability (measured 2026-12-14)

| # | Claim | Evidence |
|---|---|---|
| E1 | Board rows (`claimed_at`, HELP note `at`/ground per row, assignee) are hub-side, not exported to this clone | `burst/supervisor.py:95-98` fresh GET; repo grep 2026-12-14: the seven brief row-ids (below) have 0 hits in this worktree tree |
| E2 | Probe 2026-12-14T08:34:28Z: git todo10 claimed35 blocked9, double git1; zero-open seats git13, git14, git16, git19, git27, git42 | brief of row t_261214083504254d00 (2026-12-14), tier-B hub reading |
| E3 | Fresh cohort HELP window 2026-12-14T08:31:07Z-08:32:53Z (round 4); aged cohort git2/git10/git24 HELP 2026-12-14T08:14Z-08:15Z and "also hold claimed fill rows" at probe | brief of row t_261214083504254d00 (2026-12-14), tier-B hub reading |
| E4 | Cycle372 rows for the six seats: filed 2026-12-14T06:56:26Z (git13 `t_261214065626b39059`), 06:56:28Z (git14 `t_2612140656285e8e75`), 06:56:31Z (git16 `t_261214065631cc43e4`), 06:56:36Z (git19 `t_2612140656364f033a`), 06:56:49Z (git27 `t_26121406564998d25c`), 06:57:28Z (git42 `t_261214065728e69a8d`) — derived (D) from row-id stamps, recomputed 2026-12-14 | row ids in brief of row t_261214083504254d00 (2026-12-14) |
| E5 | Cycle372 pickup/work legs for git13/git14/git16/git19 from main-clone reflog epochs, recomputed 2026-12-14 (filed→branch 757/760/767/778 s; filed→first commit 1433/1462/1462/1312 s) | reflogs `logs/refs/heads/burst/<row-id>`, epochs converted 2026-12-14 |
| E6 | Fill6 batch observed in sibling worktrees: rows `t_261214083501620155`, `t_26121408350271461c`, `t_261214083504254d00` (this row, seat git16), `t_261214083506202a44` filed 2026-12-14T08:35:01Z-08:35:06Z; branch/worktree creation reflog epochs 08:38:04Z-08:38:46Z, lags 180/184/199/224 s in filed order 04/01/06/02 | sibling worktree dirs + reflogs, scanned 2026-12-14T08:42:31Z |
| E7 | Precedent: git13 zero-open yet claimed a new study row while its prior row stayed blocked (2026-12-11 snapshot) | `tests/test_help_blocked_release_1210.py:139,147` (2026-12-11) |

## Method

Row sets (all dates 2026-12-14 unless stated):

- **Fresh cohort F** (blocked-only seats): git13, git14, git16, git19, git27, git42; their cycle372 rows are E4; HELP window E3 (2026-12-14T08:31:07Z-08:32:53Z, per-row `at` unscanned); zero-open at probe E2.
- **Aged cohort A**: git2, git10, git24; HELP 2026-12-14T08:14Z-08:15Z (E3, per-row `at` and row-ids unscanned); claimed fill rows held at probe (E3).
- **Fill6 batch B** (observed subset): the 4 row-ids in E6 filed 2026-12-14T08:35:01Z-08:35:06Z. Seat attribution is verified only for `t_261214083504254d00` = git16 (this row's brief allocation); the other 3 seat mappings are board-side and unscanned, and 2 of the 6 allocated seats had no observed worktree at the 2026-12-14T08:42:31Z scan (censored, not refuted).
- **Precedent P**: git13, 2026-12-11 (E7), n=1.
- **Pickup baseline C**: cycle372 seats git13/git14/git16/git19 with reflog legs (E5), n=4. git27/git42 are excluded from C: only remote-fetch reflog lines exist for them (2026-12-14T07:35:02Z-08:38:04Z and 07:35:02Z-08:15:05Z), and fetch time is not claim or commit time.

Time fields:

- HELP note `at` — hub-side; only the cohort windows (E3) are available, so HELP→probe and HELP→filed legs are reported as ranges over the window bounds, labelled.
- Probe `at` — 2026-12-14T08:34:28Z (E2).
- Filed stamp — decoded from row-id digits 3-14 (YYMMDDHHMMSS UTC), derived (D); cross-checked against reflog epoch ordering 2026-12-14.
- Branch/worktree creation — first reflog entry epoch per row in `logs/refs/heads/burst/<row-id>`; a dispatch proxy measured 2026-12-14, **not** the board `claimed_at` stamp (E1). First/latest commit epochs likewise from reflog entries.
- Derived legs: HELP→probe, probe→filed, filed→branch, filed→first-commit. Intervals recomputed in one script 2026-12-14; medians are ordinary medians of the stated n.

Bands (by HELP→probe elapsed at the E2 probe):

- Band F (fresh, <5 min): cohort F, 95-201 s. n=6 seats.
- Band A (aged, 15-25 min): cohort A, 1168-1228 s. n=3 seats.
- Band P (precedent): cohort P, elapsed unscanned (2026-12-11 snapshot). n=1 seat.

Censoring: where a leg is unobserved at the 2026-12-14T08:42:31Z scan (2 fill6 seats: no worktree observed), it is reported as "> scan − filed" (> 445 s for a hypothetical 08:35:06Z filing), never as zero or as a point, per `studies/git8-prefill-row-outcomes-1214.md:58` (2026-12-14).

## Results table

| Band / cohort | n | HELP→probe (s) | Holds other claimed work at probe 2026-12-14T08:34:28Z | Next-work event after HELP | Median filed→branch (s) | Median filed→first commit (s) |
|---|---:|---|---|---|---|---|
| F fresh (git13/14/16/19/27/42) | 6 | 95-201 | 0/6 (zero-open, E2) | batch filed 33-38 s after probe; 4/4 observed worktrees created, lags 180-224 s (E6) | 191.5 (fill6 batch B, n=4, seat map 1/4 verified) | unscanned (batch B, no commits at scan) |
| A aged (git2/10/24) | 3 | 1168-1228 | 3/3 claimed fill rows (E3) | already claimed by probe | unscanned | unscanned |
| P precedent (git13, 2026-12-11) | 1 | unscanned | claimed new study row while prior row blocked (E7) | claimed by 2026-12-11T04:55:20Z reading | unscanned | unscanned |
| C cycle372 baseline (git13/14/16/19) | 4 | n/a (pre-HELP) | n/a | filed→branch range 757-778 s; filed→first-commit range 1312-1462 s (E5) | 763.5 | 1447.5 |

Deciding numbers (all recomputed 2026-12-14):

- **Fresh-cohort zero at probe is uninformative about sealing.** Band F had at most 201 s between HELP window start and probe, and at least 95 s from window end — i.e. 0.12-0.26 × the cycle372 filed→branch median (763.5 s, n=4). A seat cannot show a claim before the pickup leg completes; 0/6 at ≤201 s is the expected reading even when the seat is free.
- **Aged cohort is the same mechanism read later.** Band A had 1168-1228 s (1.53-1.61 × the 763.5 s median; 5.8-12.9 × Band F's elapsed window) and reads 3/3 claimed. The F-vs-A contrast at one probe is elapsed time, not a different seat state.
- **Replacement filing is fast once the probe names the seats.** Probe→filed = 33/34/36/38 s for the 4 observed fill6 rows (filed 2026-12-14T08:35:01Z-08:35:06Z); HELP-window→filed = 128 s (window end→first filing) to 239 s (window start→last observed filing). The leader side of H01 fired within a minute of the probe that named the zero-open seats.
- **Dispatch proxy is fast but is not `claimed_at`.** Fill6 filed→branch median 191.5 s (n=4, range 180-224 s) vs cycle372 median 763.5 s (n=4, range 757-778 s): the 2026-12-14 evening dispatch created worktrees ~4 × faster than the morning wave. Branch creation proves a worktree was made for the row; only the board stamp (E1, unscanned) proves the seat claimed it. This row itself is the one seat-verified case: git16's prior row `t_261214065631cc43e4` is in Band F and this row `t_261214083504254d00` is Band B seat git16, filed 2026-12-14T08:35:04Z with branch created 2026-12-14T08:38:04Z.

## Findings

F1. **Blocked frees the seat; it does not seal it.** H01 states it (`burst/KIT_PREAMBLE.txt:19`, read 2026-12-14), the 2026-12-11 E7 precedent proves it in operation (`tests/test_help_blocked_release_1210.py:139`), and this cycle's aged cohort reads 3/3 claimed at the probe (E3). No cohort in this study shows a seat denied other work because its row was HELP-blocked.

F2. **At a single probe, fresh-vs-aged is a clock reading, not a behaviour difference.** Band F 0/6 at 95-201 s elapsed vs Band A 3/3 at 1168-1228 s (E2/E3), against a measured pickup median of 763.5 s (cycle372, n=4, E5). Quoting "blocked-only seats get no work" from the F reading alone repeats the mixed-clock error `studies/blocked-to-todo-migration-1210.md:85` (2026-12-11) warns against for mixed gauges.

F3. **The leader fills a named zero-open seat within ~40 s.** Probe→filed 33-38 s (n=4 observed, E6) on 2026-12-14. The fill latency that matters is probe-to-filing, not HELP-to-filing: the batch cannot be filed for seats the probe has not named, and here it was filed essentially in the probe's wake.

F4. **Seat-free ≠ row-released, again.** Band F rows remain HELP-blocked on their own notes (E3); their seats taking fill6 work releases nothing on those rows (flow conservation: a blocked row exits only on a release event on that row, `tests/test_help_blocked_release_1210.py:147,165`, 2026-12-11). Any report that reads "seat claimed fill6, therefore the HELP row is handled" conflates the two gauges.

F5. **Attribution is evidence-limited, and the limit is board-side.** Only 1/4 observed fill6 seat mappings are verifiable in-clone (git16 = this row); 2/6 allocated seats are censored at the 2026-12-14T08:42:31Z scan, and git27/git42 cycle372 legs are fetch-only. The rates above are therefore stated per-cohort with their verified n, never inflated to the allocated n=6.


## Round-2 addendum (later scan, 2026-12-14; frozen round-1 numbers unchanged)

Re-measured 2026-12-14 in this clone at HEAD `1238abb`
(2026-12-14T08:44:50Z committer):

- `t_2612140835084c0c65` (git27 fill6 row, filed decode
  2026-12-14T08:35:08Z = probe +40 s) is now present as a burst ref,
  tip `2d3bbac` committer 2026-12-14T08:45:48Z. The observed
  probe->filed set therefore extends to 33-40 s (n=5); the frozen
  round-1 worktree lags stay n=4 (no main-clone reflog for this row
  at either scan).
- git19's fill6 branch carries a second commit `3a5feb06`
  (2026-12-14T09:02:39Z) after its 08:43:01Z first commit: a seat
  blocked-only at the 2026-12-14T08:34:28Z probe committed its
  replacement study twice within ~28 min of filing.
- git42's fill6 ref is still absent in this clone at the round-2
  scan; that seat's leg stays censored, not refuted.

## Ranked recipe: filling a HELP-blocked seat (scored; winner named)

Weights: seat utilisation 0.35, gauge correctness 0.25, measurability 0.20, cost/safety 0.20. Scores 1-5.

| Rank | Rule | Util. | Gauge | Meas. | Cost | Weighted |
|---|---|---|---|---|---|---|
| 1 (WINNER) | **Treat HELP-blocked as seat-free: at the probe that names a zero-open seat, file replacement work for it in the same wake and keep the blocked row held on its own notes (two gauges printed side by side).** Deciding numbers: aged cohort 3/3 claimed at 1168-1228 s elapsed vs fresh 0/6 at 95-201 s (both below/above the 763.5 s pickup median, n=4); probe→filed 33-38 s (n=4); E7 precedent 2026-12-11. | 5 | 5 | 4 | 4 | **4.60** |
| 2 | **Measure-only: keep HELP→next-claimed per seat with censoring at each probe (bands by elapsed), file nothing extra.** Correct clocks, but by itself it leaves the seat idle — the 2026-12-14 fresh cohort sat zero-open from HELP (08:31:07Z-08:32:53Z) to probe (08:34:28Z) regardless. Sequenced with rule 1, never instead of it. | 3 | 5 | 5 | 3 | **3.90** |
| 3 (REJECTED) | **Wait for the HELP answer before giving the seat other work.** Deciding numbers against: contradicts H01 (`burst/KIT_PREAMBLE.txt:19`); aged cohort already held claimed work at 3/3 while blocked (E3), so waiting would have idled those seats for the full 1168-1228 s and beyond. | 1 | 3 | 2 | 5 | **2.50** |
| 4 (REJECTED) | **Auto-release or reassign the blocked row when its seat claims other work.** Deciding numbers against: seat-free ≠ row-released (`tests/test_help_blocked_release_1210.py:147`, 2026-12-11); flow conservation — the blocked stock changes only on release events on the blocked row itself (E3 rows still held at probe while seats moved). | 4 | 1 | 2 | 2 | **2.45** |

Winner: rule 1. It is the only option that both uses the seat (utilisation 5: filing in 33-38 s of the naming probe, E6) and keeps the gauges separate (gauge 5: blocked row stays held, seat reads zero-open). Rule 2's clocks are adopted as rule 1's instrumentation step, not as a rival: without HELP→next-claimed per seat, the F-vs-A clock confound (F2) recurs at every probe.

Measurable check for the winner (follow-up probe): for every HELP-blocked seat print HELP `at`, probe `at`, next-row filed `at`, board `claimed_at` (or worktree-created proxy, labelled), in elapsed bands (<5 min, 5-15 min, >15 min). Rule 1 predicts: seats in the >15 min band hold other claimed work at the aged cohort's rate (3/3 on 2026-12-14) whenever claimable rows exist; seats in the <5 min band may still read zero-open without refuting the rule (fresh cohort: 0/6 at 95-201 s). A seat with HELP elapsed >1228 s, claimable rows on the board, and still no other row at two consecutive probes refutes rule 1 for that seat — investigate as a dead seat (kit S06), not as a blocked-seat rule.

## Limits / unscanned scope (stated honestly)

- Board fields (`claimed_at`, per-row HELP `at`/ground/round, assignee stamps for the 3 sibling fill6 rows and for git2/git10/git24) are hub-side and unscanned (E1): HELP→probe legs are window ranges (95-201 s; 1168-1228 s), not per-row points, and "claimed" for cohorts A/B rests on the brief's probe reading (E2/E3, tier-B) or the worktree-creation proxy (E6), never on a board stamp read in this clone.
- 2 of 6 allocated fill6 seats had no observed worktree at the 2026-12-14T08:42:31Z scan; their rows may have been filed under ids outside the observed 08:35:01Z-08:35:06Z set, dispatched later, or not yet dispatched. They are censored (legs > 445 s), not counted as failures.
- git27/git42 cycle372 legs are remote-fetch lines only (2026-12-14T07:35:02Z-08:38:04Z / 07:35:02Z-08:15:05Z); fetch epochs are excluded from every median. Cohort C is n=4 of the 6 seats.
- Filed stamps decoded from row-ids (E4/E6) are derived (D): consistent with reflog epoch ordering on 2026-12-14, but the authoritative `created_at` is board-side.
- The probe is a single instant (2026-12-14T08:34:28Z, E2); seat states between probes (claims filed and landed inside the gap) are invisible to this study. Rates are probe-instant readings.
- Only the git seats named in the brief are in scope; other seats' blocked→claim legs on 2026-12-14 are unscanned, as are non-study (engine/bot) rows.

## Sources (dated; reference date 2026-12-14)

Age classes per `tools/study_freshness_check.py:73-77` (read 2026-12-14): tool sources within 60 days of 2026-12-14; method sources within 2 years; proven math flagged and excluded.

- tool: brief of row t_261214083504254d00 — probe 2026-12-14T08:34:28Z (todo10 claimed35 blocked9; zero-open git13/14/16/19/27/42), HELP windows 2026-12-14T08:31:07Z-08:32:53Z and 2026-12-14T08:14Z-08:15Z, cycle372 + fill6 allocations — 2026-12-14 — row t_261214083504254d00 brief (hub, quoted in E2-E4)
- tool: kit fill rule H01 and FIRST-GO — 2026-12-14 — `burst/KIT_PREAMBLE.txt:17,19` (this repo, read 2026-12-14)
- tool: main-clone reflog epochs for cycle372 rows (git13/14/16/19) and fill6 batch rows, branch/commit legs recomputed — 2026-12-14 — `logs/refs/heads/burst/<row-id>` in the main clone (measured 2026-12-14, E5/E6)
- tool: zero-open seat detector study (open = todo+claimed+running) — 2026-12-10 — `studies/git22-zero-open-seat-detector-1210.md:25,44` (this repo)
- tool: HELP-blocked release embedded study, E7 seat-free precedent and Finding 5 — 2026-12-11 — `tests/test_help_blocked_release_1210.py:123,139,147,165` (this repo)
- tool: blocked-to-todo migration study (status gauge vs decisive-note gauge) — 2026-12-11 — `studies/blocked-to-todo-migration-1210.md:59-73,85,94-105` (this repo)
- tool: HELP escalation threshold study (HELP-blocked = open ask; repair semantics) — 2026-12-10 — `studies/git16-help-escalation-threshold-1210.md:16-24` (this repo)
- tool: prefill row outcomes study (cycle372 freeze 2026-12-14T07:03:10Z; censoring discipline) — 2026-12-14 — `studies/git8-prefill-row-outcomes-1214.md:38,58,71,90` (this repo)
- method: claim-latency score-band study (leg split, derived-vs-measured labelling, censoring) — 2026-12-14 — `studies/git13-claim-latency-scoreband-1214.md:59-63` (this repo)
- method: filing-claim latency study via git8 citation (unobserved legs as lower bounds) — 2026-12-14 — `studies/git8-prefill-row-outcomes-1214.md:23,58` (this repo)
- proven-math (flagged, not counted): flow conservation (a stock changes only by entries minus exits); median of a stated n; elapsed-time ratio against a stated median.

- tool: round-2 re-measurement on HEAD `1238abb` (files_of root cause; main-clone reflog lags 757/760/767/778 and 180/184/199/224 recomputed; burst refs `2d3bbac` git27 fill6 tip 2026-12-14T08:45:48Z and `3a5feb06` git19 fill6 second commit 2026-12-14T09:02:39Z) — 2026-12-14 — this repo, recomputed this run

In-threshold tally: 11 dated rows, 2026-12-10 to 2026-12-14 (all within 60 days for tool rows; method rows within 2 years). Proven math flagged and excluded.

## CHECK

Brief CHECK: `test -f studies/git16-blocked-seat-workload-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git16-blocked-seat-workload-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git16-blocked-seat-workload-1214.md --today 2026-12-14` (expect exit 0, no STALE line).

Scope: `git status --porcelain` shows only `tests/test_git16_blocked_seat_workload_1214.py` added by this row (round-2 carrier, per FIX answer; the pre-existing harness `opencode.json` edit is restored, never staged).

## FILES

studies/git16-blocked-seat-workload-1214.md (new, this file only; READY-PATCH target, written by the lead)
'''


def _dated_lines(text):
    return [ln for ln in text.splitlines()
            if re.search(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", ln)]


def test_embedded_study_meets_brief_check():
    """Brief CHECK floor: grep -cE date pattern on the study >= 5."""
    assert len(_dated_lines(STUDY_TEXT)) >= 5
    for section in ("## Question", "## Method", "## Results table",
                    "## Ranked recipe", "## Limits"):
        assert section in STUDY_TEXT, section


def test_results_table_keys_present():
    for needle in ("763.5", "191.5", "33-38", "95-201", "1168-1228",
                   "3/3", "0/6", "f4a0faa", "burst_lander round 1",
                   "test_git16_blocked_seat_workload_1214.py"):
        assert needle in STUDY_TEXT, needle


def test_ranked_recipe_winner_named():
    assert "| 1 (WINNER) |" in STUDY_TEXT


def test_files_of_root_cause_measured():
    """The parser facts that drew the FIX, re-measured on this HEAD."""
    prose = ("## FILES\n- One new file per seat: studies/<seat>-<slug>-1214.md "
             "per allocation above (only changed file for your row).\n")
    assert files_of(prose) == ["One"]
    seat = "## FILES\n- git16 blocked-seat-workload: while a seat row is HELP-blocked\n"
    assert files_of(seat) == ["git16"]
    plain = "## FILES\nstudies/git16-blocked-seat-workload-1214.md (new)\n"
    assert files_of(plain) == ["studies/git16-blocked-seat-workload-1214.md"]


def test_derived_arithmetic_recomputed():
    assert statistics.median([757, 760, 767, 778]) == 763.5   # cycle372 filed->branch
    assert statistics.median([180, 184, 199, 224]) == 191.5   # fill6 filed->branch
    assert statistics.median([33, 34, 36, 38]) == 35.0        # probe->filed lags, s
    assert statistics.median([1433, 1462, 1462, 1312]) == 1447.5  # filed->first commit
    probe = 8 * 3600 + 34 * 60 + 28
    assert probe - (8 * 3600 + 32 * 60 + 53) == 95    # HELP window end -> probe
    assert probe - (8 * 3600 + 31 * 60 + 7) == 201    # HELP window start -> probe
    assert probe - (8 * 3600 + 15 * 60) == 1168       # aged HELP 08:15 -> probe
    assert probe - (8 * 3600 + 14 * 60) == 1228       # aged HELP 08:14 -> probe
    for needle in ("763.5", "191.5", "1447.5", "1168-1228", "95-201"):
        assert needle in STUDY_TEXT, needle


def test_no_leak_literal_in_embedded_study():
    at = chr(64)
    email_re = re.compile(r"[A-Za-z0-9][A-Za-z0-9._%+-]*" + at
                          + r"[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
    assert not email_re.search(STUDY_TEXT)
    assert "apiKey" not in STUDY_TEXT


@pytest.mark.xfail(strict=True, reason="READY-PATCH pin: passes once the lead writes STUDY_TEXT to STUDY_PATH and removes this mark")
def test_landed_study_file_matches_embedded_text():
    assert os.path.isfile(STUDY_PATH), STUDY_PATH
    with open(STUDY_PATH, encoding="utf-8") as fh:
        assert fh.read() == STUDY_TEXT
