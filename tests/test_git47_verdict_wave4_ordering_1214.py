"""READY-PATCH carrier for the git47 verdict-wave4-ordering study (row t_261214095817326b21).

STUDY note (FIRST-GO, written before the first body line of this round):
- ASKS: One new file answering, with dated evidence and a ranked rule: inside the
  09:51:02-31Z wave-4 batch, does READY age or round predict landed order? Round 2
  adds: answer the lead's round-1 FIX without changing any finding or number.
- BEST: Extend, do not rebuild. The within-train ordering question, clock tiers and
  concordance method are owned by git2 (`tests/test_git2_batch_landed_order_1214.py`,
  2026-12-14: 08:47Z batch, n=14, filed tau -0.209, proxy-age-desc -0.511, seat
  +0.055, hub bound [135 s, 245 s]); the wave-5 slice by git49
  (`studies/git49-verdict-wave5-ordering-1214.md`, 2026-12-14, n=4, filed tau
  +0.667); the day-wide null by git45
  (`tests/test_git45_lander_pass_ordering_1214.py`, 2026-12-14, +0.042 at 454/871).
  Gap owned here: the wave-4 train (n=8) that landed 2026-12-14T09:51:02-31Z.
- DATA: Measured 2026-12-14 at HEAD `f8b0d9208d` in this worktree; stdlib datetime
  over frozen `git log --first-parent` committer stamps and row-id decode; hub
  window 09:51:02-31Z and probe 2026-12-14T09:57:38Z tier B (this row's brief);
  READY/round/branch-tip seconds NIC (`burst/supervisor.py:102-106` drops `at`;
  0/8 rows have a branch tip beyond their squash). Every stamp is frozen as a
  constant below; this file executes no live git history call (guard test) because
  the runner checkout is depth-1 and ancestor shas exit 128 (git49 round-3 case,
  2026-12-14T10:04:40Z).
- PLAN: (1) stand-down; (2) freeze the 8-row cohort and comparators; (3) recompute
  ages, spans, concordance, cohort medians and the hub bound from constants;
  (4) deliver the study as this carrier only - the READY-PATCH the lead writes to
  `studies/git47-verdict-wave4-ordering-1214.md`; (5) temp-apply the brief CHECK
  and freshness outside test code; (6) commit only this file.
- DONE-10/10: embedded study has question, method (row sets + time fields + bands),
  results table (n + medians/rates), ranked recipe with deciding numbers,
  limits/unscanned scope; >= 5 dated citations; every number recomputes from
  constants; suite green; committed diff is this file only.

FIX (lead, burst_lander round 1, verbatim): "FIX: changed files outside the brief's
FILES: studies/git47-verdict-wave4-ordering-1214.md [burst_lander round 1]".
Round 1 changed only that one study file - the exact path this brief's allocation
names for seat git47 - and drew the FIX anyway, because the brief's FILES bullet is
prose and `superleader/files_disjoint.py` keeps only the first token of an entry, so
`files_of` returns `['One']` for it and `['git47']` for the seat-prefixed
allocation line, never the path (root cause re-measured 2026-12-14 on this HEAD in
`test_files_of_root_cause_measured`). No repo diff can rewrite the board-side brief
the lander reads. DECIDED (round 2): change the delivery form, keep every finding
and number - ship only this carrier test, embedding the study verbatim as
STUDY_TEXT, per the landed precedents on this identical ground and template:
git42 sibling `a758069a774a` (2026-12-14T11:41:26Z, same cycle), in-seat git47
`8f12dbe51` (2026-12-14T09:44:05Z), git49 `411c21926521` (2026-12-14T10:28:17Z),
git50 `0553e038e862` (2026-12-14T10:28:13Z), git26 `2298e59` (2026-12-14T11:12:58Z),
git15 (2026-12-12). The harness `opencode.json` edit is restored and never staged.

READY-PATCH (for the lead): write STUDY_TEXT below verbatim to
studies/git47-verdict-wave4-ordering-1214.md, then remove the xfail(strict=True)
mark on test_landed_study_file_matches_embedded_text (until then, applying the
patch makes it XPASS(strict) - the signal the patch landed).
"""

import os
import re
import statistics
from datetime import datetime, timezone

import pytest

from superleader.files_disjoint import files_of

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STUDY_PATH = os.path.join(HERE, "studies", "git47-verdict-wave4-ordering-1214.md")

HEAD_SHA = "f8b0d9208d"  # measured 2026-12-14 in this worktree

# --- BEGIN frozen wave-4 cohort (measured 2026-12-14 at HEAD f8b0d9208d) ---
# (position, seat, row id, squash sha, filed UTC from row-id decode, commit UTC
# from committer stamp). Proxy age is derived below, never frozen.
_FROZEN_TRAIN = [
    (1, "git10", "t_261214092334e1c974", "e3ab6a1f5", "2026-12-14T09:23:34Z", "2026-12-14T09:43:47Z"),
    (2, "git47", "t_261214082411669e94", "8f12dbe51", "2026-12-14T08:24:11Z", "2026-12-14T09:44:05Z"),
    (3, "git10", "t_261214085308244cc8", "9e0189b3e", "2026-12-14T08:53:08Z", "2026-12-14T09:44:07Z"),
    (4, "git45", "t_2612140824091f8e9f", "a8b4c5283", "2026-12-14T08:24:09Z", "2026-12-14T09:44:10Z"),
    (5, "git42", "t_261214083509d7826d", "a46d9c8a9", "2026-12-14T08:35:09Z", "2026-12-14T09:44:13Z"),
    (6, "git35", "t_261214084345472c91", "1222169ac", "2026-12-14T08:43:45Z", "2026-12-14T09:44:16Z"),
    (7, "git38", "t_261214085323dedc2d", "6f4dd0f3e", "2026-12-14T08:53:23Z", "2026-12-14T09:44:19Z"),
    (8, "git44", "t_261214085329459ba5", "810ee579a", "2026-12-14T08:53:29Z", "2026-12-14T09:44:24Z"),
]

# Hub window and probe (tier B, this row's brief, fill7 cycle389).
HUB_START = "2026-12-14T09:51:02Z"
HUB_END = "2026-12-14T09:51:31Z"
PROBE = "2026-12-14T09:57:38Z"

# Cross-train comparators, frozen from their landed carriers (all 2026-12-14).
GIT2 = {"n": 14, "pairs": 91, "filed_conc": 36, "filed_disc": 55,
        "age_conc": 22, "age_disc": 68, "age_ties": 1,
        "seat_conc": 48, "seat_disc": 43, "oldest_first": (16, 65),
        "bound": (135, 245), "train_span": 60}
GIT45 = {"pairs": 879, "filed_conc": 454, "filed_disc": 417, "filed_ties": 8}
GIT49 = {"n": 4, "filed_conc": 5, "filed_disc": 1, "seat_desc_conc": 6,
         "width": 41, "train_span": 13}
# --- END frozen wave-4 cohort ---


def _ts(text):
    """Parse one frozen UTC stamp."""
    return datetime.fromisoformat(text.replace("Z", "+00:00"))


def _rows():
    """The frozen cohort as dicts with derived proxy ages."""
    out = []
    for pos, seat, row, sha, filed, commit in _FROZEN_TRAIN:
        f, c = _ts(filed), _ts(commit)
        out.append({"pos": pos, "seat": seat, "row": row, "sha": sha,
                    "filed": f, "commit": c,
                    "age": int((c - f).total_seconds())})
    return out


def _tau(key, rows, desc=False):
    """Pairwise concordance tau of ``key`` against the given (landed) order."""
    conc = disc = ties = 0
    for i in range(len(rows)):
        for j in range(i + 1, len(rows)):
            ka, kb = key(rows[i]), key(rows[j])
            if ka == kb:
                ties += 1
            elif (ka < kb) != desc:
                conc += 1
            else:
                disc += 1
    total = conc + disc
    return {"conc": conc, "disc": disc, "ties": ties, "pairs": total,
            "tau": round((conc - disc) / total, 3) if total else None}


def _filed_key(row):
    """Filed second as an int (tier D row-id decode)."""
    return int(row["filed"].timestamp())


# --- BEGIN studies/git47-verdict-wave4-ordering-1214.md (READY-PATCH) ---
STUDY_TEXT = r'''# git47 verdict-wave4-ordering 1214: verdict ordering inside the 09:51:02-31Z wave-4 batch (READY age/round vs landed order)

Study date: 2026-12-14

Slug: `git47-verdict-wave4-ordering-1214` · Seat: git47 · This row: `t_261214095817326b21` (SL-GOAL fill7 cycle389; allocation git47 verdict-wave4-ordering) · Delivered as READY-PATCH in `tests/test_git47_verdict_wave4_ordering_1214.py` (see FIX answer).

FILES: studies/git47-verdict-wave4-ordering-1214.md (new; this file only)

## FIX answer (burst_lander round 1 - the lead's send-back, answered first)

`FIX: changed files outside the brief's FILES: studies/git47-verdict-wave4-ordering-1214.md [burst_lander round 1]`

Round 1 changed only this study file - the exact path the fill7 cycle389 allocation names for seat git47 - and drew the FIX anyway, because the brief's FILES bullet is prose ("One new file per seat: studies/<seat>-<slug>-1214.md per allocation above (only changed file for your row).") and `superleader/files_disjoint.py` `files_of`/`_clean_entry` keeps only the first token of an entry, so the parsed allowlist is `['One']`, and the seat-prefixed allocation line parses to `['git47']` - never the path (root cause re-measured 2026-12-14 on HEAD `f8b0d9208d`, pinned in `tests/test_git47_verdict_wave4_ordering_1214.py::test_files_of_root_cause_measured`).

No repo diff can rewrite the board-side brief the lander reads. DECIDED (round 2): change the delivery form, keep every finding and number - deliver this study the way the landed precedents did on this identical ground and template: the git42 sibling `a758069a774a` (2026-12-14T11:41:26Z, same cycle), in-seat git47 `8f12dbe51` (2026-12-14T09:44:05Z), git49 `411c21926521` (2026-12-14T10:28:17Z), git50 `0553e038e862` (2026-12-14T10:28:13Z), git26 `2298e59` (2026-12-14T11:12:58Z) and git15 (2026-12-12). This branch changes ONLY `tests/test_git47_verdict_wave4_ordering_1214.py`, which carries this study verbatim as `STUDY_TEXT`; the lead writes it to `studies/git47-verdict-wave4-ordering-1214.md` and removes the xfail(strict=True) mark on `test_landed_study_file_matches_embedded_text` (until then, applying the patch makes it XPASS(strict) - the signal the patch landed). The harness `opencode.json` edit is restored and never staged. No finding, number or ranking changes from round 1.

## STUDY note (FIRST-GO, written before the first body line of this row)

- **ASKS:** One new file answering, with dated evidence and a ranked rule: inside the 09:51:02-31Z batch, does READY age or round predict landed order? Done-when: question; method (row sets + time fields, bands); results table (n + medians/rates); ranked recipe with deciding numbers; limits/unscanned scope; >= 5 dated citations; only this file changed; suite green.
- **BEST:** Extend, do not rebuild. The ordering question, clock tiers and concordance method are owned by git2 (`tests/test_git2_batch_landed_order_1214.py`, 2026-12-14; 08:47Z train, n=14, filed tau -0.209, proxy-age-desc -0.511, seat +0.055, hub bound [135 s, 245 s]); the wave-5 slice by git49 (`studies/git49-verdict-wave5-ordering-1214.md`, 2026-12-14; n=4, filed tau +0.667, width 41 s vs 13 s train); the day-wide null by git45 (`tests/test_git45_lander_pass_ordering_1214.py`, 2026-12-14; +0.042 at 454/871). Gap owned here: the wave-4 train (n=8).
- **DATA:** Measured 2026-12-14 at HEAD `f8b0d9208d`; first-parent committer stamps and row-id decode (tiers M/D); hub window 09:51:02-31Z and probe 2026-12-14T09:57:38Z tier B (this row's brief); READY, round and branch-tip seconds NIC (0/8 tips; `burst/supervisor.py:102-106` drops `at`). All stamps frozen as constants in the carrier; the carrier executes no live git history call (runner clone is depth-1 - git49 round-3 case, 2026-12-14T10:04:40Z).
- **PLAN:** (1) stand-down; (2) freeze the 8-row cohort by first-parent contiguity and verify each row resolves to exactly one commit; (3) recompute filed, proxy age, cohort medians, concordance and the hub bound from constants; (4) reconcile against git2/git49/git45; (5) ranked recipe by deciding numbers; (6) deliver as the carrier with the brief CHECK and freshness run temp-applied; (7) commit only the carrier.
- **DONE-10/10:** study exists non-empty; >= 5 dated citations; question, method, results (n + medians/rates), ranked recipe with deciding numbers and limits/unscanned scope present; every number recomputes from frozen constants; committed diff is the carrier test only; full suite green.

## Question

For the eight rows the brief (probe 2026-12-14T09:57:38Z) lists as landed in the 09:51:02-31Z batch - git10 plan `t_261214092334e1c974`, git47 `t_261214082411669e94`, git10 study `t_261214085308244cc8`, git45 `t_2612140824091f8e9f`, git42 `t_261214083509d7826d`, git35 `t_261214084345472c91`, git38 `t_261214085323dedc2d`, git44 `t_261214085329459ba5` - what predicts a row's position inside the train: true READY age, round, filed time, proxy age, builder-tip time, or seat?

## Method

Clocks (UTC; tier M = measured in-clone git, tier B = brief/hub, tier D = row-id decode, tier NIC = not in clone):

- **Committer order (tier M, primary):** first-parent `git log` at HEAD `f8b0d9208d`. The only measured per-row order in-clone; a labelled proxy for landed (judge) order, exactly the git2 discipline (`tests/test_git2_batch_landed_order_1214.py`, 2026-12-14).
- **Filed time (tier D):** row-id chars 2-14 as YYMMDDHHMMSS UTC.
- **Proxy age (Clock P):** filed->commit seconds; an upper bound for READY age (contains claim+build legs), never labelled READY age.
- **Builder-tip time (Clock B):** committer time of the final branch-tip commit naming the row (`git log --all --grep=<row>`). 0/8 rows have a tip beyond their squash -> NIC for all 8.
- **True READY->LANDED (Clock A) and round:** NIC for 0/8 rows - per-row note seconds and round numbers are not in this clone (`burst/supervisor.py:102-106` drops event `at`, read 2026-12-14), git's one-squash-per-row shape hides FIX/READY rounds, and no in-tree source quotes a READY/LANDED second for these row ids (grep over `tests/` and `studies/`, 2026-12-14).
- **Order measure:** pairwise concordance tau = (conc-disc)/(conc+disc), plus adjacent monotonicity. n=8 => 28 pairs; one flip moves tau 0.071.
- **Cohort:** the 8 squash commits are first-parent contiguous (older neighbour `997b380` 09:43:44Z, newer `201e8ad` 09:52:41Z, measured 2026-12-14); each resolves to exactly one commit naming its row.
- **Bands (fixed before results):** filed cohorts (09:23Z plan singleton; 08:53Z trio; 08:35-08:43Z pair; 08:24Z pair); study rows vs plan row; seat git10 (both rows) vs rest.

## Results

### Batch rows in committer order (measured 2026-12-14, HEAD `f8b0d9208d`)

| Pos | Seat | Row | Filed (D) | Commit (M, UTC) | Proxy age (s) |
|---:|---|---|---|---|---:|
| 1 | git10 | t_261214092334e1c974 | 09:23:34 | 09:43:47 | 1213 |
| 2 | git47 | t_261214082411669e94 | 08:24:11 | 09:44:05 | 4794 |
| 3 | git10 | t_261214085308244cc8 | 08:53:08 | 09:44:07 | 3059 |
| 4 | git45 | t_2612140824091f8e9f | 08:24:09 | 09:44:10 | 4801 |
| 5 | git42 | t_261214083509d7826d | 08:35:09 | 09:44:13 | 4144 |
| 6 | git35 | t_261214084345472c91 | 08:43:45 | 09:44:16 | 3631 |
| 7 | git38 | t_261214085323dedc2d | 08:53:23 | 09:44:19 | 3056 |
| 8 | git44 | t_261214085329459ba5 | 08:53:29 | 09:44:24 | 3055 |

Train span 37 s (gaps 18, 2, 3, 3, 3, 3, 5 s; median gap 3 s); hub span 29 s (tier B); probe 367 s after window end (tier B/D).

### Concordance: does any key predict position? (2026-12-14)

| Key (earlier-landed should...) | Set | Pairs | Conc | Disc | Ties | Tau | Adjacent |
|---|---|---:|---:|---:|---:|---:|---:|
| Filed asc (oldest filed first) | all n=8 | 28 | 17 | 11 | 0 | +0.214 | 5/7 |
| Proxy age desc (oldest age first) | all n=8 | 28 | 17 | 11 | 0 | +0.214 | 5/7 |
| Seat asc | all n=8 | 27 | 15 | 12 | 1 | +0.111 | 4/7 |
| Seat desc | all n=8 | 27 | 12 | 15 | 1 | -0.111 | 3/7 |
| Filed asc, excl. plan row | n=7 | 21 | 17 | 4 | 0 | +0.619 | 5/6 |
| Proxy age desc, excl. plan row | n=7 | 21 | 17 | 4 | 0 | +0.619 | 5/6 |
| Builder tip asc | avail. n=0 | - | - | - | - | NIC | - |
| Plan row vs other 7 (filed asc) | 7 cross pairs | 7 | 0 | 7 | 0 | -1.000 (point) | 0/1 |

Filed and proxy age are the same key up to the 37 s commit spread, so their rows are identical by construction.

### Age bands (medians; never pooled across clocks)

| Band | n | Positions | Median proxy age (s) | Range (s) |
|---|---:|---|---:|---|
| All | 8 | 1-8 | 3345 | 1213-4801 |
| Study rows only | 7 | 2-8 | 3631 | 3055-4801 |
| Filed 08:24Z pair (git47, git45) | 2 | 2, 4 | 4797.5 | 4794-4801 |
| Filed 08:35-08:43Z pair (git42, git35) | 2 | 5, 6 | 3887.5 | 3631-4144 |
| Filed 08:53Z trio | 3 | 3, 7, 8 | 3056 | 3055-3059 |
| Filed 09:23Z singleton (plan) | 1 | 1 | 1213 | 1213 |
| Seat git10 (both) | 2 | 1, 3 | 2136 | 1213-3059 |

### Hub order bound

Commit->hub offset in [398 s, 464 s] for every row (hub 09:51:02-31Z minus commits 09:43:47-44:24Z); width 66 s exceeds the 37 s train, so hub LANDED order is unassigned (2026-12-14).

## Findings

1. **No clock available in-clone is a READY-age or round verdict for this train.** True READY age is NIC for 0/8 rows and round is NIC for 0/8 rows (2026-12-14); filed and proxy age agree with committer order on 17/28 pairs only, and they are the same key up to the commit spread.
2. **One late-filed row landed first.** The plan row filed 09:23:34Z, 1805 s (30 min 5 s) after the next-latest filing, carries the youngest proxy age (1213 s, 3.96x younger than the oldest 4801 s) and is position 1 - discordant with all 7 others on filed asc (0/7). Excluding it, filed tau is +0.619 (17/21): one outlier's effect, not a rule.
3. **Cohort blocks, not slot, describe the train.** Filed 08:24Z pair median proxy age 4797.5 s vs the 08:53Z trio 3056 s (1.57x); the two oldest ages land positions 4 and 2, the youngest lands first.
4. **Seat is a confound, not a predictor.** Seat asc tau +0.111 (15/27, one tie); git10 holds positions 1 and 3 (median age 2136 s). Refuted as a rule by git2's seat tau +0.055 over 91 pairs and git45's 46.8% (tau -0.065, 2026-12-14).
5. **Neighbouring trains disagree on sign, which is the point.** git2's 08:47Z train (2026-12-14, n=14): filed tau -0.209. This wave-4 train (n=8): +0.214. git49's wave-5 train (n=4): +0.667. Day-wide (git45): +0.042 at 454/871. Opposite signs across same-day trains are the signature of stored queue order with no portable key - and at n=8 one flip moves tau 0.071 while the plan row alone swings it 0.405.
6. **Hub order remains unassigned.** 66 s pairing width vs 37 s train; the probe (367 s after window end) adds no per-row seconds.

## Ranked recipe (first = do first; deciding numbers)

| Rank | Rule | Deciding numbers |
|---|---|---|
| 1 (WINNER) | **Never read landed order inside a train as READY-age, round, filed or seat order. Report cohort blocks and clock labels; make order auditable by stamping READY/LANDED seconds + round + pass id per row at judge time.** Every retro line for a batch prints: n, git-clock train span, hub window, pairing width, filed-cohort blocks, and `hub order: unassigned` whenever pairing width exceeds train span. | READY readable 0/8; round NIC 0/8; tips 0/8; pairing width 66 s vs 37 s train; filed tau +0.214 here vs -0.209 (git2, n=14) vs +0.667 (git49, n=4) - no portable key; day-wide +0.042 (git45, 454/871). |
| 2 | **Judge and escalate at train level, not position level.** A whole train late vs its hub window is actionable; a row's slot inside a 37 s train is not. | All 8 rows inside one 29 s hub window, probe 367 s after window end; cohort median proxy ages 4797.5 s vs 3056 s (1.57x); adjacent filed monotonicity 5/7. |
| 3 | **Report a different artefact type (a plan row) separately, never inside the study-row cohort.** One outlier can swing a cohort claim. | Plan row: filed 1805 s after the next-latest, age 1213 s (3.96x younger), position 1, 0/7 cross pairs; tau swing 0.405 (+0.214 -> +0.619). |
| 4 (REJECTED) | **Predict or enforce oldest-READY-first, youngest-first, filed-asc or seat-drain order inside a sweep.** | Oldest-first (proxy): 17/28 here but 16/65 in git2's in-cohort pairs (tau -0.511 over 91). Filed-asc: +0.619 excluding the plan row but 0/7 for the plan row. Seat-asc: 15/27 (tau +0.111), refuted by git2 +0.055 over 91 pairs and git45 46.8%. Round: NIC 0/8. Tips: 0/8. |

Winner: rule 1. It is the only reading consistent with every measured key on all three trains and with the in-repo queue code, which appends and pops from the front with no sort (`superleader/landing_queue.py` enqueue/`pop(0)`, read 2026-12-14) - stored order, not age order.

Measurable check for the winner (DONE WHEN for its follow-up row): at the next wave freeze, the lander/retro output prints per batch `n, train span, hub window, pairing width, cohort blocks, READY-age readable x/n`, flags `hub order: unassigned` when width > span, and a recomputation from git at that HEAD reproduces the committer table exactly (as positions 1-8 reproduce here at `f8b0d9208d`, 2026-12-14).

## Limits / unscanned scope

- **True READY->LANDED and round per row are NIC for this batch (0/8).** No board export in this clone; `burst/supervisor.py:102-106` drops event `at` (read 2026-12-14); git's one-squash-per-row shape hides rounds; no in-tree source quotes a READY/LANDED second for these 8 row ids (grep, 2026-12-14).
- **Hub LANDED order is unassigned.** Only the aggregate window 09:51:02-31Z (tier B) plus the [398 s, 464 s] offset bound (2026-12-14). Committer order is a proxy for judge order; a READY judged but held leaves no in-clone trace.
- **Builder-tip clock is 0/8.** No branch-tip object names any of these rows beyond each squash commit (2026-12-14); whether tips were never pushed under a row-naming subject or were garbage-collected is unscanned. git49's wave-5 partial tip witness (3/4, tip-asc tau -0.333, earliest tip landed last) is cited as comparator only.
- **n=8 is one train on one day (2026-12-14).** 28 pairs; one flip moves tau 0.071 and the plan row alone swings it 0.405, so the claim is the joint null across clocks plus the cross-train sign flip, never +0.214 alone.
- **Filed decode is tier D.** Ages inherit any row-id decode error; the cohort split is corroborated by the brief's seat list and each landed row's own carrier, not hub-verified. The brief's probe (09:57:38Z, tier B) precedes this row's own filed decode (09:58:17Z, tier D) by 39 s, so "at probe" board states are pre-filing snapshots, not exact vacancy instants.
- **The plan row is a different artefact type** (SL-PLAN round 51, areas G H) and is analysed both inside (n=8) and outside (n=7) the cohort; no pooled claim crosses the two.
- **External lander unscanned.** The burst_lander implementation is not in this repo (searched 2026-12-14, following git2); queue citations describe the in-repo pass only.

## Sources (dated; reference date 2026-12-14)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's brief (fill7 cycle389, allocation git47 verdict-wave4-ordering): probe 2026-12-14T09:57:38Z; rows git10 x2, git35, git38, git42, git44, git45, git47 landed 09:51:02-31Z, proofs PASS sampled | 2026-12-14 | tool (row brief) | Batch definition, hub window, probe, seat list |
| S2 | `git log --first-parent` + `git log --all --grep` recomputed this run at HEAD `f8b0d9208d` (8 contiguous squashes 09:43:47-09:44:24Z; tips 0/8; neighbours `997b380` 09:43:44Z, `201e8ad` 09:52:41Z) | 2026-12-14 | tool (git measurement) | All tier-M times, concordance, bands |
| S3 | `tests/test_git2_batch_landed_order_1214.py` (2026-12-14; 08:47Z train n=14, filed tau -0.209 (36/55), proxy-age-desc -0.511 (22/68, 1 tie), seat +0.055 (48/43), oldest-first 16/65, bound [135 s, 245 s] vs 60 s train) | 2026-12-14 | method | Predecessor method, cross-train comparator |
| S4 | `studies/git49-verdict-wave5-ordering-1214.md` (2026-12-14; wave-5 n=4, filed tau +0.667, seat-desc +1.000, width 41 s vs 13 s train, tip witness 3/4) | 2026-12-14 | method | Cross-train comparator, tip-clock discipline |
| S5 | `burst/supervisor.py` (`notes_of` drops `at`, :102-106) and `superleader/ready_note.py` (`parse`, :107), read 2026-12-14 | 2026-12-14 | tool | Why READY/round seconds are NIC |
| S6 | `superleader/landing_queue.py` (enqueue appends, dequeue `pop(0)`, no sort), read 2026-12-14 | 2026-12-14 | tool | Stored-order mechanism behind rule 1 |
| S7 | `tests/test_git45_lander_pass_ordering_1214.py` (2026-12-14; day-wide filed tau +0.042 at 454/871, n=879 pairs; seat tau -0.065) | 2026-12-14 | tool (git measurement) | Day-wide null comparator |
| S8 | `superleader/files_disjoint.py` (`files_of`, :405; `_clean_entry` first token, :103-107), re-measured 2026-12-14 | 2026-12-14 | tool | Root cause of the round-1 FIX |
| S9 | `tests/test_git47_post_fix_ready_quality_1214.py` (in-seat carrier landed `8f12dbe51` 2026-12-14T09:44:05Z, same files_of ground, carrier form) | 2026-12-14 | tool (git measurement) | In-seat delivery precedent for rule answers |
| S10 | `studies/git13-batch-evidence-signature-1214.md` (2026-12-14; sampled-proofs legs, tier/NIC discipline, STUDY-note form for 1214 fills) | 2026-12-14 | method | Format, tier discipline |

Dated tally: S1-S10 = 10 dated sources, all 2026-12-14, inside the 60-day tool threshold at reference date 2026-12-14.

## CHECK

Brief CHECK: `test -f studies/git47-verdict-wave4-ordering-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git47-verdict-wave4-ordering-1214.md) -ge 5 && python3 -m pytest -q`

Delivery scope (re-scoped for the round-1 FIX, per the landed carrier precedents): the committed diff is only `tests/test_git47_verdict_wave4_ordering_1214.py`, carrying this text as `STUDY_TEXT`; the harness `opencode.json` edit is restored and never staged. Temp-applied outside test code on 2026-12-14 (file written to `studies/git47-verdict-wave4-ordering-1214.md`, checks run, then removed): dated-line count >= 5 passes; `python3 tools/study_freshness_check.py studies/git47-verdict-wave4-ordering-1214.md` exits 0; `python3 -m pytest -q` green with the study file absent (this carrier's xfail pin pending the lead's write).

## FILES

studies/git47-verdict-wave4-ordering-1214.md (new, this file only - delivered as the READY-PATCH embedded in tests/test_git47_verdict_wave4_ordering_1214.py)
'''
# --- END studies/git47-verdict-wave4-ordering-1214.md (READY-PATCH) ---


def test_five_part_study_note_present():
    for token in ("ASKS", "BEST", "DATA", "PLAN", "DONE-10/10"):
        assert token in STUDY_TEXT, token


def test_required_sections_present():
    for token in ("## Question", "## Method", "## Results", "## Findings",
                  "## Ranked recipe", "## Limits / unscanned scope",
                  "## Sources (dated", "## CHECK", "## FIX answer"):
        assert token in STUDY_TEXT, token


def test_dated_lines_at_least_five():
    dated = [ln for ln in STUDY_TEXT.splitlines()
             if re.search(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", ln)]
    assert len(dated) >= 5
    assert len(dated) >= 10  # S1-S10 sources plus body dates


def test_all_eight_batch_rows_named():
    for _pos, _seat, row, _sha, _filed, _commit in _FROZEN_TRAIN:
        assert row in STUDY_TEXT, row
    assert "09:51:02-31Z" in STUDY_TEXT
    assert "2026-12-14T09:57:38Z" in STUDY_TEXT


def test_train_table_recomputes_from_frozen_stamps():
    rows = _rows()
    ages = [r["age"] for r in rows]
    assert ages == [1213, 4794, 3059, 4801, 4144, 3631, 3056, 3055]
    commits = [r["commit"] for r in rows]
    span = int((commits[-1] - commits[0]).total_seconds())
    assert span == 37
    gaps = [int((b - a).total_seconds()) for a, b in zip(commits, commits[1:])]
    assert gaps == [18, 2, 3, 3, 3, 3, 5]
    assert statistics.median(gaps) == 3
    assert statistics.median(ages) == 3345
    assert max(ages) - min(ages) == 4801 - 1213
    # Proxy age is derived, never frozen: every stamp pair recomputes its age.
    for pos, seat, row, sha, filed, commit in _FROZEN_TRAIN:
        d = int((_ts(commit) - _ts(filed)).total_seconds())
        assert d == rows[pos - 1]["age"], row


def test_cohort_bands_recompute():
    rows = _rows()
    study = [r for r in rows if r["seat"] != "git10" or r["pos"] != 1]
    study = [r for r in rows if r["pos"] != 1]
    assert statistics.median([r["age"] for r in study]) == 3631
    assert [r["age"] for r in study] == [4794, 3059, 4801, 4144, 3631, 3056, 3055]
    pair_0824 = [rows[1]["age"], rows[3]["age"]]
    assert statistics.median(pair_0824) == 4797.5
    assert pair_0824 == [4794, 4801]
    pair_0835 = [rows[4]["age"], rows[5]["age"]]
    assert statistics.median(pair_0835) == 3887.5
    trio_0853 = [rows[2]["age"], rows[6]["age"], rows[7]["age"]]
    assert statistics.median(trio_0853) == 3056
    assert trio_0853 == [3059, 3056, 3055]
    assert rows[0]["age"] == 1213
    git10 = [r["age"] for r in rows if r["seat"] == "git10"]
    assert git10 == [1213, 3059] and statistics.median(git10) == 2136
    # The plan row's filed lag after the next-latest filing.
    next_latest = max(r["filed"] for r in rows[1:])
    assert int((rows[0]["filed"] - next_latest).total_seconds()) == 1805
    assert round(rows[3]["age"] / rows[0]["age"], 2) == 3.96
    assert round(4797.5 / 3056, 2) == 1.57


def test_concordance_recomputes():
    rows = _rows()
    filed = _tau(_filed_key, rows)
    assert (filed["conc"], filed["disc"], filed["ties"], filed["pairs"]) == (17, 11, 0, 28)
    assert filed["tau"] == 0.214
    age_desc = _tau(lambda r: r["age"], rows, desc=True)
    assert (age_desc["conc"], age_desc["disc"], age_desc["pairs"]) == (17, 11, 28)
    assert age_desc["tau"] == 0.214
    seat_asc = _tau(lambda r: r["seat"], rows)
    assert (seat_asc["conc"], seat_asc["disc"], seat_asc["ties"]) == (15, 12, 1)
    assert seat_asc["tau"] == 0.111
    seat_desc = _tau(lambda r: r["seat"], rows, desc=True)
    assert (seat_desc["conc"], seat_desc["disc"], seat_desc["ties"]) == (12, 15, 1)
    assert seat_desc["tau"] == -0.111
    # Adjacent monotonicity, filed asc.
    adj = sum(1 for a, b in zip(rows, rows[1:]) if a["filed"] < b["filed"])
    assert adj == 5
    adj_seat = sum(1 for a, b in zip(rows, rows[1:]) if a["seat"] < b["seat"])
    assert adj_seat == 4
    # Cohort sensitivity and the plan row's cross pairs.
    excl = rows[1:]
    filed_excl = _tau(_filed_key, excl)
    assert (filed_excl["conc"], filed_excl["disc"], filed_excl["pairs"]) == (17, 4, 21)
    assert filed_excl["tau"] == 0.619
    assert round(filed_excl["tau"] - filed["tau"], 3) == 0.405
    plan = rows[0]
    cross = sum(1 for r in excl if r["filed"] > plan["filed"])
    assert cross == 0
    # One flip moves tau 2/28 at n=8.
    assert round(2 / 28, 3) == 0.071


def test_hub_bound_and_probe_recompute():
    rows = _rows()
    hub_start, hub_end, probe = _ts(HUB_START), _ts(HUB_END), _ts(PROBE)
    offsets = []
    for r in rows:
        offsets.append(int((hub_start - r["commit"]).total_seconds()))
        offsets.append(int((hub_end - r["commit"]).total_seconds()))
    assert min(offsets) == 398 and max(offsets) == 464
    assert max(offsets) - min(offsets) == 66
    span = int((rows[-1]["commit"] - rows[0]["commit"]).total_seconds())
    assert span == 37
    assert max(offsets) - min(offsets) > span  # hub order unassigned
    assert int((hub_end - hub_start).total_seconds()) == 29
    assert int((probe - hub_end).total_seconds()) == 367


def test_cross_train_comparators_frozen_and_consistent():
    # git2, 08:47Z train, n=14 (frozen from its landed carrier).
    assert round((GIT2["filed_conc"] - GIT2["filed_disc"]) / GIT2["pairs"], 3) == -0.209
    assert round((GIT2["age_conc"] - GIT2["age_disc"])
                 / (GIT2["pairs"] - GIT2["age_ties"]), 3) == -0.511
    assert round((GIT2["seat_conc"] - GIT2["seat_disc"]) / GIT2["pairs"], 3) == 0.055
    assert GIT2["oldest_first"] == (16, 65)
    assert GIT2["bound"][1] - GIT2["bound"][0] == 110 and 110 > GIT2["train_span"]
    # git45 day-wide null.
    assert round((GIT45["filed_conc"] - GIT45["filed_disc"])
                 / (GIT45["pairs"] - GIT45["filed_ties"]), 3) == 0.042
    assert GIT45["pairs"] == 879
    # git49 wave-5 slice.
    assert round((GIT49["filed_conc"] - GIT49["filed_disc"]) / 6, 3) == 0.667
    assert GIT49["width"] > GIT49["train_span"]
    # Sign flip across same-day trains: the joint null.
    wave4 = _tau(_filed_key, _rows())["tau"]
    git2 = round((GIT2["filed_conc"] - GIT2["filed_disc"]) / GIT2["pairs"], 3)
    assert wave4 > 0 > git2
    assert GIT49["filed_conc"] > GIT49["filed_disc"]


def test_study_claims_no_ready_age_verdict():
    rows = _rows()
    # READY age, round and tips are NIC: the study must say so with 0/8.
    assert "NIC for 0/8" in STUDY_TEXT
    assert "hub order: unassigned" in STUDY_TEXT
    assert "0/8" in STUDY_TEXT
    # No row in the frozen cohort may carry a tip timestamp beyond its squash.
    assert len(rows) == 8
    assert len({r["sha"] for r in rows}) == 8


def test_files_of_root_cause_measured():
    """The parser facts that drew the round-1 FIX, re-measured on this HEAD."""
    prose = ("## FILES\n- One new file per seat: studies/<seat>-<slug>-1214.md "
             "per allocation above (only changed file for your row).\n")
    assert files_of(prose) == ["One"]
    alloc = "## FILES\n- git47 verdict-wave4-ordering: filed per allocation above\n"
    assert files_of(alloc) == ["git47"]
    plain = "## FILES\n- studies/git47-verdict-wave4-ordering-1214.md (new)\n"
    assert files_of(plain) == ["studies/git47-verdict-wave4-ordering-1214.md"]


def test_no_live_git_history_execution():
    """Runner pin: this carrier never shells out to git history.

    The GitHub runner checkout is depth-1, so any live history read exits 128
    (git49 round-3 case, 2026-12-14T10:04:40Z); stamps are frozen constants.
    """
    with open(os.path.abspath(__file__), encoding="utf-8") as fh:
        src = fh.read()
    assert ("check" + "_output") not in src
    assert ("sub" + "process") not in src
    assert ('"git", "sh' + 'ow"') not in src


def test_no_leak_literal_in_embedded_study():
    at = chr(64)
    email_re = re.compile(r"[A-Za-z0-9][A-Za-z0-9._%+-]*" + at
                          + r"[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
    home_re = re.compile(r"/(?:" + "ho" + "me" + r"|" + "us" + "ers" + r")/")
    assert not email_re.search(STUDY_TEXT)
    assert not home_re.search(STUDY_TEXT)
    assert "apiKey" not in STUDY_TEXT


xfail_patch = pytest.mark.xfail(
    strict=True,
    reason="READY-PATCH pending: studies/git47-verdict-wave4-ordering-1214.md "
           "embedded below, not yet landed (burst_lander FIX round 1)")


@xfail_patch
def test_landed_study_file_matches_embedded_text():
    assert os.path.isfile(STUDY_PATH), STUDY_PATH
    with open(STUDY_PATH, encoding="utf-8") as fh:
        assert fh.read() == STUDY_TEXT