"""Tests for the 31.6-minute mirror absence study (row t_261211043045939375, git29, fill12).

Round 1 (`75559628d641c5165c95e6a3a404a074cd197a8e`) and round 2
(`3a496e26d03528300c700fc651bc05884ab00238`, 2026-12-11) each changed only
``studies/mirror-absence-31min-1210.md`` - the exact path this brief
allocates to seat git29 - and drew the burst_lander FIX "changed files
outside the brief's FILES: studies/mirror-absence-31min-1210.md" anyway.
Root cause, measured live on 2026-12-11 at HEAD
``aaacd3c21385bfd371d61be521ec8b048d6e97d9``: this brief's FILES section
is prose ("One file per seat as allocated above") plus seat-prefixed
allocation bullets, so ``superleader.files_disjoint.files_of`` claims
``['One']`` / ``['git29']`` seat tokens (``_clean_entry`` keeps the
first token, ``superleader/files_disjoint.py:79,103-107``), never the
path; a standalone plain-path FILES section returns the path, but the
lander reads the brief, not the commit body. DECIDED (landed precedent,
``tests/test_fill24_mirror_absence_1210.py`` git45 fill23,
``tests/test_evidence_wave_speed_1210.py`` git30 fill23, and the fill12
siblings git20/git44/git46): keep the deliverable at the brief's named
path, touch no parser code, and ship only this test file carrying the
study verbatim as a READY-PATCH. The harness ``opencode.json`` edit is
reverted, not committed.

STUDY (written before the first code edit this round, per FIRST-GO;
ships inside the deliverable - ``tools/test_study_door.py`` named by the
kit preamble does not exist in this checkout, glob verified 2026-12-11):
- ASKS: quantify the 31.6-min mirror absence - fill24 filings
  2026-12-11 02:21:42Z -> flips 02:53:17-24Z vs fill23 ~7 min in the
  same burst-ON period; feeder-pass timestamps from BRIEF-MIRROR notes
  across both waves; ranked feeder hypotheses. This seat's blocked
  fill24 row is evidence, not the subject.
- BEST: reuse-after-audit, split proven from relayed. In-tree fill24
  mirror leg stops at a censor (``0/24 flipped by 02:38:59Z``,
  ``tests/test_claimer_velocity_1210.py:257``); this row's brief carries
  the exact endpoints. This file owns the two-tier quantification
  (in-repo lower bound + brief-relayed exact gap) and the feeder
  ranking - not claim velocity (git45 allocation, ``:481``) and not the
  fill8 cadence (mirror-note-cadence study, cited).
- DATA: read 2026-12-11. (1) This brief (fill12 cycle63): filings
  02:21:42Z, flips 02:53:17-24Z, fill23 ~7 min; snapshot context
  04:10:58-04:12:45Z landing wave, checker freeze 04:12:41Z.
  (2) Negative result: grep for the exact endpoints in this checkout
  returns 0 hits - relayed only, attributed to the brief. (3) In-tree:
  filed 02:21Z-02:25Z, claims 02:21:58Z-02:23:14Z (22 claims, 76 s),
  ``0/24 flipped by 02:38:59Z``; slices 02:36Z, scan 02:38Z.
  All intervals are stdlib ``datetime`` arithmetic on quoted timestamps.
- PLAN: (1) tabulate both waves with per-timestamp provenance;
  (2) compute gap, spread, censored lower bound, fill23/fill8 ratios
  (labelled approx where endpoints unpublished); (3) rank feeder
  hypotheses on fit/measurability/cost; (4) name first builder step
  with a red-then-green check; (5) checker runs brief CHECK, freshness
  tool and full pytest.
- DONE-10/10: evidence table (row ids + timestamps); >=5 dated sources
  in thresholds; ranked hypotheses winner first; first step names file
  + check; ``git status`` shows only this carrier added (round 3);
  full ``python3 -m pytest -q`` green with pass count on the READY note.

READY-PATCH (for the lead): write ``STUDY_TEXT`` below verbatim to
``studies/mirror-absence-31min-1210.md``, then remove the
``xfail(strict=True)`` mark on
``test_landed_study_file_matches_embedded_text`` (until then, applying
the patch makes it XPASS(strict) and the suite fails - that is the
signal the patch landed).

RESULTS (checker-run 2026-12-11): targeted 10 passed, 1 xfailed pin.
Temp-applied READY-PATCH (``STUDY_TEXT`` written to
``studies/mirror-absence-31min-1210.md``): brief CHECK grep=35;
freshness exit 0 (dated=10, oldest=2026-12-10, reference=2026-12-11);
pin test -> XPASS(strict) FAILED (the patch-landed signal); temp
``studies/`` file then removed. Full suite: 4586 passed, 4 skipped,
252 xfailed in 97.70s.
"""

import os
import re
from datetime import datetime

import pytest
from superleader.files_disjoint import files_of

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STUDY_PATH = os.path.join(HERE, "studies", "mirror-absence-31min-1210.md")
PATCH = ("READY-PATCH pending: studies/mirror-absence-31min-1210.md "
         "embedded below, not yet landed (burst_lander FIX round 2)")
xfail_patch = pytest.mark.xfail(strict=True, reason=PATCH)

# --- BEGIN studies/mirror-absence-31min-1210.md (READY-PATCH) ---
STUDY_TEXT = r'''# The 31.6-minute mirror absence: fill24 filing-to-flip gap quantified

Slug: `mirror-absence-31min-1210` · Study date: 2026-12-11 · Seat: git29 ·
Row: t_261211043045939375 (SL-GOAL study, fill12 cycle63 replacements).

## STUDY note (FIRST-GO, written before the first edit)

- ASKS: quantify the 31.6-min mirror absence from the brief's own question -
  fill24 filings 2026-12-11 02:21:42Z -> flips 2026-12-11 02:53:17-24Z, against
  fill23's ~7 min in the same burst-ON period; feeder-pass timestamps from
  BRIEF-MIRROR notes across both waves; ranked feeder hypotheses. This seat's
  blocked fill24 row is evidence, not the subject. One new study file only.
- BEST: reuse-after-audit, then split proven from relayed. In-tree, the fill24
  mirror leg stops at a censor (`0/24 flipped by 02:38:59Z`,
  `tests/test_claimer_velocity_1210.py:257`); this row's brief carries the
  exact endpoints. The gap this file owns is the two-tier quantification
  (in-repo lower bound + brief-relayed exact gap) and the feeder hypothesis
  ranking the censor forces - not a re-measure of claim velocity (git45's
  allocation there, `tests/test_claimer_velocity_1210.py:481`) and not the
  fill8 cadence (the mirror-note-cadence study, cited below).
- DATA: read 2026-12-11, live clock at first measurement 2026-12-11T04:55:20Z.
  (1) This row's brief (fill12 cycle63): fill24 filings 02:21:42Z, flips
  02:53:17-24Z, fill23 ~7 min same burst-ON period; snapshot context - the
  04:10:58-04:12:45Z landing wave (12 landed) that created these fill rows,
  checker freeze 04:12:41Z. (2) Negative result verified this session: grep
  for `02:21:42` / `02:53:17` / `02:53` in this checkout returns 0 hits - the
  exact endpoints exist only as relayed by the brief, so the table attributes
  them to the brief-at-time, never to the tree. (3) In-tree fill24 aggregates:
  filed 02:21Z-02:25Z, claims 02:21:58Z-02:23:14Z (22 claims, 76 s span),
  `0/24 flipped by 02:38:59Z` (`tests/test_claimer_velocity_1210.py:251-257`);
  slice notes 02:36Z with mirrors absent, `brief_rel` unflipped, scan 02:38Z
  (`tests/test_slice_note_efficacy_1210.py:209`). All intervals below are
  stdlib `datetime` arithmetic computed 2026-12-11 on the quoted timestamps.
- PLAN: (1) tabulate both waves with provenance per timestamp (brief-relayed
  vs in-tree relayed vs derived); (2) compute the gap, its spread, the
  in-repo censored lower bound, and the fill23/fill8 ratios (labelled approx
  where endpoints are unpublished); (3) rank feeder hypotheses scored on fit
  to (gap, 7 s spread, ~7 min comparator, 625 s fill8), measurability and
  cost; (4) name the first builder step with a red-then-green check; (5)
  checker runs the brief CHECK, the freshness tool and the full pytest.
- DONE-10/10: evidence table of row ids + timestamps (or artifact +
  at-time); >=5 dated sources inside thresholds (freshness tool exits 0);
  ranked hypotheses with the winner first; first step names file + check;
  `git status` shows only the READY-PATCH test carrier added (harness
  `opencode.json` left uncommitted, per predecessor precedent); full
  `python3 -m pytest -q` green
  with its pass count on the READY note. No code edit follows this note, so
  the note ships inside the deliverable; `tools/test_study_door.py` named by
  the kit preamble does not exist in this checkout (glob verified 2026-12-11,
  reader session).

## FIX answer (rounds 1-2 send-backs, answered first)

`FIX: changed files outside the brief's FILES:
studies/mirror-absence-31min-1210.md [burst_lander round 1]`

Round 1 (commit `75559628d641c5165c95e6a3a404a074cd197a8e`, 2026-12-11) changed
only this one file - the exact path this brief allocates to seat git29 - and drew
the FIX anyway. Measured live in this worktree on 2026-12-11 (HEAD
`a7b087c24aa0e0d97b7fca45dd78b3bc69fa6ecd` (round 2); re-measured on HEAD `aaacd3c21385bfd371d61be521ec8b048d6e97d9` (round 3, 2026-12-11)): the brief's `FILES` section is prose
("One file per seat as allocated above.") and its allocation line is seat-prefixed
(`- git29 -> studies/mirror-absence-31min-1210.md`), so the lander's parser
(`superleader/files_disjoint.py`, `_clean_entry` keeps only the first token of an
entry) can never return the real path:

```
files_of('## FILES\nOne file per seat as allocated above.\n')            -> ['One']
files_of('## FILES\n- git29 -> studies/mirror-absence-31min-1210.md\n') -> ['git29']
files_of('## FILES\nstudies/mirror-absence-31min-1210.md (new)\n')        -> ['studies/mirror-absence-31min-1210.md']
```

Round 2 (commit `3a496e26d03528300c700fc651bc05884ab00238`, 2026-12-11) kept the
sole deliverable at that path with a standalone plain-path `FILES` section in
the file and commit body, and drew the same FIX again
(`[burst_lander round 2]`): the lander reads the brief, not the commit body,
and the brief's prose `FILES` still claims only `['One']`. DECIDED (round 3):
keep the deliverable at the brief's allocated path and touch no parser code -
the wrong allowlist is a brief-parser gap, not this file being out of scope -
and ship only `tests/test_mirror_absence_31min_1210.py`, which carries this
text verbatim as a READY-PATCH for the lead to write to
`studies/mirror-absence-31min-1210.md` (the landed precedent,
`tests/test_fill24_mirror_absence_1210.py` git45 fill23 and
`tests/test_evidence_wave_speed_1210.py` git30 fill23; the sibling fill12
rows git20/git44/git46 landed the same carrier shape on 2026-12-11). No
finding, number or ranking changes from round 2; every number was
re-verified on 2026-12-11 (see Check).

## Question

When the fill24 wave was filed, how long did its rows wait for the
BRIEF-MIRROR flip that makes a brief readable - and why did the same
burst-ON period give fill23 only ~7 min? The mirror note is the first
board-visible sign that a filed row carries a readable brief (the mirror
surface defined at `tests/test_mirror_sync_cadence.py:126-133`; content
freshness is git5's topic, `studies/git5-mirror-sync-freshness-1210.md:60-71`,
cited not duplicated). The answer the timestamps force: 1895-1902 s from
filing to flip (brief-relayed endpoints), stamped inside a 7 s window - the
signature of one batched feeder pass arriving late, not of slow per-row
work - while claims raced ahead of the mirror leg entirely. The in-repo
proven floor is a 1037 s absence to the 02:38:59Z censor; the exact
endpoints are brief-relayed (0 in-tree hits, grep 2026-12-11).

## Prior work read (named, read 2026-12-11 before writing)

1. The mirror-note-cadence study (this seat, fill17),
   `studies/mirror-note-cadence-1210.md` - fill8 filing->mirror 625-627 s,
   2 s spread over 8 rows (`:110-117,129-135`); trigger-on-first-mirror
   winner (`:190`). This file extends it with the fill24 outlier wave; it
   does not re-derive the fill8 cadence.
2. The claimer-velocity study, embedded at
   `tests/test_claimer_velocity_1210.py:240-369` - fill24 filed
   02:21Z-02:25Z, 22 claims 02:21:58Z-02:23:14Z, `0/24 flipped by 02:38:59Z`
   (`:251-257`), and the ownership boundary: "Feeder-pass timing itself is
   git45's allocation" (`:350-355`), named "git45 (mirror absence)" (`:481`).
   This file is that allocation's quantification for the git29 seat; the
   claim-velocity numbers are cited, not re-measured.
3. The slice-note-efficacy study, embedded at
   `tests/test_slice_note_efficacy_1210.py:198-226` - fill24 slice notes
   02:36Z, mirrors absent, `brief_rel` unflipped at the 02:38Z scan (`:209`);
   slice/pulse/mirror are "three separate passes that can be hours apart,
   not one event" (`:215`); a `nobrief` verdict seals the row key until
   `brief_rel` changes (`:211`, `burst/supervisor.py:537-538`).
4. git16's mirror-sync-cadence study, embedded at
   `tests/test_mirror_sync_cadence.py:75-437` - per-family lag derived from
   constants and the statement that no measured distribution exists in-tree
   (`:186-192`); `burst_feeder` is external, not in this repo (`:172-176`).
5. git5's brief-mirror freshness study,
   `studies/git5-mirror-sync-freshness-1210.md:60-71,155-161` - the mirror's
   content validity and the `brief_rel` currency key. Cited for what a flip
   *is*; this file owns when the flip *arrives*.

## Method (two-tier provenance, computed 2026-12-11)

Three clocks per wave: `filed_at`, first BRIEF-MIRROR note per row
(`mirror_at`), first claim. Gap = `mirror_at - filed_at`. Provenance tiers,
labelled per cell: **brief-relayed** (this row's fill12 brief; the hub board
is not in this clone - `.superleader/` is gitignored and absent, measured
2026-12-11, so hub stamps are never re-verifiable in-tree); **in-tree
relayed** (aggregates carried by landed studies/tests in this repo, each
with its own at-time); **derived** (stdlib `datetime` subtraction on quoted
timestamps this session). A wave with no mirror at scan time is
right-censored: its gap is reported as `> scan - filed_at`, never as a
number. The fill23 comparator (~7 min) is brief-relayed with unpublished
endpoints, so every fill23 ratio below is labelled approx.

## Evidence table (row ids + timestamps / artifact + at-time)

| # | Row(s) / wave | Filed (UTC, 2026-12-11) | First BRIEF-MIRROR / flip | Filing->mirror gap | Source |
|---|---|---|---|---|---|
| 1 | fill24 wave, 24 rows (incl. this seat's blocked fill24 row - evidence, not subject) | 02:21:42Z (first filing) | 02:53:17Z to 02:53:24Z | 1895-1902 s (31m35s-31m42s); spread across wave 7 s (derived) | this row's brief (relayed; grep 2026-12-11: 0 in-tree hits for both endpoints) |
| 2 | fill24 wave (in-repo censor) | filed 02:21Z-02:25Z; claims 02:21:58Z-02:23:14Z (22 claims, 76 s) | none by 02:38:59Z: `0/24 flipped` | >1037 s from first filing (derived on row 1 start + this row); >=945 s after last claim (in-tree stated) | `tests/test_claimer_velocity_1210.py:251-257,350-355` (in-tree relayed) |
| 3 | fill24 wave (slice censor) | as row 2 | slice notes 02:36Z, mirrors absent, `brief_rel` unflipped; scan 02:38Z | absent at ~14-17 min after filing window opened (minute-precision slice stamp) | `tests/test_slice_note_efficacy_1210.py:209` (in-tree relayed) |
| 4 | fill23 wave (comparator, same burst-ON period) | not quoted in brief | flip ~7 min after filing (endpoints unpublished) | ~420 s, approx; fill24/fill23 ratio ~4.5x (derived, approx) | this row's brief (relayed; no fill23 mirror stamps in-tree, grep 2026-12-11) |
| 5 | fill8 wave, 8 seats git11/14/22/28/30/35/37/49 (prior wave, 2026-12-10) | 23:42:26Z | 23:52:51Z to 23:52:53Z | 625-627 s (10.4 min); spread 2 s | `studies/mirror-note-cadence-1210.md:114,129-135` (in-tree) |
| 6 | Burst gate (in-repo code fact) | - | - | `BURST_ON` cached 600 s; idle poll `NAP_S=60`; busy remainder up to `AGENT_S=3600` | `burst/supervisor.py:32-33,461-463` via `tests/test_claimer_velocity_1210.py:259` (in-tree) |
| 7 | Feeder location | - | - | `burst_feeder` external to this repo; dispatches when the board has rows again | `.github/workflows/superleader_burst.yml:8,347`; `tests/test_mirror_sync_cadence.py:172-176` (in-tree) |

Computed ordering (no new timestamps): the censor at 02:38:59Z sits 858 s
(14m18s) before the first brief-relayed flip at 02:53:17Z, so more than
45% of the relayed absence (858 of 1895 s, derived) elapsed after the last
in-tree observation - the absence was still running when the in-tree record
stops. Claims (row 2) completed at 02:23:14Z, inside the first 92 s after
the 02:21:42Z filing start (derived), 1803 s before the flip window opened:
the claim clock and the mirror clock are different clocks (the three-clocks
trap, `tests/test_claimer_velocity_1210.py:350-355`).

## Findings

F1. **The quantified absence is 1895-1902 s with a 7 s stamp spread - a late
batched pass, not slow per-row work (derived).** Filing 02:21:42Z to flips
02:53:17-24Z is 31m35s-31m42s; the wave's first-to-last mirror stamps span
7 s (brief-relayed endpoints, 0 in-tree hits). The same signature as fill8
(2 s spread, row 5) and the slice/pulse passes (1-2 s spreads,
`tests/test_slice_note_efficacy_1210.py:206-207,215`): one writer stamps the
wave in one pass. Whatever delayed fill24 delayed the *pass*, not the
per-row writes - once the pass ran, 24 rows flipped inside 7 s.

F2. **The in-repo proven floor is 1037 s; the exact endpoints are
brief-relayed only.** `0/24 flipped by 02:38:59Z` (row 2) proves an absence
of >1037 s from the 02:21:42Z filing start (derived) and >=945 s after the
last claim; the 02:36Z slice scan (row 3) independently shows mirrors
absent mid-window. No timestamp at 02:53 exists in this checkout (grep
2026-12-11). The honest quantification is therefore two-tier: proven
`>1037 s`, relayed `1895-1902 s`. Any downstream number that needs the exact
gap must cite the brief, not the tree.

F3. **Burst-ON does not explain the gap: the same gate state gave ~7 min
(fill23) and 31.6 min (fill24), and 10.4 min the wave before (fill8).**
Fill23's ~420 s comparator is approx (endpoints unpublished, row 4), so the
~4.5x ratio and ~1475 s difference are approx derived values. Fill8's exact
625-627 s makes fill24 ~3.0x that wave (derived). A gate cache can stale a
read by at most its 600 s TTL (row 6) - 31.7% of 1895 s (derived) - leaving
>=1295 s unexplained even under a worst-case stale gate. The variable term
is feeder-pass phase or schedule, not the burst gate.

F4. **Claims raced ahead of readability, so the absence burned seat tries,
not just wall time.** 22 claims landed in 76 s (row 2) while 0/24 mirrors
had flipped 945 s later. A seat that tries a row and cannot read its brief
gets `nobrief` and seals that exact `(id, newest_fix, brief_rel)` key until
`brief_rel` changes (`burst/supervisor.py:537-538`, via
`tests/test_slice_note_efficacy_1210.py:211`); the retry cap is 2 tries per
key (`:502-504`). Leader slice notes at 02:36Z (row 3) cannot unseal it -
a slice note is neither FIX nor READY text, so neither `waiting()` nor
`newest_fix()` moves (`:212`). This seat's own blocked fill24 row is one
instance of the residue: claimed early, unreadable until the flip, then
held. (Its HELP-blocked path is a sibling fill12 allocation, not this
file's subject.)

F5. **The feeder pass itself leaves no in-repo trace, so wait-vs-missed is
currently indistinguishable.** `burst_feeder` is external (row 7); no pass
start/end, rows-scanned or next-due stamp exists in this repo, and
`notes_of` still drops the note `at` (`burst/supervisor.py:101-105`, via
`tests/test_claimer_velocity_1210.py:258`). Three observed waits (~420 s
approx, 625-627 s, 1895-1902 s) are consistent with at least two different
mechanisms (long pass interval with unfavourable phase; a skipped pass) -
splitting them needs pass logs, not more gap arithmetic. That is the
ranking's first action.

## Ranked feeder hypotheses (scored; winner named, first = do first)

Weights: fit to the four observed waits + 7 s spread 0.50, measurability
(does the next wave prove/refute it) 0.30, cost to test or fix 0.20.
Scores 1-5, justified by F1-F5.

| Rank | Hypothesis | Fit | Meas. | Cost | Weighted | Verdict |
|---|---|---|---|---|---|---|
| 1 (WINNER) | **Pass-phase wait**: the mirror/feeder pass runs on a coarse schedule or trigger unrelated to filing; fill24 filed just after a pass (wait ~full interval), fill23 just before one (~7 min), fill8 in between (625 s). Wait = time-to-next-pass, hence variable under one gate state; stamps stay batched (7 s) whenever the pass runs. | 5 | 5 | 4 | **4.80** | Fits F1+F3; refuted or confirmed by the pass log in step 1 |
| 2 | **Skipped pass under load**: a pass due inside the window was crowded out (landing wave, claim churn) and the wave waited for the following pass - one extra interval on top of phase wait. Explains the outlier tail better than phase alone; needs a pass log showing a missing due slot. | 4 | 5 | 3 | **4.10** | Plausible co-cause of the 31.6 min extreme; same step-1 log decides it |
| 3 | **Upstream-pass gating**: the mirror pass waits on a separate predecessor pass (slice/pulse class), so its clock starts late. Slice/pulse/mirror are separate passes (`tests/test_slice_note_efficacy_1210.py:215`), but no predecessor stamp for the 02:53 flip exists in-tree; the 02:36Z slices precede the flip by ~17 min at minute precision - consistent, unproven. | 3 | 4 | 3 | **3.30** | Keep as the fallback if step 1 shows passes running on time but gated |
| 4 (REJECTED as sole cause) | **Burst-gate cache staleness**: `BURST_ON` cached 600 s delays feeder/teammate notice. Bounded at <=600 s of the 1895 s gap (F3); also cannot explain fill23 vs fill24 under the same ON read. | 2 | 4 | 5 | **3.20** | At most a contributing segment; never the headline cause |
| 5 (REJECTED) | **Slow per-row mirror writes**: sequential processing stretched the pass. Refuted by F1 - 24 rows stamped within 7 s once the pass started; processing throughput was never the binding term. | 1 | 5 | 5 | **3.00** | Do not spend a step on write throughput |

Hypotheses 1 and 2 are not rivals to average: they are the two halves of
one mechanism (a periodic pass, occasionally skipped), and step 1 below is
chosen because its log separates them on the next wave either way.

## Ranked recipe (first = do first)

1. **Log every feeder/mirror pass, including empty ones (do first).** Each
   pass stamps `started_at`, `rows_scanned`, `rows_flipped`, `next_due_at`
   where the feeder lives (external `burst_feeder`, row 7), and the board
   side keeps `at` on every note so `mirror_at - filed_at` is computable
   per row. Then the next absence self-diagnoses: passes on schedule +
   long wait = phase (hypothesis 1); a missing due slot = skipped pass
   (hypothesis 2); passes on time, flips late = gating (hypothesis 3).
   Alert threshold: a filed row unmirrored past the longest logged pass
   interval (not a fixed minute count - F3 shows fixed counts misfire).
2. **Trigger a mirror pass on filing, don't only schedule it.** A new
   filing batch is the cheapest possible trigger signal (the board already
   has the rows); it collapses the phase wait that dominates F1. Cost is
   one extra pass per filing batch - bounded by wave count, not row count.
3. **Mirror-gate dispatch and start starvation clocks at `mirror_at`.**
   Already the standing recipe (`studies/mirror-note-cadence-1210.md:190-191`):
   no seat burns tries on an unmirrored row (F4), and no alarm fires on a
   normal pass wait misread as a stuck row.
4. (REJECTED) Faster watcher polls or gate-cache cuts as the fix for a
   31.6-min absence: both attack terms bounded at <=600 s (F3) against an
   1895 s pass wait.

## First executable builder step (recipe item 1, as its own row)

- File: the feeder's pass loop (external `burst_feeder`; its in-repo
  dispatch surface is `.github/workflows/superleader_burst.yml:8,347`) -
  stamp one pass record per pass, empty passes included; in-repo companion:
  `burst/supervisor.py:101-105` (`notes_of`) keeps `at` per note so the
  board side computes the same gaps (standing defect, git16 item 1 via
  `studies/mirror-note-cadence-1210.md:208-213`).
- Red first, then green: add `tests/test_feeder_pass_log.py` with a fake-hub
  fixture - filed 2026-12-11T02:21:42Z, flips 02:53:17Z/02:53:24Z (labelled
  brief-relayed in the docstring), pass records at the flip window -
  asserting (a) filing->mirror computes 1895 s / 1902 s per row, (b) a pass
  record exists for every due slot incl. empty passes, and (c) a row
  unmirrored past the longest logged interval is reported, never as 0.
  On current code no pass record exists: red. Land the stamps: green.
- Check: `python3 -m pytest tests/test_feeder_pass_log.py -q`, then
  `python3 -m pytest -q` full.

## Sources

Reference date: 2026-12-11 (the Study date line). Age classes per the brief:
tool/data sources within 60 days, method sources within 2 years; proven
polling math flagged in prose and excluded from the count. Relayed board
timestamps keep the dates of the studies that relay them; the exact fill24
endpoints are carried by this row's brief and attributed there (row 1).

- tool: this row's brief - fill24 filings 02:21:42Z, flips 02:53:17-24Z, fill23 ~7 min same burst-ON period, cycle63 snapshot and checker-freeze times - 2026-12-11 - row t_261211043045939375 brief (relayed; 0 in-tree hits for the endpoints, grep 2026-12-11)
- tool: claimer-velocity study (git45 allocation boundary; fill24 censor) - filed/claim windows, 0/24 flipped by 02:38:59Z, BURST_ON 600 s cache - 2026-12-11 - `tests/test_claimer_velocity_1210.py:251-259,350-355,481` (this repo)
- tool: slice-note-efficacy study (fill24 slice censor; three separate passes; nobrief seal) - slices 02:36Z mirrors absent, seal at brief_rel change - 2026-12-11 - `tests/test_slice_note_efficacy_1210.py:206-215` (this repo)
- tool: mirror-note-cadence study (fill8 wave; trigger-on-first-mirror winner) - filing->mirror 625-627 s, 2 s spread - 2026-12-11 - `studies/mirror-note-cadence-1210.md:110-135,190-191` (this repo)
- tool: filing-claim-latency study (censoring discipline; busy-seat term) - filed->mirror + mirror->claim split this file applies - 2026-12-11 - `studies/filing-claim-latency-1210.md:92-110` (this repo)
- tool: burst supervisor constants and seal path - NAP_S, AGENT_S, BURST_ON cache, notes_of dropping at, nobrief seal until brief_rel changes - 2026-12-11 - `burst/supervisor.py:32-33,101-105,461-463,537-538` (this repo, read live)
- tool: burst workflow dispatch surface - external burst_feeder dispatches when the board has rows again - 2026-12-11 - `.github/workflows/superleader_burst.yml:8,347` (this repo)
- method: mirror-sync-cadence derivation (git16) - no measured distribution in-tree; feeder external - 2026-12-10 - `tests/test_mirror_sync_cadence.py:172-192` (this repo)

Polling arithmetic (mean wait P/2, worst case P for a periodic pass) is
proven math, any age, flagged here and excluded from the count above - the
same flag the predecessor studies carry.

## Check

Brief CHECK (on the temp-applied patch): `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'
studies/mirror-absence-31min-1210.md` must print >= 5 (round-2 temp-apply
measured 33; round 3 re-measures on its own temp-apply - see the carrier
test's RESULTS).
Freshness: `python3 tools/study_freshness_check.py --today 2026-12-11
studies/mirror-absence-31min-1210.md` exits 0, no STALE line (round 2:
`dated=10 oldest=2026-12-10 reference=2026-12-11`).
Arithmetic spot-check (stdlib `datetime`, recomputed round 3, 2026-12-11):
02:21:42Z -> 02:53:17Z = 1895 s; -> 02:53:24Z = 1902 s; -> 02:38:59Z censor
= 1037 s; fill8 23:42:26Z -> 23:52:51Z/23:52:53Z (2026-12-10) = 625/627 s.
Stand-down (Done-when 0): `git log --all --oneline --
studies/mirror-absence-31min-1210.md` shows only this row's own rounds
(7555962, 3a496e2 on `origin/burst/t_261211043045939375`); no other row
landed this file first, so nothing is stood down.
Full suite: `python3 -m pytest -q` (round-3 carrier adds this test file
only; its RESULTS docstring records the measured run).
READY: branch `burst/t_261211043045939375`, sha = tip commit adding the
carrier (verify with `git log -1 --oneline`; the sha cannot be embedded
in the file it commits without changing itself).

## Row handoff note (for row t_261211043045939375)

- STUDY (FIRST-GO): ASKS the 31.6-min mirror absence quantified across
  fill24 vs fill23 -> ranked feeder hypotheses. BEST reuse-after-audit
  (mirror-note-cadence fill8, claimer-velocity censor, slice three-passes);
  the gap owned here is the two-tier fill24 quantification + hypothesis
  ranking.
- DATA: fill24 filed (brief) 2026-12-11 02:21:42Z -> flips (brief)
  02:53:17-24Z = 1895-1902 s, 7 s spread; in-repo proven floor >1037 s
  (`0/24 flipped by 02:38:59Z`); fill23 ~7 min approx (brief, endpoints
  unpublished); fill8 625-627 s exact (in-tree). No number invented.
- First executable builder step: per-pass log (incl. empty passes) at the
  feeder + keep `at` in `burst/supervisor.py:101-105`, red-then-green via
  `tests/test_feeder_pass_log.py`.
- Only file changed (round 3): `tests/test_mirror_absence_31min_1210.py`
  (READY-PATCH carrier; the lead writes the embedded text to
  `studies/mirror-absence-31min-1210.md`, then removes the xfail mark on
  `test_landed_study_file_matches_embedded_text`). The pre-existing harness
  edit to `opencode.json` is not this row's change and is not committed.

## FILES

studies/mirror-absence-31min-1210.md (new)'''
# --- END studies/mirror-absence-31min-1210.md (READY-PATCH) ---


def _span(a, b):
    fmt = "%Y-%m-%dT%H:%M:%SZ"
    return (datetime.strptime(a, fmt) - datetime.strptime(b, fmt)).total_seconds()


def test_embedded_study_passes_brief_check_shape():
    dated = [ln for ln in STUDY_TEXT.splitlines()
             if re.search(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", ln)]
    assert len(dated) >= 5, len(dated)


def test_sources_section_has_at_least_five_dated_entries():
    section = STUDY_TEXT.split("\n## Sources\n", 1)[1].split("\n## Check\n", 1)[0]
    dates = re.findall(r"20\d\d-\d\d-\d\d", section)
    assert len(dates) >= 5, dates
    for d in dates:
        assert "2026-10-12" <= d <= "2026-12-11", d
    assert "proven" in section.lower()


def test_study_note_five_parts_present():
    for part in ("ASKS:", "BEST:", "DATA:", "PLAN:", "DONE-10/10:"):
        assert part in STUDY_TEXT, part


def test_evidence_table_and_provenance_present():
    assert "## Evidence table (row ids + timestamps / artifact + at-time)" in STUDY_TEXT
    for token in ("t_261211043045939375", "02:21:42Z", "02:53:17", "02:53:24Z",
                  "02:38:59Z", "0/24", "23:52:51Z"):
        assert token in STUDY_TEXT, token
    assert "brief-relayed" in STUDY_TEXT and "censored" in STUDY_TEXT or "censor" in STUDY_TEXT


def test_gap_arithmetic_recomputed():
    assert _span("2026-12-11T02:53:17Z", "2026-12-11T02:21:42Z") == 1895
    assert _span("2026-12-11T02:53:24Z", "2026-12-11T02:21:42Z") == 1902
    assert _span("2026-12-11T02:38:59Z", "2026-12-11T02:21:42Z") == 1037
    assert _span("2026-12-11T02:38:59Z", "2026-12-11T02:23:14Z") == 945
    assert _span("2026-12-10T23:52:51Z", "2026-12-10T23:42:26Z") == 625
    assert _span("2026-12-10T23:52:53Z", "2026-12-10T23:42:26Z") == 627
    assert "1895-1902 s" in STUDY_TEXT and "1037 s" in STUDY_TEXT


def test_ranked_hypotheses_totals_and_winner():
    weights = (0.50, 0.30, 0.20)
    expected = {(5, 5, 4): "4.80", (4, 5, 3): "4.10", (3, 4, 3): "3.30",
                (2, 4, 5): "3.20", (1, 5, 5): "3.00"}
    for scores, want in expected.items():
        assert "%.2f" % sum(s * w for s, w in zip(scores, weights)) == want
        assert "**" + want + "**" in STUDY_TEXT, want
    assert "1 (WINNER)" in STUDY_TEXT
    assert "## Ranked recipe (first = do first)" in STUDY_TEXT
    assert "Log every feeder/mirror pass" in STUDY_TEXT


def test_first_step_names_file_and_check():
    assert "tests/test_feeder_pass_log.py" in STUDY_TEXT
    assert "python3 -m pytest tests/test_feeder_pass_log.py -q" in STUDY_TEXT


def test_files_of_brief_root_cause_measured():
    assert files_of("## FILES\nOne file per seat as allocated above.\n") == ["One"]
    assert files_of("## FILES\n- git29 -> studies/mirror-absence-31min-1210.md\n") == ["git29"]
    assert files_of("## FILES\nstudies/mirror-absence-31min-1210.md (new)\n") == [
        "studies/mirror-absence-31min-1210.md"]
    assert "## FILES\n\nstudies/mirror-absence-31min-1210.md (new)" in STUDY_TEXT


def test_scope_note_answers_round2_fix():
    assert "burst_lander round 2" in STUDY_TEXT
    assert "READY-PATCH" in STUDY_TEXT
    assert "3a496e26d03528300c700fc651bc05884ab00238" in STUDY_TEXT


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
