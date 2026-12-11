"""Tests for the second drain wave queue order study (row t_2612110245452c6780, git2).

STUDY (written before the first code edit this round, per FIRST-GO):
- ASKS: second drain wave queue order - 15 lands hub-noted 02:37:16-02:38:46Z
  after the 02:16 wave; what was left in queue between waves (READY-last 27
  at 02:34:30Z) and why these 15 next; ranked queue-order rules. Answering
  the burst_lander round-1 FIX on this row.
- BEST: reuse-after-audit. The round-1 study text (commit ``eefb0fa``,
  studies file only) is carried over with only: HEAD re-verification at
  ``a7b087c`` (both waves, gap lists, seat/birth inversions 56/105 and
  50/105 identical), a Scope note answering the FIX, source 9 updated to
  the landed sibling tests, and delivery as a test-only READY-PATCH per
  the landed precedent (``tests/test_lander_drain_cadence_1210.py`` git14,
  ``tests/test_evidence_wave_speed_1210.py`` git30).
- DATA: baseline HEAD ``a7b087c`` (2026-12-11). Measured root cause of
  the FIX (2026-12-11): ``files_of`` on this brief's FILES prose returns
  ``['One']`` and on the seat-prefixed allocation ``['git2']``
  (``superleader/files_disjoint.py`` first-token cleaning), never the
  path; a standalone ``## FILES`` path entry returns the path. Git-clock
  replay re-verified 2026-12-11: wave A 02:11:44-02:14:28Z (25, span 164s,
  median gap 7.0s); landless gap 751s; wave B 02:26:59-02:34:02Z (25, span
  423s, median 17.5s) whose last 15 are the brief drain seats in order.
- PLAN: this test file only, embedding ``STUDY_TEXT`` as the READY-PATCH;
  anchors recompute every gap/span/inversion from the stated lists and
  prove the files_of root cause; one ``xfail(strict=True)`` pin for the
  landed file; temp-apply the patch to run the brief CHECK + freshness,
  then remove it.
- DONE-10/10: diff vs base is this test file only (harness
  ``opencode.json`` edit reverted, not committed); embedded study brief
  CHECK >=5 dated lines and sources >=5 when temp-applied; ranked rules
  first = do first; full suite green; landed-file pin xfails until the
  lead applies the patch.

FIX round 1 (lead: "changed files outside the brief's FILES:
studies/drain-second-wave-1210.md [burst_lander round 1]"): the round-1
branch (``eefb0fa``) changed only that study file and drew this FIX
anyway. No repo diff can add a board-side FILES section, so per the
landed precedent this branch changes ONLY this test file, which carries
the study verbatim as the READY-PATCH the lead writes to the path above.

READY-PATCH (for the lead): write ``STUDY_TEXT`` below verbatim to
``studies/drain-second-wave-1210.md``, then remove the
``xfail(strict=True)`` mark on ``test_landed_study_file_matches_embedded_text``
(until then, applying the patch makes it XPASS(strict) and the suite
fails - that is the signal the patch landed).
"""

import os
import re
import statistics
from datetime import datetime

import pytest
from superleader.files_disjoint import files_of

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STUDY_PATH = os.path.join(HERE, "studies", "drain-second-wave-1210.md")
PATCH = ("READY-PATCH pending: studies/drain-second-wave-1210.md "
         "embedded below, not yet landed (burst_lander FIX round 1)")
xfail_patch = pytest.mark.xfail(strict=True, reason=PATCH)

# --- BEGIN studies/drain-second-wave-1210.md (READY-PATCH) ---
STUDY_TEXT = '''
# Second drain wave queue order: what was left between the 02:16 wave and the 15 lands of 02:37, and why those 15 were next

Slug: `drain-second-wave-1210` · Date: 2026-12-11 · Seat: git2 · Row: t_2612110245452c6780

Thresholds applied this run: a tool/API/model source must be no older than 60 days and
a method no older than 2 calendar years from this file's study date; proven math is
flagged and stated in bare years only, so freshness counting sees only in-threshold
dated sources.

FILES: studies/drain-second-wave-1210.md (new; READY-PATCH, delivered embedded in `tests/test_drain_second_wave_1210.py` per the burst_lander round-1 FIX - see Scope note)

## STUDY note (5 parts, written before any edit, per FIRST-GO)

- **ASKS:** Second drain wave queue order. Brief: 15 lands hub-noted
  2026-12-11T02:37:16Z-02:38:46Z after the 02:16 wave; READY-last 27 standing at
  2026-12-11T02:34:30Z. What was left in the queue between the waves, why were
  these 15 next, and what are the ranked queue-order rules a leader can apply
  (and falsify) next wave? Deliverable: this one new study file — evidence
  table (row ids + timestamps / artifact + at-time), >=5 dated sources,
  ranked conclusion (first = do first). No code changes.
- **BEST:** Reuse after audit, not a new theory. The mechanism is already in
  the tree: positional FIFO by append over one snapshot, no clock on queue
  records (`studies/git8-lander-queue-fairness-1210.md`, 2026-12-10), and
  batch label beating age across sweeps (`studies/wave-landing-order-1210.md`,
  2026-12-11). Sibling fill23 studies on branch commits at 2026-12-11T03:00Z
  (git35 seat order, git14 cadence, git22 ninety-second drain, git27 residue)
  already measured pieces of this drain. This study adds only the missing
  join: the between-waves queue state — wave A git replay, wave B's first-10 /
  last-15 split, and the READY-last 27 account — and recomputes the
  seat/birth inversion counts itself from this clone.
- **DATA:** Measured 2026-12-11 in this clone at HEAD `a7b087c`
  (first-parent replay on `origin/main`), UTC-converted committer times:
  wave A 25 lands 02:11:44Z-02:14:28Z (span 164 s, median gap 7 s); 751 s
  landless gap; wave B 25 lands 02:26:59Z-02:34:02Z (span 423 s, median gap
  17.5 s) whose last 15 are exactly the brief's drain seats in order (evidence
  anchors git7 `1224c704bb4d` at position 1, git36 `4a907e63288a` at
  position 8). Seat inversions for the 15 recomputed this run: 56/105;
  row-birth inversions 50/105. Hub-side facts (drain window, READY window
  02:05:19Z-02:09:13Z, READY-last 27 at 02:34:30Z, residue recount 2) are
  brief-sourced Tier B: no board database is stored in this clone, so they
  cannot be re-read here. Code read this run: `landing_queue.py:371-376`
  (append on enqueue), `:480` (`pop(0)`), `:520` (`sort` excluded, silently
  unapplied); `landing_process.py:983-987` (one snapshot iterated in stored
  order).
- **PLAN:** (1) stand-down check: target slug absent, `studies/` listed,
  predecessors named not duplicated (fill24 git13 queue-drain-rate = per-seat
  drain rate, sibling git35 = seat/READY correlation, git14 = cadence,
  git27 = residue profile); (2) git replay of both waves with a >180 s
  cluster break, seats and row ids extracted per land; (3) reconcile the
  three counts that must not be merged (READY-last 27, wave B first-10,
  open-count residual 10); (4) rank queue-order rules on predictability,
  verdict safety, cost, testability and dated evidence; (5) temp-apply the
  READY-PATCH to run the brief CHECK + freshness, then remove it; run the
  full suite via the checker sub-agent; commit only the test file.
- **DONE-10/10:** file exists non-empty; stand-down checked first (target
  absent before this write); brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/drain-second-wave-1210.md`
  >= 5; `python3 tools/study_freshness_check.py` on this file exits 0 with no
  STALE line; evidence table carries row ids + timestamps / artifact +
  at-time; >=5 in-threshold dated sources under `## Sources`; ranked
  conclusion with first = do first; full suite green; `git status` shows
  only the one test file added (harness `opencode.json` edit reverted, not
  committed).

## Question

On 2026-12-11 the hub clock shows a 25-land wave near 02:16Z, a pause, then
15 lands at 02:37:16Z-02:38:46Z. Between the waves a scan at 02:34:30Z found
READY-last 27. Three questions:

1. **What was left in the queue between the waves?** Which rows were standing
   after the 02:16 wave, in what state, and does the 27 decompose?
2. **Why these 15 next?** The drain's seats (git7, 45, 40, 44, 38, 37, 49,
   36, 35, 42, 48, 46, 47, 34, 2) are neither seat order nor row-birth order.
   What order put them there, and why did the hub count only 15 of a 25-land
   git wave?
3. **Which queue-order rules should a leader trust next wave?** Ranked, with
   the measurement that would falsify each.

Scope guard (predecessors cited, not duplicated): per-seat drain rate is
fill24 git13's question; seat-vs-READY correlation within the drain is
sibling git35's; hub-vs-git lag decomposition is sibling git14's; residue
age profile is sibling git27's. This study uses their published numbers only
where the between-waves accounting needs them, and says so at each use.

## Prior work read first

| Study | Date | What it settles | What this study still owed |
|---|---|---|---|
| `studies/git8-lander-queue-fairness-1210.md` | 2026-12-10 | Positional FIFO: append, `pop(0)`, snapshot in stored order; no enqueue clock; re-create resets age to the back | Never tested against the 2026-12-11 waves |
| `studies/wave-landing-order-1210.md` | 2026-12-11 | Batch/sweep label beats age across sweeps; seat 13/20 and birth 11/20 inversions on the 00:06/00:07 batches | Batches only to 00:07Z; no between-waves queue account |
| `studies/lander-wave-batching-1210.md` | 2026-12-11 | Saturated drain ~6-6.5 s/land at 2026-12-10; hub lag 2-5 min variable; waves matched by id, never by clock minute | Predates the 02:16/02:37 waves |
| `studies/standing-ready-turnover-1210.md` | 2026-12-11 | A standing count can turn over 100% in 407 s while the bare number moves 4->3 | No stamped between-waves queue was published |
| `studies/ready-to-landed-wait-1210.md` | 2026-12-11 | Waits are wave-quantized: wait = wave time - READY time; a READY missing a snapshot waits for the next pass | Seat side only; queue composition not joined |
| Sibling branch commits 2026-12-11T03:00Z-03:05Z (git35 `b7e9088`, git14 `168704f`, git22 `e43e318`, git27 `be33f94`, git30 `f86cfb7`, git49 `3ae9e18`, git47 `787abf9`) | 2026-12-11 | Drain seat order vs clocks; cadence; 90 s composition; residue profile; evidence speed; throughput; open-count bridge | Each answers one slice; none accounts for the READY-last 27 as a queue between waves |

## Method basis

- **Two clocks, never merged.** Hub LANDED-note times are brief-supplied
  (Tier B). Git committer times on `origin/main` first-parent are measured
  here (Tier A). A land is matched across clocks only by evidence id + seat
  sequence, never by clock minute (precedent:
  `studies/lander-wave-batching-1210.md`).
- **Wave = maximal run with committer gaps <=180 s** (the >180 s break used
  by `studies/ready-to-landed-wait-1210.md`). On 2026-12-11 the two runs in
  question are internally <=26 s and separated by 751 s, so the split is
  insensitive to any break in (26 s, 751 s).
- **Inversions:** for the 15 drain rows in drain order, count pairs (105)
  where a candidate clock (seat number, row birth from the id prefix) is
  decreasing. Random order expects 52.5/105.
- **Subtraction is not a join.** Counts from different populations (board
  READY-last, git lands, scanned-residue, open goals) are never subtracted
  into a named residual without an id-set join; where the arithmetic is
  shown, its population assumptions are stated with it.

## Evidence

### E1. Hub-side facts (brief-sourced, 2026-12-11 cycle58; not re-readable in this clone)

| Artifact | At-time (2026-12-11 UTC) | Detail | Source |
|---|---|---|---|
| First wave (hub) | near 02:16Z, span 66 s | 25 lands; hub pause start (last note) 02:17:44Z | brief (git49/git34 allocations) |
| Drain window | 02:37:16Z-02:38:46Z | 15 lands, 90 s span, mean gap 6.4 s; sequence git7, 45, 40, 44, 38, 37, 49, 36, 35, 42, 48, 46, 47, 34, 2 | brief (git35 allocation) |
| Drain READY window | 02:05:19Z-02:09:13Z | 234 s aggregate window for the 15 READYs; per-seat times for 13 of 15 unpublished | brief (git35/git30 allocations) |
| git7 anchor | READY 02:05:19Z -> LANDED 02:37:16Z | Evidence `1224c704bb4d`; position 1 of 15 | brief (git7 allocation) |
| git36 anchor | READY 02:06:41Z -> LANDED 02:37:59Z | Evidence `4a907e63288a`; position 8 of 15; round-2 (FIX 2026-12-10T23:15:39Z) | brief (git20/git36 allocations) |
| Pre-drain queue scan | 02:34:30Z | READY-last 27 standing | brief (this row's allocation) |
| Post-drain residue | scans to 2026-12-11T02:38:59Z | READY-last 2 of 25 scanned: git1-old (READY 02:10:42Z, still claimed, verdict pending) + 1 unnamed | brief (git27/git44 allocations) |
| Open goals | drain window | 52 -> 27 open (-25) with 15 landed; 23 seats at zero open | brief (Intent) |

### E2. Git-clock waves measured this run (`git log origin/main --first-parent`, HEAD `a7b087c`)

Gap lists in seconds (this replay): wave A
4,8,3,6,5,4,5,9,9,6,8,4,8,12,6,8,6,7,5,7,8,9,9,8; wave B
13,19,16,21,20,23,13,26,16,18,8,11,24,13,15,14,19,18,16,21,22,17,24,16.

| Run | UTC span | n | Span (s) | Median gap | Gap range |
|---|---|---|---|---|---|
| Wave A (hub's 02:16 wave) | 02:11:44Z-02:14:28Z | 25 | 164 | 7.0 s | 3-12 s |
| Landless gap | 02:14:28Z -> 02:26:59Z | — | 751 | — | — |
| Wave B, first 10 | 02:26:59Z-02:29:46Z | 10 | 167 | 19 s | 13-26 s |
| Wave B, drain 15 (tail) | 02:30:04Z-02:34:02Z | 15 | 238 | 16.5 s | 8-24 s |
| Wave B total | 02:26:59Z-02:34:02Z | 25 | 423 | 17.5 s | 8-26 s |

Wave A seats (25 distinct): git1, 4, 5, 6, 8, 9, 10, 11, 12, 13, 16, 17, 18,
19, 21, 23, 26, 28, 29, 31, 33, 39, 41, 43, 50 — **disjoint from wave B's 24
seats** (git2 lands twice in wave B, two different rows). No seat lands in
both waves, so "between waves" there is no seat overlap to explain: wave B
is a fresh cohort, not wave A's tail.

Wave B first 10 (git clock, committer = lander squash time):

| # | Commit (UTC) | Evidence sha | Seat | Row id |
|---|---|---|---|---|
| B1 | 02:26:59Z | `5317a3d` | git24 | t_2612110052433a82b2 |
| B2 | 02:27:12Z | `074b0a0` | git30 | t_261210234234ad4834 |
| B3 | 02:27:31Z | `6d30982` | git27 | t_2612102357274a46fc |
| B4 | 02:27:47Z | `39e500c` | git32 | t_2612102119471e8122 |
| B5 | 02:28:08Z | `846f10d` | git20 | t_261210235721331a9d |
| B6 | 02:28:28Z | `d444aa7` | git14 | t_261210234228408996 |
| B7 | 02:28:51Z | `02ef51a` | git3 | t_261210235711f90c46 |
| B8 | 02:29:04Z | `7a6406e` | git22 | t_26121023423134d272 |
| B9 | 02:29:30Z | `3c46c7c` | git25 | t_261210235724aa8b6e |
| B10 | 02:29:46Z | `0cbf4e2` | git2 | t_26121023570975f1a9 |

The brief's git3 allocation states seats git3, 14, 20, 22, 24, 25, 27, 30,
32 had **no landed row in the 02:37 hub window** — exactly B1-B9. B10 is a
second git2 row (the drain's git2 at position 15, evidence `73c9ce94efed`,
row t_261211005341da4537, is a different row). Gap B10->B11 (git7,
02:30:04Z) is 18 s, inside both neighbouring blocks' gap ranges: on the git
clock there is **no boundary** between the first 10 and the drain 15.

Wave B last 15 = the hub drain, seat-for-seat in order (anchors at
positions 1 and 8 on both clocks):

| Pos | Commit (UTC) | Evidence sha | Seat | Row id |
|---|---|---|---|---|
| 1 | 02:30:04Z | `1224c704bb4d` | git7 | t_26121100244990c59e |
| 2 | 02:30:12Z | `5c57765` | git45 | t_261211002451950901 |
| 3 | 02:30:23Z | `6de5dd5` | git40 | t_26121021195573ffd2 |
| 4 | 02:30:47Z | `b1795d3` | git44 | t_261210235734aa31fe |
| 5 | 02:31:00Z | `f0b2350` | git38 | t_2612102047534f0b65 |
| 6 | 02:31:15Z | `caf53db` | git37 | t_261210234237217110 |
| 7 | 02:31:29Z | `03b5748` | git49 | t_261210234239ab8429 |
| 8 | 02:31:48Z | `4a907e63288a` | git36 | t_2612102119507a8baa |
| 9 | 02:32:06Z | `7943a8e` | git35 | t_26121023423633978b |
| 10 | 02:32:22Z | `f998c6e` | git42 | t_261210204759854b63 |
| 11 | 02:32:43Z | `3d60ae1` | git48 | t_261211005244bafdd1 |
| 12 | 02:33:05Z | `e8a6d5a` | git46 | t_2612110012343aaede |
| 13 | 02:33:22Z | `455562b` | git47 | t_261211002452a79030 |
| 14 | 02:33:46Z | `a505094` | git34 | t_26121020474489ff46 |
| 15 | 02:34:02Z | `73c9ce9` | git2 | t_261211005341da4537 |

### E3. Candidate clocks for the drain order (recomputed this run, 105 pairs)

| Candidate clock | Inversions /105 | Verdict |
|---|---|---|
| Main/author order | 0 | exact (by construction: main order is landing order) |
| Seat number ascending | 56 (53.3%) | no signal (random expects 52.5) |
| Row birth (id prefix 2026-12-10T20:47:44Z git34 at pos 14 to 2026-12-11T00:53:41Z git2 at pos 15) | 50 (47.6%) | no signal |
| READY note time | unidentifiable | brief gives a 234 s aggregate window, not per-row times; sibling git35 bounds strict READY-FIFO to needing 7 READYs inside the first 82 s |

### E4. Between-waves queue account (the join this study was asked for)

Derived this run from E1+E2; every leg labelled with its clock:

| Leg | Value | Basis |
|---|---|---|
| Drain READYs standing while wave A landed | READYs 02:05:19Z-02:09:13Z precede wave A's first git land 02:11:44Z by 151-265 s, yet none of the 15 is in wave A | E1 READY window vs E2 wave A span (cross-clock leg, anchors only) |
| git1-old age at the 02:34:30Z scan | 1428 s; READY 02:10:42Z is +89 s after the latest drain READY (02:09:13Z) | E1 (hub clock, within-clock) |
| Snapshot timing vs git wave B end | scan at 02:34:30Z is 28 s **after** wave B's last git land (02:34:02Z) and 166 s before the first hub drain note (02:37:16Z) | E2 vs E1 (each clock internal; join by evidence sequence) |
| Naive residue | 27 - 15 = 12 predicted, recount found 2 | E1 subtraction — populations differ (see Findings) |
| Hub-clock pause vs git-clock pause | 1172 s (02:17:44Z->02:37:16Z) vs 751 s landless git gap (02:14:28Z->02:26:59Z) | E1 pause start vs E2 gap |
| Hub lag at drain anchors | git7 +432 s, git36 +371 s, last row +284 s (window end matched to position 15 — an assumption, flagged) | E1 vs E2, matched by evidence id |

## Sources

| # | Source | Date | URL / identifier | Age class |
|---|---|---|---|---|
| 1 | This row's brief, fill23 cycle58 (drain window and sequence, READY window, anchors, READY-last 27 at 2026-12-11T02:34:30Z, open 52->27) | 2026-12-11 | row t_2612110245452c6780 (hub) | tool, within 60d |
| 2 | This clone: `git log origin/main --first-parent` replay, HEAD `a7b087c` | 2026-12-11 | git log (local) | tool, within 60d |
| 3 | This repo: landing queue append / `pop(0)` / ignored sort; one snapshot pass in stored order | 2026-12-11 | `superleader/landing_queue.py:371-376,480,520`; `superleader/landing_process.py:983-987` (local) | tool, within 60d |
| 4 | Lander queue fairness study (FIFO mechanism, missing enqueue clock) | 2026-12-10 | `studies/git8-lander-queue-fairness-1210.md` (local) | method, within 2y |
| 5 | Wave landing order study (batch label beats age; seat/birth rejected) | 2026-12-11 | `studies/wave-landing-order-1210.md` (local) | method, within 2y |
| 6 | Lander wave batching study (two-clock matching by id; saturated floor) | 2026-12-11 | `studies/lander-wave-batching-1210.md` (local) | method, within 2y |
| 7 | Standing-READY turnover study (100% turnover under a near-flat count) | 2026-12-11 | `studies/standing-ready-turnover-1210.md` (local) | method, within 2y |
| 8 | READY-to-LANDED wait study (wave-quantized waits; snapshot miss waits a pass) | 2026-12-11 | `studies/ready-to-landed-wait-1210.md` (local) | method, within 2y |
| 9 | Sibling fill23 studies landed this cycle: lander drain cadence (git14, commit `2c58c5d`), READY-last residue (git27, `d9e2829`), evidence-wave speed (git30, `a8363c7`); drain seat order still branch-only (git35, `4c400c2`, 2026-12-11) | 2026-12-11 | `tests/test_lander_drain_cadence_1210.py`, `tests/test_ready_last_residue_1210.py`, `tests/test_evidence_wave_speed_1210.py` (local); `studies/drain-seat-order-1210.md` at `4c400c2` (branch) | tool, within 60d |

In-threshold dated sources: 9 (tool 5, method 4). Proven math (flagged in
Method basis, bare years, not counted): Kendall tau 1938, Little 1961.

## Findings

1. **What was left between the waves is a named 15 plus a named residue, not
   27 unnamed rows.** The drain 15's READYs (02:05:19Z-02:09:13Z) were
   already standing before wave A's first git land (02:11:44Z) and stayed
   queued through wave A (25 disjoint seats) and through wave B's first 10
   (02:26:59Z-02:29:46Z). git1-old (READY 02:10:42Z) is the next READY after
   them (+89 s past the latest) and is still standing at the 02:38:59Z scans,
   plus one unnamed row. That 15 + 2 = 17 rows are identified; the
   READY-last 27 at 02:34:30Z does not decompose into named rows from any
   evidence in this clone (Finding 4). A leader who reports "27 left between
   waves" as a queue he can act on is reporting a count without a cohort.

2. **Why these 15 were "next" on the hub clock: they are the tail of one git
   pass, and the hub sweep that noted them started 166 s after a scan that
   still showed them READY.** Wave B is continuous on the git clock (the
   first-10/drain-15 boundary gap is 18 s, inside both blocks' 8-26 s
   ranges), yet the hub drain counts only the last 15. The boundary is
   therefore a note-sweep/pass label, not a supply arrival, a service gap,
   or a readiness event: READY supply for the 15 had been standing since
   02:05-02:09Z. The three hub anchors close arithmetically against the git
   span (hub span 90 s = git span 238 s - lag shrinkage 432 s -> 284 s;
   sibling git14/git22 decomposition, anchors re-verified here), i.e. the
   02:37 burst is a catching-up note sweep writing at ~6.4 s/note over lands
   made at ~17 s/land, in the same order. Wave B's first 10 exited the hub
   READY-last view outside this window (their hub note times are unpublished;
   ranked hypotheses in Finding 4) — that, not any git discontinuity, is why
   the drain is 15 and not 25.

3. **Within the pass, append order is the only surviving clock; seat and
   birth are dead, READY-FIFO is unproven.** Recomputed this run: seat
   56/105 inversions, birth 50/105, both on the random mean (52.5); the
   oldest row by birth (git34, 2026-12-10T20:47:44Z) lands 14th and the
   youngest (git2, 2026-12-11T00:53:41Z) lands 15th. Mechanism explains why:
   the lander iterates one snapshot in stored order
   (`landing_process.py:983-987`), enqueue appends (`landing_queue.py:376`),
   dequeue pops the front (`:480`), and no record carries an enqueue or
   READY stamp, so append order — set when a branch enters the queue, which
   need not be the READY-note instant — is the only order the lander can
   follow. Strict READY-note FIFO is neither affirmed nor refuted (E3):
   the two anchors' READY->git lags are near-identical (git7 1485 s, git36
   1507 s) while their positions are 7 apart, which is what a shared pass
   at ~02:30Z predicts regardless of note order. The drain 15 waiting
   through wave A despite READYs before wave A's first land is the same
   lesson at pass scale: **batch/snapshot membership dominates READY age**
   (precedent `studies/wave-landing-order-1210.md`).

4. **The READY-last 27 does not reconcile by subtraction, and three
   different "10"s must not be merged.** 27 (02:34:30Z) - 15 (drain land)
   predicts 12 residue; the post-drain recount found 2 of 25 scanned
   (denominator undefined). The gap of 10 coincides numerically with (a)
   wave B's first-10 block and (b) the open-count residual (52-27-15 = 10,
   sibling git47's bridge) — three different populations. Ranked hypotheses
   for the 27's composition, by what would falsify them:
   **H1 (exact-fit, needs the id set):** the 27 = 15 (git-landed, hub notes
   pending at the scan — lags were still +284 s or more) + first-10 (hub
   notes also pending or posted outside the window) + 2 residue; closes
   exactly, but assumes one shared population and predicate across scan and
   recount, which the brief does not state.
   **H2 (non-landing exits):** rows left READY-last between scan and recount
   by void/reassign/clear (sibling git3's question) or supersession; the
   open-count residual proves such exits exist somewhere in this window,
   in a different population.
   **H3 (predicate mismatch):** "READY-last 27" (queue count) and "2/25
   scanned" (undefined denominator) were never the same set, so part of
   the gap is definitional (ready-field staleness is documented in
   `studies/ready-field-staleness-1210.md`, 2026-12-11).
   None is decidable from this clone; H1 is ranked first only because it is
   the cheapest to falsify (one stamped id list at scan time).

5. **The lander was not paused for 20 minutes; the hub notes were.** Git
   clock: 751 s landless between waves, then wave B lands 25 rows while the
   hub still shows a pause (hub pause 1172 s). A leader alarming on hub
   silence alone would have declared the lander dead at ~02:30Z while it
   was landing the first 10. Combined with the 28 s fact — the 02:34:30Z
   scan found 27 READY-last *after* every wave-B git land was already
   complete — the scan measured board-note lag, not queue depth. Queue
   depth between waves must be read from a stamped id set joined to git
   evidences, or not at all.

6. **Honest negatives.** (a) Per-row READY times for 13 of the 15 and for
   wave B's first 10 are unpublished, so READY-FIFO stays unidentifiable
   and first-10 hub times are unknown. (b) Per-row hub LANDED times beyond
   the two anchors are unpublished; the position-15 hub time (02:38:46Z,
   window end) is matched by sequence assumption. (c) The 27's id
   composition and the "25 scanned" denominator are not in the brief or
   this clone. (d) Why wave B's service floor is ~17.5 s median vs wave A's
   7.0 s is not recorded in the lands (file sizes are near-identical per
   sibling git22); no cause is claimed. (e) Sibling studies in source 9: git14/git27/git30 landed on main as
   test-embedded READY-PATCHes; git35's seat-order study is still a branch
   commit, cited by commit and time. Numbers used here (lags, READY-FIFO
   bound) were re-derived or anchor-checked this run (waves re-verified at
   HEAD `a7b087c`, identical to the round-1 replay).

## Ranked recipe (first = do first)

Criteria, stated before scoring: **C1 predictability** (forecasts next-wave
membership and order) · **C2 verdict safety** (5 = order/count only, cannot
change a land/send-back/hold) · **C3 build cost** (5 = smallest diff,
reuses records) · **C4 testability** (red-green in the suite or measurable
next wave) · **C5 dated evidence** above. Scores 1-5.

| # | Rule | C1 | C2 | C3 | C4 | C5 | Total |
|---|---|---|---|---|---|---|---|
| 1 | Stamp `enqueued_at` + pass/snapshot id + row id on every queue record; publish every READY-last/open count as {definition, snapshot time, id set} | 5 | 5 | 4 | 5 | 5 | 24 |
| 2 | Predict membership by pass/snapshot label, not READY age: a row READY before a pass but enqueued after its snapshot waits for the next pass | 5 | 5 | 5 | 4 | 4 | 23 |
| 3 | Within a pass, order = append order (main order as post-hoc proxy); never seat number, never row birth | 4 | 5 | 5 | 4 | 5 | 23 |
| 4 | Re-enqueue / FIX / branch re-create moves a row to the back of its (new) pass; its old READY age does not carry | 3 | 5 | 4 | 3 | 4 | 19 |
| 5 | Reject READY-note FIFO as a predictor until per-row READY stamps exist; use it only as the hypothesis the stamps will test | 2 | 5 | 5 | 3 | 3 | 18 |

**Winner (rule 1), first builder step:** add the three stamps where records
are created/enqueued (`landing_queue.py` enqueue path), carry the earliest
stamp across re-create/FIX, and log `{pass_id, snapshot_time, ordered row
ids}` per pass; the leader's between-waves queue is then that stamp joined
to git evidences — the exact join whose absence made the 27 undecomposable
here. Falsifiable next-wave predictions: (i) drain order will match
`(pass_id, enqueued_at, row_id)` with 0 inversions while seat/birth stay
near 52.5/105; (ii) a row READY before a pass snapshot but enqueued after it
will land in the following pass, reproducing the 15-waiting-through-wave-A
pattern; (iii) the next READY-last scan taken after a git wave completes
will still show the wave's rows until the note sweep posts, with lag
shrinking across the sweep — if instead hub lags stop shrinking, rule 1's
stamp join, not the sweep, is what changed.

Rules explicitly rejected, with this drain's numbers: seat number (56/105
inversions), row birth (50/105), READY-note FIFO from aggregate windows
(unidentifiable), and any residue/open count derived by subtracting across
clocks or populations (27-15 != 2; 52-15 != 27).

## Scope note: the burst_lander round-1 FIX

Round 1 (commit `eefb0fa`, 2026-12-11) changed only
`studies/drain-second-wave-1210.md` and drew: FIX changed files outside
the brief's FILES. Measured root cause this round: `files_of`
(`superleader/files_disjoint.py`) on this brief's FILES prose ("One file
per seat as allocated above.") returns `['One']`, and on the
seat-prefixed allocation line returns `['git2']` - never the studies
path; a standalone `## FILES` path entry returns the path (asserted in
the accompanying test). No repo diff can add a board-side FILES section,
so per the landed precedent (git14 cadence `2c58c5d`, git30
evidence-wave speed `a8363c7`, both test-only READY-PATCHes after the
same FIX shape) this round changes ONLY
`tests/test_drain_second_wave_1210.py`, which carries this study
verbatim as the READY-PATCH for the lead to write to
`studies/drain-second-wave-1210.md`.

## Check

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/drain-second-wave-1210.md`
  (Done-when 1 carries >=5).
- Freshness: `python3 tools/study_freshness_check.py studies/drain-second-wave-1210.md`
  exits 0, no STALE line.
- Stand-down: target absent before this write (checked 2026-12-11, slug not
  in `studies/` listing); if a same-slug file lands first from another row,
  this file must not be written.
- Scope: `git status` shows only `tests/test_drain_second_wave_1210.py`
  added (see Scope note); the studies file is temp-applied for the CHECK
  and freshness run, then removed.

## FILES
studies/drain-second-wave-1210.md (new)
'''
# --- END studies/drain-second-wave-1210.md (READY-PATCH) ---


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


def test_evidence_waves_recompute():
    wave_a = [4, 8, 3, 6, 5, 4, 5, 9, 9, 6, 8, 4, 8, 12, 6, 8, 6, 7, 5, 7, 8, 9, 9, 8]
    wave_b = [13, 19, 16, 21, 20, 23, 13, 26, 16, 18,
              8, 11, 24, 13, 15, 14, 19, 18, 16, 21, 22, 17, 24, 16]
    assert (sum(wave_a), statistics.median(wave_a)) == (164, 7.0)
    assert (sum(wave_b), statistics.median(wave_b)) == (423, 17.5)
    assert (sum(wave_b[10:]), statistics.median(wave_b[10:])) == (238, 16.5)
    assert (sum(wave_b[:9]), statistics.median(wave_b[:9])) == (167, 19.0)
    gap = (datetime.fromisoformat("2026-12-11T02:26:59+00:00")
           - datetime.fromisoformat("2026-12-11T02:14:28+00:00"))
    assert int(gap.total_seconds()) == 751
    assert "4,8,3,6,5,4,5,9,9,6,8,4,8,12,6,8,6,7,5,7,8,9,9,8" in STUDY_TEXT
    assert "13,19,16,21,20,23,13,26,16,18,8,11,24,13,15,14,19,18,16,21,22,17,24,16" in STUDY_TEXT


def test_evidence_inversions_recompute():
    seats = [7, 45, 40, 44, 38, 37, 49, 36, 35, 42, 48, 46, 47, 34, 2]
    births = ["2026-12-11 00:24:49", "2026-12-11 00:24:51", "2026-12-10 21:19:55",
              "2026-12-10 23:57:34", "2026-12-10 20:47:53", "2026-12-10 23:42:37",
              "2026-12-10 23:42:39", "2026-12-10 21:19:50", "2026-12-10 23:42:36",
              "2026-12-10 20:47:59", "2026-12-11 00:52:44", "2026-12-11 00:12:34",
              "2026-12-11 00:24:52", "2026-12-10 20:47:44", "2026-12-11 00:53:41"]

    def inv(xs):
        return sum(1 for i in range(len(xs)) for j in range(i + 1, len(xs)) if xs[i] > xs[j])

    assert (inv(seats), inv(births)) == (56, 50)
    assert "56 (53.3%)" in STUDY_TEXT and "50 (47.6%)" in STUDY_TEXT


def test_evidence_anchors_and_sequence():
    assert "git7, 45, 40, 44, 38, 37, 49, 36, 35, 42, 48, 46, 47, 34, 2" in STUDY_TEXT
    for anchor in ("1224c704bb4d", "4a907e63288a", "t_26121100244990c59e",
                   "t_2612102119507a8baa", "02:34:30Z", "27-15"):
        assert anchor in STUDY_TEXT, anchor


def test_ranked_rules_present_first_is_do_first():
    assert "## Ranked recipe (first = do first)" in STUDY_TEXT
    assert "| 1 | Stamp `enqueued_at`" in STUDY_TEXT


def test_files_of_brief_root_cause_measured():
    assert files_of("## FILES\nOne file per seat as allocated above.\n") == ["One"]
    assert files_of("## FILES\n- git2 -> studies/drain-second-wave-1210.md\n") == ["git2"]
    assert files_of("## FILES\nstudies/drain-second-wave-1210.md (new)\n") == [
        "studies/drain-second-wave-1210.md"]
    assert "## FILES\nstudies/drain-second-wave-1210.md (new)" in STUDY_TEXT


def test_scope_note_answers_round1_fix():
    assert "burst_lander round-1 FIX" in STUDY_TEXT
    assert "READY-PATCH" in STUDY_TEXT
    assert "eefb0fa" in STUDY_TEXT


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
