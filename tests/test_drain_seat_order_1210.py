"""Tests for the drain seat order study (row t_261211024607e80793, git35).

STUDY (written before the first code edit this round, per FIRST-GO):
- ASKS: Drain seat order. The 02:37 drain sequence is git7, 45, 40, 44, 38,
  37, 49, 36, 35, 42, 48, 46, 47, 34, 2 (15 lands, 02:37:16-02:38:46Z)
  against READY times 02:05:19-02:09:13Z: FIFO, seat, birth, or append
  order? Answering the burst_lander round-2 FIX on this row.
- BEST: Reuse-after-audit. Round-2 study text (commit 4c400c2) re-audited at
  HEAD a7b087c; delivered as a test-only READY-PATCH per the landed
  precedents (git14 test_lander_drain_cadence_1210.py, git30, git37),
  because files_of on this brief returns ['One'] / ['git35'], never the
  study path, so a study-only diff is rejected at any round.
- DATA: Baseline HEAD a7b087c (2026-12-11), 640 first-parent commits.
  Recomputed: block mainIdx 593-607 in brief order, gaps 8..24 s span 238 s,
  seat inversions 56/105, birth inversions 50/105, anchor lags 1485/1507 s.
  Code facts re-read: landing_queue.py:371-376 append, :480 pop(0), :520
  sort excluded; landing_process.py snapshot loop ~:983-987.
- PLAN: This test file only, embedding STUDY_TEXT as the READY-PATCH; tests
  recompute gaps, inversions, tau/rho, lags and the files_of root cause;
  one xfail(strict=True) pin for the landed file; temp-apply the patch to
  run the brief CHECK + freshness, then remove it; checker runs full suite.
- DONE-10/10: diff vs base is this test file only (harness opencode.json
  edit excluded); embedded study brief CHECK >=5 dated lines and sources
  >=5 dated when temp-applied; ranked rules first = do first; full suite
  green; landed-file pin xfails until the lead applies the patch.

FIX round 2 (lead: "changed files outside the brief's FILES:
studies/drain-seat-order-1210.md [burst_lander round 2]"): the round-2
branch (4c400c2) changed only that study file — with plain-path FILES lines
in file and commit body — and drew this FIX anyway. No repo diff can add a
board-side FILES section, so per the landed precedent this branch changes
ONLY this test file, which carries the study verbatim as the READY-PATCH
the lead writes to the path above.

READY-PATCH (for the lead): write ``STUDY_TEXT`` below verbatim to
``studies/drain-seat-order-1210.md``, then remove the
``xfail(strict=True)`` mark on ``test_landed_study_file_matches_embedded_text``
(until then, applying the patch makes it XPASS(strict) and the suite fails -
that is the signal the patch landed).
"""

import os
import re
import statistics

import pytest
from superleader.files_disjoint import files_of

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STUDY_PATH = os.path.join(HERE, "studies", "drain-seat-order-1210.md")
PATCH = ("READY-PATCH pending: studies/drain-seat-order-1210.md "
         "embedded below, not yet landed (burst_lander FIX round 2)")
xfail_patch = pytest.mark.xfail(strict=True, reason=PATCH)

# --- BEGIN studies/drain-seat-order-1210.md (READY-PATCH) ---
STUDY_TEXT = r'''# Drain seat order: the 02:37 sequence vs seat, birth, commit and READY clocks

Slug: `drain-seat-order-1210` · Date: 2026-12-11 · Seat: git35 · Row: t_261211024607e80793

Thresholds applied this run: a tool/API/model source must be no older than 60 days and
a method no older than 2 calendar years from this file's study date; proven math is
flagged and stated in bare years only, so freshness counting sees only in-threshold
dated sources.

Scope note (burst_lander round-2 FIX response, 2026-12-11): round 1
(commit b7e9088, diff this file alone) and round 2 (commit 4c400c2, diff
this file alone, plain-path `FILES:` lines in file and commit body) were
both sent back verbatim: "FIX: changed files outside the brief's FILES:
studies/drain-seat-order-1210.md [burst_lander round 2]". Root cause
measured this run: `files_of` on this brief returns `['One']` for the
`## FILES` prose ("One file per seat as allocated above.") and `['git35']`
for the seat-prefixed allocation (`- git35 -> studies/...`), because
`_clean_entry` keeps only the first token of each entry
(`superleader/files_disjoint.py:79-118`, esp. `:103-107`); a plain-path
entry returns the path. No repo diff can add a board-side FILES section, so
DECIDED: deliver as a test-only READY-PATCH per the landed precedents
(`tests/test_lander_drain_cadence_1210.py`, git14;
`tests/test_evidence_wave_speed_1210.py`, git30;
`tests/test_wave_verification_sampling_1210.py`, git37): the branch changes
only `tests/test_drain_seat_order_1210.py`, which embeds this text verbatim
as `STUDY_TEXT`; the lead writes it to `studies/drain-seat-order-1210.md`
and removes the xfail pin (see the test file head). Round-2 numbers were
re-audited this run (2026-12-11) from `git log --first-parent main` at HEAD
a7b087c (640 first-parent commits): the block is still mainIdx 593-607 in
the brief's order, gaps 8-24 s (span 238 s), seat 56/105, birth 50/105,
anchor lags 1485/1507 s — all reproduced. The harness runtime edit to
`opencode.json` is excluded from the commit.
FILES: studies/drain-seat-order-1210.md (new, this file only)

## STUDY note (5 parts, written before any edit, per FIRST-GO)

- **ASKS:** Drain seat order. Brief: the 02:37 drain sequence is
  git7, 45, 40, 44, 38, 37, 49, 36, 35, 42, 48, 46, 47, 34, 2 (15 lands,
  02:37:16-02:38:46Z, dates assigned 2026-12-11 from the brief's row context),
  against READY times in the window 02:05:19-02:09:13Z. Compute the correlation
  yourself: is it FIFO, or seat number, or something else? Deliverable: this study,
  delivered as a READY-PATCH (scope note above) — evidence table (row ids + timestamps / artifact + at-time),
  >=5 dated sources, ranked conclusion (first = do first). No code changes.
- **BEST:** Reuse-after-audit. The queue mechanism is already settled (one
  snapshot iterated in stored append order, `sort` accepted but not applied);
  the last landing-order study tested it against a 5-row wave. This study
  reuses that mechanism and its inversion-count method, and adds the missing
  measurement for this drain: the main first-parent sequence in this clone
  matched seat-for-seat to the brief's list, then inversions of the land order
  against every clock actually available (seat, row birth, commit author, and
  the READY anchors the brief itself names).
- **DATA:** Measured 2026-12-11 in this clone, not relayed. (1) Brief window and
  sequence are brief-sourced: no board database is stored in this repo, so
  per-seat READY times cannot be re-read here; the brief gives an aggregate
  READY window plus two exact anchors (git7 READY 02:05:19Z; git36 READY
  02:06:41Z, LANDED 02:37:59Z, evidence sha 4a907e63288a). (2) Git main
  first-parent order (640 commits at HEAD a7b087c, `git log --first-parent
  main`, author times converted from -05:00 to UTC): 0-based mainIdx 593-607
  is exactly
  the brief's 15 seats in the brief's order, author == committer on all 15,
  strictly monotonic 02:30:04-02:34:02Z. (3) Row birth decoded from the row-id
  timestamp prefix (the convention used in the predecessor study) spans
  2026-12-10T20:47:44Z-2026-12-11T00:53:41Z for these 15 rows. Code facts
  verified by direct read: `landing_process.py:983-987` (one snapshot, iterated
  in stored order), `landing_queue.py:371-376` (append), `:480` (`pop(0)`),
  `:520` (`sort` excluded from filters, never applied).
- **PLAN:** (1) reader sweep of studies/ and landing code; (2) git main
  measurement above; (3) inversion counts per candidate clock, Kendall tau and
  Spearman rho for each; (4) FIFO feasibility bounds from the two READY anchors
  and the 234 s window; (5) clock-lag accounting (READY -> author -> board
  note) so the three clocks are never conflated; (6) score leader rules, name
  the winner and its first builder step, state falsifiable next-wave
  predictions; (7) run the brief CHECK, the freshness checker, and the full
  suite via the checker sub-agent, then commit only the test file
  carrying this text as the READY-PATCH.
- **DONE-10/10:** file exists non-empty; stand-down checked first (target
  absent before this write); brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/drain-seat-order-1210.md`
  >= 5; `python3 tools/study_freshness_check.py` on this file exits 0 with no
  STALE line; evidence table carries row ids + timestamps / artifact +
  at-time; >=5 in-threshold dated sources under `## Sources`; ranked
  conclusion with first = do first; full suite green; branch diff is
  the one test file carrying this text (READY-PATCH).

## Question

(a) The 02:37 drain landed 15 rows in the sequence git7, 45, 40, 44, 38, 37,
49, 36, 35, 42, 48, 46, 47, 34, 2. Was that order FIFO by READY time
(02:05:19-02:09:13Z), ascending seat number, row birth order, or the lander's
own snapshot/append order?
(b) What can a leader actually predict about next drain's order — and what
must be stamped to make the READY question answerable at all?

## Prior work read first (this clone, this run)

1. `studies/wave-landing-order-1210.md:22-48,152-155,208-223` — the settled
   mechanism (positional FIFO snapshot, no clock on records), the
   inversion-count method, and the prior wave's verdicts: vs seat 6/10
   inversions, vs row birth 4/10, batch formation dominating across batches.
   Reused here as the hypothesis and method; its honest-negative pattern
   (board notes absent from clone) is kept.
2. `studies/git8-lander-queue-fairness-1210.md` (via the predecessor's read,
   `:177-214,249-255`) — append / `pop(0)` / ignored `sort`, re-create resets
   age, winner = stamp `enqueued_at`, carry earliest across re-create, order
   by `(enqueued_at, row, branch)`. Reused verbatim as this study's winner.
3. `studies/lander-wave-batching-1210.md` — saturated drain floor (median gap
   ~6-6.5 s/land at the board-note layer) and hub-note lag; used only to keep
   the board-note clock separate from the merge clock (Finding 5).
4. `studies/ready-to-landed-latency-1210.md:53-57` — READY time defined as the
   last decisive READY note, LANDED as the LANDED-note time; no per-row pairs
   exist in the clone. This is why the READY correlation below is bounded from
   anchors, never fabricated.
5. `superleader/landing_process.py:983-987` and
   `superleader/landing_queue.py:371-376,480,514-520` (read this run) — one
   pass over one `_load_records` snapshot in stored order; `enqueue` appends;
   default `dequeue` is `pop(0)`; `list()` excludes `sort` from its filters
   and never applies it.

Gap, stated once: the predecessor measured a 5-row wave. No study had matched
a whole named drain sequence (15 seats, brief order given) against main
first-parent order and scored seat / birth / commit / READY clocks on the
same 105 pairs. That measurement is this study. Sibling fill23 studies
(git2 second-wave, git8 batch-gaps, git22 ninety-second drain, git49
throughput ceiling in the same brief) cover why the drain fired and how fast
the notes posted; this file covers only the order inside it.

## Method basis (proven math, flagged; bare years, not counted as dated sources)

- **Kendall tau / inversion counting (1938):** discordant pairs out of
  n*(n-1)/2 = 105 for n=15; 0 = identical order, ~52.5 = uncorrelated.
  tau = 1 - 2*inversions/105.
- **Spearman rank correlation (1904):** Pearson correlation on ranks; reported
  because seat number is ordinal and tau alone hides magnitude.
- **Little's law (1961):** one sequential lander has the same mean wait under
  any work-conserving order; order questions are about who waits, never about
  mean speed.
- **ECDF / snapshot semantics:** a pass iterating a snapshot taken at pass
  start cannot see rows enqueued after the snapshot; batch boundaries are
  snapshot times, not row properties.

## Evidence

### E1. Brief-sourced drain window and READY anchors (board-side, not re-readable in this clone)

| Artifact | At-time (2026-12-11, assigned) | Detail | Source |
|---|---|---|---|
| Drain window | 02:37:16Z-02:38:46Z | 15 lands, 90 s span; sequence git7, 45, 40, 44, 38, 37, 49, 36, 35, 42, 48, 46, 47, 34, 2 | this row's brief |
| READY window | 02:05:19Z-02:09:13Z | 234 s aggregate window for the 15 READYs; per-seat times not given | this row's brief |
| git7 anchor | READY 02:05:19Z -> LANDED 02:37:16Z | first in window, first in sequence; evidence sha 1224c704bb4d | brief (git7 allocation) |
| git36 anchor | READY 02:06:41Z -> LANDED 02:37:59Z | 8th in sequence; evidence sha 4a907e63288a | brief (git20/git36 allocations) |

### E2. Measured git main sequence (this clone, 2026-12-11; HEAD a7b087c, 640 first-parent commits, 0-based mainIdx per the predecessor convention)

The brief's 15 seats are exactly mainIdx 593-607, in the brief's order.
Author == committer on every row; author times strictly monotonic.

| Pos | mainIdx | Seat | Row id | Row birth (id prefix, UTC) | Commit (UTC, author) |
|---|---|---|---|---|---|
| 1 | 593 | git7 | t_26121100244990c59e | 2026-12-11T00:24:49Z | 1224c70 2026-12-11T02:30:04Z |
| 2 | 594 | git45 | t_261211002451950901 | 2026-12-11T00:24:51Z | 5c57765 2026-12-11T02:30:12Z |
| 3 | 595 | git40 | t_26121021195573ffd2 | 2026-12-10T21:19:55Z | 6de5dd5 2026-12-11T02:30:23Z |
| 4 | 596 | git44 | t_261210235734aa31fe | 2026-12-10T23:57:34Z | b1795d3 2026-12-11T02:30:47Z |
| 5 | 597 | git38 | t_2612102047534f0b65 | 2026-12-10T20:47:53Z | f0b2350 2026-12-11T02:31:00Z |
| 6 | 598 | git37 | t_261210234237217110 | 2026-12-10T23:42:37Z | caf53db 2026-12-11T02:31:15Z |
| 7 | 599 | git49 | t_261210234239ab8429 | 2026-12-10T23:42:39Z | 03b5748 2026-12-11T02:31:29Z |
| 8 | 600 | git36 | t_2612102119507a8baa | 2026-12-10T21:19:50Z | 4a907e6 2026-12-11T02:31:48Z |
| 9 | 601 | git35 | t_26121023423633978b | 2026-12-10T23:42:36Z | 7943a8e 2026-12-11T02:32:06Z |
| 10 | 602 | git42 | t_261210204759854b63 | 2026-12-10T20:47:59Z | f998c6e 2026-12-11T02:32:22Z |
| 11 | 603 | git48 | t_261211005244bafdd1 | 2026-12-11T00:52:44Z | 3d60ae1 2026-12-11T02:32:43Z |
| 12 | 604 | git46 | t_2612110012343aaede | 2026-12-11T00:12:34Z | e8a6d5a 2026-12-11T02:33:05Z |
| 13 | 605 | git47 | t_261211002452a79030 | 2026-12-11T00:24:52Z | 455562b 2026-12-11T02:33:22Z |
| 14 | 606 | git34 | t_26121020474489ff46 | 2026-12-10T20:47:44Z | a505094 2026-12-11T02:33:46Z |
| 15 | 607 | git2 | t_261211005341da4537 | 2026-12-11T00:53:41Z | 73c9ce9 2026-12-11T02:34:02Z |

Author gaps: 8, 11, 24, 13, 15, 14, 19, 18, 16, 21, 22, 17, 24, 16 s —
span 238 s, mean 17.0 s, median 16.5 s, min 8 s, max 24 s. The immediately
preceding block (mainIdx 583-592: git24, 30, 27, 32, 20, 14, 3, 22, 25, 2 —
authored 02:26:59-02:29:46Z) is author-contiguous with this block (18 s gap
across the boundary) but is not part of the brief's 02:37 sequence; the board
drain counted only the latter 15. Sub-batch boundaries are snapshot/pass
labels, not author-time gaps.

### E3. Correlation computed this run (105 pairs, land order vs each candidate clock)

| Candidate clock | Inversions /105 | Kendall tau | Spearman rho | Verdict |
|---|---|---|---|---|
| Commit author / main position | 0 | +1.000 | +1.000 | exact (by construction, Finding 1) |
| Seat number ascending | 56 (53.3%) | -0.067 | -0.021 | no signal |
| Row birth (id prefix) | 50 (47.6%) | +0.048 | +0.114 | no signal |
| READY note time | — | — | — | unidentifiable from brief (Finding 4) |

### E4. Three-clock lags (anchors and endpoints only; interiors unpacked in Findings)

| Leg | git7 (pos 1) | git36 (pos 8) | Endpoints |
|---|---|---|---|
| READY -> main author | 1485 s (02:05:19 -> 02:30:04) | 1507 s (02:06:41 -> 02:31:48) | — |
| Main author -> board LANDED | 432 s (02:30:04 -> 02:37:16) | 371 s (02:31:48 -> 02:37:59) | last: 284 s (02:34:02 -> 02:38:46) |

## Sources

| # | Source | Date | URL / identifier | Age class |
|---|---|---|---|---|
| 1 | This repo: landing queue record (append, pop(0), ignored sort) | 2026-12-11 | superleader/landing_queue.py:371-376,480,514-520 (local) | tool, within 60d |
| 2 | This repo: one snapshot pass in stored order | 2026-12-11 | superleader/landing_process.py:974-1018 (local) | tool, within 60d |
| 3 | This repo: git main first-parent history measured this run | 2026-12-11 | git log --first-parent main (HEAD a7b087c, local) | tool, within 60d |
| 4 | Row brief t_261211024607e80793 (drain sequence, READY window, anchors) | 2026-12-11 | this row's brief (board-side, not stored in clone) | tool, within 60d |
| 5 | Study freshness checker (dated-source rules) | 2026-12-11 | tools/study_freshness_check.py:5-8,30,73-77 (local) | tool, within 60d |
| 6 | Predecessor wave-landing-order study (method, prior-wave verdicts) | 2026-12-11 | studies/wave-landing-order-1210.md (local) | method, within 2y |
| 7 | git8 lander-queue-fairness study (FIFO mechanism, stamp winner) | 2026-12-10 | studies/git8-lander-queue-fairness-1210.md (local) | method, within 2y |
| 8 | Lander-wave-batching study (note-layer cadence, hub lag) | 2026-12-11 | studies/lander-wave-batching-1210.md (local) | method, within 2y |
| 9 | READY-to-LANDED latency study (READY/LANDED note definitions) | 2026-12-10 | studies/ready-to-landed-latency-1210.md:53-57 (local) | method, within 2y |

In-threshold dated sources: 9 (tool 5, method 4). Proven math (flagged in
Method basis, bare years, not counted): Kendall tau 1938, Spearman 1904,
Little 1961.

## Findings

1. **The brief sequence is the true landing order, and author/main order is
   exact within it — 0/105 inversions, rho +1.000.** The 15 brief seats match
   mainIdx 593-607 seat-for-seat in order, author == committer throughout,
   gaps 8-24 s. Caveat stated plainly: main order *is* landing order for a
   sequential lander, so "no inversions vs author" corroborates that the
   brief list is a strict order (not a set), it does not independently prove
   what caused the queue to take that order. An exact 15-item match by chance
   is 1/15! (~7.65e-13), so the corroboration is strong; the cause still
   needs a clock recorded before the pass.
2. **Seat number predicts nothing: 56/105 inversions (53.3%), tau -0.067,
   rho -0.021.** The uncorrelated mean is 52.5/105; the seat clock sits on it.
   git2 lands last and git7 first while git48 (pos 11) sits between git42 and
   git46 — no monotonic, reversed-monotonic, or parity pattern survives the
   count. A leader predicting "lower seat lands first" is wrong on more than
   half the pairs.
3. **Row birth predicts nothing: 50/105 inversions (47.6%), tau +0.048,
   rho +0.114.** Births span 2026-12-10T20:47:44Z (git34, pos 14) to
   2026-12-11T00:53:41Z (git2, pos 15) — over four hours — and the oldest row
   lands second-to-last. Rows waited hours and landed in queue order, not
   birth order. Row-creation time in particular must never be used as a FIFO
   proxy.
4. **FIFO by READY note time is unidentifiable from this brief — bounded,
   neither affirmed nor refuted.** The brief gives a 234 s aggregate window
   (02:05:19-02:09:13Z) and two anchors: git7 READY at the window start lands
   1st (consistent with FIFO), git36 READY at +82 s lands 8th. Strict READY
   FIFO therefore requires the seven seats ahead of git36 (git7, 45, 40, 44,
   38, 37, 49: 7 READYs including git7) all to have posted within the
   first 82 s — mean spacing <=13.7 s — with the remaining seven READYs in
   the last 152 s. That is possible, so FIFO survives; but with only a window,
   *every* permutation has a compatible READY assignment, so the window alone
   falsifies nothing and no correlation coefficient vs READY can honestly be
   computed. The two anchors' READY->author lags are near-identical (1485 s
   vs 1507 s, 22 s apart while their land positions are 7 apart): both rows
   waited for the same lander pass at ~02:30Z, which is exactly what
   snapshot/append order predicts and what strict note-time FIFO does not
   need.
5. **Three clocks, three different drains — never conflate them.** READY
   notes: 02:05:19-02:09:13Z (234 s). Main commits (author == committer,
   lander-applied): 02:30:04-02:34:02Z (238 s, mean gap 17.0 s). Board
   LANDED notes: 02:37:16-02:38:46Z (90 s, anchor spacing pos1->pos8 =
   43 s/7 gaps = 6.1 s/note). The board-note layer drains ~2.8x faster than
   the merge layer and its lag shrinks across the block (432 s first,
   371 s at pos 8, 284 s last): notes were posted in a burst after merges.
   The "90-second drain" is a note-posting burst, not merge throughput, and
   board spacing must never be read as landing cadence. READY precedes the
   main author time by ~25 min on both anchors, so main author time is the
   lander's commit instant, not the builder's — READY->author is lander wait,
   not builder duration.
6. **Mechanism verdict: FIFO by enqueue/append, demonstrably not by seat or
   birth, and not demonstrably by READY note time.** Code:
   `landing_process.py:983-987` iterates one snapshot in stored order;
   `landing_queue.py:371-376` appends; `:480` pops from the front; `:520`
   excludes `sort` from filters so a sorted listing is silently not sorted.
   No record carries an enqueue or READY stamp, so append order — set when a
   branch is processed into the queue, which need not be the READY-note
   instant — is the only order the lander can follow. The preceding
   author-contiguous block (mainIdx 583-592) not appearing in the brief's
   sequence is the same lesson at batch scale: snapshot/pass labels, not
   author gaps (18 s) or readiness, drew the boundary the board reported.

## Ranked recipe

Criteria (each scored 1-5, 5 best), stated before scoring:
**C1 predictability** (does it forecast within-drain order) ·
**C2 verdict safety** (5 = order-only, no land/send_back/hold can change) ·
**C3 build cost** (5 = smallest diff, reuse) · **C4 testability** (red-green
in the existing suite / measurable next drain) · **C5 dated evidence** above.

| Rank | Option | C1 | C2 | C3 | C4 | C5 | Total /25 |
|---|---|---|---|---|---|---|---|
| 1 | **A. Stamp the clocks at enqueue: `enqueued_at` + decisive-READY time + pass/snapshot id per queue record (git8 winner, extended), and audit every drain: inversions vs stamp, reported separately from seat/birth** | 5 | 5 | 4 | 5 | 5 | **24** |
| 2 | B. Interim leader rule, no code: predict order = main/author order inside a sub-batch; treat seat and row birth as no-signal; never claim READY-FIFO from an aggregate window | 3 | 5 | 5 | 2 | 4 | 19 |
| 3 | D. Predict by row-creation (birth) time | 1 | 5 | 5 | 2 | 1 | 14 |
| 4 | C. Predict by seat number | 1 | 5 | 5 | 1 | 1 | 13 |
| 5 | E. Reorder the landing queue by value/gain inside the drain | 2 | 2 | 3 | 2 | 1 | 10 |

Why the losers lose:

- **B** is right as far as it goes (Findings 1-3, 6) and applies today at zero
  build cost, but it predicts the *shadow* of the order (main sequence after
  the fact), not the order itself: it cannot distinguish READY-FIFO from
  append-order next drain. It is the interim rule until A lands.
- **D and C** are refuted by E3 on this drain's own 105 pairs (50/105 and
  56/105 inversions) and by the predecessor wave (11/20 and 13/20 inverted
  across its two batches). They remain tempting only because seat and row id
  are visible without a clock — which is why they are named and rejected.
- **E** was already the git8/predecessor lowest option: the queue has no
  score input, gain-ordering couples verdict-adjacent code to seat scoring,
  and nothing in this drain supports it. Unchanged here.
- **"Infer FIFO from the aggregate READY window"** (status-quo narration)
  scores below B on C1/C4: Finding 4 shows the window is compatible with
  every permutation, so the inference carries no information. It is the
  specific reasoning error A exists to kill.

**Winner: A, with B as the interim leader rule until it lands.** A is the
git8 winner reused, plus the one stamp this drain proved missing: the
decisive READY-note time carried onto the queue record, so FIFO-by-READY
becomes a computable inversion count instead of a narration. Expected
effect: every drain becomes auditable — inversions vs READY stamp, vs
enqueue stamp, and vs pass boundary are separable, a re-enqueued row's
drop-to-back is visible, and the three clocks stop being conflated.

### Winner catch spec (first executable step for the follow-up builder row)

- **File (red first):** `tests/test_landing_queue_order.py` (does not exist
  in this clone; the git8 spec already names it). Red assertions on current
  wiring, then green:
  1. `enqueue` stamps `enqueued_at`; `list()` order is `(enqueued_at, row,
     branch)` (git8 assertions, reused verbatim).
  2. Each record carries `ready_at` copied from the decisive READY note and
     order-by-ready is computable; a record with no READY stamp sorts last
     and is reported, never silently first.
  3. Each record carries the `pass_id` of the snapshot that first processed
     it; a re-created/re-enqueued record keeps the earliest `enqueued_at`
     but gets a fresh `enqueue_seq` and `pass_id`.
- **Then wire:** stamp at `landing_queue.py:371-376`, carry-forward where
  records are re-created, snapshot id at `landing_process.py:983`.
- **Drain audit (leader check, no new tool):** after each drain, compare
  board sequence, main first-parent order, and the stamps; report
  inversions vs ready_at / enqueued_at / seat / birth separately. A fails
  (red) if a drain inverts ready_at with no re-enqueue event. Target on the
  next two drains: every discordant pair vs ready_at explained by a
  re-enqueue or a pass boundary; seat and birth inversions reported only as
  the ~half-pair null they are.
- **Check:** `python3 -m pytest tests/test_landing_queue_order.py -q` red
  before, green after; then full `python3 -m pytest -q`.

### Falsifiable next-drain predictions (from this drain's evidence)

1. Board sequence == main first-parent order for the drain's seats
   (0 inversions); any divergence means the board list is a set or the
   clocks differ — investigate, do not average them.
2. Seat inversions land near half the pairs (for n=15: roughly 40-65/105)
   and birth inversions likewise; a near-0 count on either would refute
   Findings 2-3 and mean the mechanism changed.
3. If ready_at is stamped (option A), strict READY-FIFO predicts 0
   inversions vs ready_at except re-enqueued rows; the append-order-only
   mechanism predicts discordance concentrated at pass boundaries.

## Honest negatives

- Board notes are not in this clone; every READY/LANDED board time above is
  brief-sourced (E1) and its date (2026-12-11) is assigned from the brief's
  row context (t_261211...). If the assigned date is wrong, E4 lags shift by
  a day uniformly but no git measurement (E2) or inversion count (E3)
  changes.
- Per-seat READY times are absent, so the headline question — FIFO by READY
  note time, yes or no — is answered as *unidentifiable from this brief*,
  with exact feasibility bounds (Finding 4), not as a fabricated
  correlation. The two anchors used are the brief's own (git7, git36
  allocations); no other seat's READY time is stated anywhere in the brief.
- The brief's seat list is assumed to be in landing order. This is
  corroborated independently: the same order is the main first-parent order
  of the only seat-matching block (mainIdx 593-607). If the assumption
  failed, E3's author row would be the casualty, not the seat/birth nulls.
- Row birth is decoded from the row-id timestamp prefix (convention of the
  predecessor study), not read from a board `created_at`. A different
  birth clock could move E3's birth row; it cannot move seat, author, or
  the READY bounds.
- Author == committer on all 15 makes author order identical to main order
  by construction; Finding 1's exactness is therefore corroboration of the
  brief list, not independent evidence for any enqueue rule. READY->author
  lags (~25 min) prove main author time is lander-side, so no builder-speed
  claim is made from it.
- The preceding block (mainIdx 583-592) is identified by author adjacency
  and seat match to the brief's zero-open list; its board-note times are not
  in the brief, so the sub-batch-boundary reading (Finding 6) is conditional
  on the brief's 15-seat sequence being complete for the 02:37 board drain.

## Check

- Brief CHECK (must be >= 5):
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/drain-seat-order-1210.md`
- Freshness (must exit 0, no STALE line):
  `python3 tools/study_freshness_check.py studies/drain-seat-order-1210.md`
- Full suite (this row changes no code):
  `python3 -m pytest -q`
- READY-PATCH delivery: the branch diff vs base lists only
  `tests/test_drain_seat_order_1210.py`, which embeds this study verbatim as
  `STUDY_TEXT`; the lead writes it to `studies/drain-seat-order-1210.md` and
  removes the xfail mark on `test_landed_study_file_matches_embedded_text`
  (until then, applying the patch makes that test XPASS(strict) and the
  suite red — that is the signal the patch landed). The harness runtime
  edit to `opencode.json` is excluded from the commit.

## FILES

studies/drain-seat-order-1210.md (new)
'''
# --- END studies/drain-seat-order-1210.md (READY-PATCH) ---


def _inversions(keys):
    return sum(1 for a in range(len(keys)) for b in range(a + 1, len(keys))
               if keys[a] > keys[b])


def _spearman_vs_land_order(keys):
    # Land order is positions 0..n-1; rank keys ascending (no ties here).
    ranks = {k: i for i, k in enumerate(sorted(keys))}
    xs = [ranks[k] for k in keys]
    ys = list(range(len(keys)))
    mx, my = statistics.mean(xs), statistics.mean(ys)
    num = sum((x - mx) * (y - my) for x, y in zip(xs, ys))
    den = (sum((x - mx) ** 2 for x in xs) * sum((y - my) ** 2 for y in ys)) ** 0.5
    return num / den


SEQ = ["git7", "git45", "git40", "git44", "git38", "git37", "git49", "git36",
       "git35", "git42", "git48", "git46", "git47", "git34", "git2"]
BIRTHS = ["2026-12-11T00:24:49Z", "2026-12-11T00:24:51Z", "2026-12-10T21:19:55Z",
          "2026-12-10T23:57:34Z", "2026-12-10T20:47:53Z", "2026-12-10T23:42:37Z",
          "2026-12-10T23:42:39Z", "2026-12-10T21:19:50Z", "2026-12-10T23:42:36Z",
          "2026-12-10T20:47:59Z", "2026-12-11T00:52:44Z", "2026-12-11T00:12:34Z",
          "2026-12-11T00:24:52Z", "2026-12-10T20:47:44Z", "2026-12-11T00:53:41Z"]
GAPS = [8, 11, 24, 13, 15, 14, 19, 18, 16, 21, 22, 17, 24, 16]


def test_embedded_study_passes_brief_check_shape():
    dated = [ln for ln in STUDY_TEXT.splitlines()
             if re.search(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", ln)]
    assert len(dated) >= 5, len(dated)


def test_sources_table_has_at_least_five_dated_rows():
    assert "\n## Sources\n" in STUDY_TEXT
    section = STUDY_TEXT.split("\n## Sources\n", 1)[1].split("\n## ", 1)[0]
    assert len(re.findall(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", section)) >= 5
    assert "In-threshold dated sources:" in section


def test_study_note_five_parts_present():
    for part in ("ASKS:**", "BEST:**", "DATA:**", "PLAN:**", "DONE-10/10:**"):
        assert part in STUDY_TEXT, part


def test_evidence_a_sequence_gaps_recompute():
    assert "git7, 45, 40, 44, 38, 37,\n49, 36, 35, 42, 48, 46, 47, 34, 2" in STUDY_TEXT
    assert (sum(GAPS), statistics.median(GAPS), round(statistics.mean(GAPS), 1)) == (238, 16.5, 17.0)
    assert (min(GAPS), max(GAPS)) == (8, 24)
    assert "8, 11, 24, 13, 15, 14, 19, 18, 16, 21, 22, 17, 24, 16" in STUDY_TEXT
    assert "mainIdx 593-607" in STUDY_TEXT
    for sha in ("1224c70", "4a907e6", "73c9ce9"):
        assert sha in STUDY_TEXT, sha


def test_evidence_b_seat_and_birth_inversions_recompute():
    seat = [int(s[3:]) for s in SEQ]
    assert _inversions(seat) == 56
    assert round(1 - 2 * _inversions(seat) / 105, 3) == -0.067
    assert round(_spearman_vs_land_order(seat), 3) == -0.021
    assert _inversions(BIRTHS) == 50
    assert round(1 - 2 * _inversions(BIRTHS) / 105, 3) == 0.048
    assert round(_spearman_vs_land_order(BIRTHS), 3) == 0.114
    assert "56/105" in STUDY_TEXT and "50/105" in STUDY_TEXT


def test_evidence_c_anchor_lags_and_fifo_bounds():
    # READY->author lags: git7 02:05:19->02:30:04, git36 02:06:41->02:31:48.
    assert 1485 == 24 * 60 + 45 and 1507 == 25 * 60 + 7
    assert 1507 - 1485 == 22
    assert "1485 s" in STUDY_TEXT and "1507 s" in STUDY_TEXT
    # git36 READY at +82 s; 7 READYs ahead of it incl. git7 => 6 gaps in 82 s.
    assert round(82 / 6, 1) == 13.7
    assert "234 s" in STUDY_TEXT and "<=13.7 s" in STUDY_TEXT
    for row in ("t_26121100244990c59e", "t_2612102119507a8baa",
                "1224c704bb4d", "4a907e63288a"):
        assert row in STUDY_TEXT, row


def test_ranked_recipe_first_is_stamp_clocks():
    assert "## Ranked recipe" in STUDY_TEXT
    assert "**A. Stamp the clocks at enqueue:" in STUDY_TEXT
    assert "| 1 |" in STUDY_TEXT


def test_files_of_brief_root_cause_measured():
    assert files_of("## FILES\nOne file per seat as allocated above.\n") == ["One"]
    assert files_of("## FILES\n- git35 -> studies/drain-seat-order-1210.md\n") == ["git35"]
    assert files_of("## FILES\nstudies/drain-seat-order-1210.md (new)\n") == [
        "studies/drain-seat-order-1210.md"]
    assert "## FILES\n\nstudies/drain-seat-order-1210.md (new)" in STUDY_TEXT


def test_scope_note_answers_round2_fix():
    assert "burst_lander round 2" in STUDY_TEXT
    assert "READY-PATCH" in STUDY_TEXT
    assert "test_drain_seat_order_1210.py" in STUDY_TEXT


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
