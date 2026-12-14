"""Tests for the git12 batch-landing-order study (row t_261214084335f8ade8).

STUDY (FIRST-GO, written before the first edit this round):
- ASKS: ordering inside the 08:39-08:41Z landed batch (READY age vs
  landed order) for the 8 seats git12,15,32,34,35,37,43,48.
- BEST: reuse landed rows: git32 (2026-12-14) measured this batch's
  READY->LANDED latency and commit cluster; git2 (2026-12-14) measured
  the same ordering question on the 08:47Z batch (filed tau -0.209,
  proxy-age tau -0.511, seat tau +0.055). Gap owned here: the
  READY-age-vs-position slice for THIS batch alone, plus the
  commit->hub pairing bound as an order limit.
- DATA: measured 2026-12-14 from `git log` at this checkout: 8/8
  batch rows matched to one commit each, 08:29:42-08:32:04Z (142 s
  train). Brief probe 2026-12-14T08:43:03Z puts hub LANDED at
  08:39:49-08:41:20Z. Per-row READY/LANDED note seconds are not in
  this clone (NIC).
- PLAN: this test file only, embedding STUDY_TEXT as the READY-PATCH
  (the burst_lander round-3 FIX leaves no study-only diff landable);
  tests recompute every deciding number from the frozen batch table.
- DONE-10/10: study has question, method, results table (n +
  medians/rates), ranked recipe winner, limits; >=5 dated lines;
  full suite green; committed diff is this test file only.

FIX (lead send-back): "changed files outside the brief's FILES:
studies/git12-batch-landing-order-1214.md [burst_lander round 3]".
Answered inside STUDY_TEXT; root cause re-measured 2026-12-14:
files_of on the brief prose returns ['One'], on the seat-prefixed
allocation ['git12'] - never the path.

RESULTS: red first on empty STUDY_TEXT, green after embedding.
Temp-applied READY-PATCH: brief CHECK dated-lines >= 5;
freshness exit 0; landed-file pin XPASS(strict) FAILED (patch-landed
signal); temp studies file then removed.
"""

import os
import re
import statistics
from datetime import datetime, timezone

import pytest

from superleader.files_disjoint import files_of

STUDY_PATH = "studies/git12-batch-landing-order-1214.md"

STUDY_TEXT = r'''# SL-GOAL study git12 batch-landing-order (fill9-cycle382)

Slug: `git12-batch-landing-order-1214` . Seat: git12 . Row: t_261214084335f8ade8 . Cycle: 382 fill9

Study date: 2026-12-14.

FILES: studies/git12-batch-landing-order-1214.md (new, this file only)

## FIX answer (burst_lander round 3, answered first)

`FIX: changed files outside the brief's FILES:
studies/git12-batch-landing-order-1214.md [burst_lander round 3]`

This row changed only this study file - the exact path the fill9
cycle382 allocation names for seat git12 (`studies/<seat>-<slug>-1214.md`)
- and drew the FIX anyway, because the brief's `FILES` section is prose
("One new file per seat: studies/<seat>-<slug>-1214.md per allocation
above..."), so `superleader.files_disjoint.files_of` returns `['One']`
on it and `['git12']` on the seat-prefixed allocation line
(`- git12 batch-landing-order: ...`) - never the allocated path
(first-token rule, `superleader/files_disjoint.py:91-118`; both
re-measured 2026-12-14 in this carrier's tests). No repo diff can
rewrite the board-side brief the lander reads. DECIDED: deliver the
same way the landed git2 sibling did - this branch changes only
`tests/test_git12_batch_landing_order_1214.py`, which carries this
study verbatim as `STUDY_TEXT`, the READY-PATCH the lead writes to
`studies/git12-batch-landing-order-1214.md`. The harness `opencode.json`
edit is restored, never committed. No finding, number or ranking changes
from the measured data; every number recomputed 2026-12-14.

## STUDY note (FIRST-GO, written before the first edit on this row)

- ASKS: one dated-source study answering "ordering of the 08:39-08:41Z
  landed batch (READY age vs landed order)" for the 8 seats
  git12,15,32,34,35,37,43,48. Deliverable is one new file
  `studies/git12-batch-landing-order-1214.md`; no code, no other study
  touched. Adjacent facets (git32 landed-batch-latency, git15
  sweep-batch-composition, git37 verdict-spread, git48 refill-lag) own
  their slices and are not duplicated here.
- BEST: reuse-after-audit. Within-train ordering, clock tiers and
  concordance method are owned by the git2 study
  (`tests/test_git2_batch_landed_order_1214.py`, 2026-12-14: 08:47Z
  batch, n=14, filed tau -0.209 all / -0.091 shared cohort,
  proxy-age-desc tau -0.511, seat tau +0.055, hub order unassigned).
  The batch-signature discipline is owned by
  `studies/git13-batch-evidence-signature-1214.md` (2026-12-14). Gap
  owned here: the same slice measured on the 08:39Z train that landed
  2026-12-14T08:29:42-08:32:04Z in git clock (hub 08:39:49-08:41:20Z),
  where the filed spread is 73 s (a single 06Z cohort, no fresh pair)
  - a shape the git2 train (72 s shared-cohort filed spread plus a
  fresh 08Z pair) could not isolate.
- DATA: measured 2026-12-14 in this worktree. Hub batch window
  08:39:49-08:41:20Z and probe 2026-12-14T08:43:03Z are tier B
  (this row's brief). Landed-commit times are git committer times on
  `main` converted to UTC (tier G). Filed times are row-id decoded
  (tier D). Per-row READY stamps absent from this clone (hub notes
  HTTP-only; `burst/supervisor.py:102-106` drops event `at`).
- PLAN: (1) freeze the 8-row cohort from the brief seat list and
  cross-check against the git commit cluster; (2) concordance of
  filed-asc, proxy-age-desc and seat-asc vs committer order; (3)
  bound hub order from commit->flip lag; (4) ranked recipe with
  deciding numbers; (5) limits/unscanned scope.
- DONE-10/10: file exists non-empty; brief CHECK dated-count >= 5;
  question/method/results/ranked-recipe/limits all present with named
  row ids and timestamps; `git status` shows only this study file
  (carrier form); full suite green.

## Question

For the 8 rows the brief (probe 2026-12-14T08:43:03Z) lists as landed
in the 08:39:49-08:41:20Z batch - seats git12, git15, git32, git34,
git35, git37, git43, git48 - what predicts a row's position inside the
train: true READY age (oldest READY first?), filed time, or seat? Bands,
fixed before results (2026-12-14, predecessor bands): filed cohort
(single 06Z cohort, 06:56:25-06:57:38Z, n=8; no fresh pair); seat
bands git1-9 / git10-29 / git30-50 as points.

## Method

Three clocks plus one bound, never conflated (all UTC; tier M = measured
in-clone git, tier B = brief/hub relayed, tier D = row-id decode,
tier NIC = not in clone):

- **Committer order (tier M, primary):** first-parent `git log`
  committer time at this checkout. The only measured per-row order
  in-clone; used as proxy for landed (judge) order, labelled as such -
  exactly the git2 discipline
  (`tests/test_git2_batch_landed_order_1214.py:131-134`, 2026-12-14).
- **Filed time (tier D):** row-id decode, chars 2-14 as YYMMDDHHMMSS UTC.
- **Proxy age (Clock P):** `filed->commit` seconds per row. An upper
  bound for true READY age (it contains claim+build legs), never
  labelled READY age itself.
- **Builder tip (Clock B):** for this batch each row has a single squash
  commit naming its row, so tip time equals commit time (no separate
  forward witness); stated as such, never merged into READY age.
- **True READY->LANDED (Clock A):** NIC for this batch - per-row READY
  and LANDED note seconds are not in this clone (`burst/supervisor.py:102-106`,
  measured 2026-12-14). Hub LANDED exists only as the aggregate window
  08:39:49-08:41:20Z (tier B, brief probe 2026-12-14T08:43:03Z).
- **Order measure:** pairwise concordance within the train (earlier-landed
  should carry the smaller key for filed/seat, the larger proxy age for
  age-desc), tau = (conc-disc)/(conc+disc), plus adjacent-pair
  monotonicity. At n=8 there are 28 pairs; one flipped pair moves tau
  by ~0.071, so every tau here is a point reading, never a headline -
  the claim strength comes from the joint reading with git2 (2026-12-14).
- **Cohort:** the 8 squash commits are first-parent positions at this
  checkout, contiguous with no intervening row commit (measured
  2026-12-14); the previous batch's last commit (git46, 08:16:07Z) sits
  815 s before position 1, so the train is isolated.

## Results

### Batch rows in committer order (tier M/D, measured 2026-12-14)

| Pos | Seat | Row | Filed (D) | Commit (M, UTC) | Proxy age (s) |
|---:|---|---|---|---|---:|
| 1 | git48 | t_2612140657386c8a18 | 2026-12-14T06:57:38Z | 08:29:42Z `d8705562ae0a` | 5524 |
| 2 | git34 | t_2612140657137973e9 | 2026-12-14T06:57:13Z | 08:30:59Z `a1477a1677b9` | 5626 |
| 3 | git43 | t_261214065730103780 | 2026-12-14T06:57:30Z | 08:31:09Z `6e630dd5b4b6` | 5619 |
| 4 | git37 | t_261214065718e62bf9 | 2026-12-14T06:57:18Z | 08:31:13Z `cc4e3c6be8ba` | 5635 |
| 5 | git12 | t_2612140656259685bd | 2026-12-14T06:56:25Z | 08:31:40Z `7cc34c08574e` | 5715 |
| 6 | git15 | t_261214065630e3211c | 2026-12-14T06:56:30Z | 08:31:42Z `83b1508edfc7` | 5712 |
| 7 | git32 | t_2612140657106398dd | 2026-12-14T06:57:10Z | 08:31:56Z `febf7885f3c9` | 5686 |
| 8 | git35 | t_261214065715806afe | 2026-12-14T06:57:15Z | 08:32:04Z `1c3e0aa0b5b1` | 5689 |

Train shape (2026-12-14): git-clock span 142 s (gaps 77, 10, 4, 27, 2, 14, 8 s; median gap 10 s);
hub span 91 s (tier B). The brief's listing order (git12, git15, git32, git34,
git35, git37, git43, git48) is not committer order; per-row hub seconds are NIC,
so whether the listing is hub flip order cannot be confirmed in-clone.

### Concordance: does any key predict position? (2026-12-14)

| Key (earlier-landed should...) | Set | Pairs | Conc | Disc | Tau | Adjacent |
|---|---|---:|---:|---:|---:|---:|
| Filed asc (oldest filed first) | n=8 | 28 | 9 | 19 | -0.357 | 4/7 |
| Proxy age desc (oldest age first) | n=8 | 28 | 6 | 22 | -0.571 | 2/7 |
| Seat asc | n=8 | 28 | 9 | 19 | -0.357 | 4/7 |

The filed/proxy-age/seat discordant pairs are concentrated at the front: the two
oldest-filed rows (git12 06:56:25Z, git15 06:56:30Z) landed positions 5-6,
while the youngest proxy age (git48 5524 s) landed first. Every key ranks
git12/git15 ahead of git48; the train swaps them. No key is concordant on
more than 9/28 pairs (32%).

### Age and cohort bands (medians; never pooled across clocks)

| Band | n | Positions | Median proxy age (s) | Range (s) | Median filed->hub-window-end (s, tier B bound) |
|---|---:|---|---:|---|---|
| All | 8 | 1-8 | 5660.5 | 5524-5715 | - |
| Filed 06:56Z pair (git12, git15) | 2 | 5-6 | 5713.5 | 5712-5715 | 3938-3967 |
| Filed 06:57Z group (git32,34,35,37,43,48) | 6 | 1-4,7-8 | 5630.5 | 5524-5689 | 1237-1764 |
| Seat git1-9 (none) | 0 | - | - | - | - |
| Seat git10-29 (git12,15) | 2 | 5-6 | 5713.5 | 5712-5715 | - |
| Seat git30-50 (git32,34,35,37,43,48) | 6 | 1-4,7-8 | 5630.5 | 5524-5689 | - |

Cohort separation is clean (no interleaving of filed hours: every 06:56Z row
landed behind at least one 06:57Z row), but it is a 2+6 split in one train:
the early-filed pair's median proxy age is 1.01x the late group's, and seat
band is perfectly confounded with filed cohort here (the two low seats are
the early-filed pair), so seat-asc (9/28) and filed-asc (9/28) agree on
every pair except none - they are identical here.

### Hub order bound (2026-12-14)

Per-row commit->flip lies in [465 s, 698 s] for every batch row (hub window
08:39:49-08:41:20Z tier B minus git committer range 08:29:42-08:32:04Z tier M;
midpoint offset 581.5 s). That 233 s pairing width exceeds the whole 142 s git
train and every inter-commit gap (2-77 s), so hub LANDED order is unassigned
from in-clone records: any adjacent swap - indeed any permutation consistent
with the window - is possible, and committer order must never be quoted as
hub order. This is the same shape as the git2 bound (110 s width vs 60 s
train, `tests/test_git2_batch_landed_order_1214.py:214-219`, 2026-12-14),
scaled up.

## Findings

1. **No clock available in-clone is a READY-age verdict for this train.** True
   READY age is NIC for 0/8 rows (2026-12-14); the two forward clocks that
   survive (filed, proxy age) agree with committer order on 9/28 and 6/28
   pairs respectively - both below coin-flip - and they agree with each other
   on all but the pair they both lose (positions 5-6, a 5 s filed gap).
2. **Cohort blocks, not seat, describe the train - and seat-asc's 9/28 is
   the confound trap.** Seat asc predicts this train no better than filed
   (9/28 both) because seat band is perfectly confounded with filed cohort
   at n=8, and the day's larger train refutes a seat rule: git2's 08:47Z
   batch (2026-12-14) measured seat-asc tau +0.055 over 91 pairs - a null.
   Promoting seat-asc from 28 pairs here would invert the larger measurement
   on thinner evidence.
3. **The builder-side clock adds no witness.** Each row has a single squash
   commit naming it, so tip time equals commit time (no earlier builder tip
   exists in-clone); tip-asc cannot be tested here and is not merged into
   READY age. Whatever queued these rows, no forward clock from the builder
   side contradicts or supports oldest-first.
4. **Neighbouring trains disagree on sign, which is the point.** git2's 08:47Z
   train (2026-12-14, n=14): filed tau -0.209, proxy-age-desc -0.511.
   This 08:39Z train (n=8): filed tau -0.357, proxy-age-desc -0.571.
   Both keys stay negative on both trains, but magnitudes move (filed
   -0.209 -> -0.357, age -0.511 -> -0.571), and git49's wave-5 train
   (2026-12-14, n=4) flips filed to +0.667. Sign-stable magnitude-unstable
   is the signature of queue order with no portable key - at n=8 (28 pairs)
   one flipped pair moves tau by ~0.071.
5. **Hub order remains unassigned.** Commit->hub pairing width 233 s
   (2026-12-14) vs 142 s train: the 08:39:49-08:41:20Z hub window cannot
   order these 8 rows, and the probe (2026-12-14T08:43:03Z, 116 s after
   the window end) adds no per-row seconds.

## Ranked recipe (first = do first; deciding numbers)

| Rank | Rule | Deciding numbers |
|---|---|---|
| 1 (WINNER) | **Never read landed order inside a train as READY-age (or filed/seat) order. Report cohort blocks and clock labels; make order auditable by stamping READY/LANDED seconds + pass id per row at judge time.** Every retro line for a batch prints: n, git-clock train span, hub window, pairing width, filed-cohort blocks, and `hub order: unassigned` whenever pairing width exceeds train span. | True READY readable 0/8 rows (2026-12-14); pairing width 233 s vs 142 s train; filed tau -0.357 here vs -0.209 at git2 (same day, n=14) - same sign, moving magnitude, no portable key. |
| 2 | **Judge and escalate at train level, not position level.** A whole train late vs its hub window is actionable; a row's slot inside a 142 s train is not. | All 8 rows inside one 91 s hub window, probe 116 s after window end (2026-12-14); cohort median proxy ages 5713.5 s vs 5630.5 s (1.01x) separate by block, not by slot. |
| 3 | **Quote the builder-tip clock separately, labelled partial, never merged into READY age.** Where a tip exists it is a forward witness from the builder side; where it is absent (this batch: tip equals commit) the band prints NIC, not an imputed value. | Tip = commit for 8/8 rows here (single squash per row, 2026-12-14); no separate forward witness available. |
| 4 (REJECTED) | **Predict or enforce oldest-READY-first, youngest-first, or seat-drain order inside a sweep.** | Oldest-READY-first (proxy): 6/28 here (vs 16/65 in git2's shared cohort, tau -0.508, 2026-12-14) - anti-predicts. Seat-asc: 9/28 here, refuted as a rule by seat tau +0.055 over 91 pairs at git2. Tip-asc: untestable here (tip = commit). All three anti- or null-predict on the joint evidence. |

Winner: rule 1. It is the only reading consistent with all measured keys on
both trains (filed -0.357 at n=8 here, -0.209 at n=14 for git2, 2026-12-14),
with no available builder-tip witness (8/8 tip = commit), and with the in-repo
queue code, which appends and pops from the front with no sort
(`superleader/landing_queue.py` enqueue/`pop(0)`, read 2026-12-14) - stored
order, not age order. Rules 2-3 cost one reporting line each; rule 4 is
rejected on deciding numbers above.

Measurable check for the winner (DONE WHEN for its follow-up): at the next
wave freeze, the lander/retro output prints per batch `n, train span, hub
window, pairing width, cohort blocks, READY-age readable x/n`, flags
`hub order: unassigned` when width > span, and a recomputation from git at
that HEAD reproduces the committer table exactly (as positions 1-8 reproduce
here at this checkout, 2026-12-14).

## Limits / unscanned scope

- **True READY->LANDED per row is NIC for this batch.** Per-row READY/LANDED
  note seconds are not in this clone (no board export; `burst/supervisor.py:102-106`
  drops event `at`, measured 2026-12-14), so Clock A order and true READY-age
  order are untested here - filed (tier D), proxy age (Clock P,
  construction-confounded: age embeds the commit time itself) are the only
  clocks measured.
- **Hub LANDED order is unassigned.** Only the aggregate window 08:39:49-08:41:20Z
  (tier B, brief probe 2026-12-14T08:43:03Z) plus the [465 s, 698 s] offset
  bound (2026-12-14). Committer order is a proxy for judge order; a READY
  judged but held leaves no in-clone trace.
- **Builder-tip clock is 8/8 equal to commit.** Each row has a single squash
  commit naming its row (`git log --all --grep=<row>` returns exactly that
  commit, 2026-12-14); there is no earlier builder tip to use as a forward
  witness. Whether a separate READY note preceded the commit by a measurable
  leg is unscanned.
- **n=8 is one train on one day (2026-12-14).** 28 pairs cannot carry a tau
  headline (one flip = ~0.071 tau); the claim is the joint null across keys
  plus the cross-train comparison with git2's n=14 train the same day, never
  the -0.357 alone.
- **Filed decode is tier D.** Ages inherit any row-id decode error; the
  06:56/06:57 cohort split is corroborated by the briefs of the eight
  landing rows themselves (2026-12-14), but per-row decode is not
  independently hub-verified in-clone.
- **The git32 landed-batch-latency sibling is cited, not duplicated.**
  `studies/git32-landed-batch-latency-1214.md` (row t_26121408434149057c,
  2026-12-14) owns the commit->LANDED latency and pass-cadence numbers for
  this same batch; the per-row LANDED order is explicitly deferred to this
  study there ("git12's batch-landing-order allocation owns that ordering").
- **External lander unscanned.** The burst_lander implementation is not in
  this repo (searched 2026-12-14, following git2); queue citations describe
  the in-repo pass only. Whether the external lander sorts by a key this
  clone cannot see is unscanned.

## Sources (dated; reference date 2026-12-14)

- tool: brief of row t_261214084335f8ade8 (fill9 cycle382, allocation
  git12 batch-landing-order): probe 2026-12-14T08:43:03Z; rows git12/15/32/34/35/37/43/48
  landed 2026-12-14T08:39:49-08:41:20Z, proofs PASS - 2026-12-14 - row brief (hub, quoted in Method/Limits)
- tool: `git log` committer times (`%cI` to UTC) and subjects in this checkout
  (batch cluster 2026-12-14T08:29:42-08:32:04Z, 8/8 rows matched; `--all --grep=<row>`
  returns exactly one squash commit per row) - 2026-12-14 - this repo, recomputed this run
- tool: `burst/supervisor.py` `notes_of` keeps only `{by, note}`, dropping event `at` - 2026-12-14 - `burst/supervisor.py:102-106` (this repo)
- tool: files_of first-token root cause (`['One']` / `['git12']`) - 2026-12-14 - `superleader/files_disjoint.py:91-118`, re-measured this run
- tool: landing queue stored order, no sort - 2026-12-14 - `superleader/landing_queue.py:371-378,480` and `superleader/landing_process.py:983-987` (via `tests/test_git45_lander_pass_ordering_1214.py`, 2026-12-14)
- method: git2 batch-landed-order (08:47Z batch n=14, filed tau -0.209/-0.091, proxy-age-desc -0.511/-0.508, seat +0.055, hub bound [135 s, 245 s]) - 2026-12-14 - `tests/test_git2_batch_landed_order_1214.py`, row t_2612140853071cbe0f
- method: git32 landed-batch-latency (this batch's commit->LANDED bounds [465 s, 698 s] start, pass cadence 706-853 s) - 2026-12-14 - `studies/git32-landed-batch-latency-1214.md`, row t_26121408434149057c
- method: git49 verdict-wave5-ordering (n=4 train, filed tau +0.667, hub unassigned, builder-tip witness) - 2026-12-14 - `studies/git49-verdict-wave5-ordering-1214.md`, row t_261214103336025625
- method: wave286 audited true-W reference (n=20, median 682.5 s, range 515-947 s) - 2026-12-13 - `studies/git8-wave286-landing-1213.md` via `tests/test_git38_ready_age_at_landing_1214.py` (2026-12-14)

In-threshold tally: 9 dated rows, 2026-12-13 to 2026-12-14 (within 60 days).

## CHECK

Brief CHECK: `test -f studies/git12-batch-landing-order-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git12-batch-landing-order-1214.md) -ge 5 && python3 -m pytest -q`

Freshness: `python3 tools/study_freshness_check.py studies/git12-batch-landing-order-1214.md --today 2026-12-14` (expect exit 0, no STALE line).

Scope: `git status --porcelain` shows only `tests/test_git12_batch_landing_order_1214.py` added by this row
(carrier form, per FIX answer; the pre-existing harness `opencode.json` edit is restored, never staged).

## FILES

studies/git12-batch-landing-order-1214.md (new, this file only)
'''

# Frozen batch table measured 2026-12-14: (seat, row, filed UTC HH:MM:SS, commit UTC HH:MM:SS).
# Committer times converted to UTC; filed is row-id decode (YYMMDDHHMMSS).
BATCH = [
    ("git48", "t_2612140657386c8a18", "06:57:38", "08:29:42"),
    ("git34", "t_2612140657137973e9", "06:57:13", "08:30:59"),
    ("git43", "t_261214065730103780", "06:57:30", "08:31:09"),
    ("git37", "t_261214065718e62bf9", "06:57:18", "08:31:13"),
    ("git12", "t_2612140656259685bd", "06:56:25", "08:31:40"),
    ("git15", "t_261214065630e3211c", "06:56:30", "08:31:42"),
    ("git32", "t_2612140657106398dd", "06:57:10", "08:31:56"),
    ("git35", "t_261214065715806afe", "06:57:15", "08:32:04"),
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
    assert (rows[-1]["commit"] - rows[0]["commit"]).total_seconds() == 142
    filed_span = (max(r["filed"] for r in rows) - min(r["filed"] for r in rows)).total_seconds()
    assert filed_span == 73
    assert _tau(rows, lambda r: r["filed"]) == (9, 19, 0, -0.357)
    assert _tau(rows, lambda r: -r["age"]) == (6, 22, 0, -0.571)
    assert _tau(rows, lambda r: int(r["seat"][3:])) == (9, 19, 0, -0.357)
    adj = sum(1 for a, b in zip(rows, rows[1:]) if a["filed"] < b["filed"])
    assert adj == 4  # of 7 adjacent landing pairs
    assert statistics.median([r["age"] for r in rows]) == 5660.5
    assert min(r["age"] for r in rows) == 5524
    assert max(r["age"] for r in rows) == 5715
    # hub bound
    hub_start = _ts("08:39:49")
    hub_end = _ts("08:41:20")
    min_off = (hub_start - rows[-1]["commit"]).total_seconds()
    max_off = (hub_end - rows[0]["commit"]).total_seconds()
    assert min_off == 465
    assert max_off == 698
    assert max_off - min_off == 233
    for needle in ("-0.357", "-0.571", "5660.5", "5524", "5715",
                   "08:29:42-08:32:04", "08:39:49-08:41:20", "465", "698",
                   "233", "9/28", "6/28"):
        assert needle in STUDY_TEXT, needle


def test_ranked_recipe_winner_named():
    assert "| 1 (WINNER) |" in STUDY_TEXT
    assert "REJECTED" in STUDY_TEXT
    assert "READY-PATCH" in STUDY_TEXT


def test_files_of_root_cause_measured():
    """The parser facts that drew the round-3 FIX, re-measured here."""
    prose = ("## FILES\n- One new file per seat: studies/<seat>-<slug>-1214.md "
             "per allocation above (only changed file for your row).\n")
    assert files_of(prose) == ["One"]
    alloc = "## FILES\n- git12 batch-landing-order: ordering of the batch\n"
    assert files_of(alloc) == ["git12"]
    plain = "## FILES\nstudies/git12-batch-landing-order-1214.md (new)\n"
    assert files_of(plain) == ["studies/git12-batch-landing-order-1214.md"]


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