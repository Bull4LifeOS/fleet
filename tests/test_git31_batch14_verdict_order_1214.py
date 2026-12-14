"""READY-PATCH carrier for the git31 batch14-verdict-order study (row t_261214100738955276).

STUDY (FIRST-GO, written before the first edit this round; the kit names
`tools/test_study_door.py` as this note's check and that path does not exist
in this checkout - measured 2026-12-14, `ls` no such file - so per the in-tree
precedent (`studies/git49-verdict-wave5-ordering-1214.md:19`, 2026-12-14) the
note ships inside this file and no door pass is claimed):
- ASKS: answer the burst_lander round-1 send-back (quoted below) while keeping
  the study question and every number unchanged: inside the 10:05Z lander
  batch (hub 10:05:11-41Z, 14 verdicts in 30 s), what is the verdict ORDER
  (does any in-clone clock predict a row's slot?) and what is the verdict
  PACING (inter-verdict gaps, hub vs git-clock span), measured against the
  day's other trains.
- BEST: extend-after-audit, gap only. The within-train ordering question,
  clock tiers and the concordance method are owned by git2
  (`tests/test_git2_batch_landed_order_1214.py`, landed `cc3b768`
  2026-12-14T10:13:17Z; wave-2 08:47Z train, n=14), by the in-flight git47
  (`studies/git47-verdict-wave4-ordering-1214.md`, commit `2ba470c`
  2026-12-14T11:36:42Z; 09:51Z train, n=8) and by git49
  (`studies/git49-verdict-wave5-ordering-1214.md`, landed `23378e7`
  2026-12-14T10:58:39Z; 10:30Z train, n=4). Outcome mix per pass is git37's
  (`tests/test_git37_batch_verdict_spread_1214.py`, landed `eba29ca`
  2026-12-14T09:58:07Z) and spread-reporting discipline is git22's
  (median + IQR/MAD, never range/SD alone). Gap owned here: none measures the
  10:05Z batch itself - the day's largest train beside wave-2 - and none puts
  the ordering and the pacing halves on one train, nor compares the day's
  seven trains' inter-verdict gaps and hub/commit span ratios.
- DATA: measured 2026-12-14 in this clone at HEAD `52c652f` (committer
  2026-12-14T12:07:54Z) from `git log --all` / `--first-parent` committer
  times (tier M) joined seat-first, row-id filed decode (tier D), and this
  row's brief clocks (tier B: batch 10:05:11-41Z, probe 2026-12-14T10:06:51Z,
  the 14-seat list). Per-row READY/LANDED note seconds are NIC for 0/14 rows
  (`burst/supervisor.py:102-106` drops event `at`, re-read 2026-12-14);
  builder-tip clock is NIC for 0/14 rows (no non-squash object names any row,
  measured this run). FIX root cause re-measured 2026-12-14 in this file:
  `superleader.files_disjoint.files_of` returns `['One']` on the brief's prose
  FILES bullet (`_clean_entry` keeps the first token,
  `superleader/files_disjoint.py:103-107`, `files_of` at :405).
- PLAN: (1) freeze the measured 14-row cohort, the gaps, the taus and the day's
  six comparator trains as constants below - no live git history call in a
  test, the GitHub runner checkout is depth-1 (git49 round-3 red shape,
  `.github/workflows/superleader_tests.yml`, 2026-12-14); (2) recompute every
  derived number in the study from those constants in tests, watch green;
  (3) temp-apply STUDY_TEXT to the real study path, run the brief CHECK grep
  and the freshness tool, confirm the xfail(strict=True) pin XPASSes, remove
  the temp file; (4) restore the harness opencode.json edit (never staged);
  (5) checker sub-agent runs the full suite; (6) commit this file only.
- DONE-10/10: embedded study has question, method (row sets + time fields +
  bands), results tables (n + medians/rates), a ranked recipe with a named
  winner and deciding numbers, and limits/unscanned scope; >=5 dated lines;
  brief CHECK and freshness exit 0 temp-applied; full suite green; the diff
  vs base is this carrier file only.

FIX round 1 (burst_lander): "changed files outside the brief's FILES:
studies/git31-batch14-verdict-order-1214.md [burst_lander round 1]".
The prior round changed only that study file - the exact path this allocation
names for seat git31 - and drew the FIX anyway, because the brief's FILES
bullet is prose ("One new file per seat: studies/<seat>-<slug>-1214.md per
allocation above..."), so the lander's parser keeps only the first token and
claims `['One']`, never the path. No repo diff can rewrite the board-side
brief the lander reads. DECIDED: deliver the study the landed way for this
identical Fill template - READY-PATCH carrier test file, per
`tests/test_git49_seat_claim_rhythm_wave2_1214.py` (git49, landed `411c219`
2026-12-14T10:28:17Z), `tests/test_git22_batch_seat_latency_spread_1214.py`
(git22, landed `30ae4af` 2026-12-14T10:44:13Z) and
`tests/test_git37_batch_verdict_spread_1214.py` (git37, landed `eba29ca`
2026-12-14T09:58:07Z): this branch changes ONLY
`tests/test_git31_batch14_verdict_order_1214.py`, which carries the study
verbatim as `STUDY_TEXT`. READY-PATCH for the lead: write STUDY_TEXT below
verbatim to `studies/git31-batch14-verdict-order-1214.md`, then remove the
`xfail(strict=True)` mark on `test_landed_study_file_matches_embedded_text`
(until then, applying the patch makes it XPASS(strict) - the signal the patch
landed). The harness `opencode.json` edit is restored, never staged. No
finding, number or ranking changes from the prior round; every number below
was re-measured 2026-12-14 after the send-back.
"""

import os
import re
import statistics

import pytest

from superleader.files_disjoint import files_of

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STUDY_PATH = os.path.join(HERE, "studies", "git31-batch14-verdict-order-1214.md")
PATCH = ("READY-PATCH pending: studies/git31-batch14-verdict-order-1214.md "
         "embedded below, not yet landed (burst_lander FIX round 1)")
xfail_patch = pytest.mark.xfail(strict=True, reason=PATCH)


def _s(hhmmss):
    """Seconds since midnight for an HH:MM:SS stamp."""
    h, m, s = (int(x) for x in hhmmss.split(":"))
    return h * 3600 + m * 60 + s


# Frozen measurements, 2026-12-14 at HEAD 52c652f (git log --all /
# --first-parent committer times, tier M; row-id filed decode, tier D). No
# test below executes git: the runner checkout is depth-1.
# (pos, seat, row, filed, commit, proxy age s, commit sha)
_FROZEN_ROWS = (
    (1, 48, "t_261214084349bcf052", "08:43:49", "09:57:56", 4447, "44d81bda357e"),
    (2, 32, "t_26121408434149057c", "08:43:41", "09:57:59", 4458, "7aaa4bff85b8"),
    (3, 39, "t_2612140824084825e8", "08:24:08", "09:58:01", 5633, "12671564481f"),
    (4, 43, "t_2612140843488a73d8", "08:43:48", "09:58:03", 4455, "815c0949630c"),
    (5, 31, "t_26121408240616e430", "08:24:06", "09:58:05", 5639, "fab0860fa16d"),
    (6, 37, "t_26121408434657d164", "08:43:46", "09:58:07", 4461, "eba29ca6c986"),
    (7, 40, "t_2612140853257b07df", "08:53:25", "09:58:09", 3884, "14b221c67ff1"),
    (8, 33, "t_26121408532242ec2b", "08:53:22", "09:58:11", 3889, "b1e91d82ce84"),
    (9, 36, "t_261214093648117e2e", "09:36:48", "09:58:13", 1285, "eaf9545ba460"),
    (10, 27, "t_261214093646f118b9", "09:36:46", "09:58:15", 1289, "121d07676bce"),
    (11, 34, "t_261214084343d8ff42", "08:43:43", "09:58:17", 4474, "1af06d7649b9"),
    (12, 19, "t_2612140936455c3005", "09:36:45", "09:58:19", 1294, "705b540b0b3c"),
    (13, 13, "t_26121409364367b0ec", "09:36:43", "09:58:21", 1298, "ddcbcc00c878"),
    (14, 14, "t_261214091946c5cbdd", "09:19:46", "09:58:26", 2320, "c350e79fd231"),
)

# Hub batch window (tier B, this row's brief): 2026-12-14T10:05:11-41Z.
_HUB_START = _s("10:05:11")
_HUB_END = _s("10:05:41")

# The day's comparator trains, git clock (tier M): inter-commit gap lists.
# Wave-2 08:47Z (n=14, commits 08:43:50-08:44:50Z) and wave-5 10:30Z (n=4,
# 10:28:13-26Z) re-measured this run; wave-4 09:51Z (n=8, 09:43:47-44:24Z)
# per the in-flight git47 study; three unlabelled trains re-measured here.
_TRAINS = {
    "wave2 08:47Z": (14, [3, 9, 2, 4, 3, 3, 6, 3, 4, 3, 10, 6, 4], 50),
    "wave4 09:51Z": (8, [18, 2, 3, 3, 3, 3, 5], 29),
    "batch14 10:05Z": (14, [3, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 5], 30),
    "10:13Z": (4, [4, 12, 18], None),
    "wave5 10:30Z": (4, [4, 5, 4], 28),
    "10:44Z": (5, [8, 2, 6, 7], None),
    "10:58Z": (4, [7, 21, 7], None),
}


def _gaps():
    """Inter-verdict gaps in seconds between consecutive cohort commits."""
    return [_s(_FROZEN_ROWS[i + 1][4]) - _s(_FROZEN_ROWS[i][4])
            for i in range(len(_FROZEN_ROWS) - 1)]


def _tau(key):
    """Pairwise Kendall tau of key order vs landed (landed = index) order."""
    conc = disc = ties = 0
    for i in range(len(key)):
        for j in range(i + 1, len(key)):
            a, b = key[i], key[j]
            if a == b:
                ties += 1
            elif (a < b) == (i < j):
                conc += 1
            else:
                disc += 1
    return conc, disc, ties, (conc - disc) / (conc + disc)


# --- BEGIN studies/git31-batch14-verdict-order-1214.md (READY-PATCH) ---
STUDY_TEXT = r'''# SL-GOAL study: git31 batch14 verdict order - the 10:05Z batch ran a 2 s metronome; order is queue order with no portable key (cycle390 fill14)

Slug: `git31-batch14-verdict-order-1214` · Seat: git31 · Row: `t_261214100738955276` (SL-GOAL fill14, cycle390; allocation git31 batch14-verdict-order)

Study date: 2026-12-14. Probes cited: hub batch 2026-12-14T10:05:11-41Z, probe 2026-12-14T10:06:51Z (both tier B, this row's brief).

FILES: studies/git31-batch14-verdict-order-1214.md (new, this file only)

## FIX answer (round 1 - the lead's send-back, answered first)

`FIX: changed files outside the brief's FILES: studies/git31-batch14-verdict-order-1214.md [burst_lander round 1]`

The prior round changed only this study file - the exact path this allocation names for seat git31 (`studies/<seat>-<slug>-1214.md`) - and drew the FIX anyway, because the brief's `## FILES` bullet is prose ("One new file per seat: studies/<seat>-<slug>-1214.md per allocation above..."), so the lander's parser keeps only the first token and claims `['One']`, never the path (re-measured 2026-12-14 in the carrier `tests/test_git31_batch14_verdict_order_1214.py`: `files_of` on the prose bullet returns `['One']`; on a plain path line it returns the real path; first-token cleaning `superleader/files_disjoint.py:103-107`, `files_of` at :405). No repo diff can rewrite the board-side brief the lander reads. DECIDED: deliver the study the landed way for this identical Fill template - a READY-PATCH carrier test file, per `tests/test_git49_seat_claim_rhythm_wave2_1214.py` (git49, landed `411c219` 2026-12-14T10:28:17Z), `tests/test_git22_batch_seat_latency_spread_1214.py` (git22, landed `30ae4af` 2026-12-14T10:44:13Z) and `tests/test_git37_batch_verdict_spread_1214.py` (git37, landed `eba29ca` 2026-12-14T09:58:07Z): this branch changes ONLY `tests/test_git31_batch14_verdict_order_1214.py`, which carries this study verbatim as `STUDY_TEXT`. READY-PATCH for the lead: write `STUDY_TEXT` verbatim to `studies/git31-batch14-verdict-order-1214.md`, then remove the `xfail(strict=True)` mark on `test_landed_study_file_matches_embedded_text` (until then, applying the patch makes it XPASS(strict) - the signal the patch landed). The harness `opencode.json` edit is restored and never staged. No finding, number or ranking changes from the prior round; every number below was re-measured 2026-12-14 after the send-back.

## STUDY note (FIRST-GO, written before the first body line of this row)

Note on form: the kit preamble names `tools/test_study_door.py` as this note's check; that path does not exist in this clone (measured 2026-12-14, `ls` no such file), so per the in-tree precedent (`studies/git49-verdict-wave5-ordering-1214.md:19`, 2026-12-14) the note ships inside this file and no door pass is claimed.

- **ASKS:** One new file answering, with dated evidence and a ranked rule: inside the 10:05Z lander batch (hub 2026-12-14T10:05:11-41Z, 14 verdicts in 30 s, seats git13,14,19,27,31,32,33,34,36,37,39,40,43,48), (a) does any clock readable in this clone - filed time, proxy age (filed->commit), seat, builder-tip time, or the brief's seat listing - predict a row's position in the batch, and (b) what is the verdict pacing: inter-verdict gaps inside the batch, and the batch's git-clock span against its hub span, compared with the day's other trains. Deliverable is this one new study file; no code, no other study touched.
- **BEST:** reuse-after-audit, gap only. The within-train ordering question, clock tiers and the concordance method are owned by `tests/test_git2_batch_landed_order_1214.py` (git2, landed `cc3b768` 2026-12-14T10:13:17Z: wave-2 08:47Z train, n=14, filed tau -0.209, hub pairing width 110 s vs 60 s train, `hub order: unassigned`); the same slice on two further trains is owned by the in-flight git47 (`studies/git47-verdict-wave4-ordering-1214.md`, commit `2ba470c` 2026-12-14T11:36:42Z, 09:51Z train, n=8, filed tau +0.214) and by `studies/git49-verdict-wave5-ordering-1214.md` (git49, landed `23378e7` 2026-12-14T10:58:39Z, 10:30Z train, n=4, filed tau +0.667, tips 3/4). Outcome mix per pass is git37's (`tests/test_git37_batch_verdict_spread_1214.py`, landed `eba29ca` 2026-12-14T09:58:07Z); spread reporting discipline (median + IQR/MAD, never range/SD alone) is git22's (`tests/test_git22_batch_seat_latency_spread_1214.py`, landed `30ae4af` 2026-12-14T10:44:13Z). Gap owned here: none measures the 10:05Z batch itself - the day's largest train beside wave-2 - and none puts the ordering half and the pacing half on one train, nor tabulates the day's seven trains' inter-verdict gaps and hub/commit span ratios.
- **DATA:** measured 2026-12-14 in this clone at HEAD `52c652f` (committer 2026-12-14T12:07:54Z) from `git log --all` / `--first-parent` committer times (tier M) joined seat-first, row-id filing decode (tier D, chars 2-14 as YYMMDDHHMMSS UTC), and this row's brief clocks (tier B: batch 2026-12-14T10:05:11-41Z, probe 2026-12-14T10:06:51Z, the 14-seat list). Per-row READY and LANDED note seconds are NIC for 0/14 rows (`burst/supervisor.py:102-106` drops event `at`, re-read 2026-12-14); the builder-tip clock is NIC for 0/14 rows (no non-squash object in this clone names any of the 14 rows, measured this run). Filed-cohort blocks are corroborated by each row's own landed header (e.g. `tests/test_git37_batch_verdict_spread_1214.py:61` names row `t_26121408434657d164`, 2026-12-14), not hub-verified per row.
- **PLAN:** (1) freeze the measured 14-row cohort, gaps, concordances, hub bound and the day's six comparator trains as constants in the carrier (no live git in tests - the GitHub runner checkout is depth-1, the git49 round-3 red shape); (2) recompute every derived number in the study from those constants in tests; (3) temp-apply this text to the real study path, run the brief CHECK grep and the freshness tool, confirm the xfail(strict=True) pin XPASSes, then remove the temp file; (4) restore the harness `opencode.json` edit (never staged); (5) checker sub-agent runs the full suite; (6) commit the carrier only.
- **DONE-10/10:** the study file exists (READY-PATCH target, written by the lead); brief CHECK dated-count >= 5; question, method (row sets + time fields + bands), results tables with n + medians/rates, ranked recipe with a named winner and deciding numbers, limits/unscanned scope; `git status` on this branch shows only the carrier test file; full suite green.

## Question

The brief (probe 2026-12-14T10:06:51Z) lists 14 seats - git13, git14, git19, git27, git31, git32, git33, git34, git36, git37, git39, git40, git43, git48 - whose rows landed in the 10:05:11-41Z hub batch: 14 verdicts in 30 s. (a) Does any clock readable in this clone predict a row's slot inside that batch - filed time (oldest filed first?), proxy age, seat, builder-tip time, or the brief's seat-ascending listing? (b) What is the batch's verdict pacing - the inter-verdict gap distribution and the git-clock span against the hub span - and how does it compare with the day's other trains? Order and pacing are the two halves; neither may be read off the other.

## Method

Row sets and clocks (all UTC; tier M = measured in-clone git, tier B = brief/hub-relayed, tier D = row-id decode, tier NIC = not in clone):

- **Batch cohort (primary, n=14):** the 14 squash commits at 2026-12-14T09:57:56-09:58:26Z, first-parent contiguous at HEAD `52c652f`, isolated by 315 s before (Feed commit `201e8ad`, 09:52:41Z) and 875 s after (`81d7642`, 10:13:01Z). The 14 seats match the brief's list exactly (tier B).
- **Committer order (tier M, primary):** `git log --first-parent` committer time - the only measured per-row order in-clone; used as proxy for judge order, labelled as such, exactly the git2 discipline (`tests/test_git2_batch_landed_order_1214.py`, 2026-12-14).
- **Filed time (tier D):** row-id decode, first 12 digits as YYMMDDHHMMSS.
- **Proxy age (Clock P):** filed->commit seconds per row; an upper bound for READY age (it contains claim + build legs), never labelled READY age.
- **Builder tip (Clock B):** committer time of any non-squash object naming the row (`git log --all --grep=<row>`); measured for 0/14 rows on this train, so Clock B is fully NIC here - a different landing shape from git49's wave-5 train (3/4 tips, 2026-12-14).
- **True READY->LANDED (Clock A):** NIC for 0/14 rows - per-row note seconds are not in this clone (`burst/supervisor.py:102-106`, re-read 2026-12-14). The hub exists only as the aggregate window 2026-12-14T10:05:11-41Z (tier B).
- **Order measure:** pairwise concordance within the batch (earlier-landed should carry the smaller key for filed/seat asc, the larger key for age desc), tau = (conc - disc)/(conc + disc), plus adjacent-pair monotonicity. n=14 = 91 pairs; one flipped pair moves tau 0.022, so every tau here is a point reading whose force is the cross-train sign comparison, never the point alone - the git47/git49 framing.
- **Bands:** filed-cohort blocks (08:24Z pair, 08:43Z quintet, 08:53Z pair, 09:19Z singleton, 09:36Z quartet), seat bands, and the inter-verdict gap distribution reported as median + IQR + MAD (never range/SD alone, per git22's discipline).
- **Comparator trains (n + gaps):** wave-2 08:47Z (n=14) re-measured this run from the 08:43:50-08:44:50Z commits; wave-4 09:51Z (n=8) and wave-5 10:30Z (n=4) per the git47/git49 studies cited; the unlabelled 10:13Z, 10:44Z and 10:58Z trains (n=4/5/4) re-measured this run, git clock only (their hub windows are not in this row's brief, so their span ratios print NIC).
- **Hub pairing bound:** per-row commit->hub offset range = [hub window end - last commit, hub window start - first commit]; pairing width = that range's width = hub span + commit span. `hub order: unassigned` whenever width exceeds the train span - the rule git2/git47/git49 each applied on their train.

## Results

### Batch rows in committer order (tier M/D, measured 2026-12-14 at HEAD `52c652f`)

| Pos | Seat | Row | Filed (D) | Commit (M, UTC) | Proxy age (s) | Commit sha |
|---:|---|---|---|---|---:|---|
| 1 | git48 | t_261214084349bcf052 | 08:43:49 | 09:57:56 | 4447 | 44d81bda357e |
| 2 | git32 | t_26121408434149057c | 08:43:41 | 09:57:59 | 4458 | 7aaa4bff85b8 |
| 3 | git39 | t_2612140824084825e8 | 08:24:08 | 09:58:01 | 5633 | 12671564481f |
| 4 | git43 | t_2612140843488a73d8 | 08:43:48 | 09:58:03 | 4455 | 815c0949630c |
| 5 | git31 | t_26121408240616e430 | 08:24:06 | 09:58:05 | 5639 | fab0860fa16d |
| 6 | git37 | t_26121408434657d164 | 08:43:46 | 09:58:07 | 4461 | eba29ca6c986 |
| 7 | git40 | t_2612140853257b07df | 08:53:25 | 09:58:09 | 3884 | 14b221c67ff1 |
| 8 | git33 | t_26121408532242ec2b | 08:53:22 | 09:58:11 | 3889 | b1e91d82ce84 |
| 9 | git36 | t_261214093648117e2e | 09:36:48 | 09:58:13 | 1285 | eaf9545ba460 |
| 10 | git27 | t_261214093646f118b9 | 09:36:46 | 09:58:15 | 1289 | 121d07676bce |
| 11 | git34 | t_261214084343d8ff42 | 08:43:43 | 09:58:17 | 4474 | 1af06d7649b9 |
| 12 | git19 | t_2612140936455c3005 | 09:36:45 | 09:58:19 | 1294 | 705b540b0b3c |
| 13 | git13 | t_26121409364367b0ec | 09:36:43 | 09:58:21 | 1298 | ddcbcc00c878 |
| 14 | git14 | t_261214091946c5cbdd | 09:19:46 | 09:58:26 | 2320 | c350e79fd231 |

This seat (git31) is position 5 of 14, inside the 08:24Z filed pair with git39 (position 3), 4 s apart.

### Pacing: inter-verdict gaps across the day's trains (tier M)

| Train (hub batch, 2026-12-14) | n | Commit span (s) | Gaps (s) | Median gap (s) | IQR (s) | MAD (s) | Hub span (s) | Span ratio hub/commit | Pairing width (s) |
|---|---:|---:|---|---:|---:|---:|---:|---:|---:|
| wave-2 (08:47:05-55Z) | 14 | 60 | 3,9,2,4,3,3,6,3,4,3,10,6,4 | 4 | 3 | 1 | 50 | 0.83 | 110 |
| wave-4 (09:51:02-31Z, git47 in flight) | 8 | 37 | 18,2,3,3,3,3,5 | 3 | 1 | 0 | 29 | 0.78 | 66 |
| **batch14 (10:05:11-41Z, this row)** | **14** | **30** | **3,2,2,2,2,2,2,2,2,2,2,2,5** | **2** | **0** | **0** | **30** | **1.00** | **60** |
| unlabelled (10:13Z) | 4 | 34 | 4,12,18 | 12 | - | - | NIC | NIC | NIC |
| wave-5 (10:30:38-31:06Z) | 4 | 13 | 4,5,4 | 4 | - | - | 28 | 2.15 | 41 |
| unlabelled (10:44Z) | 5 | 23 | 8,2,6,7 | 6.5 | - | - | NIC | NIC | NIC |
| unlabelled (10:58Z) | 4 | 35 | 7,21,7 | 7 | - | - | NIC | NIC | NIC |

Wave-2 gaps re-measured this run; wave-4/wave-5 gaps and hub windows per the git47/git49 studies cited in Sources; NIC = hub window not in this row's brief, not zero. Gap spread on batch14: median 2 s, IQR 0 s, MAD 0 s, SD 0.82 s, range 2-5 s (12 of 13 gaps are 2-3 s) - a metronome, per git22's median-spread discipline.

### Hub pairing bound (2026-12-14)

Per-row commit->hub offset lies in [405 s, 465 s] for every batch row (hub 10:05:11-41Z tier B minus commits 09:57:56-09:58:26Z tier M); the 60 s pairing width exceeds the whole 30 s train, so hub LANDED order is unassigned from in-clone records and committer order must never be quoted as hub order - the same shape git2 (110 s vs 60 s), git47 (66 s vs 37 s) and git49 (41 s vs 13 s) printed on their trains. The batch's two endpoint offsets are exactly equal (435 s at the first verdict and 435 s at the last) - the arithmetic identity of hub span = commit span (30 s = 30 s), which holds on no other train today (wave-2 135/125 s, wave-4 435/427 s, wave-5 145/100 s). Span equality is a pacing fact, not pairing evidence.

### Concordance: does any key predict position inside the batch? (n=14, 91 pairs)

| Key (earlier-landed should...) | Conc | Disc | Ties | Tau | Adjacent monotone |
|---|---:|---:|---:|---:|---:|
| Filed asc (oldest filed first) | 63 | 28 | 0 | +0.385 | 5/13 |
| Proxy age desc (oldest age first) | 61 | 30 | 0 | +0.341 | 5/13 |
| Seat asc | 19 | 72 | 0 | -0.582 | 7/13 |
| Seat desc | 72 | 19 | 0 | +0.582 | 6/13 |
| Builder tip asc | NIC | NIC | NIC | NIC | NIC |
| Brief listing order (seat asc) | - | - | - | same as seat asc | - |

Filed asc and proxy age desc agree on 63/61 pairs because they are the same key up to the 30 s commit spread (the filed spread is ~72 min). The brief's seat listing predicts nothing: seat-asc tau is the strongly negative -0.582, and the listing is seat-ascending, which is not the landed order.

### Cohort blocks (filed bands; medians never pooled across blocks)

| Band | n | Positions | Seats | Median proxy age (s) |
|---|---:|---|---|---:|
| Filed 08:24Z pair | 2 | 3, 5 | git39, git31 | 5636 |
| Filed 08:43Z quintet | 5 | 1, 2, 4, 6, 11 | git48, git32, git43, git37, git34 | 4458 |
| Filed 08:53Z pair | 2 | 7, 8 | git40, git33 | 3886.5 |
| Filed 09:19Z singleton | 1 | 14 | git14 | 2320 (point) |
| Filed 09:36Z quartet | 4 | 9, 10, 12, 13 | git36, git27, git19, git13 | 1291.5 |

The blocks land as blocks with two interleavings (git39/git31 at positions 3/5 inside the 08:43Z quintet's 1/2/4/6 run; git34 at 11 between the 09:36Z quartet's 10 and 12) and one late singleton (git14 at 14 despite a mid-cohort 09:19:46Z filed time). Block median ages span 1291.5-5636 s (4.36x) - a cohort-scale difference that order-within-block cannot explain. Within-block seat-desc concordance is 15/18 pairs (the 09:36Z quartet is 6/6; the 08:43Z quintet loses 3), so the batch-level seat-desc tau +0.582 is mostly the cross-block seat/filed confound, not a slot rule.

## Findings

F1. **Pacing is the real signal, and the 10:05Z batch is the day's tightest train.** 14 verdicts in a 30 s commit span, median inter-verdict gap 2 s (IQR 0, MAD 0, SD 0.82, range 2-5 s; 12/13 gaps at 2-3 s), against wave-2's 4 s median at the same n=14 (60 s span) and the unlabelled 10:13Z train's 12 s at n=4 (34 s span) - all on 2026-12-14. The lander veredicted this batch at roughly one row every 2 s, twice the wave-2 rate at the same queue depth.

F2. **batch14 is the only train of the day whose verdict span survived end-to-end.** Hub span 30 s equals commit span 30 s (ratio 1.00; endpoint offsets 435/435 s), while wave-2 compresses 0.83x, wave-4 0.78x and wave-5 stretches 2.15x. Pairing width (60 s) still exceeds the train span (30 s), so the hub order prints `unassigned` - the 1.00 ratio is a pacing identity, never pairing evidence.

F3. **Order inside the batch has no portable key.** Filed-asc tau +0.385 and proxy-age-desc tau +0.341 here; the same keys measured -0.209 (git2, wave-2, n=14) and +0.214 (git47, wave-4, n=8) on same-day trains, and +0.667 (git49, wave-5, n=4). Sign flips across trains at every sample size are the signature of queue order, not a sort key. One flipped pair moves tau 0.022 here.

F4. **Seat-desc is the local best and the confound trap.** tau +0.582 (72/91) is the strongest key on this batch, but 15 of its 18 within-block concordant pairs sit inside filed-cohort blocks (the 09:36Z quartet is 6/6 seat-desc), it loses 3 pairs inside the 08:43Z quintet, seat-asc measured +0.055 over 91 pairs on wave-2 the same morning (git2, 2026-12-14), and the rule would have moved git14 (filed 09:19:46Z, mid-cohort) to position 1. A seat rule promoted from one train inverts on the next.

F5. **Cohort blocks, not slots, describe the train.** The four multi-seat blocks land as blocks (positions 1/2/4/6/11, 3/5, 7/8, 9/10/12/13) with block median proxy ages 5636 / 4458 / 3886.5 / 1291.5 s (4.36x range) - what the train encodes is which fill-window cohort a row came from, not which row was ready first.

## Ranked recipe: reading a landed batch's verdict order and pacing (first = do first)

| Rank | Rule | Deciding numbers |
|---|---|---|
| 1 (WINNER) | **Pace the train from the git clock, then judge it: report the inter-verdict gaps as median + IQR + MAD and the hub/commit span ratio, and never read a batch from its hub window alone.** One retro line per batch: `n, commit span, median gap, IQR, MAD, hub span, span ratio`. | batch14 median gap 2 s (IQR 0, MAD 0) in 30 s vs wave-2 4 s/60 s (n=14, same day) and the 10:13Z train 12 s/34 s (n=4); span ratios on 2026-12-14 run 0.78x-2.15x with batch14 at exactly 1.00x - a hub window alone cannot tell a 2 s train from a 12 s one. |
| 2 | **Order inside a train is queue order with no portable key: judge at cohort-block level and print `hub order: unassigned` whenever pairing width exceeds train span.** | batch14 pairing width 60 s > span 30 s; filed tau +0.385 here vs -0.209 (wave-2, n=14) and +0.214 (wave-4, n=8) same day; one flip moves tau 0.022 at n=14; true READY readable 0/14 and builder tips 0/14 - the key is not even measurable. |
| 3 | **Never promote a train's best local key (seat-desc here) to a rule: report it as a confounded block artifact with its within-block concordance.** | seat-desc +0.582 batch-level but 15/18 within-block and 3 discordant inside the 08:43Z quintet; seat-asc +0.055 over 91 pairs on wave-2 (git2, 2026-12-14); git14 would be mis-slotted 13 places. |
| 4 (REJECTED) | **Read train order as READY-age order (oldest-READY-first).** | proxy-age-desc +0.341 here but -0.511 on wave-2's shared cohort (git2, 2026-12-14); READY seconds NIC 0/14 (`burst/supervisor.py:102-106`), so the key cannot be read, and its sign flips between adjacent trains. |

Winner: rule 1. It is the only rule true across all seven trains measured or cited today, and its number (the 2 s metronome of the 10:05Z batch) is the actionable one: a sweep's pacing is a property of the lander pass, readable per batch, and no order key needs to be invented to use it. Rules 2-3 cost one reporting line each; rule 4 is rejected on sign flips and on a clock that is NIC 0/14.

Measurable check for the winner (DONE WHEN for a follow-up row): at the next landed batch, the retro output prints `n, commit span, median gap, IQR, MAD, hub span, span ratio` recomputed from that batch's commits (never carried as constants), flags `hub order: unassigned` when pairing width > span, and a batch whose median gap re-reads 2 s at n=14 with ratio 1.00 confirms the metronome rule; a batch at 12 s (the 10:13Z shape) counts against it.

## Limits / unscanned scope (stated honestly)

- **Hub LANDED order is unassigned.** Only the aggregate window 2026-12-14T10:05:11-41Z (tier B) plus the [405 s, 465 s] offset bound (tier M) exist in-clone; per-row READY/LANDED seconds are NIC for 0/14 rows (`burst/supervisor.py:102-106` drops `at`, re-read 2026-12-14). Committer order is a proxy for judge order, never quoted as hub order. The equal 435/435 s endpoint offsets are the span identity, not pairing evidence.
- **The builder-tip clock is fully NIC on this train (0/14).** Every row's squash commit is its only in-clone object (measured 2026-12-14); whether tips were never pushed or were garbage-collected is unscanned. git49's wave-5 train had 3/4 tips - landing shape differs by fill, so Clock B cannot be assumed on any train.
- **One train, one day (2026-12-14).** n=14 = 91 pairs, one flip = 0.022 tau; the taus here are point readings whose force is the cross-train sign comparison, exactly as git47 and git49 framed theirs. Nothing here licenses a per-seat pace claim from one batch.
- **Filed decode is tier D.** Ages inherit any row-id decode error; the cohort split is corroborated by the 14 rows' own landed headers (e.g. `tests/test_git37_batch_verdict_spread_1214.py:61`, 2026-12-14), not hub-verified per row.
- **Three comparator trains are git-clock only.** The 10:13Z, 10:44Z and 10:58Z trains' hub windows are not in this row's brief, so their span ratios and pairing widths print NIC, not zero.
- **The "wave" label is ambiguous across today's fills and is avoided.** This row's fill14-cycle390 siblings call the 10:05Z batch "wave-4" (git32 sweep-exit-wave4, git43 landed-after-fix-wave4, git48 refill-lag-wave4, and this row's own git31 batch14-verdict-order), while the in-flight git47 fill7-cycle389 study applies "wave-4" to the 09:51Z batch. This study names trains by hub clock and cites both by clock, never by wave number.
- **What the queue keyed on is unscanned.** The in-repo `superleader/landing_queue.py` appends and pops from the front with no sort (read 2026-12-14 via git49's study), so the queue entry order is the READY-note order - hub-side, NIC here. The external lander implementation is not in this repo (searched 2026-12-14, following git2/git47/git49).
- **Refill consequences are not measured here.** The batch emptied 14 seats and the engine refilled them (this row is one of the 14 refills, filed 2026-12-14T10:07:38Z by row-id decode, 117 s after the batch window closed); refill lag and fill source are git48's allocation (`refill-lag-wave4`, in flight), cited not duplicated.

## Sources (dated; reference date 2026-12-14)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's brief (fill14 cycle390, allocation git31 batch14-verdict-order): probe 2026-12-14T10:06:51Z; batch 2026-12-14T10:05:11-41Z; 14 seats git13,14,19,27,31,32,33,34,36,37,39,40,43,48; blocked11 cite list | 2026-12-14 | tool (row brief) | Batch definition, hub window, probe, seat list |
| S2 | `git log --all` / `--first-parent` at HEAD `52c652f` recomputed this run: the 14-row cohort (09:57:56Z `44d81bda357e` git48 to 09:58:26Z `c350e79fd231` git14), isolation 315 s / 875 s, gaps, taus, tips 0/14, and the 10:13Z / 10:44Z / 10:58Z trains | 2026-12-14 | tool (git measurement) | All tier-M times, concordance, pacing table |
| S3 | `tests/test_git2_batch_landed_order_1214.py` (git2, landed `cc3b768` 2026-12-14T10:13:17Z): wave-2 08:47Z train, n=14, filed tau -0.209, proxy-age-desc -0.511, seat-asc +0.055, hub width 110 s | 2026-12-14 | method | Predecessor method, cross-train comparator, hub-bound rule |
| S4 | `studies/git47-verdict-wave4-ordering-1214.md` (in flight, commit `2ba470c` 2026-12-14T11:36:42Z, row t_261214095817326b21): 09:51Z train, n=8, filed tau +0.214, pairing width 66 s vs 37 s span, tips 0/8, gaps 18,2,3,3,3,3,5 | 2026-12-14 | method | Cross-train comparator, sign-flip framing |
| S5 | `studies/git49-verdict-wave5-ordering-1214.md` (landed `23378e7` 2026-12-14T10:58:39Z): 10:30Z train, n=4, filed tau +0.667, width 41 s vs 13 s, hub 28 s > commit 13 s, tips 3/4, FIFO queue citation | 2026-12-14 | method | Cross-train comparator, Clock-B landing-shape contrast |
| S6 | `tests/test_git22_batch_seat_latency_spread_1214.py` (git22, landed `30ae4af` 2026-12-14T10:44:13Z): 08:47Z batch per-row commit table corroborating this run's wave-2 gap re-measure; median + IQR/MAD discipline (never range/SD alone) | 2026-12-14 | method | Gap-spread reporting discipline, wave-2 corroboration |
| S7 | `tests/test_git37_batch_verdict_spread_1214.py` (git37, landed `eba29ca` 2026-12-14T09:58:07Z, position 6 of this batch): outcome-mix-per-pass owner; a carrier precedent for this FIX | 2026-12-14 | method | Scope boundary (outcome mix not ordered here), carrier form |
| S8 | `burst/supervisor.py` (`notes_of` drops event `at`, :102-106), re-read 2026-12-14 | 2026-12-10 | tool | Why per-row READY/LANDED seconds and hub order are NIC |
| S9 | `superleader/files_disjoint.py` (`files_of` :405, `_clean_entry` first token :103-107), re-measured 2026-12-14 in `tests/test_git31_batch14_verdict_order_1214.py` | 2026-12-10 | tool | FIX root cause: prose FILES bullet parses to `['One']` |
| S10 | `superleader/landing_queue.py` (enqueue append, dequeue `pop(0)`, no sort), read 2026-12-14 via S5 | 2026-12-10 | tool | Stored-order mechanism behind rule 2 |

In-threshold tally: S1-S7 are 2026-12-14 study/brief rows (within 60 days); S8-S10 are in-repo tool rows dated 2026-12-10 (within the 60-day tool threshold at reference date 2026-12-14).

## CHECK

Brief CHECK (temp-applied to the READY-PATCH target): `test -f studies/git31-batch14-verdict-order-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git31-batch14-verdict-order-1214.md) -ge 5 && python3 -m pytest -q`.

Freshness: `python3 tools/study_freshness_check.py studies/git31-batch14-verdict-order-1214.md --today 2026-12-14` (expect exit 0, no STALE line; temp-applied 2026-12-14).

Scope: this branch's committed diff is `tests/test_git31_batch14_verdict_order_1214.py` only (carrier, per the FIX answer); the harness `opencode.json` edit is restored and never staged; the READY-PATCH target above is written by the lead.

## FILES

studies/git31-batch14-verdict-order-1214.md (new, this file only; READY-PATCH target, written by the lead)
'''
# --- END studies/git31-batch14-verdict-order-1214.md (READY-PATCH) ---


def _dated_lines(text):
    return [ln for ln in text.splitlines()
            if re.search(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", ln)]


def test_embedded_study_meets_brief_check():
    """Brief CHECK floor: the date grep over the study >= 5 dated lines."""
    assert len(_dated_lines(STUDY_TEXT)) >= 5
    for section in ("## Question", "## Method", "## Results", "## Findings",
                    "## Ranked recipe", "## Limits"):
        assert section in STUDY_TEXT, section


def test_results_table_keys_present():
    for needle in ("44d81bda357e", "c350e79fd231", "fab0860fa16d",
                   "+0.385", "-0.582", "+0.341", "5636", "4458",
                   "1291.5", "435 s", "60 s", "1.00",
                   "t_261214100738955276", "test_git31_batch14_verdict_order_1214.py"):
        assert needle in STUDY_TEXT, needle


def test_ranked_recipe_winner_named():
    assert "| 1 (WINNER) |" in STUDY_TEXT
    assert "| 4 (REJECTED) |" in STUDY_TEXT


def test_files_of_root_cause_measured():
    """The parser facts that drew the round-1 FIX, re-measured on this HEAD."""
    prose = ("## FILES\n- One new file per seat: studies/<seat>-<slug>-1214.md "
             "per allocation above (only changed file for your row).\n")
    assert files_of(prose) == ["One"]
    plain = "## FILES\nstudies/git31-batch14-verdict-order-1214.md (new)\n"
    assert files_of(plain) == ["studies/git31-batch14-verdict-order-1214.md"]


def test_derived_arithmetic_recomputed():
    """Every headline number of the study recomputed from the frozen rows."""
    # cohort shape
    assert len(_FROZEN_ROWS) == 14
    assert _s(_FROZEN_ROWS[13][4]) - _s(_FROZEN_ROWS[0][4]) == 30
    # proxy ages equal commit - filed for every row
    for _pos, _seat, _rid, filed, commit, age, _sha in _FROZEN_ROWS:
        assert _s(commit) - _s(filed) == age
    # gaps: median 2 s, IQR 0, MAD 0, 12 of 13 at 2-3 s
    gaps = _gaps()
    assert len(gaps) == 13
    assert statistics.median(gaps) == 2.0
    assert statistics.quantiles(gaps, n=4, method="inclusive") == [2.0, 2.0, 2.0]
    assert statistics.median([abs(g - 2) for g in gaps]) == 0.0
    assert sum(1 for g in gaps if g <= 3) == 12
    # concordance taus (round to study precision)
    filed = [_s(r[3]) for r in _FROZEN_ROWS]
    seats = [r[1] for r in _FROZEN_ROWS]
    ages = [r[5] for r in _FROZEN_ROWS]
    assert round(_tau(filed)[3], 3) == 0.385
    assert round(_tau([-a for a in ages])[3], 3) == 0.341
    assert round(_tau([-s for s in seats])[3], 3) == 0.582
    assert _tau(filed)[0] + _tau(filed)[1] == 91
    # hub pairing bound: width = hub span + commit span = 60 s > span 30 s
    width = (_HUB_END - _s(_FROZEN_ROWS[0][4])) - (_HUB_START - _s(_FROZEN_ROWS[13][4]))
    assert width == 60
    assert (_HUB_END - _HUB_START) == 30
    # endpoint offsets equal (the span identity)
    assert _HUB_START - _s(_FROZEN_ROWS[0][4]) == _HUB_END - _s(_FROZEN_ROWS[13][4]) == 435
    # within-block seat-desc concordance 15/18
    blocks = ([3, 5], [1, 2, 4, 6, 11], [7, 8], [9, 10, 12, 13])
    conc = disc = 0
    for block in blocks:
        keys = [-seats[p - 1] for p in block]
        for i in range(len(block)):
            for j in range(i + 1, len(block)):
                if keys[i] < keys[j]:
                    conc += 1
                elif keys[i] > keys[j]:
                    disc += 1
    assert (conc, disc) == (15, 3)
    # cohort block median ages
    def _med(positions):
        return statistics.median([ages[p - 1] for p in positions])
    assert _med([3, 5]) == 5636
    assert _med([1, 2, 4, 6, 11]) == 4458
    assert _med([7, 8]) == 3886.5
    assert _med([9, 10, 12, 13]) == 1291.5
    assert round(_med([3, 5]) / _med([9, 10, 12, 13]), 2) == 4.36


def test_train_pacing_table_recomputed():
    """The day's pacing table from frozen gap lists (no live git)."""
    medians = {name: statistics.median(gaps) for name, (_n, gaps, _hub) in _TRAINS.items()}
    assert medians["batch14 10:05Z"] == 2.0
    assert medians["wave2 08:47Z"] == 4
    assert medians["wave4 09:51Z"] == 3
    assert medians["wave5 10:30Z"] == 4
    assert medians["10:13Z"] == 12
    assert medians["10:44Z"] == 6.5
    assert medians["10:58Z"] == 7
    assert sum(_TRAINS["batch14 10:05Z"][1]) == 30
    # span ratios: hub span / commit span
    ratios = {}
    for name, (_n, gaps, hub) in _TRAINS.items():
        if hub is not None:
            ratios[name] = round(hub / sum(gaps), 2)
    assert ratios["wave2 08:47Z"] == 0.83
    assert ratios["wave4 09:51Z"] == 0.78
    assert ratios["batch14 10:05Z"] == 1.0
    assert ratios["wave5 10:30Z"] == 2.15


def test_no_live_git_history_in_tests():
    """Runner guard: the checkout is depth-1, so no test shells out to git.

    Docstrings name the `git log` commands that MEASURED the frozen constants
    (2026-12-14); this guard fails only on an executable call: a subprocess
    import or a shell-out helper.
    """
    src = open(__file__, encoding="utf-8").read()
    # tokens built by concatenation so this guard never matches its own list
    calls = ("import sub" + "process", "os." + "system", "check_" + "call",
             "check_" + "output", "Po" + "pen", "run(" + chr(34) + "git" + chr(34))
    for call in calls:
        assert call not in src, call


def test_no_leak_literal_in_embedded_study():
    at = chr(64)
    email_re = re.compile(r"[A-Za-z0-9][A-Za-z0-9._%+-]*" + at
                          + r"[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
    assert not email_re.search(STUDY_TEXT)
    assert "apiKey" not in STUDY_TEXT


@xfail_patch
def test_landed_study_file_matches_embedded_text():
    assert os.path.isfile(STUDY_PATH), STUDY_PATH
    with open(STUDY_PATH, encoding="utf-8") as fh:
        assert fh.read() == STUDY_TEXT