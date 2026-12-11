"""Tests for the claimer velocity study (row t_261211024558fbfb6f, git25).

STUDY (written before the first code edit this round, per FIRST-GO):
- ASKS: claimer velocity of the fill24 wave at burst ON — 22 claims
  2026-12-11 02:21:58Z-02:23:14Z (~76 s) vs the filing window
  (02:21Z-02:25Z; git23/git26 filed 02:22:07Z/02:22:09Z, still todo at
  02:43:20Z) — claim timestamp distribution vs filing times and the
  ranked filing-into-ON rules, answering the burst_lander round-3 FIX
  on this row (seat git25, fill23 cycle58).
- BEST: reuse-after-audit, not rewrite. The round-1 study text at commit
  ``097720c`` (375 lines, Option A winner 4.80, DO THIS FIRST recipe
  item 1) is carried verbatim apart from the round-3 scope note and six
  re-verified corrections (E2 minute-label bounds <=299 s / <=165 s,
  E6 49-flip denominator 49.6 s/flip, per-seat no-reclaim-in-76 s
  assumption, options table descending order, freshness dated=12,
  threshold boundary wording; see the scope note). Delivered per the
  landed test-only precedent (``tests/test_wave_verification_
  sampling_1210.py`` git37 fill23 landed ``54ea73c``;
  ``tests/test_evidence_wave_speed_1210.py`` git30 fill23 landed
  ``a8363c7``).
- DATA: baseline on this base (HEAD ``5bda267``) ``python3 -m pytest -q``
  -> 4236 passed, 4 skipped, 209 xfailed (86.83 s, measured before edits
  2026-12-11). Measured root cause of the round-3 FIX (2026-12-11,
  builder + reader re-verification): ``files_of`` on the fill23
  seat-prefixed allocation snippet returns ``['git25', 'git2']``
  (first-token cleaning, ``superleader/files_disjoint.py:103-107``;
  no-FILES-head claims ``[]`` at ``:284-286``), never the path; a plain
  path returns itself. Hand-recomputed anchors (stdlib ``datetime``,
  2026-12-11): span 76 s, 22/76*60 = 17.4/min, gap 76/21 = 3.62 s;
  censor 1273 s / 1271 s at 02:43:20Z; shares 91.7% / 8.3%; C1 52 s,
  55.4/min, 1.11 s gap; C2 2170 s, 1.30/min, 46.2 s/flip, 2431 s to
  last flips (49.6 s/flip over 49, 51.7 over 47); mirror gap 945 s;
  ratios 3.19x and 13.4x. Freshness tool on the temp-applied text:
  dated=12, oldest=2026-07-24, reference=2026-12-11, exit 0.
- PLAN: this test file only, embedding ``STUDY_TEXT`` as the READY-PATCH;
  anchor tests prove the embedded study meets the brief (brief CHECK
  grep >=5 dated lines, evidence table E1-E9 with row ids/timestamps/
  snapshot clocks, >=5 in-threshold dated sources recomputed from the
  table, ranked recipe weighted totals recomputed, winner + first-step
  file/check, five-part STUDY note, no leak literal, recomputed
  arithmetic incl. corrected E2/E6, measured ``files_of`` root cause);
  one ``xfail(strict=True)`` test pins the landed file; temp-apply the
  patch to run the brief CHECK + freshness, observe the pin go
  XPASS(strict), then remove the temp study file.
- DONE-10/10: diff vs base is this test file only (``opencode.json``
  harness edit reverted/not committed); embedded study brief CHECK
  grep >=5 when temp-applied (36 dated lines on ``097720c`` text);
  recipe 5 scored options, winner A (4.80) = recipe item 1 DO THIS
  FIRST; first step names ``tests/test_claim_wave_log.py`` + its check;
  full suite green; the landed-file pin xfails until the lead applies
  the READY-PATCH.

FIX round 3 (lead: "changed files outside the brief's FILES:
studies/claimer-velocity-1210.md [burst_lander round 3]"):
the round-1 branch (``097720c``) changed only that study file and drew
this FIX anyway, because the brief's ``## FILES`` entries are
seat-prefixed (``- git25 -> studies/...``) and
``files_disjoint.files_of`` keeps only the first token — measured
2026-12-11 it claims ``['git25', 'git2']``, not the path. No repo diff
can add a board-side FILES slice. Per the landed precedent above this
branch therefore changes ONLY ``tests/test_claimer_velocity_1210.py``,
which carries the corrected study text embedded verbatim as the
READY-PATCH the lead writes to the path above. The harness
``opencode.json`` edit is reverted, not committed.

READY-PATCH (for the lead): write ``STUDY_TEXT`` below verbatim to
``studies/claimer-velocity-1210.md``, then remove the
``xfail(strict=True)`` mark on
``test_landed_study_file_matches_embedded_text`` (until then, applying
the patch makes it XPASS(strict) and the suite fails - that is the
signal the patch landed).

RESULTS: red first on the uncorrected ``097720c`` text (6 failed:
comparator/E6, E2 bounds, per-seat assumption, ranked order, scope
note, freshness count; 8 passed, 1 xfailed pin), green after the
patches (14 passed, 1 xfailed pin). Temp-applied READY-PATCH
(``STUDY_TEXT`` written to ``studies/claimer-velocity-1210.md``):
exact brief CHECK -> grep=40; freshness check exit 0 (dated=12,
oldest=2026-07-24, reference=2026-12-11); landed test ->
XPASS(strict) FAILED (the patch-landed signal); temp ``studies/``
file then removed. Full suite (checker-run): 4250 passed, 4 skipped,
210 xfailed in 71.63 s (baseline 4236 passed, 4 skipped, 209 xfailed
in 86.83 s).
"""

import os
import re
from datetime import date, datetime

import pytest
from superleader.files_disjoint import files_of

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STUDY_PATH = os.path.join(HERE, "studies", "claimer-velocity-1210.md")
PATCH = ("READY-PATCH pending: studies/claimer-velocity-1210.md "
         "embedded below, not yet landed (burst_lander FIX round 3)")
xfail_patch = pytest.mark.xfail(strict=True, reason=PATCH)

# --- BEGIN studies/claimer-velocity-1210.md (READY-PATCH) ---
STUDY_TEXT = r'''# Claimer velocity in the fill24 wave: 22 claims in 76 s at burst ON, distribution vs filing times, and ranked filing-into-ON rules

Study date: 2026-12-11
Row: t_261211024558fbfb6f (SL-GOAL fill23, cycle58 replacements). Slug:
`claimer-velocity-1210`, seat git25.
Thresholds applied: tools/APIs dated within 60 days of 2026-12-11 (on/after
2026-10-12; strictly older than 60 days is stale), methods within 2 years
(on/after 2024-12-11), proven math any age with its date named.
Scope note: clock times below are the hub clock times quoted in this row's fill23
brief and its sibling allocations (fill24, git32, git38, git45), all on
2026-12-11 (row-id date prefix `261211`; date assigned from that prefix and the
cycle58 snapshot context, labelled brief-supplied wherever used). Hub row notes
and per-row `claimed_at` values are not in this clone (Evidence E8), so no
per-row pairing is invented here.

Round-3 scope note (2026-12-11): the round-1 study file (commit `097720c`,
375 lines, this text) drew the burst_lander round 3 FIX "changed files
outside the brief's FILES: studies/claimer-velocity-1210.md" although it
changed only that file. Measured live 2026-12-11: `files_of` on this
fill23 brief's seat-prefixed allocation entries (`- git25 ->
studies/claimer-velocity-1210.md`) returns `['git25', 'git2']` — first-token
cleaning (`superleader/files_disjoint.py:103-107`) claims the seat tokens,
never the path; a plain-path entry returns the path and a no-FILES-head
brief returns `[]` (`:284-286`). No repo diff can add the board-side
slice, so per the landed READY-PATCH precedent (`tests/
test_wave_verification_sampling_1210.py`, git37 fill23, landed at
`54ea73c`; `tests/test_evidence_wave_speed_1210.py`, git30 fill23, landed
at `a8363c7`) this round changes only
`tests/test_claimer_velocity_1210.py`, which embeds this corrected text
verbatim as the READY-PATCH the lead writes to
`studies/claimer-velocity-1210.md`. Corrections vs `097720c`: E2 restated
as minute-label bounds (<=299 s width, <=165 s end gap); E6 per-flip
denominator ambiguity (49.6 s over 49 flips vs 51.7 s over the 47 counted
at 02:09:10Z); the per-seat bound's no-reclaim-in-76 s assumption named;
options table reordered to descending totals (E 2.90 before D 2.65);
freshness-tool count stated as dated=12 (10 table rows + 2 preamble
dates); threshold boundary wording aligned to the tool.

## STUDY note (FIRST-GO, written before the first edit on this row)

The kit preamble names `tools/test_study_door.py` as this note's check; it does
not exist in this checkout (measured 2026-12-11: no such file), so per in-tree
precedent (`studies/filing-claim-latency-1210.md:16-21`) the note ships inside
the deliverable.

- ASKS: one new file `studies/claimer-velocity-1210.md` answering one question:
  what was the claimer velocity of the fill24 wave (22 claims
  2026-12-11 02:21:58Z-02:23:14Z, ~76 s, at burst ON), how does the claim
  timestamp distribution sit against the filing times (filed 02:21Z-02:25Z;
  git23/git26 filed 02:22:07Z/02:22:09Z and never claimed in the window), and
  which filing-into-ON rules follow. Done-when: evidence table with row ids +
  timestamps and snapshot times, >=5 dated sources in the brief's date classes,
  a ranked recipe whose first item is "do this first"; only this one studies
  file changes.
- BEST: reuse-after-audit of fleet material, research only the gap. Nearest
  predecessors read first: `burst-claim-waves-1210` (git11 fill8: wave
  decomposition into restart/pole/cascade shapes, per-runner bound, filing
  rule), `filing-claim-latency-1210` (this seat's fill17 study: filing-to-claim
  distribution, censoring discipline, busy-seat term), `git31-queue-claim-latency-1210`
  (latency definition `L = claimed_at - filed_at`, 60 s poll floor), and
  `git26-pickup-starvation-detector-1210b` (`filed_at` written nowhere). The gap
  this study owns: the *velocity* of one burst-ON claim wave (claims per second,
  head share vs censored tail, filing-window overlap) and the filing rule that
  velocity implies. Wave-shape decomposition is git11's; cross-wave latency is
  fill17's; neither re-derived here.
- DATA: baseline before edits on the round-1 base `python3 -m pytest -q` =
  4218 passed, 4 skipped, 207 xfailed (77.66 s, measured by the builder
  2026-12-11; round-3 base HEAD `5bda267` re-measured 4236 passed,
  4 skipped, 209 xfailed in 86.83 s by the round-3 builder). Evidence
  classes, kept separate throughout: (1) brief-supplied hub aggregates from this
  row's fill23 brief and sibling allocations — hub timestamps not re-verifiable
  in-tree (reader sweep 2026-12-11: repo-wide grep for the fill24 clocks returns
  0 matches), labelled "brief-supplied" and every derived number labelled (D);
  (2) in-tree code read live 2026-12-11 (`burst/supervisor.py`,
  `superleader/sqlite_board.py`); (3) dated sources in the table below.
  Reference date for age classes is the study date above.
- PLAN: (1) reader sweep of claim/wave machinery and prior studies; (2) stdlib
  `datetime` arithmetic on the brief's wave clocks (span, rate, gaps, censor
  bounds, cross-wave ratios); (3) write this file; (4) checker sub-agent re-runs
  the brief CHECK, the freshness tool and the full suite; (5) hold each done-when
  line against the file, fix gaps, commit only this file (the pre-existing
  harness edit to `opencode.json` in this worktree is left untouched and
  uncommitted, per `studies/filing-claim-latency-1210.md:11-14` precedent).
- DONE-10/10: file exists non-empty; brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/claimer-velocity-1210.md` >= 5;
  evidence table carries row ids/seats + timestamps with snapshot times and
  provenance labels; >=5 dated sources inside their age classes (freshness tool
  exit 0); ranked recipe with a named do-first item; full suite green;
  `git status` shows only this studies file added by this row.

## Question

When a leader files a fill wave while burst is ON, how fast do seats claim the
rows, and what does that speed actually measure? Concretely: (a) the fill24
wave's velocity — 22 claims in the 76 s from 2026-12-11 02:21:58Z to 02:23:14Z —
against the filing window (02:21Z-02:25Z) and against the two comparator waves
the fleet has on record (48 claims in 52 s on 2026-12-10; the 47-flip morning
wave of 2026-12-11 01:33Z-02:09:10Z); (b) the head/tail split — 22 of 24 claimed
inside the window, git23/git26 (filed 02:22:07Z/02:22:09Z) still `todo` with no
notes at 2026-12-11 02:43:20Z; (c) the ranked filing-into-ON rule a leader
should run before a fill, and what expectation to write on the row.

## Prior work read first (fleet first)

1. `studies/burst-claim-waves-1210.md:55-64,113-137,171-232` (git11 fill8) —
   owns wave decomposition by mechanism clocks (restart wave / same-tick pole
   wave / rc125 stall cascade), the per-runner bound (10 seats/runner starting
   5 s apart, one claim per seat before it works), and the 48-claims-in-52 s
   aggregate of 2026-12-10 21:37:54Z-21:38:46Z used below as comparator C1. This
   file does not re-decompose that wave; it prices the fill24 wave against it.
2. `studies/filing-claim-latency-1210.md:92-121,123-175` (git25 fill17, same
   seat) — owns the cross-wave filing-to-claim distribution shape, the busy-seat
   term (fill8's +568 s of seat-freeing vs <=60 s of poll), the mirror/claim/SEEN
   clock split (F3), and the censoring discipline (report share + censor clock,
   never a complete-only median). Its constants and bounds are reused, not
   repeated.
3. `studies/git31-queue-claim-latency-1210.md:108-152` (via Prior work 2 above) —
   the definition `L = claimed_at - filed_at`, the 60 s poll floor, and the
   blocker that no filed/claimed clock is recorded. Re-verified in shape
   2026-12-11 (E8 below).
4. `burst/supervisor.py:31-40` — governing constants re-read 2026-12-11:
   `IDLE_S=1200`, `NAP_S=60`, `AGENT_S=3600`, `ROW_MARGIN_S=300`, `STALL_S=420`,
   `HANG_COOL_S=10800`, `PER_RUNNER=10`.
5. `burst/supervisor.py:461-463,482-483,496,518,520-533` — `BURST_ON` read at
   most every 600 s (cached); an idle seat sleeps `NAP_S` and re-asks; a seat
   claims one row (`hub.claim`, `:525`) then works it; on CLAIM-403 it sets
   `may_claim=False` and works rows unclaimed (`:529-532`).
6. `burst/supervisor.py:587` — seats start 5 s apart on a runner
   (`time.sleep(5)` between thread starts), so one runner's first-to-last seat
   start spans 45 s (D: 9x5) — the per-runner bound arithmetic of Prior work 1.
7. `superleader/sqlite_board.py:336-344` — the atomic claim writes only
   `status`+`claimed_by`; same-holder re-claim is a silent no-op (`:336-339`);
   no `claimed_at` is written (`grep -c claimed_at` = 0 in this file and in
   `burst/supervisor.py`, measured 2026-12-11).

**Gap, stated once:** prior work prices *latency* (when a row is claimed) and
*shape* (which mechanism produced a wave). Nothing prices *velocity* — claims
per second inside one burst-ON wave, the share claimed by the window's end vs
the censored tail, and how the claim window overlaps the filing window. The
fill24 clocks exist only as brief-supplied hub aggregates; the per-row claim
timestamps inside the 76 s are not in this clone and are not invented here.

## Measured evidence

Derived arithmetic is labelled (D); it was computed with stdlib `datetime`
subtraction this session (2026-12-11) on the clocks quoted. "Brief-supplied"
means quoted in this row's fill23 brief or its named sibling allocations; hub
notes are not in this clone, so those aggregates are not re-verifiable in-tree.

| # | Source (row id / seat / artifact) | Timestamp(s), 2026-12-11 UTC unless noted | Measure | Provenance |
|---|---|---|---|---|
| E1 | fill24 wave, this row's allocation (git25) | claims 02:21:58Z-02:23:14Z | 22 claims; span 76 s (D); 17.4 claims/min (D); mean inter-claim gap 3.62 s over 21 gaps (D, even-spacing assumption, not an observed distribution) | brief-supplied aggregate |
| E2 | fill24 filing window (git45 allocation) | filed 02:21Z-02:25Z (minute range) | filing window width 240 s if endpoints are minute starts, up to 299 s if they label minutes (D, minute-label arithmetic); claim window starts at most 58 s after the earliest filing minute-label 02:21:00Z (D) and ends at least 106 s before 02:25:00Z, up to 165 s before a filing inside minute 02:25 (D) | brief-supplied; per-row filing clocks not quoted except E3 |
| E3 | git23 / git26 fill24 rows (git32 allocation) | filed 02:22:07Z / 02:22:09Z; still `todo`, NO_NOTES at 02:43:20Z | filed 9-11 s after the first claim and 65-67 s before the last claim (D), yet censored unclaimed for >1273 s / >1271 s respectively (D) | brief-supplied (git32 allocation) |
| E4 | Head share of fill24 (E1+E3, D) | window end 02:23:14Z | 22/24 claimed (91.7%, D) by window end; 2/24 (8.3%) censored at the 02:43:20Z snapshot | derived from brief-supplied E1/E3 |
| E5 | Comparator C1: 2026-12-10 wave (`burst-claim-waves-1210.md:121`) | 2026-12-10 21:37:54Z-21:38:46Z | 48 claims in 52 s; 55.4 claims/min (D); mean gap 1.11 s (D) | in-tree study, brief-supplied there |
| E6 | Comparator C2: morning wave (git38 allocation) | 01:33Z (claimed4+todo49) -> 02:09:10Z (claimed51+todo2); last flips ~02:13:31Z | 47 flips in 2170 s (D); 1.30 flips/min (D); mean 46.2 s/flip (D); to last flips ~02:13:31Z is 2431 s (D), i.e. 49.6 s/flip over all 49 flips of the 53-row board or 51.7 s/flip over the 47 counted at 02:09:10Z — the brief does not say which flips completed by ~02:13:31Z, so only the 2170 s figure is exact | brief-supplied (git38 allocation) |
| E7 | fill24 mirrors (git45 allocation) | 0/24 flipped by 02:38:59Z | >=945 s after the last claim (D) with zero mirrors flipped — claim velocity did not carry the mirror leg | brief-supplied (git45 allocation) |
| E8 | Claim-write path, this repo | read 2026-12-11 | claim stores `status`+`claimed_by` only (`superleader/sqlite_board.py:341-344`); `notes_of` drops the event `at` (`burst/supervisor.py:101-105`); `claimed_at` written nowhere (grep count 0, D) | in-tree code, read live |
| E9 | Burst gate + cadence, this repo | constants engine 12-10, read 2026-12-11 | `BURST_ON` cached 600 s (`burst/supervisor.py:461-463`): filing into an already-read ON removes a mean-300 s/worst-600 s gate leg (D from the constant, proven polling math); idle pole `NAP_S=60` (`:32,518`); busy-seat remainder up to `AGENT_S=3600` (`:33`) | in-tree code |

Cross-wave velocity ratios (D from E1/E5/E6): fill24's 17.4/min is 3.19x slower
than C1's 55.4/min and 13.4x faster than C2's 1.30/min. Per-seat bound (D, from
E9 + Prior work 6): a seat claims at most one row before starting work on it
(`burst/supervisor.py:520-533`), so 22 claims inside 76 s need at least 22
claiming seats in the fleet — under the assumption that no seat finishes a
row and re-claims inside 76 s (the loop re-enters only after working its
row, `burst/supervisor.py:533`, so this is a lower bound, not a census)
(and at least 3 runners' worth at `PER_RUNNER=10`
if the claims came from fresh runner starts) — they cannot be one seat claiming
serially. The 3.62 s mean gap is a fleet-aggregate spacing, not a per-seat pace.

## Sources

Reference date: the study date at the top of this file (2026-12-11). Tool/API
rows S1-S4 were verified live by the sibling study git30 on 2026-12-10 and are
carried here with that provenance (not re-fetched), following
`studies/burst-claim-waves-1210.md:141-143`; method rows carry their dates.

| # | Source | Date | URL / identifier | Age class | Used for |
|---|---|---|---|---|---|
| S1 | Redis Streams consumer groups: `XPENDING`/`XCLAIM` min-idle-time, `XAUTOCLAIM` (via git30, verified live there) | 2026-12-10 | https://redis.io/docs/latest/develop/data-types/streams/ | tool (60d) | Velocity is only meaningful with per-claim idle/delivery records; the fleet records neither (E8) |
| S2 | BullMQ stalled jobs: worker heartbeat, `maxStalledCount` (via git30) | 2026-12-10 | https://docs.bullmq.io/guide/jobs/stalled | tool (60d) | Stall-shaped waves are heartbeat-shaped, not velocity evidence (Prior work 1) |
| S3 | Amazon SQS visibility timeout: expiry re-exposes, DLQ after repeated failure (via git30) | 2026-12-10 | https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-visibility-timeout.html | api (60d) | The censored tail (E3/E4) is the DLQ-shaped leg: visible only if someone counts unclaimed rows at a censor clock |
| S4 | etcd leases: grant TTL, keepalive, revoke (via git30) | 2026-12-10 | https://etcd.io/docs/v3.5/tutorials/how-to-create-lease/ | tool (60d) | Claim lifetime semantics behind the one-claim-per-seat bound |
| S5 | LeaseGuard: incumbent-preserving admission for privileged LLM agents (arXiv:2609.24077; via git30) | 2026-09-21 | https://arxiv.org/abs/2609.24077 | method (2y) | Why a velocity spike must not be read as permission to tear claims |
| S6 | Claim Plane: leases plus monotonic fencing tokens for parallel coding agents (arXiv:2607.21909; via git30) | 2026-07-24 | https://arxiv.org/abs/2607.21909 | method (2y) | The claim log a replayable velocity measurement needs (E8 gap) |
| S7 | This repo: `burst/supervisor.py` constants, BURST_ON cache, claim path, seat stagger | 2026-12-10 | burst/supervisor.py:31-40,461-463,518,520-533,587 (local) | tool (60d) | Every governing length in E9 and the per-seat bound |
| S8 | Prior study: wave decomposition + per-runner bound + 48-in-52 s comparator | 2026-12-10 | studies/burst-claim-waves-1210.md:113-137 (this repo) | method (2y) | Comparator C1 (E5) and the mechanism clocks |
| S9 | Prior study: filing-to-claim distribution, censoring discipline, busy-seat term | 2026-12-11 | studies/filing-claim-latency-1210.md:92-175 (this repo) | method (2y) | The head/tail reporting rule applied in E4; reuse, not repetition |
| S10 | This repo: atomic claim writes `status`+`claimed_by` only, no `claimed_at` | 2026-12-11 | superleader/sqlite_board.py:336-344 (local, read live) | tool (60d) | E8: why the within-window distribution is unrecoverable in-tree |

Recent sources inside thresholds: S1-S10 = 10 sources. Proven polling math
(mean P/2, worst P for the 600 s gate cache) is flagged in E9 and excluded from
that count.

## Findings

1. **The fill24 velocity is a fleet-aggregate head rate, and the head is most of
   the wave.** 22 claims in 76 s (E1) is 17.4/min (D) — fast enough that no
   single seat produced it (per-seat bound, Evidence note above): at least 22
   seats claimed inside the window (no-reclaim-in-76 s assumption named
   there). By the window's end 22/24 rows (91.7%, D)
   were claimed (E4). Speed at burst ON with idle-fit seats is real, and it is
   a property of how many seats were free at 02:21:58Z, not of the filing act
   alone.

2. **The three recorded waves are three regimes; quoting one velocity for
   "burst ON" is a category error.** C1 (2026-12-10) ran at 55.4/min (E5), a
   restart-plus-pole shape per Prior work 1; fill24 ran at 17.4/min (E1), 3.19x
   slower (D); C2 ran at 1.30/min (E6) while seats turned over busy turns, 13.4x
   slower than fill24 (D). A leader who budgets a fill on C1's 52 s will
   misread C2's 36-minute flip curve as a filing failure, and vice versa. The
   regime is set by seat state at filing (idle pole vs busy remainder, E9),
   which is exactly the live read recipe item 1 performs.

3. **Filing order did not decide the tail.** git23/git26 were filed 9-11 s
   after the first fill24 claim and 65-67 s before the last one (E3, D) — mid-
   wave filings, not last-minute ones — yet they were still `todo` with no
   notes 1271-1273 s later (E3). Whatever skipped them (ranked-list fit is the
   mechanism Prior work 5 shows: a seat takes `todo[0]`-ranked work it can do,
   then works it), the lesson for velocity accounting is that the claimed-head
   rate (E1) and the wave's completion are different numbers: 22/24 claimed
   fast, 2/24 censored past 02:43:20Z (E4). Report both, with the censor clock.
   (Why those two rows were skipped is git32's allocation in this fill; not
   re-studied here.)

4. **The claim window sits inside the filing window, so per-row latency cannot
   be recovered from these aggregates — only bounds.** Claims ran
   02:21:58Z-02:23:14Z while filings are quoted only as the minute range
   02:21Z-02:25Z (E2). The first claim is at most 58 s after the earliest
   possible filing (D bound); claims ended at least 106 s before the filing
   range's minute-end 02:25:00Z (up to 165 s if the 02:25Z label means
   during that minute) (D), which means either the filings actually completed earlier
   than the minute range states or the range is coarse. Either way, individual
   `L = claimed_at - filed_at` values (Prior work 3) are not computable from
   E1/E2, and any median quoted from them would be invented. The honest
   distribution statement from this wave is: share claimed by 02:23:14Z =
   22/24 (D), share pending at 02:43:20Z = 2/24 (D), median not observed.

5. **Burst ON removes the gate leg; it does not create the velocity.** The gate
   is read at most every 600 s (`burst/supervisor.py:461-463`): filing into an
   already-read ON saves a mean-300 s / worst-600 s wait (E9, D), but the idle
   pole (<=60 s) and the busy-seat remainder (up to 3600 s) still price the
   claim wait, as fill8's +568 s seat-freeing term showed (Prior work 2).
   fill24's 76 s head is what an idle fleet at ON looks like; C2's 2170 s curve
   is what a busy fleet at the same ON looks like (E6). "File it while ON" is
   necessary and nowhere near sufficient — the binding precondition is a live
   idle-fit read.

6. **Claim velocity did not propagate to mirrors.** 0/24 BRIEF-MIRROR notes had
   flipped by 02:38:59Z, >=945 s after the last claim (E7, D) — against fill8's
   mirrors at +625 s (Prior work 2). Mirrors run on the feeder cadence, claims
   on seat poles; a fast claim wave must never be reported as "the wave is
   visible/working" (the three-clocks trap, Prior work 2 F3). (Feeder-pass
   timing itself is git45's allocation; cited here only as a clock boundary.)

7. **The measurement defect is unchanged, so this velocity rests on brief
   aggregates.** The claim still writes only `status`+`claimed_by`
   (`superleader/sqlite_board.py:341-344`, E8) and `notes_of` still drops `at`
   (`burst/supervisor.py:101-105`), so the distribution *inside* the 76 s —
   was it 22 claims evenly spaced at 3.62 s (D), or 20 claims in 10 s and 2
   stragglers? — is unrecoverable from this clone. Every number in E1-E4 beyond
   the brief's own endpoints is labelled (D) for exactly this reason; recipe
   item 5 is the standing fix (Prior work 1, item 5; Prior work 2 rule 2).

## Ranked recipe (filing into ON for a leader)

### Criteria (stated before scoring)

Each option scores 1-5 (5 = best here), weighted by the fleet finish line:
rows claimed fast by fit seats, with the tail honestly counted, never by
tearing claims from live holders (C6/C14). V1 Head velocity at filing; V2 Tail
honesty (censored rows counted at a named clock); V3 Regime interpretability
(can the next reader tell which of the three waves this was); V4 Cost (leader
rule today vs new code); V5 Holder safety.

| Criterion | Weight | What 5 means |
|---|---|---|
| V1 Head velocity | 0.30 | Filed rows claimed inside one pole when seats are idle-fit |
| V2 Tail honesty | 0.25 | Unclaimed remainder named with its censor clock (E3/E4 shape) |
| V3 Regime interpretability | 0.20 | Wave quoted as claims/min + share + clock, never a bare rate |
| V4 Implementation cost | 0.15 | Executable by a leader today = 5; new code scores down |
| V5 Holder safety | 0.10 | No claim torn, no duplicate filing into a live wave |

### Options scored

| Option | V1 0.30 | V2 0.25 | V3 0.20 | V4 0.15 | V5 0.10 | Weighted total |
|---|---|---|---|---|---|---|
| A. File into verified ON + live idle-fit read; report head rate and censored tail at a named clock | 5 | 5 | 4 | 5 | 5 | **4.80** |
| B. A + the claim/wave log (`filed_at`, `claimed_at`, seat, rc per row) | 5 | 5 | 5 | 2 | 5 | 4.55 |
| C. File at ON without a live seat read; budget on the last wave's rate | 3 | 2 | 2 | 5 | 4 | 2.95 |
| E. Report velocity over claimed rows only (rate among the claimed, tail uncounted) | 4 | 1 | 1 | 5 | 5 | 2.90 |
| D. Trickle the batch (file a few, wait for claims, file more) to pace velocity | 1 | 3 | 3 | 4 | 4 | 2.65 |

Rationale, tied to findings: A is the only option that prices both legs the
evidence shows — the 76 s head (F1) and the 1271 s censored tail (F3) — and it
costs a leader one live read. B adds the replayable log (F7) and loses only on
cost: it needs a builder row, so it is recipe item 5, not item 1 (same
sequencing as Prior work 1). C is the category error of F2: at burst ON the
regime is set by seat state, so budgeting from C1 (55.4/min) into a C2-shaped
fleet (1.30/min) misreads a normal busy turnover as a stall. D spends the one
resource filing cannot recover — pole ticks — to pace a head that the fleet
would claim in 76 s anyway (F1), and delays the tail's start. E is rejected
outright despite its cost score: it is the complete-only accounting Prior work
2 (F2) and the censoring audit forbid, and on this wave it would have reported
"17.4/min, wave done" while git23/git26 sat unclaimed past 02:43:20Z (F3).

### Winner — ranked recipe, do the first item first

1. **DO THIS FIRST — verify ON live, count idle-fit seats, then file the batch
   at once and write the expectation on the row.** Read `BURST_ON` and the
   board live (H10 — never felt, never the 600 s cache's say-so, E9): if ON is
   already read fleet-wide and idle-fit seats >= batch size, file the whole
   batch in one act (the pole is shared; trickling only burns ticks, option D).
   Expect the head inside ~one pole (<=60 s + hub pass, E9) at a fleet rate
   bounded by free seats (one claim per seat per turn-start, Evidence note) —
   fill24's shape is 22 claims/76 s = 17.4/min (D). If fit seats are busy,
   expect the C2 shape instead (up to the 3600 s turn remainder, E6/E9) and
   write that window on the row; filing earlier buys queue position only.
2. **Report every wave as rate + share + censor clock, never a bare rate.**
   "17.4 claims/min (D), 22/24 claimed by 02:23:14Z, 2/24 pending at
   02:43:20Z" is the fill24-shaped sentence (E1/E3/E4). A rate over claimed
   rows only (option E) hides exactly the rows a leader must chase.
3. **Name the regime on the row.** idle-pole wave (head inside ~1 pole),
   restart wave (C1 shape, 55.4/min, quiet-then-stagger), or busy-turnover
   wave (C2 shape, ~1.3/min). The regime — not the filing act — sets the
   budget for the next fill (F2).
4. **Never read claims as mirrors or work.** fill24's claims finished at
   02:23:14Z with 0/24 mirrors flipped >=945 s later (E7, F6). Report the
   three clocks separately (Prior work 2); a mirror/SEEN claim needs its own
   clock stamped.
5. **Build the claim/wave log next (option B, follow-up builder row).** Keep
   `at` in `notes_of` (`burst/supervisor.py:101-105`), write `claimed_at` at
   the claim site (`superleader/sqlite_board.py:341-344` shape), and log
   `{row_id, filed_at, claimed_at, seat, rc}` per claim (Prior work 1 item 5).
   Until it exists, label every velocity aggregate with its source class as
   the evidence table above does (F7).
6. **Do not pace, poll harder, or tear.** No trickle filing (option D), no
   `NAP_S` cut to chase a head that is already <=60 s (Prior work 2 rule 5),
   and no reclaim/expiry to "speed up" a wave — a censored tail is chased by
   reading why no fit seat took it (git32's question for E3), never by tearing
   a live claim (S5/S6).

### First executable step (follow-up builder row, for item 5)

Create `tests/test_claim_wave_log.py` (red first): a fake board + fake clock
asserting one JSONL record per successful claim with `row_id, filed_at,
claimed_at, seat, rc`, and that a scripted 22-claims-in-76 s wave reports the
head rate, the claimed share at a named censor clock, and the censored tail
(git23/git26 shape: filed mid-wave, pending at censor) instead of a bare rate.
Then add the best-effort append at the claim site per Prior work 1's spec.
Check: `python3 -m pytest tests/test_claim_wave_log.py -q` green, then the full
suite. No production code is changed by this study row.

## Risks and open questions

- E1-E4 and E6-E7 are brief-supplied aggregates; if the hub's own timestamps
  differ, the derived rates (D) shift but the regime separation (F2), the
  head/tail accounting (F3), and the bounds (F4) do not. Item 5 exists to
  retire this risk.
- The within-window distribution of the 76 s is unobserved (F7); the 3.62 s
  mean gap (D) assumes even spacing and must not be quoted as a measured
  inter-arrival distribution.
- Why git23/git26 were skipped mid-wave (E3) is not answered here — ranked-list
  fit is the visible mechanism (Prior work 5), but the row-level cause is
  git32's allocation. If their cause is a filing defect (e.g. brief_rel not
  flipped), recipe item 1's "file at once" needs that defect's fix first.
- `BURST_ON` state at 02:21:58Z is brief-supplied ("at burst ON"); the in-tree
  file reads `1` now (2026-12-11), which does not prove the 02:21Z read state
  given the 600 s cache (E9).
- CLAIM-403 prevalence during the fill24 window is unstated in the brief; if
  claims were refused, 22 flips under-count working seats (Prior work 5) and
  cross-wave velocity comparison needs the 403 regime named (Prior work 1).

## Row handoff note

- Prior work reused: burst-claim-waves (wave shapes, per-runner bound, C1
  comparator), filing-claim-latency (distribution shape, censoring discipline,
  busy-seat term), git31 queue-claim-latency (definition), git26 pickup
  starvation (`filed_at` policy). Brief-named siblings git32 (todo remainder),
  git38 (claim-wave duration), git45 (mirror absence) hold the adjacent legs;
  cited as sources/boundaries, not re-studied.
- Gap researched: burst-ON claim *velocity* (claims/min, head share vs censored
  tail, filing-window overlap) for the fill24 wave, from dated sources S1-S10
  plus the in-tree constants read live.
- First executable builder step (follow-up row): `tests/test_claim_wave_log.py`
  red, then the claim/wave log append; see recipe item 5.
- Only file changed by this round: `tests/test_claimer_velocity_1210.py`
  (READY-PATCH; the lead writes the embedded text to
  `studies/claimer-velocity-1210.md`, then removes the xfail mark on
  `test_landed_study_file_matches_embedded_text`). The pre-existing harness
  edit to `opencode.json` in this worktree is not this row's change and is
  not committed.

## FILES

- studies/claimer-velocity-1210.md (new)

## Check line

CHECK (brief, per-seat git25): `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/claimer-velocity-1210.md`
CHECK (freshness): `python3 tools/study_freshness_check.py studies/claimer-velocity-1210.md` (must exit 0; tool reports dated=12 oldest=2026-07-24 — 10 source-table rows plus 2 preamble dates — all inside thresholds)
CHECK (suite): `python3 -m pytest -q` (full suite green; round 3 adds this test file only)

## READY

READY burst/t_261211024558fbfb6f (branch burst/t_261211024558fbfb6f; the row note
at push carries the pushed head sha and the CHECK output, per done-when 3)
'''
# --- END studies/claimer-velocity-1210.md (READY-PATCH) ---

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


def test_sources_table_at_least_five_in_threshold():
    assert "## Sources" in STUDY_TEXT
    rows = []
    for ln in STUDY_TEXT.split("## Sources", 1)[1].splitlines():
        m = re.match(r"\| S\d+ \| .* \| (20\d\d-\d\d-\d\d) \|", ln)
        if m:
            rows.append((ln, date.fromisoformat(m.group(1))))
    assert len(rows) >= 5, rows
    for ln, d in rows:
        if "method" in ln:
            assert d >= date(2024, 12, 11), (ln, d)
        else:
            assert (REF - d).days <= 60, (ln, d)
            assert d <= REF, (ln, d)


def test_study_note_five_parts_present():
    for part in ("ASKS:", "BEST:", "DATA:", "PLAN:", "DONE-10/10:"):
        assert part in STUDY_TEXT, part


def test_evidence_table_e1_e9_and_snapshot_clocks():
    for label in ("E1", "E2", "E3", "E4", "E5", "E6", "E7", "E8", "E9"):
        assert "| " + label + " |" in STUDY_TEXT, label
    assert "t_261211024558fbfb6f" in STUDY_TEXT
    for clock in ("02:21:58Z", "02:23:14Z", "02:22:07Z", "02:22:09Z",
                  "02:43:20Z", "02:38:59Z", "21:37:54Z-21:38:46Z"):
        assert clock in STUDY_TEXT, clock
    assert "git23" in STUDY_TEXT and "git26" in STUDY_TEXT


def test_head_arithmetic_recomputed():
    span = _span("2026-12-11T02:23:14Z", "2026-12-11T02:21:58Z")
    assert span == 76
    assert "%.1f" % (22 / span * 60) == "17.4"
    assert "%.2f" % (span / 21) == "3.62"
    assert "22 claims" in STUDY_TEXT and "76 s" in STUDY_TEXT
    assert "17.4 claims/min" in STUDY_TEXT
    assert "91.7%" in STUDY_TEXT and "8.3%" in STUDY_TEXT
    assert _span("2026-12-11T02:43:20Z", "2026-12-11T02:22:07Z") == 1273
    assert _span("2026-12-11T02:43:20Z", "2026-12-11T02:22:09Z") == 1271


def test_comparator_waves_and_ratios_recomputed():
    assert _span("2026-12-10T21:38:46Z", "2026-12-10T21:37:54Z") == 52
    assert "%.1f" % (48 / 52 * 60) == "55.4"
    assert "%.2f" % (52 / 47) == "1.11"
    c2 = _span("2026-12-11T02:09:10Z", "2026-12-11T01:33:00Z")
    assert c2 == 2170 and "%.2f" % (47 / c2 * 60) == "1.30"
    assert "%.1f" % (c2 / 47) == "46.2"
    # E6 denominator correction: 49 flips of 53 rows, not the 47 at 02:09:10Z.
    last = _span("2026-12-11T02:13:31Z", "2026-12-11T01:33:00Z")
    assert last == 2431 and "%.1f" % (last / 49) == "49.6"
    assert "49.6 s/flip over all 49 flips" in STUDY_TEXT
    assert "3.19x" in STUDY_TEXT and "13.4x" in STUDY_TEXT
    assert "%.2f" % ((48 / 52 * 60) / (22 / 76 * 60)) == "3.19"
    assert _span("2026-12-11T02:38:59Z", "2026-12-11T02:23:14Z") == 945


def test_e2_minute_label_bounds_corrected():
    # Minute starts 02:21:00Z-02:25:00Z = 240 s; labels during the minutes
    # widen it to at most 299 s, and the end gap to at most 165 s.
    assert _span("2026-12-11T02:25:00Z", "2026-12-11T02:21:00Z") == 240
    assert _span("2026-12-11T02:25:59Z", "2026-12-11T02:21:00Z") == 299
    assert _span("2026-12-11T02:25:59Z", "2026-12-11T02:23:14Z") == 165
    assert "up to 299 s" in STUDY_TEXT and "165 s" in STUDY_TEXT


def test_per_seat_bound_assumption_named():
    assert "re-claims inside 76 s" in STUDY_TEXT
    assert "PER_RUNNER" in STUDY_TEXT


def test_ranked_recipe_totals_and_winner():
    options = {"A": ((5, 5, 4, 5, 5), "4.80"), "B": ((5, 5, 5, 2, 5), "4.55"),
               "C": ((3, 2, 2, 5, 4), "2.95"), "E": ((4, 1, 1, 5, 5), "2.90"),
               "D": ((1, 3, 3, 4, 4), "2.65")}
    weights = (0.30, 0.25, 0.20, 0.15, 0.10)
    for scores, want in options.values():
        assert "%.2f" % sum(s * w for s, w in zip(scores, weights)) == want
        assert "|" + want + "|" not in STUDY_TEXT  # totals are bolded
        assert "**" + want + "**" in STUDY_TEXT or want in STUDY_TEXT
    assert "DO THIS FIRST" in STUDY_TEXT
    # Table order after correction is descending: A B C E D.
    idx = {k: STUDY_TEXT.index("| " + k + ".") for k in "ABCED"}
    assert idx["A"] < idx["B"] < idx["C"] < idx["E"] < idx["D"]


def test_first_step_names_file_and_check():
    assert "tests/test_claim_wave_log.py" in STUDY_TEXT
    assert "python3 -m pytest tests/test_claim_wave_log.py -q" in STUDY_TEXT


def test_files_of_seat_prefix_root_cause():
    arrow = ("## FILES\n"
             "- git25 -> studies/claimer-velocity-1210.md\n"
             "- git2 -> studies/drain-second-wave-1210.md\n")
    assert files_of(arrow) == ["git25", "git2"]
    colon = "## FILES\n- git25: studies/claimer-velocity-1210.md\n"
    assert files_of(colon) == ["git25"]
    plain = "## FILES\n- studies/claimer-velocity-1210.md (new)\n"
    assert files_of(plain) == ["studies/claimer-velocity-1210.md"]
    assert files_of("## CHANGE ONLY\nstudies/claimer-velocity-1210.md\n") == []


def test_scope_note_answers_round3_fix():
    assert "burst_lander round 3" in STUDY_TEXT
    assert "097720c" in STUDY_TEXT
    assert "READY-PATCH" in STUDY_TEXT


def test_freshness_count_stated():
    assert "dated=12 oldest=2026-07-24" in STUDY_TEXT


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
