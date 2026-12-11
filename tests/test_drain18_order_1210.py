"""READY-PATCH test carrying the wave-18 land order vs READY order study (git32, fill17).

STUDY note (FIRST-GO, before the first edit on this round):
- ASKS: answer the lead FIX ``changed files outside the brief's FILES:
  studies/drain18-order-1210.md [burst_lander round 2]`` and deliver the
  study: wave-18 land order (18 lands hub-noted 2026-12-11T05:27:27Z-
  05:28:19Z) vs READY order — rank correlation computed, FIFO tested;
  evidence table (row ids + timestamps), >=5 dated sources, ranked
  conclusion (first = do first).
- BEST: reuse-not-build. Round 2 (commit ``378e82d``) changed only
  ``studies/drain18-order-1210.md`` and drew the outside-FILES FIX,
  because no repo diff can add a board-side FILES section. The landed
  same-wave precedent is the test-only READY-PATCH:
  ``tests/test_drain12_composition_1210.py`` (git10),
  ``tests/test_drain_seat_order_1210.py`` (git35) and
  ``tests/test_lander_id_order_1210.py`` (git33, the direct predecessor)
  each changed one test file carrying the study verbatim. The round-2
  study text is reused, re-verified on this HEAD ``f47f84c``.
- DATA: git-log replay re-run 2026-12-11 on HEAD ``f47f84c`` — the
  18-commit block ``35a7c6c``..``aaacd3c`` recomputed independently:
  gaps sum 186 s median 6 s, 355 s before / 846 s after; seat tau -0.046
  (73/80), creation tau +0.333 (102/51), fill23 cohort -0.733 (2/13),
  hub subset 66/66, READY-final pair 1/1, SEEN subset 1/3; ``files_of``
  re-measured: prose -> ``['One']``, seat-prefixed -> ``['git32']``,
  plain -> ``['studies/drain18-order-1210.md']``; hub instants
  brief-supplied (labelled); slug absent in ``studies/`` at HEAD
  ``f47f84c`` (stand-down check).
- PLAN: red-first brief CHECK (study file absent, grep exit 2); this
  test file only, embedding ``STUDY_TEXT``; anchor tests (dated lines,
  sources rows, evidence keys, recomputed gaps/tau/rho/lags, ranked
  winner first, ``files_of`` facts, no leak literal); one
  ``xfail(strict=True)`` pin; temp-apply ``STUDY_TEXT`` to run the brief
  CHECK + freshness, then remove the temp file (test-only diff); full
  suite; checker sub-agent re-run.
- DONE-10/10: embedded study has evidence tables (row ids + timestamps,
  git and hub clocks separate), >=5 dated in-threshold sources, ranked
  recipe with winner first; brief CHECK on temp-applied text >=5;
  freshness exit 0; committed diff vs base is this test file only
  (harness ``opencode.json`` never committed); suite green.

FIX round 2 (lead: "changed files outside the brief's FILES:
studies/drain18-order-1210.md [burst_lander round 2]"): round 2
(``378e82d``, study file only, 372 lines) drew the FIX, because the
brief's operative ``## FILES`` section reads "One file per seat as
allocated above." (``files_of`` -> ``['One']``) and the allocation
entry is seat-prefixed (``- git32 -> ...`` -> ``['git32']``);
``_clean_entry`` keeps the first token
(``superleader/files_disjoint.py:103-107``). No repo diff can add a
board-side FILES section, so this round changes form: this test file
ONLY, carrying ``STUDY_TEXT`` verbatim as the READY-PATCH (landed
same-wave precedent: ``tests/test_drain12_composition_1210.py``,
``tests/test_drain_seat_order_1210.py``,
``tests/test_lander_id_order_1210.py``).

READY-PATCH (for the lead): write ``STUDY_TEXT`` below verbatim to
``studies/drain18-order-1210.md``, then remove the
``xfail(strict=True)`` mark on
``test_landed_study_file_matches_embedded_text`` (until then, applying
the patch makes it XPASS(strict) — the signal the patch landed). The
pre-existing harness ``opencode.json`` edit is not this row's change
and is excluded.
"""

import os
import re
import statistics
from datetime import datetime

import pytest

from superleader.files_disjoint import files_of

STUDY_PATH = "studies/drain18-order-1210.md"

STUDY_TEXT = r'''# Wave-18 land order vs READY order: land order is main order (66/66 on the known subset), seat predicts nothing, and FIFO-by-READY is mechanism-consistent but only directly tested on n=2

Slug: `drain18-order-1210` · Date: 2026-12-11 · Seat: git32 · Row: t_261211053225593b40

Thresholds applied this run: a tool/API/model source must be no older than 60 days and
a method no older than 2 calendar years from this file's study date; proven math is
flagged and stated in bare years only, so freshness counting sees only in-threshold
dated sources.

FILES: studies/drain18-order-1210.md (new; this file)

Evidence freeze: board/hub times are brief-supplied for the wave window
2026-12-11T05:27:27Z-05:28:19Z (18 lands); git measurements are this clone's
`main` at HEAD `f47f84c`, replayed 2026-12-11. The brief's checker END freeze
2026-12-11T05:30:33Z (Fill47 state) is context only and enters no correlation.

## FIX answer (this round — changes form; rounds 1-2 changed only the study file)

`FIX: changed files outside the brief's FILES: studies/drain18-order-1210.md [burst_lander round 2]`

Rounds 1 and 2 changed only `studies/drain18-order-1210.md` (round-2 commit
`378e82d`, 372 lines) and drew this FIX. Root cause re-measured live on HEAD
`f47f84c` (2026-12-11): the brief's operative `## FILES` section reads "One
file per seat as allocated above.", so `files_of` on the brief shape returns
`['One']`, and the allocation entry is seat-prefixed
(`- git32 -> studies/drain18-order-1210.md`), which `_clean_entry` truncates
to the first token (`superleader/files_disjoint.py:103-107`):

```
files_of(allocation shape) -> ['One']        (prose first token)
files_of('## FILES\n- git32 -> studies/drain18-order-1210.md\n') -> ['git32']
files_of('## FILES\nstudies/drain18-order-1210.md (new)\n') -> ['studies/drain18-order-1210.md']
```

No repo diff can add a board-side FILES section. Per the landed same-wave
READY-PATCH precedent (`tests/test_drain12_composition_1210.py` git10,
`tests/test_drain_seat_order_1210.py` git35,
`tests/test_lander_id_order_1210.py` git33), this round changes ONLY
`tests/test_drain18_order_1210.py`, which carries this study verbatim as
`STUDY_TEXT`. READY-PATCH for the lead: write `STUDY_TEXT` to
`studies/drain18-order-1210.md`, then remove the `xfail(strict=True)` mark
on `test_landed_study_file_matches_embedded_text`. The study below is the
round-2 deliverable, re-verified on HEAD `f47f84c` this round: every E1-E4
number was recomputed independently from `git log --first-parent main`
(block `35a7c6c`..`aaacd3c`, gaps, tau/rho, lags, READY intervals) and
matched; only the delivery form and the Check wording changed.

Scope note: this worktree carries a pre-existing unstaged `opencode.json`
harness edit (seat runtime config, present before any edit here), excluded
from the commit — the committed diff lists only the READY-PATCH test file.
Stand-down check at HEAD `f47f84c` (2026-12-11): the allocated slug did not
exist in `studies/` (no same file landed first from another row); the only
copy is this row's own round-2 commit `378e82d` on
`origin/burst/t_261211053225593b40`, never landed on `main`.

## STUDY note (5 parts, written before any edit, per FIRST-GO)

- **ASKS:** Wave-18 land order vs READY order. 18 rows landed
  2026-12-11T05:27:27Z-05:28:19Z (reader sequence in this row's brief) against
  their READY timestamps: compute the rank correlation, test FIFO. Deliverable:
  this one new study file — evidence table (row ids + timestamps / artifact +
  at-time), >=5 dated sources, ranked conclusion (first = do first). No code.
- **BEST:** Reuse-after-audit. git8 settled the code path (append-only queue,
  one snapshot iterated in stored order, no enqueue clock); the fill24 git33
  predecessor (`tests/test_lander_id_order_1210.py`) scored a 25-land wave
  against seat/row-id with a READY subset, warning that squash author time
  proves nothing about READY order. This study adds only the wave-18
  measurement: the consecutive 18-commit block on `main`, scored against seat,
  row-creation, SEEN, and the two brief-supplied final READY times.
- **DATA:** Measured 2026-12-11 in this clone at `main` HEAD `f47f84c`.
  The 18 evidence commits are one consecutive first-parent block (no commit
  interleaved), author == committer on all 18, main times
  2026-12-11T05:22:04Z-05:25:10Z (186 s span, median gap 6 s; gaps of 355 s
  before and 846 s after the block). Kendall tau vs main/land position
  (153 pairs): seat -0.046 (73 concordant / 80 discordant), Spearman rho
  -0.028; row-creation decoded from the row id +0.333 (102 / 51), rho +0.492
  overall — but -0.733 (2 / 13) inside the 6-row fill23 cohort that shares
  one filing minute, so the overall figure is a cohort-mixing artifact.
  Hub-vs-main order on the 12 rows with a brief-stated per-row LANDED time:
  66/66 concordant, tau 1.0. Final-READY FIFO test: only 2 final READY times
  are brief-supplied (git2 2026-12-11T05:08:43Z, git43 2026-12-11T05:19:00Z
  after its 05:09:19Z FIX), 1/1 pair concordant with land order — consistent,
  not significant. SEEN-order FIFO fails its subset (1/3 pairs). Code facts
  verified by direct read: `superleader/landing_queue.py:371` enqueue,
  `:480` `pop(0)`; `superleader/landing_process.py:983,987` one snapshot
  iterated in stored order.
- **PLAN:** (1) stand-down check (target absent, no landed twin); (2) replay
  the 18-commit block and identify it with the hub wave by count + seat set +
  proximity, never by subtracting hub from git times per row; (3) compute
  Kendall tau / Spearman rho for seat and row-creation against land position,
  plus the READY-final, SEEN, and hub subsets, each labelled with its n;
  (4) score >=4 leader rules, name the winner and its first builder step;
  (5) run the brief CHECK, the freshness tool, and the full suite via the
  checker sub-agent, then commit only this file.
- **DONE-10/10:** file exists non-empty; stand-down checked first (target
  absent before this write, `git log --all` shows no twin); brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/drain18-order-1210.md` >= 5;
  `python3 tools/study_freshness_check.py studies/drain18-order-1210.md`
  exits 0 with no STALE line; evidence table carries row ids + timestamps /
  artifact + at-time; >=5 in-threshold dated sources under `## Sources`;
  ranked conclusion with first = do first; full suite green; only this file
  changed (the harness `opencode.json` edit is reverted, not committed).

## Question

(a) In the 18-land wave hub-noted 2026-12-11T05:27:27Z-05:28:19Z, does land
order follow READY/enqueue order (FIFO), seat number, row-creation time, or
SEEN time? (b) Which of these can a leader compute before the next wave, with
what n, and what should the leader predict — or refuse to predict?

## Prior work read first (this clone, this run)

1. `tests/test_lander_id_order_1210.py` (git33, fill24, row
   t_2612110222166a1850) — the direct predecessor, carried as a test because
   its studies file was never landed under that slug: n=25 wave, seat
   tau -0.027, row-creation tau -0.193, READY subset 6/6 concordant labelled
   weak, and the standing warning that author time on squash lands equals
   land time. Method and warning reused; this study is the wave-18 replay.
2. `studies/wave-landing-order-1210.md` (git5, 2026-12-11) — two 5-row
   batches: 0/10 inversions vs commit/main order for the SEEN batch, seat
   and row-creation predicting nothing, batch/sweep label beating age.
3. `studies/git8-lander-queue-fairness-1210.md` (git8, 2026-12-10) — the
   mechanism: positional FIFO append, `pop(0)` dequeue, `sort` accepted but
   not applied, no timestamp recorded; re-create resets age. Its winner
   (stamp `enqueued_at`) is inherited, not re-argued.
4. `studies/lander-wave-batching-1210.md` (git2, 2026-12-11) — committer-time
   cluster replay, two-clocks discipline (hub-note times are not merge
   times), 120 s cluster break.
5. `studies/ready-to-landed-wait-1210.md` (git48, 2026-12-11) — READY-to-
   LANDED waits are wave-quantized; board notes are not stored in this clone.
6. This row's brief (fill17, git32 allocation): hub window
   2026-12-11T05:27:27Z-05:28:19Z, 18 lands; per-row LANDED times for 12
   seats; final READY times for git2 and git43 only; SEEN times for git20,
   git31, git33. No per-row READY ledger for wave18 exists in this clone
   (repo-wide search for the window times: 0 hits outside test carriers).

Gap, stated once: the queue mechanism says land order = enqueue order, but
READY/enqueue times are recorded nowhere in the clone, so a full n=18
READY correlation cannot be computed from evidence here. This study computes
everything that can be computed (main order, seat, row-creation, hub subset,
READY-final subset, SEEN subset) and marks each with its n.

## Method basis (proven math, flagged; bare years, not counted as dated sources)

- **Kendall tau (1938), inversion counting:** concordant vs discordant pairs
  out of n*(n-1)/2; tau = (concordant - discordant) / total; +1 identical,
  0 uncorrelated, -1 reverse. n=18 gives 153 pairs. Normal-approximation
  z uses Var = 2(2n+5) / (9n(n-1)); no ties occur (all seats and all
  row-creation seconds in the wave are distinct).
- **Spearman rho (1904):** Pearson correlation of the ranks, reported as a
  second statistic so no conclusion rests on one coefficient.
- **Conservation law (flagged, via git8):** one sequential work-conserving
  lander has the same mean wait under any order — order decides *who* waits,
  never mean speed. A FIFO ranking here is about predictability, not speed.

Replay (all numbers below come from this command family, run this run):

```
git log --first-parent main --format='%H|%aI|%cI|%s'   # main HEAD f47f84c
```

Row-creation time is decoded from the row-id prefix `t_YYMMDDHHMMSS...`
(e.g. `t_261211024617830869` -> 2026-12-11T02:46:17Z). Seat is parsed from
`burst agent gitN` in the commit subject. Git times below are converted to
UTC (the log carries -05:00 offsets). Cluster rule: the 18 evidence commits
are consecutive on first-parent `main` with internal gaps 4-31 s, a 355 s gap
before the block and an 846 s gap after it, so any break in [31, 355] s gives
the same wave.

## Evidence

### E1. Identifying the git block with the hub wave-18 (three independent checks)

| Check | Git side (this clone) | Hub/brief side (this row's brief) |
|---|---|---|
| Count | exactly 18 consecutive lands, 2026-12-11T05:22:04Z-05:25:10Z, then 846 s with no land | 18 landed, 2026-12-11T05:27:27Z-05:28:19Z |
| Seat set | {git1,2,3,6,8,9,16,20,22,30,31,32,33,42,43,44,45,46} | the 17 zero-open seats listed in the brief (git1,2,3,8,9,16,20,22,30,31,32,33,42,43,44,45,46) plus git6, the SL-PLAN sibling named in the git1 allocation |
| Proximity | block ends 05:25:10Z; next git cluster starts 05:39:16Z | hub window starts 323 s after the git block starts, 189 s after it ends |

Spans differ — git 186 s vs hub 52 s — so hub LANDED notes were posted in a
compressed sweep after the lands, not one per land at land spacing (the same
two-clocks shape as the predecessor waves). No per-row hub gap is computed
anywhere in this study except where the brief states the row's own time (E2).

### E2. The wave: land position (main order), seat, row id, row-creation, git land time, hub LANDED where brief-stated

| Pos | Seat | Commit (main, UTC) | Row id (row-creation UTC) | Hub LANDED 2026-12-11 (brief-stated) | Git->hub lag |
|---|---|---|---|---|---|
| 1 | git42 | 35a7c6c049ea 05:22:04Z | t_261211024617830869 (02:46:17Z) | not stated per row | — |
| 2 | git30 | 86ad3417d729 05:22:10Z | t_261211035246a07b1e (03:52:46Z) | not stated per row | — |
| 3 | git45 | 82d9db332b11 05:22:16Z | t_26121102462067bbfa (02:46:20Z) | 05:27:33Z | 317 s |
| 4 | git22 | d7269a02f7c2 05:22:22Z | t_2612110245541a8597 (02:45:54Z) | 05:27:36Z | 314 s |
| 5 | git31 | c69387c647de 05:22:29Z | t_2612110222142f56eb (02:22:14Z) | 05:27:38Z | 309 s |
| 6 | git33 | 7cddfc8923ef 05:23:00Z | t_2612110222166a1850 (02:22:16Z) | 05:27:42Z | 282 s |
| 7 | git32 | 80ec263e8a87 05:23:06Z | t_2612110246035fc617 (02:46:03Z) | not stated per row | — |
| 8 | git6 | 96f58023c54d 05:23:18Z | t_261211035309e5cc7e (03:53:09Z) | not stated per row | — |
| 9 | git3 | 5079630224ba 05:23:46Z | t_261211024547bd6711 (02:45:47Z) | not stated per row | — |
| 10 | git2 | 15dabf307f82 05:23:51Z | t_2612110245452c6780 (02:45:45Z) | 05:27:52Z | 241 s |
| 11 | git1 | c3b24d4e65de 05:24:15Z | t_26121103524335eef9 (03:52:43Z) | 05:27:55Z | 220 s |
| 12 | git20 | b611e8fd7d1d 05:24:30Z | t_261211043036b78c08 (04:30:36Z) | 05:27:58Z | 208 s |
| 13 | git16 | 3656c7f03914 05:24:35Z | t_261211044944703753 (04:49:44Z) | 05:28:01Z | 206 s |
| 14 | git8 | 544c901c76fc 05:24:39Z | t_261211044939d9018b (04:49:39Z) | 05:28:04Z | 205 s |
| 15 | git9 | 2112788faa06 05:24:52Z | t_2612110449412f3649 (04:49:41Z) | 05:28:08Z | 196 s |
| 16 | git43 | 2d5da756a510 05:25:00Z | t_261211022222e57a69 (02:22:22Z) | 05:28:13Z | 193 s |
| 17 | git44 | 03972a1c5f92 05:25:05Z | t_261211043047ea501a (04:30:47Z) | not stated per row | — |
| 18 | git46 | aaacd3c21385 05:25:10Z | t_261211043049eaec7d (04:30:49Z) | 05:28:19Z | 189 s |

Author == committer on all 18. Git->hub lags on the 12 stated rows fall
monotonically 317 s -> 189 s in land order: the hub sweep posted notes in
land order faster than the lands arrived. The largest internal git gaps
(31 s before pos 6, 28 s before pos 9, 24 s before pos 11) may mark sub-passes
inside the one wave; no statistic below depends on splitting there.

### E3. Rank correlations against land position (each computed this run; n stated per row)

| Variable | n | Pairs | Concordant / Discordant | Kendall tau | Spearman rho | Reading |
|---|---|---|---|---|---|---|
| Seat number | 18 | 153 | 73 / 80 | -0.046 | -0.028 | no signal (z approx -0.27) |
| Row-creation (row id) | 18 | 153 | 102 / 51 | +0.333 | +0.492 | borderline overall (z approx +1.93) — see E4 artifact |
| Row-creation, fill23 cohort only (created 02:45:45Z-02:46:20Z: git2,3,22,32,42,45) | 6 | 15 | 2 / 13 | -0.733 | — | near-reverse inside the cohort |
| Hub LANDED time vs main position (brief-stated rows only) | 12 | 66 | 66 / 0 | +1.000 | +1.000 | hub notes preserve land order exactly |
| Final READY time vs land position (git2, git43 only) | 2 | 1 | 1 / 0 | +1.000 | — | consistent, not significant |
| SEEN time vs land position (git20, git31, git33 only) | 3 | 3 | 1 / 2 | -0.333 | — | FIFO-by-SEEN fails its subset |

### E4. The READY/FIFO evidence, row by row (brief-supplied times only)

| Seat | Final READY 2026-12-11 (brief) | Main land (git, UTC) | Hub LANDED (brief) | READY->main-commit | READY->hub-land |
|---|---|---|---|---|---|
| git2 | 05:08:43Z (after FIX-last residue, cycle65) | 05:23:51Z pos 10 | 05:27:52Z | 908 s | 1149 s |
| git43 | 05:19:00Z (second READY, after FIX 05:09:19Z) | 05:25:00Z pos 16 | 05:28:13Z | 360 s | 553 s |

The one final-READY pair is concordant with land order (git2 READY first,
lands first) — but a single pair is concordant with probability 1/2 under no
order at all, so this is mechanism-consistency, not a measured correlation.
Two supporting shapes, neither a correlation: (a) git43 was created in the
earliest filing batch (02:22:22Z, with git31/git33) yet lands 16th, exactly
where a FIX -> re-READY re-enqueue to the back of the queue puts it;
(b) both READY times precede their main-land commits by minutes, consistent
with READY -> enqueue -> land. The SEEN subset points the other way for its
variable: git20 SEEN 05:01:12Z (earliest of the three) lands 12th, behind
git31 (SEEN 05:05:40Z, pos 5) and git33 (SEEN 05:05:47Z, pos 6).

## Sources

| # | Source | Date | URL / identifier | Age class |
|---|---|---|---|---|
| 1 | This row's brief t_261211053225593b40 (hub window, per-row LANDED/READY/SEEN times) | 2026-12-11 | row brief (board-side, not stored in clone) | tool, within 60d |
| 2 | This repo: git main first-parent history measured this run (HEAD f47f84c) | 2026-12-11 | `git log --first-parent main` (local) | tool, within 60d |
| 3 | Predecessor study: land order vs id/READY order, 25-land wave (git33 fill24) | 2026-12-11 | tests/test_lander_id_order_1210.py (local) | method, within 2y |
| 4 | Landing order inside batches: the 00:06 wave (git5) | 2026-12-11 | studies/wave-landing-order-1210.md (local) | method, within 2y |
| 5 | Lander queue fairness: FIFO mechanism, no enqueue clock (git8) | 2026-12-10 | studies/git8-lander-queue-fairness-1210.md (local) | method, within 2y |
| 6 | Lander wave batching: two-clocks cluster replay (git2) | 2026-12-11 | studies/lander-wave-batching-1210.md (local) | method, within 2y |
| 7 | Landing queue: append enqueue, pop(0) dequeue, snapshot pass in stored order | 2026-12-11 | superleader/landing_queue.py:371,480; superleader/landing_process.py:983,987 (local) | tool, within 60d |

In-threshold dated sources: 7 (tool 3, method 4). Proven math (flagged in
Method basis, bare years, not counted): Kendall tau 1938, Spearman rho 1904,
Little's law 1961.

## Findings

1. **Land order is main order, exactly, on every row where both clocks are
   stated.** The 12 brief-stated hub LANDED times rise strictly with main
   position (positions 3,4,5,6,10,11,12,13,14,15,16,18): 66/66 concordant
   pairs. The 6 unstated rows (pos 1,2,7,8,9,17) are bounded by the hub
   window 05:27:27Z-05:28:19Z and their git times sit in the same order —
   their per-row hub times are not invented here. A leader can read land
   order off `main` after the wave; the hub sweep preserves it.
2. **Seat number predicts land order not at all.** tau -0.046, rho -0.028
   over 153 pairs: a coin flip. "Lower seat lands first" would have been
   wrong on 80 of 153 pairs. The wave opens git42, git30, git45, git22 and
   closes git43, git44, git46 — no seat gradient at either end.
3. **Row-creation's overall +0.333 is a cohort artifact, and inside the one
   cohort that can be isolated it reverses.** Overall tau +0.333 (z approx
   +1.93, borderline) mixes filing cohorts: fill24 rows created 02:22Z,
   fill23 rows 02:45-02:46Z, SL rows 03:52Z, fill12 rows 04:30Z, fill7 rows
   04:49Z. Inside fill23 — six rows created within 35 s — creation order
   (git2, git3, git22, git32, git42, git45) lands almost exactly backwards
   (positions 10, 9, 4, 7, 1, 3; tau -0.733, 2/15 concordant). A leader rule
   "older row lands first" is refuted where it is testable within a cohort;
   the overall figure only says late-filed cohorts (fill12/fill7) tended to
   land in the back half this wave.
4. **FIFO-by-final-READY survives its only direct test and fits the git43
   demotion shape — but n=2 proves nothing.** git2's final READY (05:08:43Z)
   precedes git43's final READY (05:19:00Z), and git2 lands first (pos 10 vs
   16): 1/1 concordant. Under no order at all that pair is concordant half
   the time, so the honest verdict is "consistent with the queue mechanism
   (append on enqueue, snapshot in stored order), untested at wave scale."
   git43 — earliest-batch creation (02:22:22Z) yet pos 16 after FIX
   05:09:19Z -> re-READY 05:19:00Z — is the re-enqueue-to-back shape the
   mechanism predicts; it is one row, not a rate.
5. **FIFO-by-SEEN and FIFO-by-filing are refuted in their subsets.** SEEN:
   git20 SEEN earliest (05:01:12Z) lands behind both later-SEEN rows (1/3
   pairs concordant). Filing: the fill23 cohort (Finding 3) and the fill7
   pair (git8 created 04:49:39Z lands pos 14, behind git16 created 04:49:44Z
   at pos 13) both invert. Claim/SEEN/creation order is not land order; the
   queue only ever sees rows at READY/enqueue.
6. **The two clocks compress differently: lands span 186 s, hub notes 52 s,
   and the git->hub lag falls 317 s -> 189 s in land order.** Hub LANDED
   times are a post-land sweep in land order, not land instants. Any leader
   arithmetic that subtracts a hub time from a git time per row (or reads hub
   spacing as land spacing) manufactures intervals — here, a fake
   "acceleration" that is just the sweep's queue draining.
7. **What a leader can predict next wave:** (i) land order = enqueue order =
   main order, auditable after the wave against `main`; (ii) a FIX ->
   re-READY row drops toward the back of its wave (git43), never jumps it;
   (iii) seat, SEEN, and row-creation predict nothing and must not be used
   as tie-breaks; (iv) READY order itself cannot be read today — no clock
   records it — which is the one gap worth a builder row.

## Ranked recipe

Criteria (each scored 1-5, 5 best), stated before scoring: **C1
predictability** (does it forecast within-wave order) · **C2 verdict safety**
(5 = order-only) · **C3 build cost** (5 = smallest diff, reuse) · **C4
testability** (red-green in the suite / measurable next wave) · **C5 dated
evidence** above.

| Rank | Option | C1 | C2 | C3 | C4 | C5 | Total /25 |
|---|---|---|---|---|---|---|---|
| 1 | **A. Stamp `enqueued_at` + pass/snapshot id on landing queue records (git8 winner, reused), and audit each wave: hub order vs main order vs enqueue order, inversions reported per wave** | 5 | 5 | 4 | 5 | 5 | **24** |
| 2 | B. Interim leader rule only: predict land order = main/enqueue order; expect FIX->READY demotion to the back; never rank by seat, SEEN, or row-creation | 4 | 5 | 5 | 3 | 4 | 21 |
| 3 | C. Read the hub window as land spacing/order evidence per row | 2 | 5 | 5 | 2 | 1 | 15 |
| 4 | D. Predict by seat number or row-creation time (the overall +0.333) | 1 | 5 | 5 | 3 | 1 | 14 |

Why the losers lose:

- **B** is right as far as it goes (Findings 1, 4, 5) and applies today at
  zero build cost, but without an enqueue clock it cannot separate a genuine
  FIFO violation from a re-enqueue next wave — it predicts the shape, not
  the anomalies. Interim rule until A lands, not the destination.
- **C** is refuted by Finding 6/E2: hub notes are a compressed post-land
  sweep (52 s span, lag falling 317 s -> 189 s). Reading them as land times
  invents the very intervals a FIFO test would consume.
- **D** is refuted twice over: seat tau -0.046 over the full wave, and
  row-creation tau -0.733 inside the only isolable cohort (Finding 3). The
  overall +0.333 is the tempting number — it must be named and rejected
  explicitly, because it is the only positive-looking statistic in E3 that
  a leader can compute without board notes.

**Winner: A, with B as the interim leader rule until it lands.** A is git8's
winner reused, not a new invention: one `enqueued_at` stamp per queue record
plus a pass/snapshot sequence number. Expected effect: the next wave's
READY-order correlation becomes computable from the queue file alone
(n=18, not n=2), a git43-style demotion shows as a fresh enqueue sequence
instead of an unexplained position, and the hub-vs-main audit in E3 becomes
a one-command check. B applies today: judge next wave inside its sweep, by
main/enqueue order, and treat a FIXed row's back-of-wave position as
expected.

### Winner catch spec (first executable step for the follow-up builder row)

- **File (red first):** `tests/test_landing_queue_order.py` (the file git8's
  spec already names). Red assertions on current wiring, then green:
  1. `enqueue` stamps `enqueued_at`; `list()` order is `(enqueued_at, row,
     branch)` (git8 assertions, reused).
  2. Each record carries the `pass_id` of the snapshot that first processed
     it; records enqueued after a snapshot do not appear in it.
  3. A re-created/re-READY'd record keeps its earliest `enqueued_at` but
     gets a fresh `enqueue_seq` — so a drop-to-back (git43 shape) is visible
     instead of silently correct-looking.
- **Then wire:** stamp at `superleader/landing_queue.py:371`, carry-forward
  where records are re-created, snapshot id at
  `superleader/landing_process.py:983`.
- **Wave audit (leader check, no new tool):** after each landing wave,
  compare hub order, `main` first-parent order, and enqueue order for the
  same seats; report the READY-order tau with its n. A fails (red) if a
  wave's land order inverts enqueue order for a record with no re-enqueue
  event. Target next two waves: every discordant pair explained by a
  re-enqueue or a sweep boundary, with the READY n stated — never a tau
  quoted without its n.

## Honest negatives

- READY/enqueue times for 16 of the 18 rows are not in this clone and not in
  this brief; only git2 (05:08:43Z) and git43 final (05:19:00Z) are stated.
  The headline FIFO question therefore has an n=2 direct test (E4) — labelled
  weak wherever used. No READY time was inferred from a commit time: on
  squash lands the main commit time is the lander's, and both known cases
  put it 360-908 s *after* final READY.
- Per-row hub LANDED times are brief-stated for 12 of 18 rows. Positions
  1, 2, 7, 8, 9, 17 are main-order positions only; their hub times are
  bounded by the window, never assigned. The 66/66 hub-vs-main result is
  conditional on the 12 stated rows, which span positions 3-18.
- Dates for hub/READY/SEEN clock times are assigned 2026-12-11 from the row
  id and brief context (t_261211...); git times are measured. If the assigned
  date were wrong, E4 intervals shift by a day uniformly and no rank
  statistic changes.
- Row-creation is decoded from the row id prefix; it is the filing second,
  not a board field read back here. The fill23 within-cohort reversal
  (tau -0.733, n=6) is one cohort in one wave — a refutation of creation-FIFO
  as a general rule, not a claim that creation order anti-predicts.
- The 18-commit block is identified with the hub wave by count + seat set +
  proximity (E1), not by a shared clock. The identification is strong (18 =
  17 brief seats + git6, isolated block, window starts 323 s after the block
  starts and ends before the next cluster), but every hub-vs-git lag inherits
  that identification.

## Check

- Brief CHECK (must be >= 5): `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/drain18-order-1210.md` → output recorded in the row READY note and commit message (measured on temp-applied `STUDY_TEXT` this round, then removed — test-only diff).
- Freshness (must exit 0, no STALE line):
  `python3 tools/study_freshness_check.py studies/drain18-order-1210.md`
- Full suite (whole suite; the landed-file pin xfails strict until the lead applies the patch):
  `python3 -m pytest -q`
- FILES parser (FIX answer): `files_of` on the prose FILES shape → `['One']`; on the seat-prefixed bullet → `['git32']`; on this file's plain FILES line → `['studies/drain18-order-1210.md']` (measured 2026-12-11, §FIX answer).
- Committed diff vs base is `tests/test_drain18_order_1210.py` only (harness `opencode.json` edit excluded, never staged).

## FILES

studies/drain18-order-1210.md (new)
'''


def _pairs(keys):
    conc = disc = 0
    for i in range(len(keys)):
        for j in range(i + 1, len(keys)):
            if keys[i] < keys[j]:
                conc += 1
            elif keys[i] > keys[j]:
                disc += 1
    return conc, disc


def _spearman(keys):
    ranks = {k: i for i, k in enumerate(sorted(keys))}
    xs = [ranks[k] for k in keys]
    ys = list(range(len(keys)))
    mx, my = statistics.mean(xs), statistics.mean(ys)
    num = sum((x - mx) * (y - my) for x, y in zip(xs, ys))
    den = (sum((x - mx) ** 2 for x in xs) * sum((y - my) ** 2 for y in ys)) ** 0.5
    return num / den


def _dated_lines(text):
    return [ln for ln in text.splitlines() if re.search(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", ln)]


# Land order (main first-parent, oldest first), measured 2026-12-11 on HEAD f47f84c.
SEATS = [42, 30, 45, 22, 31, 33, 32, 6, 3, 2, 1, 20, 16, 8, 9, 43, 44, 46]
CREATIONS = ["2026-12-11T02:46:17Z", "2026-12-11T03:52:46Z", "2026-12-11T02:46:20Z",
             "2026-12-11T02:45:54Z", "2026-12-11T02:22:14Z", "2026-12-11T02:22:16Z",
             "2026-12-11T02:46:03Z", "2026-12-11T03:53:09Z", "2026-12-11T02:45:47Z",
             "2026-12-11T02:45:45Z", "2026-12-11T03:52:43Z", "2026-12-11T04:30:36Z",
             "2026-12-11T04:49:44Z", "2026-12-11T04:49:39Z", "2026-12-11T04:49:41Z",
             "2026-12-11T02:22:22Z", "2026-12-11T04:30:47Z", "2026-12-11T04:30:49Z"]
GIT_TIMES = ["2026-12-11T05:22:04Z", "2026-12-11T05:22:10Z", "2026-12-11T05:22:16Z",
             "2026-12-11T05:22:22Z", "2026-12-11T05:22:29Z", "2026-12-11T05:23:00Z",
             "2026-12-11T05:23:06Z", "2026-12-11T05:23:18Z", "2026-12-11T05:23:46Z",
             "2026-12-11T05:23:51Z", "2026-12-11T05:24:15Z", "2026-12-11T05:24:30Z",
             "2026-12-11T05:24:35Z", "2026-12-11T05:24:39Z", "2026-12-11T05:24:52Z",
             "2026-12-11T05:25:00Z", "2026-12-11T05:25:05Z", "2026-12-11T05:25:10Z"]
HUB = {45: "2026-12-11T05:27:33Z", 22: "2026-12-11T05:27:36Z", 31: "2026-12-11T05:27:38Z",
       33: "2026-12-11T05:27:42Z", 2: "2026-12-11T05:27:52Z", 1: "2026-12-11T05:27:55Z",
       20: "2026-12-11T05:27:58Z", 16: "2026-12-11T05:28:01Z", 8: "2026-12-11T05:28:04Z",
       9: "2026-12-11T05:28:08Z", 43: "2026-12-11T05:28:13Z", 46: "2026-12-11T05:28:19Z"}
FMT = "%Y-%m-%dT%H:%M:%SZ"


def _gap(a, b):
    return int((datetime.strptime(b, FMT) - datetime.strptime(a, FMT)).total_seconds())


def test_embedded_study_meets_brief_check():
    """Brief CHECK floor: grep -cE date pattern on the study >= 5."""
    assert len(_dated_lines(STUDY_TEXT)) >= 5


def test_sources_table_has_at_least_five_dated_rows():
    assert "\n## Sources\n" in STUDY_TEXT
    section = STUDY_TEXT.split("\n## Sources\n", 1)[1].split("\n## ", 1)[0]
    assert len(re.findall(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", section)) >= 5
    assert "In-threshold dated sources: 7" in section


def test_study_note_five_parts_present():
    for part in ("ASKS:**", "BEST:**", "DATA:**", "PLAN:**", "DONE-10/10:**"):
        assert part in STUDY_TEXT, part


def test_evidence_table_keys_present():
    for needle in ("c69387c647de", "7cddfc8923ef", "2112788faa06", "c3b24d4e65de",
                   "aaacd3c21385", "35a7c6c049ea", "80ec263e8a87",
                   "t_261211024617830869", "t_26121102462067bbfa",
                   "t_2612110222142f56eb", "t_2612110246035fc617",
                   "05:27:27Z", "05:28:19Z", "05:08:43Z", "05:19:00Z",
                   "05:01:12Z", "05:05:40Z", "05:05:47Z",
                   "317 s", "189 s", "908 s", "1149 s", "360 s", "553 s"):
        assert needle in STUDY_TEXT, needle


def test_ranked_recipe_winner_first():
    assert "## Ranked recipe" in STUDY_TEXT
    assert "**A. Stamp `enqueued_at`" in STUDY_TEXT
    assert "| 1 |" in STUDY_TEXT
    assert "**24**" in STUDY_TEXT


def test_scope_answers_round2_fix():
    assert "burst_lander round 2" in STUDY_TEXT
    assert "378e82d" in STUDY_TEXT
    assert "READY-PATCH" in STUDY_TEXT
    assert "test_drain18_order_1210.py" in STUDY_TEXT
    assert "test_landed_study_file_matches_embedded_text" in STUDY_TEXT


def test_files_of_root_cause_measured():
    """The parser facts that drew the FIX, re-measured on this HEAD."""
    full_shape = ("## Allocation (seat -> file, question)\n"
                  "- git32 -> studies/drain18-order-1210.md — Wave18 land order vs READY order\n"
                  "## FILES\nOne file per seat as allocated above.\n")
    assert files_of(full_shape) == ["One"]
    seat_shape = "## FILES\n- git32 -> studies/drain18-order-1210.md\n"
    assert files_of(seat_shape) == ["git32"]
    plain_shape = "## FILES\nstudies/drain18-order-1210.md (new)\n"
    assert files_of(plain_shape) == ["studies/drain18-order-1210.md"]
    assert "## FILES\n\nstudies/drain18-order-1210.md (new)" in STUDY_TEXT


def test_wave18_gaps_recompute():
    gaps = [_gap(GIT_TIMES[i], GIT_TIMES[i + 1]) for i in range(len(GIT_TIMES) - 1)]
    assert gaps == [6, 6, 6, 7, 31, 6, 12, 28, 5, 24, 15, 5, 4, 13, 8, 5, 5]
    assert sum(gaps) == 186 and statistics.median(gaps) == 6
    assert _gap("2026-12-11T05:16:09Z", GIT_TIMES[0]) == 355
    assert _gap(GIT_TIMES[-1], "2026-12-11T05:39:16Z") == 846
    assert "186 s" in STUDY_TEXT and "355 s" in STUDY_TEXT and "846 s" in STUDY_TEXT


def test_wave18_rank_correlations_recompute():
    total = 18 * 17 // 2
    conc, disc = _pairs(SEATS)
    assert (conc, disc) == (73, 80)
    assert round((conc - disc) / total, 3) == -0.046
    assert round(_spearman(SEATS), 3) == -0.028
    conc, disc = _pairs(CREATIONS)
    assert (conc, disc) == (102, 51)
    assert round((conc - disc) / total, 3) == 0.333
    assert round(_spearman(CREATIONS), 3) == 0.492
    cohort = [s for s in SEATS if s in (2, 3, 22, 32, 42, 45)]
    cre_map = dict(zip(SEATS, CREATIONS))
    conc, disc = _pairs([cre_map[s] for s in cohort])
    assert (conc, disc) == (2, 13)
    assert round((conc - disc) / 15, 3) == -0.733
    hub_keys = [HUB[s] for s in SEATS if s in HUB]
    assert len(hub_keys) == 12 and _pairs(hub_keys) == (66, 0)
    assert "-0.046" in STUDY_TEXT and "+0.333" in STUDY_TEXT and "-0.733" in STUDY_TEXT


def test_wave18_lags_and_ready_intervals_recompute():
    git_map = dict(zip(SEATS, GIT_TIMES))
    lags = [_gap(git_map[s], HUB[s]) for s in SEATS if s in HUB]
    assert lags == [317, 314, 309, 282, 241, 220, 208, 206, 205, 196, 193, 189]
    assert lags == sorted(lags, reverse=True)
    assert _gap("2026-12-11T05:08:43Z", git_map[2]) == 908
    assert _gap("2026-12-11T05:08:43Z", HUB[2]) == 1149
    assert _gap("2026-12-11T05:19:00Z", git_map[43]) == 360
    assert _gap("2026-12-11T05:19:00Z", HUB[43]) == 553
    # SEEN subset in land order: git31, git33, git20 -> 1 concordant / 2 discordant.
    assert _pairs(["2026-12-11T05:05:40Z", "2026-12-11T05:05:47Z",
                   "2026-12-11T05:01:12Z"]) == (1, 2)


def test_no_leak_literal_in_embedded_study():
    at = chr(64)
    email_re = re.compile(r"[A-Za-z0-9][A-Za-z0-9._%+-]*" + at + r"[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
    home_re = re.compile(r"/(?:" + "ho" + "me" + r"|" + "us" + "ers" + r")/")
    assert not email_re.search(STUDY_TEXT)
    assert not home_re.search(STUDY_TEXT)


@pytest.mark.xfail(strict=True, reason="READY-PATCH pin: passes once the lead writes STUDY_TEXT to STUDY_PATH and removes this mark")
def test_landed_study_file_matches_embedded_text():
    assert os.path.isfile(STUDY_PATH), STUDY_PATH
    with open(STUDY_PATH, encoding="utf-8") as fh:
        assert fh.read() == STUDY_TEXT
