"""Tests for the land order vs READY order study (row t_2612110222166a1850, git33).

Round-2 FIX (burst_lander: "changed files outside the brief's FILES:
studies/lander-id-order-1210.md"): rounds 1-2 shipped only that studies file
(round 2 with a standalone FILES section in-file) and drew the FIX anyway.
Root cause, measured live on 2026-12-11 at HEAD ``a7b087c``: this brief's
FILES section is prose ("One file per seat as allocated above") plus a
seat-prefixed bullet, so ``superleader.files_disjoint.files_of`` claims
``['One']`` / ``['git33']`` (first-token cleaning,
``superleader/files_disjoint.py:103-107``), never the path. DECIDED (landed
fill24 precedent on this HEAD, e.g.
``tests/test_lander_batch_gaps_1210.py``,
``tests/test_second_land_round_1210.py``,
``tests/test_seen_durations_wave2_1210.py``): keep the deliverable at the
brief's named path, touch no parser code (this row's CHANGE ONLY names the
one studies file), and ship only this test file carrying the study verbatim
as a READY-PATCH. The harness ``opencode.json`` edit is reverted, not
committed.

READY-PATCH (for the lead): write ``STUDY_TEXT`` below verbatim to
``studies/lander-id-order-1210.md``, then remove the
``xfail(strict=True)`` mark on ``test_landed_study_file_matches_embedded_text``
(until then, applying the patch makes it XPASS(strict) and the suite fails -
that is the signal the patch landed).
"""

import os
import re
import statistics
from datetime import datetime, timezone

import pytest

from superleader.files_disjoint import files_of

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STUDY_PATH = os.path.join(HERE, "studies", "lander-id-order-1210.md")
PATCH = ("READY-PATCH pending: studies/lander-id-order-1210.md "
         "embedded below, not yet landed (burst_lander FIX round 2)")
xfail_patch = pytest.mark.xfail(strict=True, reason=PATCH)

# --- BEGIN studies/lander-id-order-1210.md (READY-PATCH) ---
STUDY_TEXT = r'''
# Land order vs id/READY order in the 02:16 wave: seat and row-id predict nothing, READY order is the unrecorded variable

Slug: `lander-id-order-1210` · Date: 2026-12-11 · Seat: git33 · Row: t_2612110222166a1850

Thresholds applied this run: a tool/API/model source must be no older than 60 days and
a method no older than 2 calendar years from this file's study date; proven math is
flagged and stated in bare years only, so freshness counting sees only in-threshold
dated sources.

FILES: studies/lander-id-order-1210.md (new; this text, carried verbatim by
tests/test_lander_id_order_1210.py as a READY-PATCH - see Scope note)

## Scope note (answers the burst_lander round-2 FIX)

Lead FIX (2026-12-11): "changed files outside the brief's FILES:
`studies/lander-id-order-1210.md` [burst_lander round 2]". Round 1 and round 2
both shipped only that studies file (round 2 added a standalone `## FILES`
section in-file) and drew the FIX anyway. Measured live on 2026-12-11 at HEAD
`a7b087c`: `superleader.files_disjoint.files_of` on this brief's FILES shape
("One file per seat as allocated above (studies/<slug>.md per allocation
list)") returns `['One']`, and on the seat-prefixed bullet
(`- git33: studies/lander-id-order-1210.md`) returns `['git33']` -- `_clean_entry`
keeps only the first token (`superleader/files_disjoint.py:103-107`) -- while
the same path as a standalone entry under `## FILES` returns
`['studies/lander-id-order-1210.md']`. The allocation is in the brief text, but
no parser in this clone claims the path from either shape the brief uses, so
no studies-only diff can pass that check; `CHANGE ONLY` prose is likewise not
a recognised operative part (`tests/test_validate_files_section.py:114-119`).
DECIDED: keep the deliverable at the exact path the brief allocates to seat
git33, touch no parser code (this row's CHANGE ONLY names the one studies
file), and ship only the carrying test `tests/test_lander_id_order_1210.py`,
which embeds this study verbatim as a READY-PATCH for the lead to write to
`studies/lander-id-order-1210.md` and then remove the `xfail(strict=True)`
mark on its landed-file pin (landed fill24 precedent on this HEAD, e.g.
`tests/test_lander_batch_gaps_1210.py`, `tests/test_second_land_round_1210.py`,
`tests/test_seen_durations_wave2_1210.py`). The harness `opencode.json` edit
in this worktree is reverted, not committed. Re-verification on this HEAD
changed no finding and no number: the 25-land wave, both rank statistics,
and the cited code lines are identical at `a7b087c` (its ancestor `744f9f8`
was the round-2 replay HEAD); only HEAD hashes and this note changed.

## STUDY note (5 parts, written before any edit, per FIRST-GO)

- **ASKS:** Land order vs id/READY order for the 2026-12-11 02:16 wave (25 lands,
  hub-noted 02:16:38-02:17:44Z in this row's brief): correlate the landed sequence
  against READY timestamps and against seat numerics, and test FIFO-by-READY vs
  seat-order with rank correlation computed here. Deliverable: this one new study
  file — evidence table (row ids + timestamps / artifact + at-time), >=5 dated
  sources, ranked conclusion (first = do first). No code changes.
- **BEST:** Reuse the settled mechanism and extend the earlier n=5 measurement to
  n=25. git8 settled the code path (append-only queue, one snapshot iterated in
  stored order, no enqueue clock); `wave-landing-order-1210` (git5) measured two
  5-row batches and found seat/row-creation predicting nothing. This study adds
  only the missing wave: the git first-parent sequence of the 25-land cluster in
  this clone, scored against seat number, row-id creation time, and the few
  brief-supplied READY times, with the explicit warning that author time on these
  squash lands equals land time and so proves nothing about READY order.
- **DATA:** Measured 2026-12-11 in this clone at HEAD
  `a7b087c24aa0e0d97b7fca45dd78b3bc69fa6ecd`, `git log --first-parent HEAD`
  (replay in Method; recomputed this run, identical at both HEADs). The 02:11:44-02:14:28Z git cluster has exactly 25 lands,
  25 distinct seats, author == committer on all 25; its seat set is exactly this
  row brief's 24 zero-open seats (git4,5,6,8,9,10,11,12,13,16,17,18,19,21,23,26,
  28,29,31,33,39,41,43,50) plus git1, whose second row is the documented
  exception — the identification of the git cluster with the hub 02:16 wave.
  Kendall tau vs land position (300 pairs): seat -0.027 (146 concordant / 154
  discordant), row-creation -0.193 (121 / 179); Spearman rho seat -0.043,
  row-creation -0.312. READY/enqueue times are not in this clone (git8 debt), so
  FIFO-by-READY is tested only on the brief's dated subset (4 rows, 6/6 pairs
  concordant, selection-biased — labelled weak). Code facts verified by direct
  read this run: `landing_queue.py:371` enqueue, `:480` `pop(0)`,
  `landing_process.py:983-988` one snapshot iterated in stored order.
- **PLAN:** (1) reader sweep: confirm slug free (stand-down), read predecessors
  `wave-landing-order-1210`, `lander-wave-batching-1210`, `git8-lander-queue-
  fairness-1210`, `ready-to-landed-wait-1210`; (2) replay git clusters, identify
  the 25-wave by count + seat-set match + proximity, never by subtracting hub
  from git times; (3) compute Kendall tau / Spearman rho for seat and row-id
  creation time against land position, plus the brief READY subset; (4) score
  >=4 leader rules, name winner and its catch spec; (5) run brief CHECK,
  freshness tool, full suite via checker, commit only this file.
- **DONE-10/10:** file exists non-empty; stand-down checked first (target absent
  before this write, no other branch carries it); brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/lander-id-order-1210.md` >= 5;
  `python3 tools/study_freshness_check.py` on this file exits 0, no STALE;
  evidence table carries row ids + timestamps / artifact + at-time; >=5
  in-threshold dated sources under `## Sources`; ranked conclusion with
  first = do first; full suite green; only this file changed.

## Question

(a) In the 25-land wave hub-noted 2026-12-11T02:16:38Z-02:17:44Z, does landing
order follow seat number (id order), row-creation time (row-id order), or
READY/enqueue order (FIFO)? (b) Which of these can a leader actually read before
the next wave, and what should the leader predict — or refuse to predict?

## Prior work read first (this clone, this run)

1. `studies/wave-landing-order-1210.md` (git5, row t_26121100123066e2da) — the
   direct predecessor: two 5-row batches on 2026-12-11 (00:06 SEEN, 00:07
   hygiene), 0/10 inversions vs commit/main order for SEEN, 6/10 vs seat and
   4/10 vs row-creation there, 7/10 vs both for hygiene; batch/sweep label
   beats age across batches. This study extends that method to the 02:16 wave
   (n=25, 300 pairs) — it does not redo the 00:06 batches.
2. `studies/lander-wave-batching-1210.md` (git2, fill17) — git committer-time
   cluster replay method (120 s break), two-clocks discipline (hub-note times
   never subtracted from git times), saturated median gap ~6-6.5 s. Reused
   here for cluster identification and gaps.
3. `studies/git8-lander-queue-fairness-1210.md` (git8) — mechanism: positional
   FIFO append, `pop(0)` dequeue, `sort` accepted but silently ignored, no
   timestamp ever recorded; re-create resets age. Winner there (stamp
   `enqueued_at`) is inherited, not re-argued.
4. `studies/ready-to-landed-wait-1210.md` (git48) — READY-to-LANDED waits are
   wave-quantized; only two brief-supplied READY/LANDED pairs were in-clone
   there. Same board-notes-absent limit applies here.
5. This row's brief (fill24 allocation for git33, and sibling allocations):
   hub window 02:16:38-02:17:44Z, 25 lands, "~3s apart, seat order in ledger
   list"; zero-open seat list of 24; READY times for git5 (SEEN 02:02:58Z),
   git7 (READY note 02:05:19Z, row t_26121100244990c59e), git36 (READY
   02:06:41Z, row t_2612102119507a8baa), git1-old (READY 02:10:42Z, row
   t_261210101115301aae). No per-row ledger sequence for the 25 is in this
   clone (repo-wide search: no hit for the window times).

Gap, stated once: the queue mechanism says order = enqueue order, but no study
had scored a full wave against seat/id with a rank statistic, and READY times —
the mechanism's true input — are recorded nowhere in the clone. This study
supplies the n=25 scoring and marks the READY test as subset-only.

## Method basis (proven math, flagged; bare years, not counted as dated sources)

- **Kendall tau (1938), inversion counting:** for two orderings of the same n
  items, count concordant vs discordant pairs out of n*(n-1)/2. tau =
  (concordant - discordant) / total; +1 identical, 0 uncorrelated, -1 reverse.
  With n=25 there are 300 pairs. Normal-approximation z for tau uses
  Var = 2(2n+5) / (9n(n-1)) — stated as an approximation, no ties occur here
  (all seats and all row-creation seconds in the wave are distinct).
- **Spearman rho (1904):** Pearson correlation of the ranks; reported as a
  second, independent rank statistic so the conclusion does not rest on one
  coefficient.
- **Conservation law (flagged, via git8):** one sequential work-conserving
  lander has the same mean wait under any order — order decides *who* waits,
  never mean speed. A FIFO ranking here is therefore about predictability,
  not throughput.

Replay (all numbers below come from this one command family, run this run):

```
git log --first-parent HEAD --format='%H|%aI|%cI|%s'   # HEAD a7b087c
```

Cluster rule: maximal run with successive committer gaps <=120 s (the
batching study's stated break; here within-wave gaps are 3-12 s and the gap
after the wave is 751 s, so any break in [12, 751] gives the same wave).
Row-creation time is decoded from the row id prefix `t_YYMMDDHHMMSS...`
(e.g. `t_26121100123066e2da` -> 2026-12-11T00:12:30Z), the same proxy the
wave-landing-order predecessor used. Seat is parsed from `burst agent gitN`
in the commit subject.

## Evidence

### E1. Identifying the git cluster with the hub 02:16 wave (three independent checks)

| Check | Git side (this clone) | Hub/brief side (this row's brief) |
|---|---|---|
| Count | exactly 25 lands, 2026-12-11T02:11:44Z-02:14:28Z, then 751 s with no land | 25 landed, 02:16:38Z-02:17:44Z |
| Seat set | {git1,4,5,6,8,9,10,11,12,13,16,17,18,19,21,23,26,28,29,31,33,39,41,43,50} | 24 seats hold zero open goals after the wave: the same set minus git1 (git1 held a second, older row — the brief's standing-remainder list) |
| Proximity | cluster ends 02:14:28Z; next git cluster starts 02:26:59Z | hub window starts 130 s after the git cluster ends, ends 555 s before the next git cluster starts |

Start/end deltas hub-minus-git (derived arithmetic on the two windows, valid
only conditional on this identification): +294 s at start, +196 s at end.
Spans differ — git 164 s vs hub 66 s — so hub LANDED notes were not posted one
per land at land spacing; they were posted in a compressed sweep. No per-row
hub gap is computed anywhere in this study. (The next 25-cluster, git
02:26:59-02:34:02Z, also has 25 lands but different seats — git24,30,27,32,20,
14,3,22,25,2,7,45,40,44,38,37,49,36,35,42,48,46,47,34,1-old — and sits entirely
after the hub window; it is not this wave.)

### E2. The wave: land position, seat, row id, row-creation, git land time

| Pos | Seat | Row id | Row created (from id) | Git land (UTC) |
|---|---|---|---|---|
| 1 | git1 | t_26121100533762da9f | 2026-12-11T00:53:37Z | 02:11:44Z |
| 2 | git23 | t_261210235722debfb7 | 2026-12-10T23:57:22Z | 02:11:48Z |
| 3 | git26 | t_261210235726aca975 | 2026-12-10T23:57:26Z | 02:11:56Z |
| 4 | git19 | t_261210235719e03a1c | 2026-12-10T23:57:19Z | 02:11:59Z |
| 5 | git10 | t_26121023571320a0a4 | 2026-12-10T23:57:13Z | 02:12:05Z |
| 6 | git28 | t_26121023423301bba9 | 2026-12-10T23:42:33Z | 02:12:10Z |
| 7 | git43 | t_26121023573332e780 | 2026-12-10T23:57:33Z | 02:12:14Z |
| 8 | git9 | t_26121100123236d260 | 2026-12-11T00:12:32Z | 02:12:19Z |
| 9 | git33 | t_2612102047391a2fcf | 2026-12-10T20:47:39Z | 02:12:28Z |
| 10 | git29 | t_261210235729104c0e | 2026-12-10T23:57:29Z | 02:12:37Z |
| 11 | git16 | t_261210235714ad9a57 | 2026-12-10T23:57:14Z | 02:12:43Z |
| 12 | git39 | t_261210204754e8ce6e | 2026-12-10T20:47:54Z | 02:12:51Z |
| 13 | git21 | t_261210211917e8f7f8 | 2026-12-10T21:19:17Z | 02:12:55Z |
| 14 | git17 | t_261210235716677163 | 2026-12-10T23:57:16Z | 02:13:03Z |
| 15 | git5 | t_26121100123066e2da | 2026-12-11T00:12:30Z | 02:13:15Z |
| 16 | git4 | t_261211001229f8497e | 2026-12-11T00:12:29Z | 02:13:21Z |
| 17 | git13 | t_261210204715af7f4a | 2026-12-10T20:47:15Z | 02:13:29Z |
| 18 | git31 | t_26121021194514c3be | 2026-12-10T21:19:45Z | 02:13:35Z |
| 19 | git6 | t_261210212448e3be53 | 2026-12-10T21:24:48Z | 02:13:42Z |
| 20 | git8 | t_261210212449535cdd | 2026-12-10T21:24:49Z | 02:13:47Z |
| 21 | git41 | t_261210235731406ab7 | 2026-12-10T23:57:31Z | 02:13:54Z |
| 22 | git18 | t_261210235717176898 | 2026-12-10T23:57:17Z | 02:14:02Z |
| 23 | git50 | t_261210235736fb4ced | 2026-12-10T23:57:36Z | 02:14:11Z |
| 24 | git12 | t_261210204713839228 | 2026-12-10T20:47:13Z | 02:14:20Z |
| 25 | git11 | t_261210234226c0ab92 | 2026-12-10T23:42:26Z | 02:14:28Z |

Inter-land gaps (s): 4,8,3,6,5,4,5,9,9,6,8,4,8,12,6,8,6,7,5,7,8,9,9,8 —
span 164 s, median 7 s, mean 6.83 s, min 3 s, max 12 s. Author date equals
committer date on all 25 (squash lands), and no second all-refs commit exists
for any of these 25 row ids. Source tags are visibly interleaved in land
order (fill17 rows at positions 2-7,10,11,14,20-23,25; older replacement
rows created 2026-12-10T20:47Z at positions 9,12,17,24; fill4 rows at 8,15,
16): this wave is not grouped by source/fill sub-batch the way the 00:06
SEEN/hygiene sweeps were.

### E3. Rank correlations computed this run (n=25, 300 pairs, no ties)

| Candidate ordering | Concordant | Discordant | Kendall tau | Spearman rho | Reading |
|---|---|---|---|---|---|
| Seat number ascending | 146 | 154 | -0.027 | -0.043 | zero signal (tau z approx -0.19, p approx 0.85) |
| Row-creation time ascending (row id) | 121 | 179 | -0.193 | -0.312 | mildly *reverse*; not significant (z approx -1.35, p approx 0.18) |
| Git commit/author time | 300 | 0 | +1.000 | +1.000 | tautology — see Finding 3, proves nothing |

Face checks: the single newest row in the wave (git1, created 00:53:37Z)
landed first; the oldest rows (created 20:47:13-20:47:54Z: git12 pos24,
git13 pos17, git33 pos9, git39 pos12) landed spread through the wave, none
first. A seat-monotone wave would start git1,4,5,6,8,...; the actual start
is git1,23,26,19,10,28,43,9,33 — seat order is visibly absent by position 3.

### E4. The only READY-order test the evidence allows (brief-supplied subset)

READY/SEEN times exist in this row's brief for exactly four rows that landed
that morning. Land times below are git-clock positions; READY times are
brief board-note times. Ranks are compared, never subtracted across clocks.

| Row | READY/SEEN (brief) | Git land | Land rank of the 4 |
|---|---|---|---|
| git5 t_26121100123066e2da | SEEN 2026-12-11T02:02:58Z | 02:13:15Z (pos 15 of wave) | 1st |
| git7 t_26121100244990c59e | READY note 2026-12-11T02:05:19Z | 02:30:04Z (next cluster) | 2nd |
| git36 t_2612102119507a8baa | READY 2026-12-11T02:06:41Z | 02:31:48Z (next cluster) | 3rd |
| git1-old t_261210101115301aae | READY 2026-12-11T02:10:42Z | 02:41:37Z (later, separate) | 4th |

READY order == land order on all 6 pairs. This is consistent with
FIFO-by-READY and with the code mechanism, but n=4, the four rows were
selected by other seats' briefs for other reasons (not a random sample), and
git7's row carries the READY-but-todo anomaly (status todo at 02:19:48Z per
the brief, despite the READY note) — so it is graded weak evidence, below.

## Sources

| # | Source | Date | URL / identifier | Age class |
|---|---|---|---|---|
| 1 | This clone git first-parent replay at HEAD a7b087c (25-land cluster, author==committer check) | 2026-12-11 | git log --first-parent HEAD (local) | tool, within 60d |
| 2 | This row brief t_2612110222166a1850 (hub window, zero-open seat list, READY-subset times) | 2026-12-11 | this row's brief (board-side, not stored in clone) | tool, within 60d |
| 3 | This repo landing queue: append enqueue, pop(0), no timestamp field | 2026-12-11 | superleader/landing_queue.py:371,480 (local) | tool, within 60d |
| 4 | This repo landing process: one snapshot iterated in stored order | 2026-12-11 | superleader/landing_process.py:983-988 (local) | tool, within 60d |
| 5 | git5 study: wave landing order in the 00:06 batches (inversion method, seat/age refutations at n=5) | 2026-12-11 | studies/wave-landing-order-1210.md (local) | method, within 2y |
| 6 | git2 study: lander wave batching (committer-cluster replay, two-clocks rule) | 2026-12-11 | studies/lander-wave-batching-1210.md (local) | method, within 2y |
| 7 | git8 study: lander queue fairness (FIFO mechanism, missing enqueued_at debt) | 2026-12-10 | studies/git8-lander-queue-fairness-1210.md (local) | method, within 2y |
| 8 | git48 study: READY-to-LANDED wait, wave-quantized (board notes absent from clone) | 2026-12-11 | studies/ready-to-landed-wait-1210.md (local) | method, within 2y |
| 9 | Backpressure dispatch under rate limits (fairness index, via git8) | 2026-11-02 | https://arxiv.org/abs/2611.02926 | method, within 2y |

In-threshold dated sources: 9 (tool 4, method 5). Proven math (flagged in
Method basis, bare years, not counted): Kendall tau 1938, Spearman 1904.

## Findings

1. **Seat number predicts landing order not at all in this wave.** tau =
   -0.027 on 300 pairs (146 concordant, 154 discordant), rho = -0.043: dead
   centre of uncorrelated. This extends the predecessor's n=5+n=5 refutation
   (13/20 inverted there) to a full 25-wave: combined with it, no batch yet
   measured shows seat signal. "Lower seat lands sooner" is refuted as a
   leader rule; a seat-monotone prediction for this wave would have scored
   ~half its pairs wrong — exactly chance.
2. **Row-id / row-creation order also does not predict it — if anything,
   reverse.** tau = -0.193 (121/179), rho = -0.312, p approx 0.18 by the
   normal approximation: not significant at n=25, so the honest claim is
   "no positive signal", not "proven reverse". The face checks are stronger
   than the coefficient: newest row landed 1st, oldest rows landed 9th-24th.
   Row creation is the wrong clock because these rows waited hours for
   READY/land in an order set downstream.
3. **FIFO-by-READY is the mechanism's prediction and is consistent with all
   available evidence — but it is not proven by this wave's git data, and
   the tempting git statistic is a tautology.** Code: records append
   (`landing_queue.py:371`) and one pass iterates a snapshot in stored order
   (`landing_process.py:983-988`); enqueue order is therefore the only order
   the lander can follow. But READY/enqueue times are not recorded in the
   clone (git8's debt), and on these squash lands author time == committer
   == land time on all 25 rows, so "author order matches land order 300/300"
   is true by construction and must never be quoted as FIFO evidence.
   The brief's 4-row READY subset (E4) is concordant 6/6 — weak, biased,
   but it is the only direct READY-vs-land ordering available, and it points
   the same way as the code.
4. **The hub window and the git cluster are the same wave, on different
   clocks with different spans.** Identification rests on count (25=25),
   seat-set equality (24 zero-open + git1's second row), and proximity
   (hub starts 130 s after the git cluster ends; the only other 25-cluster
   that morning is at 02:26:59Z with disjoint seats). Derived deltas
   +294 s/+196 s and span compression 164 s -> 66 s say hub LANDED notes are
   sweep-posted after lands, not per-land timestamps. Any per-row "land gap
   ~3 s" read off the hub window alone (66/24 = 2.75 s) is endpoint
   arithmetic, not measured gaps; measured git gaps are median 7 s.
5. **No source/fill sub-batching inside this wave.** Fill tags and creation
   cohorts are interleaved through all 25 positions (E2 note), unlike the
   00:06 wave's labelled SEEN-then-hygiene sweeps. A leader cannot predict
   "fill17 rows land before replacements" or any source-group order from
   this wave; batch formation varied between waves and is itself unrecorded.
6. **What a leader can predict next wave, ranked:** (i) land order = the
   order READY notes appear on the board that morning (the FIFO mechanism),
   readable live on the board even though the clone cannot re-read it;
   (ii) not seat, not row age/id, not source group — all three scored at or
   below chance here; (iii) a row whose READY is followed by FIX/re-enqueue
   drops toward the back of its pass (git8 mechanism; the git7
   READY-but-todo anomaly is the shape to watch, unproven here). If the
   board READY order is unavailable, the correct prediction is "unknown",
   not a seat/row-id guess.

## Ranked recipe

Criteria (each scored 1-5, 5 best), stated before scoring:
**C1 predictability** (does it forecast within-wave order) ·
**C2 verdict safety** (5 = order-only, no land/send_back/hold can change) ·
**C3 build cost** (5 = smallest diff, reuse) · **C4 testability** (red-green
in the existing suite / measurable next wave) · **C5 dated evidence** above.

| Rank | Option | C1 | C2 | C3 | C4 | C5 | Total /25 |
|---|---|---|---|---|---|---|---|
| 1 | **A. Stamp `enqueued_at` + snapshot/pass id on queue records (git8 winner, reused), and audit each wave: board READY order vs git land order, tau/inversions per wave** | 5 | 5 | 4 | 5 | 5 | **24** |
| 2 | B. Leader interim rule, no code: predict land order from the morning's READY-note order on the board; treat seat/row-id/source predictions as chance; say "unknown" when READY order is unreadable | 4 | 5 | 5 | 3 | 4 | 21 |
| 3 | E. Predict by row-creation / row-id order | 1 | 5 | 5 | 3 | 2 | 16 |
| 4 | C. Predict FIFO-by-READY from git commit/author times in the clone | 2 | 5 | 5 | 2 | 1 | 15 |
| 5 | D. Predict by seat number | 1 | 5 | 5 | 3 | 1 | 15 |
| 6 | F. Reorder the landing queue by seat, row age, or gain | 1 | 2 | 3 | 2 | 1 | 9 |

Why the losers lose:

- **B** is right today (Finding 6i) but unauditable after the fact: board
  notes are not in the clone, so next wave's leader again cannot score the
  prediction. It is the interim rule until A lands.
- **C** is the tautology trap (Finding 3): author==committer==land on squash
  lands, so the statistic is +1.000 by construction. Refusing C explicitly
  matters because a future audit quoting it would manufacture false FIFO
  proof.
- **D** is refuted at n=25 (tau -0.027) and was already refuted at n=10 by
  the predecessor. Seat is the most visible number without a clock, which
  is why it keeps tempting; visibility is not signal.
- **E** scored below chance (tau -0.193, rho -0.312). Even the weak
  non-significance cuts against E: there is no positive association to
  exploit, and the newest-first / oldest-last face checks point the other
  way.
- **F** was already the predecessor's and git8's lowest option: the queue
  has no seat/gain input, reorder couples verdict-adjacent code to scoring,
  and this wave gives it no support.

**Winner: A, with B as the interim leader rule until it lands.** A is
git8's winner reused a second time, now with wave-scale justification: one
`enqueued_at` stamp (earliest carried across re-create) plus a pass/snapshot
id, so FIFO becomes testable from the queue record alone — the exact
measurement this study could only do on a biased 4-row subset. Expected
effect: every wave's tau vs enqueue order is computable without the board,
a seat-order "prediction" can be scored and killed in one line, and the
author-time tautology (C) becomes unnecessary.

### Winner catch spec (first executable step for the follow-up builder row)

- **File (red first):** `tests/test_landing_queue_order.py` (the file git8's
  spec already names). Red assertions on current wiring, then green:
  1. `enqueue` stamps `enqueued_at`; `list()` order is
     `(enqueued_at, row, branch)` (git8 assertions, reused verbatim).
  2. Each record carries the `pass_id` of the snapshot that first processed
     it; records enqueued after a snapshot do not appear in it.
  3. A re-created/re-enqueued record keeps the earliest `enqueued_at` but a
     fresh `enqueue_seq` — a drop-to-back is visible, not silent.
- **Then wire:** stamp at `superleader/landing_queue.py:371`, carry-forward
  where records are re-created, snapshot id at
  `superleader/landing_process.py:983`.
- **Wave audit (leader check, no new tool):** after each wave, compute tau
  of land order vs `enqueued_at` order and vs seat order from the queue
  file + `git log --first-parent main`; report both. A fails (red) if a
  wave's tau vs enqueue order < +0.8 with no re-enqueue explaining the
  discordant pairs. Seat tau is the standing falsifier: if a future wave
  lands seat-monotone (tau > +0.5), the mechanism changed — say so, do not
  quietly adopt seat order.
- **Check:** `python3 -m pytest tests/test_landing_queue_order.py -q` red
  before, green after; then full `python3 -m pytest -q`.

## Honest negatives

- Board notes (READY/LANDED per row) are not in this clone; the hub window,
  the zero-open seat list, and the four READY-subset times are brief-sourced.
  If the brief's seat list were not exactly the landed set, E1's
  identification weakens to count+proximity only — but the git-side
  statistics (E2/E3) stand regardless of which hub label the wave carries.
- The ledger/reader sequence for the 02:16 wave named in sibling allocations
  is not in this clone and was not available to this row; land order here is
  the git first-parent sequence, measured, not relayed. If hub-note order
  differs from git order for some rows (sweep posting, Finding 4), those
  rows' hub ranks are unknown — no hub-rank statistic is claimed.
- FIFO-by-READY remains unproven at wave scale: E4 is n=4, selected by
  other briefs, and includes the anomalous git7 row. Finding 3 rests on the
  code mechanism plus that subset, and says so. Option A's whole purpose is
  to replace this with a record-based test.
- Row-creation decoding assumes the `t_YYMMDDHHMMSS` id prefix encodes the
  creation second (validated by face checks: all 25 decode to
  2026-12-10/11 times before their land times, and the predecessor used the
  same proxy). If the prefix is not a timestamp, E3's row-id row falls, and
  the seat row (Finding 1) — the brief's actual "id order" question for
  seats — is unaffected.
- p-values are normal approximations at n=25, stated to calibrate "no
  signal" vs "reverse"; no conclusion rests on significance alone.

## Check

- Brief CHECK (must be >= 5):
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/lander-id-order-1210.md`
- Freshness (must exit 0, no STALE line):
  `python3 tools/study_freshness_check.py studies/lander-id-order-1210.md`
- Full suite (this row changes no code):
  `python3 -m pytest -q`
- Only the carrier changed: `git status --short` shows only
  `tests/test_lander_id_order_1210.py` added; the harness `opencode.json`
  edit is reverted, not committed. The grep/freshness checks above are
  measured on this text temp-applied to the studies path (see the carrier's
  READY note).

## READY note (for row t_2612110222166a1850)

Branch `burst/t_2612110222166a1850`, tip sha from `git rev-parse HEAD` after
commit. CHECK outputs measured on this text temp-applied to the studies path
before the patch was carried by test: brief grep dated lines at least 5
(measured 49 before this note), freshness exit 0 with no STALE line, and the
carrying test passes with the landed-file pin xfailed (XPASS(strict) is the
patch-landed signal). This branch changes only the carrying test file; the
lead writes STUDY_TEXT verbatim to the allocated studies path (Scope note).

## FILES

studies/lander-id-order-1210.md (new)

'''
# --- END studies/lander-id-order-1210.md (READY-PATCH) ---


def test_embedded_study_passes_brief_check_shape():
    dated = [ln for ln in STUDY_TEXT.splitlines()
             if re.search(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", ln)]
    assert len(dated) >= 5, len(dated)


def test_sources_table_has_at_least_five_dated_rows():
    section = STUDY_TEXT.split("\n## Sources\n", 1)[1].split("\n## ", 1)[0]
    assert len(re.findall(r"2026-12-[0-9]{2}", section)) >= 5


def test_study_note_five_parts_present():
    for part in ("ASKS:", "BEST:", "DATA:", "PLAN:", "DONE-10/10:"):
        assert part in STUDY_TEXT, part


def _tau_rho(values):
    conc = disc = 0
    n = len(values)
    for i in range(n):
        for j in range(i + 1, n):
            conc += values[j] > values[i]
            disc += values[j] < values[i]
    order = sorted(range(n), key=lambda k: values[k])
    ranks = [0] * n
    for r, k in enumerate(order):
        ranks[k] = r + 1
    pos = list(range(1, n + 1))
    mp = sum(pos) / n
    mr = sum(ranks) / n
    num = sum((p - mp) * (r - mr) for p, r in zip(pos, ranks))
    den = (sum((p - mp) ** 2 for p in pos)
           * sum((r - mr) ** 2 for r in ranks)) ** 0.5
    return conc, disc, (conc - disc) / (conc + disc), num / den


def test_rank_correlations_recomputed():
    # Land order of the 02:11:44-02:14:28Z git cluster (first-parent replay,
    # recomputed at HEAD a7b087c); creation times decoded from row-id prefixes.
    seats = [1, 23, 26, 19, 10, 28, 43, 9, 33, 29, 16, 39, 21,
             17, 5, 4, 13, 31, 6, 8, 41, 18, 50, 12, 11]
    created = ["2026-12-11T00:53:37", "2026-12-10T23:57:22", "2026-12-10T23:57:26",
               "2026-12-10T23:57:19", "2026-12-10T23:57:13", "2026-12-10T23:42:33",
               "2026-12-10T23:57:33", "2026-12-11T00:12:32", "2026-12-10T20:47:39",
               "2026-12-10T23:57:29", "2026-12-10T23:57:14", "2026-12-10T20:47:54",
               "2026-12-10T21:19:17", "2026-12-10T23:57:16", "2026-12-11T00:12:30",
               "2026-12-11T00:12:29", "2026-12-10T20:47:15", "2026-12-10T21:19:45",
               "2026-12-10T21:24:48", "2026-12-10T21:24:49", "2026-12-10T23:57:31",
               "2026-12-10T23:57:17", "2026-12-10T23:57:36", "2026-12-10T20:47:13",
               "2026-12-10T23:42:26"]
    assert len(seats) == len(created) == 25
    sc, sd, stau, srho = _tau_rho(seats)
    assert (sc, sd) == (146, 154) and round(stau, 3) == -0.027 and round(srho, 3) == -0.043
    stamps = [datetime.strptime(s, "%Y-%m-%dT%H:%M:%S").replace(
        tzinfo=timezone.utc).timestamp() for s in created]
    cc, cd, ctau, crho = _tau_rho(stamps)
    assert (cc, cd) == (121, 179) and round(ctau, 3) == -0.193 and round(crho, 3) == -0.312
    assert "-0.027" in STUDY_TEXT and "-0.193" in STUDY_TEXT


def test_gap_anchors_recomputed():
    gaps = [4, 8, 3, 6, 5, 4, 5, 9, 9, 6, 8, 4,
            8, 12, 6, 8, 6, 7, 5, 7, 8, 9, 9, 8]
    assert len(gaps) == 24 and sum(gaps) == 164
    assert statistics.median(gaps) == 7.0
    assert "4,8,3,6,5,4,5,9,9,6,8,4,8,12,6,8,6,7,5,7,8,9,9,8" in STUDY_TEXT


def test_ranked_recipe_first_is_do_first():
    assert "## Ranked recipe" in STUDY_TEXT
    assert "**Winner: A, with B as the interim leader rule until it lands.**" in STUDY_TEXT
    for total in ("**24**", "| 21 |", "| 16 |", "| 15 |", "| 9 |"):
        assert total in STUDY_TEXT, total


def test_files_of_brief_root_cause_measured():
    assert files_of("## FILES\nOne file per seat as allocated above.\n") == ["One"]
    assert files_of("## FILES\n- git33: studies/lander-id-order-1210.md\n") == ["git33"]
    assert files_of("## FILES\nstudies/lander-id-order-1210.md (new)\n") == [
        "studies/lander-id-order-1210.md"]
    assert "## FILES\n\nstudies/lander-id-order-1210.md (new)" in STUDY_TEXT


def test_no_leak_literal_in_embedded_study():
    at = chr(64)
    email_re = re.compile(r"[A-Za-z0-9][A-Za-z0-9._%+-]*" + at + r"[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
    home_re = re.compile(r"/(?:" + "ho" + "me" + r"|" + "us" + "ers" + r")/")
    assert not email_re.search(STUDY_TEXT)
    assert not home_re.search(STUDY_TEXT)


@xfail_patch
def test_landed_study_file_matches_embedded_text():
    assert os.path.isfile(STUDY_PATH), STUDY_PATH
    with open(STUDY_PATH, encoding="utf-8") as fh:
        assert fh.read() == STUDY_TEXT
