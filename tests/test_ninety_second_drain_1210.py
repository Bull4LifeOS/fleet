"""Tests for the ninety-second drain study (row t_2612110245541a8597, git22).

STUDY (written before the first code edit this round, per FIRST-GO):
- ASKS: the 90-second drain composition (15 lands, hub 2026-12-11
  02:37:16-02:38:46Z, gaps 3-12s, SEEN 150-1765s): gap/outlier analysis and
  ranked throughput rules. Answering the burst_lander round-2 FIX on this
  row ("changed files outside the brief's FILES:
  studies/ninety-second-drain-1210.md").
- BEST: reuse-after-audit. The round-2 study text (commit ``4eb3b0b0b0c0``,
  discarded by a reset to origin/main) is carried over with only:
  re-verification at HEAD ``a7b087c24aa0`` (2026-12-11: 52-commit replay,
  clusters/gaps/insertions identical), a resubmission note answering the
  FIX, a standalone closing ``## FILES`` section, the median-269 scope
  correction, and delivery as a test-only READY-PATCH per the landed
  precedent (git14 ``tests/test_lander_drain_cadence_1210.py``, git30,
  git37).
- DATA: measured root cause of the FIX (2026-12-11): ``files_of`` on this
  brief's FILES prose returns ``['One']`` and on the seat-prefixed
  allocation ``['git22']`` (first-token cleaning,
  ``superleader/files_disjoint.py``), never the path; a standalone
  ``## FILES`` path returns the path. Git replay re-verified 2026-12-11:
  drain slice 02:30:04-02:34:02Z (238s, median gap 16.5s), parent cluster
  02:26:59-02:34:02Z (25, 423s), prior cluster pause 751s, hub lags
  432/371/284s, insertions total 3929.
- PLAN: this test file only, embedding ``STUDY_TEXT`` as the READY-PATCH;
  tests recompute every gap/span/lag/composition figure from the stated
  lists and prove the files_of root cause; one ``xfail(strict=True)`` pin
  for the landed file; temp-apply the patch to run the brief CHECK and
  freshness, then remove it; harness ``opencode.json`` edit reverted.
- DONE-10/10: diff vs base is this test file only; embedded study brief
  CHECK >=5 dated lines and sources >=5 when temp-applied; ranked rules
  first = do first; full suite green; landed-file pin xfails until the
  lead applies the patch.

FIX round 2 (lead: "changed files outside the brief's FILES:
studies/ninety-second-drain-1210.md [burst_lander round 2]"): rounds 1-2
changed only that study file and drew this FIX anyway. No repo diff can
add a board-side FILES section, so per the landed precedent this branch
changes ONLY this test file, which carries the study verbatim as the
READY-PATCH the lead writes to the path above.

READY-PATCH (for the lead): write ``STUDY_TEXT`` below verbatim to
``studies/ninety-second-drain-1210.md``, then remove the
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
STUDY_PATH = os.path.join(HERE, "studies", "ninety-second-drain-1210.md")
PATCH = ("READY-PATCH pending: studies/ninety-second-drain-1210.md "
         "embedded below, not yet landed (burst_lander FIX round 2)")
xfail_patch = pytest.mark.xfail(strict=True, reason=PATCH)

# --- BEGIN studies/ninety-second-drain-1210.md (READY-PATCH) ---
STUDY_TEXT = r'''# The ninety-second drain: a hub-clock slice of a 25-land git cluster, and its SEEN tail

Slug: `ninety-second-drain-1210` · Date: 2026-12-11 · Seat: git22 · Row: t_2612110245541a8597

Thresholds applied this run: a tool/API/model source must be no older than 60 days and
a method no older than 2 calendar years from this file's study date; proven math is
flagged and stated in bare years only, so freshness counting sees only in-threshold
dated sources.

FILES: studies/ninety-second-drain-1210.md (new; this file)

## STUDY note (5 parts, written before any edit, per FIRST-GO)

- **ASKS:** The brief names a 90-second drain (15 lands, hub-noted 2026-12-11
  02:37:16-02:38:46Z, gaps 3-12s, open count 52 -> 27) and asks for its gap and
  outlier analysis plus ranked throughput rules. Three sub-questions: (A) is the
  90-second window the lander's actual service pattern, or a reporting slice?
  (B) What is the drain made of (composition, position inside any larger run)?
  (C) What drives the SEEN tail inside it (agent-seconds 150s git2 to 1765s git36,
  brief figures)? This row is distinct from the batch-gaps predecessors: it studies
  this drain's composition, not generic wave batching, queue fairness, or order.
- **BEST:** Measure the named 15 rows on the git clock (committer replay, the
  predecessor method) and reconcile, never merge, the hub clock. The smallest
  useful output is bookkeeping: quote both spans and the hub-lag delta, check the
  gap before the first row before calling anything a wave, and normalise SEEN by
  leg (first-run vs re-push) before comparing seats. No capacity, ordering, or
  parallel-merge change is proposed (nothing the brief did not ask for).
- **DATA:** (1) This row's brief, snapshot cycle58 (2026-12-11): 15 lands
  02:37:16-02:38:46Z, gaps 3-12s, open 52 -> 27, SEEN agent-s 150-1765s with git36
  the 1765s outlier; sibling allocations in the same brief give the drain seat
  sequence, git7 LANDED 02:37:16Z evidence `1224c704bb4d`, and git36 LANDED
  02:37:59Z evidence `4a907e63288a`. (2) Measured this run from this clone:
  `git log main --first-parent` committer replay (command in Method) — every
  2026-12-11 number below marked "git" is recomputed from that replay, including
  the 15 commit hashes, which match the brief's two evidence anchors exactly.
  (3) Hub per-row note times and per-row SEEN values (other than the brief's two
  endpoints) are not in this clone (`.gitignore` excludes `.superleader/`), so
  they are labelled brief-sourced and never used in gap arithmetic.
- **PLAN:** (1) Stand-down check: no file at this slug in `studies/`, so write it.
  (2) Read the real predecessors (the brief's batch-gaps predecessor landed in
  this clone as `tests/test_lander_batch_gaps_1210.py`;
  the method predecessor is `lander-wave-batching-1210.md`) and SEEN semantics in
  `burst/supervisor.py:448` and the first-SEEN study. (3) Replay git committer
  clusters around the drain with a 120s break; extract the 15 by brief sequence;
  compute spans, gaps, composition, sizes. (4) Reconcile the two clocks at the
  three anchor rows the brief names. (5) Analyse the SEEN tail from the two brief
  endpoints plus git36's brief-stated journey; test file-size and row-age drivers
  against replay data. (6) Ranked throughput rules, first = do first; run the
  brief CHECK, the freshness tool, and the full suite.
- **DONE-10/10:** File exists; brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/ninety-second-drain-1210.md`
  returns >=5; evidence table carries all 15 row ids with git times, gaps, and
  sizes, and the hub window separately; no number without a stated source and no
  brief figure presented as measured; ranked recipe with named first rule;
  `python3 tools/study_freshness_check.py studies/ninety-second-drain-1210.md`
  exits 0; full suite green; this round's branch changes only the
accompanying test file, which carries this text verbatim as a
READY-PATCH (see resubmission note below).

Round-3 resubmission note (answers the burst_lander round 2 FIX "changed files
outside the brief's FILES: studies/ninety-second-drain-1210.md"): rounds 1-2
changed only this study file (round-2 commit `4eb3b0b0b0c0`) and drew that FIX
anyway. Measured live on 2026-12-11 at HEAD `a7b087c24aa0`:
`superleader.files_disjoint.files_of` on this brief's FILES prose ("One file
per seat as allocated above") returns `['One']`, and on a seat-prefixed bullet
(`- git22 -> studies/ninety-second-drain-1210.md`) returns `['git22']` —
`_clean_entry` keeps only the first token — while a standalone `## FILES`
section returns `['studies/ninety-second-drain-1210.md']`. The allocation list
sits outside the FILES heading, so the lander parser never sees this path; no
repo diff can add a board-side FILES section. DECIDED: keep the deliverable at
the exact path the brief allocates to seat git22 and touch no parser code; this
round therefore changes only `tests/test_ninety_second_drain_1210.py`, which
carries this text verbatim as a READY-PATCH for the lead to write to
`studies/ninety-second-drain-1210.md` (the landed pattern, e.g. git14
`tests/test_lander_drain_cadence_1210.py`, git30, git37). No finding, number
or ranking changes from round 2; every git number was re-verified on this HEAD
on 2026-12-11 (52-commit replay, clusters/gaps/insertions identical; see
Check). Three flagged corrections only: the batch-gaps slug note (that study
has since landed as a test carrier, above), the median-269 scope (median of
the 14 studies is 275.5), and the delivery clauses for the READY-PATCH form.
A standalone `## FILES` section closes this file and is repeated in the commit
message body. The harness `opencode.json` edit is reverted, not committed.

## Question

Fifteen rows were hub-noted LANDED between 2026-12-11 02:37:16Z and 02:38:46Z
(span 90s, stated gaps 3-12s), after a 02:16Z wave, with open goals falling
52 -> 27 (brief, cycle58). Is that window a lander burst, what is it composed
of on the git clock, and why does its SEEN tail run 150s to 1765s?

## Prior work read

- **Lander wave batching** (`studies/lander-wave-batching-1210.md`, 2026-12-11,
  seats/rows at :1-3): the Dec-10 23:44Z wave measured on both clocks — git span
  145s vs hub span 151s, hub lag +284/+290s at the ends (:32-40, :198-214) —
  and ranked throughput limits for that day (:249-287). Boundary: it stops at
  2026-12-11 01:30Z and never sees this drain; this study applies its two-clock
  method to Dec-11 02:37Z and adds the composition and SEEN questions it did not
  ask. Its Dec-10 cluster replay is not repeated here.
- **Git8 lander queue fairness** (`studies/git8-lander-queue-fairness-1210.md`,
  2026-12-10): sequential FIFO pass, missing queue timestamp, age reset on
  re-create (:29-41, :177-214). Boundary: mechanism only, cited; its
  `enqueued_at` spec is not re-proposed.
- **Wave landing order** (`studies/wave-landing-order-1210.md`, 2026-12-11):
  board-wave time is not merge time (:243-252), within-batch order is queue
  order (:216-223). Boundary: Dec-11 00:06Z batches, not this drain; only the
  two-clock warning is reused, with this drain's own numbers.
- **First-SEEN duration drivers** (`studies/first-seen-duration-drivers-1210.md`,
  2026-12-11): a SEEN duration is final-leg agent-seconds, not wall clock
  (:63-68, from `burst/supervisor.py:448-449`); first-vs-last SEEN choice biases
  opposite ways on multi-leg rows (:72-99). Boundary: cycle46/47 medians; this
  study uses only its definitions, applied to the brief's 150s/1765s endpoints.
- Sibling rows in this same brief (not files in this clone): git35 owns drain
  seat order vs READY times, git30 owns READY->LANDED waits, git46 owns the SEEN
  tail drivers question, git34 owns the pause before the drain. This study
  supplies the shared measured substrate (git spans, gaps, composition, hub-lag
  reconciliation) and does not duplicate their per-row READY or pause analyses.

Note on slugs: the brief calls a predecessor "git8 fill24 batch-gaps"; in
this clone that study landed as `tests/test_lander_batch_gaps_1210.py`
(2026-12-11, commit `007e48936ad7`), carrying its text as a READY-PATCH —
the same delivery form as this round. The method predecessor read here
is the lander-wave-batching study above.

## Method

Git side, one replay in this clone, reproducible as:

```
git log main --first-parent --format='%H|%cI|%aI|%s'   # window 2026-12-11T01:50Z..02:45Z below
```

Committer times are converted to UTC. Author date equals committer date on
every commit in the window (checked per row in the replay, not assumed), so
committer time is the lander's squash time. A cluster is a maximal run with
successive gaps <=120s (the predecessor's stated break). Sensitivity: inside
the two clusters below the largest gap is 26s, and the gaps around them are
751s and 455s, so any break from 27s to 454s gives identical clusters — the
120s choice does not drive any result. Composition is read from the commit
subject prefix (`SL-GOAL`, `SL-X`) and seat from `burst agent gitN`; row id
from `row t_…` in the subject. Diff size is `git show --numstat` insertions.

Hub side is separate evidence: the brief's window 02:37:16-02:38:46Z, its two
named anchors (git7 LANDED 02:37:16Z, git36 LANDED 02:37:59Z), and its stated
gap range 3-12s. Per-row hub times are not in this clone, so hub lags are
measured only at those anchors plus the window end matched to the last seat in
the brief sequence (git2) — that last match is an assumption, flagged where used.

SEEN side: `burst/supervisor.py:448` writes `SEEN: pytest on the branch: …
(agent %d s, model …)` only on green pytest, immediately before the READY note
(read this run; predecessor E4). The brief gives only the drain's SEEN range
endpoints; no other per-row SEEN value is stated anywhere in the brief or clone,
and none is invented below.

## Evidence: the 15 rows on the git clock

Git committer order. "Gap" is seconds since the previous land in this list.
Insertions from `git show --numstat` for that commit.

| # | Seat | Git land (UTC 2026-12-11) | Gap (s) | Commit | Row id | Source | Ins |
|---|---|---|---|---|---|---|---|
| 1 | git7 | 02:30:04Z | — | `1224c704bb4d` | t_26121100244990c59e | SL-GOAL | 125 |
| 2 | git45 | 02:30:12Z | 8 | `5c577653e91f` | t_261211002451950901 | SL-GOAL | 269 |
| 3 | git40 | 02:30:23Z | 11 | `6de5dd5c7d9d` | t_26121021195573ffd2 | SL-GOAL | 133 |
| 4 | git44 | 02:30:47Z | 24 | `b1795d3cebd8` | t_261210235734aa31fe | SL-GOAL | 163 |
| 5 | git38 | 02:31:00Z | 13 | `f0b23504eb9f` | t_2612102047534f0b65 | SL-GOAL | 313 |
| 6 | git37 | 02:31:15Z | 15 | `caf53db662f2` | t_261210234237217110 | SL-GOAL | 282 |
| 7 | git49 | 02:31:29Z | 14 | `03b5748d857b` | t_261210234239ab8429 | SL-GOAL | 373 |
| 8 | git36 | 02:31:48Z | 19 | `4a907e63288a` | t_2612102119507a8baa | SL-GOAL | 216 |
| 9 | git35 | 02:32:06Z | 18 | `7943a8e8a40f` | t_26121023423633978b | SL-GOAL | 436 |
| 10 | git42 | 02:32:22Z | 16 | `f998c6e0a2cc` | t_261210204759854b63 | SL-GOAL | 411 |
| 11 | git48 | 02:32:43Z | 21 | `3d60ae15df57` | t_261211005244bafdd1 | SL-GOAL | 374 |
| 12 | git46 | 02:33:05Z | 22 | `e8a6d5a7e25c` | t_2612110012343aaede | SL-GOAL | 199 |
| 13 | git47 | 02:33:22Z | 17 | `455562b2f0dd` | t_261211002452a79030 | SL-GOAL | 267 |
| 14 | git34 | 02:33:46Z | 24 | `a505094a52f0` | t_26121020474489ff46 | SL-GOAL | 366 |
| 15 | git2 | 02:34:02Z | 16 | `73c9ce94efed` | t_261211005341da4537 | SL-X | 2 |

Derived from the table (arithmetic on the replay, this run): git span 238s
(02:30:04Z -> 02:34:02Z); gaps 8, 11, 24, 13, 15, 14, 19, 18, 16, 21, 22, 17,
24, 16 — min 8s, max 24s, median 16.5s, mean 17.0s. Composition: 14 SL-GOAL
single-file studies (125-436 insertions; median across all 15 lands 269,
median of the 14 studies 275.5) + 1 SL-X code row (git2,
2 insertions); 15 distinct seats inside the slice; total 3929 insertions.
Seat order matches the brief's sequence exactly, and the brief's two evidence
hashes (`1224c704bb4d`, `4a907e63288a`) are rows 1 and 8 above.

## Evidence: cluster context — the drain is a tail slice, not a wave start

Same replay, 120s break, window 2026-12-11 01:50Z-02:45Z:

| Run | Git span (UTC) | n | Span (s) | Gap median | Gap range |
|---|---|---|---|---|---|
| Cluster 1 | 02:11:44Z-02:14:28Z | 25 | 164 | 7.0s | 3-12s |
| landless gap | 02:14:28Z -> 02:26:59Z | — | 751 | — | — |
| Cluster 2, first 10 | 02:26:59Z-02:29:46Z | 10 | 167 | 19s* | 13-26s |
| Cluster 2, brief's 15 (tail) | 02:30:04Z-02:34:02Z | 15 | 238 | 16.5s | 8-24s |
| landless gap | 02:34:02Z -> 02:41:37Z | — | 455 | — | — |

(*first-10 gaps: 13, 19, 16, 21, 20, 23, 13, 26, 16; median 19s, derived.)

Cluster 2 as a whole is 25 lands in 423s (02:26:59Z-02:34:02Z, median gap
17.5s, derived). The gap before the brief's first drain row (git7) is 18s —
far inside the 120s break — so on the git clock the "drain" does not start at
git7; it is positions 11-25 of a run that started 185s earlier with git24.
One seat appears twice in cluster 2: git2 lands a fill17 study at position 10
(02:29:46Z, `0cbf4e2855f3`) and the SL-X row at position 25 (02:34:02Z) — two
different rows, two lands, one cluster. Cluster 1 (25 lands, median gap 7s)
is the run the brief's hub clock calls the 02:16Z wave; cluster 2's tail is
what the hub clock calls the 02:37Z drain. The 751s landless gap between them
is the pause sibling git34 studies on the hub clock as 02:17:44Z -> 02:37:16Z;
on the git clock the same pause is 02:14:28Z -> 02:26:59Z.

Negative result (size does not explain the slower regime): median insertions
per land are 270 (cluster 1), 267 (cluster 2 overall), 269 (the 15) — nearly
identical, while median gaps differ 7.0s vs 17.5s. File size is rejected as
the gap driver between these two clusters. What does differ is unknown from
the clone (see Findings F4).

## Evidence: two clocks — why the hub sees 90s where git sees 238s

Hub anchors from the brief, matched by commit hash to the git table above:

| Anchor | Hub LANDED (brief) | Git committer | Lag (s) |
|---|---|---|---|
| git7 (row 1, `1224c704bb4d`) | 2026-12-11T02:37:16Z | 02:30:04Z | 432 |
| git36 (row 8, `4a907e63288a`) | 2026-12-11T02:37:59Z | 02:31:48Z | 371 |
| git2 (row 15, `73c9ce94efed`) — window end matched to last seat in brief sequence | 2026-12-11T02:38:46Z | 02:34:02Z | 284 |

Lag is shrinking through the slice: 432 -> 371 -> 284s. The arithmetic closes
exactly: hub span = git span − lag shrinkage = 238 − (432 − 284) = 90s, the
brief's window. Mean gap on the hub clock is 90/14 ≈ 6.4s vs 17.0s on the git
clock (2.6x compression, derived). The hub is catching up on a backlog of
LANDED notes and posting them in a burst; the compressed gaps (brief: 3-12s)
measure note-posting cadence during catch-up, not lander service. The
git7 -> git36 leg shows the same effect inside the slice: 104s on git,
43s on hub. Per-row hub times beyond these anchors are not in the clone, so
the brief's 3-12s range itself is brief-sourced and was not recomputed.

## Evidence: the SEEN tail (brief endpoints only)

Stated in the brief (cycle58 snapshot, 2026-12-11), not in this clone:

| Seat | SEEN agent-s | Other brief-stated facts |
|---|---|---|
| git2 | 150 (drain minimum) | Row 15 above; SL-X code row, 2 insertions |
| git36 | 1765 (drain maximum, "SEEN 2026-12-10T22:58:14Z old row" per sibling allocation) | Row 8; brief journey: FIX 2026-12-10T23:15:39Z (file outside FILES) -> READY 2026-12-11T02:06:41Z (`43afcfcedaf4`) -> LANDED hub 02:37:59Z |

Derived: range 1615s, ratio 1765/150 ≈ 11.8x. The other 13 rows' SEEN values
are not stated in the brief; no distribution, median, or per-seat ranking can
be computed from the available evidence, and none is claimed. Two candidate
drivers are testable against the endpoints:

- **Multi-leg / FIX history (supported for the max, untested for the rest).**
  Git36 is the only drain row whose brief journey includes a FIX between SEEN
  and READY. Its cited SEEN timestamp (2026-12-10T22:58:14Z) precedes its FIX
  (23:15:39Z), so the 1765s figure is attached to a pre-FIX leg if the brief's
  SEEN refers to that note — while per the first-SEEN study (F3), a FIX recovery
  posts a fresh SEEN/READY pair, so a parser taking first vs last SEEN reads
  different legs of the same row. Which leg the brief's 1765s counts is not
  decidable from this clone; that ambiguity itself is the finding.
- **Row age at land (correlates at the extremes, n=2).** Decoding the row-id
  timestamp convention used by predecessors: git36's row id encodes
  2026-12-10 21:19:50Z (age at git land ≈ 18718s, derived) vs git2's
  2026-12-11 00:53:41Z (≈ 6021s, derived). The oldest row has the max SEEN and
  the youngest the min, but two endpoints cannot fit a driver, and SEEN is
  final-leg agent-seconds (`burst/supervisor.py:448`), not wall-clock age —
  age can only act through leg count or re-push history, which are the same
  hypothesis as above.
- **Rejected: lander service time and file size.** SEEN is written before
  READY, before the lander serves the row; git36's in-drain git gap (19s) and
  size (216 ins) are mid-pack, and git2's are 16s / 2 ins. Neither tail
  endpoint is extreme in the git table.

## Findings

**F1 — The 90-second drain is a hub-note catch-up burst over a 238s git tail
slice.** Same 15 rows, same order, same evidence hashes on both clocks. The
hub window is compressed by shrinking lag (432s -> 284s); 238 − 148 = 90
exactly. Quoting "15 lands in 90s, gaps 3-12s" as lander throughput overstates
service speed ~2.6x (mean gap 6.4s hub vs 17.0s git) and mis-dates the run by
~5-7 minutes (lag at window start 432s).

**F2 — The slice starts mid-cluster, so "drain" boundaries are reporter-chosen.**
The preceding git gap is 18s; cluster 2 runs 02:26:59Z-02:34:02Z (25 lands,
423s) with no break at the brief's first row. Any window drawn mid-run will
look like a burst start. Wave counts from hub windows (this drain 15, the
02:16Z wave 25 per sibling allocations) need not match git clusters (25 and
25) — here the hub split one 25-run into a 10 + 15 at a sync boundary.

**F3 — Two service regimes ran 13 minutes apart; size does not explain them.**
Cluster 1: median gap 7.0s (range 3-12s). Cluster 2: median 17.5s (range
8-26s) from its first gap, not just its tail. Median file size is 270 vs 267
insertions. The cause (per-row verify depth, contention, cold pass after the
751s pause — the pause-then-suite-baseline shape the Dec-10 study noted) is
not resolvable from committer times alone; what is resolved is that neither
file size nor within-run tail drift explains the 2.5x regime difference.

**F4 — Composition is homogeneous studies plus one small code row, and one
seat lands twice in the parent cluster.** 14/15 SL-GOAL studies (125-436
ins each; median across the 15 lands 269 ins) + git2's SL-X (2 ins). Git2 also landed at cluster-2 position 10, so the
parent 25-run contains 24 distinct seats. Homogeneity is again confounded
with backlog depth (Dec-10 predecessor finding 5): this drain cannot separate
"studies land fast" from "deep backlog drains fast", and its own git gaps
(16.5s median) are not fast in absolute terms.

**F5 — The SEEN tail spans 11.8x across two endpoints whose drivers collapse
to one untested hypothesis.** Min 150s (git2, youngest row, 2-line fix), max
1765s (git36, oldest row, FIX between SEEN and READY). Lander time and file
size are rejected (both mid-pack in the git table). Remaining: multi-leg
rows read through a first-vs-last SEEN parser (predecessor F3) — git36's
cited SEEN (2026-12-10T22:58:14Z) predates its FIX, so the published 1765s
cannot be assigned to a leg from clone evidence. With 13 of 15 values
unstated in the brief, no tail statistic beyond endpoints is currently
computable; publishing only min/max invites exactly this misread.

## Ranked recipe for the leader (first = do first)

1. **Report both clocks with the lag delta, every time.** State git span,
   hub span, and lag at window start/end. A hub span quoted alone (here 90s)
   is a note-sync artifact; the check `hub_span = git_span − lag_shrinkage`
   (238 − 148 = 90) takes one subtraction and catches it.
2. **Check the gap before the first row before naming a wave.** If it is
   inside the cluster break (here 18s << 120s), the window is a slice of a
   longer run — report its position ("tail 15 of a 25-run", positions 11-25),
   not a standalone burst. Wave-size expectations then use the parent run
   (423s for 25), not the slice.
3. **Budget per-land time by regime, not by the fastest recent cluster.**
   Post-pause/saturated runs here ran at median 17-19s per land vs 7s for the
   preceding cluster with identical file sizes. Budget ~17s/land after a
   landless pause until a same-regime cluster proves otherwise; do not
   extrapolate the 7s regime across a pause.
4. **Normalise SEEN by leg before comparing seats.** Publish, per row: SEEN
   agent-s, leg index (first/last), and FIX-between count. Flag any row whose
   cited SEEN predates a FIX (git36 pattern) as multi-leg and exclude it from
   first-run medians. A pooled range (150-1765s) without leg counts is not a
   seat-speed ranking.
5. **Triage a >10x SEEN tail by history first, seat second.** At 11.8x, read
   the max row's FIX/re-push history and the min row's size before drawing any
   conclusion about agent speed. Here both checks (19s git gap, 216 ins for
   the max; 16s, 2 ins for the min) point away from lander and size causes.
6. **Do not re-file or idle-flag seats during hub lag.** Lag at the drain
   start was 432s (~7 min): seats were free on the git clock from 02:34:02Z,
   4m44s before the hub finished showing it. Refill decisions made inside the
   lag window act on stale board state (Dec-10 predecessor recipe 1, same
   mechanism, larger lag here).

## First builder step (inherited, unchanged)

The measurement debt is the same one git8 named: the landing queue record has
no enqueue timestamp (`superleader/landing_queue.py`, per git8), so wait vs
service — and hub lag per row — cannot be read from the record itself and
must be reconstructed by replay. Until that lands, the replay + two-clock
method used here is the substitute; this study proposes no new field of its
own and no code change.

## Sources

In-threshold dated sources: 9 rows (tool/API 5, method 4; 10 dated
occurrences, as source 1 carries its replay window date as well as its source
date). External rows are as catalogued in the predecessor studies cited and
were not re-fetched this run; that is stated, not hidden.

| # | Source | Date | URL / identifier | Age class |
|---|---|---|---|---|
| 1 | This clone `git log main --first-parent` committer replay, window 2026-12-11T01:50Z-02:45Z (clusters, gaps, numstat sizes) | 2026-12-11 | git log --format=%cI (local) | tool, within 60d |
| 2 | This row's brief, cycle58 fill23 snapshot (hub window 02:37:16-02:38:46Z, gaps 3-12s, open 52->27, SEEN 150-1765s, seat sequence and anchors) | 2026-12-11 | row t_2612110245541a8597 (hub) | tool, within 60d |
| 3 | This repo: `burst/supervisor.py` SEEN writer (`agent %d s` on green pytest, before READY) | 2026-12-11 | burst/supervisor.py:448 (local) | tool, within 60d |
| 4 | This repo: `superleader/landing_queue.py` (no enqueue timestamp; git8 debt inherited above) | 2026-12-11 | superleader/landing_queue.py (local) | tool, within 60d |
| 5 | This repo: `tools/study_freshness_check.py` (dated-source rules applied to this file) | 2026-12-11 | tools/study_freshness_check.py:30,73-77 (local) | tool, within 60d |
| 6 | Lander wave batching study (Dec-10 two-clock reconciliation; method followed here) | 2026-12-11 | studies/lander-wave-batching-1210.md (local) | method, within 2y |
| 7 | Wave landing order study (board-wave vs merge time boundary) | 2026-12-11 | studies/wave-landing-order-1210.md (local) | method, within 2y |
| 8 | First-SEEN duration drivers study (SEEN semantics; first-vs-last leg bias) | 2026-12-11 | studies/first-seen-duration-drivers-1210.md (local) | method, within 2y |
| 9 | Backpressure: dispatch control for priority-based multi-tenant workflows under multi-resource rate limits (arXiv 2611.02926, as catalogued in the lander-wave-batching study) | 2026-11-02 | https://arxiv.org/abs/2611.02926 | method, within 2y |

Proven math (flagged, any age, kept out of the table so counting stays clean):
Little's law 1961 (backlog built during the 751s pause drains at service rate
once work is present); median-of-gaps robustness to single long waits
(predecessor method).

## Limits

Hub per-row LANDED/SEEN note times and 13 of the 15 SEEN values are not in
this clone or the brief; hub lags are anchored at 3 rows only, and the last
anchor assumes the brief window end is git2's note. The cause of the
cluster-1 vs cluster-2 service-regime difference (F3) is unresolved from
committer evidence. Row ages from row-id decoding are derived under the
predecessor convention, not board timestamps. Open-count bridge 52 -> 27
(15 landed vs 10 scope exits) is sibling git47's question and is not
recomputed here.

## Check

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/ninety-second-drain-1210.md`
- Freshness: `python3 tools/study_freshness_check.py studies/ninety-second-drain-1210.md`
- Suite: `python3 -m pytest -q`
  (outputs recorded in the landing commit message for this row; this
  round the text is carried verbatim in the accompanying test and
  temp-applied for the CHECK, then removed)

## FILES
studies/ninety-second-drain-1210.md (new)
'''
# --- END studies/ninety-second-drain-1210.md (READY-PATCH) ---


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


def test_drain_gaps_spans_and_clusters_recompute():
    drain = [8, 11, 24, 13, 15, 14, 19, 18, 16, 21, 22, 17, 24, 16]
    assert (sum(drain), statistics.median(drain), round(statistics.mean(drain), 1)) == (238, 16.5, 17.0)
    assert (min(drain), max(drain)) == (8, 24)
    first10 = [13, 19, 16, 21, 20, 23, 13, 26, 16]
    assert (sum(first10), statistics.median(first10)) == (167, 19)
    assert sum(first10) + 18 + sum(drain) == 423  # 18s gap before drain row 1
    assert 238 - (432 - 284) == 90
    assert "8, 11, 24, 13, 15, 14, 19, 18, 16, 21, 22, 17," in STUDY_TEXT
    assert "positions 11-25" in STUDY_TEXT


def test_two_clocks_anchors_and_compression():
    assert "432 -> 371 -> 284s" in STUDY_TEXT
    assert "238 − (432 − 284) = 90s" in STUDY_TEXT
    assert "104s on git" in STUDY_TEXT and "43s on hub" in STUDY_TEXT
    for anchor in ("`1224c704bb4d`", "`4a907e63288a`", "`73c9ce94efed`",
                   "t_26121100244990c59e", "t_2612102119507a8baa",
                   "t_261211005341da4537"):
        assert anchor in STUDY_TEXT, anchor


def test_composition_insertions_recompute():
    ins = [125, 269, 133, 163, 313, 282, 373, 216, 436, 411, 374, 199, 267, 366, 2]
    assert sum(ins) == 3929
    assert statistics.median(ins) == 269
    assert statistics.median(ins[:14]) == 275.5
    assert "median of the 14 studies 275.5" in STUDY_TEXT
    assert "24 distinct seats" in STUDY_TEXT


def test_seen_tail_endpoints_arithmetic_and_labelling():
    assert 1765 - 150 == 1615
    assert round(1765 / 150, 1) == 11.8
    assert "## Evidence: the SEEN tail (brief endpoints only)" in STUDY_TEXT
    assert "1765s" in STUDY_TEXT and "150s" in STUDY_TEXT
    assert "no distribution, median, or per-seat ranking can" in STUDY_TEXT


def test_ranked_recipe_first_is_do_first():
    assert "## Ranked recipe for the leader (first = do first)" in STUDY_TEXT
    assert "1. **Report both clocks with the lag delta, every time.**" in STUDY_TEXT


def test_files_of_brief_root_cause_measured():
    assert files_of("## FILES\nOne file per seat as allocated above.\n") == ["One"]
    assert files_of("## FILES\n- git22 -> studies/ninety-second-drain-1210.md\n") == ["git22"]
    assert files_of("## FILES\nstudies/ninety-second-drain-1210.md (new)\n") == [
        "studies/ninety-second-drain-1210.md"]
    assert "## FILES\nstudies/ninety-second-drain-1210.md (new)" in STUDY_TEXT


def test_scope_note_answers_round2_fix():
    assert "burst_lander round 2" in STUDY_TEXT
    assert "READY-PATCH" in STUDY_TEXT
    assert "DECIDED:" in STUDY_TEXT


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
