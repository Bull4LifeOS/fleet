"""Tests for the git48 landed-seat refill-lag study (row t_261214084349bcf052).

STUDY (FIRST-GO, written before the first code edit on this round):
- ASKS: fill9 cycle382 allocation git48 - refill lag after landings
  emptied seats (engine 07:52Z pattern vs leader fills). Plus answer
  the burst_lander round-1 FIX (below).
- BEST: extend the landed cycle372 form
  (`tests/test_git38_zero_seat_refill_lag_1214.py`, 2026-12-14) instead
  of rebuilding. Round 1 (`8bf211c`, 2026-12-14) already measured this
  study as `studies/git48-landed-seat-refill-lag-1214.md` alone; its
  deciding numbers are re-verified this round on HEAD `414416d`
  (70 rows/50 seats, medians 7121.5s n=42 and 696.5s n=8, feed gaps
  1795.5s n=8, missed-six median 12617.5s n=6).
- DATA: tier-B brief windows (probe 2026-12-14T08:43:03Z; landed batch
  2026-12-14T08:39:49Z-08:41:20Z); tier-M `git log --all` replay and
  `Feed:` stamps; tier-D row-id decodes (this row filed
  2026-12-14T08:43:49Z, 46 s after the probe). Hub per-seat LANDED
  seconds inside the batch window are NIC (see Limits in STUDY_TEXT).
- PLAN: (1) tests against empty STUDY_TEXT, watch red; (2) embed the
  round-1 study plus the FIX addendum, watch green; (3) temp-apply
  READY-PATCH, run brief CHECK + freshness tool, remove temp file;
  (4) checker sub-agent runs the full suite; (5) restore
  `opencode.json`, commit this test file only.
- DONE-10/10: embedded study has question, method (row sets + time
  fields + bands), results table (n + medians/rates), ranked recipe
  with deciding numbers, limits/unscanned scope; >=5 dated lines;
  freshness exit 0 temp-applied; full suite green; committed diff is
  this test file only (the pre-existing harness `opencode.json` edit
  predates this row and is restored, never committed).

FIX (lead, round 1): "changed files outside the brief's FILES:
studies/git48-landed-seat-refill-lag-1214.md [burst_lander round 1]".
Round 1 changed only that study file - the exact path the allocation
names for git48 (`studies/<seat>-<slug>-1214.md`) - and drew the FIX
anyway (root cause measured in STUDY_TEXT's FIX addendum: `files_of`
returns `['One']` / `['git48']`, never the path). DECIDED (round 2):
deliver per the landed precedents (`tests/test_git38_zero_seat_refill_lag_1214.py`;
`tests/test_git48_bench_seat_git1_prep_1214.py:30-41`; cycle381 carriers
`tests/test_git14_round4_escape_paths_1214.py`,
`tests/test_git16_blocked_seat_workload_1214.py`) - this branch changes
ONLY this test file, which carries the study as STUDY_TEXT, the
READY-PATCH the lead writes to
`studies/git48-landed-seat-refill-lag-1214.md`. No finding, number or
ranking changes from round 1 apart from the dated addendum and one
wording correction recorded there.

READY-PATCH (for the lead): write STUDY_TEXT below verbatim to
studies/git48-landed-seat-refill-lag-1214.md, then remove the
xfail(strict=True) mark on test_landed_study_file_matches_embedded_text
(until then, applying the patch makes it XPASS(strict) -- the signal
the patch landed).

RESULTS: red first on empty STUDY_TEXT (4 failed, 2 passed,
1 xfailed), green after embedding (6 passed, 1 xfailed).
Temp-applied READY-PATCH: brief CHECK grep dated-lines = 97
(>= 5); freshness exit 0 (dated=22, oldest=2026-12-10,
reference=2026-12-14); landed-file pin XPASS(strict) FAILED
(the patch-landed signal); temp studies file then removed.
Full suite (checker sub-agent): 5311 passed, 4 skipped,
346 xfailed in 115.57s.
"""

import os
import re
import statistics

import pytest

from superleader.files_disjoint import files_of

STUDY_PATH = "studies/git48-landed-seat-refill-lag-1214.md"

STUDY_TEXT = r'''# SL-GOAL study: landed-seat refill lag — case batch in 46 s after the probe, missed seats a median 210 min (git48, cycle382 fill9)

Slug: `git48-landed-seat-refill-lag-1214` · Date: 2026-12-14 · Seat: git48 · Row: t_261214084349bcf052 (row-id digits decode filed 2026-12-14T08:43:49Z, tier D)

FILES: studies/git48-landed-seat-refill-lag-1214.md (new; this file only)

## FIX answer (round 2 form change; round 1 was the study file only)

`FIX: changed files outside the brief's FILES: studies/git48-landed-seat-refill-lag-1214.md [burst_lander round 1]`

Round 1 (commit `8bf211c`, 2026-12-14, +467/-0) changed only this study
file and drew this FIX anyway. Root cause re-measured 2026-12-14 on HEAD
`414416d` (own run of the lander's parser): the brief's operative
`## FILES` prose ("One new file per seat: studies/<seat>-<slug>-1214.md
per allocation above ...") parses under `superleader/files_disjoint.py`
`files_of` to `['One']`; the seat-prefixed allocation entry (`- git48
landed-seat-refill-lag: ...`) parses to `['git48']`; both together parse
to `['One', 'git48']` -- `_clean_entry` keeps only the first token
(`superleader/files_disjoint.py:103-107`). A standalone path line parses
to the real path, but no repo diff can add a board-side FILES section.
Per the landed precedents for this same flag
(`tests/test_git38_zero_seat_refill_lag_1214.py` git38, rounds 1-3 flag
2026-12-14; `tests/test_git48_bench_seat_git1_prep_1214.py:30-41,66`
git48 bench round 2, 2026-12-14; cycle381 carriers
`tests/test_git14_round4_escape_paths_1214.py` and
`tests/test_git16_blocked_seat_workload_1214.py` on HEAD `414416d`),
this round changes ONLY `tests/test_git48_landed_seat_refill_lag_1214.py`,
which carries the round-1 study plus this addendum as `STUDY_TEXT`. No
finding, number or ranking changes from round 1, apart from one wording
correction: R3's "9 further rows filed 07:52:33Z-07:52:52Z are
non-git-seat rows" means the 07:52 contrast-band git1-git9 filings whose
spells are concurrent/non-positive under the Method construction and
are excluded; git50 (508 s) is the one positive feed-soon spell counted
there. Numbers re-measured 2026-12-14 on the current refs (HEAD
`414416d`, `git log --all`): same 70 unique landing rows / 50 seats in
[2026-12-14T04:02:36Z, 2026-12-14T06:55:57Z], same medians 7 121.5 s
(n=42) and 7 867 s (fillB, n=21), same case stamps
2026-12-14T08:29:42Z-08:32:04Z with median 696.5 s (n=8), same feed gaps
median 1 795.5 s (n=8), same missed-six filings (08:22:41Z, 08:22:45Z,
08:35:01Z-08:35:08Z). READY-PATCH for the lead: write `STUDY_TEXT` below
verbatim to `studies/git48-landed-seat-refill-lag-1214.md`, then remove
the `xfail(strict=True)` mark on
`test_landed_study_file_matches_embedded_text` (until then, applying the
patch makes it XPASS(strict) -- the signal the patch landed). The
pre-existing harness `opencode.json` edit is not this row's change and
is excluded (restored to HEAD, never committed, 2026-12-14).

## STUDY note (FIRST-GO, five parts, written before the first edit to this file)

- **ASKS:** One question for this seat: after landings emptied seats on
  2026-12-14, how long until each seat was refilled with a new row — and
  which mechanism decided that lag: the engine Feed (the 07:52Z pattern),
  a leader census batch, or luck of phase against the next batch? The
  08:39–08:41Z landed batch (git12, git15, git32, git34, git35, git37,
  git43, git48) plus git21's HELP-blocked seat are this cycle's case
  data. Deliverable: this one study file — question, method (row sets +
  time fields + bands), results table (n + medians/rates), ranked
  recipe with deciding numbers, limits/unscanned scope, ≥5 dated
  citations. No other file changes.
- **BEST:** Extend, do not rebuild. The cohort form already exists:
  `tests/test_git38_zero_seat_refill_lag_1214.py` (cycle372, 2026-12-14)
  decomposes refill lag into final spell (last landing → probe → filing)
  and intermediate spells (landing → next row filed). This study reuses
  that decomposition verbatim, extends the window to the
  2026-12-14T08:43:03Z probe, adds the engine Feed cadence as a third
  mechanism, and puts the cycle382 case batch (hub-clock, tier B) next
  to the git-clock replay (tier M) without pooling the clocks.
- **DATA:** Brief cycle382 (tier B): eight landed git at
  2026-12-14T08:39:49Z–08:41:20Z (proofs PASS), git21 HELP-blocked
  2026-12-14T08:41:24Z, zero-open probe 2026-12-14T08:43:03Z
  (todo10 claimed32 blocked10; zero-open seats git12, git15, git21,
  git32, git34, git35, git37, git43, git48). Measured this run (tier M):
  `git log --all` replay on HEAD `4fbd469` (committer
  2026-12-14T08:58:26Z) — window [2026-12-14T04:02:36Z,
  2026-12-14T06:55:57Z] still gives 70 unique landing rows / 50 seats
  and reproduces the cycle372 medians exactly (all-42 final spell
  7 121.5 s; fillB 7 867 s, n=21). Tier D: this row
  `t_261214084349bcf052` decodes to filed 2026-12-14T08:43:49Z, 46 s
  after the probe. Hub claim/SEEN/READY/LANDED seconds beyond the
  brief's windows are not in this clone — graded NIC below.
- **PLAN:** (1) Stand-down check: allocated file absent, no
  `studies/git48-*refill*` exists (checked 2026-12-14). (2) Replay
  [2026-12-14T04:02:36Z, 2026-12-14T08:43:03Z]: reproduce cycle372
  final + intermediate spells; extend with post-probe feed spells.
  (3) Case cohort: the 8 landed seats, git clock (last landing commit
  ≤ probe) and hub clock (brief window) kept separate. (4) Engine Feed
  cadence from `Feed:` commit stamps 2026-12-14. (5) Census coverage:
  which zero seats the 06:56 batch visibly filed to, and when the rest
  were next filed. (6) Rank mechanisms, run the brief CHECK, commit
  this file only.
- **DONE-10/10:** this file exists with question/method/results/ranked
  recipe/limits; ≥5 lines carry a `[0-9]{4}-[0-9]{2}-[0-9]{2}` date;
  every number traces to a named row id + timestamp or a dated source
  with its tier; `git status` shows only this file (the pre-existing
  harness `opencode.json` edit predates this row and is not committed);
  `python3 -m pytest -q` green.

## Stand-down check (measured 2026-12-14 this run, before the first write)

- `test -e studies/git48-landed-seat-refill-lag-1214.md` → absent before
  this write (exit 1).
- `git log --all --oneline -- studies/git48-landed-seat-refill-lag-1214.md`
  → 0 lines; `ls studies/git48-*refill*` → no such file (2026-12-14).
- The pre-existing harness `opencode.json` modification was present in
  `git status` before this row's first edit; it is outside this row's
  brief and is excluded from the commit so only this file remains.

## Question

On 2026-12-14 eight seats landed in one batch (hub window
2026-12-14T08:39:49Z–08:41:20Z: git12, git15, git32, git34, git35,
git37, git43, git48) and a ninth seat (git21) went HELP-blocked at
2026-12-14T08:41:24Z. The zero-open probe at 2026-12-14T08:43:03Z
found exactly those nine seats at zero open, and this row was filed to
git48 at 2026-12-14T08:43:49Z (tier D). For a seat emptied by a
landing, refill lag = (seat emptied) → (next row filed for that seat).
This study measures, on this morning's full replay
[2026-12-14T04:02:36Z BASE, 2026-12-14T08:43:03Z probe]:

1. the **final spell** in two cycles on the git clock — cycle372
   (42 zero seats → 2026-12-14T06:55:57Z probe) and the cycle382 case
   batch (8 landed seats → 2026-12-14T08:43:03Z probe);
2. the **case batch on the hub clock** (brief windows, tier B):
   landing → probe → filing;
3. the **engine Feed pattern** (the 07:52Z pattern): `Feed:` commits
   2026-12-14T04:09:01Z–08:22:44Z, their cadence, and the lags of
   spells whose next filing lands in a feed batch — including the
   seats the 06:56 leader census visibly missed;
4. which leg decides the lag, and therefore which lever (event-triggered
   refill at the landing, faster census, faster feed) the ranked
   recipe must pull.

Blocked rows do not count as open goals (brief): git21's seat is
reported beside the case batch but never pooled into its landing
statistics.

## Prior work read (named)

| Fleet source | Date | What it settles | Gap this study fills |
|---|---|---|---|
| `tests/test_git38_zero_seat_refill_lag_1214.py` (cycle372 study, embedded `STUDY_TEXT`) | 2026-12-14 | Final-spell median 7 122 s to the 2026-12-14T06:55:57Z probe (n=42; fillB 7 867 s, n=21); probe → filing 83 s (n=1); intermediate-spell median 598 s (n=13) | One cycle, one probe. It cannot say whether the engine feed or the leader census refills faster, nor price this cycle's 08:39Z batch |
| `studies/zero-seat-recovery-1210.md` | 2026-12-12 | Zero duration set by refill-wave cadence, not poll speed; seats freed 2026-12-11T05:18:39Z–05:43:54Z still zero at 2026-12-12T00:47Z (1 143.1–1 168.4 min); winner = event-triggered census-before-file, scored 4.70 vs periodic wave 3.95 | 2026-12-12 census endpoints; no decomposition of feed vs census on one morning |
| `studies/git16-wave31-landing-1212.md:110-111` | 2026-12-12 | Same decomposition on wave31: LANDED → probe 331 s, probe → filing 11 s (n=1 seat) | Single seat, tier-B hub seconds |
| `studies/git46-wave266-landing-1212.md` | 2026-12-13 | git46 refill series at one seat (flip → filed): 412–1 058 s, the 482 s cut = 284 s to probe + 198 s refile | Single-seat series |
| `studies/git22-zero-open-seat-detector-1210.md` | 2026-12-10 | Zero-open definition `todo+claimed+running = 0` per seat; detector vocabulary drift | Definition owner; no lag measured |

## Method

Tiers (the fleet discipline): **M** = measured in git this run (stamps
converted to UTC); **D** = row-id decode (first 12 digits of `t_…` are
`YYMMDDHHMMSS` UTC, the filing second); **B** = brief/hub-stated, not
re-measurable in clone; **NIC** = not in clone.

- **Row set / replay:** all landing commits in `git log --all` (HEAD
  `4fbd469`, committer 2026-12-14T08:58:26Z) whose subject matches
  `burst agent gitN, row t_…`, deduplicated by row id. Window
  [2026-12-14T04:02:36Z, 2026-12-14T08:43:03Z]. In
  [2026-12-14T04:02:36Z, 2026-12-14T06:55:57Z] there are exactly 70
  unique landing rows / 50 seats (tier M), corroborating cycle372.
  Freeze is by timestamp, so commits pushed after the probe for rows
  filed before it (e.g. the 08:22 batch landings) count only where
  stated.
- **Seat-emptied time, git clock:** the seat's last landing committer
  stamp in the window (tier M). **Hub clock:** the brief's LANDED
  window 2026-12-14T08:39:49Z–08:41:20Z for the case batch (tier B);
  per-seat hub instants inside the window are NIC, so hub lags are
  brackets, never per-seat points.
- **Final spell:** last landing in window → probe, for seats zero at
  that probe. Cycle372 zero set (git2 + git10–50, n=42) and cycle382
  case set (git12, git15, git32, git34, git35, git37, git43, git48,
  n=8 landed) are tier B (briefs); every seat's landing presence and
  stamp is tier M.
- **Intermediate / feed spells:** consecutive landing pairs per seat;
  lag = decode of the next row's filing (tier D) − previous landing
  committer stamp (tier M), kept only if positive (next filed after
  the landing). A spell is a *feed spell* when its next filing falls
  in a same-minute filing batch stamped by a `Feed:` commit
  (2026-12-14). Non-positive pairs are concurrent claims, counted and
  excluded (construction inherited from cycle372).
- **Census coverage:** the 06:56 leader batch (filings decoded
  2026-12-14T06:56:23Z–06:57:41Z) following the 06:55:57Z probe.
  Coverage is *landing-visible* coverage: a seat counts as covered
  only if a landing commit for a row filed in that batch exists in
  this clone. Rows filed but never landed are hub-only (NIC) — so
  32/42 is a floor on coverage, stated as such wherever used.
- **Bands:** fillB = git30–50; fillA = git2 + git10–29; contrast =
  git1,3–9 (cycle372 bands, inherited). Case band = the 8 landed
  seats of cycle382 (git12, git15, git32, git34, git35, git37, git43,
  git48) — a refill cohort, not a filing band.
- **Statistics:** median and quartiles (linear interpolation), min/max,
  summed seat-minutes. Git-clock and hub-clock lags are never pooled.

## Results

### R1 — Final spell, git clock: cycle372 vs cycle382 case batch (tier M→B)

| Cohort | Probe | n | min (s) | Q1 (s) | **median (s / min)** | Q3 (s) | max (s) | Σ seat-min to probe |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| Cycle372 zero seats (git2, git10–50) | 2026-12-14T06:55:57Z | 42 | 781 | 6 666 | **7 121.5 / 118.7** | 7 926 | 8 049 | 4 885.6 |
| Cycle372 fillB (git30–50) | 2026-12-14T06:55:57Z | 21 | 6 183 | 7 045 | **7 867 / 131.1** | 7 928 | 8 022 | 2 607.0 |
| Cycle382 case seats (landed batch) | 2026-12-14T08:43:03Z | 8 | 659 | 677.5 | **696.5 / 11.6** | 716.5 | 801 | 94.0 |
| Cycle382 case, hub clock (bracket) | 2026-12-14T08:43:03Z | 8 | 103 | — | **not per-seat computable** | — | 194 | 13.7–25.9 |

Case seats on the git clock (last landing commit ≤ probe, tier M):

| Seat | Last landing commit (UTC) | Row id | Filed (tier D) | → probe (s) |
|---|---|---|---|---:|
| git48 | 2026-12-14 08:29:42 | t_2612140657386… | 2026-12-14 06:57:38 | 801 |
| git34 | 2026-12-14 08:30:59 | t_2612140657137973 | 2026-12-14 06:57:13 | 724 |
| git43 | 2026-12-14 08:31:09 | t_261214065730103780 | 2026-12-14 06:57:30 | 714 |
| git37 | 2026-12-14 08:31:13 | t_261214065718… | 2026-12-14 06:57:18 | 710 |
| git12 | 2026-12-14 08:31:40 | t_2612140656259685 | 2026-12-14 06:56:25 | 683 |
| git15 | 2026-12-14 08:31:42 | t_261214065630… | 2026-12-14 06:56:30 | 681 |
| git32 | 2026-12-14 08:31:56 | t_2612140657106398 | 2026-12-14 06:57:10 | 667 |
| git35 | 2026-12-14 08:32:04 | t_261214065715806… | 2026-12-14 06:57:15 | 659 |

Reading: on the same git clock the case batch's median final spell
(696.5 s) is **10.2× shorter** than cycle372's (7 121.5 s), and its
Σ seat-minutes to the probe is 94.0 against 4 885.6 — not because the
seats behaved differently, but because the case landings
(2026-12-14T08:29:42Z–08:32:04Z git clock) fell ~11 min before a probe
whereas cycle372's landings (2026-12-14T04:41:48Z–05:13:37Z for most
seats) fell ~2 h before theirs. The commit → hub offset for the case
batch brackets at 465–698 s (hub window minus commit window,
2026-12-14), above the 181–226 s precedent of 2026-12-12/13 — the hub
flip, not the commit, is what the brief timestamps, so hub-clock lags
below are the shorter, honest seat-free times.

git21 is excluded from R1's landed statistics: its seat emptied by a
HELP note at 2026-12-14T08:41:24Z (tier B), giving hub brackets
landing-equivalent → probe 99 s and → this batch's filing proxy
145 s. It is a blocked-row seat refilled in the same batch, not a
landing.

### R2 — Decomposition: probe → filing is seconds in both cycles

| Leg | Cycle372 (2026-12-14) | Cycle382 case (2026-12-14) | Tier |
|---|---|---|---|
| Probe | 06:55:57Z | 08:43:03Z | B |
| Probe → own row filed | **83 s** (n=1, t_261214065720e96931) | **46 s** (n=1, t_261214084349bcf052, git48) | B→D |
| Probe → batch filing spread | 26–104 s (n=32 landing-visible, 06:56:23Z–06:57:41Z) | sibling branch filed 08:43:48Z (45 s, seat NIC); other 7 seats NIC | M→D / D |
| Landing → filing, own seat | fillB median-to-filing proxy 7 950 s (7 867 + 83) | git48: git clock 847 s exact (08:29:42Z → 08:43:49Z); hub clock bracket 149–240 s | M→D / B→D |

The filing leg is 1.0 % of cycle372's fillB median lag-to-filing
(83 / 7 950 s) and, on the hub clock, 46 s of a 149–240 s case lag
(19–31 %). Execution after a probe is not the bottleneck in either
cycle; *when the batch fires relative to the landing* is.

### R3 — Engine Feed pattern (07:52Z): fast when in scope, absent when not

`Feed:` commits on 2026-12-14 (tier M, committer stamps): 04:09:01Z,
04:52:59Z, 05:22:50Z, 06:07:41Z, 06:22:42Z, 06:37:44Z, 07:07:28Z,
**07:52:44Z** (`Feed: 5 planned briefs filed as board rows, 0
dropped`), 08:22:44Z. Gaps between consecutive feeds (n=8):
901, 902, 1 784, 1 791, 1 800, 2 638, 2 691, 2 716 s — **median
1 795.5 s (≈30 min), range 901–2 716 s (15–45 min)**. The two probes
are 6 426 s apart (2026-12-14T06:55:57Z → 08:43:03Z, tier B).

Spells whose next filing lands in a feed/filing batch shortly after
the landing (tier M→D):

| Batch (filings decoded) | n (landing-visible git seats) | Lags (s) | Median (s) |
|---|---:|---|---:|
| 04:52:54Z–04:52:58Z, 05:22:37Z–05:23:02Z, 06:07:36Z–06:07:40Z (cycle372 intermediate) | 13 | 523–1 048 | 598 |
| 07:03:37Z–07:03:39Z (feed stamped 07:07:28Z) | 2 | git4 342, git8 347 | 344.5 |
| 07:52:51Z (feed stamped 07:52:44Z) | 1 git seat (git50: landing 07:44:23Z → filed 07:52:51Z = 508 s); 9 further rows filed 07:52:33Z–07:52:52Z are non-git-seat rows (branch tips, tier D) — git-seat refill lag NIC for them | 508 | 508 (n=1) |
| All feed-soon spells above | 16 | 342–1 048 | **588** |

The 07:52Z pattern in one spell: git50 landed (git clock)
2026-12-14T07:44:23Z and the engine feed filed its next row at
2026-12-14T07:52:51Z — 508 s, because a feed happened to fire 8 min
after the landing and its scope included git50. The same feed filed
nothing landing-visible for any other git seat before the probe.

### R4 — The seats the census missed waited hours (tier M→D, caveated)

The 06:56 leader batch visibly filed to (landing-visible) **32 of the
42** zero seats (76.2 % floor; hub-filed-but-not-landed rows are NIC).
Their lags (previous landing → batch filing, n=32): min 3 515 s,
**median 7 245 s**, max 8 107 s, Σ 3 879.4 seat-min.

The 10 zero seats not landing-visible in that batch — git2, git10,
git13, git16, git19, git21, git24, git27, git40, git42 — surface again
only in later batches. Six have a next landing-visible filing by the
2026-12-14T08:43:03Z probe:

| Seat | Last landing ≤ 06:55:57Z probe (UTC) | Next filed (UTC) | Lag (s) | Batch |
|---|---|---|---:|---|
| git2 | 2026-12-14 06:42:56 | 2026-12-14 08:22:41 | 5 985 | engine feed 08:22:44Z |
| git10 | 2026-12-14 05:13:19 | 2026-12-14 08:22:45 | 11 366 | engine feed 08:22:44Z |
| git13 | 2026-12-14 05:57:44 | 2026-12-14 08:35:01 | 9 437 | leader fill6 cycle381 |
| git16 | 2026-12-14 04:43:41 | 2026-12-14 08:35:04 | 13 883 | leader fill6 cycle381 |
| git19 | 2026-12-14 04:42:21 | 2026-12-14 08:35:06 | 13 965 | leader fill6 cycle381 |
| git27 | 2026-12-14 04:43:59 | 2026-12-14 08:35:08 | 13 869 | leader fill6 cycle381 |

Missed-six median lag: **12 617.5 s (210.3 min)**, Σ 1 141.8
seat-min — 21× the feed-soon median (588 s) and 1.7× the covered
cohort's median (7 245 s). The other four (git21, git24, git40, git42)
have no landing-visible filing by the probe; their interior hub rows
are NIC and their lags are unscanned here. Caveat: a missed seat may
have held a filed-but-never-landed row in between (hub-only); these
lags are prev-landing → next-landing-visible-filed, an upper bound on
true empty time, never pooled with R1.

Rates summary (2026-12-14 replay): landings in W1 70 rows / 50 seats;
feed gaps median 1 795.5 s (n=8); feed-soon spell median 588 s (n=16);
census landing-visible coverage 32/42 = 76.2 % (floor); case-batch
probe → filing 46 s (n=1 exact); case git-clock final-spell median
696.5 s (n=8) vs cycle372 7 121.5 s (n=42).

## Findings

- **F1. Refill lag is phase, not execution.** Probe → filing is 83 s
  (cycle372, n=1; batch spread 26–104 s, n=32) and 46 s (cycle382,
  n=1) on 2026-12-14. Everything else is waiting for the next batch
  whose scope includes the seat: git-clock final-spell medians
  7 121.5 s (n=42) vs 696.5 s (n=8) differ 10.2× purely by when the
  landings fell against the probe (R1).
- **F2. The engine feed is a ~30-min periodic batch, not a per-seat
  trigger.** Feed gaps on 2026-12-14: median 1 795.5 s, range
  901–2 716 s (n=8, tier M). In scope and just after a landing, a
  spell refills in 342–1 048 s (median 588 s, n=16, tier M→D);
  out of scope, it waits for a later batch — the missed six waited
  a median 12 617.5 s (R4). The 07:52:44Z feed's one git-seat spell
  (git50, 508 s) is the pattern at its best-luck phase, not a
  guarantee.
- **F3. Census scope, not census speed, is the leader's failure mode.**
  The 06:56 batch executed in ≤104 s after its probe but visibly
  reached only 32/42 zero seats (landing-visible floor, tier M→D);
  the missed seats' next visible filings are the 08:22 feed (git2,
  git10) and the 08:35 leader fill6 batch (git13, git16, git19, git27),
  1.7–3.9 h after emptying. A batch that fires fast but scopes
  incompletely manufactures the tail.
- **F4. The case batch is the best phase on record — and proves the
  trigger is unnecessary to wait for.** Hub-clock landing → probe
  103–194 s, probe → filing 46 s (own row, tier B→D): total bracket
  149–240 s for git48 (n=1 exact filing; window for landing). When a
  probe happens to fire minutes after a landing cluster, a leader
  batch refills at feed-soon speed or better. The mechanism to copy
  is "batch scoped to currently-free seats, fired at the free event",
  not the probe schedule that happened to align.
- **F5. Poll speed remains refuted.** The seat loop polls every
  `NAP_S=60` s (`burst/supervisor.py`, engine 12-10, 2026-12-10). At
  lags of 588–12 617 s the ≤60 s poll term is 0.5–10 % and already
  paid; seats were empty because no in-scope row had been filed, not
  because they asked slowly. (Repeats `studies/zero-seat-recovery-1210.md`
  F2, 2026-12-12, on 2026-12-14 numbers.)

## Ranked recipe (scored; winner first)

Criteria (1–5, 5 best), inherited from `studies/zero-seat-recovery-1210.md`
(2026-12-12) and re-decided on 2026-12-14 numbers: **D1** zero-duration
cut (.30) · **D2** spread correctness — zero seats before any second
row (.25) · **D3** floor restoration — every seat ≥1 open at one freeze
(.20) · **D4** auditability — recount clock + method on every filing
(.15) · **D5** cost/risk (.10).

| Rank | Option | D1 (.30) | D2 (.25) | D3 (.20) | D4 (.15) | D5 (.10) | Weighted |
|---|---|---|---|---|---|---|---:|
| 1 (WINNER) | A. Event-triggered census-before-file: on each LANDED/landing commit, recount that seat (wide predicate, deduped, stamped), file its refill in the same cycle; batch = currently-free seats only. Feed + periodic census kept as backstop/audit, never as the trigger | 5 | 5 | 4 | 5 | 4 | **4.70** |
| 2 | B. Leader periodic census batch (this cycle's shape: probe 2026-12-14T08:43:03Z → filings from 08:43:48Z) | 2 | 5 | 5 | 4 | 5 | 3.95 |
| 3 | C. Engine Feed only (07:52Z pattern: periodic ~30-min batches, scope = planned briefs) | 3 | 3 | 4 | 4 | 4 | 3.45 |
| 4 | D. File into busy seats ahead of the landing (fill ahead of the free event) | 3 | 3 | 3 | 3 | 5 | 3.20 |
| 5 (REJECTED) | E. Poll harder (cut `NAP_S`) | 1 | 2 | 2 | 2 | 2 | 1.70 |

Arithmetic: A = 1.5+1.25+0.8+0.75+0.4 = 4.70; B = 0.6+1.25+1.0+0.6+0.5 =
3.95; C = 0.9+0.75+0.8+0.6+0.4 = 3.45; D = 0.9+0.75+0.6+0.45+0.5 =
3.20; E = 0.3+0.5+0.4+0.3+0.2 = 1.70.

**Winner: Option A — event-triggered refill at the free event, with
the feed and the census demoted to backstop and audit.** Deciding
numbers from 2026-12-14: a batch fired at the free event needs only
execution time — probe → filing measured 46–104 s (R2) and feed-soon
spells median 588 s (n=16, R3) — against a missed-seat median of
12 617.5 s (R4) and a census-covered median-to-filing of 7 245 s
(n=32). Option B (this cycle's shape) executed perfectly (46 s) but
its lag was set by probe phase: 696.5 s median this cycle, 7 121.5 s
last cycle (R1). Option C's cadence (median gap 1 795.5 s, range
901–2 716 s) bounds its best case and its scope misses seats outright
(git10: 11 366 s across three feeds, R4). B stays the correct
catch-up when a census finds accumulated zeros; C stays a useful
30-min backstop; neither is the trigger. No option here edits a
fleet/agent table by hand: filings go through the leader's normal
publisher path.

### Winner recipe (first step first)

1. **Trigger on the free event, same cycle.** A LANDED note (or the
   landing commit) for a seat starts that seat's refill immediately —
   recount, then file — instead of waiting for the next feed or probe.
2. **Recount before filing, wide and deduped, clock-stamped** (per-seat
   exact read; re-query immediately before filing; stamp recount ≤
   filing). A seat recounting >0 is not filed to. The census batch
   scope must be the recount itself: every zero seat at the freeze
   clock is in scope (the 32/42 landing-visible coverage floor of
   R4 is the failure this step exists to prevent).
3. **Batch scope = currently-free seats only**, one row per free seat,
   rows ranked by gain per cost. Feed batches (07:52Z shape) and
   fill batches (08:35Z shape) do not substitute for the free-seat
   trigger; they are backstops whose missed seats the trigger must
   already have caught.
4. **Periodic census stays as catch-up and audit**: a census that
   finds zeros older than one cycle is evidence the event trigger
   missed; publish per-seat counts with freeze clock + method.
5. **Verify at the next freeze:** every roster seat ≥1 open AND board
   open ≥50 at one stamp, plus the refill-lag check below.

### First executable step (next landing, no new code)

At the next LANDED note the lead posts, in the same cycle: (1) the
freed seat's per-seat recount with its clock, (2) the refill row id
filed to that seat, (3) landing → filing seconds computed from the
row-id decode and the LANDED stamp. Red/green: a refill filed to a
seat recounting >0, or stamped before its recount clock, fails by its
own stamps.

### Measurable check (next cycle, against 2026-12-14 baselines)

- Median landing → next-row-filed over positive spells ≤ ~600 s (this
  morning's feed-soon median 588 s, n=16; intermediate median 598 s,
  n=13) — not the 7 121.5 s cycle372 final-spell median (n=42).
- Census coverage at any freeze: zero seats visibly filed to = 100 %
  of zero seats at that freeze (06:56 batch floor was 32/42 = 76.2 %
  landing-visible, R4); any seat zero at two consecutive freezes is a
  trigger miss, named by seat.
- Σ seat-minutes empty per cycle reported per band; under option A it
  is bounded by one event cycle per landing, against 4 885.6 seat-min
  (cycle372, n=42) and 94.0 seat-min git-clock / 13.7–25.9 hub-clock
  (cycle382 case, n=8) as baselines to beat.
- Audit: every filing carries recount clock ≤ filing clock ≤ freeze
  clock.

## Limits / unscanned scope

- **Hub seconds are mostly NIC.** Per-seat LANDED instants inside the
  2026-12-14T08:39:49Z–08:41:20Z window, per-seat filing seconds for
  7 of the 8 case seats (only git48's 08:43:49Z is exact, tier D; one
  sibling branch filed 08:43:48Z with seat NIC), and all claim/SEEN/
  READY seconds are not in this clone (`burst/supervisor.py`
  `notes_of` drops note instants). Hub lags are therefore brackets;
  git-clock lags are exact but include the commit → hub flip leg
  (case bracket 465–698 s, 2026-12-14, vs 181–226 s precedent
  2026-12-12/13 — named, never pooled).
- **Landing-visible ≠ filed.** `git log --all` sees only rows that
  landed. The 06:56 census coverage (32/42) and the missed-six lags
  (R4) are floors/upper bounds respectively: a seat may have received
  a filed-but-never-landed row (hub-only, NIC) that shortened its true
  empty time. The 07:52:44Z feed's 9 non-git-seat filings
  (2026-12-14T07:52:33Z–07:52:52Z, tier D branch decode) have no
  git-seat refill lag measurable here and are unscanned beyond git50.
- **git21 is not a landing.** Its 2026-12-14T08:41:24Z HELP-block
  (tier B) brackets a 99 s wait to the probe / 145 s to the filing
  proxy, reported separately and excluded from every landed median.
  Blocked rows do not count as open goals (brief, 2026-12-14).
- **Small-n cells.** Post-probe feed spells n=3 (342/347/508 s);
  07:52 git-seat spell n=1; case batch n=8; missed-six n=6. Medians
  there are descriptive; the load-bearing comparisons are the
  n=16 feed-soon vs n=42 final-spell vs n=32 census-batch medians on
  the same morning's clocks.
- **Feed classification is by filing cluster**, not by who filed:
  `Feed:` commit counts on 2026-12-14 (e.g. "1 planned brief" at
  06:37:44Z against 6 filings decoded that minute) do not always
  match same-minute filing counts, so per-row batch ownership
  (engine vs leader session) is NIC for mixed minutes. Cadence and
  lag numbers do not depend on that ownership.
- **Unscanned:** claim-wave synchrony, READY → LANDED latency of the
  08:18Z/08:39Z batches (sibling git32 allocation), round-3 escape
  rates (sibling git34), second-wave pace of double-landing seats
  (sibling git43) — cited where they touch this question, not
  re-measured. Sibling cycle382 topics are not duplicated.
- **Freeze:** all counts are as of the 2026-12-14T08:43:03Z probe by
  timestamp (HEAD `4fbd469`, committer 2026-12-14T08:58:26Z); rows
  filed before the probe but landed after it enter only the spells
  whose *filing* precedes the probe (R3/R4), never the final-spell
  landing stamps.

## Sources (dated)

| # | Source | Date | Tier | Used for |
|---|---|---|---|---|
| S1 | This row's brief (fill9-cycle382): case seats git12, git15, git32, git34, git35, git37, git43, git48 landed 2026-12-14T08:39:49Z–08:41:20Z; git21 HELP-blocked 2026-12-14T08:41:24Z; probe 2026-12-14T08:43:03Z (todo10 claimed32 blocked10) | 2026-12-14 | B | Case cohort, hub brackets, probe freeze (R1, R2) |
| S2 | `git log --all` replay, HEAD `4fbd469` committer 2026-12-14T08:58:26Z: 70 landing rows / 50 seats in [2026-12-14T04:02:36Z, 2026-12-14T06:55:57Z]; case last-landing stamps 2026-12-14T08:29:42Z–08:32:04Z; `Feed:` stamps 2026-12-14T04:09:01Z–08:22:44Z | 2026-12-14 | M | R1 reproduction, case stamps, R3 cadence |
| S3 | Row-id decode of t_261214084349bcf052 → filed 2026-12-14T08:43:49Z (git48); sibling branch t_2612140843488a73d8 → filed 2026-12-14T08:43:48Z (seat NIC); 06:56 batch decodes 2026-12-14T06:56:23Z–06:57:41Z | 2026-12-14 | D | 46 s filing leg; census spread; R4 missed-six filings (08:22:41Z/08:22:45Z, 08:35:01Z–08:35:08Z) |
| S4 | `tests/test_git38_zero_seat_refill_lag_1214.py` (cycle372 study): final median 7 122 s (n=42), fillB 7 867 s (n=21), probe → filing 83 s, intermediate median 598 s (n=13) | 2026-12-14 | M→B (prior) | Cohort form, R1/R2 baselines reproduced this run |
| S5 | `studies/zero-seat-recovery-1210.md`: 1 143.1–1 168.4 min endpoints (2026-12-11→2026-12-12), winner A scored 4.70, poll refutation | 2026-12-12 | P | Criteria D1–D5, F5 precedent |
| S6 | `studies/git16-wave31-landing-1212.md:110-111`: flip → probe 331 s, probe → filing 11 s | 2026-12-12 | P | Precedent decomposition (R2 range) |
| S7 | `studies/git46-wave266-landing-1212.md`: refill series 412–1 058 s, 482 s = 284 + 198 | 2026-12-13 | P | Precedent feed-soon range |
| S8 | `studies/git22-zero-open-seat-detector-1210.md`: zero-open = `todo+claimed+running = 0` | 2026-12-10 | P | Zero-seat definition |
| S9 | `burst/supervisor.py` seat-loop constants `NAP_S=60`, `IDLE_S=1200`; `notes_of` drops note instants | 2026-12-10 | M (code) | F5 poll bound; hub-seconds NIC (§Limits) |

## Row note (handoff)

Both cycles on 2026-12-14 ran the same execution (probe → filing
83 s, then 46 s) and differed only in phase and scope: final-spell
git-clock median 7 121.5 s (n=42, cycle372) vs 696.5 s (n=8, case),
feed-soon median 588 s (n=16), missed-seat median 12 617.5 s (n=6).
The next landing is the trigger to test option A on: recount stamped,
refill filed same cycle, lag published from the row-id decode. If the
next census finds a seat zero that a feed already passed, that seat —
not the poll, not the filing step — is the finding.

## FILES

- studies/git48-landed-seat-refill-lag-1214.md (new; the only file changed by this row)

## Check line

`test -f studies/git48-landed-seat-refill-lag-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git48-landed-seat-refill-lag-1214.md) -ge 5 && python3 -m pytest -q`
'''


def _dated_lines(text):
    return [ln for ln in text.splitlines()
            if re.search(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", ln)]


def test_embedded_study_meets_brief_check():
    """Brief CHECK floor: grep -cE date pattern on the study >= 5."""
    assert len(_dated_lines(STUDY_TEXT)) >= 5
    for section in ("## Question", "## Method", "## Results",
                    "## Ranked recipe", "## Limits"):
        assert section in STUDY_TEXT, section


def test_results_table_keys_present():
    for needle in ("7 121.5", "7 867", "696.5", "588", "12 617.5",
                   "1 795.5", "32/42", "46 s", "burst_lander round 1",
                   "READY-PATCH", "test_git48_landed_seat_refill_lag_1214.py"):
        assert needle in STUDY_TEXT, needle


def test_ranked_recipe_winner_named():
    assert "Winner: Option A" in STUDY_TEXT
    assert "4.70" in STUDY_TEXT


def test_files_of_root_cause_measured():
    """The parser facts that drew the round-1 FIX, re-measured on this HEAD."""
    prose = ("## FILES\n- One new file per seat: studies/<seat>-<slug>-1214.md "
             "per allocation above (only changed file for your row).\n")
    assert files_of(prose) == ["One"]
    seat = "## FILES\n- git48 landed-seat-refill-lag: refill lag\n"
    assert files_of(seat) == ["git48"]
    assert files_of(prose + seat) == ["One", "git48"]
    plain = "## FILES\nstudies/git48-landed-seat-refill-lag-1214.md (new)\n"
    assert files_of(plain) == ["studies/git48-landed-seat-refill-lag-1214.md"]


def test_derived_arithmetic_recomputed():
    # Case-batch lags to the 2026-12-14T08:43:03Z probe (git stamps, tier M).
    case_lags = [801, 724, 714, 710, 683, 681, 667, 659]
    assert statistics.median(case_lags) == 696.5
    assert round(sum(case_lags) / 60, 1) == 94.0
    # Missed-six lags (prev landing -> next landing-visible filing).
    missed = [5985, 11366, 9437, 13883, 13965, 13869]
    assert statistics.median(missed) == 12617.5
    assert round(sum(missed) / 60, 1) == 1141.8
    # Feed gaps on 2026-12-14 (tier M), chronological.
    gaps = [2638, 1791, 2691, 901, 902, 1784, 2716, 1800]
    assert statistics.median(gaps) == 1795.5
    # Probe -> own row filed: 08:43:03Z -> 08:43:49Z (tiers B->D).
    assert 49 - 3 + 60 * (43 - 43) == 46
    # Ranked-recipe winner arithmetic (criteria D1-D5 as stated).
    assert round(5 * .30 + 5 * .25 + 4 * .20 + 5 * .15 + 4 * .10, 2) == 4.70
    assert round(2 * .30 + 5 * .25 + 5 * .20 + 4 * .15 + 5 * .10, 2) == 3.95
    for needle in ("696.5", "12 617.5", "1 795.5", "4.70"):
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
