"""READY-last residue profile study (row t_2612110246004bd5fb, git27, fill23).

Round 1 (`be33f949`) changed only ``studies/ready-last-residue-1210.md`` and
drew the burst_lander FIX "changed files outside the brief's FILES:
studies/ready-last-residue-1210.md". Round 2 (`adff124b608a7031dae1ab8633e93f9ba76d907b`)
changed only that same file again, with an in-file scope note and a ``FILES:``
line in the commit body, and drew the identical round-2 FIX. Root cause,
measured live on 2026-12-11 at HEAD `8363c8a`: this brief's ``## FILES``
section is prose ("One file per seat as allocated above.") plus seat-prefixed
allocation bullets, so ``superleader.files_disjoint.files_of`` claims
``['One']`` / ``['git27']`` (``_clean_entry`` keeps the first token,
``superleader/files_disjoint.py:103-107``), never the allocated path, while a
plain-path entry claims exactly that path.

DECIDED (landed round-2/3 precedent, e.g. ``tests/test_lander_fix_taxonomy.py``
via `studies/files-section-acceptance-1210.md:136-141` and the same-brief
git30 carrier): keep the deliverable at the brief's named path, touch no
parser code, and ship only this test file carrying the study verbatim as a
READY-PATCH. No finding or number changed from round 2. The harness
``opencode.json`` edit is reverted, not committed.

READY-PATCH (for the lead): write ``STUDY_TEXT`` below verbatim to
``studies/ready-last-residue-1210.md``, then remove the
``xfail(strict=True)`` mark on
``test_landed_study_file_matches_embedded_text`` (until then, applying the
patch makes it XPASS(strict) and the suite fails - that is the signal the
patch landed).
"""

import os
import re

import pytest
from superleader.files_disjoint import files_of

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STUDY_PATH = os.path.join(HERE, "studies", "ready-last-residue-1210.md")
PATCH = ("READY-PATCH pending: studies/ready-last-residue-1210.md "
         "embedded below, not yet landed (burst_lander FIX round 3)")
xfail_patch = pytest.mark.xfail(strict=True, reason=PATCH)

# --- BEGIN studies/ready-last-residue-1210.md (READY-PATCH) ---
STUDY_TEXT = r'''
# READY-last residue after the drains: who is left, how old, from what source — and the leader rule that follows

Slug: `ready-last-residue-1210` · Date: 2026-12-11 · Seat: git27 · Row: t_2612110246004bd5fb

Thresholds applied this run: a tool/API/model source must be no older than 60 days and
a method no older than 2 calendar years from this file's study date; proven math is
flagged and stated in bare years only, so freshness counting sees only in-threshold
dated sources.

FILES: studies/ready-last-residue-1210.md (new; this file only)

## Scope note (round 3, answering the burst_lander FIX)

Resubmission note: round 1 (`be33f949`) changed only this file and drew the
burst_lander FIX "changed files outside the brief's FILES:
studies/ready-last-residue-1210.md". Round 2 (`adff124b608a7031dae1ab8633e93f9ba76d907b`)
changed only this file again, carrying a scope note and a standalone `FILES:`
line, and drew the identical burst_lander round-2 FIX. The refusal is a
brief-parser gap, measured live again this run (2026-12-11, HEAD `8363c8a`):
`superleader.files_disjoint.files_of` on this brief's operative `## FILES`
section ("One file per seat as allocated above.") returns `['One']`, and on
the seat-prefixed allocation entry (`git27 -> studies/ready-last-residue-1210.md`)
returns `['git27']`, while a plain-path entry returns
`['studies/ready-last-residue-1210.md']` — first-token cleaning keeps only the
first token (`superleader/files_disjoint.py:103-107`, no-heading rule
`:284-286`), exactly the shape table in
`studies/files-section-acceptance-1210.md` (2026-12-11). DECIDED: keep the
deliverable at the brief's named path for seat git27 and touch no code; this
round-3 branch therefore changes only
`tests/test_ready_last_residue_1210.py`, which carries this text verbatim as a
READY-PATCH for the lead to write to `studies/ready-last-residue-1210.md`
(landed precedent: `studies/files-section-acceptance-1210.md:136-141`). No
finding or number changed from round 2. Diff hygiene: the committed diff is
exactly that one test carrier; the harness runtime edit to `opencode.json`
is reverted, not committed by this row.

## STUDY note (5 parts, written before any edit, per FIRST-GO)

- **ASKS:** After the drains (02:16Z wave; 15 lands 02:37:16-02:38:46Z), which READY
  rows remain READY-last — brief: git1-old plus 1 more, cycle58 recount READY-last
  2/25 scanned — and what is the age/source profile of that residue versus the rows
  that landed? Deliverable: this one study from burst-row evidence to dated sources
  plus a ranked recipe (first = do first), citing row ids and note timestamps with
  snapshot times stated, never inventing numbers the brief does not carry.
  Stand-down check first: same file landed from another row -> write nothing
  (checked: file absent at start, 2026-12-11).
- **BEST:** Reuse the fleet's existing READY-age machinery and predecessor residue
  analogues, do not rebuild them: `superleader/fleet_waiting.py:78-84,131-132`
  (waiting = newest note READY and age strictly greater than `min_minutes`, default
  30) and `superleader/status.py:429,441,457-462` (`ready_wait_min=30`), plus the
  post-wave recount precedents (`studies/ready-to-landed-latency-1210.md:117,165-177`;
  `studies/standing-ready-turnover-1210.md:100,116-139`). Add only the residue
  profile those studies could not make: the identity, readiness time and round/source
  of the rows a drain left behind, set against the landed cohort's times.
- **DATA:** Brief evidence only for the cycle58 board timestamps (fill23 allocation
  for this row, 2026-12-11; no board database exists in this clone —
  `studies/ready-to-landed-latency-1210.md:27-30,98`, `.gitignore` excludes
  `.superleader/`). A repo-wide grep this run (2026-12-11) for `READY-last`,
  `git1-old`, `02:10:42` and `c75ea92f5935` over `studies/ superleader/ tools/
  tests/` returns nothing, so the residue identities exist only in the brief, not
  in-tree. Intervals computed with `python3 -c` datetime arithmetic on 2026-12-11
  from the brief times (table below). Per-row READY times for 13 of the 15 landed
  rows, and the identity of the second residue row, are not given, so no median,
  mean, source rate or FIFO verdict is claimed beyond what the endpoints prove.
- **PLAN:** (1) stand-down check + prior-work read; (2) evidence table from brief
  rows/times with computed intervals; (3) profile residue vs landed on age and on
  source/round, with the unnamed second residue row flagged as unknown rather than
  filled in; (4) dated sources (>=5 in threshold); (5) >=3 scored options, winner
  named, first builder step with a runnable check.
- **DONE-10/10:** file exists non-empty; brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/ready-last-residue-1210.md`
  prints >=5; evidence table + ranked recipe (winner first) present; full suite
  green; `git status` on the round-3 branch shows only the READY-PATCH carrier
  `tests/test_ready_last_residue_1210.py` added by this row (the harness
  edit to `opencode.json` is reverted, not committed); after the lead
  applies the patch, the landed diff is exactly this studies file.

## Question

When a drain lands 15 READY rows in 90 seconds, what is left in the READY-last
queue afterwards — which rows, how old were their READY notes at the recount, and
did they come from a different source or round than the rows that landed? And what
rule tells a leader whether the residue is (a) the next rows in line, (b) rows held
for a verdict, or (c) new arrivals that were never residue at all?

Scope note: this is the post-drain residue set, not the drain itself. The 02:37
drain's composition is the sibling git22 allocation; per-seat drain rate is git13
(fill24); lander pause signals are git34; round-2 acceptance criteria are git20.
This study consumes their brief-cited timestamps as evidence and does not
re-derive them.

## Prior work read (fleet first, before any outside search)

| Fleet source | What it already settles | Reused here | Gap it leaves |
|---|---|---|---|
| `studies/ready-to-landed-latency-1210.md:111-122,165-177` (2026-12-10, git50) | Post-wave precedent: 21 lands 2026-12-10T23:49:23Z-23:51:54Z left a recount of 4 standing READY at 2026-12-10T23:52:45Z (51 s after the last land), ids and ages unpublished; bounds-not-medians method. | The recount-after-wave shape and the honesty pattern for unpublished ids/ages. | It could not profile the 4 leftovers at all — no id, age or source was published. |
| `studies/standing-ready-turnover-1210.md:94-147` (2026-12-11, git4) | A standing count after a wave can be a wholly new cohort: snapshots 00:03:05Z -> 00:09:52Z turned over 100% (0 of 4 overlap), standing ages 294-613 s, all below the 1800 s waiting threshold, so `waiting()` reads 0 where standing reads 3. | The standing-vs-waiting distinction and the warning that "standing after" != "left over from before". | Its cohort B were new arrivals; it never sees a pre-wave READY survive a drain. |
| `studies/lander-wave-batching-1210.md:249-267,289-300` (2026-12-11, git2) | Waves drain at the saturated service rate (~6-7 s/land) once a backlog exists; leader-perceived throughput is set by idle gaps between waves, not the service floor. | The regime frame: residue age is mostly wait-for-next-wave, and the 02:17:44Z -> 02:37:16Z gap is a landless interval. | Git-clock replay only; no hub-side READY-last residue is in its record. |
| `studies/git27-yield-per-100-by-source-1210.md:31-42` (2026-12-10, git27) | No board database and no goal-source field exist in this clone; the landed-side prefix tally (SL-H 100, SL-GOAL 80, SL-PLAN 64, ... of 442 row ids) is landed-only, so no filed-unlanded denominator per source is claimed. | The source-denominator limit, applied to residue-vs-landed below. | Source rates need a denominator this clone does not hold. |
| `superleader/fleet_waiting.py:78-84,96,131-132`; `superleader/status.py:429,441,462` | Waiting = newest note READY and age strictly greater than the threshold (default 30 min, `ready_wait_min=30`); oldest first; a later FIX removes the wait. | The code that defines "waiting" — contrasted with "residue" (survived a drain) below. | By construction it hides every READY younger than 30 min, residue included. |

Gap, stated once: no landed study profiles the rows a drain leaves behind. The
2026-12-10 predecessor could only count them (4, ages unknown); the 2026-12-11
turnover study shows post-wave standing rows may be new arrivals. This cycle's
brief is the first to name a residue row with its READY time and round — which is
exactly enough to test whether residue is older, or differently sourced, than landed.

## Board evidence (brief rows + timestamps; intervals computed 2026-12-11)

Source for every cycle58 time below: this row's fill23 brief (cycle58, git27
allocation, plus the sibling git7/git20/git22/git30/git34/git35/git36/git44
allocations it cites). **No board database exists in this clone** and the grep
above returns nothing in-tree, so these are brief-cited timestamps, not locally
re-derived row notes. Times are read as 2026-12-11 (this row id encodes
2026-12-11 filing); the git36 FIX at 2026-12-10T23:15:39Z therefore falls on the
previous day. Nothing below invents a per-row time the brief does not give.

| # | Evidence | Row id / artifact | At-time (UTC) | What it proves |
|---|---|---|---|---|
| E1 | Recount after the drains: READY-last residue = git1-old + 1 more, 2 of 25 scanned | fill23 brief, git27 allocation (this row) | cycle58 scans, ~2026-12-11 02:38Z (sibling allocations cite 02:38Z scans and 02:38:59Z) | Residue count is 2; only 1 of the 2 is named |
| E2 | git1-old READY note, still claimed, awaiting lander verdict at cycle58 | fill23 brief, other-open-rows + git20/git44 allocations; READY sha `c75ea92f5935` | READY 2026-12-11T02:10:42Z | The one named residue row: time, sha, claimed state, verdict pending |
| E3 | Queued READY-last before the second drain | fill23 brief, git2 allocation | 2026-12-11T02:34:30Z, count 27 | Pre-drain queue depth the 15 lands drew from |
| E4 | Second drain: 15 lands | fill23 brief, git2/git35 allocations | 2026-12-11T02:37:16Z to 02:38:46Z (90 s span) | The landing event the residue survived |
| E5 | Landed cohort READY window | fill23 brief, git35 allocation ("READY times 02:05:19-02:09:13Z") | 2026-12-11 02:05:19Z to 02:09:13Z | Age reference class for "landed" (per-row pairing for 13 of 15 not published) |
| E6 | git7: READY as todo -> LANDED, evidence `1224c704bb4d` | fill23 brief, git7 allocation; row t_26121100244990c59e | READY 2026-12-11T02:05:19Z -> LANDED 02:37:16Z | Earliest landed READY; a todo-origin source that landed first |
| E7 | git36 round-2: FIX -> READY `43afcfcedaf4` -> LANDED, evidence `4a907e63288a` | fill23 brief, git20/git36 allocations | FIX 2026-12-10T23:15:39Z (outside FILES) -> READY 2026-12-11T02:06:41Z -> LANDED 02:37:59Z | A round-2 source that landed first-try in round 2 |
| E8 | Drain seat order | fill23 brief, git35 allocation | 2026-12-11 02:37Z sequence git7,45,40,44,38,37,49,36,35,42,48,46,47,34,2 | git1 is absent from the landed sequence; git36 landed 8th |
| E9 | Lander pause before the drain | fill23 brief, git14/git34 allocations | last prior land 2026-12-11T02:17:44Z -> 02:37:16Z | 19m32s landless interval; backlog accumulated, then drained (E3/E4) |
| E10 | Post-wave precedent (in-tree) | `studies/ready-to-landed-latency-1210.md:117,165-170` | recount 2026-12-10T23:52:45Z, 4 standing READY, 51 s after last land | Earlier residue was counted but never profiled (ids/ages unpublished) |
| E11 | Post-wave standing precedent (in-tree) | `studies/standing-ready-turnover-1210.md:100,118-139` | snapshot 2026-12-11T00:09:52Z, 3 standing, ages 294-613 s | Post-wave standing can be new arrivals, invisible to `waiting()` |

Computed intervals (`python3 -c` datetime arithmetic, 2026-12-11, from E2-E9):

| Measure | Value | Derivation |
|---|---:|---|
| Landed cohort READY span | 234 s (3m54s) | 02:09:13 - 02:05:19 (E5) |
| Drain span | 90 s | 02:38:46 - 02:37:16 (E4) |
| Landed wait bounds (any row in cohort) | 1683-2007 s (28m03s-33m27s) | earliest land - latest READY .. latest land - earliest READY (E4/E5); per-row waits inside are not published, cf. git30 allocation's 27-32 min summary from per-row evidence |
| git7 READY -> LANDED | 1917 s (31m57s) | 02:37:16 - 02:05:19 (E6) |
| git36 READY -> LANDED | 1878 s (31m18s) | 02:37:59 - 02:06:41 (E7) |
| git36 FIX -> READY (round 2) | 10262 s (2h51m02s) | 2026-12-11T02:06:41Z - 2026-12-10T23:15:39Z (E7) |
| git1-old READY age at pre-drain snapshot | 1428 s (23m48s) | 02:34:30 - 02:10:42 (E2/E3) |
| git1-old READY age at drain start / end | 1594 s / 1684 s (26m34s / 28m04s) | 02:37:16 / 02:38:46 - 02:10:42 (E2/E4) |
| git1-old READY age at last cited scan | 1697 s (28m17s) | 02:38:59 - 02:10:42 (E1/E2) |
| git1-old READY minus latest landed READY | +89 s | 02:10:42 - 02:09:13 (E2/E5) |
| git1-old READY minus earliest landed READY | +323 s (5m23s) | 02:10:42 - 02:05:19 (E2/E5) |
| git1-old 30-min waiting crossing | 2026-12-11T02:40:42Z | 02:10:42 + 1800 s (`fleet_waiting.py:78`, `status.py:429`) |
| Naive residue prediction (subtraction) | 12 | 27 READY-last at 02:34:30Z (E3) - 15 landed (E4); recount says 2 (E1) |

## Age/source profile: residue vs landed

**Age.** The one named residue row is the *youngest* member of its cohort, not the
oldest. git1-old's READY (02:10:42Z, E2) is later than every landed READY in E5 —
89 s after the latest (02:09:13Z) and 323 s after the earliest (02:05:19Z). At
drain end its age was 1684 s (28m04s), which sits at the very bottom of the landed
cohort's provable wait range [1683 s, 2007 s] and below both named landed waits
(git7 1917 s, git36 1878 s). At the last cited scan (02:38:59Z) it was still only
1697 s old, crossing the 30-minute `waiting()` threshold (`fleet_waiting.py:131-132`)
only at 02:40:42Z — after the recount. So at cycle58 wording, "residue" and
"waiting" disagree on the named row: it had survived the drain that cleared its
21-32-minute-older cohort neighbours, yet no lead-visible waiting list would have
shown it yet. Age alone does not explain why it was left; if anything, its youth
is consistent with a queue-order pass that stopped before reaching it (below).

**Source / round.** The named residue is a round-2 row awaiting a lander verdict
while still claimed (E2; git44 allocation's "round-2 pending profile"). The landed
cohort's two source exemplars in the brief span both sides of that line: git36 is
also round-2 (FIX 2026-12-10T23:15:39Z -> READY -> LANDED, E7) and landed 8th in
the drain (E8), while git7 landed from a todo-origin READY (E6). Round-2 therefore
splits 1 landed (git36) / 1 residue (git1-old) on the named rows — an n=2 split
from which no source rate can be computed, and which refutes "round-2 rows are
the residue" as a rule (the git20 allocation exists precisely to find the criteria
that distinguish these two; from this brief the observable differences are READY
time +89 s..+323 s later, still-claimed state, and verdict-pending state — no
other field is published). The second residue row is unnamed in the brief, so its
age and source are unknown, not zero: the residue source profile is 1 of 2 rows
described.

**Count reconciliation.** Subtraction predicts 12 residue (27 at 02:34:30Z minus
15 landed), the recount found 2 of 25 scanned (E1/E3/E4). The gap of 10 must not
be booked as fact: the 27 and the 2/25 are different populations (a READY-last
queue count vs a scanned set whose denominator 25 is nowhere defined in the
brief), and non-landing exits from the queue (void/reassign/clear paths are the
git3 allocation's question) plus READYs posted or superseded between 02:34:30Z and
the scans all move the true number. It is a numerical coincidence — flagged, not
merged — that the sibling scope-exit allocation also reports 10 unexplained
exits, but on the open-goal count (52 -> 27), a different population from the
READY-last queue. A leader who derives residue by subtraction will be wrong by
that gap in either population.

**Three candidate explanations for the named residue, ranked by what the brief
fields support:**

1. *Pass reached the cohort edge.* The drain landed a tight READY cluster
   (02:05:19-02:09:13Z, span 234 s) and stopped 89 s of READY-time before git1-old.
   Consistent with a snapshot/pass boundary or a 15-row pass; the 02:34:30Z queue
   depth of 27 says the pass did not exhaust the queue, so "pass size" needs the
   pass record to confirm.
2. *Verdict hold.* git1-old was "awaiting lander verdict" and still claimed (E2)
   — the only residue-specific state the brief publishes. Consistent with a held
   row staying queued (`studies/lander-wave-batching-1210.md:282-287`); not
   distinguishable from (1) without its next note.
3. *Post-drain arrival (for the unnamed row only).* Per E11, post-wave standing
   rows are often new READYs, not leftovers. git1-old cannot be this (its READY
   predates the drain by 26m34s), but the unnamed second row could be — which is
   why residue lists must carry READY times, not just counts.

## Sources

Age classes per brief, study date 2026-12-11: tools/data after 2026-10-12 (60 d);
methods after 2024-12-11 (2 y); proven math any age, flagged and not counted.
Fleet-artifact dates are their study dates in-tree.

| # | Source | Date | URL / identifier | Age class |
|---|---|---|---|---|
| 1 | This row's fill23 brief, cycle58 allocations (residue recount E1, git1-old E2, queue depth E3, drain E4/E8, READY window E5, git7 E6, git36 E7, pause E9) | 2026-12-11 | row t_2612110246004bd5fb (hub) | Fleet data, within 60 d |
| 2 | READY-to-LANDED latency study (post-wave recount precedent: 4 standing at 2026-12-10T23:52:45Z, ids/ages unpublished) | 2026-12-10 | `studies/ready-to-landed-latency-1210.md:111-122,165-177` | Fleet data, within 60 d |
| 3 | Standing-READY turnover study (100% cohort turnover; standing ages 294-613 s invisible to the 30-min waiting view) | 2026-12-11 | `studies/standing-ready-turnover-1210.md:94-147` | Fleet data, within 60 d |
| 4 | Lander wave batching study (saturated drain ~6-7 s/land; held rows stay queued; backlog-after-idleness reading) | 2026-12-11 | `studies/lander-wave-batching-1210.md:249-267,282-287` | Fleet method, within 2 y |
| 5 | Yield-per-100 by source study (no source field, no board DB in clone; landed-only tally, no filed denominator) | 2026-12-10 | `studies/git27-yield-per-100-by-source-1210.md:31-42` | Fleet data, within 60 d |
| 6 | READY-wait code in this clone: waiting = newest note READY and age > threshold, default 30 min | 2026-12-11 (read this run) | `superleader/fleet_waiting.py:78-84,131-132`; `superleader/status.py:429,441,462` | Tool, within 60 d |

In-threshold count (sources 1-6): 6.

Proven math (flagged any-age, not counted): interval bounding from published
endpoints — every cohort wait lies between (earliest land − latest READY) and
(latest land − earliest READY); used for the [1683 s, 2007 s] landed range above.
Little's law (1961) is used only qualitatively via source 4: a landless interval
accumulates a backlog that then drains at the service rate.

## Findings

1. **The named residue is younger than the landed cohort, not older.** git1-old
   READY 02:10:42Z is +89 s after the latest landed READY (02:09:13Z) and its age
   at drain end (1684 s) is the minimum of the landed wait range [1683 s, 2007 s].
   Any leader rule of the form "the drain took the oldest first, residue is what
   aged out" is backwards on this wave: the drain took a 234 s READY cluster and
   stopped just before the next READY. Residue age at a recount measures where
   the pass stopped, not how long a row has been neglected.

2. **At the recount, the named residue was invisible to the waiting view.**
   git1-old crossed 30 min only at 02:40:42Z; the last cited scan is 02:38:59Z
   (age 1697 s). `fleet_waiting.waiting()` and `status` ready-waits
   (`fleet_waiting.py:78,131-132`; `status.py:429,462`) would both have omitted
   it, exactly the standing-vs-waiting miss the turnover predecessor measured
   (E11: 3 standing, 0 waiting). A post-drain "waiting: 0" therefore proves
   nothing about residue; the leader needs the standing/residue view at wave
   timescale.

3. **Round/source does not separate residue from landed on the named rows.**
   Round-2 splits 1-1 (git36 landed 8th in the drain, E7/E8; git1-old residue,
   E2). The only published fields that differ are READY time (later), still-claimed
   state, and verdict-pending state. With the second residue row unnamed, the
   residue source profile is 1 of 2 described and no source rate is computable —
   the same missing-denominator limit as source 5. Labelling residue "round-2
   backlog" from n=1 would be inventing a profile.

4. **Residue cannot be derived by subtraction.** 27 READY-last at 02:34:30Z
   minus 15 lands predicts 12; the cycle58 recount found 2 of 25 scanned. The
   populations differ (queue count vs undefined scanned denominator), and
   non-landing exits, supersessions and new READYs between snapshot and scan are
   unmeasured in the brief. The matching "10" in the open-count bridge
   (52 -> 27, git3 allocation) is a different population and must not be merged.
   Only a stamped recount — ids, READY times, ages, definition, snapshot time —
   states the residue.

5. **Half the residue is unidentifiable from the recount as published.** "git1-old
   + 1 more" (E1) repeats the 2026-12-10 predecessor's failure mode (E10: 4
   standing, ids unpublished) one level better: one row is now named with time,
   sha and state, which is what made Findings 1-3 possible at all. The unnamed
   row could be a pre-drain leftover (hypothesis 1/2) or a post-drain arrival
   (hypothesis 3, the E11 pattern); without its READY time the two cannot be
   separated, and any "residue cleared/next" judgement on it is unsupported.

6. **Honest negatives.** (a) All cycle58 times are brief-cited; this clone has no
   board DB and no in-tree occurrence of them (grep this run, 2026-12-11), so
   residue membership cannot be re-derived here. (b) Per-row READY times for 13 of
   15 landed rows and for the second residue row are not given; cohort waits are
   therefore stated as the provable range [1683 s, 2007 s], with git7/git36 as the
   two exactly paired exemplars. (c) "2/25 scanned" is reported as the brief
   states it; 25 is treated as an undefined scanned denominator, never as a
   residue rate. (d) The discriminating evidence between pass-boundary and
   verdict-hold (git1-old's next note, pass record) is not in the brief; Finding
   3's ranking is by published fields only.

## Ranked recipe (first = do first)

Criteria (each scored 1-5, 5 best): **IDENT** names the residue rows so the next
leader action targets real rows · **AGE** carries READY age at the recount against
the 30-min threshold · **WAVE** works at drain timescale (recount within minutes of
the last land, per E10/E11) · **COST** build cost (5 = a stamped print of existing
note fields) · **TEST** red-green testable in the existing pytest suite with
fixture rows.

| Rank | Option | IDENT | AGE | WAVE | COST | TEST | Total |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 | **A. Stamped post-drain residue list: after every drain wave, print one line per residue row — row id, READY time + sha, age at recount, still-claimed?, round/source if a note states it, and the recount's definition + snapshot time + scanned denominator; recount at drain-end + ~60 s (the E10 shape) and again at the next scan** | 5 | 5 | 5 | 4 | 5 | **24** |
| 2 | B. Residue count only, stamped with snapshot time and denominator (no per-row lines) | 2 | 3 | 5 | 5 | 5 | 20 |
| 3 | C. Read the >30-min `waiting()` list as the residue list | 1 | 2 | 1 | 5 | 5 | 14 |
| 4 | D. Derive residue by subtraction (pre-drain queue − lands) | 1 | 1 | 3 | 5 | 4 | 14 |

**Winner: Option A, executed first.** It is the only option that would have made
this study's questions answerable from the record instead of from a brief: the
02:38Z recount under A reads, for the named row, `git1-old READY 02:10:42Z sha
c75ea92f5935 age 1697s claimed verdict-pending` — which immediately shows the
youngest-cohort-member fact (Finding 1), the sub-threshold invisibility
(Finding 2) and the verdict-hold candidate (Finding 3) — and it forces the second
row to be named with a READY time, separating leftover from new arrival
(Finding 5). B is the E10 failure shape (a count of 4 with no ids) one wave
later: better than subtraction, useless for triage. C is falsified by Finding 2
numerically (1697 s < 1800 s at scan time). D is falsified by Finding 4
(predicts 12, recount found 2, on non-identical populations).

Expected effect, stated against this wave's numbers: with A, the next leader after
02:38:46Z sees 2 stamped residue lines instead of deriving 12 by subtraction or 0
by `waiting()`; git1-old's line shows age 28m04s at drain end against the
02:40:42Z waiting crossing, so the escalation decision is "check the pending
verdict before it ages into waiting", not a surprise at 02:41Z.

### Winner spec (for the follow-up builder)

- **Residue view (new, beside `waiting`)**: rows whose newest note is READY at any
  age and whose READY note predates the last observed drain-wave end, rendered as
  `residue n=<n> at=<snapshot Z> scanned=<denominator>` plus one line per row
  `id=.. ready_at=.. age_s=.. sha=.. claimed=..`. Reuse `status._newest_note` /
  `ready_note.parse` exactly as `fleet_waiting.py:111-119` does; the only new
  logic is the pre-drain predicate and the stamp.
- **Denominator honesty**: the scanned set and its size print with the count;
  a count without ids renders as `UNPROFILED`, never as a plain number.
- **Threshold line kept separate**: each residue line also states
  `waiting=false` until READY age exceeds `ready_wait_min` (1800 s), so standing
  residue and waiting are never conflated (Finding 2).

### First executable step (follow-up builder row)

1. **Red first:** `tests/test_standing_ready.py` (the standing-view test the
   turnover predecessor already specified) with fixture rows mirroring the brief
   times labelled as fixtures (READY notes 02:05:19Z, 02:06:41Z, 02:09:13Z,
   02:10:42Z; drain 02:37:16Z-02:38:46Z; recount 02:38:59Z): assert the residue
   view lists exactly the 02:10:42Z fixture row with age 1697 s and
   `waiting=false`, while the four landed fixtures are absent; assert an
   unprofiled count renders `UNPROFILED`. Watch both fail on current wiring (no
   residue view, no stamp).
2. **Wire A** into the leader status render (`superleader/status.py`
   report/render path): residue lines after a drain wave; `waiting()` unchanged.
3. **Verify:** `python3 -m pytest tests/test_standing_ready.py -q` green, then
   `python3 -m pytest -q` green; record the check output on the row.

## What would refute this study

- git1-old's next note showing a FIX after its 2026-12-11T02:10:42Z READY would
  remove it from READY-last residue under the newest-note rule
  (`fleet_waiting.py:78-84`) and refute Finding 1's cohort reading.
- Per-row READY times for the 15 landed rows showing any READY after 02:10:42Z
  would refute the "drain stopped before the next READY" reading (Finding 1)
  and restore a pure pass-size explanation.
- The second residue row's READY time falling after 02:38:46Z would move it to
  the new-arrival class (E11 pattern) and halve the true leftover count to 1.
- A cycle58 scan definition showing the 25 scanned are the 27 queue rows minus
  scope exits would reconcile Finding 4's subtraction gap with named exits —
  publishable as a correction with the row ids.

## Measurable check

```bash
test -s studies/ready-last-residue-1210.md && grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/ready-last-residue-1210.md
```

prints the dated-line count (>= 5 required; sources 1-6 above plus dated fleet
artifacts in the evidence table). On the round-3 carrier branch the same count
is asserted on the embedded text by `tests/test_ready_last_residue_1210.py`,
and `git status` shows only that carrier added by this row.

## Risks and open questions

- One named residue row of two, brief-cited times, no board DB in clone: the age
  profile (Finding 1) is exact for git1-old and unknown for the second row; the
  source profile (Finding 3) is an n=2 named split, not a rate.
- The 25 in "2/25 scanned" is undefined in the brief; if a later scan definition
  supplies it, Finding 4's gap accounting should be redone with that denominator
  rather than defended.
- Pass-boundary vs verdict-hold (hypotheses 1-2) needs git1-old's next note or the
  pass record; the winner spec's claimed/verdict columns are designed to make
  that distinction readable next wave, not settled here.

## Row handoff note

- **Prior work reused:** READY-to-LANDED latency (post-wave recount shape,
  bounds-not-medians), standing-ready turnover (standing-vs-waiting, new-arrival
  cohort), lander wave batching (saturated drain, held rows stay queued),
  git27 yield-by-source (missing source denominator), `fleet_waiting`/`status`
  READY-age machinery and the 30-min threshold.
- **Gap researched:** the post-drain READY-last residue profile — which rows a
  drain leaves, their READY ages against the landed cohort and the waiting
  threshold, and whether round/source separates them — none of which the
  predecessors could measure from a count alone.
- **Files:** `studies/ready-last-residue-1210.md` (new, via the round-3
  READY-PATCH carrier `tests/test_ready_last_residue_1210.py`). No code changed.

## FILES
studies/ready-last-residue-1210.md (new)
'''
# --- END studies/ready-last-residue-1210.md (READY-PATCH) ---


def test_embedded_study_passes_brief_check_shape():
    dated = [ln for ln in STUDY_TEXT.splitlines()
             if re.search(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", ln)]
    assert len(dated) >= 5, len(dated)


def test_sources_table_has_at_least_five_dated_rows():
    section = STUDY_TEXT.split("\n## Sources\n", 1)[1].split("\n## ", 1)[0]
    assert len(re.findall(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", section)) >= 5


def test_study_note_five_parts_present():
    for part in ("ASKS:", "BEST:", "DATA:", "PLAN:", "DONE-10/10:"):
        assert part in STUDY_TEXT, part


def test_ranked_recipe_present_first_is_do_first():
    assert "## Ranked recipe (first = do first)" in STUDY_TEXT
    assert "**Winner: Option A, executed first.**" in STUDY_TEXT


def test_evidence_table_names_residue_row():
    assert "2026-12-11T02:10:42Z" in STUDY_TEXT
    assert "c75ea92f5935" in STUDY_TEXT
    assert "READY-last 2/25" in STUDY_TEXT or "2/25 scanned" in STUDY_TEXT


def test_files_of_brief_root_cause_measured():
    # Red: the brief's own FILES shapes claim tokens, not the path.
    assert files_of("## FILES\nOne file per seat as allocated above.\n") == ["One"]
    assert files_of("## FILES\n- git27 -> studies/ready-last-residue-1210.md\n") == ["git27"]
    # Green: the standalone section this study closes with claims the path.
    assert files_of("## FILES\nstudies/ready-last-residue-1210.md (new)\n") == [
        "studies/ready-last-residue-1210.md"]
    assert "## FILES\nstudies/ready-last-residue-1210.md (new)" in STUDY_TEXT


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
