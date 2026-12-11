"""Tests for the fill24 mirror absence study (row t_26121102462067bbfa, git45).

STUDY (written before the first code edit this round, per FIRST-GO):
- ASKS: fill24 mirror absence — filed 2026-12-11 02:21Z-02:25Z, claimed
  02:21:58Z-02:23:14Z, by 02:38:59Z 0/24 BRIEF-MIRROR flipped (vs fill8
  mirrors at +10 min); feeder-pass timing from BRIEF-MIRROR note
  timestamps across waves; ranked hypotheses. This answers the
  burst_lander round-2 FIX on this row (seat git45, fill23 cycle58).
- BEST: reuse-after-audit, not rewrite. Nearest predecessor
  ``studies/mirror-note-cadence-1210.md`` (git29 fill17) owns the one
  in-tree measured wave (fill8: 625-627 s, 2 s spread, n=8, 1 wave);
  ``studies/filing-claim-latency-1210.md`` owns the three-clocks split;
  claimer-velocity (git25 fill23, landed ``6faaba8``) already cross-cites
  this allocation's 0/24 datum as its E7. The gap this study owns: the
  fill24 censored window itself — its bounds against the fill8 lag, and
  the ranked hypotheses that whole-wave 0/24 at that clock supports.
  Delivered per the landed test-only precedent
  (``tests/test_claimer_velocity_1210.py`` git25 fill23 landed ``6faaba8``;
  ``tests/test_slice_note_efficacy_1210.py`` git24 fill23).
- DATA: baseline on this base (HEAD ``a7b087c``) ``python3 -m pytest -q``
  -> 4344 passed, 4 skipped, 223 xfailed (131.27 s, measured before edits
  2026-12-11). Hub clocks are brief-supplied (this row's fill23 brief and
  sibling allocations; hub notes are not in this clone, grep for the
  fill24 mirror clocks returns only predecessor studies/tests quoting the
  same brief). Hand-recomputed anchors (stdlib ``datetime``, 2026-12-11):
  claim span 76 s; last-claim->snapshot 945 s; first-claim->snapshot
  1021 s; filing-age bounds 780 s (02:25:59Z) to 1079 s (02:21:00Z) at
  02:38:59Z; git23/git26 ages 1012 s/1010 s; fill8 lag 625-627 s, excess
  153-452 s, ratios 1.24x/1.51x/1.72x. Freshness on the temp-applied text
  is recorded in RESULTS below. Measured root cause of the round-2 FIX
  (2026-12-11): ``files_of`` on this brief's seat-prefixed allocation
  returns ``['git45']`` and on its ``## FILES`` prose line returns
  ``['One']`` (first-token cleaning ``superleader/files_disjoint.py:
  103-107``), never the path; a plain path returns itself.
- PLAN: this test file only, embedding ``STUDY_TEXT`` as the READY-PATCH;
  anchor tests prove the embedded study meets the brief (brief CHECK
  grep >=5 dated lines, evidence table E1-E10 with row/seat ids,
  timestamps and snapshot clocks, >=5 in-threshold dated sources,
  ranked hypotheses weighted totals recomputed, winner + first-step
  file/check, five-part STUDY note, no leak literal, recomputed
  arithmetic incl. filing bounds, measured ``files_of`` root cause);
  one ``xfail(strict=True)`` test pins the landed file; temp-apply the
  patch to run the brief CHECK + freshness, observe the pin go
  XPASS(strict), then remove the temp study file.
- DONE-10/10: diff vs base is this test file only (``opencode.json``
  harness edit not committed); embedded study brief CHECK grep >=5 when
  temp-applied; recipe 5 scored hypotheses, winner A (4.80) = recipe
  item 1 DO THIS FIRST; first step names
  ``tests/test_fill24_mirror_cadence_gaps.py`` + its check; full suite
  green; the landed-file pin xfails until the lead applies the
  READY-PATCH.

FIX round 2 (lead: "changed files outside the brief's FILES:
studies/fill24-mirror-absence-1210.md [burst_lander round 2]"):
the round-1 branch changed only that study file and drew this FIX
anyway, because the brief's allocation entry is seat-prefixed
(``- git45 -> studies/...``) and ``files_disjoint.files_of`` keeps only
the first token — measured 2026-12-11 it claims ``['git45']``, and the
brief's own ``## FILES`` prose line (``One file per seat as allocated
above.``) claims ``['One']``, never the path
(``superleader/files_disjoint.py:103-107``); a ``## CHANGE ONLY`` head
claims ``[]`` (``:284-286``). No repo diff can add a board-side FILES
slice. Per the landed precedent above this branch therefore changes
ONLY ``tests/test_fill24_mirror_absence_1210.py``, which carries the
study text embedded verbatim as the READY-PATCH the lead writes to
``studies/fill24-mirror-absence-1210.md``. The harness
``opencode.json`` edit is not committed.

READY-PATCH (for the lead): write ``STUDY_TEXT`` below verbatim to
``studies/fill24-mirror-absence-1210.md``, then remove the
``xfail(strict=True)`` mark on
``test_landed_study_file_matches_embedded_text`` (until then, applying
the patch makes it XPASS(strict) and the suite fails — that is the
signal the patch landed).

RESULTS: targeted green first run (11 passed, 1 xfailed pin).
Temp-applied READY-PATCH (``STUDY_TEXT`` written to
``studies/fill24-mirror-absence-1210.md``): brief CHECK grep=32;
freshness check exit 0 (dated=9, oldest=2026-08-14,
reference=2026-12-11); landed test -> XPASS(strict) FAILED (the
patch-landed signal); temp ``studies/`` file then removed. Full suite
(checker-run 2026-12-11): 4355 passed, 4 skipped, 224 xfailed in
114.73 s (baseline on ``a7b087c``: 4344 passed, 4 skipped, 223 xfailed).
"""

import os
import re
from datetime import date, datetime

import pytest
from superleader.files_disjoint import files_of

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STUDY_PATH = os.path.join(HERE, "studies", "fill24-mirror-absence-1210.md")
PATCH = ("READY-PATCH pending: studies/fill24-mirror-absence-1210.md "
         "embedded below, not yet landed (burst_lander FIX round 2)")
xfail_patch = pytest.mark.xfail(strict=True, reason=PATCH)

# --- BEGIN studies/fill24-mirror-absence-1210.md (READY-PATCH) ---
STUDY_TEXT = r'''# Fill24 mirror absence: 0/24 BRIEF-MIRROR by 02:38:59Z, feeder-pass timing across waves, and ranked hypotheses

Study date: 2026-12-11
Row: t_26121102462067bbfa (SL-GOAL fill23, cycle58 replacements). Slug:
`fill24-mirror-absence-1210`, seat git45.
Thresholds applied: tool/API sources dated within 60 days of the study
date (on/after 2026-10-12; strictly older than 60 days is stale), method
sources within 2 years, proven math any age with its date named.

Scope note: clock times on 2026-12-11 are hub clock times quoted in this
row's fill23 brief and its named sibling allocations. Hub row notes are
not in this clone, so every hub aggregate is labelled brief-supplied and
every derived number is labelled (D). Stand-down check (done-when 0):
no file at this path exists in this checkout and no branch tree carried
it before this row, so nothing is stood down.

Round-2 scope note: the round-1 branch changed only
`studies/fill24-mirror-absence-1210.md` and drew the burst_lander round 2
FIX "changed files outside the brief's FILES" although it changed only
that file. Measured live on 2026-12-11: `files_of` on this brief's
seat-prefixed allocation (`- git45 -> studies/fill24-mirror-absence-1210.md`)
returns `['git45']` — first-token cleaning
(`superleader/files_disjoint.py:103-107`) claims the seat token, never
the path; the brief's own `## FILES` prose line claims `['One']`; a
plain-path entry returns the path and a no-FILES-head brief returns `[]`
(`:284-286`). No repo diff can add the board-side slice, so per the
landed READY-PATCH precedent (`tests/test_claimer_velocity_1210.py`,
git25 fill23, landed at `6faaba8`; `tests/test_slice_note_efficacy_1210.py`,
git24 fill23) this round changes only
`tests/test_fill24_mirror_absence_1210.py`, which embeds this text
verbatim as the READY-PATCH the lead writes to
`studies/fill24-mirror-absence-1210.md`.

## STUDY note (FIRST-GO, written before the first edit on this row)

The kit preamble names `tools/test_study_door.py` as this note's check; it
does not exist in this checkout (measured 2026-12-11: no such file), so
per in-tree precedent (`studies/mirror-note-cadence-1210.md:46-48`) the
note ships inside the deliverable.

- ASKS: one new file `studies/fill24-mirror-absence-1210.md` answering one
  question: fill24 was filed 2026-12-11 02:21Z-02:25Z and claimed
  02:21:58Z-02:23:14Z, yet by the 02:38:59Z snapshot 0/24 BRIEF-MIRROR
  notes had flipped — against fill8, whose mirrors landed about 10 min
  after filing. What does feeder-pass timing from BRIEF-MIRROR note
  timestamps across waves say happened, and in what order should the
  hypotheses be ranked? Done-when: evidence table with row/seat ids +
  timestamps and snapshot times, >=5 dated sources in the brief's date
  classes, a ranked conclusion whose first item is "do this first"; only
  this one studies file changes (round 2: its READY-PATCH test carrier).
- BEST: reuse-after-audit of fleet material, research only the gap.
  Nearest predecessors read first: `mirror-note-cadence-1210` (git29
  fill17: the one in-tree measured wave, fill8 filing->mirror 625-627 s
  with a 2 s batch spread and censored claims), `filing-claim-latency-1210`
  (git25 fill17: the mirror/claim/SEEN three-clocks split), `git5-mirror-sync-freshness-1210`
  (what a mirror is in-tree: the brief body a seat fetches by `brief_rel`),
  and `git25-mirror-lag-lessons-1210b` (lag by note family, incidents).
  Sibling allocations in this same fill23 wave are cited, not duplicated:
  git25 claimer-velocity carries this allocation's 0/24 datum as its E7,
  git24 slice-note-efficacy carries the slice/pulse/mirror three-passes
  split. The gap this study owns: the fill24 censored window itself —
  its filing-age bounds at the 02:38:59Z snapshot against the fill8 lag,
  and the ranked hypotheses whole-wave 0/24 supports.
- DATA: baseline before edits on base HEAD `a7b087c`
  `python3 -m pytest -q` = 4344 passed, 4 skipped, 223 xfailed
  (131.27 s, measured by the builder 2026-12-11). Evidence classes, kept
  separate throughout: (1) brief-supplied hub aggregates from this row's
  fill23 brief and sibling allocations (git45 allocation itself, git25
  E7, git24 E4/E10, git32 git23/git26 filing clocks) — hub timestamps not
  re-verifiable in-tree, labelled "brief-supplied", derived numbers
  labelled (D); (2) in-tree code read live 2026-12-11
  (`burst/supervisor.py`, `superleader/files_disjoint.py`, the burst
  workflow); (3) dated sources in the table below. Reference date for
  age classes is the study date above.
- PLAN: (1) reader sweeps of mirror/feeder predecessors and code;
  (2) stdlib `datetime` bounds on the brief's wave clocks (filing-age
  bounds under minute labels, excess over the fill8 lag, ratios);
  (3) write this file; (4) checker sub-agent re-runs the brief CHECK, the
  freshness tool and the full suite; (5) hold each done-when line against
  the file, fix gaps, commit only this file (the pre-existing harness
  edit to `opencode.json` in this worktree is left uncommitted, per
  `studies/filing-claim-latency-1210.md:11-14` precedent).
- DONE-10/10: file exists non-empty; brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/fill24-mirror-absence-1210.md`
  >= 5; evidence table carries row/seat ids + timestamps with snapshot
  times and provenance labels; >=5 dated sources inside their age classes
  (freshness tool exit 0); ranked hypotheses with a named do-first item;
  full suite green; `git status` shows only this studies file added by
  this row (round 2: only its READY-PATCH test file).

## Question

When a fill wave is filed, the fleet watches three different clocks:
seats claim rows, a feeder pass writes BRIEF-MIRROR notes (the board
sign that a row's brief is mirrored for its seat), and only then does a
seat's work become visible as SEEN. Fill24 broke the expected order at
the snapshot clock: claims ran 2026-12-11 02:21:58Z-02:23:14Z, but at
2026-12-11 02:38:59Z still 0 of 24 rows carried a flipped mirror. Is
that absence a feeder failure, a normal batch that had not landed yet,
or an artifact of when the snapshot was taken — and what should a leader
do first at the next such snapshot? This study answers from
BRIEF-MIRROR timestamps across waves: the one measured wave in-tree
(fill8) against the fill24 censored window, with the seat-side clocks
that did not gate mirrors kept separate.

## Prior work read first (fleet first)

1. `studies/mirror-note-cadence-1210.md:110-135` (git29 fill17) — owns the
   only measured filing->mirror wave in-tree: fill8 filed
   2026-12-10 23:42:26Z, first BRIEF-MIRROR notes 23:52:51Z-23:52:53Z
   (625-627 s, spread 2 s over 8 rows, seats git11/14/22/28/30/35/37/49),
   claims censored at the cycle47 snapshot. This file does not re-derive
   that wave; it prices the fill24 censor window against it.
2. `studies/filing-claim-latency-1210.md:105-121,142-148` (git25 fill17) —
   owns the three-clocks split (mirror note, claim, first SEEN are three
   events) and the fill8 recount flip: READY recount at 23:52:45Z
   (+619 s) preceded the mirrors by 6-8 s, so a snapshot seconds earlier
   read "unmirrored, unclaimed" and seconds later "mirrored, unclaimed".
3. `studies/git5-mirror-sync-freshness-1210.md:60-72,86-88` — what a
   mirror is in-tree: not a note the seat writes, but the brief body
   fetched per attempt by `brief_rel` (`burst/supervisor.py:95-98`), with
   currency key `(id, newest FIX, brief_rel)` and a 2-try cap.
4. `studies/git25-mirror-lag-lessons-1210b.md:113-117,178-193` (git25) —
   lag by note family derived from constants, and the 654 min placement
   outage of 2026-12-10 00:14Z-11:08Z as the historical tail of this leg.
5. `tests/test_claimer_velocity_1210.py:251-257,350-355` (git25 fill23,
   landed `6faaba8`) — sibling allocation carrying this wave's clocks:
   22 claims in 76 s, git23/git26 filed 02:22:07Z/02:22:09Z still todo at
   02:43:20Z, and E7: 0/24 mirrors flipped by 02:38:59Z, >=945 s after
   the last claim. Cited here as the cross-check, not re-measured.
6. `tests/test_slice_note_efficacy_1210.py:206-215` (git24 fill23) —
   sibling allocation: fill24 slice notes at 02:36Z with mirrors absent
   and `brief_rel` unflipped at the 02:38Z cycle58 scan, and E10's rule
   that slice, pulse and mirror are three separate batched passes.
7. `burst/supervisor.py:31-33,95-98,101-105,382-388,461-465,485-487,502,518,537-538`
   — governing constants and the seat side of the mirror leg, re-read
   2026-12-11: `NAP_S=60`, `IDLE_S=1200`, `AGENT_S=3600`; the brief is
   fetched by `brief_rel` per attempt and an unreadable brief returns
   `nobrief`, resealing the row until its `brief_rel` changes; no
   `BRIEF-MIRROR` writer exists in-tree (grep 2026-12-11: the literal
   occurs only in studies/tests).
8. `.github/workflows/superleader_burst.yml:8,347` and
   `burst/supervisor.py:485` — the tree's own statement that the feeder
   is external: "burst_feeder dispatches one when the board has rows
   again". No in-tree feeder interval exists to quote.

**Gap, stated once:** prior work prices the mirror batch when it lands
(fill8) and the seat clocks around it. Nothing prices a wave whose
mirror batch has not landed by the snapshot clock: how old the filing
already is at that clock (under minute-label bounds), how far past the
one observed batch lag that is, and which explanations a whole-wave
0/24 does and does not support. The fill24 per-row mirror timestamps do
not exist yet at the snapshot — that absence is the datum, and it is
reported as censored, never filled in.

## Measured evidence

Derived arithmetic is labelled (D); it was computed with stdlib
`datetime` subtraction this session (2026-12-11) on the clocks quoted.
"Brief-supplied" means quoted in this row's fill23 brief or its named
sibling allocations; hub notes are not in this clone, so those
aggregates are not re-verifiable in-tree.

| # | Source (row id / seat / artifact) | Timestamp(s), 2026-12-11 UTC unless noted | Measure | Provenance |
|---|---|---|---|---|
| E1 | fill24 filing window (git45 allocation) | filed 02:21Z-02:25Z (minute labels) | filing-age bounds at the E3 snapshot: 780 s (from minute end 02:25:59Z) to 1079 s (from minute start 02:21:00Z) (D); if the labels are minute starts, 839-1079 s (D) | brief-supplied; per-row filing clocks quoted only for git23/git26 (E8) |
| E2 | fill24 claims (git45 + git25 allocations) | claims 02:21:58Z-02:23:14Z | 22 claims; span 76 s (D); mirror leg is not the claim leg (E9) | brief-supplied |
| E3 | fill24 mirror snapshot (git45 allocation; git25 E7) | snapshot 02:38:59Z | 0/24 BRIEF-MIRROR flipped; >=945 s after the last claim (D), 1021 s after the first claim (D) | brief-supplied |
| E4 | fill8 wave (`studies/mirror-note-cadence-1210.md:114`) | filed 2026-12-10 23:42:26Z; mirrors 23:52:51Z-23:52:53Z | 8/8 mirrored; filing->mirror 625-627 s per row; batch spread 2 s | in-tree study, brief-relayed there |
| E5 | fill8 recount flip (`studies/filing-claim-latency-1210.md:105,171-174`) | recount 2026-12-10 23:52:45Z; mirrors 23:52:51Z | mirrors landed 6-8 s after the recount (D): a snapshot seconds earlier flips the verdict for the whole wave | in-tree study, brief-relayed there |
| E6 | Excess of the fill24 censor window over the fill8 lag (D from E1/E3/E4) | snapshot 02:38:59Z | even the latest-filing bound (780 s) exceeds the fill8 maximum (627 s) by 153 s (D); the earliest bound (1079 s) exceeds it by 452 s (D); ratios 1.24x-1.72x (D), post-last-claim wait 945 s = 1.51x the fill8 lag (D) | derived from brief-supplied E1/E3 + in-tree E4 |
| E7 | fill24 slices (git24 allocation) | slices 02:36Z; scan 02:38Z (cycle58) | mirrors absent, `brief_rel` unflipped, SEEN 0 at scan; the slice->scan window is only ~120 s (D at minute labels) — censored, not negative, for the slice leg | brief-supplied (git24) |
| E8 | git23/git26 fill24 rows (git32 allocation via git25) | filed 02:22:07Z / 02:22:09Z; still todo, NO_NOTES at 02:43:20Z | ages at the E3 snapshot 1012 s / 1010 s (D): mid-window filings, not last-minute ones, are inside the 0/24 | brief-supplied (git32) |
| E9 | No in-tree mirror writer, this repo | read 2026-12-11 | `BRIEF-MIRROR` occurs only in studies/tests; the brief is fetched by `brief_rel` (`burst/supervisor.py:95-98,382`), unreadable returns `nobrief` and reseals on `brief_rel` change (`:386-388,537-538`); the feeder is external (`:485`; workflow `:8,347`) | in-tree code, read live |
| E10 | Seat-side clocks, this repo | constants read 2026-12-11 | idle pole `NAP_S=60` (`burst/supervisor.py:32,518`); `BURST_ON` re-read at most every 600 s (`:461-465`); busy remainder up to `AGENT_S=3600` (`:33`). Claims already ran (E2), so none of these gates the mirror leg | in-tree code |

The E6 excess is the study's central bound: under the reading most
favourable to "the batch was merely due", every fill24 row was already
older at the snapshot than the oldest fill8 row was when its mirror
landed — by at least 153 s (D). Under the earliest-filing reading the
excess is 452 s (D). Either way, "wait one more poll" is not the
explanation; the batch period itself had not fired inside a window
1.24x-1.72x (D) the only observed period.

## Sources

Reference date is the study date at the top of this file. In-tree rows
carry their study dates; external rows are predecessor-carried and
labelled as such, following `studies/mirror-note-cadence-1210.md:221-240`.

| # | Source | Date | Age class | Used for |
|---|---|---|---|---|
| S1 | Prior study (this repo): fill8 measured wave — 625-627 s lag, 2 s batch spread, censored claims | 2026-12-11 | tool (60d) | E4/E5: the sole observed batch period and its snapshot flip |
| S2 | Prior study (this repo): filing->claim distribution, three-clocks split, recount flip at +619 s | 2026-12-11 | tool (60d) | E5/E7: mirror, claim and SEEN are separate passes |
| S3 | Prior study (this repo): brief-mirror freshness — brief fetched by `brief_rel`, currency key, nobrief reseal | 2026-12-10 | tool (60d) | E9: what flips in-tree, and what only an external writer can flip |
| S4 | Prior study (this repo): mirror-lag lessons — per-family lag from constants, 654 min placement outage | 2026-12-10 | tool (60d) | Historical tail of the mirror leg; the seat clocks in E10 |
| S5 | This repo: supervisor constants, brief fetch, nobrief reseal, external-feeder statements | 2026-12-11 | tool (60d) | E9/E10: no in-tree writer; seat poles do not gate mirrors |
| S6 | Sibling landed study text (git25 fill23): fill24 claims and 0/24 mirrors at 02:38:59Z as its E7 | 2026-12-11 | tool (60d) | E2/E3 cross-check from an independent allocation |
| S7 | Sibling landed study text (git24 fill23): fill24 slices at 02:36Z, mirrors absent at the 02:38Z scan, three-passes rule | 2026-12-11 | tool (60d) | E7: slice, pulse and mirror are separate batched passes |
| S8 | GitHub Actions documentation: triggering a workflow (workflow_dispatch), via `studies/mirror-note-cadence-1210.md` Sources | 2026-12-10 | api (60d) | The external dispatch surface the feeder statements name; https://docs.github.com/en/actions/using-workflows/triggering-a-workflow |
| S9 | MDN Web Docs: HTTP caching — a stale copy is revalidated against the origin, via the mirror-lag predecessor's Sources | 2026-08-14 | method (2y) | Why a watcher re-reads live at the batch instead of trusting its last snapshot; https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Caching |

Sources inside thresholds: S1-S9 = 9 sources (identifiers:
`studies/mirror-note-cadence-1210.md:110-135`,
`studies/filing-claim-latency-1210.md:105-121,142-148`,
`studies/git5-mirror-sync-freshness-1210.md:60-72`,
`studies/git25-mirror-lag-lessons-1210b.md:113-117,178-193`,
`burst/supervisor.py:31-33,95-98,101-105,382-388,461-465,485-487,502,537-538`,
`tests/test_claimer_velocity_1210.py:251-257`,
`tests/test_slice_note_efficacy_1210.py:206-215`). Proven polling math
(mean P/2, worst P) is flagged in Finding 5 and excluded from that
count.

## Findings

1. **The absence is whole-wave, in one pass's shape.** At the snapshot
   0/24 rows had flipped (E3) — no partial batch, no stragglers. The
   only observed mirror wave arrived the opposite way: 8/8 rows inside
   a 2 s spread (E4). A whole-wave zero is the signature of a pass that
   had not run (or not yet landed on the board), not of 24 independent
   per-row events.
2. **The window had already outlasted the only observed batch lag.**
   Every fill24 row was 780-1079 s old at the snapshot (E1, D), against
   fill8's 625-627 s (E4) — an excess of 153-452 s under any reading of
   the minute labels (E6, D), and 1.24x-1.72x (D) the observed lag.
   Mid-window filings git23/git26 (E8) were 1010-1012 s old (D) and
   inside the same zero. This rules out the comfortable reading that
   the snapshot merely preceded a normal batch by seconds; the batch
   period, if one exists, is variable or longer than fill8's sample.
3. **Claims finishing proves nothing about mirrors.** The claim leg
   finished at 02:23:14Z (E2) while the mirror leg was still at zero
   945 s later (E3, D). Mirror, claim and SEEN are three separate
   passes (Prior work 2, 6); a fast claim wave must never be reported
   as "the wave is visible" (the three-clocks trap git25 named).
4. **There is no in-tree writer to blame or to poll harder.** No code in
   this repo writes a BRIEF-MIRROR note or flips `brief_rel` (E9); the
   tree states the feeder is external (`burst/supervisor.py:485`).
   The seat-side clocks that do exist — 60 s pole, 600 s burst gate,
   3600 s busy turn (E10) — gate claims, which already happened. The
   honest statement at the snapshot is therefore a censored lag
   (>780 s at minimum, D), not a failure verdict against an unknown
   external period.
5. **Snapshot phase can flip a verdict, but cannot carry this one
   alone.** Fill8's verdict flipped in the 6-8 s between recount and
   mirror batch (E5, D), so single-snapshot reads are fragile by
   construction — proven polling math (mean P/2, worst P) prices the
   watcher leg, not the batch. But fill24's minimum excess over the
   observed lag is 153 s (E6, D): a phase artifact explains at most the
   first seconds past due, after which "the pass had not run" (ranked
   hypothesis A) is doing the work. The ~120 s slice->scan window (E7)
   is censored and proves nothing either way about slices.
6. **The ingest gate is possible and untestable from here.** The lead
   feeder files rows only after its planner branch lands and its
   brief checks pass (`docs/next_rows/README.md:3-4`,
   `docs/MASTER_GOAL.md:44-50` — Prior work via git5/git25 studies), and
   `brief_rel` flips only externally (`burst/supervisor.py:502,537-538`).
   No fill24 planner-branch timing is in this clone, so this hypothesis
   stays ranked below the pass-timing reading it cannot yet beat — and
   it becomes the first check once the censor window passes a full
   second observed lag (recipe item 3).

## Ranked hypotheses (scored; winner first)

### Criteria (stated before scoring)

Each hypothesis scores 1-5 (5 = best here), weighted by what the fleet
needs at the snapshot clock: a whole-wave explanation that respects the
fill8 batch signature, separates the claim leg, and can be tested live
cheaply (C6). W1 Whole-wave explanation 0.35; W2 Fit to the fill8 batch
signature (one pass, 2 s spread) 0.25; W3 Separates the claim leg (22
claims done, 0 mirrors) 0.20; W4 Cheap live test at the next read
0.20.

| Criterion | Weight | What 5 means |
|---|---|---|
| W1 Whole-wave explanation | 0.35 | Explains 0/24 at once, not row by row |
| W2 Fill8 batch fit | 0.25 | Matches one-pass, seconds-spread arrival |
| W3 Claim-leg separation | 0.20 | Compatible with claims already done (E2/E3) |
| W4 Cheap live test | 0.20 | One live board read at a named clock decides it |

### Hypotheses scored

| Option | W1 0.35 | W2 0.25 | W3 0.20 | W4 0.20 | Weighted total |
|---|---|---|---|---|---|
| A. The external feeder pass had not run (or not landed board-side) by the 02:38:59Z snapshot — its period is variable and longer than fill8's single observed sample | 5 | 5 | 5 | 4 | **4.80** |
| B. Snapshot-phase artifact alone: a normal ~627 s batch, and the scan simply landed seconds before it | 3 | 4 | 4 | 5 | **3.85** |
| C. The ingest gate was not yet satisfied (planner branch / brief checks), so no pass was triggered for this wave | 4 | 3 | 4 | 3 | **3.55** |
| D. Seat-side gates (60 s pole, 600 s burst cache) delayed the mirrors | 1 | 2 | 1 | 5 | **2.05** |
| E. Per-row mirror-writer failures (24 independent misses) | 1 | 1 | 2 | 2 | **1.40** |

Rationale, tied to findings: A is the only option that explains a
whole-wave zero (F1) past the observed lag (F2) with the claim leg
already done (F3) and no in-tree writer to inspect (F4). B earns its
test score — one re-read decides it — but the 153 s minimum excess (F5)
means phase alone needs the pass to be both due and invisible, which is
A with a shorter fuse; it is therefore the first thing the re-read in
recipe item 1 checks, not the leading explanation. C is live but
untestable from this clone (F6): no planner timing exists here to score
it higher, and the seat-prefixed FILES defect measured in the scope
note shows ingest-side parsing can silently claim seat tokens instead
of paths — worth one named check (item 3), not the lead hypothesis.
D is ruled out as primary: the seats demonstrably polled and claimed
(E2/E10), and no seat clock writes mirrors (E9). E is rejected
outright: 24 independent failures landing exactly on one snapshot
contradicts the one-pass signature (E4) — whole-wave zeros come from
whole-wave passes.

### Winner — ranked recipe, do the first item first

1. **DO THIS FIRST — report the wave as censored at a named clock, then
   trigger on the first mirror.** Write the expectation as "0/24
   mirrored at 2026-12-11 02:38:59Z; lag >780 s (D, filing-age bound),
   >945 s after the last claim (D)" — never "mirrors broken", never a
   bare 0/24. Then watch cheaply (the 60 s pole is ample, E10) for the
   first BRIEF-MIRROR of the wave and snapshot the whole board once,
   immediately: the fill8 signature says the rest of the wave lands
   within seconds of the first (E4, 2 s spread). If that first mirror
   appears within one poll of the re-read, B was the story; the
   snapshot still records which hypothesis the live read proved.
2. **Log the triple per row from now on.** `(filed_at, mirror_at,
   claimed_at, brief_rel_at)` per row, keeping `at` in `notes_of`
   (`burst/supervisor.py:101-105`) — without it every future wave is
   again a brief-relayed aggregate and a censored guess. This is the
   same first step the mirror-cadence predecessor named; fill24 is its
   second data point, still unlogged.
3. **Escalate to the ingest gate only after a full second observed lag
   of silence.** If a later named snapshot still reads 0/24 at more
   than 2x627 s (D from the sole observed lag, n=1 wave — labelled as
   such, never as a measured period) past the earliest filing, check
   in order: planner branch landed, brief lint clean, `brief_rel`
   actually flipped hub-side. Until then, re-filing or re-dispatching
   seats burns turns against a pass that has not run (F4/F6).
4. **Never read claims or slices as mirrors.** 22 claims in 76 s (E2)
   and leader slices at 02:36Z (E7) both preceded any mirror. Report
   the three clocks separately (Prior work 2, 6); a mirror claim needs
   its own clock stamped.
5. **Keep seat clocks out of mirror accounting.** Do not cut `NAP_S`
   or re-read `BURST_ON` to "speed up" mirrors (E10): those poles price
   claims, and the batch term (E6) is an order of magnitude above them.

### First executable step (follow-up builder row, for item 2)

Create `tests/test_fill24_mirror_cadence_gaps.py` (red first): a fake
board + fake clock with the fill8 fixtures (filed
2026-12-10T23:42:26Z, mirrors 23:52:51Z/23:52:53Z, brief-relayed and
labelled in the test) and a fill24-shaped censored wave (filed
2026-12-11 02:21Z-02:25Z, claims done, 0 mirrors at 02:38:59Z),
asserting the reducer reports filing->mirror 625-627 s for fill8,
reports the fill24 wave censored with its filing-age bounds
780-1079 s (D) instead of 0 or a bare lag, and snapshots a wave exactly
once within seconds of its first mirror. Then land the reducer per
Prior work 1 (`superleader/fleet_aging.py` first-note reducer +
`burst/supervisor.py:101-105` keeps `at`).
Check: `python3 -m pytest tests/test_fill24_mirror_cadence_gaps.py -q`
green, then the full suite. No production code is changed by this study
row.

## Risks and open questions

- E1-E3 and E7-E8 are brief-supplied aggregates; if the hub's own
  timestamps differ, the bounds (D) shift but the whole-wave reading
  (F1), the excess-over-lag bound (F2), and the no-in-tree-writer fact
  (F4) do not. Item 2 exists to retire this risk.
- The fill8 lag is n=1 wave (8 rows, 1 pass). Every ratio to it (E6) is
  a bound against a single sample, not a period estimate; recipe item 3
  labels its 2x627 s escalation threshold accordingly.
- Whether the fill24 batch landed minutes after the 02:38:59Z snapshot
  is not in this clone; hypotheses A and B are separated only by that
  later live read, which is why item 1 makes the re-read — not a
  verdict — the first action.
- The seat-prefixed FILES parsing defect (scope note) is measured on
  this brief; whether it also gated any fill24 sibling row's ingest (C)
  is not measurable here and is not claimed.

## Row handoff note

- Prior work reused: mirror-note-cadence (fill8 measured wave, batch
  signature), filing-claim-latency (three clocks, recount flip),
  git5 freshness (mirror definition), git25 lag lessons (family lag,
  incidents). Sibling allocations git25 (claimer velocity E7), git24
  (slice efficacy E4/E10) and git32 (todo remainder) hold the adjacent
  legs; cited as sources/boundaries, not re-studied.
- Gap researched: the fill24 mirror censor window — filing-age bounds
  780-1079 s (D) at the 02:38:59Z snapshot against the fill8 lag
  625-627 s, excess 153-452 s (D), ranked hypotheses A-E with the
  feeder-pass-not-yet-run reading first (4.80).
- First executable builder step (follow-up row):
  `tests/test_fill24_mirror_cadence_gaps.py` red, then the first-note
  reducer; see recipe item 2.
- Only file changed by this round: `tests/test_fill24_mirror_absence_1210.py`
  (READY-PATCH; the lead writes the embedded text to
  `studies/fill24-mirror-absence-1210.md`, then removes the xfail mark on
  `test_landed_study_file_matches_embedded_text`). The pre-existing harness
  edit to `opencode.json` in this worktree is not this row's change and is
  not committed.

## FILES

- studies/fill24-mirror-absence-1210.md (new)

## Check line

CHECK (brief, per-seat git45): `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/fill24-mirror-absence-1210.md`
CHECK (freshness): `python3 tools/study_freshness_check.py studies/fill24-mirror-absence-1210.md` (must exit 0)
CHECK (suite): `python3 -m pytest -q` (full suite green; round 2 adds this test file only)

## READY

READY burst/t_26121102462067bbfa (branch burst/t_26121102462067bbfa; the row note
at push carries the pushed head sha and the CHECK output, per done-when 3)
'''
# --- END studies/fill24-mirror-absence-1210.md (READY-PATCH) ---

DATE_RE = re.compile(r"20(?:24|25|26)-\d{2}-\d{2}")
REF = date(2026, 12, 11)


def _dated_lines(text):
    return [ln for ln in text.splitlines() if DATE_RE.search(ln)]


def _span(a, b):
    fmt = "%Y-%m-%dT%H:%M:%SZ"
    return (datetime.strptime(a, fmt) - datetime.strptime(b, fmt)).total_seconds()


def test_study_nonempty_and_at_least_five_dated_lines():
    assert STUDY_TEXT.strip()
    assert len(_dated_lines(STUDY_TEXT)) >= 5


def test_sources_at_least_five_in_threshold():
    assert "## Sources" in STUDY_TEXT
    section = STUDY_TEXT.split("## Sources", 1)[1].split("## Findings", 1)[0]
    rows = []
    for ln in section.splitlines():
        m = re.match(r"\| S\d+ \| .* \| (20\d\d-\d\d-\d\d) \| (\w+)", ln)
        if m:
            rows.append((ln, date.fromisoformat(m.group(1)), m.group(2)))
    assert len(rows) >= 5, rows
    for ln, d, cat in rows:
        if cat == "method":
            assert d >= date(2024, 12, 11), (ln, d)
        else:
            assert (REF - d).days <= 60, (ln, d)
            assert d <= REF, (ln, d)


def test_study_note_five_parts_present():
    for part in ("ASKS:", "BEST:", "DATA:", "PLAN:", "DONE-10/10:"):
        assert part in STUDY_TEXT, part


def test_evidence_table_e1_e10_and_snapshot_clocks():
    for label in ("E1", "E2", "E3", "E4", "E5", "E6", "E7", "E8", "E9", "E10"):
        assert "| " + label + " |" in STUDY_TEXT, label
    assert "t_26121102462067bbfa" in STUDY_TEXT
    for clock in ("02:21:58Z", "02:23:14Z", "02:38:59Z", "02:22:07Z",
                  "02:22:09Z", "02:43:20Z", "23:52:51Z", "23:42:26Z",
                  "02:36Z"):
        assert clock in STUDY_TEXT, clock
    assert "git23" in STUDY_TEXT and "git26" in STUDY_TEXT
    assert "0/24" in STUDY_TEXT and "censored" in STUDY_TEXT


def test_fill24_window_arithmetic_recomputed():
    assert _span("2026-12-11T02:23:14Z", "2026-12-11T02:21:58Z") == 76
    assert _span("2026-12-11T02:38:59Z", "2026-12-11T02:23:14Z") == 945
    assert _span("2026-12-11T02:38:59Z", "2026-12-11T02:21:58Z") == 1021
    assert _span("2026-12-11T02:38:59Z", "2026-12-11T02:25:59Z") == 780
    assert _span("2026-12-11T02:38:59Z", "2026-12-11T02:21:00Z") == 1079
    assert _span("2026-12-11T02:38:59Z", "2026-12-11T02:22:07Z") == 1012
    assert _span("2026-12-11T02:38:59Z", "2026-12-11T02:22:09Z") == 1010
    assert "780-1079 s" in STUDY_TEXT and "945 s" in STUDY_TEXT


def test_excess_over_fill8_lag_recomputed():
    assert _span("2026-12-10T23:52:51Z", "2026-12-10T23:42:26Z") == 625
    assert _span("2026-12-10T23:52:53Z", "2026-12-10T23:42:26Z") == 627
    assert _span("2026-12-10T23:52:51Z", "2026-12-10T23:52:45Z") == 6
    assert 780 - 627 == 153 and 1079 - 627 == 452
    assert "153 s" in STUDY_TEXT and "452 s" in STUDY_TEXT
    assert "%.2f" % (780 / 627) == "1.24"
    assert "%.2f" % (945 / 627) == "1.51"
    assert "%.2f" % (1079 / 627) == "1.72"
    assert "1.24x" in STUDY_TEXT and "1.51x" in STUDY_TEXT


def test_ranked_hypotheses_totals_and_winner():
    options = {"A": ((5, 5, 5, 4), "4.80"), "B": ((3, 4, 4, 5), "3.85"),
               "C": ((4, 3, 4, 3), "3.55"), "D": ((1, 2, 1, 5), "2.05"),
               "E": ((1, 1, 2, 2), "1.40")}
    weights = (0.35, 0.25, 0.20, 0.20)
    for scores, want in options.values():
        assert "%.2f" % sum(s * w for s, w in zip(scores, weights)) == want
        assert "**" + want + "**" in STUDY_TEXT, want
    assert "DO THIS FIRST" in STUDY_TEXT
    idx = {k: STUDY_TEXT.index("| " + k + ".") for k in "ABCDE"}
    assert idx["A"] < idx["B"] < idx["C"] < idx["D"] < idx["E"]


def test_first_step_names_file_and_check():
    assert "tests/test_fill24_mirror_cadence_gaps.py" in STUDY_TEXT
    assert "python3 -m pytest tests/test_fill24_mirror_cadence_gaps.py -q" in STUDY_TEXT


def test_files_of_seat_prefix_root_cause():
    arrow = "## FILES\n- git45 -> studies/fill24-mirror-absence-1210.md\n"
    assert files_of(arrow) == ["git45"]
    colon = "## FILES\n- git45: studies/fill24-mirror-absence-1210.md\n"
    assert files_of(colon) == ["git45"]
    prose = "## FILES\nOne file per seat as allocated above.\n"
    assert files_of(prose) == ["One"]
    plain = "## FILES\n- studies/fill24-mirror-absence-1210.md (new)\n"
    assert files_of(plain) == ["studies/fill24-mirror-absence-1210.md"]
    assert files_of("## CHANGE ONLY\nstudies/fill24-mirror-absence-1210.md\n") == []


def test_scope_note_answers_round2_fix():
    assert "burst_lander round 2" in STUDY_TEXT
    assert "READY-PATCH" in STUDY_TEXT
    assert "__file__" not in STUDY_TEXT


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
