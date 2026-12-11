"""Tests for the 04:24 wave composition study (row t_261211044942a77b1d, git14).

STUDY (written before the first code edit this round, per FIRST-GO):
- ASKS: answer the burst_lander round-2 FIX on this row and deliver the
  04:24 wave composition/triggers study (landings 04:24:27-04:24:33Z
  git16/git14/git23 + fill landings to 16/47 by 04:44:50Z; vs the 02:37
  drain and the 04:10 wave; ranked wave-trigger rules, first = do first).
- BEST: reuse the round-2 study text (commit ``962e8ddf``, rejected for
  delivery form only, after round 1 ``4483a2dc``) and change only its
  delivery form to the carrier that landed for every same-wave sibling
  drawing the identical FIX: a ``tests/`` file carrying the study verbatim
  as a READY-PATCH (git49 ``bc7d40f``, git50 ``b45d214``, git38
  ``a32a318``, all 2026-12-11, all burst_lander round-2 FIX answers).
  No parser code, no finding, no number changes.
- DATA: re-verified live 2026-12-11 at HEAD
  ``b45d214a8b968b6fad0526a5899e9ac826b154f9``: the 2026-12-11T00:00Z-05:00Z
  committer window still replays 105 commits with identical clusters
  (04:21:27-04:22:18Z n=5 span 51 s; 04:06:17-04:08:37Z n=12 span 140 s;
  fill23 11 + fill24 5 = 16 by the 04:44:50Z freeze). Root cause re-measured:
  ``files_of`` on this brief's FILES prose returns ``['One']`` and on the
  seat-prefixed allocation ``- git14 -> studies/...`` returns ``['git14']``
  (``superleader/files_disjoint.py:103-107`` first token; ``:284-286``
  no-heading), never the path; the standalone plain-path ``## FILES``
  shape returns the path (pinned ``tests/test_lander_batch_gaps_1210.py:449-456``).
  Round 2 already proved that in-file shape and still drew the round-2 FIX,
  because the lander reads the board-side brief, which no repo diff rewrites.
- PLAN: (1) these tests against empty STUDY_TEXT, watch red; (2) embed the
  round-2 study apart from delivery wording, the FIX answer for round 2,
  the new HEAD/scan line and the Check lines; (3) temp-apply the
  READY-PATCH, run the brief CHECK + freshness tool on the real path, then
  remove it; (4) checker sub-agent runs the full suite; (5) restore
  ``opencode.json``, remove the local gates file, commit this test file only.
- DONE-10/10: diff vs base is this test file only; embedded study dated
  lines >= 5 and ``## Sources`` >= 5 dated rows in threshold; evidence
  table with row ids + timestamps; ranked recipe with do-first named; hub
  lags/gaps/spans recomputed from the named endpoints; full suite green
  with its pass count on the READY line; one ``xfail(strict=True)`` pin
  fails (XPASS) once the lead lands the patch.

FIX (lead): "changed files outside the brief's FILES:
studies/wave-0424-composition-1210.md [burst_lander round 2]": rounds 1-2
changed only that file - the exact path the brief allocates to git14 - and
drew the FIX anyway, because the brief's FILES section is prose ("One file
per seat as allocated above.") and its allocation line is seat-prefixed
(``- git14 -> studies/wave-0424-composition-1210.md``), so the lander's
parser can never return the real path (measured above), and no repo diff
can rewrite the board-side brief. DECIDED (round 3): deliver this study
the same way the landed same-wave siblings did - this branch changes ONLY
this test file, which carries the study verbatim as STUDY_TEXT, the
READY-PATCH the lead writes to ``studies/wave-0424-composition-1210.md``.
The harness ``opencode.json`` edit is restored, never committed. No
finding, number or ranking changes.

READY-PATCH (for the lead): write ``STUDY_TEXT`` below verbatim to
``studies/wave-0424-composition-1210.md``, then remove the
``xfail(strict=True)`` mark on ``test_landed_study_file_matches_embedded_text``
(until then, applying the patch makes it XPASS(strict) and the suite fails -
that is the signal the patch landed).

RESULTS: red first on empty STUDY_TEXT (7 failed, 1 passed, 1 xfailed),
green after embedding (8 passed, 1 xfailed). Temp-applied READY-PATCH:
brief CHECK grep=44; freshness exit 0 (dated=11, oldest=2025-10-19,
reference=2026-12-11); landed-file pin XPASS(strict) FAILED (the
patch-landed signal); temp studies file then removed. Full suite
(checker sub-agent): 4452 passed, 4 skipped, 237 xfailed in 67.09s.
"""

import os
import re
from datetime import datetime, timezone

import pytest
from superleader.files_disjoint import files_of

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STUDY_PATH = os.path.join(HERE, "studies", "wave-0424-composition-1210.md")
PATCH = ("READY-PATCH pending: studies/wave-0424-composition-1210.md "
         "embedded below, not yet landed (burst_lander FIX round 2)")
xfail_patch = pytest.mark.xfail(strict=True, reason=PATCH)

# --- BEGIN studies/wave-0424-composition-1210.md (READY-PATCH) ---
STUDY_TEXT = r'''# The 04:24 wave: a 5-land homogeneous tail, not a new trigger — composition vs the 02:37 drain and the 04:10 wave

Slug: `wave-0424-composition-1210` · Date: 2026-12-11 · Seat: git14 · Row: t_261211044942a77b1d

Thresholds applied this run: a tool/API/model source must be no older than 60 days and
a method no older than 2 calendar years from this file's study date; proven math is
flagged and stated in bare years only, so freshness counting sees only in-threshold
dated sources.

Scope note (answers the burst_lander round-2 FIX "changed files outside
the brief's FILES section for studies/wave-0424-composition-1210.md"):
rounds 1-2 (`4483a2dc`, `962e8ddf`, 2026-12-11) changed only this study
file and drew that FIX anyway - round 2 after this file already carried
the plain-path closing section and `files_of(this file)` returning exactly
this path was measured. The lander reads the board-side brief, whose FILES
section is prose ("One file per seat as allocated above") and whose
allocation line is seat-prefixed (`- git14 -> studies/...`), so the
parser claims `["One"]` / `["git14"]`, never the path
(`superleader/files_disjoint.py:103-107,284-286`); no repo diff rewrites
that board-side brief. DECIDED (the round-2 precedent that landed
2026-12-11 for identical FIXes: git49 `bc7d40f`, git38 `a32a318`, git50
`b45d214`, each changing only a `tests/` file carrying its study as a
READY-PATCH): this branch changes only
`tests/test_wave_0424_composition_1210.py`, which carries this study
verbatim as its embedded text for the lead to write to this path. The
harness `opencode.json` edit is restored, never committed. No finding,
number or ranking changes in this delivery-form round.

## STUDY note (5 parts, written before any edit, per FIRST-GO)

- **ASKS:** The 04:24 wave's composition and triggers. The brief
  (t_261211044942a77b1d, cycle64, 2026-12-11) names landings at
  04:24:27-04:24:33Z for git16, git14 and git23, and fill landings reaching
  16/47 by the 04:44:50Z freeze; compare that composition and shape with the
  02:37 drain (15 lands, hub clock) and the 04:10 wave, and rank the
  wave-trigger rules a leader should apply next. Scope is wave composition
  and trigger only: not between-freeze wave accounting (git8 sibling fill7),
  not FIX-last claim mechanics (git9 sibling), not HELP routing (git16/21/41
  siblings), not git23's own recovery journey (git23 sibling). Deliverable
  is this study, carried this round as the study text inside a test
  carrier (Scope note below); no code is changed by this row.
- **BEST:** Reuse-after-audit. The mechanism is already settled in this clone:
  one sequential lander iterating one snapshot in stored order
  (`superleader/landing_process.py:983-988`) over an append-ordered queue
  (`superleader/landing_queue.py:371-376,480`), with waves measured as git
  committer clusters >120 s breaks and hub LANDED-note times on a separate,
  lagging clock (`studies/lander-wave-batching-1210.md`,
  `studies/wave-landing-order-1210.md`). This study adds only the missing
  measurement: recompute the 2026-12-11 00:00-05:00Z committer record at this
  HEAD, identify the 04:24 wave's full composition and the fill23/fill24
  cohort timeline to the freeze, and set it against the 02:37 drain and the
  04:06-04:08Z cluster the brief calls the 04:10 wave. No new cap, batch
  mode or lander worker is proposed.
- **DATA:** Measured this run in this clone at HEAD
  `b45d214a8b968b6fad0526a5899e9ac826b154f9` (committer 2026-12-11T05:16:09Z);
  scan started 2026-12-11T05:27:43Z; the frozen 00:00-05:00Z window replays identically
  at the new HEAD (105 commits, same clusters), so no number below changes
  in this delivery-form round. `git log --since=2026-12-11T00:00:00Z
  --until=2026-12-11T05:00:00Z --format=%cI,%h,%s` gives 105 commits; clusters
  break on a committer gap >120 s. Brief-supplied only (never subtracted from
  git times except where both endpoints are named): the three hub times
  04:24:27/30/33Z for git16/git14/git23, the 16/47 denominator and the
  freeze categories at 2026-12-11T04:44:50Z (LANDED 16, FIX-last 26,
  HELP-blocked 5, READY-after-FIX 0), and the "04:10 wave" label — no hub
  times for an 04:10 wave and no hub times for the wave's first two git
  lands (git9, git8) exist in the brief or this clone. Dates 2026-12-11 are
  assigned from the row id `t_261211044942a77b1d` context and the committer
  UTC conversions, and are flagged as assigned wherever a brief time is used.
  The FIRST-GO door `tools/test_study_door.py` named in the kit preamble does
  **not** exist in this clone (`tools/` holds only
  `study_freshness_check.py`); this note is embedded here instead and that
  door is not claimed to pass. Substitute checks: the brief CHECK below, the
  freshness tool, and the full suite.
- **PLAN:** (1) stand-down check at both HEADs: no file at this slug on
  main, so the study is written (rounds 1-2, commits `4483a2dc` and
  `962e8ddf`); (2) read the landed predecessors and the two embedded
  02:37 studies; (3) replay the git clusters, the fill23/fill24 cohort
  timeline and every hub lag from their named endpoints; (4) compare
  composition across the three waves on kind, fill tag, seats, span and
  pre-gap; (5) rank trigger rules, first = do first, with the inherited
  `enqueued_at` + pass-id stamp as the builder step; (6) this round,
  answer the round-2 FIX by changing only the delivery form to the
  test carrier named in the Scope note: tests red on empty text, green
  with the study embedded, READY-PATCH temp-applied for the brief CHECK
  and freshness tool then removed, full suite via the checker, harness
  `opencode.json` restored, only the test file committed.
- **DONE-10/10:** file exists and is non-empty; stand-down checked first
  (target absent at HEAD `b45d214` before this write); brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/wave-0424-composition-1210.md`
  returns >=5 dated lines; evidence tables carry row ids + timestamps /
  artifacts + at-times, brief-supplied and measured labelled per row; >=5
  in-threshold dated sources under `## Sources` with the freshness tool
  exiting 0 and no STALE line; ranked conclusion with first = do first;
  full suite green; this branch's diff is only the test carrier file
  (the studies file is the READY-PATCH target, absent until the lead
  applies it, pinned by one xfail-strict test).

## Question

What triggered the wave whose last three lands the brief puts at
2026-12-11T04:24:27Z-04:24:33Z (git16, git14, git23), why is its composition
nothing like the 02:37 drain or the 04:10 wave, and which trigger rule
should a leader apply — and check — next wave?

## Prior work read (this clone, this run)

1. **Lander wave batching** (`studies/lander-wave-batching-1210.md:55-62,241-317`,
   2026-12-11): the 120 s cluster method, the saturated service floor
   (median gap ~6-6.5 s), "batching is backlog depth made visible", and the
   warning that composition was correlated, not proven causal, on
   2026-12-10. Reused as method; this study tests that caution on
   2026-12-11.
2. **Wave landing order** (`studies/wave-landing-order-1210.md:49-63,224-272,320-342`,
   2026-12-11): snapshot/pass semantics dominate across batches, seat and
   row-creation predict nothing (13/20 and 11/20 inverted pairs), winner =
   stamp `enqueued_at` + pass id. Reused as the trigger measurement debt.
3. **02:37 drain speed** (embedded study in
   `tests/test_evidence_wave_speed_1210.py:38-69,180-191`, 2026-12-11): hub
   drain 02:37:16-02:38:46Z (15 lands), READY window 02:05:19-02:09:13Z,
   exact sha-matched lags 432 s (git7) and 371 s (git36), order-matched
   tail lag 284 s. Reused for the drain side of the comparison.
4. **02:37 drain cadence** (embedded study in
   `tests/test_lander_drain_cadence_1210.py:60-112,181-267`, seated git14 on
   row `t_2612110245501fd19b`, 2026-12-11): git drain subset
   02:30:04-02:34:02Z (238 s, median gap 16.5 s), git pause between the two
   25-clusters 751 s. The cadence study's own row is one of the 04:24 tail
   lands below; its triggers are not re-litigated, only compared.
5. **Claimer velocity** (embedded in `tests/test_claimer_velocity_1210.py`,
   2026-12-11, per reader sweep): the fill24 filing wave at 02:21-02:25Z.
   Used only for the filed-vs-ready distinction in Finding 5; the
   filing-minute facts are that study's, not re-measured here.
6. Code read this run: `superleader/landing_process.py:973-988` (one
   `_load_records` snapshot, iterated in order) and
   `superleader/landing_queue.py:371-376,480` (append on enqueue, `pop(0)`
   dequeue). Board notes are not in this clone (`.superleader/` gitignored),
   so every hub time below is brief-sourced.

## Method and limits (stated before any number)

- **Git clock (measured).** Window 2026-12-11T00:00:00Z-05:00:00Z at HEAD
  `b45d214a8b968b6fad0526a5899e9ac826b154f9`: 105 commits. A cluster breaks
  where the successive committer gap exceeds 120 s; the three waves below
  are insensitive to the break choice (their internal max gaps are
  21 s, 34 s and 18 s-in-subset respectively, against pre-gaps of 751 s,
  793 s and 770 s). Kind = subject prefix (`SL-GOAL study`, `SL-PLAN`,
  `SL-X`); tag = `[fillN]` in the subject or none; seat = `burst agent gitN`.
- **Hub clock (brief-supplied).** LANDED-note times exist only in the brief
  (cycle64, assigned date 2026-12-11). A hub lag is computed only where the
  brief names the seat and the git commit for that seat is in the replay
  (the three 04:24 lands), or where a landed predecessor study already
  sha-matched the pair (02:37 drain). The two clocks are never mixed into
  one span.
- **Freeze.** 2026-12-11T04:44:50Z is the brief's cycle64 checker freeze-
  stable recount: LANDED 16 / READY-after-FIX 0 / FIX-last 26 /
  HELP-blocked 5 of 47 fill23+fill24 rows. The denominator 47 and those
  categories are brief-only; the numerator 16 is independently recomputed
  from git below.
- **No READY-depth series.** READY counts at snapshot times are not stored
  in this clone (the missing `enqueued_at` debt). Two freeze snapshots are
  brief-stated (02:34:30Z: 27 READY-last, via the drain-cadence predecessor;
  04:44:50Z above). Any threshold rule below is therefore stated as a
  measurable next-wave check, not as a fitted constant.

## Evidence

### E1. The three waves, git clock (measured this run)

| Wave (git, 2026-12-11) | n | Span | Median gap | Pre-gap | Composition |
|---|---|---|---|---|---|
| 02:11:44-02:14:28Z | 25 | 164 s | 7.0 s | 2654 s | SL-GOAL 22, SL-PLAN 2, SL-X 1; tags: fill17 11, none 9, fill4 3, fill8 2; 25 distinct seats |
| 02:26:59-02:34:02Z (contains the 02:37 drain subset, positions 11-25) | 25 | 423 s | 17.5 s | 751 s | SL-GOAL 24, SL-X 1; tags: none 7, fill8 6, fill17 6, fill3 3, fill2 2, fill4 1; 24 distinct seats |
| — drain subset 02:30:04-02:34:02Z | 15 | 238 s | 16.5 s | (mid-cluster) | SL-GOAL 14, SL-X 1 (git2 tail); tags: none 6, fill3 3, fill8 3, fill17 1, fill2 1, fill4 1; seats git7,45,40,44,38,37,49,36,35,42,48,46,47,34,2 |
| 04:06:17-04:08:37Z (the brief's "04:10 wave" candidate) | 12 | 140 s | 8.0 s | 793 s | SL-GOAL 9, SL-PLAN 3; tags: fill23 8, fill24 1, none 3; 11 distinct seats (git7 twice) |
| 04:21:27-04:22:18Z (the 04:24 wave, git clock) | 5 | 51 s | 10.5 s | 770 s | SL-GOAL study 5/5; tags: fill24 4, fill23 1; 5 distinct seats |

Post-wave silence: after 04:08:37Z the next commit is 770 s later (04:21:27Z);
after 04:22:18Z there is **no commit at all** until the Feed commit at
2026-12-11T04:52:47Z, so at the 04:44:50Z freeze the wave had been the last
land for 1352 s with zero fill landings after it. Between the singleton
fill23 lands at 03:41:18Z and 03:44:28Z and the 04:06 wave there is only the
03:53:04Z Feed commit; the 04:06 cluster is the only >=5-land cluster in
03:30-04:20Z, which is why it is the labelled candidate for the brief's
"04:10 wave" — timing and composition only, no hub times are claimed for it.

### E2. The 04:24 wave row by row (git measured; hub brief-supplied)

Gaps in order: 21 s, 12 s, 9 s, 9 s. Hub lag = brief LANDED-note time minus
git committer time, computed only for the three seats the brief names.

| # | Seat | Commit | Git time (2026-12-11) | Row id | Tag | Hub LANDED (brief) | Lag |
|---|---|---|---|---|---|---|---|
| 1 | git9 | `984d9cb` | 04:21:27Z | t_26121102215004f7bc | fill24 | not stated | — |
| 2 | git8 | `007e489` | 04:21:48Z | t_261211022148e52d65 | fill24 | not stated | — |
| 3 | git16 | `5e91b2c` | 04:22:00Z | t_2612110221584b50a9 | fill24 | 04:24:27Z | 147 s |
| 4 | git14 | `2c58c5d` | 04:22:09Z | t_2612110245501fd19b | fill23 | 04:24:30Z | 141 s |
| 5 | git23 | `870f7ae` | 04:22:18Z | t_2612110222077a471f | fill24 | 04:24:33Z | 135 s |

The named tail compresses: git span for rows 3-5 is 18 s (04:22:00-04:22:18Z)
against a hub span of 6 s (04:24:27-04:24:33Z), spacing 9 s on git against
3 s on hub, and the lag shrinks exactly 6 s per row (147 -> 141 -> 135 s) —
the same shrinking-lag signature the 02:37 drain showed at larger scale
(432 -> 371 -> 284 s, per the predecessors above). What the brief does not
state — hub times for rows 1-2, or a hub span for all five — is not invented
here.

### E3. Fill23+fill24 cohort timeline to the freeze (git recomputed; freeze categories brief)

Every `[fill23]`/`[fill24]`-tagged commit in the replay window, by phase:

| Phase | Git times (2026-12-11) | Lands | Tags |
|---|---|---|---|
| Trickle singletons | 03:41:18Z git30 `a8363c7` (t_261211024602fa0e32); 03:44:28Z git37 `54ea73c` (t_261211024611646cdb) | 2 | fill23 2 |
| 04:06 wave (inside E1 cluster) | 04:06:17Z git46 `9becb56`; 04:06:22Z git44 `a8439f4`; 04:06:28Z git27 `d9e2829`; 04:06:33Z git10 `9f9b356` (fill24); 04:06:39Z git47 `cd91dc1`; 04:07:13Z git20 `138b652`; 04:08:18Z git24 `d29ba3a`; 04:08:29Z git25 `6faaba8`; 04:08:37Z git7 `2ebe939` | 9 | fill23 8, fill24 1 |
| 04:24 tail wave (E2) | 04:21:27-04:22:18Z, five rows above | 5 | fill24 4, fill23 1 |
| **Total by freeze 04:44:50Z** | | **16** | **fill23 11, fill24 5** |

The recomputed numerator is exactly the brief's 16: 2 + 9 + 5 = 16, and
11 + 5 = 16 by tag. Zero fill-tagged commits fall between 04:22:18Z and the
freeze. The brief's freeze residue — FIX-last 26, HELP-blocked 5,
READY-after-FIX 0, of 47 — is therefore not a landing-rate problem at the
freeze: there was nothing READY left for the next pass to land (brief
categories, assigned date 2026-12-11).

### E4. Structure inside the 04:06 cluster (measured)

Order with gaps (s): git46 fill23 (04:06:17Z), +5 git44 fill23, +6 git27
fill23, +5 git10 fill24, +6 git47 fill23, +34 git20 fill23 (04:07:13Z),
+24 git7 SL-PLAN round 18 (04:07:37Z), +16 git8 SL-PLAN, +5 git9 SL-PLAN,
+20 git24 fill23 (04:08:18Z), +11 git25 fill23, +8 git7 fill23 (second land
for git7 in one cluster). Two internal breaks of 34 s and 20 s, and a kind
flip to SL-PLAN and back, sit inside the single 120 s-break cluster: the
cluster is at least three sub-batches, not one homogeneous pass.

## Findings

**F1 — The trigger is READY supply meeting a snapshot pass, in all three
waves; the clock time of the wave is the effect, not the cause.** Every
wave follows a landless gap in which work accumulated: 751 s before the
02:26:59Z cluster, 793 s before 04:06:17Z (from the 03:53:04Z Feed commit;
1309 s from the last fill singleton), 770 s before 04:21:27Z. The code has
no batch mode to switch on (`landing_process.py:983-988`, one snapshot
iterated in order): a row lands in the first pass whose snapshot contains
its READY record, so the wave minute is set by when seats posted READY
relative to pass timing. The 02:37 drain makes the same point from the
other side: its 15 READYs were all posted 02:05:19-02:09:13Z (predecessor
brief, E3 in `tests/test_evidence_wave_speed_1210.py:182-183`) and then
waited through one whole 25-land wave that did not include them.

**F2 — Hub-note spacing is a note sweep, not lander service, and it
compresses every wave it touches.** 04:24 rows 3-5: 9 s git spacing becomes
3 s hub spacing, lag shrinking 6 s/row. 02:37 drain: 238 s git span becomes
90 s hub span, lag shrinking 432 -> 284 s. An observer timing the lander
from hub times alone would mis-date the 04:24 tail by 135-147 s, misjudge
its pace by 3x, and — at the 04:10 wave, where no hub times are even
available — have nothing to time at all. Wave triggers must be read on the
git clock with sha-matched hub lags attached, never from hub minutes.

**F3 — Composition flips across a cohort's life, so "study waves are fast"
reads the phase, not the cause.** The fill23+fill24 cohort landed fill23
first (11 of the first 11 lands are fill23, counting the 04:06 wave's
eight), then flipped: the 04:24 tail is 4/5 fill24. The 04:06 wave is
9/12 SL-GOAL studies interleaved with a 3-row SL-PLAN sub-batch; the 02:37
drain subset is 14/15 studies but the wave feeding it is tag-mixed
(fill8/fill17/fill3/fill2/fill4/none). Kind and tag shares move because
different seats finish and clear FIX rounds at different times (F5), not
because the lander changes mode. The 2026-12-10 caution stands, now with a
within-cohort reversal as the counterexample: any rule of the form "file
only studies so waves drain fast" would have predicted the 04:24 tail
wrongly in size (5, not ~20) while getting its kind right by accident.

**F4 — The 04:24 wave is a cohort tail, and the tail signature is
measurable: small n, one kind, one dominant tag, a long pre-gap, then
silence.** n=5 against the cohort's 47 (brief denominator), 5/5 one kind,
4/5 one tag, 770 s pre-gap, 1352 s of post-wave silence to the freeze with
READY-after-FIX = 0 (brief). The 04:06 wave is the cohort's main intake
(9 fill lands in 140 s); the two 03:41/03:44 singletons are its trickle
head. A leader who files a top-up because "the last wave was small" is
reading the tail backwards: the smallness is the evidence that the READY
subset is exhausted and the residue is FIX/HELP work, which no filing
trigger lands.

**F5 — Filed time is not ready time; the trigger that matters is the READY
post after work and FIX rounds.** fill24 was filed as a wave at
02:21-02:25Z (`tests/test_claimer_velocity_1210.py`, 2026-12-11) yet its
first git land is 04:06:33Z (git10) and four of its five pre-freeze lands
arrive only in the 04:21:27Z tail — a ~2-2.5 h filed-to-landed span spent
in work and re-push rounds, not in the landing queue. The brief's own
sibling allocations show the mechanism for the tail's last row (git23:
FIX-r3 04:07:21Z -> READY 04:14:43Z -> LANDED-note 04:24:33Z, brief-stated;
full journey is the git23 sibling study, not re-derived here). Trigger
rules keyed on filing minute predicted a fill24 wave near 02:30Z; the
observed fill24 lands came 96-120 minutes later, in two waves.

**F6 — Wave size is capped by the READY-filtered subset, so open count
overpredicts the next wave.** At the freeze the cohort stands at 16 landed
of 47 with 26 FIX-last and 5 HELP-blocked (brief categories) — the 31
non-landed, non-ready rows cannot appear in any wave until a FIX or HELP
flip makes them READY again. The same filter explains the 02:37 shape: the
drain's 15 are the tail positions 11-25 of a 25-land cluster whose first
10 lands belong to the preceding READY cohort. Expecting a wave of size
"open rows" (the brief's fill7 premise counts 49 -> 56 open seats the same
way) systematically overstates the next wave; the predictand is
READY-last by tag at snapshot time.

## Sources

Every row carries a date; age class uses this file's thresholds.
In-threshold dated sources: 10 (tool 4, method 6). The two external method
rows are as catalogued in the landed predecessors and were not re-fetched
this run; that is stated, not hidden.

| # | Source | Date | URL / identifier | Age class |
|---|---|---|---|---|
| 1 | This clone `git log` committer replay, HEAD `b45d214a8b968b6fad0526a5899e9ac826b154f9` (105 commits, 2026-12-11T00:00Z-05:00Z) | 2026-12-11 | git log --format=%cI (local) | tool, within 60d |
| 2 | This row's brief t_261211044942a77b1d (04:24:27/30/33Z hub lands; 16/47 and freeze categories at 04:44:50Z) | 2026-12-11 | this row brief (board-side, not stored in clone) | tool, within 60d |
| 3 | This repo: one snapshot pass in stored order | 2026-12-11 | superleader/landing_process.py:973-988 (local) | tool, within 60d |
| 4 | This repo: append-on-enqueue queue, `pop(0)` dequeue | 2026-12-11 | superleader/landing_queue.py:371-376,480 (local) | tool, within 60d |
| 5 | Lander wave batching study (120 s clusters; backlog-depth mechanism) | 2026-12-11 | studies/lander-wave-batching-1210.md (local) | method, within 2y |
| 6 | Wave landing order study (snapshot semantics; seat/age refuted; stamp winner) | 2026-12-11 | studies/wave-landing-order-1210.md (local) | method, within 2y |
| 7 | Embedded 02:37 drain speed study (hub window, READY window, exact lags) | 2026-12-11 | tests/test_evidence_wave_speed_1210.py:38-69,180-191 (local) | method, within 2y |
| 8 | Embedded 02:37 drain cadence study (git subset 238 s; 751 s pause) | 2026-12-11 | tests/test_lander_drain_cadence_1210.py:60-112 (local) | method, within 2y |
| 9 | Backpressure dispatch under rate limits (via landed predecessors, not re-fetched) | 2026-11-02 | https://arxiv.org/abs/2611.02926 | method, within 2y |
| 10 | Justitia fair scheduling of task-parallel agents (via landed predecessors, not re-fetched) | 2025-10-19 | https://arxiv.org/abs/2510.17015 | method, within 2y |

Proven math (flagged, any age, kept out of the table so counting stays
clean): Little's law 1961 — during a landless interval ready work
accumulates at the seat-finish rate and drains at the one-lander service
rate once a snapshot contains it; conservation law — one work-conserving
sequential server has the same mean wait under any order, so trigger rules
change *who* lands in a wave, never the saturated pace.

## Ranked recipe: wave-trigger rules for the leader (first = do first)

Scored 1-5, 5 best, criteria stated before scoring: **C1 predictability**
(forecasts next wave's existence, size and composition) · **C2 verdict
safety** (5 = cannot change any land/send-back/hold) · **C3 build cost**
(5 = no code) · **C4 testability** (red-green in suite or measurable next
wave) · **C5 dated evidence** in this file.

| Rank | Option | C1 | C2 | C3 | C4 | C5 | Total /25 |
|---|---|---|---|---|---|---|---|
| 1 | **A. Trigger on READY supply at the snapshot: before expecting or filing a wave, count READY-last by cohort tag at the latest freeze; pair it with the stamp below so the count is recorded, not reconstructed** | 5 | 5 | 3 | 5 | 5 | **23** |
| 2 | B. Leader-only trigger hygiene, no code: read waves on the git clock with sha-matched hub lags; split clusters at internal gaps >=20 s or kind flips; apply the tail test (small n + one tag + silence = residue work, not intake) | 4 | 5 | 5 | 3 | 4 | 21 |
| 3 | C. Trigger on hub wave minutes / hub spacing | 2 | 5 | 5 | 2 | 1 | 15 |
| 4 | D. Trigger on filing minute, seat, or row age | 1 | 5 | 5 | 3 | 1 | 15 |

Why the losers lose: **C** mis-dates the 04:24 tail by 135-147 s and
compresses its pace 3x (F2), and has no 04:10-wave times at all. **D** is
refuted twice over: seat/age inversions in the landed order study, and the
fill24 filed-to-landed span of ~2-2.5 h (F5). **B** is right and applies
today, but without a recorded READY-at-snapshot count its central predictand
(F6) must be reconstructed from briefs each time — it is the interim rule
until A lands, exactly as in the order study.

**Winner: A, with B applied immediately.** A is one measurement rule plus
one inherited builder step, not a new lander feature: stamp each queue
record with `enqueued_at` and the `pass_id` of the first snapshot that
processes it (`superleader/landing_queue.py:371-376`;
`superleader/landing_process.py:983-988`), so "READY depth by tag at
snapshot" and "which pass triggered this wave" are read from the record.
Expected effect, falsifiable next wave: a wave's size equals the previous
snapshot's READY count for its tags minus records a verdict holds back,
its hub span is the git span compressed by a shrinking lag, and a
no-READY snapshot produces no wave regardless of open count.

### First executable step (winner's builder row, inherited spec)

- **Red first:** `tests/test_landing_queue_order.py` — the file the landed
  order study already specifies (`studies/wave-landing-order-1210.md:320-342`):
  `enqueue` stamps `enqueued_at`, `list()` orders by `(enqueued_at, row,
  branch)`, each record carries its first processing `pass_id`, and a
  re-enqueued record keeps the earliest `enqueued_at` with a fresh sequence.
- **Then wire:** stamp at `superleader/landing_queue.py:371-376`, snapshot
  id at `superleader/landing_process.py:983`.
- **Leader check until it lands (B, zero code):** at every freeze, record
  READY-last / FIX-last / HELP-blocked by cohort tag (the brief's
  04:44:50Z recount is the template) and the git-clock clusters since the
  last freeze; a wave is "triggered" only when a non-zero READY count for a
  tag is followed by that tag's lands in the next cluster. Red condition:
  a cluster lands a tag whose recorded READY count was zero, or a non-zero
  READY count produces no land in the next snapshot — either refutes A as
  stated and is the next study's datum.

## Honest negatives

- Hub times for git9 and git8 (rows 1-2 of E2) and for the whole "04:10
  wave" are in neither the brief nor this clone. The 04:06:17-04:08:37Z
  cluster is identified as the 04:10 candidate by elimination (only
  >=5-land cluster in 03:30-04:20Z) and by the morning's established
  135-147 s hub-lag band; if the brief's 04:10 label denotes a different
  grouping, E1/E4 git facts stand and only the label match changes.
- The 47 denominator and the FIX-last/HELP-blocked split at freeze are
  brief-only (no board store in this clone). The 16 numerator is
  git-recomputed and matches; no per-row board state is claimed here.
- READY depth at each snapshot — the winner's own predictand — is not
  recorded anywhere in this clone (the missing-stamp debt). F1/F6 are
  therefore established by elimination across three waves and two brief
  snapshots, not by a direct READY-series fit; that is precisely why the
  stamp is the first builder step rather than a claimed constant threshold.
  No numeric READY threshold is proposed: none can be fitted from two
  snapshots without inventing numbers.
- Composition is correlated with finish/FIX timing, not proven causal in
  either direction (F3). The tail signature (F4) describes this cohort's
  16 lands; whether every cohort tails this way is the next waves' check.
- The git23 FIX-r3 -> READY -> LANDED chain in F5 is brief-stated for the
  sibling study; only its endpoint (commit `870f7ae`, hub 04:24:33Z) is
  used here, and both sides of that endpoint are in E2.

## Check

- Brief CHECK (on the temp-applied READY-PATCH, then removed):
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/wave-0424-composition-1210.md`
  (must be >=5; output recorded in the landing commit for this row and in
  the carrier test's RESULTS line).
- Freshness (temp-applied): `python3 tools/study_freshness_check.py studies/wave-0424-composition-1210.md`
  (must exit 0, no STALE line).
- Carrier tests: `python3 -m pytest tests/test_wave_0424_composition_1210.py -q`
  (red on empty text first, green embedded; one xfail-strict pin for the
  landed file).
- Full suite: `python3 -m pytest -q` (whole suite; this row changes no code).
- Only the carrier changed: `git status --short` shows only
  `tests/test_wave_0424_composition_1210.py` added (harness `opencode.json`
  edit restored before commit, not committed).

## FIX response - burst_lander round 2 (2026-12-11, this row's round-3 brief)

FIX quoted in this round's brief: "changed files outside the brief's FILES:
studies/wave-0424-composition-1210.md [burst_lander round 2]" -
sent back on row `t_261211044942a77b1d` after the round-2 commit
`962e8ddf0fa1bc180b632aa3cc24aa2e6dff1861` (2026-12-11). Answered here,
in the study text this carrier embeds:

- **Diff was exactly the allocated file, twice.** Round 1:
  `4483a2dcf6b7a570e2eb461cd2d84d0be28386e6` (397 insertions) and round 2:
  `962e8ddf0fa1bc180b632aa3cc24aa2e6dff1861` (436 insertions), each against
  its base listing only `studies/wave-0424-composition-1210.md`. The
  harness `opencode.json` edit was restored before both commits
  (`git checkout -- opencode.json`, 2026-12-11) and again this round; it
  is never staged, so the dirty-tree cause in
  `studies/files-section-acceptance-1210.md:108` does not apply here.
- **Cause is the board-side brief shape, measured live this round:**
  `files_of` on the prose FILES shape returns `["One"]` and on the
  seat-prefixed allocation line for git14 returns `["git14"]`, because
  the cleaner keeps only the first token
  (`superleader/files_disjoint.py:103-107`); a no-heading brief returns
  `[]` (`:284-286`). Both red shapes are pinned at
  `tests/test_lander_batch_gaps_1210.py:449-452` and censused at
  `studies/files-section-acceptance-1210.md:97,110,116,121-127`. Round 2
  already carried the pinned plain-path shape as this file's closing
  section and `files_of(this whole file)` returned exactly
  `["studies/wave-0424-composition-1210.md"]` (measured 2026-12-11) -
  and still drew this FIX, because the lander reads the board-side
  brief, not this file. No repo diff can rewrite that brief.
- **DECIDED (round 3): test-carrier delivery, the landed round-2
  precedent.** Siblings drawing the identical round-2 FIX landed
  2026-12-11 changing only a `tests/` file carrying the study verbatim:
  git49 `bc7d40f`, git38 `a32a318`, git50 `b45d214`. This branch does the
  same: only `tests/test_wave_0424_composition_1210.py` changes, carrying
  this study verbatim as its embedded text; the lead writes that text to
  `studies/wave-0424-composition-1210.md` and removes the carrier's
  xfail-strict pin (its XPASS is the patch-landed signal). Changing
  `superleader/files_disjoint.py` from this row would itself be a changed
  file outside this brief's FILES, so it is not done here; the parser
  fix is hub-side (plain-path per-seat slice before the lander reads it,
  `studies/files-section-acceptance-1210.md:110`).

## FILES
studies/wave-0424-composition-1210.md (new)
'''
# --- END studies/wave-0424-composition-1210.md (READY-PATCH) ---


def _delta(a, b):
    fmt = "%Y-%m-%dT%H:%M:%SZ"
    return int((datetime.strptime(b, fmt).replace(tzinfo=timezone.utc)
                - datetime.strptime(a, fmt).replace(tzinfo=timezone.utc)).total_seconds())


def test_embedded_study_passes_brief_check_shape():
    dated = [ln for ln in STUDY_TEXT.splitlines()
             if re.search(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", ln)]
    assert len(dated) >= 5, len(dated)


def test_sources_table_has_at_least_five_dated_rows():
    section = STUDY_TEXT.split("\n## Sources\n", 1)[1].split("\n## ", 1)[0]
    assert len(re.findall(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", section)) >= 10


def test_study_note_five_parts_present():
    for part in ("ASKS:", "BEST:", "DATA:", "PLAN:", "DONE-10/10:"):
        assert part in STUDY_TEXT, part


def test_evidence_table_carries_anchor_rows_and_timestamps():
    for needle in ("870f7ae", "5e91b2c", "2c58c5d", "984d9cb", "007e489",
                   "t_2612110245501fd19b", "t_2612110222077a471f",
                   "t_2612110221584b50a9", "04:24:27Z", "04:24:30Z",
                   "04:24:33Z", "04:44:50Z", "02:37:16", "16/47"):
        assert needle in STUDY_TEXT, needle


def test_anchor_spans_and_hub_lags_recomputed():
    day = "2026-12-11T"
    # 04:24 wave, git clock: gaps 21/12/9/9 s over a 51 s span.
    wave = ["04:21:27", "04:21:48", "04:22:00", "04:22:09", "04:22:18"]
    gaps = [_delta(day + a + "Z", day + b + "Z") for a, b in zip(wave, wave[1:])]
    assert gaps == [21, 12, 9, 9]
    assert _delta(day + wave[0] + "Z", day + wave[-1] + "Z") == 51
    # Hub lags for the three brief-named lands shrink 6 s per row.
    lags = [_delta(day + g + "Z", day + h + "Z") for g, h in
            (("04:22:00", "04:24:27"), ("04:22:09", "04:24:30"),
             ("04:22:18", "04:24:33"))]
    assert lags == [147, 141, 135]
    # Comparators and freeze arithmetic used in Findings F1-F6.
    assert _delta(day + "04:06:17Z", day + "04:08:37Z") == 140
    assert _delta(day + "02:30:04Z", day + "02:34:02Z") == 238
    assert _delta(day + "04:22:18Z", day + "04:44:50Z") == 1352
    assert 2 + 9 + 5 == 16 and 11 + 5 == 16
    for value in ("147", "141", "135", "51 s", "140 s", "238 s", "1352 s",
                  "770 s", "793 s", "751 s", "2 + 9 + 5 = 16"):
        assert value in STUDY_TEXT, value


def test_ranked_recipe_do_first_named():
    assert "| 1 | **A." in STUDY_TEXT
    assert "Winner: A" in STUDY_TEXT
    assert "do first" in STUDY_TEXT


def test_files_of_brief_root_cause_measured():
    assert files_of("## FILES\nOne file per seat as allocated above.\n") == ["One"]
    assert files_of("## FILES\n- git14 -> studies/wave-0424-composition-1210.md\n") == ["git14"]
    assert files_of("## FILES\nstudies/wave-0424-composition-1210.md (new)\n") == [
        "studies/wave-0424-composition-1210.md"]
    assert files_of(STUDY_TEXT) == ["studies/wave-0424-composition-1210.md"]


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
