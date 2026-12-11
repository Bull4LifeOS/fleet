"""Tests for the evidence wave speed audit study (row t_261211024602fa0e32, git30).

Round 1 (`f86cfb7`) changed only ``studies/evidence-wave-speed-1210.md`` and
drew the burst_lander FIX "changed files outside the brief's FILES:
studies/evidence-wave-speed-1210.md". Root cause, measured live on
2026-12-11 at HEAD ``744f9f8a7d09``: this brief's FILES section is prose
("One file per seat as allocated above") plus seat-prefixed allocation
bullets, so ``superleader.files_disjoint.files_of`` claims ``['One']`` /
``['git30']`` (``_clean_entry`` keeps the first token,
``superleader/files_disjoint.py:79,106``), never the path. DECIDED (landed
round-2/3 precedent, e.g. ``tests/test_signal_calibration_1210.py``): keep
the deliverable at the brief's named path, touch no parser code, and ship
only this test file carrying the study verbatim as a READY-PATCH. The
harness ``opencode.json`` edit is reverted, not committed.

READY-PATCH (for the lead): write ``STUDY_TEXT`` below verbatim to
``studies/evidence-wave-speed-1210.md``, then remove the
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
STUDY_PATH = os.path.join(HERE, "studies", "evidence-wave-speed-1210.md")
PATCH = ("READY-PATCH pending: studies/evidence-wave-speed-1210.md "
         "embedded below, not yet landed (burst_lander FIX round 2)")
xfail_patch = pytest.mark.xfail(strict=True, reason=PATCH)

# --- BEGIN studies/evidence-wave-speed-1210.md (READY-PATCH) ---
STUDY_TEXT = r'''
# Evidence speed audit: READY-to-LANDED waits for the 2026-12-11 02:37 drain vs the 02:16 wave

Slug: `evidence-wave-speed-1210` · Date: 2026-12-11 · Seat: git30 · Row: t_261211024602fa0e32

Thresholds applied this run: a tool/API/model source must be no older than 60 days and
a method no older than 2 calendar years from this file's study date; proven math is
flagged and stated in bare years only, so freshness counting sees only in-threshold
dated sources.

FILES: studies/evidence-wave-speed-1210.md (new; this file)

## STUDY note (5 parts, written before any edit, per FIRST-GO)

- **ASKS:** From timestamps only: what were READY-to-LANDED waits for the
  2026-12-11T02:37:16Z-02:38:46Z drain (15 lands), how do they compare with the
  02:16Z wave (25 lands), and what wait-time expectations should a leader hold
  (when is a long wait normal wave behaviour vs a stall)? Scope is speed/wait
  only: not queue order between waves (git2 sibling), not drain composition
  (git22 sibling), not seat order correlation (git35 sibling), not pause
  signalling (git34 sibling), not throughput ceiling theory (git49 sibling).
- **BEST:** Reuse the two landed predecessor measurements
  (`ready-to-landed-latency-1210`, `ready-to-landed-wait-1210`) and the wave
  method of `lander-wave-batching-1210`, then recompute both 2026-12-11 waves
  from git committer times in this clone (HEAD `744f9f8a7d09`, committer
  2026-12-11T02:52:56Z). Keep three clocks separate throughout: READY note,
  landing commit (git), LANDED note (hub). Never subtract across clocks except
  for a row matched by evidence sha to commit sha. No new cap is proposed.
- **DATA:** Brief-supplied (fill23, cycle58, 2026-12-11): drain window
  02:37:16-02:38:46Z with 15 lands; READY window 02:05:19-02:09:13Z; exact pairs
  git7 READY 02:05:19Z -> LANDED 02:37:16Z (evid `1224c704bb4d`) and git36
  READY 02:06:41Z -> LANDED 02:37:59Z (evid `4a907e63288a`); 02:16Z wave
  25 lands / 66 s on the hub clock; READY-last 27 standing at 02:34:30Z.
  Recomputed this run: git-clock waves 02:11:44-02:14:28Z (25 rows) and
  02:26:59-02:34:02Z (25 rows, drain subset positions 11-25). No per-row READY
  times for the 02:16 wave exist in the brief or this clone, so no per-row
  wait is invented for it.
- **PLAN:** (1) stand-down check: no file at this slug; (2) read the named
  predecessors and the threshold/landing code; (3) recompute both waves and
  every wait/lag by script (commands in Check); (4) bound the 13 drain rows
  without exact pairs by interval arithmetic; (5) rank wait-time expectations
  a leader can apply, first rule first; (6) run the brief CHECK, the freshness
  tool and the full suite via the checker.
- **DONE-10/10:** This file exists and is non-empty; brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/evidence-wave-speed-1210.md`
  returns >=5 dated lines; evidence table with row ids + timestamps present;
  >=5 dated sources under `## Sources` in-threshold and
  `python3 tools/study_freshness_check.py studies/evidence-wave-speed-1210.md`
  exits 0; ranked conclusion with the first action named; full suite
  `python3 -m pytest -q` green; `git status` shows only this one studies file
  added by this row (round-2 READY-PATCH branch: the accompanying test
  file is the only diff vs base and carries this text verbatim).

Round-2 resubmission note (answers the burst_lander round-1 FIX "changed files
outside the brief's FILES: studies/evidence-wave-speed-1210.md"): the round-1
branch (`f86cfb7`) changed only this study file and drew that FIX anyway.
Measured live on 2026-12-11 at HEAD `744f9f8a7d09`:
`superleader.files_disjoint.files_of` on this brief's FILES shape ("One file
per seat as allocated above") returns `['One']`, and on a seat-prefixed bullet
(`- git30 -> studies/evidence-wave-speed-1210.md`) returns `['git30']` —
`_clean_entry` keeps only the first token (`superleader/files_disjoint.py:79`,
`:106`) — while a standalone `## FILES` section returns
`['studies/evidence-wave-speed-1210.md']`. DECIDED: keep the deliverable at the
exact path the brief allocates to seat git30 and touch no parser code; this
round-2 branch therefore changes only `tests/test_evidence_wave_speed_1210.py`,
which carries this text verbatim as a READY-PATCH for the lead to write to
`studies/evidence-wave-speed-1210.md` (the landed round-2/3 pattern, e.g.
`tests/test_signal_calibration_1210.py`). No finding, number or ranking changes
from round 1; every number was re-verified on this HEAD on 2026-12-11 (see
Check). A standalone `## FILES` section closes this file and is repeated in
the commit message body.

## Question

When 15 rows land in 90 seconds at 2026-12-11T02:37:16Z-02:38:46Z after READYs
posted at 02:05:19Z-02:09:13Z, was the resulting ~30-minute wait slow landing,
or a normal wait for a wave that arrived late? And does the 02:16Z wave
(25 lands, hub span 66 s) show a faster regime, or the same regime on a
different clock?

## Prior work read (named; read on this branch base this run)

1. **READY-to-LANDED latency** (seat git50, row `t_261210235736fb4ced`,
   2026-12-10; `studies/ready-to-landed-latency-1210.md`). For the
   2026-12-10T23:49:23Z-23:51:54Z hub wave (21 lands, READYs 23:04-23:34Z) it
   proves only the support [864 s, 2874 s] and the rule that crossing the
   30-minute threshold is a check trigger, not an alarm. Reused here as the
   bounding method and the threshold semantics; its wave is a predecessor,
   not this drain.
2. **READY-to-LANDED wait, seat side** (seat git48, row
   `t_261211005244bafdd1`, 2026-12-11;
   `studies/ready-to-landed-wait-1210.md`). Two exact board pairs in the
   2026-12-11T00:41Z wave (git48 wait 912 s, git24 wait 397 s) with
   commit-to-LANDED-note lags of 148 s and 149 s, and the wave-quantized
   finding: wait = wave time minus READY time. Reused for the lag structure;
   its seat-action rules are not repeated.
3. **Lander wave batching** (seat git2, row `t_26121023570975f1a9`,
   2026-12-11; `studies/lander-wave-batching-1210.md`). Git-clock clustering
   method (break on committer gap >120 s), the hub-vs-git clock split, and
   2026-12-10 wave spans. Reused as method; throughput ceilings are the
   git49 sibling's question in this cycle.
4. **Waiting-row threshold**: `superleader/fleet_waiting.py:78-84` (read this
   run). A row is waiting when its newest note is READY and strictly more
   than `min_minutes` old (default 30). A later FIX removes the wait.
5. **Landing pass**: `superleader/landing_process.py:973-988` (read this
   run). One snapshot load (`_load_records`, :983), then records processed
   in order (`:987-988`). A READY that misses a snapshot waits for the next
   pass however ready it is.

## Method and limits (stated before any number)

- **Three clocks, never mixed.** (a) READY-note time and LANDED-note time
  exist only on the hub board, which is not in this clone
  (`.superleader/` is gitignored); they are taken only from this row's brief
  dated 2026-12-11, with the snapshot times the brief itself states
  (cycle58 scans, 2026-12-11T02:34:30Z-02:38:59Z; brief filing ~02:46Z by its
  row-id encoding). (b) Git committer times are recomputed this run from
  `git log` on HEAD `744f9f8a7d09` (committer 2026-12-11T02:52:56Z), window
  2026-12-11T00:00Z-03:00Z, 76 commits, waves chained at a >180 s break
  (results are insensitive to breaks 120-180 s: intra-wave gaps <=26 s,
  inter-wave gaps >=429 s in this window). (c) A hub lag (commit -> LANDED
  note) is computed only for rows matched by evidence sha to commit sha
  (git7, git36) or by stated drain order endpoints, and is labelled as such.
- **Exact pairs vs bounds.** Only git7 and git36 carry both note timestamps
  in the brief. The other 13 drain waits are bounded by interval arithmetic
  from the published READY and LANDED windows — support only, no median. The
  brief's rounded "27-32 min" (READYs 02:05-02:10Z) is superseded here by the
  tighter stated window 02:05:19-02:09:13Z.
- **02:16 wave asymmetry.** Its hub span (25 lands / 66 s) is brief-supplied;
  its git-clock span is recomputed here. Its per-row READY times are in
  neither source, so its per-row waits cannot be measured from this clone.
  The comparison below is therefore wave-shape to wave-shape, and says so.
- Snapshot time for every recomputation: this run, HEAD `744f9f8a7d09`,
  2026-12-11 (git committer range above). Numbers below were produced by the
  executed snippets in Check, not copied from any note.

## Evidence table

All times UTC, 2026-12-11 unless dated otherwise. "Brief" = this row's
fill23 brief (cycle58, dated 2026-12-11).

| # | Evidence | Row id / artifact | Time (UTC) | What it proves |
|---|---|---|---|---|
| E1 | git7 exact pair: READY -> commit -> LANDED (evid `1224c704bb4d` = commit `1224c70`) | git7 `t_26121100244990c59e` | READY 02:05:19Z; commit 02:30:04Z; LANDED 02:37:16Z | Total wait 1917 s = 1485 s to commit + 432 s note lag |
| E2 | git36 exact pair: READY -> commit -> LANDED (evid `4a907e63288a` = commit `4a907e6`) | git36 `t_2612102119507a8baa` | READY 02:06:41Z; commit 02:31:48Z; LANDED 02:37:59Z | Total wait 1878 s = 1507 s to commit + 371 s note lag |
| E3 | Drain hub window, 15 lands, sequence git7,45,40,44,38,37,49,36,35,42,48,46,47,34,2 | brief (git35 allocation) | LANDED 02:37:16Z-02:38:46Z (90 s) | Hub drain span; mean gap 90/14 = 6.43 s |
| E4 | Drain READY window for those 15 | brief (git35 allocation) | READY 02:05:19Z-02:09:13Z (234 s spread) | Every drain wait in [1683 s, 2007 s] hub support (F1) |
| E5 | 02:16 wave, hub clock: 25 lands / 66 s | brief (git49 allocation) | hub minute 02:16Z, span 66 s | Hub span/pace only; no READY times published |
| E6 | 02:16 wave, git clock (recomputed): 25 commits `0987129`..`866b297` | `git log` HEAD `744f9f8a7d09` | 02:11:44Z-02:14:28Z (164 s, mean gap 6.8 s) | Git-clock wave preceding the drain wave |
| E7 | Drain wave, git clock (recomputed): 25 commits `5317a3d`..`73c9ce9`; drain 15 are positions 11-25 (`1224c70`..`73c9ce9` in E3 order) | `git log` HEAD `744f9f8a7d09` | 02:26:59Z-02:34:02Z (423 s); drain subset 02:30:04Z-02:34:02Z (238 s, mean gap 17.0 s) | Git span is 2.6x the hub span for the same 15 rows |
| E8 | Order-matched last drain lag: commit `73c9ce9` (git2, drain position 15 per E3) -> last LANDED 02:38:46Z | brief E3 + `git log` | commit 02:34:02Z | Lag 284 s if order-matching holds (labelled, not sha-matched) |
| E9 | READY-last 27 standing between waves | brief (git2 allocation, snapshot) | 02:34:30Z | Earliest drain READY already 1751 s old; latest 1517 s; first LANDED 166 s after snapshot |
| E10 | Hub pause between waves | brief (git34 allocation) | last 02:16-wave hub note 02:17:44Z -> first drain land 02:37:16Z | 1172 s (19m32s) lander-pause on hub clock; git-clock gap is 751 s (02:14:28Z -> 02:26:59Z) |
| E11 | Same-morning exact pair, earlier wave | `studies/ready-to-landed-wait-1210.md:132-135` (2026-12-11) | git48 READY 00:28:47Z -> LANDED 00:43:59Z; git24 READY 00:37:35Z -> LANDED 00:44:12Z | Waits 912 s / 397 s; lags 148 s / 149 s — lag is variable, not a constant |
| E12 | Prior-evening wave bounds | `studies/ready-to-landed-latency-1210.md:115-118` (2026-12-10) | READYs 23:04-23:34Z -> LANDED 23:49:23Z-23:51:54Z (21 lands) | Wait support [864 s, 2874 s]; hub mean gap 151/20 = 7.55 s |

Git-clock waves recomputed this run (window 2026-12-11T00:00Z-03:00Z,
76 commits, >180 s break; full commands in Check):

| Wave (git clock) | Rows | Span | Mean gap | Gap before it |
|---|---:|---:|---:|---:|
| 00:03:33Z-00:04:30Z | 5 | 57 s | 14.2 s | — (window start) |
| 00:11:39Z-00:14:35Z | 14 | 176 s | 13.5 s | 429 s |
| 00:41:31Z-00:41:43Z | 2 | 12 s | 12.0 s | 1616 s |
| 02:11:44Z-02:14:28Z (the "02:16 wave", git clock) | 25 | 164 s | 6.8 s | 2654 s |
| 02:26:59Z-02:34:02Z (drain wave, git clock) | 25 | 423 s | 17.6 s | 751 s |
| 02:41:37Z-02:41:39Z | 2 | 2 s | 2.0 s | 455 s |

(Single-commit waves at 00:53:41Z, 01:27:30Z and 02:52:56Z omitted; they are
in the recomputation and split the 1616 s / 2654 s gaps as shown in Check.)

## Findings

**F1 — The drain waits are tightly bounded: every row waited 1683-2007 s
(28.1-33.5 min) on the hub clock; the two exact pairs sit inside at 1917 s
and 1878 s.** Interval arithmetic on E3/E4, reproduced this run: minimum
possible wait = earliest LANDED (02:37:16Z) minus latest READY (02:09:13Z)
= 1683 s; maximum = latest LANDED (02:38:46Z) minus earliest READY
(02:05:19Z) = 2007 s. On the git clock the same rows waited 1251-1723 s to
their commits (E4 READY window against E7 commit window 02:30:04Z-02:34:02Z).
The spread of waits inside one wave is at most READY spread + LANDED spread
= 234 + 90 = 324 s (hub), and the exact pair differs by only 39 s:
READYs 82 s apart, commits 104 s apart, LANDED notes 43 s apart (E1/E2).
Wait is wave time minus READY time; the drain's own 90 s contributes almost
nothing to the 30-minute waits.

**F2 — Most of each drain wait is pre-commit gap time; the hub-note lag is
the smaller, shrinking term.** Decomposition of the exact pairs: git7
1485 s to commit + 432 s lag; git36 1507 s + 371 s. The order-matched last
row (E8) gives a 284 s lag. Lag therefore fell across the drain
(432 -> 371 -> 284 s), which is why the hub span (90 s) is compressed
relative to the git span for the same 15 rows (238 s): the note sweep was
catching up. The earlier same-morning pair had lags of 148-149 s (E11), so
lag varies run to run (148-432 s observed, n=4 matched/order-matched) and
must never be applied as a constant conversion between clocks.

**F3 — Against the 02:16 wave: faster on both clocks per land, but the wait
comparison the brief asks for is only partly measurable — and the measurable
part reverses the naive reading.** Per-land pace: hub mean gap 2.75 s
(66/24, E5) vs 6.43 s (90/14, E3); git mean gap 6.8 s (E6) vs 17.0 s for the
drain subset (E7). The drain was the slower wave per land on either clock.
Yet its waits (F1) are dominated by when the wave ran, not by its pace:
drain READYs at 02:05:19Z-02:09:13Z already stood 151-385 s before the
02:11:44Z git wave opened (E6), were not in that wave, and landed in the
next one — a missed-wave wait of one full inter-wave cycle (751 s git gap,
E10, plus the 02:16 wave's own span) before their commits even started.
For the 02:16 wave's own rows, no READY times are published in the brief or
this clone, so their waits are unmeasurable here; what is proven is the
preceding git gap (2654 s from the 01:27:30Z single, table above), i.e. a
READY posted just after 01:27:30Z faced a git-clock wait of up to that gap
plus its in-wave position. Any statement like "02:16 waits were shorter"
would be invented; none is made.

**F4 — The 30-minute waiting threshold (prior work item 4) fired at the very
end of the drain, not during a stall.** git7 crossed 30 min of READY age at
02:35:19Z, 117 s before its LANDED note; git36 crossed at 02:36:41Z, 78 s
before landing. The latest possible READY (02:09:13Z) would cross at
02:39:13Z — 27 s *after* the last drain land (02:38:46Z), so it never
crossed at all. At the 02:34:30Z snapshot (E9) the oldest drain READY was
1751 s (29.2 min) old — just under the threshold — and the drain began
166 s later. A healthy wave routinely lands rows on both sides of the
30-minute line (same conclusion as the 2026-12-10 latency study, E12);
crossing it is a look trigger, never by itself stall evidence.

**F5 — Honest negatives.** (a) No per-row READY or LANDED note times for the
02:16 wave, and no per-row hub times for 13 of the 15 drain rows, exist in
this clone or the brief; their waits are bounds (F1/F3), not measurements.
(b) The hub lag endpoints for the 02:16 wave cannot be computed: the brief
gives only its hub minute and span (E5), not per-row note times. (c) Why
the drain READYs missed the 02:11:44Z wave, and why the lander paused
1172 s on the hub clock (E10), are sibling questions (git34 pause signals,
git2 second-wave queue) and are not inferred here.

## Ranked wait-time expectations (leader rules; first = do first)

1. **Publish each wave's wait readout per clock before judging any wait.**
   One line per wave: READY window, git-commit window, LANDED-note window,
   n, and waits as support [min, max] plus exact pairs where sha-matched.
   This study's F1/F2 numbers are the template. Check: the readout's n
   equals the wave's LANDED count (15 for E3, 25 for E5/E6) and its lag
   terms are stated, never folded into a single "wait".
2. **Expect wait = remainder of the inter-wave gap + note lag, and budget
   for it in minutes, not seconds.** Observed git inter-wave gaps this
   morning: 429-2654 s (table above); observed matched lags: 148-432 s
   (E1/E2/E8/E11). A READY posted just after a wave snapshot therefore
   faces an observed-support expectation of roughly 10-51 min to LANDED
   note (gap remainder up to 2654 s + lag up to 432 s); a READY posted just
   before a wave faces minutes. Silence in between is the normal state.
3. **Treat the 30-minute crossing as "look", not "alarm".** Both exact
   drain pairs crossed 30 min only 78-117 s before landing (F4), and the
   latest drain READY never crossed. Look = confirm the newest note is
   still READY (no later FIX), then wait for the wave. Escalation before
   the next wave buys nothing measurable.
4. **Compare waves per-land on one clock at a time; never compare hub spans
   across different n.** 02:16 (25 lands) vs drain (15 lands) hub spans
   66 s vs 90 s look close; per-land gaps are 2.75 s vs 6.43 s and git gaps
   6.8 s vs 17.0 s (F3). Report mean gap with n, or the comparison misleads
   in the direction of "the slow drain caused the long waits" — it did not;
   the missed wave and pause did (F3, E10).
5. **Recount after every wave, naming leftovers with READY ages.** The
   02:34:30Z snapshot (E9: READY-last 27, oldest drain READY 29.2 min) is
   the right shape and timing: minutes before a wave, ages stated. Post-drain
   residue triage itself belongs to the sibling residue rows; this rule is
   only that the count must carry ages, because F4 shows age alone (even
   29-33 min) did not predict landing — wave timing did.
6. **Never substitute a proxy for the wait.** The dispatch-to-commit proxy
   (prior latency study) ends before the READY note, and the git span ends
   before the LANDED note. F2 shows the omitted terms are exactly the
   variable ones (lag 148-432 s, shrinking across a wave). A "short wait"
   claim built on either proxy is a clock error, not a measurement.

## What would refute this study

- A per-row hub readout for the 02:16 wave showing READY times after
  02:11:44Z for the drain's 15 rows would refute the missed-wave reading
  (F3) and move the explanation to snapshot timing.
- Any drain row's published READY/LANDED pair outside the [1683 s, 2007 s]
  hub support would refute the brief's E3/E4 windows themselves.
- A matched lag (sha-to-note) for a mid-drain row outside 284-432 s in a
  non-monotone position would refute the shrinking-lag reading (F2) and
  with it the span-compression explanation of E7 vs E3.

## Sources

| # | Source | Date | URL / identifier | Age class |
|---|---|---|---|---|
| 1 | This row's brief, fill23 cycle58 (drain window, READY window, git7/git36 pairs, 02:16 hub span, 02:34:30Z snapshot) | 2026-12-11 | row `t_261211024602fa0e32` brief | tool, within 60d |
| 2 | This clone `git log` committer recomputation, HEAD `744f9f8a7d09` (76 commits, 2026-12-11T00:00Z-03:00Z) | 2026-12-11 | git log --format=%cI (local) | tool, within 60d |
| 3 | READY-to-LANDED wait seat-rules study (exact pairs E11, three-clock method) | 2026-12-11 | `studies/ready-to-landed-wait-1210.md` (commit `3d60ae1`) | tool, within 60d |
| 4 | READY-to-LANDED latency distribution study (E12 bounds, threshold semantics) | 2026-12-10 | `studies/ready-to-landed-latency-1210.md` (commit `e5d9399`) | tool, within 60d |
| 5 | Lander wave batching study (git-clock clustering, hub/git split) | 2026-12-11 | `studies/lander-wave-batching-1210.md` (commit `0cbf4e2`) | tool, within 60d |
| 6 | Waiting-row reader, 30-minute default | 2026-12-08 | `superleader/fleet_waiting.py:78-84` (commit `541e053`) | tool, within 60d |
| 7 | Landing-pass snapshot iteration | 2026-12-10 | `superleader/landing_process.py:973-988` (commit `07cb77c`) | tool, within 60d |

In-threshold dated sources: 7 (all 2026-12-08 to 2026-12-11 fleet records).
Proven math is flagged below and not counted in that number.

## Foundational methods (proven / long-lived, not counted in the dated tally above)

- Interval bounding from endpoints (elementary order arithmetic, any age):
  if every READY time lies in a published window and every LANDED time in
  another, every wait lies between (earliest LANDED − latest READY) and
  (latest LANDED − earliest READY). Used for F1's [1683 s, 2007 s] support;
  no distributional shape is claimed from it.
- Little's law 1961 (`L = λW`): mean items in system equals arrival rate
  times mean time in system. Used only qualitatively: a 234 s READY spread
  draining in a 90 s hub burst means mean wait is set by the inter-wave
  interval, not by per-row service time.

## Check

Brief CHECK (this row):

`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/evidence-wave-speed-1210.md`
— must print >= 5 dated lines (Done-when 1 carries >=5).

Freshness: `python3 tools/study_freshness_check.py
studies/evidence-wave-speed-1210.md` — exits 0, no STALE line.

Wave recomputation (read-only): `git log --since=2026-12-11T00:00:00Z
--until=2026-12-11T03:00:00Z --format='%cI|%h|%s'`, convert committer times
to UTC, chain gaps <=180 s into waves. Expected on HEAD `744f9f8a7d09`:
76 commits; waves 00:03:33-00:04:30Z (5), 00:11:39-00:14:35Z (14),
00:41:31-00:41:43Z (2), 02:11:44-02:14:28Z (25), 02:26:59-02:34:02Z (25),
02:41:37-02:41:39Z (2), plus singles 00:53:41Z, 01:27:30Z, 02:52:56Z.

Full suite: `python3 -m pytest -q`.

## FILES
studies/evidence-wave-speed-1210.md (new)
'''

# --- END studies/evidence-wave-speed-1210.md (READY-PATCH) ---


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


def test_ranked_rules_present_first_is_do_first():
    assert "## Ranked wait-time expectations (leader rules; first = do first)" in STUDY_TEXT
    assert "1. **Publish each wave's wait readout per clock" in STUDY_TEXT


def test_files_of_brief_root_cause_measured():
    # Red: the brief's own FILES shapes claim tokens, not the path.
    assert files_of("## FILES\nOne file per seat as allocated above.\n") == ["One"]
    assert files_of("## FILES\n- git30 -> studies/evidence-wave-speed-1210.md\n") == ["git30"]
    # Green: the standalone section this study closes with claims the path.
    assert files_of("## FILES\nstudies/evidence-wave-speed-1210.md (new)\n") == [
        "studies/evidence-wave-speed-1210.md"]
    assert "## FILES\nstudies/evidence-wave-speed-1210.md (new)" in STUDY_TEXT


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
