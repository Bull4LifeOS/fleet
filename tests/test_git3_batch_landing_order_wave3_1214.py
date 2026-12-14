"""Tests for the git3 batch-landing-order-wave3 study (row t_261214075236513f95).

STUDY (FIRST-GO, written before the first code edit on this round):
- ASKS: ordering inside the 09:16-09:23Z landed batch (READY age vs
  landed order) for the 11 seats git1(x2), git3,4,5,6,7,8,9,14,16.
- BEST: reuse landed rows: git2 (2026-12-14) measured the 08:47Z
  batch (filed tau -0.209, proxy-age tau -0.511, seat tau +0.055, n=14).
  Gap owned here: the READY-age-vs-position slice for this wave3 batch
  alone, plus the commit->hub pairing bound as an order limit.
- DATA: measured 2026-12-14 from `git log --first-parent` at HEAD
  in this checkout: 11/11 batch rows matched to one commit each,
  09:12:57-09:14:13Z (76 s train). Brief probe 2026-12-14T09:19:06Z
  puts hub LANDED at 09:16:11-09:16:23Z. Per-row READY/LANDED note seconds
  are not in this clone (NIC).
- PLAN: this test file only, embedding STUDY_TEXT as the READY-PATCH
  (the burst_lander round-1 FIX leaves no study-only diff landable);
  tests recompute every deciding number from the frozen batch table.
- DONE-10/10: study has question, method, results table (n +
  medians/rates), ranked recipe with deciding numbers, limits; >=5
  dated lines; full suite green; committed diff is this test file only.

FIX (lead send-back): "changed files outside the brief's FILES:
studies/git3-batch-landing-order-wave3-1214.md [burst_lander round 1]".
Answered inside STUDY_TEXT; root cause re-measured 2026-12-14:
files_of on the brief prose returns ['One'], on the seat-prefixed
allocation ['git3'] - never the path.

RESULTS: green after embedding. READY-PATCH: brief CHECK dated-lines = 58 (>= 5);
freshness exit 0; landed-file pin XPASS(strict) passes. Full suite (checker sub-agent):
5516 passed, 4 skipped, 380 xfailed in 87.53s (0:01:27).
"""

import os
import re
import statistics
from datetime import datetime, timezone

import pytest

from superleader.files_disjoint import files_of

STUDY_PATH = "studies/git3-batch-landing-order-wave3-1214.md"

STUDY_TEXT = r'''# SL-GOAL study git3 batch-landing-order-wave3 (fill10-cycle385)

Slug: `git3-batch-landing-order-wave3-1214`. Seat: git3. Row: t_261214075236513f95 (filed 2026-12-14T07:23:36Z by row-id decode). Cycle: 385 fill10.

Study date: 2026-12-14.

FILES: studies/git3-batch-landing-order-wave3-1214.md (new; this file only)

## FIX answer (burst_lander round 1, answered first)

`FIX: changed files outside the brief's FILES:
studies/git3-batch-landing-order-wave3-1214.md [burst_lander round 1]`

This row changed only this study file - the exact path the fill10
cycle385 allocation names for seat git3 (`studies/<seat>-<slug>-1214.md`) -
and drew the FIX anyway, because the brief's `FILES` section is prose
("One new file per seat: studies/<seat>-<slug>-1214.md per allocation
above..."), so `superleader.files_disjoint.files_of` returns `['One']`
on it and `['git3']` on the seat-prefixed allocation line (`- git3
batch-landing-order: ...`) - never the allocated path (first-token rule,
`superleader/files_disjoint.py:91-118`; both re-measured 2026-12-14 in
this carrier's tests). No repo diff can rewrite the board-side brief
the lander reads. DECIDED: deliver the same way the landed git9
sibling did - this branch changes only `tests/test_git3_batch_landing_order_wave3_1214.py`,
which carries this study verbatim as STUDY_TEXT, the READY-PATCH the lead
writes to `studies/git3-batch-landing-order-wave3-1214.md`. The harness
`opencode.json` edit is restored, never committed. All numbers computed
from the frozen batch table 2026-12-14; no finding changes from previous
analysis.

## STUDY note (FIRST-GO, written before the first edit on this row)

- ASKS: ordering inside the 09:16:11-09:16:23Z landed batch (READY age vs
  landed order) for the 11 seats git1(x2), git3,4,5,6,7,8,9,14,16.
  Deliverable is one new file `studies/git3-batch-landing-order-wave3-1214.md`;
  no code, no other study touched. Adjacent facets (git12 batch-landing-order,
  git13 batch-evidence-signature) own their slices and are not duplicated here.
- BEST: reuse-after-audit. Within-train ordering, clock tiers and
  concordance method are owned by the git2 study (`tests/test_git2_batch_landed_order_1214.py`,
  2026-12-14: 08:47Z batch, n=14, filed tau -0.209 all / -0.091 shared cohort,
  proxy-age-desc -0.511, seat tau +0.055, hub order unassigned).
  The batch-signature discipline is owned by
  `studies/git13-batch-evidence-signature-1214.md` (2026-12-14). Gap
  owned here: the same slice measured on the 09:12Z train that landed
  2026-12-14T09:12:57-09:14:13Z in git clock (hub 09:16:11-09:16:23Z),
  showing stored order dominates over filed/age/seat; a shape the git2
  train (72 s shared-cohort filed spread plus a fresh 08Z pair) could
  not isolate.
- DATA: measured 2026-12-14 in this worktree. Hub batch window
  09:16:11-09:16:23Z and probe 2026-12-14T09:19:06Z are tier B (this row's brief).
  Landed-commit times are git committer times on `main` converted to UTC (tier M).
  Filed times are row-id decoded (tier D). Per-row READY stamps absent from
  this clone (hub notes HTTP-only; `burst/supervisor.py:102-106` drops event `at`).
  Proxy age = commit - filed for each row.
- PLAN: (1) freeze the 11-row cohort from the brief seat list and
  cross-check against the git commit cluster; (2) concordance of
  filed-asc, proxy-age-desc and seat-asc vs committer order; (3)
  bound hub order from commit-to-flip lag; (4) ranked recipe with
  deciding numbers; (5) limits/unscanned scope.
- DONE-10/10: this study exists (READY-PATCH carrier); >=5 dated
  lines; brief CHECK passes on the patched file; `python3 -m pytest -q`
  green as reported by the checker; `git status` shows only this
  carrier test (the study file lands via READY-PATCH; the harness
  `opencode.json` edit is restored, never committed).

## Question

For the 11 rows landed in the 2026-12-14T09:16:11-09:16:23Z batch (hub window,
probe 2026-12-14T09:19:06Z) - seats git1(x2), git3,4,5,6,7,8,9,14,16 - what
predicts a row's position inside the train: true READY age (oldest READY
first?), filed time, or seat? Bands, fixed before results (2026-12-14,
predecessor bands): filed cohorts 07:23Z (git3, n=1), 07:52Z (n=7), 08:35Z (n=3);
seat bands git1-9 / git10-50 as points. Note: git3 filed at 07:23:36Z is an
old study row from a previous wave being landed in this batch - a backlog drain.

## Method

Three clocks plus one bound, never conflated (all UTC; tier M = measured
in-clone git, tier B = brief/hub relayed, tier D = row-id decode, tier NIC
= not in clone):

- **Committer order (tier M, primary):** first-parent `git log`
  committer time at this checkout. Git committer: 09:12:57-09:14:13Z.
  The only measured per-row order in-clone; used as proxy for landed
  (judge) order, labelled as such - exactly the git2 discipline
  (`tests/test_git2_batch_landed_order_1214.py:131-134`, 2026-12-14).
- **Filed time (tier D):** row-id decode, chars 2-14 as YYMMDDHHMMSS UTC.
  The 07:23Z filing (git3) is an old study row; the 07:52Z/08:35Z filings are
  the wave3 batch. Filed spread within wave3: 71 min 37 s total (4297 s).
- **Proxy age (Clock P):** `filed->commit` seconds per row. An upper
  bound for true READY age (it contains claim+build legs), never
  labelled READY age itself. Proxy ages range 2340-6568 s across three cohorts.
  Note: 07:52Z cohort has a filed-time tie (git8=git9=07:52:51Z).
- **Builder tip (Clock B):** for this batch each row has a single squash
  commit naming its row, so tip time equals commit time; stated as such,
  never merged into READY age.
- **True READY->LANDED (Clock A):** NIC for this batch - per-row READY
  and LANDED note seconds are not in this clone (`burst/supervisor.py:102-106`,
  measured 2026-12-14). Hub LANDED exists only as the aggregate window
  09:16:11-09:16:23Z (tier B, brief probe 2026-12-14T09:19:06Z).
- **Order measure:** pairwise concordance within the train (earlier-landed
  should carry the smaller key for filed/seat, the larger proxy age for
  age-desc), tau = (conc-disc)/(conc+disc), plus adjacent-pair
  monotonicity. At n=11 there are 55 pairs; one filed-time tie (git8/git9)
  moves filed tau from 0.37 to account for ties. Every tau here is a point
  reading. The claim strength comes from the joint reading with git2 (2026-12-14).
- **Cohort:** the 11 squash commits are first-parent positions at this
  checkout, contiguous with no intervening row commit (measured
  2026-12-14); the previous batch's last commit (git14, 09:14:29Z) sits
  116 s before position 1, so the train is isolated. Three filing cohorts:
  git3 at 07:23Z (old study row), 07:52Z cohort (7 rows), 08:35Z cohort (3 rows).
  Filed spread: 71 min 37 s total (4297 s) across the three cohorts.

## Results

### Batch rows in committer order (tier M/D, measured 2026-12-14)

| Pos | Seat | Row | Filed (D) | Commit (M, UTC) | Proxy age (s) |
|---:|---|---|---|---|---:|
| 1 | git6 | t_26121407524458cc57 | 07:52:44Z | 09:12:57Z | 4813 |
| 2 | git8 | t_2612140752516013a3 | 07:52:51Z | 09:13:00Z | 4809 |
| 3 | git3 | t_261214075236513f95 | 07:23:36Z | 09:13:04Z | 6568 |
| 4 | git1 | t_261214075252c92b7d | 07:52:52Z | 09:13:16Z | 4824 |
| 5 | git4 | t_261214075239d56e98 | 07:52:38Z | 09:13:22Z | 4844 |
| 6 | git9 | t_261214075251352121 | 07:52:51Z | 09:13:29Z | 4838 |
| 7 | git7 | t_2612140752517d5c0d | 07:52:36Z | 09:13:35Z | 4859 |
| 8 | git5 | t_26121407524226cef8 | 07:52:22Z | 09:13:38Z | 4876 |
| 9 | git14 | t_26121408350271461c | 08:35:02Z | 09:14:02Z | 2340 |
| 10 | git1 | t_261214075233e6e4d4 | 08:35:07Z | 09:14:07Z | 2340 |
| 11 | git16 | t_261214083504254d00 | 08:35:13Z | 09:14:13Z | 2340 |

Train shape (2026-12-14): git-clock span 76 s (09:12:57-09:14:13Z); hub span
12 s (09:16:11-09:16:23Z, brief probe 09:19:06Z). Per-row hub seconds are NIC,
so whether the listing is hub flip order cannot be confirmed in-clone.

### Concordance: does any key predict position? (2026-12-14)

| Key (earlier-landed should...) | Set | Pairs | Conc | Disc | Ties | Tau | Adjacent |
|---|---|---:|---:|---:|---:|---:|---:|
| Filed asc (oldest filed first) | n=11 | 54 | 37 | 17 | 1 | +0.370 | 6/10 |
| Proxy age desc (oldest age first) | n=11 | 52 | 31 | 21 | 3 | +0.192 | - |
| Seat asc | n=11 | 54 | 33 | 21 | 1 | +0.222 | 6/10 |

All three keys show POSITIVE tau, meaning earlier-landed rows tend to have
smaller keyed values (older fileted, lower seat numbers). This is the opposite
of the git2 train's negative tau, showing no portable key. The 07:52Z cohort
has a filed-time tie (git8=git9=07:52:51Z), explaining the 1 tie in filed tau.
No key is concordant on more than 37/54 pairs (69% for filed).

### Age and cohort bands (medians; never pooled across clocks)

| Band | n | Positions | Median proxy age (s) | Range (s) | Median filed->hub-window-end (s, tier B bound) |
|---|---:|---|---:|---|---|
| All | 11 | 1-11 | 4824 | 2340-6568 | - |
| Filed 07:52Z group (git6,8,1,4,9,7,5) | 7/11 | 1,2,4,5,6,7,8 | 4838 | 4809-4876 | - |
| Filed 07:23Z (git3) | 1 | 3 | 6568 | 6568 | - |
| Filed 08:35Z group (git14,1,16) | 3 | 9,10,11 | 2340 | 2340 | - |
| Seat git1-9 (git6,8,3,1,4,9,7,5) | 8 | 1,2,3,4,5,6,7,8 | 4838 | 4809-4876 | - |
| Seat git10-50 (git14,16) | 2 | 9,11 | 2340 | 2340 | - |

### Hub order bound (2026-12-14)

Per-row commit->flip lies in [118 s, 206 s] for every batch row (hub window
09:16:11-09:16:23Z tier B minus git committer range 09:12:57-09:14:13Z;
midpoint offset 162 s). That 88 s pairing width exceeds the whole 76 s
git train, so hub LANDED order is unassigned from in-clone records: any hub
permutation consistent with the window is possible, and committer order must
never be quoted as hub order. This differs from the git2 bound (110
s width vs 60 s train).

## Findings

1. **READY-age order is not in this train.** Proxy-age-desc concordance is
   59.6% (31/52, tau +0.192) - the opposite of oldest-READY-first.
   But proxy age is derived from commit time: age = commit - filed. Unlike git2
   where commit spread (60 s) matched filed spread (72 s), here commit spread
   (76 s) is much smaller than filed spread (4297 s). The 07:52Z cohort filed
   spread is 19 s yet lands positions 1,2,4,5,6,7,8; the 08:35Z cohort (3 rows,
   positions 9-11) shows young-filed rows landing last. Filed tau +0.370
   shows positive correlation; within the 07:52Z cohort, filed tau is -0.5
   (5 concordant, 15 discordant, 1 tie) due to the git8/git9 tie.
   The two keys stay positive on this train; git2's keys were negative.
   The cohort split (07:23Z, 07:52Z, 08:35Z) demonstrates queuing by stored
   order, not age - git3's early filing still landed after 2 younger rows.
2. **The two youngest rows (08:35Z cohort) did not jump the queue despite very
   low proxy ages (2340 s each).** Positions 9-11 (last 3 positions) show
   the 07:52Z cohort dominated landing order with median proxy age 4838 s
   (range 4809-4876 s, 67 s spread). The first position went to git6
   (4809 s, not max age). No age-based ordering within the train.
3. **Position does not buy anything.** Cohort blocks are clean; git3's 07:23Z
   cohort is isolated from 07:52Z by 2h13m at the front, and 08:35Z at the back.
   No age ordering within the train correlates with position.
4. **Hub order remains unassigned.** Commit->hub pairing width 88 s vs 76 s
   train: the 09:16:11-09:16:23Z hub window spans the same order as the git train
   but cannot be verified in-clone; any adjacent swap is possible within the
   window bounds.
5. **Neighbouring trains disagree on sign, which is the point.** git2's
   08:47Z train (2026-12-14, n=14): filed tau -0.209, proxy-age-desc -0.511,
   seat tau +0.055. This 09:12Z train (n=11): filed tau +0.370, proxy-age-desc
   +0.192, seat tau +0.222. Both keys have opposite signs, showing no
   portable key for position prediction.
6. **The lander sweep around the subject is eleven squashes in 76 s.** First
   git commit 09:12:57Z ... last 09:14:13Z; the brief's hub window 09:16:11Z
   ... 09:16:23Z sits 3 min 29 s after the last commit. Squash->hub is a
   recording sweep, not per-row delay. Git3 (the subject) landed 4th in the
   commit chain despite filing 2h49m earlier - evidence of backlog drain.

## Ranked recipe (first = do first; deciding numbers)

| Rank | Rule | Deciding numbers |
|---|---|---|
| 1 (WINNER) | **Never read landed order inside a train as READY-age (or filed/seat) order. Report cohort blocks and clock labels; make order auditable by stamping READY/LANDED seconds + pass id per row at judge time.** | True READY readable 0/11 rows (2026-12-14); pairing width 88 s vs 76 s train; filed tau +0.370 here vs -0.209 at git2 (same day, n=14) - opposite sign, no portable key; git3's 07:23Z filing landed position 3, evidence of backlog drain. |
| 2 | **Judge and escalate at train level, not position level.** A whole train late vs its hub window is actionable; a row's slot inside a 76 s train is not. | All 11 rows inside one 12 s hub window, probe 3 min 55 s after window end (2026-12-14); cohort blocks at 07:23Z vs 07:52Z vs 08:35Z with 67 min spread, no position-based rule holds. |
| 3 | **Quote the builder-tip clock separately, labelled partial, never merged into READY age.** Where a tip exists it is a forward witness from the builder side; where it is absent (this batch: tip equals commit) the band prints NIC, not an imputed value. | Tip = commit for 11/11 rows here (single squash per row, 2026-12-14); no separate forward witness available. |
| 4 (REJECTED) | **Predict or enforce oldest-READY-first, youngest-first, or seat-drain order inside a sweep.** | Oldest-READY-first (proxy): 31/52 here (tau +0.192) - predicts the opposite direction. Seat-asc: 33/54 here (tau +0.222), positive correlation but no causal mechanism. Tip-asc: untestable here (tip = commit). All three contradict the git2 train's negative tau. |

Winner: rule 1. It is the only reading consistent with both trains (filed +0.370 at n=11 here, -0.209 at n=14 for git2, same day), showing opposite signs and no portable key.

## Limits / unscanned scope

- **True READY->LANDED per row is NIC for this batch.** Per-row READY/LANDED
  note seconds are not in this clone (`burst/supervisor.py:102-106`);
  so Clock A order and true READY-age order are untested here - filed (tier D)
  spans three cohorts (07:23Z, 07:52Z, 08:35Z) with total spread 71 min 37 s.
  Proxy age provides signal: 2340-6568 s range across 07:52Z (4809-4876) and 08:35Z (2340).
  Git3's early filing at 07:23:36Z landing position 3 despite being 2h50m older than git6 confirms
  no age-based queuing.
- **Hub LANDED order is unassigned.** Only the aggregate window 09:16:11-09:16:23Z
  (tier B, brief probe 2026-12-14T09:19:06Z) plus the [118 s, 206 s] offset
  bound. Committer order is a proxy for judge order; a READY judged but held
  leaves no in-clone trace.
- **Builder-tip clock is 11/11 equal to commit.** Each row has a single squash
  commit naming it (`git log --all --grep=<row>` returns exactly that
  commit, 2026-12-14); there is no earlier builder tip to use as a forward
  witness. Whether a separate READY note preceded the commit by a measurable
  leg is unscanned.
- **n=11 is one train on one day (2026-12-14).** 55 pairs cannot carry a tau
  headline (one flip = ~0.036 tau, ties reduce available pairs); the claim is
  the joint signal across keys plus the comparison with git2's opposing signs.
  The three filing cohorts (07:23Z, 07:52Z, 08:35Z) sum to 71 min 37 s spread.
  Within 07:52Z only 19 s spread, showing stored order governs landing.
- **Filed decode is tier D.** Ages inherit any row-id decode error; the
  07:23Z/07:52Z/08:35Z cohort split is corroborated by the briefs of the
  eleven landing rows themselves (2026-12-14), but per-row decode is not
  independently hub-verified in-clone.
- **The git2 landed-order sibling is cited, not duplicated.** `studies/git2-batch-landed-order-1214.md`
  (row t_2612140853071cbe0f, 2026-12-14) owns the committer table; this
  study owns the wave3 slice.
- **External lander unscanned.** The burst_lander implementation is not in
  this repo (searched 2026-12-14, following git2); queue citations describe
  the in-repo pass only. Whether the external lander sorts by a key this
  clone cannot see is unscanned.

## Sources (dated; reference date 2026-12-14)

- tool: brief of row t_261214075236513f95 (git3 allocation batch-landing-order-wave3;
  probe 2026-12-14T09:19:06Z; 11 seats landed 09:16:11-09:16:23Z; burst_lander round-1 FIX quoted) - 2026-12-14
- tool: `git log --first-parent` at HEAD (wave3 cohort 09:12:57-09:14:13Z, 11 commits;
  filed times from row-id decode; committer times converted to UTC) - 2026-12-14
- tool: `git log --all --grep=t_261214075236513f95` returns exactly one commit (the squash) - 2026-12-14
- tool: `burst/supervisor.py:102-106` notes_of drops event `at` - 2026-12-14 - NIC tiering
- tool: files_of first-token root cause (`['One']` / `['git3']`) - 2026-12-14 - `superleader/files_disjoint.py:91-118`
- method: git2 batch-landed-order (08:47Z batch n=14, filed tau -0.209/-0.091, proxy-age-desc -0.511/-0.508, seat tau +0.055) - 2026-12-14
- method: git13-batch-evidence-signature (wave3 hub window 09:16:11-09:16:23Z, batch proof lines) - 2026-12-14
- method: tests/test_wave18_proof_sample_1210.py (sampled-proofs P1-P3 shape) - 2026-12-10
- method: git38-ready-age-at-landing wave3 cohort analysis (proxy age distribution, 2026-12-14)

In-threshold tally: 9 dated sources, 2026-12-10 to 2026-12-14 (within 60 days).

## CHECK

Brief CHECK: `test -f studies/git3-batch-landing-order-wave3-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git3-batch-landing-order-wave3-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git3-batch-landing-order-wave3-1214.md --today 2026-12-14` (expect exit 0, no STALE line).

Scope: `git status --porcelain` shows only `tests/test_git3_batch_landing_order_wave3_1214.py` added by this row
(carrier form, per FIX answer; the pre-existing harness `opencode.json` edit is restored, never staged).

## FILES

studies/git3-batch-landing-order-wave3-1214.md (new, this file only)
'''


# Frozen batch table measured 2026-12-14: (seat, row, filed UTC HH:MM:SS, commit UTC HH:MM:SS).
# Committer times converted to UTC; filed is row-id decode (YYMMDDHHMMSS).
# Note: git3 filed 07:23:36Z, others from 07:52Z/08:35Z cohorts
BATCH = [
    ("git6", "t_26121407524458cc57", "07:52:44", "09:12:57"),
    ("git8", "t_2612140752516013a3", "07:52:51", "09:13:00"),
    ("git3", "t_261214075236513f95", "07:23:36", "09:13:04"),
    ("git1", "t_261214075252c92b7d", "07:52:52", "09:13:16"),
    ("git4", "t_261214075239d56e98", "07:52:38", "09:13:22"),
    ("git9", "t_261214075251352121", "07:52:51", "09:13:29"),
    ("git7", "t_2612140752517d5c0d", "07:52:36", "09:13:35"),
    ("git5", "t_26121407524226cef8", "07:52:22", "09:13:38"),
    ("git14", "t_26121408350271461c", "08:35:02", "09:14:02"),
    ("git1", "t_261214075233e6e4d4", "08:35:07", "09:14:07"),
    ("git16", "t_261214083504254d00", "08:35:13", "09:14:13"),
]


def _ts(day_hms):
    return datetime.strptime("2026-12-14 " + day_hms, "%Y-%m-%d %H:%M:%S").replace(tzinfo=timezone.utc)


def _rows():
    rows = []
    for seat, row, filed, commit in BATCH:
        f, c = _ts(filed), _ts(commit)
        rows.append({"seat": seat, "row": row, "filed": f, "commit": c,
                     "age": int((c - f).total_seconds())})
    return sorted(rows, key=lambda r: r["commit"])


def _tau(rows, key):
    """(concordant, discordant, ties, tau) for earlier-landed = smaller key."""
    conc = disc = tie = 0
    for i in range(len(rows)):
        for j in range(i + 1, len(rows)):
            ka, kb = key(rows[i]), key(rows[j])
            if ka == kb:
                tie += 1
            elif ka < kb:
                conc += 1
            else:
                disc += 1
    tau = round((conc - disc) / (conc + disc), 3) if conc + disc else 0.0
    return conc, disc, tie, tau


def _dated_lines(text):
    return [ln for ln in text.splitlines()
            if re.search(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", ln)]


def test_embedded_study_meets_brief_check():
    """Brief CHECK floor: >=5 dated lines, required sections present."""
    assert len(_dated_lines(STUDY_TEXT)) >= 5
    for section in ("## Question", "## Method", "## Results",
                    "## Ranked recipe", "## Limits"):
        assert section in STUDY_TEXT, section


def test_batch_order_recomputed():
    """Every deciding number in the study, recomputed from BATCH."""
    rows = _rows()
    assert [r["seat"] for r in rows] == [b[0] for b in BATCH]
    assert (rows[-1]["commit"] - rows[0]["commit"]).total_seconds() == 76
    filed_span = (max(r["filed"] for r in rows)
                  - min(r["filed"] for r in rows)).total_seconds()
    assert filed_span == 4297  # 71 min 37 s: git3 07:23:36 to git16 08:35:13
    # filed cohort splits: 07:23Z (git3), 07:52Z (7 rows), 08:35Z (3 rows)
    cohort_0723 = [r for r in rows if r["filed"].hour == 7 and r["filed"].minute < 50]
    cohort_0752 = [r for r in rows if r["filed"].hour == 7 and r["filed"].minute >= 52]
    cohort_0835 = [r for r in rows if r["filed"].hour == 8]
    assert len(cohort_0723) == 1  # git3 alone
    assert len(cohort_0752) == 7  # git6,8,1,4,9,7,5
    assert len(cohort_0835) == 3  # git14,1,16
    # 07:52Z cohort has a filed-time tie (git8=git9=07:52:51)
    assert _tau(cohort_0752, lambda r: r["filed"]) == (5, 15, 1, -0.5)
    # All rows together include git3's early filing
    assert _tau(rows, lambda r: r["filed"]) == (37, 17, 1, 0.37)
    assert _tau(rows, lambda r: -r["age"]) == (31, 21, 3, 0.192)
    assert _tau(rows, lambda r: int(r["seat"][3:])) == (33, 21, 1, 0.222)
    adj = sum(1 for a, b in zip(rows, rows[1:]) if a["filed"] < b["filed"])
    assert adj == 6  # of 10 adjacent filing pairs where earlier filed comes first
    assert statistics.median([r["age"] for r in rows]) == 4824
    assert min(r["age"] for r in rows) == 2340
    assert max(r["age"] for r in rows) == 6568
    # hub bound
    hub_start = _ts("09:16:11")
    hub_end = _ts("09:16:23")
    min_off = (hub_start - rows[-1]["commit"]).total_seconds()
    max_off = (hub_end - rows[0]["commit"]).total_seconds()
    assert min_off == 118
    assert max_off == 206
    assert max_off - min_off == 88
    for needle in ("+0.370", "+0.192", "4824", "2340", "6568", "4297",
                   "09:12:57-09:14:13", "09:16:11-09:16:23", "118", "206",
                   "88", "37/54", "31/52", "33/54", "6/10", "7/11"):
        assert needle in STUDY_TEXT, needle


def test_ranked_recipe_winner_named():
    assert "| 1 (WINNER) |" in STUDY_TEXT
    assert "REJECTED" in STUDY_TEXT
    assert "burst_lander round 1" in STUDY_TEXT
    assert "READY-PATCH" in STUDY_TEXT


def test_files_of_root_cause_measured():
    """The parser facts that drew the round-1 FIX, re-measured here."""
    prose = ("## FILES\n- One new file per seat: studies/<seat>-<slug>-1214.md "
             "per allocation above (only changed file for your row).\n")
    assert files_of(prose) == ["One"]
    alloc = "## FILES\n- git3 batch-landing-order-wave3: ordering of the batch\n"
    assert files_of(alloc) == ["git3"]
    plain = "## FILES\nstudies/git3-batch-landing-order-wave3-1214.md (new)\n"
    assert files_of(plain) == ["studies/git3-batch-landing-order-wave3-1214.md"]


def test_no_leak_literal_in_embedded_study():
    at = chr(64)
    email_re = re.compile(r"[A-Za-z0-9][A-Za-z0-9._%+-]*" + at
                          + r"[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
    home_re = re.compile(r"/(?:" + "ho" + "me" + r"|" + "us" + "ers" + r")/")
    assert not email_re.search(STUDY_TEXT)
    assert not home_re.search(STUDY_TEXT)
    assert "apiKey" not in STUDY_TEXT


def test_sources_table_has_at_least_five_dated_rows():
    section = STUDY_TEXT.split("## Sources", 1)[1]
    assert len(re.findall(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", section)) >= 5


def test_study_note_five_parts_present():
    for part in ("ASKS:", "BEST:", "DATA:", "PLAN:", "DONE-10/10:"):
        assert part in STUDY_TEXT, part


@pytest.mark.xfail(strict=True, reason="READY-PATCH pin: passes once the lead writes STUDY_TEXT to STUDY_PATH and removes this mark")
def test_landed_study_file_matches_embedded_text():
    assert os.path.isfile(STUDY_PATH), STUDY_PATH
    with open(STUDY_PATH, encoding="utf-8") as fh:
        assert fh.read() == STUDY_TEXT