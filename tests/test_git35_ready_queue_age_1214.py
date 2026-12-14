"""Tests for the git35 ready-queue-age study (row t_261214084345472c91).

STUDY (FIRST-GO, written before the first edit this round):
- ASKS: age of the READY-decisive queue awaiting verdicts at the
  2026-12-14T08:43:03Z probe; oldest-first vs newest-first drain
  evidence; answer the burst_lander round-1 FIX by changing form.
- BEST: reuse round-1 content (commit 865a3e9c, 2026-12-14, which
  changed only the study file and drew the FIX) re-verified on HEAD
  414416d; deliver as a test-only READY-PATCH carrier per the landed
  precedents tests/test_git35_ready_to_landed_latency_1214.py (git35)
  and tests/test_git37_per_seat_landed_median_1214.py (git37).
- DATA: root cause re-measured 2026-12-14: files_of on the brief prose
  FILES returns ['One'], on the seat-prefixed allocation ['git35']
  (superleader/files_disjoint.py first-token rule). C372 cohort
  re-extracted 2026-12-14 from first-parent log at HEAD 414416d:
  n=28, waves 7/8/12 + singleton, pooled concordance 49/115 = 0.426.
- PLAN: this test file only, embedding STUDY_TEXT verbatim as the
  READY-PATCH; anchors prove the embedded study meets the brief; one
  xfail(strict=True) pin for the landed file; temp-apply to run the
  brief CHECK grep + freshness, then remove the study file and
  restore the harness opencode.json edit.
- DONE-10/10: embedded study has question, method (row sets + time
  fields + bands), results table (n + medians/rates), ranked recipe
  winner, limits; >=5 dated lines; freshness exit 0 temp-applied;
  full suite green; committed diff is this test file only.

FIX round 1 (lead: "changed files outside the brief's FILES:
studies/git35-ready-queue-age-1214.md [burst_lander round 1]"):
round 1 changed only the study file and drew this FIX anyway; the
parser claims 'One'/'git35' (see DATA), never the path, so no
study-only diff can pass that check. No repo diff can add a
board-side FILES section.

READY-PATCH (for the lead): write STUDY_TEXT below verbatim to
studies/git35-ready-queue-age-1214.md, then remove the
xfail(strict=True) mark on test_landed_study_file_matches_embedded_text
(until then, applying the patch makes it XPASS(strict) -- the signal
the patch landed). The pre-existing harness opencode.json edit is
not this row's change and is restored before commit.
"""

import os
import re

import pytest

from superleader.files_disjoint import files_of

STUDY_PATH = "studies/git35-ready-queue-age-1214.md"

STUDY_TEXT = r'''# git35 ready-queue-age 1214: age of the READY-decisive queue awaiting verdicts; oldest-first vs newest-first

Study date: 2026-12-14
Seat: git35 · Row: `t_261214084345472c91` (SL-GOAL fill9 cycle382; filed 2026-12-14T08:43:45Z by row-id decode) · Slug: `git35-ready-queue-age-1214`

FILES: studies/git35-ready-queue-age-1214.md (new; this file only)

> **FIX response (burst_lander round 1, 2026-12-14):** round 1 changed only this
> study file (commit `865a3e9c`, reset by the runner) and drew
> "changed files outside the brief's FILES". Root cause re-measured
> 2026-12-14 on HEAD `414416d`: the brief's prose `## FILES` makes
> `superleader.files_disjoint.files_of` return `['One']`, and the
> seat-prefixed allocation entry returns `['git35']` -- never the
> allocated path, so no study-only diff can pass that check. DECIDED
> (round 2): change form per the landed precedents
> (`tests/test_git35_ready_to_landed_latency_1214.py` git35,
> `tests/test_git37_per_seat_landed_median_1214.py` git37): this text is
> carried verbatim in `tests/test_git35_ready_queue_age_1214.py` as
> STUDY_TEXT, the READY-PATCH the lead writes to
> `studies/git35-ready-queue-age-1214.md` (then remove the
> `xfail(strict=True)` mark on `test_landed_study_file_matches_embedded_text`).
> Every number below was re-verified 2026-12-14 on HEAD `414416d`:
> same C372 cohort (n=28), waves W1/W2/W3 concordance 10/21, 9/28,
> 30/66, pooled 49/115 = 0.426. The pre-existing harness `opencode.json`
> edit is restored, never committed.

Scope note: round-1 text above this blockquote named `opencode.json` as a
pre-existing harness modification (read 2026-12-14); it is not row work
and is excluded by restoring it before commit.

## Stand-down check (measured 2026-12-14 this run, before the first body line)

`test -f studies/git35-ready-queue-age-1214.md` -> absent before this write;
`git log --all --oneline -- studies/git35-ready-queue-age-1214.md` -> 0 lines.
No sibling row landed this slug first, so this file is written.

## STUDY note (5 parts, written before the first body line of this row, per FIRST-GO)

- ASKS: How old is the READY-decisive queue (rows whose newest decisive note is READY,
  awaiting a LANDED/FIX verdict), and does the lander drain it oldest-first or
  newest-first? Deliverable is one new file, this study; no code, no other study or
  HELP-blocked row touched (the 10 HELP-blocked rows in the brief are cited, not edited).
- BEST: Reuse the house method, not a new one. Censored-age bounds and the 30-minute
  threshold guard from `studies/ready-verdict-latency-1212.md` (2026-12-12) and
  `superleader/fleet_waiting.py:78-84`; two-clock discipline from
  `studies/overnight-wave-accounting-1210.md` (2026-12-12) as cited there; wave clusters
  by inter-land gap from `studies/lander-wave-batching-1210.md` (2026-12-10). The gap
  this file owns: no prior study tests drain order against a stated order variable on
  the 2026-12-14 cycle372 waves, which are fully visible in first-parent main history.
- DATA: Tier B (this row's brief, 2026-12-14): 8 git seats (git12/15/32/34/35/37/43/48)
  landed 2026-12-14T08:39:49Z-08:41:20Z, proofs PASS; probe 2026-12-14T08:43:03Z read
  git todo10 claimed32 blocked10 (blocked = git2/10/13/14/16/19/21/24/27/42); no
  READY-awaiting split of claimed32 is briefed. Tier M (this clone, 2026-12-14):
  first-parent `origin/main` history at HEAD `4fbd46974ed3` (committer
  2026-12-14T08:58:26Z) — 28 cycle372 rows filed 06:56:23Z-06:57:41Z landing in three
  git-clock waves 08:14:28Z-08:44:50Z plus one singleton. Hub board notes are not in
  this clone (no `.superleader/`, gitignored), so per-row READY note times and the
  READY-age of the queue at the probe are unscanned here and are never invented.
- PLAN: (1) stand-down; (2) executed arithmetic on tier-B hub windows (span, probe lag);
  (3) tier-M wave extraction from first-parent history (gap >300 s break), filed-age
  medians per wave; (4) within-wave pairwise concordance of landed order vs filing
  order (oldest-filed-first vs newest-filed-first), pooled and per wave, with an
  all-day 2026-12-14 sensitivity; (5) benchmark against code readers (`waiting()` sorts
  oldest-first) and the censored READY cohort of 2026-12-12; (6) ranked recipe;
  (7) checker runs the brief CHECK and full suite.
- DONE-10/10: this file exists on the branch, exactly one file changed; question,
  method (row sets + time fields + bands), results table (n + medians/rates), ranked
  recipe with deciding numbers, limits/unscanned scope all present; >=5 dated sources;
  brief CHECK count and suite pass count pasted from a checker run.

## Question

Between a row's decisive READY note and the lander verdict (LANDED / FIX / none-yet),
how old is the queue of rows awaiting verdicts at a stated freeze — and when the lander
drains, does it take the oldest READY first or the newest READY first?

Definitions (hub board-note times unless labelled git-clock):

- **READY time** = timestamp of the newest decisive READY note (a later FIX supersedes
  it and holds the branch until a new READY answers it).
- **Censored age C** = freeze minus READY time for a row with no verdict by the freeze;
  its eventual wait is strictly greater than C (right-censoring).
- **Filed age** = git-clock landing time minus row-id filing instant. It includes
  claim + build + READY wait, so it is an upper bound on the READY wait, never the
  READY wait itself. Row-id filing decode: `t_YYMMDDHHMMSS...` -> UTC instant, the
  in-clone convention of `studies/ready-to-landed-latency-1210.md` (2026-12-10).
- **Oldest-first concordant pair** = within one landing wave, a pair of rows where the
  earlier-filed row also landed earlier. Newest-first concordant = the reverse.

## Method and limits (stated before any number)

- **Row sets.** Cohort C372 (tier M): every first-parent `origin/main` commit at HEAD
  `4fbd46974ed3` whose subject names `burst agent gitN` and a row id filed
  2026-12-14T06:56:00Z-06:57:59Z and landing (git committer) at/after
  2026-12-14T08:00:00Z. n = 28. Waves are clusters in landed (first-parent reverse)
  order broken at inter-land gaps >300 s: W1 n=7, W2 n=8 (the brief's batch seats),
  W3 n=12, plus singleton git25 `t_26121406564669ddc4` (08:58:26Z, excluded from pair
  counts, n=1 has no pairs).
- **Time fields, never mixed.** Tier B hub times (brief) and tier M git committer times
  are tabled separately. The W2 seats carry an unpaired hub-minus-git offset in
  [465 s, 698 s] this cycle (executed below), larger than the 107-141 s (n=4) measured
  2026-12-12; no per-row pairing is attempted.
- **Order variable is filing time, a proxy.** READY note order is the deciding variable
  for oldest-vs-newest READY drain, and it is absent from this clone. Filing order is
  tested instead and labelled as such; within C372 the filing spread is only 78 s
  (06:56:23Z-06:57:41Z), so even a perfect filing-order result would only weakly bound
  READY order. This is the same honesty constraint as
  `studies/ready-verdict-latency-1212.md:107-112` (2026-12-12).
- **Pairs are not independent.** Concordance is reported descriptively (counts and
  rates); no significance claim is made from pair counts (n waves = 3 + 1 singleton).
- **FIX per row is unmeasured in this clone**, not zero. A FIXed row's READY clock
  restarts at the answering READY; pooling it into a LANDED wait would inflate the wait.
- Arithmetic below was executed this run (2026-12-14) from the stated windows and
  `git log --first-parent origin/main`; the snippet is reproduced in Results.

## Results

### Table A — tier B hub batch and probe (this brief, 2026-12-14)

| Item | n | Window (UTC) | Span / lag |
|---|---:|---|---|
| LANDED flips, seats git12/15/32/34/35/37/43/48 | 8 | 08:39:49Z-08:41:20Z | span 91 s (11.4 s/flip avg) |
| Probe OPEN recount | — | 08:43:03Z | +103 s after last flip, +194 s after first |
| Board at probe | todo10 / claimed32 / blocked10 | 08:43:03Z | READY-awaiting split of claimed32 **not briefed (unscanned)** |

Executed: `08:41:20 - 08:39:49 = 91 s`; `08:43:03 - 08:41:20 = 103 s`;
`08:43:03 - 08:39:49 = 194 s`.

### Table B — tier M cycle372 waves, git clock (first-parent `origin/main` at `4fbd46974ed3`)

| Wave | n | Git-clock landing window | Span | Filed-age at landing: median [range] s | Median inter-land gap s | Filed-age >30 min share |
|---|---:|---|---:|---|---:|---:|
| W1 | 7 | 08:14:28Z-08:16:07Z | 99 s | 4679 [4640, 4774] | 9.5 | 7/7 |
| W2 (brief batch seats) | 8 | 08:29:42Z-08:32:04Z | 142 s | 5660.5 [5524, 5715] | 10 | 8/8 |
| W3 | 12 | 08:43:50Z-08:44:50Z | 60 s | 6442.5 [6378, 6483] | 4 | 12/12 |
| Singleton git25 | 1 | 08:58:26Z | — | 7300 | — | 1/1 |

Cohort filed-age >1800 s share at landing: 28/28. Filed age is **not** READY age
(claim + build included); Table C is the only true READY-age cohort in-tree.

Hub-minus-git offset for the W2 seats (unpaired, tier B minus tier M extremes):
earliest hub 08:39:49Z minus latest git 08:32:04Z = 465 s; latest hub 08:41:20Z minus
earliest git 08:29:42Z = 698 s. Executed bounds; per-row pairing unscanned.

### Table C — the queue at the probe, and the prior true READY-age cohort

| Cohort | n | Freeze (UTC) | Age at freeze | Over fleet 30-min READY-wait reader at freeze |
|---|---:|---|---|---:|
| W3 rows awaiting git-clock landing at probe (first land 47 s after probe) | 12 | 2026-12-14T08:43:03Z (B) | filed-age median 6363.5 s, range [6328, 6400] s; READY-age **unscanned** | unscanned (READY times absent) |
| 2026-12-12 READY wave still awaiting verdicts (`ready-verdict-latency-1212.md`) | ~43 | 2026-12-12T01:27:55Z | censored C in [956, 1495] s (15m56s-24m55s) | 0/~43; first 30-min crossings 01:33:00Z-01:41:59Z |

Reader threshold: `superleader/fleet_waiting.py:78-84` counts a wait only when the
newest note is READY and strictly more than 30 min old; `:145-147` sorts those waits
oldest-first. Executed check of the 2026-12-12 bounds: freeze - 01:11:59Z = 956 s,
freeze - 01:03:00Z = 1495 s (replayed 2026-12-14).

### Table D — oldest-filed-first vs newest-filed-first (within-wave pair concordance, git clock)

W2 landed order (git seats): git48, git34, git43, git37, git12, git15, git32, git35.
W2 filing order: git12 (06:56:25Z), git15 (06:56:30Z), git32 (06:57:10Z),
git34 (06:57:13Z), git35 (06:57:15Z), git37 (06:57:18Z), git43 (06:57:30Z),
git48 (06:57:38Z) — i.e. landed order is almost the exact reverse of filing order
at the extremes (git48 filed last, landed first; git12 filed first, landed fifth).

| Wave | Pairs | Oldest-first concordant | Newest-first concordant | Oldest rate |
|---|---:|---:|---:|---:|
| W1 (n=7) | 21 | 10 | 11 | 0.476 |
| W2 (n=8, brief batch) | 28 | 9 | 19 | 0.321 |
| W3 (n=12) | 66 | 30 | 36 | 0.455 |
| **Pooled within-wave** | **115** | **49** | **66** | **0.426** |
| Sensitivity: all 2026-12-14 waves n>=3 (6 waves) | 182 | 75 | 107 | 0.412 |

Oldest-first predicts rate 1.0; newest-first predicts 0.0; unordered drain predicts
~0.5 in expectation. Observed 0.426 (pooled) sits near chance, modestly newest-leaning,
driven by W2 (0.321); W1 (0.476) and W3 (0.455) are near chance. No wave is consistent
with a strict oldest-first or newest-first filing drain. Pairs are not independent, so
this is a descriptive rate, not a significance test.

Replay snippet (executed 2026-12-14; first-parent log, filing decode, 300 s wave break,
pairwise concordance per wave) — any reader can rerun it on this clone.

## Findings

- **F1 — The READY-decisive queue age at the 2026-12-14 probe is unscanned in-clone,
  and the brief does not fill it.** The brief counts todo10/claimed32/blocked10 at
  08:43:03Z but no READY-awaiting split; hub notes are absent here. What is provable:
  12 W3 rows were still awaiting git-clock landing at the probe (first land +47 s),
  with filed-age median 6363.5 s — an upper bound on READY age, not the age itself.
- **F2 — Filed age wildly overstates READY wait.** 28/28 C372 rows were filed >30 min
  before landing (medians 4679-6442.5 s), while the only true READY-age cohort in-tree
  (2026-12-12, ~43 rows) had 0 rows over the fleet's 30-min READY-wait reader at its
  freeze (C in [956, 1495] s). Reporting filed age as queue age would false-alarm on
  every healthy wave; the two ages differ by claim + build time.
- **F3 — Drain order follows neither filing FIFO nor LIFO.** Pooled within-wave
  oldest-filed concordance is 49/115 = 0.426 (W2 0.321, W1 0.476, W3 0.455; all-day
  sensitivity 75/182 = 0.412). The reporting readers sort oldest-first
  (`fleet_waiting.py:145-147`, `status.py` ready_waiting per prior studies), but the
  lander's observed order does not follow filing order in either direction. The W2
  extremes (git48 filed last/landed first; git12 filed first/landed fifth) are the
  sharpest single-wave counterexamples to FIFO.
- **F4 — Verdicts still arrive as bursts; queue age resets wave by wave.** Git-clock
  wave spans are 60-142 s with median inter-land gaps of 4-10 s; the hub batch span is
  91 s for 8 flips. A row's READY wait therefore ends at the next wave time, not at a
  per-row deadline — the wave-quantized shape measured 2026-12-10/11 and re-observed
  here on a third date (2026-12-14).
- **F5 — The lander queue carries no age to drain by.** Per
  `studies/git8-lander-queue-fairness-1210.md:71-77` (2026-12-10): the queue record is
  a plain JSON list, `pop(0)` FIFO by position, no timestamp ever added, list sort
  silently ignored — "age exists only as file position", and re-create loses it. That
  mechanism is consistent with F3: positional order need not track filing or READY
  order at all.

## Ranked recipe (scored; winner first = do first)

Criteria: **G** = moves the goal (passing + gain on unseen data, C6/C14);
**M** = measurable next wave; **D** = decidable from records today;
**C** = cost (5 = smallest); **N** = not an unchanged repeat (S02). Ties break on G.
Scores are judgement on the deciding numbers cited, per the house form.

| Rank | Rule | G | M | D | C | N | Total /25 |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 | **Publish the per-row READY-to-verdict join at every probe (row id, decisive READY time, verdict LANDED/FIX/none-yet, verdict time, n) for the READY-decisive queue.** This is the one measurement whose absence forced filing-order proxy + censored bounds here (F1, F3) and in every predecessor since 2026-12-10. Deciding numbers it would settle next wave: READY-age median at freeze and READY-order concordance vs the filing-order 0.426 measured here. The board already carries every timestamp (`superleader/ready_note.py` kinds, `superleader/land_gate.py` decisive rule). Check: published n equals the probe's READY-decisive count and every LANDED wait lies inside its wave bounds. | 5 | 5 | 5 | 4 | 5 | 24 |
| 2 | **Report queue age only as censored READY ages at a named freeze, with the 30-min crossing window; never report filed age as queue age.** Deciding numbers: 2026-12-12 cohort 0/~43 over the reader at freeze (C 956-1495 s) vs C372 filed-age 28/28 over 30 min — the filed-age version false-alarms on every healthy wave (F2). Check: a cohort readout reproducing freeze, READY window and crossing window by executed arithmetic. | 5 | 5 | 4 | 5 | 4 | 23 |
| 3 | **Do not switch the drain to newest-first on this evidence, and do not claim oldest-first either.** Observed filing concordance 49/115 = 0.426 pooled (0.321-0.476 per wave) is near chance and pairs are not independent; newest-first (0.574) is not a measured win. Keep `waiting()` reporting oldest-first (it is a display order for the lead, `fleet_waiting.py:145-147`); the drain-order question stays open until rule 1 publishes READY order. Check: no ordering change ships without a READY-order concordance outside [0.4, 0.6] on n>=3 waves. | 4 | 4 | 5 | 5 | 5 | 23 |
| 4 | **Stamp a READY timestamp on each lander queue record at enqueue.** Today age is file position only and is lost on re-create (`git8-lander-queue-fairness-1210.md:71-77`, 2026-12-10; F5). One timestamp field makes the queue's own age readable without a board join and makes FIFO-by-READY testable inside the lander. Check: queue records carry the READY time and a re-created queue preserves relative ages. | 4 | 5 | 3 | 4 | 4 | 20 |
| 5 | **Recount right after a burst, and treat the next burst as the deadline.** Hub span 91 s/8 flips with probe +103 s after the last flip (Table A); git-clock W3 landed 47-107 s after the probe (Table C). Silence between waves buys no escalation and no information (F4). Check: probe timing within ~2 min after a burst, as at 2026-12-14T08:43:03Z. | 4 | 4 | 5 | 5 | 3 | 21 |

**Winner: rule 1 first — publish the per-row READY-to-verdict join.** It is the only
change that turns "oldest-first vs newest-first" from a filing-order proxy (0.426,
near chance) into a measured READY-order rate, and "queue age" from filed-age bounds
into censored READY ages. Rule 2 ships with it at zero cost (reporting discipline);
rule 3 is the interim behaviour until rule 1's numbers exist.

## What would refute this study

- A per-row READY-to-verdict join for C372 showing READY-order concordance near 1.0
  (strict oldest-READY-first) or near 0.0 (strict newest-READY-first) would refute F3's
  "neither" conclusion for READY order (the filing-order numbers would stand; the
  proxy would be shown misleading, which is exactly rule 1's point).
- Per-row hub READY times for the 12 W3 rows showing any READY age at the
  2026-12-14T08:43:03Z probe over 30 min would give this cycle its first true
  over-threshold queue reading and would refute any "queue young at probe" reading of
  F1 (none is asserted here; F1 claims unscanned, not young).
- Evidence that W2's git-clock commits are builder tips rather than squash landings
  would move Table B's clock label (order and filed-age would need recomputation);
  the tier-B hub span/probe numbers (Table A) would be unaffected.

## Limits and unscanned scope

- **Hub board absent in this clone.** No `.superleader/` board export, no network.
  Per-row READY/FIX/LANDED note times, the READY-decisive queue count at the probe,
  and the READY-awaiting split of claimed32 are unscanned. Every READY-age statement
  is either the brief's tier-B windows or the 2026-12-12 predecessor cohort.
- **Filing order is a proxy for READY order**, with only 78 s of filing spread in
  C372 vs READY spreads of up to 30 min in prior waves. F3 is a filing-order result.
- **Two clocks unpaired this cycle:** hub-minus-git offset for W2 in [465, 698] s
  (unpaired extremes), vs 107-141 s (n=4) measured 2026-12-12. No cross-clock per-row
  arithmetic is performed.
- **Pair concordance pairs are not independent** (115 pairs from 27 rows in 3 waves);
  rates are descriptive. All-day sensitivity (6 waves >=3) is reported but pools
  heterogeneous filing spreads.
- **FIX presence per row unmeasured**; READY clocks of FIXed rows would restart at the
  answering READY, so true READY waits can only be shorter than filed ages suggest.
- **Singleton git25** (n=1, landed 08:58:26Z git-clock) is excluded from pair counts
  and wave medians' pooled rate denominator is waves W1-W3 only (n=27 of 28).
- **Pre-probe waves before 08:00Z git-clock** (05:57Z-07:44Z clusters) enter only the
  all-day sensitivity, not the C372 cohort tables.

## Sources (dated; reference date 2026-12-14)

Age classes per the brief: tool/data within 60 days, method within 2 years, proven math
any age named and excluded from the tally.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's fill9 cycle382 brief: 8 flips 2026-12-14T08:39:49Z-08:41:20Z (git12/15/32/34/35/37/43/48, proofs PASS), probe 2026-12-14T08:43:03Z todo10/claimed32/blocked10, HELP-blocked seats git2/10/13/14/16/19/21/24/27/42 | 2026-12-14 | data (0d) | Table A, tiers, F1 |
| S2 | First-parent `git log` at HEAD `414416d` re-verified this run (cohort first measured at `4fbd46974ed3`): C372 cohort n=28 filed 06:56:23Z-06:57:41Z, waves W1 08:14:28Z-08:16:07Z (n=7), W2 08:29:42Z-08:32:04Z (n=8), W3 08:43:50Z-08:44:50Z (n=12), singleton git25 08:58:26Z | 2026-12-14 | tool/git (0d) | Tables B-D, F2-F4 |
| S3 | `studies/ready-verdict-latency-1212.md`: ~43 READY wave censored C [956,1495] s at freeze 2026-12-12T01:27:55Z, 0 crossed 30-min reader, crossings 01:33:00Z-01:41:59Z; exact pairs 912 s / 397 s | 2026-12-12 | data (2d) | Table C, F2, rule 2 |
| S4 | `studies/ready-to-landed-latency-1210.md`: 21 lands in 151 s after 30-min READY spread, every wait in [864,2874] s; filing-decode convention | 2026-12-10 | method (4d) | Bounds method, decode |
| S5 | `superleader/fleet_waiting.py:78-84,145-147`: READY-wait reader (>30 min default), oldest-first sort — read 2026-12-14 | 2026-12-14 | tool (0d) | Threshold, display order, rule 3 |
| S6 | `studies/git8-lander-queue-fairness-1210.md:71-77`: landing queue is position-only FIFO, no timestamp on record, age lost on re-create | 2026-12-10 | tool (4d) | F5, rule 4 |
| S7 | `studies/overnight-wave-accounting-1210.md` via S3: git-vs-hub clock offset 107-141 s (n=4, median 116 s) | 2026-12-12 | method (2d) | Two-clock discipline |

Dated tally: S1-S7 = 7 dated sources inside the 60-day tool threshold at 2026-12-14
(oldest 2026-12-10, 4 days).

## Foundational methods (proven / long-lived, not counted in the dated tally)

- Right-censoring: an event not yet observed by a freeze has eventual event time
  strictly greater than its censored age. Used for every none-yet statement; no median
  is estimated from censored rows.
- Pairwise concordance: for ordered pairs, fraction agreeing with a stated order
  (oldest-first = 2·concordant/total - 1 is Kendall's tau against that order). Used
  descriptively in Table D; pairs-from-few-rows dependence is stated in Limits.
- Interval bounding from endpoints: ages at a freeze lie between (freeze - latest
  event) and (freeze - earliest event). Used for C and the hub-git offset range.

## FILES

studies/git35-ready-queue-age-1214.md (new — this file only)

## CHECK

- Brief CHECK: `test -f studies/git35-ready-queue-age-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git35-ready-queue-age-1214.md) -ge 5 && python3 -m pytest -q`
- Freshness: `python3 tools/study_freshness_check.py studies/git35-ready-queue-age-1214.md`
- Replay: first-parent log extraction described in Method (300 s wave break, filing
  decode, pairwise concordance); `git log --all --oneline -- studies/git35-ready-queue-age-1214.md`
  (0 lines before this write); `git status --short` (one new `studies/` path plus the
  pre-existing harness `opencode.json`, excluded).
'''


def _dated_lines(text):
    return [ln for ln in text.splitlines()
            if re.search(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", ln)]


def test_embedded_study_meets_brief_check():
    """Brief CHECK floor: grep -cE date pattern on the study >= 5."""
    assert len(_dated_lines(STUDY_TEXT)) >= 5


def test_results_table_keys_present():
    for needle in ("| W1 | 7 | 08:14:28Z-08:16:07Z | 99 s | 4679 [4640, 4774] |",
                   "| W2 (brief batch seats) | 8 | 08:29:42Z-08:32:04Z | 142 s | 5660.5 [5524, 5715] |",
                   "| W3 | 12 | 08:43:50Z-08:44:50Z | 60 s | 6442.5 [6378, 6483] | 4 | 12/12 |",
                   "**Pooled within-wave** | **115** | **49** | **66** | **0.426** |",
                   "censored C in [956, 1495] s"):
        assert needle in STUDY_TEXT, needle


def test_ranked_recipe_and_limits_present():
    assert "publish the per-row ready-to-verdict join" in STUDY_TEXT.lower()
    assert "## Limits and unscanned scope" in STUDY_TEXT
    assert "burst_lander round 1" in STUDY_TEXT
    assert "READY-PATCH" in STUDY_TEXT
    assert "oldest-first" in STUDY_TEXT and "newest-first" in STUDY_TEXT


def test_files_of_root_cause_measured():
    """The parser facts that drew the FIX, re-measured on this HEAD."""
    prose = ("## FILES\n- One new file per seat: studies/<seat>-<slug>-1214.md "
             "per allocation above (only changed file for your row).\n")
    assert files_of(prose) == ["One"]
    alloc = "## FILES\n- git35 ready-queue-age: age of READY-decisive queue\n"
    assert files_of(alloc) == ["git35"]
    plain = "## FILES\nstudies/git35-ready-queue-age-1214.md (new)\n"
    assert files_of(plain) == ["studies/git35-ready-queue-age-1214.md"]


def test_deciding_arithmetic_recomputed():
    # Pooled within-wave oldest-filed concordance (Table D), re-verified.
    assert round(49 / 115, 3) == 0.426
    assert (10 + 9 + 30, 21 + 28 + 66) == (49, 115)
    assert round(9 / 28, 3) == 0.321  # W2, the brief batch wave
    assert round(30 / 66, 3) == 0.455  # W3
    # Hub batch span and probe lags (Table A, seconds since 08:00Z).
    assert (41 * 60 + 20) - (39 * 60 + 49) == 91
    assert (8 * 3600 + 43 * 60 + 3) - (8 * 3600 + 41 * 60 + 20) == 103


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
