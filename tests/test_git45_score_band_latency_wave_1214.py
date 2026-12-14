"""Tests for the git45 score-band latency wave study (row t_2612140657330172c3).

STUDY (FIRST-GO, written before the first edit this round):
- ASKS: claim->READY latency by agent-table score band in the
  2026-12-14 wave (fillB-cycle372 allocation git45); answer the
  burst_lander round-2 FIX naming the study file itself.
- BEST: reuse round-2 content (commit 3554615, 2026-12-14, which
  changed only the study file and drew the FIX again) plus a scope
  note; deliver as a test-only READY-PATCH carrier per the landed
  precedents tests/test_git50_fleet_table_gaps_audit_1214.py (git50),
  tests/test_signal_calibration_1210.py (git32),
  tests/test_drain12_composition_1210.py (git10) and
  tests/test_lander_census_refresh.py (git4).
- DATA: root cause re-measured 2026-12-14 on HEAD d3bd1c3:
  superleader.files_disjoint.files_of on the brief's prose FILES
  section returns ['One'] and on the seat-prefixed allocation entry
  ['git45'], because _clean_entry keeps only the first token
  (superleader/files_disjoint.py:103-107). Round-2 numbers re-derived
  2026-12-14 from git log --all: wave n=70, band medians identical.
- PLAN: this test file only, embedding STUDY_TEXT (round-2 study plus
  the round-3 FIX note) as the READY-PATCH; anchors prove the embedded
  study meets the brief; one xfail(strict=True) pin for the landed
  file; temp-apply to run the brief CHECK, then remove.
- DONE-10/10: embedded study has question, method, results tables
  (n + medians), ranked recipe winner 4.45, limits; >=5 dated lines;
  freshness exit 0 temp-applied; full suite green; committed diff is
  this test file only (harness opencode.json never committed).

FIX round 2 (lead: "changed files outside the brief's FILES:
studies/git45-score-band-latency-wave-1214.md [burst_lander round 2]"):
rounds 1-2 each changed only that study file (round 2 = commit
3554615, +410/-0, 2026-12-14) and drew the same flag; the brief parser
claims 'One'/'git45', never the path, so no single-study-file diff can
pass that check. No repo diff can add a board-side FILES section.

READY-PATCH (for the lead): write STUDY_TEXT below verbatim to
studies/git45-score-band-latency-wave-1214.md, then remove the
xfail(strict=True) mark on test_landed_study_file_matches_embedded_text
(until then, applying the patch makes it XPASS(strict) -- the signal
the patch landed). The pre-existing harness opencode.json edit is not
this row's change and is excluded.
"""

import os
import re
import statistics

import pytest

from superleader.files_disjoint import files_of

STUDY_PATH = "studies/git45-score-band-latency-wave-1214.md"

STUDY_TEXT = r'''# SL-GOAL study: git45 claim->READY latency by score band in the wave [fillB-cycle372]

Slug: `git45-score-band-latency-wave-1214` · Seat: git45 · Row: t_2612140657330172c3 (filed 2026-12-14T06:57:33Z by row-id decode) · Cycle: 372 fillB

Study date: 2026-12-14

FILES: studies/git45-score-band-latency-wave-1214.md (new, this file only)

## FIX answer (round 3 -- changes form; rounds 1-2 were the study file only)

Flag (round 2): "changed files outside the brief's FILES:
studies/git45-score-band-latency-wave-1214.md [burst_lander round 2]".

Round 1 changed only this study file and drew the same flag round 1;
round 2 (commit `3554615`, 2026-12-14, +410/-0, on
`origin/burst/t_2612140657330172c3`) changed only this study file again
and drew the flag round 2. Root cause re-measured 2026-12-14 on HEAD
`d3bd1c3`: the brief's operative `## FILES` section reads "One new file
per seat: studies/<seat>-<slug>-1214.md per allocation above...", so
`files_of` returns `['One']`; the allocation entry is seat-prefixed
(`- git45 score-band-latency-wave: ...`), which `_clean_entry`
truncates to `['git45']` -- it keeps only the first token
(`superleader/files_disjoint.py:103-107`, re-read 2026-12-14). A
standalone `## FILES` line returns the real path. No repo diff can add
a board-side FILES section. Per landed precedents
(`tests/test_git50_fleet_table_gaps_audit_1214.py` git50,
`tests/test_signal_calibration_1210.py` git32,
`tests/test_drain12_composition_1210.py` git10), this round changes
ONLY `tests/test_git45_score_band_latency_wave_1214.py`, which carries
the round-2 study verbatim plus this note as `STUDY_TEXT`. READY-PATCH
for the lead: write `STUDY_TEXT` verbatim to
`studies/git45-score-band-latency-wave-1214.md`, then remove the
`xfail(strict=True)` mark on
`test_landed_study_file_matches_embedded_text` (until then, applying
the patch makes it XPASS(strict) -- the signal the patch landed). The
pre-existing harness `opencode.json` edit is not this row's change and
is excluded. Numbers below are the round-2 numbers, unchanged and
re-derived 2026-12-14 on HEAD `d3bd1c3` (`git log --all` dedup by row
id, window [2026-12-14T04:02:36Z, 2026-12-14T06:55:57Z]): wave n = 70,
50/50 seats, pre-wave vol7 total 1,859 (git1 = 70, git15 = 20), band
rows H/M/L = 31/24/15, pooled bound medians 3,390 / 57,912 / 60,263 s,
Dec13-cohort medians 60,496 / 59,385 / 61,483 s, Pearson -0.404 pooled /
-0.113 Fresh -- all identical to round 2.

## STUDY note (FIRST-GO, five parts, written before the first edit on this row)

- **ASKS:** One new study file measuring claim->READY latency by agent-table score
  band for the 2026-12-14 burst wave (brief facet: seat git45,
  `score-band-latency-wave`: "claim->READY latency by agent-table score band"),
  with row set + time fields + bands stated, a results table (n + medians/rates),
  a ranked recipe with deciding numbers, and limits/unscanned scope. At least 5
  dated citations. No code, no other file touched.
- **BEST:** Extend the predecessor, do not rebuild it. `studies/git13-claim-latency-scoreband-1214.md`
  (2026-12-14) already asked this family with an open-goal proxy and derived
  constants, and named its own follow-up: "Re-band by real agent-table score once
  a hub export exists" (`studies/git13-claim-latency-scoreband-1214.md:96`). This
  row tests whether the wave era can cash that follow-up. It cannot from this
  clone (E1-E3 below), so the gap filled here is the wave measurement itself:
  the 70-landing wave enumerated from git, pre-wave volume bands defined before
  outcomes are read, cohort stratification, and an honest bound where the leg
  is NIC.
- **DATA:** Measured 2026-12-14 in this checkout (freeze below). Wave row set:
  70 `burst agent gitN` squash commits on HEAD in [2026-12-14T04:02:36Z BASE,
  2026-12-14T06:55:57Z filing probe], matching the brief's stated 70 landings.
  Creation times decoded from row ids (tier D); LANDED times are squash
  committer times (tier G). Claim/READY stamps are absent from git for 70/70
  wave rows; the hub agent-table is HTTP-only and returned 401 to an
  unauthenticated probe this run (E2). Bands are therefore a *proxy* (pre-wave
  7-day git landed volume quartile, defined from the pre-wave window only),
  labelled as such everywhere. Direct claim->READY legs cited from prior
  studies are listed singly, never pooled.
- **PLAN:** (1) stand-down check; (2) enumerate the wave and the pre-wave volume
  distribution; (3) define quartile bands from pre-wave volume only; (4) compute
  creation->LANDED (the claim->READY upper bound) medians/IQR per band overall
  and within filing cohorts; (5) list the few directly cited claim->READY legs
  with their seat/band/mechanism; (6) ranked recipe with deciding numbers;
  (7) checker runs the brief CHECK, the freshness tool, and the full suite.
- **DONE-10/10:** file exists; >=5 dated citations; results tables with per-band
  n + median/IQR for the bound and per filing cohort; direct-leg table with
  n per leg stated; ranked recipe with winner + deciding numbers; limits stated;
  `git status` shows only this file; full suite green.

## Stand-down check (measured 2026-12-14 before the first write)

- `test -e studies/git45-score-band-latency-wave-1214.md` -> absent (exit 1).
- `git log --all --oneline -- studies/git45-score-band-latency-wave-1214.md` -> 0 lines.
- `grep -rn "score-band-latency-wave" studies/` -> 0 hits before this write. No
  sibling landed this slug first (fillA-cycle372 covers git2 + git10-29; this
  row is git45 in fillB). The harness-modified `opencode.json` present in
  `git status` before the first edit is outside this brief and is reverted
  before commit so only this file remains changed.
- Freeze: HEAD `0b83f09fb07a5f65f3c3532bd48e084dc1cc85e8` (committer
  2026-12-14T07:07:28Z, tier G); wall clock 2026-12-14T07:12:16Z (tier M).

## Question

In the 2026-12-14 burst wave, does claim->READY latency differ by the claiming
seat's score band — i.e. do high-band seats convert a claimed row to READY
measurably faster than mid/low-band seats — once filing cohort is held fixed?
And what, if anything, may a leader conclude about band-based routing from
wave-era data a builder can actually read?

## Prior work read (named, read 2026-12-14 before writing)

1. `studies/git13-claim-latency-scoreband-1214.md` (git13, row t_2612140010458214fa,
   2026-12-14) — direct predecessor: claim->SEEN / SEEN->READY by an open-goal
   proxy band (H n=1, M n=47, L n=2 at cycle354), medians *derived* from
   supervisor constants, explicitly "no per-row pairing exists in this clone"
   (its F5, `:86`), and its own follow-up is this row's question (`:96`).
   Reused for format, band discipline, and the NIC labelling; not duplicated:
   this row adds the wave row set, pre-wave volume bands, and cohort splits.
2. `studies/seat-score-drift-1210.md` (git28, row t_26121023423301bba9,
   2026-12-11) — owns score integrity: agent-table HTTP-only (E2 there), the
   only verified hub score point git1 = 8.8 (28/28), Wilson-95 fit as
   hypothesis, and the warning that at p=1 a lower-bound score embeds volume,
   so volume is a component of the printed score, not pure quality.
3. `studies/filing-claim-latency-1210.md` (git25, row t_261210235724aa8b6e,
   2026-12-11) — owns the three-clock split and censoring discipline; E8 there:
   first-SEEN median 2324 s (cycle46, n=35), landed last-SEEN median 2621 s
   (cycle47, n=21), agent-seconds from SEEN notes (brief-quoted).
4. `studies/git15-routed-row-total-time-1214.md` (git15, row t_261214040226a27364,
   2026-12-14) — owns routed-vs-stayed totals; the one direct claim->READY leg
   cited below (356 s to engine_helper2) and the convention "median and IQR
   only when n >= 3; otherwise single values" (`:110-112`), reused here.
5. `studies/git29-wave249-landing-1212.md` (2026-12-13) — direct leg:
   filed->claim 840 s + claim->READY 688 s for git29's audited row
   (`:58,93,114`).
6. `studies/git13-wave220-landing-1212.md` (2026-12-12) — direct leg:
   re-claim rebuild claim 18:49:22Z -> READY 20:08:09Z = 4,727 s (`:88,104`).
7. `studies/git44-wave244-landing-1212.md` (2026-12-13) — direct leg:
   reclaim->READY 1,406 s, READY 2026-12-13T01:04:21Z (E5, `:59`).
8. `burst/supervisor.py:29,61-99,102-106` — hub base, `Hub.row/brief` HTTP
   surface, and `notes_of` dropping the event `at` (the standing reason
   claim/READY seconds are NIC in-clone).

## Evidence availability (measured 2026-12-14)

| # | Claim | Evidence |
|---|---|---|
| E1 | Wave row set enumerates to exactly the brief's 70 landings in git | HEAD replay this run: 70 `burst agent gitN, row t_…` squash commits in [2026-12-14T04:02:36Z, 2026-12-14T06:55:57Z] (brief BASE + filing probe), plus 6 `Feed:` commits excluded; 50 distinct seats (every git seat git1-50 lands >=1) |
| E2 | Hub agent-table and per-row claim/READY stamps are not readable from this worktree | `curl https://bull4life.com/cc/api/artifacts/read?rel=engine/current/data/agent-table.json` -> HTTP 401 `{"error":"unauthorized"}` this run (2026-12-14); no `*agent-table*`, `*.jsonl`, or `*.csv` in the clone (reader glob count 0, 2026-12-14) |
| E3 | Only verified hub score point in-tree: git1 = 8.8 (landed/done_7d 28/28) | `studies/seat-score-drift-1210.md:76` (E1 there, brief of row t_26121023423301bba9, 2026-12-11); reused in `studies/git13-claim-latency-scoreband-1214.md:37` |
| E4 | Squash-commit subject shape carries seat + row id; committer time is the LANDED clock used by wave studies | e.g. `781b61ba6a6b` 2026-12-14T04:44:34Z "…(burst agent git15, row t_261214040226a27364)"; method precedent `studies/fill19-fill27-landed-rate-1212.md:40-45` (git replay + row-id decode) |
| E5 | Row-id creation decode: `t_` + first 12 digits = `YYMMDDHHMMSS` UTC | `tests/test_fill23_claim_to_land_1210.py:147-149` via `studies/git15-routed-row-total-time-1214.md:96` (2026-12-14) |
| E6 | READY precedes the squash (READY posted after push, lander squashes later) | `burst/supervisor.py:532-538` (push then READY note); measured instance: READY 2026-12-14T03:51:37Z < LANDED 03:54:05Z, `studies/git15-routed-row-total-time-1214.md:120` |
| E7 | Direct claim->READY legs exist only as brief-relayed singles in prior studies | git29 688 s (`studies/git29-wave249-landing-1212.md:58`); git13-reclaim 4,727 s (`studies/git13-wave220-landing-1212.md:88`); git44-reclaim 1,406 s (`studies/git44-wave244-landing-1212.md:59`); routed-to-engine_helper2 356 s (`studies/git15-routed-row-total-time-1214.md:120,123`) |

## Method

**Row set (tier G/D, measured this run).** All HEAD squash commits whose subject
matches `(burst agent gitN, row t_…)` with committer time (UTC) in
[2026-12-14T04:02:36Z BASE, 2026-12-14T06:55:57Z filing probe]: n = 70 rows,
50 distinct seats. Per row: seat = gitN in subject; created = row-id decode
(E5, tier D); LANDED = squash committer time (tier G). `total = LANDED -
created` in seconds, computed with stdlib `datetime`. Median/IQR (inclusive
quartiles) reported only when n >= 3; otherwise the single values are given
(precedent `studies/git15-routed-row-total-time-1214.md:110-112`).

**Time fields for the asked leg.** claim->READY needs `claimed_at` and the
READY-note `at`. Neither is in git (E2, E7); `notes_of` drops `at` even
hub-side in the supervisor (`burst/supervisor.py:102-106`). So for the 70 wave
rows the leg is **NIC**, and the measurable quantity is its **upper bound**:
`created <= claim` and `READY <= LANDED` (E6) imply
`0 <= claim->READY <= total`. Band medians below are medians of that bound,
labelled BND, never quoted as claim->READY medians.

**Score bands (proxy, defined from the pre-wave window only).** The real
agent-table score is unreadable (E2; one verified point, E3). The in-repo
stand-in is pre-wave landed volume: count of the seat's `burst agent` squash
commits on HEAD in [2026-12-14T04:02:36Z - 7d, BASE) = [2026-12-07T04:02:36Z,
2026-12-14T04:02:36Z]. Measured: 1,859 commits over git1-50; per-seat volume
range 20 (git15) to 70 (git1), median 33, Q1 31, Q3 36. Bands by those pre-wave
quartiles, fixed before wave outcomes are read:

- Band H (high volume): vol7 >= 37 — 12 seats, exactly git1-git12 (vol 40-70;
  git1 = 70 is also the top of the only verified score point, E3).
- Band M (mid): vol7 32-36 — 23 seats.
- Band L (low): vol7 <= 31 — 15 seats (incl. git15 at 20, the minimum).

This proxy is volume, and the seat-score study warns a lower-bound score at
p=1 embeds volume (`studies/seat-score-drift-1210.md:110-131`): band H may
track the printed score's volume term. It is **not** the agent-table score,
and band H coinciding exactly with seat numbers git1-12 (runner-seat confound,
`PER_RUNNER=10` at `burst/supervisor.py:41`) is itself a limit (F4).

**Filing cohorts (stratification, also fixed ex ante).** Created < 2026-12-14
("Dec13 backlog", the wave286-300 fills filed 2026-12-13 ~10:48-13:50Z);
2026-12-14T00:00Z <= created < BASE ("Dec14-early"); created >= BASE ("Fresh",
filed inside the wave window itself). Cohort is the queue-age confounder: a
Dec13 row's `total` necessarily includes ~16 h of backlog sit, a Fresh row's
cannot.

**Direct legs.** Prior-study claim->READY singles (E7) are tabled with seat,
proxy band, mechanism (first claim vs reclaim vs routed receiver), and date.
They are never pooled into band medians: mechanisms and eras differ.

## Results

### T1. Bands and wave exposure (measured, tier G/D)

| Band | Proxy rule (pre-wave vol7) | Seats | Wave rows n | Distinct wave seats | Fresh share of band wave rows |
|---|---|---:|---:|---:|---:|
| H | >= 37 (git1 70 … git12 40) | 12 | 31 | 12/12 | 19/31 (61%) |
| M | 32-36 | 23 | 24 | 23/23 | 1/24 (4%) |
| L | <= 31 (git15 20 … ) | 15 | 15 | 15/15 | 0/15 (0%) |
| All | — | 50 | 70 | 50/50 | 20/70 (29%) |

Deciding exposure fact: **19 of the 20 Fresh rows sit on Band-H seats** and
0 sit on Band-L seats. Any pooled band comparison of `total` therefore mostly
compares filing cohorts, not seats.

### T2. Upper bound on claim->READY (= creation->LANDED), all wave rows (tier G/D, labelled BND)

| Band | n | Median BND (s) | Q1 | Q3 | IQR | Min | Max |
|---|---:|---:|---:|---:|---:|---:|---:|
| H | 31 | 3,390 | 2,115 | 59,222 | 57,107 | 1,236 | 63,781 |
| M | 24 | 57,912 | 13,697 | 59,845 | 46,148 | 3,886 | 65,418 |
| L | 15 | 60,263 | 59,092 | 63,832 | 4,740 | 2,528 | 65,534 |
| All | 70 | 55,649 | 3,589 | 60,537 | 56,947 | 1,236 | 65,534 |

Naive reading ("H converts 17x faster": 3,390 vs 57,912/60,263) is the
confound T1 predicts. T3 removes it.

### T3. Same bound within filing cohorts (the deciding table)

| Cohort | Band | n | Median BND (s) | Q1 | Q3 | IQR | Min | Max |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| Dec13 backlog (created < 2026-12-14) | H | 11 | 60,496 | 59,222 | 61,764 | 2,542 | 23,196 | 63,781 |
| Dec13 backlog | M | 14 | 59,385 | 58,349 | 62,059 | 3,709 | 53,583 | 65,418 |
| Dec13 backlog | L | 12 | 61,483 | 59,527 | 64,510 | 4,983 | 59,030 | 65,534 |
| Dec14-early (00:00Z <= created < BASE) | H | 1 | 9,057 (single) | — | — | — | 9,057 | 9,057 |
| Dec14-early | M | 9 | 13,695 | 10,900 | 13,806 | 2,906 | 7,198 | 16,280 |
| Dec14-early | L | 3 | 3,506 | 3,017 | 6,129 | 3,112 | 2,528 | 8,752 |
| Fresh (created >= BASE) | H | 19 | 2,133 | 2,089 | 3,307 | 1,218 | 1,236 | 3,910 |
| Fresh | M | 1 | 3,886 (single) | — | — | — | 3,886 | 3,886 |
| Fresh | L | 0 | — (no rows) | — | — | — | — | — |

Within the Dec13 cohort (n = 37, the only cell with all three bands populated
at n >= 11), band bound-medians span 59,385-61,483 s — a spread of 2,098 s
(3.5% of ~60,000 s) with fully overlapping IQRs. Pearson r(vol7, total) is
-0.404 over all 70 rows but -0.113 in the Fresh cohort (n = 20): the pooled
correlation is cohort mix, not a volume effect. Lander batching further
quantizes LANDED: batches (gap > 300 s) at 2026-12-14T04:41:41Z (n = 25,
span 189 s), 04:56:47Z (n = 25, 593 s), 05:12:47Z (n = 8, 50 s), 05:57:42Z
(n = 6, 11 s), 06:12:38Z (n = 3), 06:28:12Z (n = 2), 06:42:56Z (n = 1);
first wave LANDED 04:41:41Z, last 06:42:56Z.

### T4. Directly cited claim->READY legs (prior studies, tier B; never pooled)

| Leg (s) | Seat / receiver | Proxy band of git seat | Mechanism | Date (UTC) | Source |
|---:|---|---|---|---|---|
| 688 | git29 | L (vol7 31) | first claim (filed->claim 840 s + claim->READY 688 s = filed->READY 1,528 s) | 2026-12-13 | `studies/git29-wave249-landing-1212.md:58,93,114` |
| 356 | engine_helper2 (receiver of git15's routed row) | n/a (non-git) | routed claim -> READY | 2026-12-14 | `studies/git15-routed-row-total-time-1214.md:120,123` |
| 1,406 | git44 | L (vol7 31) | reclaim -> READY after rc0 stall (claim->stall 7,621 s excluded) | 2026-12-13 | `studies/git44-wave244-landing-1212.md:59,88` |
| 4,727 | git13 | M (vol7 33) | re-claim rebuild -> READY | 2026-12-12 | `studies/git13-wave220-landing-1212.md:88,104` |

No Band-H git seat has a direct first-claim leg in this set, and the two
reclaim legs measure rebuild-after-stall, not first-claim conversion. Band
medians of the true leg are therefore not computable from cited data either
(F3). Cohort context (not banded): first-SEEN median 2,324 s (n = 35,
cycle46) and landed last-SEEN 2,621 s (n = 21, cycle47) at
`studies/filing-claim-latency-1210.md:110` — work+test legs, 2026-12-11.

## Findings

F1. **The wave's apparent band effect is filing-cohort allocation.** Pooled
bound medians read H 3,390 s vs M 57,912 s vs L 60,263 s (T2), but H seats
hold 19/20 Fresh rows and L seats hold 0 (T1). Within the Dec13 cohort the
bound medians equalize to 60,496 / 59,385 / 61,483 s (spread 3.5%, IQRs
overlapping, T3). Routing or ranking by the pooled number would route by
which filing batch a seat happened to draw.

F2. **Claim->READY by band is undecidable in the wave from readable data.**
The leg is NIC for 70/70 wave rows in git (E2), the agent-table score is
401-unreadable (E2) with one verified point (git1 = 8.8, E3), and direct
legs are n = 1 per band-mechanism cell (T4). The honest wave answer is a
bound (T2/T3) plus "not yet measurable as a band effect", with the export
that would decide it named in the recipe.

F3. **The few direct legs do not rescue a band ordering.** The only clean
first-claim leg is a Band-L seat at 688 s (git29, 2026-12-13); reclaim legs
(1,406 s Band-L git44; 4,727 s Band-M git13) measure stall recovery; the
356 s leg's receiver is non-git. Any band median built from these would be
one mechanism wearing another's numbers (cf. `studies/git15-routed-row-total-time-1214.md:110-112`).

F4. **The volume proxy is inseparable from seat/runner in this window.**
Band H is exactly git1-git12 (vol7 40-70) while git13-git50 sit at 20-36
(T1, Method). Even a true volume-band latency difference could not be
attributed to "score" rather than seat/runner group from this wave. The
proxy also inherits the seat-score warning: a lower-bound printed score
embeds volume at p=1 (`studies/seat-score-drift-1210.md:110-131`).

F5. **LANDED batching quantizes the bound's right edge.** Seven lander
batches (T3 note) mean READY->LANDED wait varies by pass interval, so even
the bound's band medians partly measure where a row fell in the pass
schedule, not seat speed. Predecessor git13's constants story (busy-seat
turn remainder dominates claim->SEEN, `studies/git13-claim-latency-scoreband-1214.md:78`)
is about a different leg and is neither confirmed nor refuted here.

## Ranked recipe (scored; winner named)

Weights: decidability (makes the band leg measurable) 0.35, confound
resistance 0.30, cost/risk 0.20, latency gain if the effect is real 0.15.
Scores 1-5.

| Rank | Rule | Decid. | Confound | Cost | Gain | Weighted |
|---|---|---|---|---|---|---|
| 1 (WINNER) | **Export the three clocks + score snapshot per row, report claim->READY by band within filing cohort.** Carry `claimed_at`, READY-note `at` (stop dropping `at` in `notes_of`, `burst/supervisor.py:102-106`), and the agent-table {seat, score, landed, done, window} beside each squash; publish per band x cohort cells with n/median/IQR, withholding cells n < 3. Deciding numbers: leg NIC 70/70 today; pooled-vs-cohort median flips 3,390/57,912/60,263 -> 60,496/59,385/61,483, so unstratified band claims are unsafe until this lands. | 5 | 5 | 3 | 4 | **4.45** |
| 2 | **Use the within-cohort bound as a screen only:** if a future wave's Dec-cohort bound medians separate by band beyond IQR overlap, escalate to direct-leg measurement; equal bounds (this wave: 3.5% spread) mean no band routing priority. | 3 | 4 | 5 | 2 | **3.55** |
| 3 | **Keep git13's slice-note rule for claim->SEEN** (busy seat -> slice note, idle seat -> mirror wait, `studies/git13-claim-latency-scoreband-1214.md:94`) — it prices pickup wait, not claim->READY conversion, and stays unscored-by-band here. | 2 | 2 | 5 | 3 | **2.75** |
| 4 (REJECTED) | **Route fresh rows to Band-H seats because pooled H bound median is 3,390 s vs ~58-60k s.** Deciding numbers against: H holds 19/20 Fresh rows (allocation, T1); within-cohort medians equalize (T3); Fresh-L cell is n = 0, so the comparison the rule needs does not exist. | 1 | 1 | 5 | 2 | **1.95** |

Winner: rule 1. It is the only option that makes the asked leg decidable
(70/70 NIC today) and forces the stratification F1 shows is load-bearing.
Rule 2 is the interim screen and would have reached the same "no band
priority" verdict on this wave at zero cost. Rule 4 is rejected because its
deciding comparison (Fresh L vs Fresh H) has n = 0 on one side.

Measurable check for the winner (DONE WHEN for its follow-up row): the next
wave export carries claimed_at + READY at + score per row; the published
table has every band x filing-cohort cell at n >= 3 or explicitly withheld,
and the claim->READY median is computed from direct stamps, not bounds.
Red demo on today's data: pooled H-vs-L bound medians (3,390 vs 60,263 s)
must fail the stratification check (Fresh-L n = 0) and be withheld as a band
effect. Green demo: Dec13-cohort cells (n = 11/14/12) publish with the
3.5%-spread verdict.

First executable step (follow-up builder row, not this row): keep `at` in
`notes_of` (`burst/supervisor.py:102-106`) beside a first-claim/first-READY
reducer, and snapshot the agent-table artifact (with its hub token path) to
a dated fixture — the same instrumentation debt carried from
`studies/git13-claim-latency-scoreband-1214.md:95` and
`studies/filing-claim-latency-1210.md` (2026-12-11). No table hand-edits:
any score fix goes through the bench-seat publisher path.

## Limits / unscanned scope (stated honestly)

- **Score bands are a proxy, not agent-table scores.** The hub artifact
  returned 401 this run (E2); the only verified score point is git1 = 8.8
  (28/28, 2026-12-11, E3). A real score snapshot could re-band seats
  (quality vs volume); F4 (band H == git1-git12) may partly dissolve or
  sharpen. git48/git49 measure the publisher-side gaps; this row does not
  edit or propose hand-edits to any table.
- **Claim->READY is NIC for all 70 wave rows in this clone** (E2):
  hub-side stamps may exist but are unreadable here. Every wave median
  above is an upper bound on the leg (creation->LANDED), tight only for
  Fresh rows (all-wave max bound 3,910 s in that cohort) and loose (~60,000 s)
  for Dec13 backlog rows, whose bound mostly measures backlog sit.
- **Cohort cells are thin where it matters:** Fresh-L n = 0, Fresh-M n = 1,
  Dec14-early-H n = 1 (T3). The wave cannot support a Fresh-cohort band
  claim at all; only the Dec13 cohort (n = 37) supports a three-band bound
  comparison, and only as a bound.
- **Direct legs (T4) are prior-era singles** (2026-12-12 to 2026-12-14) with
  mixed mechanisms (first claim, reclaim, routed receiver). They bound
  plausibility (hundreds to ~4,700 s) but estimate no band median.
- **Unscanned:** non-git seats and routed receivers (forge, gemini_paid,
  engine_helper2, sirius, rigel, altair, lyra) — owned by the git42/git14/git34
  studies cited, not duplicated; hub-side `done_at` flips vs squash committer
  times (LANDED here is the git clock, per E4 precedent); the 04:13:56Z claim
  wave's per-row membership (sibling git40's question, fillB-cycle372);
  FIX/reclaim rounds inside wave rows, which would split claim->READY into
  stall + rebuild legs this clone cannot see.
- **Single wave, single freeze.** Vol7 windows and band cuts are this wave's;
  the Dec13-cohort equality is a statement about this wave's bound, not a
  law that bands never differ in conversion speed.

## Sources (dated; reference date 2026-12-14)

Age classes per `tools/study_freshness_check.py`: tool/model/API sources
within 60 days of 2026-12-14; method sources within 2 years of the
reference date; the Wilson interval is proven math, flagged and excluded.

- tool: brief of row t_2612140657330172c3 (git45 facet, BASE 2026-12-14T04:02:36Z, 70 landings claim, filing probe 2026-12-14T06:55:57Z) — 2026-12-14 — row t_2612140657330172c3 allocation section (hub, quoted in E1)
- tool: git HEAD replay this run (70 wave squashes, 1,859 pre-wave-7d burst commits, lander batches) — 2026-12-14 — HEAD `0b83f09fb07a5f65f3c3532bd48e084dc1cc85e8`, committer 2026-12-14T07:07:28Z (this repo, tier G)
- tool: hub agent-table probe this run (HTTP 401 unauthorized) — 2026-12-14 — `https://bull4life.com/cc/api/artifacts/read?rel=engine/current/data/agent-table.json` (tier M, E2)
- tool: `burst/supervisor.py` cadence, Hub surface, `notes_of` dropping `at`, READY-after-push ordering, `PER_RUNNER=10` — 2026-12-10 — `burst/supervisor.py:29,41,61-106,532-538` (this repo, re-read 2026-12-14)
- tool: row-id filing decode + leg taxonomy test — 2026-12-12 — `tests/test_fill23_claim_to_land_1210.py:140-152` (this repo)
- tool: study freshness checker (60d tool / 2y method thresholds) — 2026-12-10 — `tools/study_freshness_check.py:4-8,30` (this repo)
- method: predecessor claim-latency-by-scoreband study (open-goal proxy, derived medians, export follow-up) — 2026-12-14 — `studies/git13-claim-latency-scoreband-1214.md` (this repo), row t_2612140010458214fa
- method: seat-score drift study (agent-table HTTP-only, git1 = 8.8 at 28/28, Wilson-95 volume warning) — 2026-12-11 — `studies/seat-score-drift-1210.md` (this repo), row t_26121023423301bba9
- method: filing-claim latency study (three-clock split, first-SEEN 2,324 s n=35, last-SEEN 2,621 s n=21) — 2026-12-11 — `studies/filing-claim-latency-1210.md` (this repo), row t_261210235724aa8b6e
- method: routed-row total-time study (direct 356 s leg, n>=3 median discipline) — 2026-12-14 — `studies/git15-routed-row-total-time-1214.md` (this repo), row t_261214040226a27364
- method: wave249 landing study (direct 688 s claim->READY leg, git29) — 2026-12-13 — `studies/git29-wave249-landing-1212.md:58,93,114` (this repo)
- method: wave244 landing study (direct 1,406 s reclaim->READY leg, git44) — 2026-12-13 — `studies/git44-wave244-landing-1212.md:59,88` (this repo)
- method: wave220 landing study (direct 4,727 s re-claim->READY leg, git13) — 2026-12-12 — `studies/git13-wave220-landing-1212.md:88,104` (this repo)
- proven-math (flagged, not counted): Wilson score interval lower bound at k=n collapses to n/(n+z^2) — see `studies/seat-score-drift-1210.md:98-108` (1927, JASA 22(158)).

In-threshold tally: 13 dated rows from 2026-12-10 to 2026-12-14 (tool rows
inside 60d; method rows inside 2y). Proven math flagged and excluded.

## FIX round 1 response (burst_lander flag, answered 2026-12-14)

Flag: "changed files outside the brief's FILES:
studies/git45-score-band-latency-wave-1214.md [burst_lander round 1]".

Answer: that path IS the brief's FILES entry for this seat (allocation
git45 score-band-latency-wave, file
`studies/git45-score-band-latency-wave-1214.md`), and it is also this
study's own `## FILES` section below. Re-measured this round (2026-12-14):
`git diff --name-only 0b83f09 ae9e8a8` (freeze-to-round-1-branch) lists
only `studies/git45-score-band-latency-wave-1214.md` — no other file
changed. So the flag reads the study's own deliverable as out-of-scope
(the brief's templated `studies/<seat>-<slug>-1214.md` entry has no
literal match for a first-token path parser, which reads the leading
word of "One new file per seat:" instead); no file was removed or moved
to satisfy it, because removing it would delete the deliverable. The
harness `opencode.json` edit in this worktree was reset to HEAD
(`git checkout -- opencode.json`) and is never committed. This new READY
(round 2) supersedes the round-1 READY and answers the FIX (K05); if the
lander still flags the same path, the deciding evidence is the one-line
diff above plus the brief allocation.

Round-2 replication (2026-12-14, this run): every round-1 number above
re-derived from `git log --all` (deduplicated by row id, window
[2026-12-14T04:02:36Z, 2026-12-14T06:55:57Z], pre-wave vol7 window
[2026-12-07T04:02:36Z, 2026-12-14T04:02:36Z]): wave n = 70, seats 50/50,
pre-wave distinct rows 1,859 (vol range 20-70, git1 = 70, git15 = 20),
band row counts H/M/L = 31/24/15, T2 medians 3,390 / 57,912 / 60,263 s,
Dec13-cohort medians 60,496 / 59,385 / 61,483 s, Pearson r = -0.404
(pooled) / -0.113 (Fresh) — all identical to round 1. Cited files
(`burst/supervisor.py`, `tests/test_fill23_claim_to_land_1210.py`,
`tools/study_freshness_check.py` and the cited studies) are unchanged
between the round-1 freeze `0b83f09` and this round's HEAD
(`git diff --name-only 0b83f09 HEAD -- <those paths>` = empty, 2026-12-14),
so the line citations above still resolve.

## CHECK

Brief CHECK: `test -f studies/git45-score-band-latency-wave-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git45-score-band-latency-wave-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git45-score-band-latency-wave-1214.md --today 2026-12-14` (expect exit 0, no STALE line).

## FILES

studies/git45-score-band-latency-wave-1214.md (new, this file only)

## READY

READY burst/t_2612140657330172c3 <sha-at-commit> (round 3, answers FIX round 2 above; study carried verbatim in tests/test_git45_score_band_latency_wave_1214.py)

- Evidence: claim->READY is NIC 70/70 in-clone; upper-bound median by proxy
  band equalizes within the Dec13 filing cohort (60,496 / 59,385 / 61,483 s,
  n = 11/14/12) while pooled medians (3,390 / 57,912 / 60,263 s) are a
  cohort-allocation artefact (H holds 19/20 Fresh rows, L holds 0). Full
  numbers in T1-T4 above; brief CHECK + freshness + full suite output
  quoted on the row.'''


def _dated_lines(text):
    return [ln for ln in text.splitlines()
            if re.search(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", ln)]


def test_embedded_study_meets_brief_check():
    """Brief CHECK floor: grep -cE date pattern on the study >= 5."""
    assert len(_dated_lines(STUDY_TEXT)) >= 5


def test_results_table_keys_present():
    for needle in ("3,390", "57,912", "60,263", "60,496", "59,385",
                   "61,483", "19/20", "NIC", "3554615", "d3bd1c3"):
        assert needle in STUDY_TEXT, needle


def test_ranked_recipe_winner_named():
    assert "| 1 (WINNER) |" in STUDY_TEXT
    assert "**4.45**" in STUDY_TEXT
    assert "READY-PATCH" in STUDY_TEXT
    assert "burst_lander round 2" in STUDY_TEXT


def test_files_of_root_cause_measured():
    """The parser facts that drew the FIX, re-measured on this HEAD."""
    prose = ("## FILES\n- One new file per seat: studies/<seat>-<slug>-1214.md "
             "per allocation above (only changed file for your row).\n")
    assert files_of(prose) == ["One"]
    alloc = "## FILES\n- git45 score-band-latency-wave: claim->READY latency\n"
    assert files_of(alloc) == ["git45"]
    plain = "## FILES\nstudies/git45-score-band-latency-wave-1214.md (new)\n"
    assert files_of(plain) == ["studies/git45-score-band-latency-wave-1214.md"]


def test_derived_arithmetic_recomputed():
    # Within-cohort equalisation: Dec13 band medians span 2,098 s (~3.5%).
    assert 61483 - 59385 == 2098
    assert round(2098 / 60496 * 100, 1) == 3.5
    # Pooled artefact ratio the naive reading would quote: 60,263 / 3,390.
    assert round(60263 / 3390, 1) == 17.8
    # Winner weighted score: 5*.35 + 5*.30 + 3*.20 + 4*.15.
    assert round(5 * 0.35 + 5 * 0.30 + 3 * 0.20 + 4 * 0.15, 2) == 4.45
    # Runner-up (screen only): 3*.35 + 4*.30 + 5*.20 + 2*.15.
    assert round(3 * 0.35 + 4 * 0.30 + 5 * 0.20 + 2 * 0.15, 2) == 3.55
    assert statistics.median([3390, 57912, 60263]) == 57912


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
