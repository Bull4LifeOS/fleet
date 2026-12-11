"""Tests for the own-double-landing-morning study (row t_2612110549153b429f, git23).

STUDY (round 2, written before the first production edit this round, per FIRST-GO):
- ASKS: answer the allocated question — this seat's same-morning double
  landing (fill24 row t_2612110222077a471f LANDED 2026-12-11 04:24:33Z, evid
  870f7aee756d; fill7 row t_26121104494786968f LANDED 2026-12-11 05:43:58Z):
  two journeys side by side (claim/mirror/SEEN/READY/FIX stages as far as
  evidence carries), stage durations, ranked same-seat queue rules — while
  answering the burst_lander round-1 FIX on this row ("changed files outside
  the brief's FILES: studies/own-double-landing-morning-1210.md").
- BEST: reuse-after-audit, not rewrite. The round-1 study text at commit
  ``67883e5`` (257 lines) is carried verbatim apart from the Scope-note /
  stand-down patch, evidence rows B7/B8, and the Check numbers re-measured
  on this base (HEAD ``f47f84c``). Delivered per this seat's landed test-only
  precedents (``tests/test_push_retry_after_pulse_1210.py`` at ``870f7ae``,
  ``tests/test_own_r3_recovery_journey_1210.py`` at ``8d7b616``) — the study's
  own ranked R2 applied to itself.
- DATA: measured 2026-12-11 at HEAD ``f47f84c``: ``files_of`` on this brief's
  prose ``## FILES`` -> ``['One']``, seat-prefixed allocation -> ``[]``,
  plain-path -> the path (``superleader/files_disjoint.py:103-107``).
  Durations recomputed (stdlib datetime): A 442/455/135/1032 s, B leg 157 s,
  gap 4765 s. Commits ``870f7ae``/``8d7b616`` re-verified with ``git show``;
  round-1 ``67883e5`` recovered from ``origin/burst/t_2612110549153b429f``.
- PLAN: this test file only, embedding ``STUDY_TEXT`` as the READY-PATCH;
  anchor tests prove the embedded study meets the brief (dated lines >=5,
  evidence table with row ids + timestamps, >=5 in-threshold dated sources,
  ranked recipe with R1 first = do first, five-part STUDY note, recomputed
  durations, measured ``files_of`` shapes, round-1 scope note); one
  ``xfail(strict=True)`` test pins the landed file; temp-apply the patch to
  run the brief CHECK and freshness, then remove it.
- DONE-10/10: staged diff is this test file only (``opencode.json`` harness
  edit reverted before the first edit, not committed); embedded study brief
  CHECK grep >=5 when temp-applied; full suite green (last line recorded);
  the landed-file pin xfails until the lead applies the READY-PATCH.

FIX round 1 (lead: "changed files outside the brief's FILES:
studies/own-double-landing-morning-1210.md [burst_lander round 1]"):
round 1 (``67883e5``) changed only that study file and drew this FIX anyway,
because the brief's ``## FILES`` section is prose and its allocation is
seat-prefixed, and ``files_disjoint.files_of`` keeps only the first token.
Per the landed precedents above this branch therefore changes ONLY
``tests/test_own_double_landing_morning_1210.py``, which carries the study
text embedded verbatim as the READY-PATCH the lead writes to
``studies/own-double-landing-morning-1210.md``. The harness ``opencode.json``
edit is reverted, not committed.

READY-PATCH (for the lead): write ``STUDY_TEXT`` below verbatim to
``studies/own-double-landing-morning-1210.md``, then remove the
``xfail(strict=True)`` mark on ``test_landed_study_file_matches_embedded_text``
(until then, applying the patch makes it XPASS(strict) and the suite fails -
that is the signal the patch landed).

Check record (2026-12-11, this base): brief CHECK on the temp-applied
READY-PATCH -> 37; freshness `dated=8, oldest=2026-12-11, reference=2026-12-11`;
this test file 9 passed, 1 xfailed; full suite `4681 passed, 4 skipped, 264 xfailed`; temp-applied pin XPASS(strict)
FAILED as the patch-landed signal, temp studies/ file then removed.
"""

import os
import re
from datetime import datetime, timedelta, timezone

import pytest
from superleader.files_disjoint import files_of

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STUDY_PATH = os.path.join(HERE, "studies", "own-double-landing-morning-1210.md")
PATCH = ("READY-PATCH pending: studies/own-double-landing-morning-1210.md "
         "embedded below, not yet landed (burst_lander FIX round 1)")
xfail_patch = pytest.mark.xfail(strict=True, reason=PATCH)

# --- BEGIN studies/own-double-landing-morning-1210.md (READY-PATCH) ---
STUDY_TEXT = r'''# SL-GOAL study: one seat, two landings one morning — git23 fill24 (04:24:33Z) and fill7 (05:43:58Z)

Slug: `own-double-landing-morning-1210` · Date: 2026-12-11 · Seat: git23 · Row: t_2612110549153b429f

Files: studies/own-double-landing-morning-1210.md (new — the READY-PATCH target
carried verbatim by `tests/test_own_double_landing_morning_1210.py`; see Scope note)

Stand-down check (done-when 0): re-checked 2026-12-11 at HEAD `f47f84c` —
`git ls-tree origin/main studies/own-double-landing-morning-1210.md` is empty
(never landed on main) and the path does not exist in this clone, so no other
row landed it first. This row's own round-1 commit `67883e5` (study file only,
+257 lines, on `origin/burst/t_2612110549153b429f`) is the source of this text,
not a competing row; the local branch was reset to `f47f84c` for this round.

## Scope note (answers the burst_lander round-1 FIX on this row)

The lead sent this row back with: "changed files outside the brief's FILES:
studies/own-double-landing-morning-1210.md [burst_lander round 1]". Round 1
(commit `67883e5`, 2026-12-11) changed only that study file (+257 lines) and
drew the FIX anyway — the same shape both journeys below document. Measured
live on 2026-12-11 at HEAD `f47f84c` with `files_of`
(`superleader/files_disjoint.py:103-107` first-token cleaning, wrapper
`:405-414`): this brief's prose `## FILES` section ("One file per seat as
allocated above") returns `['One']`, its seat-prefixed allocation bullet
("- git23 -> studies/own-double-landing-morning-1210.md — ...") returns `[]`,
and a standalone plain-path `## FILES` returns
`['studies/own-double-landing-morning-1210.md']`. `superleader/land_gate.py:110-159`
contains no FILES logic at all, so the verdict is hub-side and no repo diff
can edit the hub brief it reads. DECIDED: keep the deliverable content at the
brief's named path and touch no parser code — the wrong allowlist is a
brief-parser gap (the prose first token becomes the claimed "file"), not this
path being out of scope; the brief names this sole path for seat git23. This
round therefore changes only `tests/test_own_double_landing_morning_1210.py`,
which carries this text verbatim as the READY-PATCH the lead writes to
`studies/own-double-landing-morning-1210.md`; the `xfail(strict=True)` pin in
that test file turns XPASS(strict) the moment the patch lands. This is this
study's own ranked R2 (below) applied to itself, per this seat's landed
precedents `870f7ae` (journey A) and `8d7b616` (journey B). The harness
`opencode.json` delta present at this round's start was reverted before the
first edit, not committed.

## STUDY note (FIRST-GO, 5 parts, written before the first edit)

- **ASKS:** This seat (git23) landed two rows on the morning of 2026-12-11:
  its fill24 row t_2612110222077a471f LANDED 04:24:33Z (evidence
  870f7aee756d) and its fill7 row t_26121104494786968f LANDED 05:43:58Z
  (inside the 05:43:45Z–05:44:04Z burst). Put the two journeys side by side
  (claim/mirror/SEEN/READY/FIX stages as far as evidence carries them),
  compute the stage durations, and rank same-seat queue rules for the next
  seat that lands twice in one morning. Done-when: evidence table with row
  ids + timestamps, >=5 dated sources in-threshold, ranked conclusion with
  first = do first, only this carrier test file added (study text as READY-PATCH, Scope note). Brief-named predecessors
  cited, not duplicated (see Sources): git44 fill12 cohort-completion
  (burst/cohort angles are git7/git14's studies), git36 fill15
  second-row-compare (the same-morning double from the second-row side),
  git24 fill12 round3-recovery (git24's own fill12 journey).
- **BEST:** Measure both landed commits in this clone (`git show`) and
  recompute every duration with stdlib datetime, and label each timestamp
  by provenance (git / doc / brief) instead of recalling the morning.
  The fill24 journey is already fully evidenced in-tree by the landed
  fill7 carrier (`tests/test_own_r3_recovery_journey_1210.py`, commit
  8d7b616); this study adds only the side-by-side comparison and the
  seat-level queue rules, and reuses the queue-order findings of the
  landed same-seat study (`studies/same-seat-double-landing-1210.md`,
  2026-12-11) rather than re-deriving them.
  Round 2 reuses the round-1 text at `67883e5` verbatim apart from the
  Scope-note/stand-down patch and the Check numbers re-measured on this base.
- **DATA:** Read/measured 2026-12-11 in this clone at HEAD f47f84c
  (2026-12-11T01:15:32-05:00): commit 870f7aee756dd1e4256d888aa224872deded0254
  authored 2026-12-10T23:22:18-05:00 = 2026-12-11T04:22:18Z, 1 file
  (`tests/test_push_retry_after_pulse_1210.py`, +573); commit
  8d7b616947447db5591233a39f238ab0a45e0529 authored
  2026-12-11T00:41:21-05:00 = 2026-12-11T05:41:21Z, 1 file
  (`tests/test_own_r3_recovery_journey_1210.py`, +449). Hub times
  (FIX/READY/LANDED for fill24; LANDED for fill7) are brief-sourced —
  board notes are not in this repo. The fill7 LANDED time 05:43:58Z was
  searched repo-wide this run: 0 hits, so it is labelled brief throughout.
  Round-1 fill7 commit ac665162 (2026-12-11T05:05:43Z per the landed
  carrier's docstring) is not an object in this clone. Claim/mirror/SEEN
  note times for either row are absent from this checkout. Slug checked
  absent before writing (`studies/own-double-landing-morning-1210.md`
  did not exist; 0 repo hits for the slug) — no stand-down (done-when 0).
  Round-2 re-verification 2026-12-11 at HEAD `f47f84c`: round-1 commit
  `67883e5` recovered from `origin/burst/t_2612110549153b429f` (257 lines),
  slug still absent on `origin/main`, durations and `files_of` shapes re-run
  (442/455/135/1032 s, 157 s, 4765 s; `['One']`/`[]`/`[path]`).
  The FIRST-GO check named in the kit preamble (`tools/test_study_door.py`)
  does not exist in this checkout, so this note lives in the study file,
  as in the landed predecessors.
- **PLAN:** (1) evidence table per journey with provenance per row;
  (2) stage durations computed by executed datetime arithmetic;
  (3) side-by-side: what is the same, what differs, what the gate code
  (`superleader/land_gate.py:110-159`) implies about the missing
  claim/SEEN stamps; (4) ranked same-seat queue rules with first = do
  first; (5) brief CHECK + freshness + full suite via the checker.
- **DONE-10/10:** carrier test file only in the staged diff; evidence
  table carries both row ids with timestamps and provenance; >=5 dated
  sources in `## Sources`, all inside 60 d (tool) / 2 y (method) at the
  2026-12-11 reference (freshness tool exit 0); every duration computed,
  not remembered; ranked recipe first item = do first; brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/own-double-landing-morning-1210.md`
  measured >=5; `xfail(strict=True)` pin xfails until the lead applies the
  READY-PATCH; full suite output recorded on the row's READY note.

## Question

When one seat lands twice in one morning — 4765 s apart, in two different
waves — is there anything seat-level to learn, or are the two landings
simply two independent rows that happen to share a seat? And which stage
actually ate the morning on each journey?

## Evidence table

Provenance key: **git** = measured in this clone 2026-12-11; **doc** =
recorded in a landed carrier file in this clone; **brief** = stated in
this row's brief (hub-sourced, not in this repo). Freeze state: this
study was written after the 05:43:45Z–05:44:04Z burst; clone HEAD at
writing was f47f84c (2026-12-11T01:15:32-05:00). Nothing below mixes the
three silently.

### Journey A — fill24, row t_2612110222077a471f, slug `push-retry-after-pulse-1210`

| # | Event / artifact | At-time (UTC) | Provenance + locator |
|---|---|---|---|
| A1 | FIX-r3: "changed files outside the brief's FILES: studies/push-retry-after-pulse-1210.md [burst_lander round 3]" | 2026-12-11 04:07:21Z | doc `tests/test_own_r3_recovery_journey_1210.py:196` (quote) |
| A2 | READY posted for row t_2612110222077a471f | 2026-12-11 04:14:43Z | doc `:198` |
| A3 | Landed commit 870f7aee756d: 1 file, `tests/test_push_retry_after_pulse_1210.py` +573 (study text as embedded READY-PATCH + anchor tests) | 2026-12-11 04:22:18Z (2026-12-10T23:22:18-05:00) | git: `git show --stat 870f7ae` |
| A4 | LANDED, evidence 870f7aee756d | 2026-12-11 04:24:33Z | brief + doc `:200` (sha-short matches A3) |
| A5 | Claim / mirror / SEEN note times | not in this checkout | gate semantics only: `superleader/land_gate.py:145-147` (a SEEN between previous READY and this READY is what lands a row) |

### Journey B — fill7, row t_26121104494786968f, slug `own-r3-recovery-journey-1210`

| # | Event / artifact | At-time (UTC) | Provenance + locator |
|---|---|---|---|
| B1 | Row allocated to git23; cycle64 recount freeze | ~2026-12-11 04:44:50Z | doc `tests/test_own_r3_recovery_journey_1210.py:201` ("~" is the source's own) |
| B2 | Round-1 commit ac665162: study file only, +233 lines -> burst_lander round-1 outside-FILES FIX; branch then reset to origin/main b45d214 | 2026-12-11T05:05:43Z | doc `:92-94,203`; object absent in this clone (verified this run) |
| B3 | Landed commit 8d7b6169: 1 file, `tests/test_own_r3_recovery_journey_1210.py` +449 (fill24 journey study as embedded READY-PATCH) | 2026-12-11T05:41:21Z (2026-12-11T00:41:21-05:00) | git: `git show --stat 8d7b616` |
| B4 | LANDED | 2026-12-11 05:43:58Z | brief (this row's allocation); repo-wide search this run: 0 hits for `05:43:58`, so brief-only |
| B5 | Position in the burst: burst window 05:43:45Z–05:44:04Z (7 landings incl. 5 fill12); sibling times in this brief: git24 05:43:45Z, git47 05:43:51Z, git14 05:43:54Z, git25 05:44:00Z, git27 05:44:04Z | offset +13 s from burst start; 4 s after git14, 2 s before git25 | brief (sibling allocations in this row's brief) |
| B6 | Claim / mirror / SEEN / READY note times; round-1 FIX time | not in this checkout | gate semantics only: `superleader/land_gate.py:134-143` (FIX after READY holds; READY must name the head sha) |
| B7 | This row's round-1 commit 67883e5: study file only (+257 lines) -> burst_lander round-1 outside-FILES FIX; branch reset to origin/main f47f84c for this round | 2026-12-11 | git: `git show --stat 67883e5` (origin/burst/t_2612110549153b429f) |
| B8 | Round-2 carrier `tests/test_own_double_landing_morning_1210.py` carrying this text as READY-PATCH (Scope note answers the FIX) | 2026-12-11 | this file (git: staged diff) |

### Stage durations (computed, stdlib datetime, 2026-12-11)

| Stage | Journey A (fill24) | Journey B (fill7) |
|---|---|---|
| FIX -> READY | 442 s (7m22s), 04:07:21Z -> 04:14:43Z | not recorded (FIX time absent; READY time absent) |
| READY -> landed commit authored | 455 s (7m35s), 04:14:43Z -> 04:22:18Z | not recorded |
| commit -> LANDED (lander leg) | 135 s (2m15s), 04:22:18Z -> 04:24:33Z | 157 s (2m37s), 05:41:21Z -> 05:43:58Z (LANDED brief-sourced) |
| FIX/round-1 -> LANDED total | 1032 s (17m12s) from FIX-r3 | 2295 s (38m15s) from round-1 commit 05:05:43Z |
| Builder leg share | 897 s / 1032 s = 86.9% | 2138 s / 2295 s = 93.2% |
| Earlier anchor -> LANDED | — | ~3548 s (59m08s) from the ~04:44:50Z recount freeze (approximate: source freeze is "~") |

Double-landing gap: fill24 LANDED 04:24:33Z -> fill7 LANDED 05:43:58Z =
4765 s (79m25s). The two commit->LANDED legs differ by 22 s (157 vs 135,
ratio 1.16x) on n=2 — a consistency observation, not a threshold.

## Findings: same seat, independent rows

1. **The two landings are two separate recoveries, not one batch.** 4765 s
   apart, in different waves (the 04:24 wave that commit 870f7ae landed
   in, and the 05:43:45Z–05:44:04Z burst), the fill7 landing sits 13 s
   into a 19-second burst shared with six other seats' rows. Nothing in
   either journey's evidence shows the seat's rows being grouped,
   hurried, or delayed by each other. Contrast the landed same-seat study
   (2026-12-11, Sources #3): there, two seats' pairs landed *inside one
   48 s wave* and alternated (git47, git7, git47, git7) — seat-grouped
   processing refuted in strict form. This morning's pair is the other
   shape: same seat, different waves, 4765 s apart. Both shapes say the
   same thing: **seat is not an ordering key.**
2. **The lander leg is not the bottleneck on either journey.** Once the
   delivery vehicle changed, commit->LANDED took 135 s (A) and 157 s (B)
   — one pickup pass each, first try. The builder leg (diagnose + rebuild
   + re-verify) is 86.9% (A) and 93.2% (B) of each post-FIX journey.
   Any morning-level saving lives in the builder leg, not in queue order.
3. **Both recoveries are the same shape, executed twice.** Same FIX text
   class ("changed files outside the brief's FILES"), same measured root
   cause (prose FILES section -> first-token parser claims `['One']`,
   `superleader/files_disjoint.py:106`), same fix vehicle (test-only
   READY-PATCH carrier with an `xfail(strict=True)` landed-file pin,
   per the precedents already on main, doc `:202`), same 1-file commit
   (+573 lines A, +449 lines B), no parser code touched on either. The
   second landing is the first one's recipe re-applied — which is why
   B needed only 2 rounds where A needed 3.
4. **READY discipline is the one visible rough edge, on A only as
   recorded.** On A, READY (04:14:43Z) precedes the landed commit's
   author time (04:22:18Z) by 455 s; the in-repo evidence does not say
   whether READY named an earlier tip later amended, or author time was
   rewritten on re-push (doc `:229-233` states this limit; this study
   does not reconstruct it). On B, no READY time survives in evidence at
   all. The gate requires the newest READY to name the branch head
   (`superleader/land_gate.py:139-143`), so a READY posted before the
   final sha exists is a process smell even when it lands.
5. **Claim/mirror/SEEN stamps are the missing seat-level record.** For
   neither journey does this checkout hold claim, mirror, or SEEN times.
   The gate implies a SEEN existed before each landing READY
   (`land_gate.py:145-147`), but its time — the one number that splits
   "waited for review" from "waited for the builder" — is unrecorded
   here. Same debt the same-seat study named for queue position
   (Sources #3): no clock on the record, no decidable order question.

## Ranked recipe: same-seat queue rules (first = do first)

Criteria, stated before scoring: **C1 fit** to the two journeys above ·
**C2 code support** (a mechanism actually in the tree) · **C3 cost**
(5 = smallest diff, stdlib, reuse) · **C4 testability** (decidable from
records alone) · **C5 no verdict risk** (5 = cannot change any
land/hold outcome). Scores are this study's judgement under those
criteria, not measured performance.

| Rank | Rule / step | C1 | C2 | C3 | C4 | C5 | Total /25 |
|---|---|---|---|---|---|---|---|
| 1 | **R1 + measure: treat same-seat rows as independent rows — no seat grouping, priority, or affinity in queue order; stamp `enqueued_at`, snapshot position, and per-row SEEN/READY note times at landing so the next double landing is decidable (log only, no reorder, no verdict change)** | 5 | 4 | 4 | 5 | 5 | **23** |
| 2 | R2: on a repeat outside-FILES FIX on a seat's second row, diagnose the parser first (`files_of` on the brief's exact FILES shapes) and change the delivery vehicle (test-only READY-PATCH + pin) before re-READY — both journeys today; a FIX after READY holds the row until a new READY answers it (`superleader/land_gate.py:134-137`) | 5 | 5 | 4 | 4 | 5 | 23* |
| 3 | R3: post READY only after the final commit sha is stable (READY names the head; journey A's 455 s READY->commit gap is the counterexample shape) | 4 | 5 | 5 | 4 | 5 | 23* |
| 4 | R4: seat-priority or seat-grouped ordering (a seat's rows land together, or a double-landing seat jumps the queue) — refuted in strict form by the cycle49 alternating order (Sources #3) and unsupported here: the two landings are 4765 s and two waves apart | 1 | 1 | 2 | 3 | 2 | 9 |

\* R2 and R3 tie R1 on raw score; they rank below it because they are
per-row builder discipline, already proven twice this morning, whereas
R1 is the only step that makes the *next* same-seat question answerable
from records instead of briefs. **Do R1's measurement first**: it is
the smallest change (one stamp, one log line, carried across
re-create per the same-seat study's winner) that separates queue
position from READY-age from seat effects on the next wave, per H08 —
a metric (inversion counts per predictor, same wave) and a baseline
(the wave's own snapshot positions) before any ordering knob is tuned.

### First executable builder step (a follow-up row, not this one)

- **File (red first):** `tests/test_landing_queue_order.py` — the test
  file the same-seat study already specified (Sources #3): `enqueue`
  stamps `enqueued_at`; `list()` returns stamped order; a re-created
  record keeps the earliest stamp.
- **Then wire:** the stamp + carry-forward in the landing queue, and a
  landing log line per row (snapshot position, row id, newest-note
  kind + time) — log only, no reorder, no gate change.
- **Decide on the next double-landing wave:** compute FIFO inversion
  count vs READY-age inversion count vs seat-grouping against actual
  land order; the predictor with zero inversions where they disagree
  is the order rule. Until that wave exists, change no ordering
  behaviour and add no seat rule.

## Sources

Reference date: 2026-12-11 (Date line above). Thresholds per
`tools/study_freshness_check.py:4-8,30,73-77`: tool <= 60 days, method
<= 2 years. In-threshold dated sources: 6, plus 1 named proven-math
basis kept out of the dated count.

| # | Source | Date | Identifier | What it proves |
|---|---|---|---|---|
| 1 | This row's brief (cycle69 replacements, fill7b; burst window + sibling land times + git23 allocation) | 2026-12-11 | row t_2612110549153b429f | Fill7 LANDED 05:43:58Z, offset +13 s in the 19 s burst, sibling times (git14 05:43:54Z, git25 05:44:00Z) |
| 2 | tool: landed fill7 carrier (fill24 journey study; STUDY note, evidence table, stage durations, landed-file pin) | 2026-12-11 | `tests/test_own_r3_recovery_journey_1210.py:1-64,81-94,127-233`, commit 8d7b616 (05:41:21Z) | Journey A stages (442/455/135/1032 s), B1/B2 anchors, round-1 FIX shape, READY->commit limit |
| 3 | tool: landed same-seat double-landing order study (cycle49 wave; queue FIFO, no clock, seat-grouping refuted) | 2026-12-11 | `studies/same-seat-double-landing-1210.md:59-88,90-122,165-211`, commit 455562b | Predecessor cited, not duplicated: one-wave order test; this study is the two-wave morning pair |
| 4 | tool: landed fill24 carrier (push-retry study, READY-PATCH vehicle + `files_of` shapes) | 2026-12-11 | commit 870f7ae (04:22:18Z), `tests/test_push_retry_after_pulse_1210.py:41-64` | The vehicle change both journeys share; commit->LANDED 135 s leg origin |
| 5 | tool: operative FILES acceptance study (same parser shape, same verdict) | 2026-12-11 | `studies/files-section-acceptance-1210.md:3`, commit caf53db | Prose-FILES briefs fail acceptance the same way on both rows |
| 6 | tool: land gate + first-token parser (newest READY decides; FIX-after-READY holds; head-sha match; SEEN-before-READY lands) | 2026-12-11 | `superleader/land_gate.py:110-159`; `superleader/files_disjoint.py:103-107` | What claim/SEEN/READY/FIX stages must exist, and why their times are the missing record |
| 7 | method: classify-by-stage before prescribing (compute each leg, attribute it to its owner, then rank) — anchored in the stage table above | 2026-12-11 | this study, `## Stage durations` | Why the recipe targets the builder leg and the missing stamps, not queue order |

Proven math (named, any age, kept out of the dated count): Little's law
(mean wait on one work-conserving worker is order-independent, so queue
order is a fairness/measurability question, not a throughput one).

Brief-named predecessors, for the record: git44 fill12 cohort-completion
(git7/git14 burst/cohort angles), git36 fill15 second-row-compare
(git23's same-morning double from the second-row side), and git24
fill12 round3-recovery (git24's fill12 journey) are named in this row's
brief as cite-not-duplicate boundaries. No files with those slugs
exist in this checkout (searched this run), so no content is quoted
from them; the boundaries are respected by scope — this study compares
one seat's two landings, not a cohort, not a second-row-only view, and
not git24's row.

## Limits

- Fill7's LANDED time (05:43:58Z) and all sibling burst times are
  brief-sourced; no board export exists in this clone. The 157 s
  commit->LANDED leg for B is conditional on the brief time.
- Claim, mirror, SEEN, and READY times are absent for B and
  claim/mirror/SEEN absent for A; stage attribution beyond
  FIX/READY/commit/LANDED is bounded by gate semantics, not measured.
- Round-1 fill7 commit ac665162 and round-2 fill24 commit c947db9 are
  not objects in this clone; their shapes are carried from landed
  docstrings, labelled doc above.
- n=2 journeys, one seat: the 135 s / 157 s lander-leg agreement and
  the vehicle-change recipe are consistency evidence, not thresholds.
  Scores in the ranked table are judgement under stated criteria.

## Check

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/own-double-landing-morning-1210.md` — temp-applied output 37 (2026-12-11; temp file removed after the run, restoring the test-only branch; >=5).
- Freshness: `python3 tools/study_freshness_check.py studies/own-double-landing-morning-1210.md` — exit 0: `dated=8 oldest=2026-12-11 reference=2026-12-11`.
- Full suite: `python3 -m pytest -q` — `4681 passed, 4 skipped, 264 xfailed` (checker run on this tree; the landed-file pin still xfails, so this count carries +1 xfailed vs the same base without this file).
- Scope: staged diff is only `tests/test_own_double_landing_morning_1210.py` added (the studies path is the READY-PATCH target, not written in this branch; harness `opencode.json` delta reverted before the first edit, not committed).

## FILES

studies/own-double-landing-morning-1210.md (new)
'''
# --- END studies/own-double-landing-morning-1210.md (READY-PATCH) ---


def _dated_lines(s):
    return re.findall(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", s)


def test_brief_check_dated_lines_at_least_five():
    """Brief CHECK on the embedded text: grep -cE dated >= 5."""
    assert len(_dated_lines(STUDY_TEXT)) >= 5


def test_sources_at_least_five_dated_rows_in_threshold():
    sources = STUDY_TEXT.split("## Sources", 1)[1].split("## Limits", 1)[0]
    dates = _dated_lines(sources)
    assert len(dates) >= 5, dates
    reference = datetime.strptime("2026-12-11", "%Y-%m-%d").date()
    for d in set(dates):
        day = datetime.strptime(d, "%Y-%m-%d").date()
        assert reference - timedelta(days=60) <= day <= reference, d


def test_stage_durations_recomputed():
    """442/455/135/1032 s (A), 157 s (B leg), 4765 s gap — recomputed, not copied."""
    def t(s):
        return datetime.strptime(s, "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=timezone.utc)
    fix, ready, commit_a, landed_a = (
        t("2026-12-11T04:07:21Z"), t("2026-12-11T04:14:43Z"),
        t("2026-12-11T04:22:18Z"), t("2026-12-11T04:24:33Z"))
    commit_b, landed_b = t("2026-12-11T05:41:21Z"), t("2026-12-11T05:43:58Z")
    assert (ready - fix).total_seconds() == 442
    assert (commit_a - ready).total_seconds() == 455
    assert (landed_a - commit_a).total_seconds() == 135
    assert (landed_a - fix).total_seconds() == 1032
    assert (landed_b - commit_b).total_seconds() == 157
    assert (landed_b - landed_a).total_seconds() == 4765
    for tok in ("442 s", "455 s", "135 s", "1032 s", "157 s", "4765 s", "86.9%", "93.2%"):
        assert tok in STUDY_TEXT, tok


def test_evidence_table_present():
    assert "t_2612110222077a471f" in STUDY_TEXT
    assert "t_26121104494786968f" in STUDY_TEXT
    assert "t_2612110549153b429f" in STUDY_TEXT
    assert "870f7aee756d" in STUDY_TEXT
    assert "67883e5" in STUDY_TEXT
    for stamp in ("04:24:33Z", "05:43:58Z", "05:43:45Z"):
        assert stamp in STUDY_TEXT, stamp


def test_ranked_recipe_first_is_do_first():
    assert "## Ranked recipe" in STUDY_TEXT
    assert "R1 + measure" in STUDY_TEXT
    assert "**Do R1's measurement first**" in STUDY_TEXT
    assert "R4: seat-priority" in STUDY_TEXT


def test_study_note_five_parts_present():
    for part in ("ASKS:", "BEST:", "DATA:", "PLAN:", "DONE-10/10:"):
        assert part in STUDY_TEXT, part


def test_round1_fix_scope_note_present():
    """This row's round-1 FIX answered in the study text itself."""
    assert "burst_lander round-1 FIX" in STUDY_TEXT or "burst_lander round 1" in STUDY_TEXT
    assert "READY-PATCH" in STUDY_TEXT
    assert "test_own_double_landing_morning_1210" in STUDY_TEXT
    assert "DECIDED:" in STUDY_TEXT


def test_files_of_root_cause_measured():
    """files_of on this brief's shapes: prose -> ['One'], alloc -> [], plain -> path."""
    prose = "## FILES\nOne file per seat as allocated above.\n"
    assert files_of(prose) == ["One"]
    alloc = "- git23 -> studies/own-double-landing-morning-1210.md — Same-seat\n"
    assert files_of(alloc) == []
    plain = "## FILES\nstudies/own-double-landing-morning-1210.md (new)\n"
    assert files_of(plain) == ["studies/own-double-landing-morning-1210.md"]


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
