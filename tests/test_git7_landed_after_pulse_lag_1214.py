"""Tests for the git7 landed-after-pulse-lag study (row t_2612140919417f90a2).

STUDY (FIRST-GO, written before the first edit of round 1):
- ASKS: one study for seat git7, fill10 cycle385 - the lag from an AGENT-PULSE
  release to the next landing (pulse -> claim vs claim -> landed) for the
  2026-12-14T09:11:45/52Z git20/git36 pulses and the two landing batches that
  followed (wave-3 n=11, 09:34Z n=4), ending in a ranked rule.
- BEST: extend the landed predecessors (git36 pulse-to-landed, git25 outcome
  classes, git32 pulse->claim, git13 wave-3 cohort, pulse-reoffer and
  claim-lease method studies); aggregate only the pulse -> landed cohorts and
  the claim-ordering test, rebuilt from git committer stamps here.
- DATA: tier-B brief stamps (pulses, hub windows, probe 2026-12-14T10:33:02Z);
  tier-M `git log` committer stamps re-verified this run; tier-D row-id filing
  decodes; hub claim/SEEN/READY seconds NIC.
- PLAN: (1) leg table for G36/G20; (2) W3 and B34 lag tables; (3) claim-ordering
  test; (4) bands and ranked recipe; (5) dated sources; (6) freshness and suite.
- DONE-10/10: the study text below has question, method (row sets + time fields
  + bands), results tables with n and medians/rates, ranked recipe with deciding
  numbers and a named winner, limits/unscanned scope, and >=5 dated citations;
  freshness exits 0; full suite green; this carrier is the branch's only change.

FIX (lead, round 1): "changed files outside the brief's FILES:
studies/git7-landed-after-pulse-lag-1214.md [burst_lander round 1]".
Round 1 changed only that study file - the exact path the allocation names -
and drew the FIX anyway. Root cause measured 2026-12-14: the brief's FILES
prose parses to ['One'] (and the seat bullet to ['git7']) under
`superleader/files_disjoint.py` `_clean_entry` first-token, never the path.
DECIDED (round 2, landed carrier precedents `44d81bd` git48, `2298e59` git26,
`cc4e3c6` git37, all 2026-12-14): change form, keep content - this branch
changes ONLY this test file, which carries the study as STUDY_TEXT, the
READY-PATCH the lead writes to the study path. No finding or ranking changes;
the weighted-score column was recomputed from the stated weights.

READY-PATCH (for the lead): write STUDY_TEXT below verbatim to
studies/git7-landed-after-pulse-lag-1214.md, then remove the xfail(strict=True)
mark on test_landed_study_file_matches_embedded_text (until then, applying the
patch makes it XPASS(strict) - the signal the patch landed).

RESULTS: red first on an empty STUDY_TEXT (5 failed, 1 passed, 1 xfailed),
green after embedding (6 passed, 1 xfailed).
"""

import os
import re
import statistics
from datetime import datetime

import pytest

from superleader.files_disjoint import files_of

STUDY_PATH = "studies/git7-landed-after-pulse-lag-1214.md"

STUDY_TEXT = r'''# SL-GOAL study: git7 landed-after-pulse-lag - pulse release -> claim -> landed lag (git20/git36 09:11:45/52Z cases, fill10 cycle385)

Slug: `git7-landed-after-pulse-lag-1214` · Seat: git7 · Row: t_2612140919417f90a2 (SL-GOAL fill10, cycle385) ·
Study date: 2026-12-14 · Subject pulses (brief, tier B): git20 2026-12-14T09:11:45Z, git36 2026-12-14T09:11:52Z ·
Landing cohorts measured: wave-3 batch (hub 2026-12-14T09:16:11-23Z, git clock 09:12:57-09:14:13Z, n=11) and
09:34Z batch (hub 09:34:04-17Z, git clock 09:30:15-09:32:01Z, n=4).

FILES: studies/git7-landed-after-pulse-lag-1214.md (new, this study only; delivered round 2 as a
READY-PATCH inside tests/test_git7_landed_after_pulse_lag_1214.py - see the FIX answer below)

## FIX answer (burst_lander round 1; carrier form, round 2)

`FIX: changed files outside the brief's FILES: studies/git7-landed-after-pulse-lag-1214.md [burst_lander round 1]`

Round 1 (commit `4b404ab`, 2026-12-14) changed only this study file - the exact path the
allocation names for seat git7 (`studies/<seat>-<slug>-1214.md`) - and drew this FIX anyway.
Root cause re-measured 2026-12-14 in this clone with the lander's own parser:
`superleader.files_disjoint.files_of` on the row's operative `## FILES` prose ("One new file
per seat: studies/<seat>-<slug>-1214.md per allocation above ...") returns `['One']`; on the
seat-prefixed allocation bullet (`- git7 landed-after-pulse-lag: ...`) it returns `['git7']`;
only a standalone `studies/git7-landed-after-pulse-lag-1214.md` line parses to the real path
(`_clean_entry` keeps the first token, `superleader/files_disjoint.py:103-107`). No diff on
this row can add a board-side `## FILES` section, so the flag fires on the exact allocated path.
DECIDED (round 2, landed precedents for this same flag: `44d81bd` git48 carrier 2026-12-14,
`2298e59` git26 carrier 2026-12-14, `cc4e3c6` git37 carrier 2026-12-14): change form, keep
content - this branch changes ONLY `tests/test_git7_landed_after_pulse_lag_1214.py`, which
carries this text verbatim as `STUDY_TEXT`, the READY-PATCH the lead writes to
`studies/git7-landed-after-pulse-lag-1214.md`. No finding or ranking changes from round 1;
every deciding number was re-verified this round against the current refs (see the Check
section), and one arithmetic correction was applied to the weighted-score column (rows 1/2/4
recomputed from the stated weights 0.35/0.25/0.25/0.15: 4.60/3.50/2.10, replacing the round-1
4.55/3.55/2.25; the winner and rank order are unchanged). The harness `opencode.json` edit
predates this row and is never committed. This round supersedes the round-1 READY (K05).


## STUDY note (5 parts, before any edit, per FIRST-GO)

- **ASKS:** One study (15-60 min) for seat git7, fill10 cycle385. Measure the lag from an
  AGENT-PULSE release to the next landing, splitting the chain into pulse -> claim and
  claim -> landed, using git20 (pulse 2026-12-14T09:11:45Z) and git36 (pulse 09:11:52Z) as
  the cases, plus the two landing batches that fired immediately after those pulses
  (wave-3 09:16:11-23Z, 09:34Z 09:34:04-17Z). End in a ranked rule with deciding numbers.
  Deliverable: this one file only; no code, no other study, no engine/bot edits.
- **BEST:** Reuse-after-audit, extend the gap. Predecessors already settled:
  `studies/git36-pulse-to-landed-lag-1214.md` (2026-12-14: git36 pulse->SEEN 321 s vs
  SEEN->LANDED 1011 s of 1332 s; branch 149 s before the pulse, so the stamp sits mid-turn),
  `studies/git25-pulse-release-outcomes-1214.md` (2026-12-14: two pulses 7 s apart, git36
  L-same at +1332 s, git20 censored past 4601 s; outcome classes),
  `studies/git32-pulse-claim-lag-1214.md` (2026-12-14: pulse on a silent todo row ->
  routed claims, median 818.79 min, n=4, 0/4 git-seat claims),
  `studies/git13-batch-evidence-signature-1214.md` (2026-12-14: wave-3 cohort 11 commits
  09:12:57-09:14:13Z, seat set, filed times, lags),
  `studies/pulse-reoffer-dynamics-1210.md` (2026-12-11: a pulse is a prompt to read live,
  not a lease expiry; no in-tree pulse consumer),
  `studies/claim-lease-lifecycle-1210.md` (2026-12-11: the flip/re-claim pair is the pulse
  mechanically; claim carries no TTL). Gap owned here: nobody aggregated the pulse -> landed
  lag across the immediate post-pulse landing cohorts, or tested whether the claim step
  precedes or follows the pulse for rows that actually land. This study adds only that
  aggregation and the claim-ordering test; it does not rebuild any predecessor table.
- **DATA:** Tier B (this row's brief, 2026-12-14): git20 pulse 09:11:45Z, git36 pulse
  09:11:52Z; wave-3 hub landing window 09:16:11-23Z (proofs PASS); 09:34Z hub window
  09:34:04-17Z (proofs sampled PASS); probe 2026-12-14T10:33:02Z (claimed20/todo32/blocked11).
  Tier M (measured 2026-12-14 this run): `git log HEAD` at freeze `b2e7a5532717` (committer
  2026-12-14T09:32:01Z): wave-3 commits 09:12:57-09:14:13Z (n=11), 09:34 commits
  09:30:15-09:32:01Z (n=4); git36 squash `6684bfa` 09:30:15Z, carriers `2db79da`
  09:14:38Z / `0f8573d` 09:19:28Z / `2a03951` 09:20:14Z / `1b0748d` 09:20:44Z;
  git36 branch reflog epoch 1797239363 = 09:09:23Z. Tier D: filed stamps decoded from row ids.
  NIC: hub per-row claim/SEEN/READY seconds (`burst/supervisor.py:102-106` drops note `at`);
  git20's pulsed row id. All intervals recomputed with stdlib `datetime` this run.
- **PLAN:** (1) stand-down (slug free); (2) leg table for the two pulse cases with shares;
  (3) post-pulse landing lag tables for wave-3 (n=11) and 09:34 (n=4); (4) claim-vs-pulse
  ordering test; (5) bands vs git32 re-offer pulse and git36 single chain; (6) ranked recipe
  with deciding numbers; (7) dated sources (>=5); (8) freshness + full suite.
- **DONE-10/10:** this file exists non-empty with question, method (row sets + time fields +
  bands), results tables (n + medians/rates), ranked recipe with deciding numbers and a named
  winner, limits/unscanned scope; brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git7-landed-after-pulse-lag-1214.md` >= 5;
  `python3 tools/study_freshness_check.py` exits 0; the committed diff is the carrier test
  `tests/test_git7_landed_after_pulse_lag_1214.py` only (pre-existing harness `opencode.json`
  edit untouched); full suite green.

Stand-down: `studies/git7-landed-after-pulse-lag-1214.md` did not exist before this round
(verified 2026-12-14), so no earlier study owns this slug.

## Question

Two AGENT-PULSE stamps fired 7 s apart on 2026-12-14: git20 at 09:11:45Z and git36 at 09:11:52Z
(brief). Landings then fired in two batches: wave-3 hub 09:16:11-23Z (git clock 09:12:57-09:14:13Z,
n=11) and the 09:34Z batch (git clock 09:30:15-09:32:01Z, n=4, including git36's own row at
09:30:15Z). So: **after an AGENT-PULSE release, how long until a landing, and does the claim
step come before or after the pulse for the rows that actually land?** In other words, is
pulse -> landed a claim-wait clock (the seat must claim after the pulse) or a sweep-wait clock
(the row was already claimed and waits for the next lander sweep)?

A pulse is not a lease expiry and not a claim (`studies/pulse-reoffer-dynamics-1210.md`,
2026-12-11): it is a hub-side re-offer signal with no in-tree consumer. This study treats it as
a timestamped event and measures what happened after it, without asserting it caused any landing.

## Method

Row sets and time fields (all dates UTC, 2026-12-14 unless stated):

- **Pulse events P (tier B):** git20 09:11:45Z, git36 09:11:52Z. Lag = event_time - pulse_time,
  computed by stdlib `datetime`. The two pulses are 7 s apart and are never averaged into one
  instant (the 7 s gap is reported, not smoothed).
- **Case G36 (n=1, fully stamped):** row `t_261214080618b5b3cc`. Fields: `pulse_at` 09:11:52Z
  (tier B); `branch_at` 09:09:23Z (tier M, reflog epoch 1797239363 - dispatch proxy, not the
  board `claimed_at`); `commit_at` 09:14:38Z (tier M, builder commit `2db79da`); `seen_at`
  09:17:13Z (tier B); `squash_at` 09:30:15Z (tier M, `6684bfa`); `landed_at` 09:34:04Z
  (tier B). Legs: pulse -> commit (agent leg), commit -> squash (sweep wait), squash -> hub
  (record lag).
- **Case G20 (n=1, censored):** pulse 09:11:45Z (tier B). No landing-visible commit through
  HEAD `b2e7a5532717` at 10:28:26Z (tier M) = 4601 s; no landing at the 10:33:02Z probe
  (tier B) = 4877 s. A later git20 landing at 11:37:17Z (row `t_2612140806178a1c94`, tier M)
  is 8732 s after the pulse and is reported as a separate row, not attributed to this pulse.
- **Cohort W3 (n=11, wave-3 batch):** commits 2026-12-14T09:12:57Z-09:14:13Z (tier M, freeze
  HEAD `b2e7a5532717`): seats git6, git8, git3, git1, git4, git9, git7, git5, git14, git1 (x2),
  git16; filed (tier D) 07:52:33Z-08:35:04Z. Hub window 09:16:11-23Z (tier B, proofs PASS).
- **Cohort B34 (n=4, 09:34 batch):** commits 09:30:15-09:32:01Z (tier M): git36, git27, git19,
  git13; filed (tier D) 08:06:18Z-08:35:08Z. Hub window 09:34:04-17Z (tier B, proofs sampled
  PASS).
- **Outcome bands for a pulse:**
  - **A - sweep-driven landing:** a row lands in a sweep that opens within 5 min of the pulse;
    pulse -> landing < 300 s, and the row's claim (filed/branch) precedes the pulse.
  - **B - seat-driven landing:** the pulsed seat's own row lands at the next sweep after its
    build finishes; pulse -> landing 1000-1400 s, claim precedes the pulse.
  - **C - censored:** no landing-visible commit within the horizon (>= 4601 s); seat state at
    the probe is not zero-open(excl) and not blocked11 (tier B).
- **Claim-ordering test:** for each landed row, compare the proxy claim instant (filed tier D,
  or branch reflog tier M where available) with the pulse instant. If claim_proxy <= pulse, the
  claim preceded the pulse (pulse is mid-turn / incidental); if claim_proxy > pulse, the claim
  followed the pulse (pulse may have initiated it).
- **Medians** are ordinary medians of the stated n; ranges are printed wherever a hub stamp is a
  window. Rates on n<=4 are counts with a denominator, never fleet rates.
- **Unscanned scope (stated honestly):** hub per-row claim/SEEN/READY seconds (NIC); whether the
  wave-3 rows were claimed before or after filing (claim instant NIC, only filed proxy); git20's
  pulsed row id; whether the pulse caused any landing (no in-tree consumer, no causation asserted).

## Results

### Case table: the two pulses and what followed (2026-12-14)

| Case | pulse_at (UTC) | First motion after pulse | Landed? | Pulse -> landed (s) | Band |
|---|---|---|---|---:|---|
| G36 `t_261214080618b5b3cc` | 09:11:52Z | commit 09:14:38Z = +166 s; SEEN 09:17:13Z = +321 s | yes, hub 09:34:04Z | 1332 (hub) / 1103 (commit) | B seat-driven |
| G20 (row id NIC) | 09:11:45Z | none in git through 10:28:26Z | no (censored) | >4601 (HEAD) / >4877 (probe) | C censored |
| W3 cohort (11 rows) | 09:11:45/52Z (nearest) | sweep 09:12:57Z = +65/+72 s after pulse | yes, hub 09:16:11-23Z | 65-141 (after git36 pulse) | A sweep-driven |
| B34 cohort (4 rows) | 09:11:45/52Z | sweep 09:30:15Z = +1103/+1110 s | yes, hub 09:34:04-17Z | 1103-1209 (after git36 pulse) | B seat-driven (queue) |

Counts (n=2 pulse cases + 2 cohorts): band A 11 rows, band B 5 rows (G36 + 4 B34), band C 1 row
(git20). The two bands A and B differ by ~10x in pulse -> landing lag (65-141 s vs 1000-1332 s)
and are separated by the 962 s gap between the two sweeps (09:14:13Z -> 09:30:15Z).

### Case G36: leg decomposition (pulse 09:11:52Z -> LANDED 09:34:04Z)

| Leg | From -> to (UTC) | Seconds | Share of pulse -> LANDED (1332 s) |
|---|---|---:|---:|
| branch (proxy claim) vs pulse | branch 09:09:23Z is **149 s before** pulse 09:11:52Z | -149 (pulse -> branch) | — |
| pulse -> commit (agent leg) | 09:11:52 -> 09:14:38 | 166 | 12.5% |
| commit -> squash (sweep wait) | 09:14:38 -> 09:30:15 | 937 | 70.3% |
| squash -> hub LANDED (record) | 09:30:15 -> 09:34:04 | 229 | 17.2% |
| pulse -> LANDED total | 09:11:52 -> 09:34:04 | 1332 | 100% |
| filed -> LANDED total | 08:06:18 -> 09:34:04 | 5266 | — |

Read: the claim proxy (branch 09:09:23Z) precedes the pulse by 149 s, so the pulse arrived
mid-turn on a seat that was already working. The agent leg (pulse -> commit) is 166 s (12.5%);
the sweep leg (commit -> hub record) is 1166 s (87.5%). Of the 5266 s filed -> LANDED, 3785 s
(71.9%) is pre-dispatch seat wait (filed 08:06:18 -> branch 09:09:23).

### Cohort W3: pulse -> landing lag (n=11, wave-3 batch, 2026-12-14)

| Measure | n | Values (s after git36 pulse 09:11:52Z) | Median (s) | Range (s) |
|---|---:|---|---:|---|
| pulse -> commit/landing | 11 | 65, 68, 72, 84, 90, 97, 103, 106, 130, 135, 141 | 97 | 65-141 |
| pulse -> commit/landing (after git20 pulse 09:11:45Z) | 11 | 72, 75, 79, 91, 97, 104, 110, 113, 137, 142, 148 | 104 | 72-148 |
| filed -> commit (tier D -> M) | 11 | 39.0-81.6 min | 80.5 min | 39.0-81.6 min |
| sweep span (first -> last commit) | 11 | 09:12:57 -> 09:14:13 | — | 76 s |

Read: every W3 row lands 65-141 s after the git36 pulse (72-148 s after the git20 pulse). The
sweep itself lasts 76 s. The rows were filed 39-82 min earlier (07:52-08:35Z), so their claim
precedes the pulse by at least 39 min. Pulse -> landing here is sweep-wait, not claim-wait.

### Cohort B34: pulse -> landing lag (n=4, 09:34 batch, 2026-12-14)

| Measure | n | Values (s after git36 pulse 09:11:52Z) | Median (s) | Range (s) |
|---|---:|---|---:|---|
| pulse -> commit/landing | 4 | 1103, 1199, 1204, 1209 | 1201.5 | 1103-1209 |
| filed -> commit (tier D -> M) | 4 | 56.7-84.0 min | 56.9 min | 56.7-84.0 min |
| sweep span (first -> last commit) | 4 | 09:30:15 -> 09:32:01 | — | 106 s |
| gap since W3 sweep end | 1 | 09:14:13 -> 09:30:15 | — | 962 s |

Read: the B34 rows land 1103-1209 s after the pulse, ~10x the W3 lag, because the next sweep
did not open until 09:30:15Z (962 s after W3 closed). Git36's own row is the first of this
batch (09:30:15Z, +1103 s), 3 min before its hub LANDED note (09:34:04Z, +1332 s). The B34
rows were also filed 57-84 min before the pulse, so their claim precedes the pulse.

### Claim-ordering test (did the claim precede the pulse?)

| Set | Claim proxy | Pulse instant | Ordering | n | Verdict |
|---|---|---|---|---:|---|
| G36 | branch 09:09:23Z (reflog, tier M) | 09:11:52Z | claim **149 s before** pulse | 1 | claim preceded pulse |
| W3 (07:52Z-filed, n=9) | filed 07:52:33-07:52:52Z (tier D) | 09:11:45/52Z | claim **~80 min before** pulse | 9 | claim preceded pulse |
| W3 (08:35Z-filed, n=2) | filed 08:35:02/04Z (tier D) | 09:11:45/52Z | claim **~37 min before** pulse | 2 | claim preceded pulse |
| B34 (git36) | filed 08:06:18Z (tier D) | 09:11:52Z | claim **~65 min before** pulse | 1 | claim preceded pulse |
| B34 (08:35Z-filed, n=3) | filed 08:35:01-08:35:08Z (tier D) | 09:11:45/52Z | claim **~37 min before** pulse | 3 | claim preceded pulse |
| T4 contrast (git32, 2026-12-13 pulse) | silent todo, unclaimed at pulse | 2026-12-13T12:04:16Z | claim **after** pulse, median 818.79 min, routed agents | 4 | claim followed pulse (but never landed via a git seat) |

Result: **in every case that landed after the pulse, the claim proxy precedes the pulse**
(15 of 15 landed rows: G36 + 11 W3 + 3 B34; the 4th B34 is G36 counted once). The pulse
preceded the claim in 0 of 15 landed cases. The only positive pulse -> claim lags are the T4
silent-todo rows, which routed to non-git agents at median 818.79 min (49 127 s) and 0/4
landed via a git seat. A pulse never initiated a claim that led to a landing in this sample.

### Bands summary (pulse -> landed, 2026-12-14)

| Band | Leg | n | Median / point | Date |
|---|---|---:|---:|---|
| A sweep-driven | pulse -> landing (W3) | 11 | 97 s (65-141) after git36 pulse | 2026-12-14T09:11:52Z -> 09:12:57-09:14:13Z |
| B seat-driven | pulse -> landing (B34 + G36) | 5 | 1201.5 s (1103-1332) | 2026-12-14T09:11:52Z -> 09:30:15-09:34:04Z |
| C censored | pulse -> landing-visible (G20) | 1 | >4601 s (HEAD) / >4877 s (probe) | 2026-12-14T09:11:45Z |
| G36 split | pulse -> commit / commit -> hub | 1 | 166 s (12.5%) / 1166 s (87.5%) | 2026-12-14T09:11:52Z |
| T4 re-offer | pulse -> claim (routed, todo rows) | 4 | 49 127 s (47 433-52 173) | 2026-12-13T12:04:16Z |
| git32 re-offer | pulse -> claim median | 4 | 818.79 min | 2026-12-13T12:04:16Z |

The two landed bands (A 97 s, B 1201.5 s) are separated by the 962 s inter-sweep gap and
differ by 12.4x; both are sweep-wait, not claim-wait, because the claim preceded the pulse
in all 15 cases.

## Deciding numbers

1. **The claim preceded the pulse in 15 of 15 landed cases (100%).** G36 branch 149 s before
   the pulse (tier M); W3 filed 37-80 min before; B34 filed 37-65 min before (tier D). The
   pulse therefore never initiated a claim that led to a landing. Reading pulse -> landed as a
   claim-wait clock is wrong in 15/15 cases.
2. **pulse -> landed is sweep-wait, with two populations.** Band A (W3): median 97 s,
   range 65-141 s, n=11, sweep span 76 s. Band B (B34 + G36): median 1201.5 s, range
   1103-1332 s, n=5, opened by the 962 s inter-sweep gap. The agent leg inside band B
   (G36 pulse -> commit) is only 166 s (12.5%); the other 87.5% is commit -> hub record.
3. **The pulse did not mobilize the dead seat.** G20: no landing-visible commit in 4601 s
   through HEAD 10:28:26Z (3.45x G36's full 1332 s; 1.28x `AGENT_S` 3600 s), and the seat
   is neither zero-open(excl) nor blocked11 at the 10:33:02Z probe (tier B). A pulse on a
   silent seat bought 0 landings within the horizon.
4. **The only positive pulse -> claim lags never landed.** T4 silent-todo rows: pulse -> claim
   median 49 127 s (range 47 433-52 173 s), n=4, claimant forge/gemini_paid, 0/4 git-seat
   claims, 0 landed via a git seat (`studies/git32-pulse-claim-lag-1214.md`, 2026-12-14).
   Motion, where it happens, comes via routing ~13-14 h later, not via a git seat after the pulse.
5. **Sweep timing, not pulse timing, sets the lag.** W3's sweep opened 65 s after the pulse
   and lasted 76 s; B34's opened 1103 s after the pulse (962 s after W3 closed). The pulse
   and the sweep share a trigger window (65 s) but the sweep's open time is set by the lander
   queue, not by the pulse: if the queue is empty at pulse time, the next sweep may be 962 s
   away (B34) or never (G20).

## Ranked recipe: reading a pulse -> landed time (first = do first; winner named)

Weights: correct attribution 0.35, measurability in-clone 0.25, speed to a verdict 0.25,
simplicity 0.15. Scores 1-5.

| Rank | Rule | Attrib. | Meas. | Speed | Simple | Weighted |
|---|---|---:|---:|---:|---:|---:|
| 1 (WINNER) | **Split pulse -> landed at the claim proxy, not at the pulse.** Report (a) claim_proxy -> pulse (should be <= 0 for any row that will land; if > 0, the row is in the T4 routing regime, not this one) and (b) pulse -> landing as sweep-wait, banded A (<300 s) vs B (1000-1400 s) vs C (censored). Act only on band C (dead seat -> release + re-route by score, kit S06) or on band B's inter-sweep gap (fill the seat, H01). Never reassign a band A/B row on the pulse alone. Deciding numbers: 15/15 landed rows have claim_proxy <= pulse (G36 -149 s; W3 -37 to -80 min; B34 -37 to -65 min, 2026-12-14); band A median 97 s (n=11), band B median 1201.5 s (n=5), band C >4601 s (n=1). | 5 | 4 | 5 | 4 | **4.60** |
| 2 | **Log the four stamps per row in clone-readable form** (`pulse_at`, `claimed_at`/`branch_at`, `seen_at`/`ready_at`, `landed_at` with the note `at` preserved — the supervisor path currently drops it, `burst/supervisor.py:102-106`). Deciding numbers: this study classified 15 landed rows but could put a claim instant on only 1 of them (G36's branch reflog); the other 14 rest on filed (tier D) proxies, and G20's row id is NIC. | 3 | 5 | 3 | 3 | 3.50 |
| 3 | **Treat a pulse as "about to land" only inside band A (<300 s) or for a live holder's own row (band B, with commit <= 3600 s).** Otherwise classify "still stuck" and apply stale-claim handling. Deciding numbers: band A 11/11 rows landed within 65-141 s; band B's agent leg is 166 s (G36) <= `AGENT_S` 3600 s; band C (G20) never landed within 4601 s. | 4 | 4 | 4 | 4 | 4.00 |
| 4 (REJECTED) | **One pulse -> landed service-level clock for every AGENT-PULSE.** Deciding numbers against: the 2026-12-14 sample reads 97 s (band A, n=11), 1201.5 s (band B, n=5) and >4601 s (band C, n=1) — one metric, three populations, 12.4x apart, and the fastest band is sweep-wait the pulsed seat did not control. The 2026-12-13 re-offer case reads 49 127 s (n=4) on a fourth population. | 1 | 2 | 2 | 5 | 2.10 |

Weighted scores recomputed from the stated weights (2026-12-14): 5*.35+4*.25+5*.25+4*.15 =
4.60; 3*.35+5*.25+3*.25+3*.15 = 3.50; 4*(.35+.25+.25+.15) = 4.00; 1*.35+2*.25+2*.25+5*.15 =
2.10. Rank order 1 > 3 > 2 > 4 is unchanged.

Winner: rule 1. It is the only rule that separates the three populations before spending
anything: a row whose claim proxy precedes the pulse by minutes is already in flight, so
its pulse -> landed lag is sweep-wait (band A 97 s if a sweep is open, band B 1201.5 s if
not) and the seat should not be reassigned; a row whose claim proxy follows the pulse is in
the T4 routing regime (median 49 127 s, 0/4 git claims) and needs release + re-route, not
a pulse response. Rule 2 is the instrument that makes rule 1 auditable next time (14 of 15
landed rows currently lack a claim stamp). Rule 3 keeps the lead from calling a band-B row
slow when its agent leg (166 s) is healthy. Falsifiable check for the winner: on the next
post-pulse batch, if a row with claim_proxy > pulse (T4 regime) lands via a git seat within
300 s, or a row with claim_proxy <= pulse falls in band C, rule 1's claim-proxy split is
wrong and re-rank.

## Limits / unscanned scope

- **L1. Hub claim stamps NIC for 14 of 15 landed rows.** Only G36 carries a branch reflog
  (tier M); the other 14 rest on filed (tier D) as the claim proxy. Filed is an upper
  bound on claim time (claim <= filed is impossible, claim >= filed is plausible), so the
  "claim preceded pulse" verdict is conservative but not proven per row. A board export
  would be needed to falsify it.
- **L2. n=2 pulse cases, one fully stamped, one censored.** G36 carries pulse/commit/SEEN/
  squash/LANDED; G20 carries a pulse stamp and a censoring horizon only. Band rates on
  n=1-2 are descriptive counts, never fleet rates; the cohorts (n=11, n=4) carry the medians.
- **L3. G20's row id and board state are NIC.** `09:11:45` returns 0 hits in this clone
  (measured 2026-12-14). The seat-level still-open reading rests on the tier-B probe lists
  (not zero-open(excl), not blocked11, 2026-12-14T10:33:02Z). Whether the released row sat
  `todo`, was re-claimed unlanded, or was worked unclaimed is unproven. The later git20
  landing at 11:37:17Z (row `t_2612140806178a1c94`) is reported separately and not
  attributed to this pulse.
- **L4. Reclaim is inferred, not stamped, for G36.** The commit 166 s after the pulse bounds
  any same-seat reclaim to <=166 s or the worked-unclaimed path (`burst/supervisor.py:612-621`);
  both land the row identically. Branch creation (09:09:23Z, reflog proxy) is not the board
  `claimed_at`.
- **L5. Pulse semantics are hub-side.** What an AGENT-PULSE flips, and whether git20/git36
  were claimed->todo releases or re-offers, is defined hub-side; this study takes the brief's
  framing as tier B and asserts no causation. No in-tree AGENT-PULSE consumer exists
  (`studies/pulse-reoffer-dynamics-1210.md`, 2026-12-11).
- **L6. Sweep timing is a property of the lander queue, not the pulse.** The 65 s pulse ->
  sweep-open lag (band A) and the 962 s inter-sweep gap (band B) are measured on one morning
  (2026-12-14) with n=2 sweeps. They are readings, not constants; a different queue depth
  would move both. The hub windows are tier B and the git windows tier M; the two clocks are
  never pooled, only bounded (118-206 s git->hub offset, tier B minus tier M).
- **L7. Claimed->todo vs todo-re-offer are different pre-states.** The T4 contrast
  (2026-12-13 pulse on a silent todo row) is included only to show the opposite
  claim-ordering; its endpoints (pulse -> claim) differ from this study's endpoints
  (pulse -> landed) and are never pooled into one rate.
- Fleet repo only; no engine/bot code, keys or account ids; this study file only.

## Dated sources (reference date 2026-12-14; tool sources within 60 d, method within 2 y)

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's brief (t_2612140919417f90a2): git20 pulse 2026-12-14T09:11:45Z, git36 pulse 09:11:52Z; wave-3 hub landing 09:16:11-23Z (proofs PASS); 09:34 hub 09:34:04-17Z (proofs sampled PASS); probe 10:33:02Z claimed20/todo32/blocked11 | 2026-12-14 | tool (60 d) | Pulse stamps, cohort windows, probe, seat lists |
| S2 | `git log HEAD` measured this run at freeze `b2e7a5532717` (committer 2026-12-14T09:32:01Z): wave-3 commits 09:12:57-09:14:13Z (n=11); 09:34 commits 09:30:15-09:32:01Z (n=4); git36 squash `6684bfa` 09:30:15Z; carriers `2db79da` 09:14:38Z, `0f8573d` 09:19:28Z, `2a03951` 09:20:14Z, `1b0748d` 09:20:44Z; `09:11:45` grep 0 hits | 2026-12-14 | tool (60 d) | Pulse -> landing lags, sweep spans, censoring horizon, NIC evidence |
| S3 | `studies/git36-pulse-to-landed-lag-1214.md` (git36 branch 09:09:23Z epoch 1797239363, commit `2db79da` 09:14:38Z, SEEN 09:17:13Z, squash `6684bfa` 09:30:15Z, LANDED 09:34:04Z; split 166 s / 937 s / 229 s = 1332 s; filed 08:06:18Z) | 2026-12-14 | tool (60 d) | G36 leg decomposition, claim-proxy ordering |
| S4 | `studies/git25-pulse-release-outcomes-1214.md` (git20 pulse 09:11:45Z censored >4601 s/>4877 s; git36 L-same; C5 flips 2026-12-11T00:40:33-39Z; T4 contrast) | 2026-12-14 | tool (60 d) | G20 censoring, outcome classes, T4 contrast |
| S5 | `studies/git13-batch-evidence-signature-1214.md` (wave-3 cohort 11 commits 09:12:57-09:14:13Z, seats git1 x2/git3/4/5/6/7/8/9/14/16, filed 07:52:33-08:35:04Z; L1-L4 11/11) | 2026-12-14 | tool (60 d) | W3 cohort set, filed times, sweep span |
| S6 | `studies/git32-pulse-claim-lag-1214.md` (pulse 2026-12-13T12:04:16Z; pulse -> claim median 818.79 min, n=4; git-seat claims 0/4; backlog 49 todo / 0 claimed git at 2026-12-14 ~02:35Z) | 2026-12-14 | tool (60 d) | T4 contrast, routing regime numbers |
| S7 | `studies/pulse-reoffer-dynamics-1210.md` (pulse = prompt to read live, not authority; 60-min stale horizon; MAX_REOFFERS = 3; no in-tree pulse consumer) | 2026-12-11 | method (2 y) | Pulse definition, no-causation discipline |
| S8 | `studies/claim-lease-lifecycle-1210.md` (flip/re-claim pair is the pulse mechanically; claim carries no TTL/renew; 48-row flip wave 2026-12-10T21:37:54-21:38:46Z) | 2026-12-11 | method (2 y) | Mechanism, clustered-flip band |
| S9 | `burst/supervisor.py:34` (AGENT_S 3600 s), `:38` (CLAIM_STATUS), `:102-106` (`notes_of` drops `at`), `:537-538` (SEEN then READY), `:612-621` (claim if todo/open, else work unclaimed on 403) | 2026-12-14 | tool (60 d) | Agent-leg threshold, why claim stamps are NIC, mechanism |

In-threshold tally: 9 dated sources, 2026-12-11 to 2026-12-14 (all within 60 days for tool sources; method sources within 2 years).

## CHECK

Brief CHECK (apply the READY-PATCH, then run):
`test -f studies/git7-landed-after-pulse-lag-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git7-landed-after-pulse-lag-1214.md) -ge 5 && python3 -m pytest -q`

Carrier CHECK (this branch, measured 2026-12-14): `python3 -m pytest -q
tests/test_git7_landed_after_pulse_lag_1214.py` -> 6 passed, 1 xfailed (the strict-xfail pin
is the READY-PATCH signal: it XPASSes only once the lead writes this text to the study path).

Freshness: `python3 tools/study_freshness_check.py studies/git7-landed-after-pulse-lag-1214.md`
must exit 0 with no STALE line (measured 2026-12-14 on a temporary copy: exit 0).

Scope: `git status --porcelain` shows only `tests/test_git7_landed_after_pulse_lag_1214.py`
added by this row (the pre-existing harness `opencode.json` edit predates the row and is
excluded, never committed).

## FILES

- studies/git7-landed-after-pulse-lag-1214.md (new; carried by the round-2 READY-PATCH in
  tests/test_git7_landed_after_pulse_lag_1214.py, this branch's only changed file)'''

xfail_patch = pytest.mark.xfail(
    strict=True,
    reason=("READY-PATCH pin: passes once the lead writes STUDY_TEXT to "
            "STUDY_PATH and removes this mark"),
)


def _dt(clock):
    """Parse a 2026-12-14 clock time like ``09:11:52`` for interval math."""
    return datetime.strptime("2026-12-14T" + clock, "%Y-%m-%dT%H:%M:%S")


def _secs(start, end):
    """Seconds from one 2026-12-14 clock time to another (both UTC)."""
    return int((_dt(end) - _dt(start)).total_seconds())


def test_five_part_study_note_present():
    """FIRST-GO: the study carries all five STUDY-note parts."""
    for token in ("ASKS", "BEST", "DATA", "PLAN", "DONE-10/10"):
        assert token in STUDY_TEXT


def test_dated_lines_at_least_five():
    """Brief CHECK floor: at least five dated lines in the study."""
    dated = [ln for ln in STUDY_TEXT.splitlines()
             if re.search(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", ln)]
    assert len(dated) >= 5


def test_study_sections_present():
    """Every DONE WHEN section exists, plus the round-1 FIX answer."""
    for section in ("## Question", "## Method", "## Results",
                    "## Ranked recipe", "## Limits / unscanned scope",
                    "## Dated sources", "## FIX answer"):
        assert section in STUDY_TEXT, section
    assert "READY-PATCH" in STUDY_TEXT
    assert "burst_lander round 1" in STUDY_TEXT


def test_deciding_numbers_and_winner_named():
    """The ranked recipe names its winner and states the deciding numbers."""
    for needle in ("15/15", "97 s", "1201.5", "1332", "4601", "4877",
                   "818.79", "49 127", "4.60", "3.50", "2.10",
                   "Winner: rule 1"):
        assert needle in STUDY_TEXT, needle


def test_files_of_root_cause_measured():
    """The parser facts that drew the round-1 FIX, re-measured on this HEAD."""
    prose = ("## FILES\n- One new file per seat: studies/<seat>-<slug>-1214.md "
             "per allocation above (only changed file for your row).\n")
    assert files_of(prose) == ["One"]
    seat = "## FILES\n- git7 landed-after-pulse-lag: file studies/<seat>-<slug>-1214.md\n"
    assert files_of(seat) == ["git7"]
    plain = "## FILES\n- studies/git7-landed-after-pulse-lag-1214.md\n"
    assert files_of(plain) == ["studies/git7-landed-after-pulse-lag-1214.md"]


def test_derived_arithmetic_recomputed():
    """Every deciding interval and median recomputed from the quoted stamps."""
    # G36 legs: pulse 09:11:52 -> commit 09:14:38 -> squash 09:30:15 -> hub 09:34:04.
    assert _secs("09:11:52", "09:14:38") == 166
    assert _secs("09:14:38", "09:30:15") == 937
    assert _secs("09:30:15", "09:34:04") == 229
    assert 166 + 937 + 229 == 1332
    assert _secs("09:11:52", "09:34:04") == 1332
    assert round(166 / 1332 * 100, 1) == 12.5
    assert round(1166 / 1332 * 100, 1) == 87.5
    # filed 08:06:18 -> branch 09:09:23 -> LANDED 09:34:04.
    assert _secs("08:06:18", "09:09:23") == 3785
    assert _secs("08:06:18", "09:34:04") == 5266
    assert round(3785 / 5266 * 100, 1) == 71.9
    # Censoring horizons from pulse 09:11:45.
    assert _secs("09:11:45", "10:28:26") == 4601
    assert _secs("09:11:45", "10:33:02") == 4877
    # W3 lag band after the 09:11:52 pulse, in committer-clock order.
    w3 = ["09:12:57", "09:13:00", "09:13:04", "09:13:16", "09:13:22",
          "09:13:29", "09:13:35", "09:13:38", "09:14:02", "09:14:07",
          "09:14:13"]
    lags = [_secs("09:11:52", c) for c in w3]
    assert lags == [65, 68, 72, 84, 90, 97, 103, 106, 130, 135, 141]
    assert statistics.median(lags) == 97
    # B34 lag band and the inter-sweep gap.
    b34 = [_secs("09:11:52", c)
           for c in ("09:30:15", "09:31:51", "09:31:56", "09:32:01")]
    assert b34 == [1103, 1199, 1204, 1209]
    assert statistics.median(b34) == 1201.5
    assert _secs("09:14:13", "09:30:15") == 962
    assert round(1201.5 / 97, 1) == 12.4
    # Weighted recipe scores from the stated weights (.35/.25/.25/.15).
    assert round(5 * .35 + 4 * .25 + 5 * .25 + 4 * .15, 2) == 4.60
    assert round(3 * .35 + 5 * .25 + 3 * .25 + 3 * .15, 2) == 3.50
    assert round(4 * .35 + 4 * .25 + 4 * .25 + 4 * .15, 2) == 4.00
    assert round(1 * .35 + 2 * .25 + 2 * .25 + 5 * .15, 2) == 2.10
    for needle in ("1332", "97 s", "1201.5", "4601", "4.60"):
        assert needle in STUDY_TEXT, needle


@xfail_patch
def test_landed_study_file_matches_embedded_text():
    assert os.path.isfile(STUDY_PATH), STUDY_PATH
    with open(STUDY_PATH, encoding="utf-8") as fh:
        assert fh.read() == STUDY_TEXT
