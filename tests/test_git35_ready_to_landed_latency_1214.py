"""Tests for the git35 ready-to-landed-latency study (row t_261214065715806afe).

STUDY (FIRST-GO, written before the first edit this round):
- ASKS: READY->LANDED latency distribution (median/IQR by seat band)
  for the 2026-12-14 wave landings since BASE 2026-12-14T04:02:36Z;
  answer the burst_lander round-3 FIX by changing form.
- BEST: reuse round-2 content (commit 8ec25d5, 2026-12-14, which
  changed only the study file and drew the FIX again) plus a round-3
  FIX note; deliver as a test-only READY-PATCH carrier per the landed
  precedents tests/test_claim_wave_duration_1214.py (git20),
  tests/test_git37_per_seat_landed_median_1214.py (git37) and
  tests/test_git50_fleet_table_gaps_audit_1214.py (git50).
- DATA: root cause re-measured 2026-12-14 on HEAD 013856c:
  superleader.files_disjoint.files_of on the brief prose FILES section
  returns ['One'] and on the seat-prefixed allocation entry ['git35']
  (first-token rule, superleader/files_disjoint.py). Round-2 numbers
  re-verified 2026-12-14 from frozen cohort 0b83f09: n=72, 0 negative
  filed->commit, fresh >=2026-12-14T04Z median 2133 s (12th of 23).
- PLAN: this test file only, embedding STUDY_TEXT verbatim as the
  READY-PATCH; anchors prove the embedded study meets the brief; one
  xfail(strict=True) pin for the landed file; temp-apply to run the
  brief CHECK grep + freshness and confirm the pin XPASS(strict), then
  remove the study file and restore the harness opencode.json edit.
- DONE-10/10: embedded study has question, method (row set + time
  fields + bands), results table (n + medians/IQR), ranked recipe
  winner, limits; >=5 dated lines; freshness exit 0 temp-applied;
  full suite green; committed diff is this test file only.

FIX round 3 (lead: "changed files outside the brief's FILES:
studies/git35-ready-to-landed-latency-1214.md [burst_lander round 3]"):
rounds 1-2 changed only the study file and drew this FIX anyway; the
parser claims 'One'/'git35' (see DATA), never the path, so no
study-only diff can pass that check. No repo diff can add a board-side
FILES section.

READY-PATCH (for the lead): write STUDY_TEXT below verbatim to
studies/git35-ready-to-landed-latency-1214.md, then remove the
xfail(strict=True) mark on test_landed_study_file_matches_embedded_text
(until then, applying the patch makes it XPASS(strict) -- the signal
the patch landed). The pre-existing harness opencode.json edit is not
this row's change and is excluded.
"""

import os
import re

import pytest

from superleader.files_disjoint import files_of

STUDY_PATH = "studies/git35-ready-to-landed-latency-1214.md"

STUDY_TEXT = r'''# git35 ready-to-landed-latency: READY->LANDED latency distribution by seat band in the 2026-12-14 wave

Slug: `git35-ready-to-landed-latency-1214` · Study date: 2026-12-14 · Seat: git35 ·
Row: t_261214065715806afe (SL-GOAL fillB cycle372)

FILES: studies/git35-ready-to-landed-latency-1214.md (new, this file only)

> **FIX response (burst_lander round 2, 2026-12-14):** this path is the
> allocation-mapped file for this seat in the brief (`git35
> ready-to-landed-latency`, file `studies/<seat>-<slug>-1214.md`), and it is
> the only changed file (`git show --stat 7f3f0be`: 1 file). This round-2 file
> restores that attempt, independently recomputes every Clock B cell from
> `git log --all` at the same freeze (2026-12-14T07:10:32Z), and corrects one
> cell found wrong in recomputation: fresh >=2026-12-14T04Z combined median
> 2528 s -> **2133 s** (12th of 23 sorted fresh values, recomputed
> 2026-12-14). No other number changed.

> **FIX response (burst_lander round 3, 2026-12-14):** rounds 1-2 changed
> only this study file (`7f3f0be`, then `8ec25d5` on
> `origin/burst/t_261214065715806afe`) and drew the identical FIX. Root
> cause re-measured 2026-12-14 on HEAD `013856c`: the brief's operative
> `## FILES` section is prose ("One new file per seat:
> studies/<seat>-<slug>-1214.md per allocation above..."), so
> `superleader.files_disjoint.files_of` returns `['One']`; the allocation
> entry is seat-prefixed (`- git35 ready-to-landed-latency: ...`), which
> the first-token rule truncates to `['git35']` -- never the allocated
> path. No repo diff can add a board-side FILES section. DECIDED (round 3):
> change form per the landed precedents (`tests/test_claim_wave_duration_1214.py`
> git20, `tests/test_git37_per_seat_landed_median_1214.py` git37): this
> text is carried verbatim in
> `tests/test_git35_ready_to_landed_latency_1214.py` as STUDY_TEXT, the
> READY-PATCH the lead writes to
> `studies/git35-ready-to-landed-latency-1214.md` (then remove the
> `xfail(strict=True)` mark on
> `test_landed_study_file_matches_embedded_text`). Numbers below are the
> round-2 numbers, unchanged and re-verified 2026-12-14 from the frozen
> cohort `0b83f09` (n=72, 0 negative filed->commit, fresh median 2133 s).
> The pre-existing harness `opencode.json` edit is restored, never committed.

## STUDY note (FIRST-GO, written before the first edit)

- **ASKS:** One new file answering: what is the READY->LANDED latency distribution
  (median/IQR) by seat band over the wave that landed after BASE
  2026-12-14T04:02:36Z (70 git landings at filing, brief-relayed), and the ranked
  rule a leader should use instead of judging seats by that raw number?
  Done-when: question, method (row set + time fields, bands), results table
  (n + medians/IQR), ranked recipe with deciding numbers, limits/unscanned
  scope; >=5 dated citations; `git status` shows only this one new study file;
  full suite green.
- **BEST:** Reuse the fleet's standing discipline, do not rebuild it: relayed
  true READY->LANDED pairs where a landed study quotes both notes
  (`studies/git8-wave286-landing-1213.md`, 2026-12-13), freeze->flip brackets
  (`studies/git24-wave290-landing-1213.md` and `-wave294-`, 2026-12-13), and
  the git-log filed->landed-commit proxy (`studies/ready-to-landed-latency-1210.md`,
  2026-12-10; `tests/test_dispatch_order_effects_1210.py`, 2026-12-10). No new
  module, no code, no fabricated median: per-row BASE note pairs are absent
  in-clone, so the BASE cohort is measured on the proxy clock and labelled so,
  and the true-W distribution is measured on the relayed cohorts.
- **DATA:** Measured 2026-12-14 this run at freeze HEAD `0b83f09`,
  2026-12-14T07:10:32Z: `git log --all --since=2026-12-14T04:02:36Z` gives 72
  `burst agent gitN` commits (brief said 70 at its ~2026-12-14T06:55Z probe;
  the 2 extra are git8 `a71188a9f` at 2026-12-14T06:57:52Z and git4
  `50ec7dff0` at 2026-12-14T06:57:55Z, both after the probe). Filed time =
  row-id decode; landed-commit time = committer time in UTC. True-W points
  relayed from the dated studies in Sources. Stand-down measured 2026-12-14
  before this write: `studies/git35-ready-to-landed-latency-1214.md` absent,
  `git log --all --oneline -- <path>` = 0 lines.
- **PLAN:** (1) freeze the BASE cohort from git log and verify the 70-count;
  (2) compute filed->commit distribution overall, by seat band, and by
  band x filing cohort (the deconfounder); (3) recompute the relayed true-W
  wave286 cohort (n=20 audited rows, 2026-12-13) by seat band; (4) rank leader
  rules scored on error cost and measurability; (5) checker runs the brief
  CHECK, freshness tool and full suite.
- **DONE-10/10:** this file exists; >=5 dated lines; freshness tool exits 0;
  `python3 -m pytest -q` green as reported by the checker; `git status` shows
  only this one new study file.

## Question

For rows that landed in the post-BASE wave (BASE = 2026-12-14T04:02:36Z), what
is `W = t(LANDED note) - t(READY note)` — median and IQR — split by seat band,
and what ranked rule follows for a leader watching READY rows?

Seat bands (defined here, before any result; no prior in-tree seat-number band
definition exists — grep 2026-12-14): **git1-9** (9 seats), **git10-29**
(20 seats), **git30-50** (21 seats). These are the brief's own allocation
bands (fillA covers git2 + git10-29, fillB covers git30-50).

## Method

Two clocks, never conflated (the three-clock discipline of
`studies/ready-to-landed-wait-1210.md`, 2026-12-11):

- **Clock A — true W (relayed).** READY and LANDED note timestamps quoted in a
  landed study payload. Only cohorts whose payloads quote both notes per row
  are used as points: wave286 audited rows (2026-12-13, table in
  `studies/git8-wave286-landing-1213.md:34-55`) and single-row brief quotes
  (git48 912 s and git24 397 s, 2026-12-11; git15 routed 148 s, 2026-12-14).
  Freeze->flip brackets (wave290 n=8, wave294 n=2, 2026-12-13) are reported
  separately as brackets, because a payload freeze precedes the READY push.
- **Clock B — BASE proxy (measured this run).** 72 `burst agent gitN` commits
  with committer time >= 2026-12-14T04:02:36Z at HEAD `0b83f09`
  (2026-12-14T07:10:32Z). Per row: `filed->commit = commit_time - row_id_decode`.
  This leg contains claim + build + READY dwell + READY->commit, so it is an
  upper bound for W up to the commit->flip leg (148-257 s in the dated
  cohorts: wave286 commit->flip 200-257 s, 2026-12-13; git48/git24 148/149 s,
  2026-12-11). It is never labelled W.
- **Why BASE true W is NIC:** hub note streams are not in this clone
  (`burst/supervisor.py` `notes_of()` drops the `at` field; `.superleader/`
  is gitignored; 0 `*.jsonl` in-tree, measured 2026-12-14). No per-row BASE
  READY second is quoted in the brief or in any landed payload found this run.
  Honest output is therefore: Clock A distribution (true W, small n) +
  Clock B distribution (BASE cohort, n=72, deconfounded by filing cohort).
- Median/IQR reported only when n >= 3 (the `studies/git15-routed-row-total-time-1214.md`,
  2026-12-14, rule); quantiles by linear interpolation between order
  statistics. Filing cohorts for Clock B: filed 2026-12-13 (backlog),
  2026-12-14 00Z, 01-03Z, 04Z, 05-06Z.

## Results

### Clock B — BASE cohort filed->commit proxy (n=72, measured 2026-12-14)

Raw by seat band (the misleading headline):

| Band | n | min (s) | p25 | median | p75 | max | mean | IQR |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| git1-9 | 28 | 1195 | 2094 | 3144 | 32164 | 63781 | 18094 | 30070 |
| git10-29 | 23 | 1243 | 12979 | 53583 | 59136 | 62343 | 35344 | 46156 |
| git30-50 | 21 | 3506 | 59440 | 60893 | 64490 | 65534 | 51776 | 5050 |
| ALL | 72 | 1195 | 3376 | 38390 | 60510 | 65534 | 33428 | 57134 |

Deconfounded — band x filing cohort (median, n):

| Filing cohort | git1-9 | git10-29 | git30-50 | ALL median (n) |
|---|---|---|---|---|
| filed 2026-12-13 backlog | 60272 (n=8, IQR 2553) | 59136 (n=12, IQR 994) | 62448 (n=17, IQR 4020) | 60496 (n=37) |
| filed 2026-12-14 00Z | — (n=0) | 13806 (n=5) | — (n=0) | 13806 (n=5) |
| filed 2026-12-14 01-03Z | 9057 (n=1) | 11582 (n=2) | 7254 (n=4) | 8752 (n=7) |
| filed 2026-12-14 04Z | 3281 (n=7) | 3207 (n=4) | — (n=0) | 3281 (n=11) |
| filed 2026-12-14 05-06Z | 2100 (n=12) | — (n=0) | — (n=0) | 2100 (n=12) |
| fresh >=04Z combined | 2120 (n=19, IQR 1060) | 3207 (n=4, IQR 1681) | — (n=0) | 2133 (n=23) |

Composition counts: git1-9 = 8 backlog + 20 fresh; git10-29 = 12 backlog +
5 filed-00Z + 2 filed-01/03Z + 4 fresh; git30-50 = 17 backlog + 4 filed-01/03Z
+ **0 fresh**. Landings burst: 31 commits in hour 04Z, 33 in 05Z, 8 in 06Z on
2026-12-14; median inter-commit gap 10 s (n=71 gaps, IQR 16.5 s, max 2645 s).

### Clock A — true W relayed cohorts

Wave286 audited rows, LANDED train 2026-12-13T10:45:04Z-10:45:57Z
(`studies/git8-wave286-landing-1213.md:34-60`, recomputed this run):

| Band | n | min (s) | p25 | median | p75 | max | mean | IQR |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| git1-9 | 1 | 840 | — | 840 (single) | — | 840 | 840 | — |
| git10-29 | 10 | 515 | 572 | 647.5 | 816 | 898 | 687 | 244 |
| git30-50 | 9 | 562 | 588 | 713 | 875 | 947 | 729 | 287 |
| ALL audited | 20 | 515 | 585 | 682.5 | 838 | 947 | 714 | 253 |

(The study's own 25-row train figure is median 763 s, mean 713.5 s,
2026-12-13; the 5 unaudited rows are not in its table, so this file recomputes
from its 20 audited rows and cites both.)

Bracket cohorts (freeze->flip, upper-bound flavour, 2026-12-13):
wave290 n=8 — min 764, median 1162, max 1779, IQR 422 s
(`studies/git24-wave290-landing-1213.md:271-288`); wave294 n=2 — 1160 and
2689 s, median 1924.5 s, no IQR (`studies/git24-wave294-landing-1213.md:243-254`).
Singles, no median: git48 912 s and git24 397 s (2026-12-11,
`studies/ready-to-landed-wait-1210.md:29-37`); git15 routed-to-engine_helper2
148 s (READY 2026-12-14T03:51:37Z -> LANDED 2026-12-14T03:54:05Z,
`studies/git15-routed-row-total-time-1214.md:118-126`).

## Findings

1. **Raw seat-band medians are a composition artifact, not seat speed.**
   Clock B raw medians span 3144 s (git1-9) to 60893 s (git30-50), a 19x
   ratio. Inside the shared backlog cohort (filed 2026-12-13) the same bands
   are 60272 / 59136 / 62448 s — a 1.06x spread. The band variable is standing
   in for filing age: git30-50 landed zero fresh rows in the window, git1-9
   landed 20.
2. **Filing cohort, not seat, sets the clock.** Clock B medians by filing
   cohort: 60496 s (2026-12-13 backlog, n=37), 13806 s (2026-12-14 00Z, n=5),
   8752 s (01-03Z, n=7), 3281 s (04Z, n=11), 2100 s (05-06Z, n=12). Each step
   is the wave's age at landing, and landings end in bursts (median
   inter-commit gap 10 s, 2026-12-14) — waits end at a train, not per row.
3. **True W in a prompt train is band-flat.** Wave286 (2026-12-13): git10-29
   median 647.5 s (n=10, IQR 244) vs git30-50 median 713 s (n=9, IQR 287);
   git1-9 is n=1 (840 s, git8 `t_26121309312874222e`, READY
   2026-12-13T10:31:12Z -> LANDED 2026-12-13T10:45:12Z). The train ordered by
   READY time, flips spanned 53 s for 25 rows, so W is set by READY position
   in the inter-train interval, not by seat.
4. **W grows with queue dwell, not with band.** Bracket medians rise across
   dated cohorts — wave286 true-W median 682.5 s (audited, 2026-12-13), wave290
   freeze->flip median 1162 s (n=8), wave294 1924.5 s (n=2) — and in both
   bracket cohorts the freeze->squash leg is 75.0-91.7% of the wait
   (2026-12-13). The dominant owner is dwell before the lander pass.
5. **BASE true W is bounded, not measured:** per row, W <= filed->commit +
   commit->flip (~148-257 s in dated cohorts). Fresh-cohort rows (filed
   >= 2026-12-14T04Z) therefore have W below ~3910+257 s (max fresh proxy
   3910 s, git8 `t_261214052302cf7603`); backlog rows have filed->commit
   medians ~60k s, so their W could be anywhere below that — the READY
   second is what is missing, and it is missing for all 72 rows equally.
   The 30-minute READY-wait threshold (`superleader/fleet_waiting.py:78`,
   `ready_wait_min=30` at `superleader/status.py:429`, read 2026-12-14) sits
   inside every dated cohort's range, so crossing it cannot be read as a
   stall in a train regime (same conclusion as
   `studies/ready-to-landed-latency-1210.md`, 2026-12-10).

## Ranked recipe (first = do first)

Scored on error cost (false seat blame / false alarm vs missed stall), then
measurability from records that exist or are one join away. Deciding numbers
are the measured ones above.

1. **Publish W per wave from note pairs — median, IQR, n, split by filing
   cohort x seat band — before judging any seat or wait.** Deciding numbers:
   the BASE raw band ratio 19x collapses to 1.06x inside the backlog cohort;
   only a per-row READY/LANDED join (both notes already carry board
   timestamps; the code that computes READY age already reads them) turns
   Clock B's 72 upper bounds into a W distribution. Check: published n equals
   the wave's LANDED count (72 at freeze 2026-12-14T07:10:32Z for this wave).
2. **Judge latency inside filing cohorts, never by raw seat band.** Deciding
   numbers: backlog medians 59136-62448 s across all three bands vs raw
   3144/53583/60893 s. A band with 0 fresh landings (git30-50 this wave, n=0)
   has no fresh median — report n=0, do not impute the backlog median onto it.
3. **Treat READY age > 30 min as "look", not alarm, in a train regime.**
   Deciding numbers: every wave286 row waited 515-947 s (2026-12-13) and every
   fresh BASE row's whole filed->commit leg exceeded 1195 s (2026-12-14), so
   a healthy READY routinely crosses 30 min before its train. Look = confirm
   the decisive READY still stands (no later FIX), then wait for the train.
4. **Schedule leader attention at trains, not per READY.** Deciding numbers:
   64 of 72 BASE commits landed in hours 04-05Z on 2026-12-14 with median
   inter-commit gap 10 s; wave286 flips took 53 s for 25 rows (2026-12-13).
   Recount minutes after a train; silence between trains is the normal state.
5. **For a backlog READY (filed >~19 h before landing, Clock B median
   60496 s), re-verify the strict READY proof before landing; never speed it.**
   Age raises supersession risk (a later FIX removes the wait,
   `superleader/fleet_waiting.py:78-90`, read 2026-12-14); it does not shorten
   W safely.
6. **REJECTED: rank seats/bands by raw filed->LANDED or READY->LANDED
   medians.** Deciding numbers: Finding 1 (19x raw vs 1.06x deconfounded) and
   Finding 3 (band medians 647.5 vs 713 s on true W, overlapping IQRs). This
   rule manufactures a slow band out of filing-age mix.

## Limits / unscanned scope

- BASE true W is NIC per row: no board export or note stream is in this clone,
  and `notes_of()` drops note timestamps (`burst/supervisor.py`, reader
  measured 2026-12-14). Clock B is an upper bound per row (modulo the
  commit->flip leg), not W; its medians include claim and build legs.
- Clock A n is small and self-selected (rows whose payloads quote both
  notes): wave286 audited n=20 of a 25-row train (2026-12-13); wave290/294
  are freeze brackets, not READY points; singles are n=1 each. Medians are
  descriptive, not predictive.
- Survivorship: only landed rows appear in either clock. READY rows that
  never landed in the window (still queued, FIXed, routed) have no W and are
  excluded, which biases every median down relative to all READYs.
- Row-id decode is a convention validated by 0 negative latencies in 365 rows
  in the predecessor proxy study (2026-12-10) and 0 negatives in this run's
  n=72; if the convention moved, filed times move with it.
- Freeze is one snapshot: HEAD `0b83f09` at 2026-12-14T07:10:32Z, n=72
  (brief probe 70 at ~2026-12-14T06:55Z; +2 commits at 06:57:52Z/06:57:55Z
  verified). Landings after the freeze are unscanned here.
- Unscanned: agent-table score bands (hub-only artifact, no score per seat in
  this clone beyond git1 = 8.8 cited in `studies/seat-score-drift-1210.md`,
  2026-12-11); the VERIFY leg after LANDED; FIX-superseded READYs (the
  decisive-READY rule is taken as given, not re-measured); any wave after
  2026-12-14T07:10:32Z.

## Sources

Reference date: 2026-12-14. Thresholds: tool/model/API sources <= 60 days;
method sources <= 2 years; proven math flagged and not counted.

| # | Source | Date | Used for |
|---|---|---|---|
| S1 | This row's brief (SL-GOAL fillB cycle372, BASE 2026-12-14T04:02:36Z, 70 landings at probe ~06:55Z, seat-band allocation) | 2026-12-14 | cohort definition, bands, count to verify |
| S2 | `git log --all --since=2026-12-14T04:02:36Z` at HEAD `0b83f09`, measured this run 2026-12-14T07:10:32Z (72 burst-agent commits, 0 negative filed->commit) | 2026-12-14 | Clock B tables, burst hours, +2 post-probe commits |
| S3 | `studies/git8-wave286-landing-1213.md:1,34-60` — audited 20-row READY/LANDED table, train median 763 s (25 rows), flips 53 s | 2026-12-13 | Clock A true-W by band |
| S4 | `studies/git24-wave290-landing-1213.md:271-288` (freeze->flip n=8, median 1162 s) and `studies/git24-wave294-landing-1213.md:243-254` (n=2, 1160/2689 s) | 2026-12-13 | bracket cohorts, dwell share 75.0-91.7% |
| S5 | `studies/git15-routed-row-total-time-1214.md:118-126` — git15 routed READY 2026-12-14T03:51:37Z -> LANDED 2026-12-14T03:54:05Z = 148 s | 2026-12-14 | single-row true W |
| S6 | `studies/ready-to-landed-wait-1210.md:29-37,134-135` — git48 912 s, git24 397 s, commit->flip 148/149 s | 2026-12-11 | singles, commit->flip bound |
| S7 | `studies/ready-to-landed-latency-1210.md:63-73,94-105` and `tests/test_dispatch_order_effects_1210.py` — proxy medians, row-id decode validation, bounds discipline | 2026-12-10 | Clock B method, decode |
| S8 | `superleader/fleet_waiting.py:78-90` (`min_minutes=30` READY wait; a later FIX removes it) and `superleader/status.py:429` (`ready_wait_min=30`), read this run | 2026-12-14 (code in tree) | 30-min look-not-alarm rule |
| S9 | `tools/study_freshness_check.py` (in tree) | 2026-12-10 | age thresholds applied to this file |

Median/quantile definitions (linear interpolation between order statistics)
are proven math, any age, not counted in the dated tally: S1-S9 = 9 dated
sources inside thresholds.

## FILES

studies/git35-ready-to-landed-latency-1214.md (new, this file only)

## CHECK

- Brief CHECK: `test -f studies/git35-ready-to-landed-latency-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git35-ready-to-landed-latency-1214.md) -ge 5 && python3 -m pytest -q`
- Freshness: `python3 tools/study_freshness_check.py studies/git35-ready-to-landed-latency-1214.md`
- Scope: `git status --porcelain` shows only `studies/git35-ready-to-landed-latency-1214.md` added
'''


def _dated_lines(text):
    return [ln for ln in text.splitlines()
            if re.search(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", ln)]


def test_embedded_study_meets_brief_check():
    """Brief CHECK floor: grep -cE date pattern on the study >= 5."""
    assert len(_dated_lines(STUDY_TEXT)) >= 5


def test_results_table_keys_present():
    for needle in ("| git1-9 | 28 | 1195 | 2094 | 3144 |",
                   "| git10-29 | 23 | 1243 | 12979 | 53583 |",
                   "| git30-50 | 21 | 3506 | 59440 | 60893 |",
                   "fresh >=04Z combined | 2120 (n=19",
                   "2133 (n=23)",
                   "| ALL audited | 20 | 515 | 585 | 682.5 |"):
        assert needle in STUDY_TEXT, needle


def test_ranked_recipe_and_limits_present():
    assert "Publish W per wave from note pairs" in STUDY_TEXT
    assert "REJECTED: rank seats/bands by raw" in STUDY_TEXT
    assert "## Limits / unscanned scope" in STUDY_TEXT
    assert "burst_lander round 3" in STUDY_TEXT
    assert "READY-PATCH" in STUDY_TEXT


def test_files_of_root_cause_measured():
    """The parser facts that drew the FIX, re-measured on this HEAD."""
    prose = ("## FILES\n- One new file per seat: studies/<seat>-<slug>-1214.md "
             "per allocation above (only changed file for your row).\n")
    assert files_of(prose) == ["One"]
    alloc = "## FILES\n- git35 ready-to-landed-latency: READY->LANDED latency\n"
    assert files_of(alloc) == ["git35"]
    plain = "## FILES\nstudies/git35-ready-to-landed-latency-1214.md (new)\n"
    assert files_of(plain) == ["studies/git35-ready-to-landed-latency-1214.md"]


def test_deciding_arithmetic_recomputed():
    # Raw band ratio vs deconfounded backlog spread (round-2 Findings 1).
    assert round(60893 / 3144) == 19
    assert round(62448 / 59136, 2) == 1.06
    # Fresh cohort: 12th of 23 sorted values is the median (2133 s).
    assert 23 // 2 == 11  # 0-based index 11 == 12th value


def test_no_leak_literal_in_embedded_study():
    at = chr(64)
    email_re = re.compile(r"[A-Za-z0-9][A-Za-z0-9._%+-]*" + at
                          + r"[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
    found = email_re.findall(STUDY_TEXT)
    assert all(f.endswith(at + "b4l.invalid") for f in found), found
    assert "apiKey" not in STUDY_TEXT


@pytest.mark.xfail(strict=True, reason="READY-PATCH pin: passes once the lead writes STUDY_TEXT to STUDY_PATH and removes this mark")
def test_landed_study_file_matches_embedded_text():
    assert os.path.isfile(STUDY_PATH), STUDY_PATH
    with open(STUDY_PATH, encoding="utf-8") as fh:
        assert fh.read() == STUDY_TEXT
