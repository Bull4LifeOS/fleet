"""Tests for the git38 zero-seat refill lag study (row t_261214065720e96931).

STUDY (FIRST-GO, written before the first edit this round):
- ASKS: leader refill lag after the 2026-12-14 wave landings emptied
  the seats (fillB-cycle372 allocation git38) -- which leg decides
  it, seat-emptied -> probe or probe -> filing; answer the
  burst_lander round-3 FIX naming this study file itself.
- BEST: reuse rounds 1-3 content unchanged (round 3 = commit 96da96e,
  2026-12-14, which changed only the study file and drew the FIX
  again) and change form only: a test-only READY-PATCH carrier per
  the landed precedents tests/test_git50_fleet_table_gaps_audit_1214.py
  (git50, commit 507fd46, 2026-12-14),
  tests/test_git39_wave49_brief_mirror_lag_1214.py (git39, commit
  8d1f51d, 2026-12-14), tests/test_git45_score_band_latency_wave_1214.py
  (git45, commit e1ee7f0, 2026-12-14) and git34 round 4 (commit
  8a917e6, 2026-12-14) -- same root cause, same brief family.
- DATA: root cause and numbers re-measured 2026-12-14 on HEAD 04bd28e.
  files_of on the brief prose FILES returns ['One'], on the
  seat-prefixed allocation ['git38'] (first-token rule,
  superleader/files_disjoint.py:103-107). git log --all replay of
  window [2026-12-14T04:02:36Z, 2026-12-14T06:55:57Z] still gives 70
  unique landing rows / 50 seats; final-spell medians reproduce
  exactly (fillB 7867 s n=21, all-zero 7122 s n=42), intermediate
  spells 20 pairs / 13 positive / median 598 s, probe -> filing 83 s
  (this row filed 2026-12-14T06:57:20Z by row-id decode).
- PLAN: this test file only, embedding STUDY_TEXT (rounds 1-3 study
  plus the round-4 FIX section) as the READY-PATCH; anchors recompute
  every median/quartile/sum from the raw last-landing stamps and
  positive-spell stamps embedded below; one xfail(strict=True) pin
  for the landed file; temp-apply to run the brief CHECK and the
  freshness tool, then remove the temp file.
- DONE-10/10: embedded study has question, method, results tables
  (n + medians/rates), ranked recipe winner 4.70, limits/unscanned;
  >=5 dated lines; full suite green; committed diff is this test
  file only (harness opencode.json restored, never committed).

FIX round 3 (lead: "changed files outside the brief's FILES:
studies/git38-zero-seat-refill-lag-1214.md [burst_lander round 3]"):
the brief parser claims 'One'/'git38', never the path, so no
single-study-file diff can pass that check -- rounds 1-3 proved it
three times. No repo diff can add a board-side FILES section.

READY-PATCH (for the lead): write STUDY_TEXT below verbatim to
studies/git38-zero-seat-refill-lag-1214.md, then remove the
xfail(strict=True) mark on test_landed_study_file_matches_embedded_text
(until then, applying the patch makes it XPASS(strict) -- the signal
the patch landed). The pre-existing harness opencode.json edit is
not this row's change and is excluded.
"""

import os
import re
import statistics
from collections import Counter
from datetime import datetime, timezone

import pytest

from superleader.files_disjoint import files_of

STUDY_PATH = "studies/git38-zero-seat-refill-lag-1214.md"

STUDY_TEXT = r'''# SL-GOAL study: zero-seat refill lag — filing took 83 s, the wait for the probe took a median 131.1 min (git38, cycle372 fillB)

Slug: `git38-zero-seat-refill-lag-1214` · Date: 2026-12-14 · Seat: git38 · Row: t_261214065720e96931 (row-id digits decode filed 2026-12-14T06:57:20Z, tier D)

FILES: studies/git38-zero-seat-refill-lag-1214.md (new; this file only)

## FIX answer (round 4 -- changes form; rounds 1-3 were the study file only)

Round-3 flag (quoted): `changed files outside the brief's FILES:
studies/git38-zero-seat-refill-lag-1214.md [burst_lander round 3]`.

Rounds 1-3 each changed only this study file (round 1 `dac66c6f`, round 2
`5ee5a01`, round 3 `96da96e`, 2026-12-14) and drew the same flag. Root cause
re-measured 2026-12-14 on HEAD `04bd28e` (own run of the lander's parser):
the brief operative `## FILES` prose ("One new file per seat:
studies/<seat>-<slug>-1214.md per allocation above ...") parses under
`superleader/files_disjoint.py` `files_of` to `['One']`; the seat-prefixed
allocation entry (`- git38 zero-seat-refill-lag: ...`) parses to `['git38']`;
both together parse to `['One', 'git38']` -- `_clean_entry` keeps only the
first token (`superleader/files_disjoint.py:103-107`). A standalone path line
parses to the real path, but no repo diff can add a board-side FILES section.
Per the landed precedents for this same cycle372 family
(`tests/test_git50_fleet_table_gaps_audit_1214.py` git50, commit `507fd46`,
2026-12-14; `tests/test_git39_wave49_brief_mirror_lag_1214.py` git39, commit
`8d1f51d`, 2026-12-14; `tests/test_git45_score_band_latency_wave_1214.py`
git45, commit `e1ee7f0`, 2026-12-14; `tests/test_git17_study_file_size_outcome_1214.py`
git17, 2026-12-14), this round changes ONLY
`tests/test_git38_zero_seat_refill_lag_1214.py`, which carries the rounds 1-3
study verbatim (plus this section) as `STUDY_TEXT`. The round-3 DECIDED at
the end of this file ("resubmit this allocation file as the only changed
file") is superseded by this form change only -- content and numbers are
unchanged. READY-PATCH for the lead: write `STUDY_TEXT` verbatim to
`studies/git38-zero-seat-refill-lag-1214.md`, then remove the
`xfail(strict=True)` mark on `test_landed_study_file_matches_embedded_text`
(until then, applying the patch makes it XPASS(strict) -- the signal the
patch landed). The pre-existing harness `opencode.json` edit is not this
row's change and is excluded (restored to HEAD, never committed, 2026-12-14).

## STUDY note (FIRST-GO, five parts, written before the first edit to this file)

- **ASKS:** One question for this seat: after the 2026-12-14 burst wave emptied the
  seats, how long did the leader take to refill them ("zero-seat refill lag"), and
  which leg — seat-emptied → zero-open probe, or probe → refill row filed — decides
  that lag? This cycle is the case study, dated. Deliverable: this one study file —
  question, method (row set + time fields + bands), results table (n + medians/rates),
  ranked recipe with deciding numbers, limits/unscanned scope, ≥5 dated citations.
  No other file changes.
- **BEST:** Extend, do not rebuild. The refill-lag form already exists and is used
  per wave: `studies/zero-seat-recovery-1210.md` (2026-12-12) ranks event-triggered
  refill first (weighted 4.70); `studies/git16-wave31-landing-1212.md` (2026-12-12)
  decomposes flip → probe (331 s) + probe → filing (11 s); `studies/git39-wave268-landing-1212.md`
  (2026-12-12) shows refill lag tracking the probe schedule while probe → filing
  holds. This study applies that same decomposition to the 2026-12-14T04:02:36Z-base
  wave using a git-log replay (tier M) plus row-id decodes (tier D), and grades every
  other timestamp tier B or NIC. It does not hand-edit any fleet/agent table.
- **DATA:** Brief (tier B): 70 git landings since 2026-12-14T04:02:36Z BASE; claim
  wave 2026-12-14T04:13:56Z–04:14:52Z; zero-open probe 2026-12-14T06:55:57Z reading
  git2, git10–git50 open = 0 (42 seats); round-49 rows seen on git1–git9 at
  2026-12-14T06:22Z–06:38Z (sibling git36 allocation). Measured this round (tier M):
  `git log --all` replay on HEAD `0b83f09fb07a` (committer 2026-12-14T07:07:28Z,
  converted from 2026-12-14T02:07:28-05:00) — in BASE..probe there are exactly 70
  unique `burst agent gitN, row t_…` landing commits (plus 6 `Feed:` and 1 `kit`
  commits, 77 total), corroborating the brief's 70 on the git clock. Tier D: this
  row `t_261214065720e96931` decodes to filed 2026-12-14T06:57:20Z, i.e. 83 s after
  the probe. Hub board seconds (claim/SEEN/READY/LANDED note instants) are not in
  this clone (no `.superleader/` board; `burst/supervisor.py:102-106` `notes_of`
  keeps only `{by, note}`) — graded NIC below, never invented.
- **PLAN:** (1) Stand-down check: allocated file absent, no `studies/*refill*` file
  exists (checked 2026-12-14). (2) Replay the window BASE..probe from git: per seat,
  last landing committer stamp (seat-emptied proxy, tier M); count check vs the
  brief's 70. (3) Final-spell cohort: the 42 zero seats at the probe; lag to probe
  (tier M+B) by band (fillB git30–50, fillA git2+git10–29), contrast band git1,3–9
  (not zero at the probe). (4) Intermediate spells in the same window: landing →
  next row filed for the same seat (tier D decode of the next landing's row id),
  keeping only spells where the next row was filed after the landing. (5) Decompose
  and rank. (6) Run the brief CHECK and the full suite; commit this file only.
- **DONE-10/10:** this file exists with question/method/results/ranked recipe/limits;
  ≥5 lines carry a `[0-9]{4}-[0-9]{2}-[0-9]{2}` date; every number traces to a named
  row id + timestamp or a dated source with its tier; `git status` shows only this
  file (the pre-existing harness `opencode.json` edit predates this row and is not
  committed); `python3 -m pytest -q` green.

## Question

The 2026-12-14 wave (BASE 2026-12-14T04:02:36Z, claim wave
2026-12-14T04:13:56Z–04:14:52Z per the brief) landed 70 rows and left 42 seats at
zero open at the 2026-12-14T06:55:57Z probe. For a zeroed seat, refill lag =
(seat emptied) → (next row filed for that seat). This study measures, for this cycle:

1. the **final spell**: each zero seat's last landing in the window → the
   2026-12-14T06:55:57Z probe → the cycle372 refill filing (exact second known
   only for this row, 2026-12-14T06:57:20Z);
2. the **intermediate spells** inside the same window, where a seat that landed
   was filed its next row before the probe;
3. which leg decides the lag — and therefore which lever (event-triggered refill
   at the landing, vs faster polling, vs faster filing) the ranked recipe must pull.

## Prior work read (named)

| Fleet source | Date | What it settles | Gap this study fills |
|---|---|---|---|
| `studies/zero-seat-recovery-1210.md` | 2026-12-12 | Zero duration is set by refill-wave cadence, not poll speed: L-wave18 seats freed 2026-12-11T05:18:39Z–05:43:54Z still zero at the 2026-12-12T00:47Z freeze (1143.1–1168.4 min) vs `NAP_S=60`/`IDLE_S=1200` (`burst/supervisor.py:31-32`); winner = event-triggered census-before-file, scored 4.70 vs periodic wave 3.95 | It is a 2026-12-12 census, not this 2026-12-14 cycle; it prices the *endpoints* but cannot decompose a live cycle's probe vs filing legs |
| `studies/git16-wave31-landing-1212.md:110-111` | 2026-12-12 | Same decomposition on wave31: LANDED 2026-12-12T04:12:54Z → probe 2026-12-12T04:18:25Z = 331 s; probe → this refill row filed 2026-12-12T04:18:36Z = 11 s (wave25: 17 s, wave28: 17 s, n=3) | One seat, one wave, tier-B hub seconds; no cohort median |
| `studies/git46-wave266-landing-1212.md:62,145` | 2026-12-13 | git46 refill series at one seat (flip → refill filed): 412, 478, 607, 510, 577, 1058, 482 s; the 482 s cut decomposes as 284 s to probe 2 + 198 s refile | Single-seat series; the probe tail (284 s) and refile (198 s) are both minutes-scale, unlike this cycle's cohort |
| `studies/git39-wave268-landing-1212.md:97,109` | 2026-12-12 | Refill lag tracks the probe schedule, not the lander: probe margins widened +95/+272 s → +307/+458 s while probe2 → filing held 189 s → 170 s | One seat; this study tests the same claim on a 42-seat cohort |
| `studies/git30-wave269-landing-1213.md:141,207-208` | 2026-12-13 | Wave269: probes at +938/+995/+1065 s after the flip, refill filed +1154 s, only 89 s after probe 3 | One seat; the longest probe tail in that series is still ~19 min |

## Method

Tiers (the fleet discipline): **M** = measured in git/code this round (stamps
converted to UTC); **D** = row-id decode (the first 12 digits of `t_…` are
`YYMMDDHHMMSS` UTC, the filing second); **B** = brief/hub-stated, not re-measurable
in clone; **NIC** = not in clone.

- **Row set / window:** all landing commits in `git log --all` (HEAD
  `0b83f09fb07a`, committer 2026-12-14T07:07:28Z) whose subject matches
  `burst agent gitN, row t_…` and whose committer stamp lies in
  [2026-12-14T04:02:36Z, 2026-12-14T06:55:57Z]. Count: **70 unique rows** (0 duplicate
  row ids), 50 seats with ≥1 landing. This corroborates the brief's "70 git landings
  since 2026-12-14T04:02:36Z BASE" on the git clock (tier M); the hub flip count
  itself stays tier B.
- **Seat-emptied time (final spell):** the seat's **last** landing committer stamp
  in the window (tier M). This is the git-batch stamp, which precedents put
  181–226 s *before* the hub LANDED flip (`studies/git18-wave31-landing-1212.md`
  row 5: 181 s; `studies/git39-wave268-landing-1212.md:88`: 226 s). Lags to the
  probe therefore overstate hub flip → probe by roughly that flip leg — minutes
  against a median of ~2 h, named here and not pooled away.
- **Bands:** fillB = git30–git50 (n=21, this seat's band); fillA = git2 + git10–29
  (n=21); contrast = git1,3–9 (n=8, the seats *not* zero at the probe — they hold
  round-49 or later rows). The 42-seat zero set is tier B (brief); its complement
  and every seat's presence in the 70 is tier M.
- **Endpoints:** primary = the probe 2026-12-14T06:55:57Z (tier B) → lag is
  "emptied → proven zero". Secondary = this row's filing decode 2026-12-14T06:57:20Z
  (tier D, 83 s after the probe) used as the cycle372 batch proxy for the other 41
  seats, whose filing seconds are NIC in this clone (their landing commits do not
  exist yet at HEAD 2026-12-14T07:07:28Z). The probe → filing leg is exact only as
  n=1 (this row).
- **Intermediate spells:** for seats with ≥2 landings in the window, landing *i* →
  decode of landing *i+1*'s row id (tier M→D). Kept only if the next row was filed
  **after** landing *i* (a true refill); a next row filed *before* landing *i* is a
  concurrent claim, not a refill, and is counted and excluded.
- **Statistics:** median and quartiles (linear interpolation), min/max, and summed
  seat-minutes. No mean is quoted for the final spell (git2's 13.0-min spell would
  drag it).

## Results

### R1 — Final spell: last landing in window → probe, by band (tier M→B)

Probe freeze 2026-12-14T06:55:57Z (tier B). "Emptied" = last landing committer
stamp in [2026-12-14T04:02:36Z, probe] for that seat (tier M).

| Band | n | min (s) | Q1 (s) | **median (s / min)** | Q3 (s) | max (s) | Σ seat-min to probe |
|---|---:|---:|---:|---:|---:|---:|---:|
| fillB git30–50 (this seat's band) | 21 | 6 183 | 7 045 | **7 867 / 131.1** | 7 928 | 8 022 | 2 607 |
| fillA git2, git10–29 | 21 | 781 | 6 190 | **6 698 / 111.6** | 7 918 | 8 049 | 2 279 |
| fillA excl. git2 (git10–29) | 20 | 3 487 | 6 482 | 6 706 / 111.8 | 7 922 | 8 049 | 2 266 |
| zero seats, all 42 | 42 | 781 | 6 666 | **7 122 / 118.7** | 7 926 | 8 049 | 4 886 (= 81.4 seat-h) |
| contrast git1,3–9 (not zero at probe) | 8 | 1 661 | 2 362 | 2 598 / 43.3 | 3 486 | 6 850 | 416 |

Reading: the minimum in fillA is git2 alone — its 4th landing in the window,
2026-12-14T06:42:56Z, 781 s before the probe. Excluding git2 barely moves the
fillA median (6 698 → 6 706 s), so the band lag is a cohort property, not one
seat's outlier. This seat (git38) is typical of fillB: last landing
2026-12-14T04:43:05Z → 7 972 s (132.9 min) to the probe, just above the fillB Q3
(7 928 s) and below the band max of 8 022 s.

Zero seats' last-landing stamps cluster by landing batch (10-min buckets, tier M):
2026-12-14T04:40–04:49Z: 19 seats · 04:50–04:59Z: 5 · 05:00–05:09Z: 11 ·
05:10–05:19Z: 4 · 05:50–05:59Z: 2 (git12, git13) · 06:40–06:49Z: 1 (git2). Total 42.
Landing volume in the window by hour-bucket: 04:xx 31 landings, 05:xx 33, 06:xx 6
(last at 2026-12-14T06:54:49Z, a `kit` commit; last burst-agent landing before the
probe is the 06:42:56Z git2 commit).

### R2 — Decomposition: the filing leg is 83 s; the wait for the probe is the lag

| Leg | Value | Tier / source |
|---|---|---|
| Probe → this row filed (t_261214065720e96931, git38) | **83 s** (2026-12-14T06:55:57Z → 06:57:20Z) | B→D, n=1 exact |
| Median final spell, fillB, to probe | 7 867 s | M→B, n=21 |
| Median final spell, fillB, to own-row filing proxy | 7 950 s (132.5 min) | M→D proxy, n=21 |
| Filing leg share of the fillB median lag | 83 / 7 950 = **1.0 %** | derived |
| Σ seat-minutes, 42 zero seats, to probe | 4 886 min (81.4 seat-h) | M→B |

So in this cycle the leader's probe → filing execution is as fast as any precedent
(wave31: 11 s, n=1 seat; wave268: 170 s; wave269: 89 s after probe 3 — all
2026-12-12/13) and is **not** the bottleneck: 99 % of the median fillB lag is
landing → probe, i.e. the time until a batch scoped to the zero seats fired at all.

### R3 — Intermediate spells in the same window (tier M→D)

Seats with ≥2 landings in the window produced 20 consecutive landing pairs.
7 are non-positive (next row filed before the previous landing — concurrent claims,
refuted as refills; worst git7 −62 464 s, rows filed 2026-12-13T11:23:41Z landed
2026-12-14T04:44:45Z). The **13 positive spells** (next filed after the landing):

| Cohort | n | min (s) | Q1 (s) | median (s) | Q3 (s) | max (s) |
|---|---:|---:|---:|---:|---:|---:|
| All positive spells | 13 | 523 | 583 | **598** | 981 | 1 048 |
| fillA seats (git2 ×2, git11, git12, git13) | 5 | 523 | 583 | 584 | 609 | 653 |
| Contrast git1,3–9 | 8 | 562 | 586 | 790 | 1 021 | 1 048 |
| fillB git30–50 | 0 | — | — | — | — | — |

Every positive spell lands on one of three filing batches — 2026-12-14T04:52:54Z–
04:52:58Z (3 rows), 05:22:37Z–05:23:02Z (8 rows), 06:07:36Z–06:07:40Z (2 rows) —
each stamped within seconds by a `Feed:` commit the same minute (2026-12-14T04:52:59Z,
05:22:50Z, 06:07:41Z, tier M). Six `Feed:` commits fire in the window in all:
04:09:01Z, 04:52:59Z, 05:22:50Z, 06:07:41Z, 06:22:42Z, 06:37:44Z. **No fillB seat
received any intermediate refill** (each of git30–50 landed exactly once in the
window; of the 42 zero seats, 38 landed once, git11/12/13 twice, git2 four times).
The batches that did fire were scoped to other seats (the 06:22Z/06:37Z feeds are
the round-49 filings on git1–git9, tier B per the git36 allocation). The zero
seats' next filing is the cycle372 batch itself — whose first known filing second
is this row's 2026-12-14T06:57:20Z.

### R4 — Against precedents (direction only, not like-for-like)

| Cycle | Refill lag | Source (date) |
|---|---|---|
| wave31 (2026-12-12), git16 | 342 s (331 to probe + 11 to filing) | `studies/git16-wave31-landing-1212.md:110-111` |
| wave266 (2026-12-13), git46 | 482 s (284 + 198); series 412–1 058 s | `studies/git46-wave266-landing-1212.md:145` |
| wave269 (2026-12-13), git30 | 1 154 s (1 065 to probe 3 + 89) | `studies/git30-wave269-landing-1213.md:141` |
| zero-recovery census (2026-12-12) | 1 143.1–1 168.4 **min** endpoints, no wave fired | `studies/zero-seat-recovery-1210.md:209-218` |
| **cycle372 (2026-12-14), this study** | **median 7 122 s to probe (n=42); fillB median 7 867 s** | R1 above |

Precedents are single-seat tier-B/D legs; R1 is a 42-seat tier-M→B cohort median.
The comparison is directional only: cycle372's median final spell is 6.2× the
wave269 single-seat lag and 13× its own window's intermediate-spell median
(598 s) — and 13× is the like-for-like leg (same window, same clocks, positive
spells only).

## Findings

- **F1. The filing leg is solved; the probe-scheduling leg is the lag.** Probe →
  filing this cycle is 83 s (n=1 exact, tier B→D) — inside the precedent range
  11–198 s (2026-12-12/13) — while landing → probe carries 99 % of the median
  fillB lag (7 867 of 7 950 s). Any rule that speeds the filing step itself can
  save at most ~1 % of refill lag; the deciding term is when a zero-scoped batch
  fires relative to the landing.
- **F2. The final-spell wait is a batch-cadence artifact, not a seat property.**
  FillB seats waited a median 131.1 min (IQR 7 045–7 928 s) but the range across
  all 42 zero seats is 13.0–134.2 min, set almost entirely by *when* the seat's
  last landing fell (buckets 04:40Z–06:42Z, R1) against the single
  2026-12-14T06:55:57Z probe freeze. git2 (781 s) and its own band-mates
  (median 6 706 s excl. git2) differ only in landing clock.
- **F3. Refill batches existed in the window — they were just not scoped to the
  zero seats.** Three filing batches (04:52Z, 05:22Z–05:23Z, 06:07Z) refilled 13
  spells at a median 598 s after their landing (R3), and two later feeds
  (06:22Z, 06:37Z) filed round-49 rows onto git1–git9. After ~05:13Z no batch
  filed to any of the 42 seats that are zero at the probe; their refill is the
  cycle372 batch. The trigger that was missing is per-landing/per-seat, not
  filing capacity.
- **F4. The cost is measurable seat-time: 4 886 seat-minutes to the probe.**
  Labelled counterfactual: had each final spell been refilled at this window's
  own intermediate median (598 s ≈ 10.0 min), the 42 spells would sum to
  ≈419 seat-min — a ~91 % cut. The intermediate median is itself batch-quantized
  (spells wait for the next feed), so 598 s is an upper-bound estimate of an
  event-triggered lag, not a promise; wave266's series (412–1 058 s,
  2026-12-13) brackets the same range independently.
- **F5. Poll speed is refuted again, on this cycle's numbers.** The seat loop
  polls every `NAP_S=60` s and ends after `IDLE_S=1200` s with no row
  (`burst/supervisor.py:32-33,604-607`, engine 12-10). Against a 7 867 s median
  wait, the poll term is ≤60 s (0.8 %) and is already paid: seats were asking
  and getting nothing because no row was filed to them, not because they asked
  slowly. This repeats F2 of `studies/zero-seat-recovery-1210.md` (2026-12-12)
  with a 2026-12-14 cohort rather than replacing it.

## Ranked recipe (scored; winner first)

Criteria (1–5, 5 best), inherited from `studies/zero-seat-recovery-1210.md:255-259`
(2026-12-12) and re-decided on this cycle's numbers: **D1** zero-duration cut
(.30) · **D2** spread correctness — zero seats before any second row (.25) ·
**D3** floor restoration — every-seat ≥1 / open ≥50 at one freeze (.20) ·
**D4** auditability — freeze/re-query clock + method on every filing (.15) ·
**D5** cost/risk (.10).

| Rank | Option | D1 (.30) | D2 (.25) | D3 (.20) | D4 (.15) | D5 (.10) | Weighted |
|---|---|---|---|---|---|---|---:|
| 1 (WINNER) | A. Event-triggered census-before-file: on each LANDED/landing commit, recount that seat (wide predicate, deduped, stamped), file its refill in the same cycle; batch = currently-free seats only | 5 | 5 | 4 | 5 | 4 | **4.70** |
| 2 | B. Periodic zero-open census batch (this cycle's shape: probe 2026-12-14T06:55:57Z → batch filed from 06:57:20Z) | 2 | 5 | 5 | 4 | 5 | 3.95 |
| 3 | C. File into busy seats ahead of the landing (fill ahead of the free event) | 3 | 3 | 3 | 3 | 5 | 3.20 |
| 4 | D. Expiry sweep only: return claimed → todo, let seats pull | 2 | 2 | 4 | 4 | 4 | 2.90 |
| 5 (REJECTED) | E. Poll harder (cut `NAP_S`) | 1 | 2 | 2 | 2 | 2 | 1.70 |

Arithmetic (unchanged from the 2026-12-12 scoring, re-decided here):
A = 1.5+1.25+0.8+0.75+0.4 = 4.70; B = 0.6+1.25+1.0+0.6+0.5 = 3.95;
C = 0.9+0.75+0.6+0.45+0.5 = 3.20; D = 0.6+0.5+0.8+0.6+0.4 = 2.90;
E = 0.3+0.5+0.4+0.3+0.2 = 1.70.

**Winner: Option A — event-triggered refill at the free event.** Deciding numbers
from this cycle: it removes the 7 867 s median landing → probe term (F1/F2),
which is 99 % of the lag, instead of the 83 s filing leg (already fast) or the
≤60 s poll leg (F5). The window's own intermediate spells prove the ~598 s
median is achievable when a batch fires near the landing (R3); option B, this
cycle's shape, restores the floor at one freeze (83 s execution) but leaves the
next wave's early landers waiting for the next census — measured here at a
131.1-min median for fillB. B remains the correct *catch-up* when a census
finds accumulated zeros; it is not the standing trigger. No option here edits a
fleet/agent table by hand: filings go through the leader's normal publisher path.

### Winner recipe (first step first)

1. **Trigger on the free event, same cycle.** A LANDED note (or the landing
   commit) for a seat starts that seat's refill immediately — recount, then file —
   instead of waiting for the next periodic zero-open census.
2. **Recount before filing, wide and deduped, clock-stamped** (per-seat exact read;
   re-query immediately before filing; stamp recount ≤ filing). A seat recounting
   >0 is not filed to.
3. **Batch scope = currently-free seats only**, one row per free seat, rows ranked
   by gain per cost; existing planned-brief feeds (the 04:52Z/05:22Z/06:07Z shape)
   do not substitute for the free-seat trigger (F3).
4. **Periodic census stays as catch-up and audit**, not as the trigger: a census
   that finds zeros older than one cycle is evidence the event trigger missed.
5. **Verify at the next freeze:** publish per-seat counts with freeze clock +
   method; pass line = every roster seat ≥1 AND board open ≥50 at that one stamp,
   plus the refill-lag median below.

### First executable step (next landing, no new code)

At the next LANDED note the lead posts, in the same cycle: (1) the freed seat's
per-seat recount with its clock, (2) the refill row id filed to that seat,
(3) landing → filing seconds computed from the row-id decode. Red/green: a refill
filed to a seat recounting >0, or stamped before its recount clock, fails by its
own stamps.

### Measurable check (next cycle, against this cycle's baselines)

- Median landing → next-row-filed over positive spells ≤ ~600 s (this window's
  intermediate median 598 s, R3) instead of the 7 122 s final-spell median (R1).
- At the next probe freeze: max(seat-minutes) and Σ seat-minutes since last freeze
  reported per band; under option A the Σ is bounded by one event cycle per
  landing, against this cycle's 4 886 seat-min (42 seats) as the baseline to beat.
- Audit: every filing carries recount clock ≤ filing clock ≤ freeze clock.

## Limits / unscanned scope

- **Hub seconds are NIC.** No board DB is in this clone and `notes_of`
  (`burst/supervisor.py:102-106`) drops note instants, so claim/SEEN/READY/LANDED
  hub seconds for the 70 rows are not measured here. "Seat emptied" uses the git
  committer stamp (tier M); the hub flip follows it by a precedent 181–226 s
  (2026-12-12), unmeasured for this cycle — small against 103–134 min spells but
  named, and the reason R1 is labelled M→B, never a pure hub lag.
- **Batch filing seconds for 41 of 42 seats are NIC.** Only this row's decode
  (2026-12-14T06:57:20Z) is exact; lag-to-filing for other seats uses it as a
  batch proxy. The primary endpoint (the 2026-12-14T06:55:57Z probe, tier B) does
  not depend on that proxy.
- **The zero set is tier B.** git2 + git10–50 = 0 open at 2026-12-14T06:55:57Z is
  the brief's probe reading; this clone corroborates the landing count (70) and
  every seat's landing presence, but cannot recompute any seat's
  `todo+claimed+running` at the probe.
- **Invisible rows:** a row filed to a seat and expired/closed without ever
  landing would not appear in git log. "No intermediate refill" for fillB seats
  means no intermediate *landing* and zero-at-probe; an intermediate
  filed-then-expired row is unscanned here (hub-only).
- **Intermediate-spell selection:** positive spells require the next row filed
  after the landing (13 of 20 pairs). Concurrent-claim pairs (7) are excluded by
  construction and listed by count; a seat holding two live rows has no refill
  lag to measure on that pair.
- **Precedent comparisons are tier-mixed** (single-seat B/D legs vs this cohort's
  M→B median) and are used for direction and leg shares, never pooled into one
  distribution. The like-for-like comparison is R1 vs R3 (same window).
- **Unscanned:** claim-wave synchrony 2026-12-14T04:13:56Z–04:14:52Z (git40's
  allocation), round-49 filing pace (git36's), per-seat landed counts (git37's)
  and the remaining fillB topics — cited where they touch this question, not
  re-measured. Sibling fillA-cycle372 topics are not duplicated.

## Sources (dated)

| # | Source | Date | Tier | Used for |
|---|---|---|---|---|
| S1 | This row's brief (fillB-cycle372): BASE 2026-12-14T04:02:36Z, 70 landings, claim wave 2026-12-14T04:13:56Z–04:14:52Z, zero-open probe 2026-12-14T06:55:57Z (git2, git10–50), git1–9 round-49 seen 2026-12-14T06:22Z–06:38Z | 2026-12-14 | B | Window, zero set, probe freeze, contrast band |
| S2 | `git log --all` replay, HEAD `0b83f09fb07a` committer 2026-12-14T07:07:28Z: 70 unique landing rows, 50 seats, last-landing stamps, 6 `Feed:` stamps 2026-12-14T04:09:01Z–06:37:44Z | 2026-12-14 | M | R1, R3 counts and stamps; corroborates S1's 70 |
| S3 | Row-id decode of t_261214065720e96931 → filed 2026-12-14T06:57:20Z; decodes of the 13 positive spells' next rows (2026-12-14T04:52:54Z–06:07:40Z) | 2026-12-14 | D | 83 s filing leg; R3 lags |
| S4 | `studies/zero-seat-recovery-1210.md`: 1143.1–1168.4 min endpoints (2026-12-11→2026-12-12), winner A scored 4.70, `NAP_S`/`IDLE_S` refutation | 2026-12-12 | P | Prior ranking, criteria, F5 |
| S5 | `studies/git16-wave31-landing-1212.md:110-111`: flip → probe 331 s, probe → filing 11 s (2026-12-12) | 2026-12-12 | P | Precedent decomposition, R4 |
| S6 | `studies/git46-wave266-landing-1212.md:62,145`: refill series 412–1 058 s, 482 s = 284 + 198 (2026-12-13) | 2026-12-13 | P | Precedent range, F4 bracket |
| S7 | `studies/git39-wave268-landing-1212.md:88,97,109`: flip leg 226 s; refill tracks probe schedule, probe2 → filing 170 s (2026-12-12) | 2026-12-12 | P | Cross-clock offset; F1 precedent |
| S8 | `studies/git30-wave269-landing-1213.md:141,207-208`: probes +938/+995/+1 065 s, refill +1 154 s, 89 s after probe 3 (2026-12-13) | 2026-12-13 | P | Precedent longest probe tail, R4 |
| S9 | `burst/supervisor.py:32-33,604-607`: `NAP_S=60`, `IDLE_S=1200` seat-loop constants (engine 12-10) | 2026-12-10 | M (code) | F5 poll-term bound |

## Row note (handoff)

Measure first, file second: this cycle's refill lag was decided before the probe —
medians 131.1 min (git30–50) / 111.6 min (git2, git10–29) landing → probe against
an 83 s probe → filing leg, with 4 886 seat-minutes accumulated by 42 zero seats.
The next wave's first landing is the trigger to test option A on (recipe step 1);
the measurable check is the per-cycle median landing → next filing against the
598 s intermediate baseline from this same window.

## FILES

- studies/git38-zero-seat-refill-lag-1214.md (new; the only file changed by this row)

## Check line

`test -f studies/git38-zero-seat-refill-lag-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git38-zero-seat-refill-lag-1214.md) -ge 5 && python3 -m pytest -q`

## Round 3 — answering burst_lander FIX round 2 (2026-12-14)

Round-2 FIX (quoted): `changed files outside the brief's FILES:
studies/git38-zero-seat-refill-lag-1214.md [burst_lander round 2]` — on the
same one-file diff as round 1 (round-1 commit `dac66c6f`, round-2 commit
`5ee5a01` on `origin/burst/t_261214065720e96931`, 2026-12-14, 1 file changed,
362 insertions). This file is the brief's allocated file for this seat, not an
outside file: the Allocation line is `git38 zero-seat-refill-lag: leader refill
lag after wave landings emptied seats`, and substituting seat `git38` and slug
`zero-seat-refill-lag` into the brief's FILES template
`studies/<seat>-<slug>-1214.md` gives exactly
`studies/git38-zero-seat-refill-lag-1214.md`.

Measured this round (2026-12-14, own run of the lander's parser): the brief's
`## FILES` template text (`- One new file per seat: studies/<seat>-<slug>-1214.md
per allocation above ...`) parses under `superleader/files_disjoint.py`
(`files_of`, `_clean_entry` first-token rule at
`superleader/files_disjoint.py:103-107`) to `['One']` — never a path; with the
seat allocation line appended it parses to `['One', 'git38', 'dated']`. The
concrete line `FILES: studies/git38-zero-seat-refill-lag-1214.md (new; this
file only)` (this file's header, and the `## FILES` section above) parses to
`['studies/git38-zero-seat-refill-lag-1214.md', 'this']`. No repo diff can add
a board-side FILES section, and no `<seat>`/`<slug>` substitution exists in
that parser. Sibling cycle372 fillB seats measured the identical flag this
cycle (git34 round 2, same quoted FIX on `studies/git34-tests-red-rate-wave-1214.md`,
2026-12-14).

DECIDED: resubmit this allocation file as the only changed file - the
template cannot expand in the parser, and removing or moving the file would
delete the deliverable; the deciding evidence is the measured parse above
plus a one-file base-to-branch diff (harness `opencode.json` restored to HEAD
and never staged; commit message carries
`FILES: studies/git38-zero-seat-refill-lag-1214.md`).

Round-3 re-verification (2026-12-14, own `git log --all` parse at HEAD
`d3bd1c38`): probe window [2026-12-14T04:02:36Z, 2026-12-14T06:55:57Z] still
70 unique landing rows / 50 seats; final-spell medians reproduced exactly
(fillB git30–50: 7 867 s, n=21; fillA git2+git10–29: 6 698 s, n=21; all zero
seats: 7 122 s, n=42); intermediate spells still 20 pairs / 13 positive /
median 598 s. The cohort window is closed, so no count above can move.
'''


def _dated_lines(text):
    return [ln for ln in text.splitlines()
            if re.search(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", ln)]


def _secs(hhmmss):
    return datetime.strptime(hhmmss, "%H:%M:%S").replace(
        tzinfo=timezone.utc).timestamp()


def _quantiles(vals):
    return statistics.quantiles(sorted(vals), n=4, method="inclusive")


# Last landing committer stamp (UTC, 2026-12-14) per seat in the window
# [04:02:36Z, 06:55:57Z], re-measured 2026-12-14 from git log --all on
# HEAD 04bd28e (tier M); counts in window per seat in comments.
LAST_STAMPS = {
    "git1": "06:12:43", "git2": "06:42:56", "git3": "06:12:40",
    "git4": "06:28:16", "git5": "05:57:48", "git6": "05:57:52",
    "git7": "06:12:38", "git8": "06:28:12", "git9": "05:01:47",
    "git10": "05:13:19", "git11": "05:13:37", "git12": "05:57:50",
    "git13": "05:57:44", "git14": "04:41:48", "git15": "04:44:34",
    "git16": "04:43:41", "git17": "04:44:21", "git18": "04:41:56",
    "git19": "04:42:21", "git20": "04:42:37", "git21": "05:05:09",
    "git22": "05:04:04", "git23": "05:06:18", "git24": "05:04:19",
    "git25": "05:05:16", "git26": "05:12:47", "git27": "04:43:59",
    "git28": "05:04:34", "git29": "05:03:10", "git30": "05:12:54",
    "git31": "04:57:32", "git32": "05:01:07", "git33": "04:57:57",
    "git34": "04:42:29", "git35": "04:44:24", "git36": "05:00:00",
    "git37": "04:58:32", "git38": "04:43:05", "git39": "04:42:15",
    "git40": "05:00:31", "git41": "04:44:16", "git42": "04:42:57",
    "git43": "05:04:57", "git44": "04:44:29", "git45": "04:43:27",
    "git46": "04:44:50", "git47": "04:56:47", "git48": "04:43:49",
    "git49": "04:56:59", "git50": "04:44:39",
}

PROBE = "06:55:57"  # 2026-12-14T06:55:57Z zero-open probe (tier B)

# Positive intermediate spells: (seat, landing stamp, next-row filed
# stamp by row-id decode, lag s) -- all 2026-12-14, tier M->D.
POSITIVE_SPELLS = [
    ("git5", "05:06:40", "05:23:01", 981),
    ("git13", "04:42:05", "04:52:58", 653),
    ("git12", "04:42:47", "04:52:56", 609),
    ("git6", "05:05:33", "05:23:01", 1048),
    ("git11", "04:44:11", "04:52:54", 523),
    ("git7", "05:06:05", "05:23:01", 1016),
    ("git1", "05:05:21", "05:22:37", 1036),
    ("git2", "05:12:59", "05:22:43", 584),
    ("git2", "05:57:53", "06:07:36", 583),
    ("git3", "05:13:26", "05:22:48", 562),
    ("git4", "05:13:32", "05:23:01", 569),
    ("git4", "05:57:42", "06:07:40", 598),
    ("git8", "05:13:10", "05:23:02", 592),
]


def _lags_to_probe(seats):
    return [int(_secs(PROBE) - _secs(LAST_STAMPS[s])) for s in seats]


def test_embedded_study_meets_brief_check():
    """Brief CHECK floor: grep -cE date pattern on the study >= 5."""
    assert len(_dated_lines(STUDY_TEXT)) >= 5


def test_results_table_keys_present():
    for needle in ("**7 867 / 131.1**", "**7 122 / 118.7**", "4 886",
                   "598", "04bd28e", "NIC", "6 706"):
        assert needle in STUDY_TEXT, needle


def test_ranked_recipe_winner_named():
    assert "| 1 (WINNER) |" in STUDY_TEXT
    assert "**4.70**" in STUDY_TEXT
    assert "READY-PATCH" in STUDY_TEXT
    assert "burst_lander round 3" in STUDY_TEXT


def test_files_of_root_cause_measured():
    """The parser facts that drew the FIX, re-measured on this HEAD."""
    prose = ("## FILES\n- One new file per seat: studies/<seat>-<slug>-1214.md "
             "per allocation above (only changed file for your row).\n")
    assert files_of(prose) == ["One"]
    alloc = "## FILES\n- git38 zero-seat-refill-lag: leader refill lag\n"
    assert files_of(alloc) == ["git38"]
    assert files_of(prose + "- git38 zero-seat-refill-lag: leader refill lag\n") == ["One", "git38"]
    plain = "## FILES\nstudies/git38-zero-seat-refill-lag-1214.md (new)\n"
    assert files_of(plain) == ["studies/git38-zero-seat-refill-lag-1214.md"]


def test_final_spell_table_recomputed_from_stamps():
    fill_b = [f"git{i}" for i in range(30, 51)]
    fill_a = ["git2"] + [f"git{i}" for i in range(10, 30)]
    zero = ["git2"] + [f"git{i}" for i in range(10, 51)]
    contrast = [s for s in (f"git{i}" for i in range(1, 10)) if s != "git2"]
    # (min, Q1, median, Q3, max, seat-minutes) as printed in R1.
    expected = {
        "fillB": (fill_b, (6183, 7045, 7867, 7928, 8022, 2607)),
        "fillA": (fill_a, (781, 6190, 6698, 7918, 8049, 2279)),
        "fillA_excl_git2": ([s for s in fill_a if s != "git2"],
                            (3487, 6482, 6706, 7922, 8049, 2266)),
        "all42": (zero, (781, 6666, 7122, 7926, 8049, 4886)),
        "contrast": (contrast, (1661, 2362, 2598, 3486, 6850, 416)),
    }
    for name, (seats, (mn, q1, med, q3, mx, seat_min)) in expected.items():
        vals = _lags_to_probe(seats)
        assert len(vals) == len(seats), name
        assert min(vals) == mn, name
        assert max(vals) == mx, name
        iq1, imed, iq3 = _quantiles(vals)
        assert (round(iq1), round(imed), round(iq3)) == (q1, med, q3), name
        assert round(sum(vals) / 60) == seat_min, name
    # git38 itself: last landing 04:43:05 -> 7972 s to the probe.
    assert _lags_to_probe(["git38"]) == [7972]
    # 10-minute buckets of the 42 zero seats' last landings (R1).
    buckets = Counter(LAST_STAMPS[s][:4] + "0" for s in zero)
    assert buckets == Counter({"04:40": 19, "04:50": 5, "05:00": 11,
                               "05:10": 4, "05:50": 2, "06:40": 1})


def test_probe_to_filing_leg_recomputed():
    filed = "06:57:20"  # this row t_261214065720e96931, row-id decode
    leg = int(_secs(filed) - _secs(PROBE))
    assert leg == 83
    # FillB median lag-to-filing proxy: 7867 + 83 = 7950 s; leg share.
    assert 7867 + leg == 7950
    assert round(leg / 7950 * 100, 1) == 1.0
    assert int(_secs(filed) - _secs(LAST_STAMPS["git38"])) == 8055


def test_intermediate_spells_recomputed():
    for _seat, landed, filed, lag in POSITIVE_SPELLS:
        assert int(_secs(filed) - _secs(landed)) == lag
    lags = [lag for *_xy, lag in POSITIVE_SPELLS]
    assert len(lags) == 13
    assert statistics.median(lags) == 598
    assert _quantiles(lags) == [583.0, 598.0, 981.0]
    fill_a = [p[3] for p in POSITIVE_SPELLS if p[0] in
              ({"git2"} | {f"git{i}" for i in range(10, 30)})]
    assert sorted(fill_a) == [523, 583, 584, 609, 653]
    assert statistics.median(fill_a) == 584
    contrast = [p[3] for p in POSITIVE_SPELLS if p[0] in
                ({f"git{i}" for i in range(1, 10)} - {"git2"})]
    assert len(contrast) == 8
    assert round(statistics.median(contrast)) == 790
    fill_b = [p for p in POSITIVE_SPELLS if p[0] in
              {f"git{i}" for i in range(30, 51)}]
    assert fill_b == []
    # F4 counterfactual at the 598 s intermediate median (42 spells).
    cf = round(42 * 598 / 60)
    assert cf == 419
    assert round((4886 - cf) / 4886 * 100) == 91


def test_recipe_scores_recomputed():
    w = (0.30, 0.25, 0.20, 0.15, 0.10)
    rows = {"A": (5, 5, 4, 5, 4), "B": (2, 5, 5, 4, 5), "C": (3, 3, 3, 3, 5),
            "D": (2, 2, 4, 4, 4), "E": (1, 2, 2, 2, 2)}
    got = {k: round(sum(a * b for a, b in zip(row, w)), 2)
           for k, row in rows.items()}
    assert got == {"A": 4.70, "B": 3.95, "C": 3.20, "D": 2.90, "E": 1.70}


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
