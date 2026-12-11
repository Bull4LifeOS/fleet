"""Own mirror-to-land wait stages study, READY-PATCH carrier (git11, row t_261211052224f644f9).

STUDY (written before the first code edit this round, per FIRST-GO):
- ASKS: deliver the allocated fill15 study answering the burst_lander
  round-1 FIX on this row ("changed files outside the brief's FILES:
  studies/own-mirror-to-land-wait-1210.md"): this seat's fill24 row
  t_261211022153551b3e mirror 02:53:23Z -> SEEN+READY 05:01:14Z ->
  LANDED 05:18:23Z (evid 5a939735048a) — stage the waits
  (mirror->SEEN 2h08m is the anomaly), say what held the seat from
  notes, ranked latency rules.
- BEST: reuse-after-audit, not rewrite. The round-1 study text at commit
  5765003 (334 lines, parent f47f84c) is carried verbatim apart from the
  round-2 Scope-note patch, the Row-handoff DONE wording, and the Check
  delivery wording. Delivered per the landed test-only precedent
  (this seat's fill24 carrier tests/test_hygiene_wave_fatigue_1210.py,
  landed as 5a93973; git17 fill15 carrier e6ad062) — the same delivery
  shape those rounds landed under after identical round-1 FIXes.
- DATA: measured 2026-12-11 at HEAD f47f84c (this base): files_of on
  this brief's prose ## FILES plus seat-arrow bullet returns
  ['One', 'git11'], bullet alone ['git11'], plain path returns the
  path (first-token rule, superleader/files_disjoint.py:106). Stage
  arithmetic recomputed with stdlib datetime: 546/1145/772/5754/7671/
  556/473/1029/8700 s. Landing anchor 5a939735048a committer
  2026-12-11T05:10:30Z, one file tests/test_hygiene_wave_fatigue_1210.py.
  Stand-down: studies/own-mirror-to-land-wait-1210.md absent on HEAD
  f47f84c and origin/main; no carrier test for this slug on any ref.
- PLAN: this test file only, embedding STUDY_TEXT as the READY-PATCH;
  anchor tests prove the embedded study meets the brief (dated lines
  >=5, >=5 in-threshold dated sources, evidence table with row ids +
  timestamps, recomputed stage durations, ranked rules with winner A,
  five-part STUDY note, measured files_of shapes, round-1 scope note);
  one xfail(strict=True) test pins the landed file; temp-apply the
  patch to run the brief CHECK and freshness, then remove it.
- DONE-10/10: staged diff is this test file only (opencode.json harness
  edit reverted before commit, not committed); embedded study brief
  CHECK grep >=5 when temp-applied; full suite green with its last
  line recorded in the Check record below; the landed-file pin xfails
  until the lead applies the READY-PATCH.

FIX round 1 (lead: "changed files outside the brief's FILES:
studies/own-mirror-to-land-wait-1210.md [burst_lander round 1]"):
round 1 (5765003) changed only that study file and drew this FIX
anyway, because the brief's ## FILES section is prose ("One file per
seat as allocated above") and its allocation is seat-arrow prefixed
("- git11 -> studies/..."), and files_disjoint.files_of keeps only
the first token — measured 2026-12-11 it claims ['One', 'git11'] for
those shapes, never the path. No repo diff can add a board-side FILES
section. Per the landed precedents above this branch therefore
changes ONLY tests/test_own_mirror_to_land_wait_1210.py, which
carries the study text embedded verbatim as the READY-PATCH the lead
writes to studies/own-mirror-to-land-wait-1210.md. The harness
opencode.json edit is reverted, not committed.

READY-PATCH (for the lead): write STUDY_TEXT below verbatim to
studies/own-mirror-to-land-wait-1210.md, then remove the
xfail(strict=True) mark on test_landed_study_file_matches_embedded_text
(until then, applying the patch makes it XPASS(strict) and the suite
fails — that is the signal the patch landed).

Check record (2026-12-11, this base, checker sub-agent run): brief CHECK
on the temp-applied READY-PATCH -> 39 dated lines (>=5); freshness
`dated=12 oldest=2026-12-10 reference=2026-12-11`, exit 0; this test
file 9 passed, 1 xfailed; temp-applied landed-file pin XPASS(strict)
FAILED as the patch-landed signal, temp studies/ file then removed;
full suite `4681 passed, 4 skipped, 264 xfailed`, exit 0.
"""

import os
import re
from datetime import datetime, timedelta, timezone

import pytest
from superleader.files_disjoint import files_of

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STUDY_PATH = os.path.join(HERE, "studies", "own-mirror-to-land-wait-1210.md")
PATCH = ("READY-PATCH pending: lead writes STUDY_TEXT to "
         "studies/own-mirror-to-land-wait-1210.md, then removes this "
         "xfail (burst_lander FIX round 1)")
xfail_patch = pytest.mark.xfail(strict=True, reason=PATCH)

# --- BEGIN studies/own-mirror-to-land-wait-1210.md (READY-PATCH) ---
STUDY_TEXT = r"""# Own mirror-to-land wait stages: the 2h07m51s mirror->SEEN leg decomposed, and ranked latency rules

Slug: `own-mirror-to-land-wait-1210` · Date: 2026-12-11 · Seat: git11 · Row: t_261211052224f644f9

FILES: studies/own-mirror-to-land-wait-1210.md (new)

Scope note (round 2, answers the burst_lander round-1 FIX "changed files
outside the brief's FILES: studies/own-mirror-to-land-wait-1210.md"):
Round-1 commit `5765003` (2026-12-11) changed only this study file
(+334/-0, parent `f47f84c`) and drew that FIX anyway, so explanations in
the file or the commit message do not move the lander. Root cause
re-measured live 2026-12-11 at HEAD `f47f84c`:
`superleader.files_disjoint.files_of` on this brief's prose FILES entry
plus its seat-arrow allocation bullet returns `['One', 'git11']`, on the
allocation bullet alone `['git11']` (first-token rule,
`superleader/files_disjoint.py:106`), never the path; a standalone
plain-path entry returns `['studies/own-mirror-to-land-wait-1210.md']`.
DECIDED (landed precedents: this seat's fill24 carrier
`tests/test_hygiene_wave_fatigue_1210.py`, landed as `5a93973` changing
only that test file; git17's fill15 carrier `e6ad062`): keep the
deliverable at the brief's allocated path, touch no parser code, and
ship only `tests/test_own_mirror_to_land_wait_1210.py` carrying this
text verbatim as a READY-PATCH the lead writes to
`studies/own-mirror-to-land-wait-1210.md`. No finding, number or
ranking below changes from round 1; every number was re-verified
2026-12-11 (stage arithmetic recomputed, landing commit `5a93973`
committer 2026-12-11T05:10:30Z, 39 dated lines, freshness dated=12
oldest=2026-12-10 reference=2026-12-11). The harness `opencode.json`
edit in this worktree is reverted, not committed, and no `GATES.md`
or other auxiliary file is created, for the same outside-FILES reason.

## STUDY note (5 parts, written before any edit, per FIRST-GO)

- **ASKS:** This seat's fill24 row `t_261211022153551b3e`: mirror 02:53:23Z ->
  SEEN+READY 05:01:14Z -> LANDED 05:18:23Z, evidence `5a939735048a` (all
  brief-supplied, 2026-12-11). Stage the waits: mirror->SEEN is the anomaly
  (2h07m51s measured below; the brief rounds it to 2h08m). What held the seat
  — burst off/on? queue? — from notes; ranked latency rules, winner first.
- **BEST:** Reuse, do not rebuild. The mirror leg is owned by the mirror-chain
  study (flip->SEEN dominated by idle pre-pulse wait, wake-on-flip winner);
  the FIX ground that can hold a row is owned by the fix-wave triage (same
  "outside FILES" wording covers own-target vs brief-shape causes); the
  post-READY wave wait is owned by the ready-to-landed-wait study (snapshot
  waves). This file adds only this row's stage arithmetic and the
  candidate-cause test against in-clone evidence.
- **DATA:** (a) Brief-supplied stamps, labelled [brief] wherever used: this
  row's allocation (mirror/SEEN/LANDED/evid above), the Intent wave
  (20 lands 05:18:17Z-05:19:31Z), the git35 allocation (19 FIX->READY flips
  05:01:45Z-05:06:33Z), the git18/git19 allocations (sibling waits).
  (b) Measured in this clone 2026-12-11 at HEAD `f47f84c`: the landed commit
  `5a93973` (committer 2026-12-11T00:10:30-05:00 = 05:10:30Z, subject names
  the row), `git log --all` for the row id (only that commit), a window
  search for git11-subject commits 03:25:20Z-05:01:14Z (none), `cat
  burst/BURST_ON` (= `1`), and the predecessor files cited by line. Board
  notes are not in this clone (`.superleader/` gitignored,
  `studies/ready-to-landed-wait-1210.md:37-40`), so every board stamp is
  brief-relayed and labelled; no per-row note text is quoted or invented.
  All intervals recomputed 2026-12-11 with stdlib datetime subtraction.
- **PLAN:** (1) stand-down check (slug absent on HEAD and `origin/main`);
  (2) evidence table with tiers and freeze times; (3) stage arithmetic with
  shares; (4) test the four candidate holders (brief-shape FIX loop, wake
  latency, burst OFF, lander queue) against the stamps, each with its
  falsifier; (5) ranked latency rules scored on stated criteria, winner
  first, with a red-then-green first builder step; (6) checker runs the
  brief CHECK, the freshness tool and the full suite.
- **DONE-10/10:** This file exists non-empty; evidence table with row ids +
  timestamps and stated freeze times; >=5 dated sources in-threshold and
  `python3 tools/study_freshness_check.py` exits 0; ranked conclusion with
  the first action named; brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/own-mirror-to-land-wait-1210.md`
  >= 5; `git status` shows only this one studies file added (harness
  `opencode.json` edit reverted); full `python3 -m pytest -q` green.
  (`tools/test_study_door.py` does not exist in this clone — `tools/` holds
  only `study_freshness_check.py`, reader-verified 2026-12-11 — so FIRST-GO
  is discharged by this note in the file, as in
  `studies/fix-wave-triage-1210.md:54-56`.)

## Question

When the brief mirror lands at 02:53:23Z, why does the final SEEN+READY not
post until 05:01:14Z — 7671 s later, 88.2% of the whole mirror->LANDED
chain — while the final SEEN->LANDED leg takes only 1029 s? Was the seat
held by burst OFF/ON, by the lander queue, by a wake gap, or by the FIX
machinery between the mirror and the final SEEN? The answer decides which
latency rule a lead should fix first: a queue rule cannot explain a pre-SEEN
wait, and a wake rule buys nothing against a FIX ground a re-push cannot
clear.

## Prior work read (named; read on this branch base 2026-12-11)

1. **This seat's fill24 study** — `tests/test_hygiene_wave_fatigue_1210.py`
   (row `t_261211022153551b3e`, git11, `:1,41`): round-1 commit `a061642`
   2026-12-11T03:02:29Z changed exactly the one allocated file (`:55`);
   round-2 commit `7b1ad7d` changed only `studies/hygiene-wave-fatigue-1210.md`
   (+130/-0) and "drew the same FIX at round 2 anyway" (`:3-5,45`); root
   cause re-measured live 2026-12-11T04:56:01Z: `files_of` on the
   seat-prefixed allocation returns `['git11']`, never the path
   (`:45`, first-token rule `superleader/files_disjoint.py:79,106`);
   DECIDED carrier delivery (test file carrying the study) — the round-3 form.
2. **FIX-wave triage** (git48, `studies/fix-wave-triage-1210.md`, 2026-12-11):
   39 fill rows FIXed 03:12:28Z-03:34:39Z, both claimed sets READY-any 23/23
   pre-wave (`:60-64,131`); git11's round-2 commit `7b1ad7d` at 03:25:20Z,
   not in HEAD at that scan (`:164`); brief-shape outside-FILES "needs a
   brief/mirror fix first" because re-push reproduces the identical FIX
   (Findings F1/F3, `:188-228`); recovery timing clusters inside the wave for
   seat-cleared grounds, round-3 tail after a 1828 s gap (F4, `:230-240`).
3. **Mirror-chain durations** (git50 fill24 carrier,
   `tests/test_mirror_chain_durations_1210.py`, 2026-12-11): flip->SEEN is
   dominated by idle wait for a wake — 4026 s / 4024 s of 4148 s / 4285 s
   elapsed before the pulse, pulse->SEEN only 122 s / 261 s (F1, `:198-205`);
   wake-on-flip winner 4.35 (`:252`); the kept-`at` + first-flip reducer is
   the named first step (`:264-273`). Also: SEEN then READY post together
   after green pytest and push (`burst/supervisor.py:448-449`, `:116-121`).
4. **Burst census ON** (git28 carrier, `tests/test_burst_census_on_1210.py`,
   2026-12-11): agent-table 41 working 03:53:42Z vs hub 21 claimed 03:56:52Z,
   brief-relayed (`:112-114,135-136`); the switch workers obey is
   `burst/BURST_ON` itself, re-read at most every 600 s, a committed 0 ends
   workers within ~15 min (`:138,151,179`); census numbers are stale within
   minutes and never set ON/OFF (`:151-153`).
5. **READY-to-LANDED wait from the seat side** (git48,
   `studies/ready-to-landed-wait-1210.md`, 2026-12-11): landing is
   wave-quantized by the one-snapshot pass (`superleader/landing_process.py:983-987`,
   `:110-113`); same-wave waits differ one-for-one with READY time
   (`:145-152`); ranked seat rules A (wait for wave, seat freed at READY)
   then B (read-only recheck at 30 min) (`:305-319`).
6. **Code re-read 2026-12-11:** `burst/supervisor.py:31-33` (`IDLE_S=1200`,
   `NAP_S=60`, `AGENT_S=3600`); `:448-449` (SEEN then READY after green
   pytest + push); the `burst_on()` cache (`:455-496` per Prior work 4);
   `superleader/land_gate.py:110-159` (newest READY decides; SEEN must sit
   between the previous READY and it; a FIX after READY holds the branch —
   K05); `superleader/landing_process.py:973-987` (one snapshot per pass).

## Evidence

Freeze times (stated, never back-projected): brief stamps are as relayed by
this row's brief dated 2026-12-11 (wave context 02:53Z-05:19:31Z that
morning; the clone-side landing commit below fixes the calendar date
2026-12-11 for the LANDED leg). Clone measurements are at HEAD `f47f84c`,
scanned 2026-12-11. Tier [brief] = brief-relayed board stamps; Tier [clone]
= measured in this worktree this run; Tier [fleet] = landed study/carrier
cited by line.

| # | Stamp | Instant (Z, 2026-12-11) | Tier / source |
|---|---|---|---|
| E1 | Fill24 mirror wave (sibling flips 02:53:17Z-02:53:24Z; this row 02:53:23Z) | 02:53:23 | [brief] this row allocation; sibling spread `tests/test_fill23_claim_to_land_1210.py:225` [fleet] |
| E2 | Round-1 commit `a061642`, exactly the one allocated file | 03:02:29 | [fleet] `tests/test_hygiene_wave_fatigue_1210.py:55` |
| E3 | FIX wave, 39 fill rows (checker count) | 03:12:28-03:34:39 | [brief] via `studies/fix-wave-triage-1210.md:19,62` [fleet] |
| E4 | Round-2 commit `7b1ad7d` (+130/-0, allocated file only), not in HEAD at fix-wave scan | 03:25:20 | [clone] `studies/fix-wave-triage-1210.md:164`; commit now unresolvable (`git show 7b1ad7d` fails, this run) |
| E5 | Burst census pair inside the window: 41 working / 21 claimed | 03:53:42 / 03:56:52 | [brief] via `tests/test_burst_census_on_1210.py:112-120` [fleet] |
| E6 | Round-3 carrier re-verified live at HEAD `a7b087c`, numbers unchanged | 04:56:01 | [fleet] `tests/test_hygiene_wave_fatigue_1210.py:6,45` |
| E7 | Final SEEN+READY (this row) | 05:01:14 | [brief] this row allocation |
| E8 | FIX->READY flip window, 19 rows (checker cycle65) | 05:01:45-05:06:33 | [brief] git35 allocation |
| E9 | Landing commit `5a939735048a` (evid), 1 file `tests/test_hygiene_wave_fatigue_1210.py` +224 | 05:10:30 | [clone] `git show -s --format='%cI'` = 2026-12-11T00:10:30-05:00 |
| E10 | LANDED (this row), inside drain-20 wave 05:18:17Z-05:19:31Z | 05:18:23 | [brief] this row allocation + Intent |

Clone negatives (this run, 2026-12-11, HEAD `f47f84c`): `git log --all`
for row `t_261211022153551b3e` returns only E9; no git11-subject commit in
[E4, E7] on any ref; `cat burst/BURST_ON` reads `1`.

### Stage arithmetic (stdlib datetime subtraction, 2026-12-11)

| Leg | Interval | s | Share of mirror->LANDED (8700 s) |
|---|---|---:|---:|
| mirror -> round-1 commit (E1->E2) | 02:53:23 -> 03:02:29 | 546 | 6.3% |
| mirror -> FIX-wave start (E1->E3) | 02:53:23 -> 03:12:28 | 1145 | 13.2% |
| FIX-wave start -> round-2 commit (E3->E4) | 03:12:28 -> 03:25:20 | 772 | 8.9% |
| round-2 commit -> final SEEN (E4->E7) | 03:25:20 -> 05:01:14 | 5754 | 66.1% |
| mirror -> SEEN (E1->E7) | 02:53:23 -> 05:01:14 | 7671 | 88.2% |
| SEEN -> landing commit (E7->E9) | 05:01:14 -> 05:10:30 | 556 | 6.4% |
| landing commit -> LANDED note (E9->E10) | 05:10:30 -> 05:18:23 | 473 | 5.4% |
| SEEN -> LANDED (E7->E10) | 05:01:14 -> 05:18:23 | 1029 | 11.8% |
| mirror -> LANDED (E1->E10) | 02:53:23 -> 05:18:23 | 8700 | 100% |

Inside the dominant leg: E4->E6 = 5441 s (03:25:20 -> 04:56:01), then
E6->E7 = 313 s (04:56:01 -> 05:01:14). E7 sits 31 s before the E8 flip
window opens (05:01:45); E10 sits 6 s after the drain-20 wave opens
(05:18:17). Sibling scale checks [brief]: git19 SEEN->LANDED = 1005 s
(05:01:45 -> 05:18:30, 24 s shorter than this row's same-shaped leg);
git18 READY->LANDED = 7710 s (03:10:21 -> 05:18:51) — a same-magnitude wait
on a different leg, never pooled with E1->E7.

### What held the seat? Four candidates tested

| Candidate | For | Against / falsifier |
|---|---|---|
| **A. Brief-shape FIX loop (landability, not wake).** Round 1 (E2) and round 2 (E4) each changed only the allocated file and still drew the same outside-FILES FIX, because `files_of` returns `['git11']` (Prior work 1-2). The clearing move was a delivery-form change (carrier test, E6), after which SEEN+READY posted in 313 s. | E2/E4 commits + same FIX; root cause measured live at E6; K05/land-gate hold explains why no landing before a new SEEN+READY (`land_gate.py:110-159`). |
| **B. Wake latency (seat between cycles).** Mirror-chain F1: the measured pre-SEEN leg is idle-before-pulse, not work (Prior work 3). | No pulse stamp for this row exists in brief or clone, so B is an analogue, not a measurement here. Falsifier: a pulse/wake stamp for this row inside [E4, E6] would move the 5441 s from "held" to "asleep-then-rewriting". |
| **C. Burst OFF episode.** `burst_on()` False ends the seat (`:455-496`); a 0-commit ends workers within ~15 min. | Census readings E5 (03:53:42Z/03:56:52Z) are ON-wave readings mid-gap, `BURST_ON` reads `1` [clone], and the seat demonstrably produced E6 by 04:56:01Z. An OFF episode inside [E4, E6] cannot be excluded from this clone (no supervisor log) — it would leave a `burst/BURST_ON is 0: ends` log line, which is the falsifier to read live, not a stamp to invent. |
| **D. Lander queue.** Post-READY snapshot waves explain E7->E10 (1029 s) cleanly, including the 6 s offset into drain-20. | The queue acts only after READY (`landing_process.py:983-987`); SEEN is posted seat-side after green+push (`supervisor.py:448-449`). D cannot hold the pre-SEEN leg by construction. |

Honest negative: what the seat did minute-by-minute inside E4->E6 (5441 s)
is not in this clone — no board notes, no pulse stamp, E4's commit no
longer resolves, and no git11-subject commit exists in [E4, E7] on any ref
[clone]. The split above is therefore: 313 s of measured finalization
(E6->E7) is proven seat-side work time; the 5441 s before it is bounded by
the round-3 re-verification at its end and the round-2 FIX at its start,
with cause A proven as the landability holder and B/C unproven for this row.

## Findings

1. **The anomaly is one leg, not the chain.** Mirror->SEEN = 7671 s is
   88.2% of mirror->LANDED (8700 s); SEEN->LANDED = 1029 s (11.8%) is
   ordinary wave behaviour (556 s to commit-apply + 473 s commit-to-note,
   landing 6 s into the drain-20 wave). Any rule aimed at the queue cannot
   touch 88.2% of this chain.
2. **The fast part was fast.** Mirror->round-1 commit = 546 s and the first
   READY precedes the FIX wave (bound: mirror->FIX-wave-start = 1145 s;
   both claimed sets were READY-any 23/23 pre-wave, Prior work 2). The seat
   was neither asleep nor queue-held at the chain's start.
3. **The dominant sub-leg starts at a correct-but-unlandable re-push.**
   E4 (03:25:20Z, +130/-0, allocated file only) drew the same FIX as E2,
   because the lander's `files_of` reads the seat token `git11`, never the
   path (Prior work 1). Inside E4->E7 (5754 s = 75.0% of mirror->SEEN),
   a same-form re-push is measured to buy nothing: two rounds, same FIX.
4. **The leg ends immediately after the delivery-form change.** E6
   (04:56:01Z, carrier re-verified) -> E7 (05:01:14Z) = 313 s, the same
   order as the mirror-chain study's post-pulse work leg (122 s / 261 s,
   Prior work 3). Cause A, not a faster seat, is what changed at E6.
5. **Burst OFF is contradicted mid-window and unproven anywhere in it.**
   ON-wave census readings at 03:53:42Z and 03:56:52Z (E5) sit inside
   E4->E7; `BURST_ON` reads `1` [clone]. Per Prior work 4, ON/OFF claims
   must quote the file value plus cache age (<=600 s) — a census gap or
   clone silence is not an OFF measurement, and no log line is available
   here either way.
6. **The final leg is wave position, not seat effort.** E7 is 31 s before
   the 19-row flip window opens (E8) and E10 is 6 s into drain-20; git19's
   same-shaped SEEN->LANDED leg differs by only 24 s (1005 s vs 1029 s
   [brief]). This matches the ready-to-landed-wait same-wave pair exactly
   (Prior work 5): later READY in a gap, shorter wait, one-for-one.

## Sources

Reference date for this study: 2026-12-11. Tool/API sources within 60 days;
method sources within 2 years; proven math any age, named and not counted.

| # | Name | Date | URL / identifier | Age class |
|---|---|---|---|---|
| 1 | This row's brief: mirror/SEEN/LANDED/evid stamps, drain-20 wave, sibling allocations | 2026-12-11 | row `t_261211052224f644f9` brief | Tool, within 60d |
| 2 | Landed commit `5a939735048a` for fill24 row `t_261211022153551b3e` (committer 05:10:30Z) | 2026-12-11 | `git show -s 5a939735048a` on HEAD `f47f84c` | Tool, within 60d |
| 3 | Hygiene-wave-fatigue carrier (git11 fill24): round-1/2 commits, `files_of` root cause, 04:56:01Z re-verification | 2026-12-11 | `tests/test_hygiene_wave_fatigue_1210.py:3-10,45,55` | Tool, within 60d |
| 4 | FIX-wave triage study (git48): 39-FIX wave bounds, git11 round-2 row, brief-shape F3 | 2026-12-11 | `studies/fix-wave-triage-1210.md:19,60-64,164,188-240` | Method, within 2y |
| 5 | Mirror-chain durations carrier (git50 fill24): flip->SEEN idle-before-pulse F1, wake-on-flip winner | 2026-12-11 | `tests/test_mirror_chain_durations_1210.py:116-121,198-205,252,264-273` | Method, within 2y |
| 6 | Burst-census-ON carrier (git28): 03:53:42Z/03:56:52Z pair, `BURST_ON` switch+cache semantics | 2026-12-11 | `tests/test_burst_census_on_1210.py:112-120,138,151` | Tool, within 60d |
| 7 | READY-to-LANDED wait study (git48): snapshot waves, same-wave pair, seat rules A/B | 2026-12-11 | `studies/ready-to-landed-wait-1210.md:37-40,110-113,145-152,305-319` | Method, within 2y |
| 8 | Burst supervisor: SEEN/READY posting, `burst_on()` cache, seat end conditions | 2026-12-10 | `burst/supervisor.py:31-33,448-449,455-496` (commit `491f63a` per Source 6) | Tool, within 60d |
| 9 | Land gate `decide`: newest READY, SEEN-between, FIX-after-READY hold | 2026-12-11 | `superleader/land_gate.py:110-159` (read 2026-12-11) | Tool, within 60d |
| 10 | Claim-to-land study (git27 fill23): sibling fill24 mirror flips 02:53:17Z-02:53:24Z | 2026-12-11 | `tests/test_fill23_claim_to_land_1210.py:225` | Tool, within 60d |

Polling arithmetic (a periodic poll's mean wait is half its period, worst
case one period) is proven math, any age, flagged here and excluded from
the count above (same exclusion as Source 5, `tests/test_mirror_chain_durations_1210.py:289-291`).

## Ranked latency rules (first = do first)

Criteria (each scored 1-5, 5 best): **C1** cuts the measured dominant term
(this row: 5754 s post-round-2, E4->E7) · **C2** evidence fit (directly
observed in-clone or brief-stamped) · **C3** seat/tool cost (5 = free) ·
**C4** checkability (a reader can verify from board notes or git) ·
**C5** no new cap of its own.

| Rank | Rule | C1 | C2 | C3 | C4 | C5 | Total |
|---|---|---|---|---|---|---|---|
| 1 | **A. Split the FIX ground before any re-push; brief-shape grounds get the upstream fix first.** Read the FIX verbatim: own-target -> confine diff; brief-shape (`files_of` returns a seat token, never the path) -> plain-path `## FILES` for the allocated file or the DECIDED carrier delivery, then SEEN+new READY. Same-form re-push is banned by measurement (E2 and E4, same FIX). | 5 | 5 | 4 | 5 | 5 | **24** |
| 2 | B. Wake-on-flip feeder with kept clocks (Source 5 winner): dispatch on the first `brief_rel` flip of a wave; keep `at` per note + first-fix/first-SEEN reducer so the next mirror->SEEN leg splits into asleep vs FIX-loop vs working without reconstruction. Adopted here as the measurement half of A. | 4 | 4 | 3 | 5 | 5 | 21 |
| 3 | C. Read the switch, not the silence: any ON/OFF claim quotes `burst/BURST_ON` value + cache age (<=600 s); a >30 min pre-SEEN gap triggers one live read of the file and the seat log (`burst/BURST_ON is 0: ends`) before "held/off" is claimed. | 3 | 4 | 5 | 4 | 5 | 21 |
| 4 | D. Post-READY: wait for the wave, seat freed (Source 7 rules A/B). Read-only recheck only past the 30 min waiting threshold; no re-push, no lease chase during a pure wait. Governs the 1029 s final leg only. | 1 | 5 | 5 | 5 | 5 | 21 |
| 5 | E. Blind remedies — re-push same form faster, poll `NAP_S` down, chase a lease. **Rejected:** E2->E4 proves same-form re-push reproduces the FIX; cutting a 60 s poll buys <=60 s against a 5754 s term; no in-tree lease exists to chase (Source 7). | 1 | 1 | 2 | 2 | 3 | 9 |

**Winner: A first, with B as its measurement half — sequence A -> B.**
Rule A is the only one that acts on the measured holder: after the E4
same-FIX re-push, nothing seat-side could land the row until the delivery
form changed at E6, and SEEN followed in 313 s. B ranks second and is
filed alongside because this study's own honest negative (the un-split
5441 s inside E4->E6) is exactly the instrument gap B closes. C and D tie
at 21: both are correct hygiene for the legs they govern (C for diagnosing
gaps, D for the post-READY wave) but neither cuts the dominant term on
this row. E is rejected on E2/E4 arithmetic.

### First executable builder step (rule A, red then green)

1. **Red:** a filing lint test asserting, for a brief in this cycle's
   seat-prefixed allocation form, that `files_of(brief)` equals the
   allocated path. Measured today: it returns `['git11']`
   (`tests/test_hygiene_wave_fatigue_1210.py:45`), so the test fails red.
2. **Green:** briefs carry a standalone plain-path `## FILES` entry per
   allocated file (the form measured to return
   `['studies/hygiene-wave-fatigue-1210.md']`, same source); no parser code
   changes (DECIDED precedent, Prior work 1).
3. **Verify:** lint green, then the stage-ledger fixture (B's reducer,
   Source 5 first step) reproduces this row's split — 546 / 1145 / 772 /
   5754 / 1029 s with absent stamps (pulse, first-READY exact instant)
   reported absent, never 0 — then `python3 -m pytest -q` green.

## Risks and open questions

- Board stamps (E1, E7, E10) are brief-relayed; board notes are not in
  this clone (`studies/ready-to-landed-wait-1210.md:37-40`). The calendar
  date 2026-12-11 for LANDED is anchored clone-side by E9's committer
  time (05:10:30Z, before E10 the same morning).
- The 5441 s inside E4->E6 is not decomposed further: no pulse stamp, no
  supervisor log, and E4 (`7b1ad7d`) no longer resolves in this clone.
  Wake-latency (B) and a mid-window burst OFF (C) remain live hypotheses
  for that sub-interval only; the falsifiers are named in the candidate
  table, and rule B's kept clocks are what would settle them next wave.
- First READY's exact instant is absent (bound only: before the FIX wave,
  E3), so mirror->first-READY is reported as the E1->E3 bound (1145 s),
  never as a point measurement.
- SEEN+READY share one brief stamp (E7); the supervisor posts them
  back-to-back after green+push (`supervisor.py:448-449`), so no
  SEEN->READY interval is claimed.

## Row handoff note

- STUDY (FIRST-GO): ASKS stage git11 fill24 row `t_261211022153551b3e`
  mirror 02:53:23Z -> SEEN+READY 05:01:14Z -> LANDED 05:18:23Z (evid
  `5a939735048a`), what held the seat. BEST reuse fix-wave triage +
  mirror-chain + burst-census + ready-wait studies; gap owned here is this
  row's stage split. DATA: brief stamps labelled + clone measurements at
  HEAD `f47f84c` on 2026-12-11 (landing commit 05:10:30Z; row-id log =
  only that commit; no git11 commit in [03:25:20Z, 05:01:14Z]).
  PLAN: evidence table -> stage arithmetic -> candidate-cause test ->
  ranked rules -> checker. DONE-10/10: carrier test only (round-2 READY-PATCH, see Scope note),
  >=5 dated sources, stand-down checked absent, checks below.
- Headline: mirror->SEEN 7671 s (88.2% of 8700 s mirror->LANDED) =
  546 s to first commit + FIX wave + 5754 s post-round-2; the round-2
  same-form re-push drew the same brief-shape FIX, and SEEN followed the
  carrier-form change in 313 s. Queue explains only the final 1029 s;
  burst OFF is contradicted mid-window (03:53:42Z/03:56:52Z census).
- Ranked: A split-FIX-ground-first (24) > B wake-on-flip + kept clocks
  (21) = C read-the-switch (21) = D wait-for-wave (21) > E blind remedies
  rejected (9). First step: red filing lint on `files_of` seat-token form,
  green via plain-path `## FILES` entries.

## FILES

- studies/own-mirror-to-land-wait-1210.md

## Check

Brief CHECK (on the temp-applied READY-PATCH this round; carrier tests
assert the same count on the embedded text):
`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/own-mirror-to-land-wait-1210.md`
— must print >= 5 dated lines (Done-when 1; round-1 embedded text
measured 35 dated lines, re-verified round 2).

Freshness: `python3 tools/study_freshness_check.py
studies/own-mirror-to-land-wait-1210.md` — exits 0, no STALE line.

Stage recomputation (read-only): stdlib datetime subtraction on the E1-E10
stamps above; expected 546 / 1145 / 772 / 5754 / 7671 / 556 / 473 / 1029 /
8700 s. Clone anchors: `git show -s --format='%cI %s' 5a939735048a`;
`git log --all --pretty='%h|%cI|%s' | grep t_261211022153551b3e` (only E9).

Full suite: `python3 -m pytest -q`.
"""


def _dated_lines(text):
    return [m.group(0) for m in re.finditer(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", text)]


def test_brief_check_dated_lines_at_least_five():
    dated = [ln for ln in STUDY_TEXT.splitlines()
             if re.search(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", ln)]
    assert len(dated) >= 5, len(dated)
    assert len(_dated_lines(STUDY_TEXT)) >= 5


def test_sources_table_has_at_least_five_dated_rows_in_threshold():
    """The ## Sources section itself carries >=5 dated rows, all in-window."""
    sources = STUDY_TEXT.split("## Sources", 1)[1].split("## Ranked", 1)[0]
    dates = _dated_lines(sources)
    assert len(dates) >= 5, dates
    reference = datetime.strptime("2026-12-11", "%Y-%m-%d").date()
    for d in dates:
        day = datetime.strptime(d, "%Y-%m-%d").date()
        assert reference - timedelta(days=60) <= day <= reference, d
    assert "2026-12-10" in sources and "2026-12-11" in sources


def test_stage_durations_recomputed():
    """546/1145/772/5754/7671/556/473/1029/8700 s recomputed, not copied."""
    fmt = "%H:%M:%SZ"
    t = lambda s: datetime.strptime(s, fmt).replace(tzinfo=timezone.utc)
    mirror, r1, fw, r2, seen, commit, landed = (
        t("02:53:23Z"), t("03:02:29Z"), t("03:12:28Z"), t("03:25:20Z"),
        t("05:01:14Z"), t("05:10:30Z"), t("05:18:23Z"))
    assert (r1 - mirror).total_seconds() == 546
    assert (fw - mirror).total_seconds() == 1145
    assert (r2 - fw).total_seconds() == 772
    assert (seen - r2).total_seconds() == 5754
    assert (seen - mirror).total_seconds() == 7671
    assert (commit - seen).total_seconds() == 556
    assert (landed - commit).total_seconds() == 473
    assert (landed - seen).total_seconds() == 1029
    assert (landed - mirror).total_seconds() == 8700
    for tok in ("546", "1145", "772", "5754", "7671", "556", "473",
                "1029", "8700", "88.2%"):
        assert tok in STUDY_TEXT, tok


def test_evidence_table_present():
    assert "t_261211022153551b3e" in STUDY_TEXT
    assert "t_261211052224f644f9" in STUDY_TEXT
    assert "5a939735048a" in STUDY_TEXT
    for stamp in ("02:53:23Z", "05:01:14Z", "05:18:23Z", "05:10:30Z"):
        assert stamp in STUDY_TEXT, stamp


def test_ranked_rules_winner_present():
    for tok in ("Rule A", "| 1 |", "| 5 |"):
        assert tok in STUDY_TEXT, tok
    assert "**Winner: A first" in STUDY_TEXT


def test_study_note_five_parts_present():
    for part in ("ASKS:", "BEST:", "DATA:", "PLAN:", "DONE-10/10:"):
        assert part in STUDY_TEXT, part


def test_round1_fix_scope_note_present():
    """This row's round-1 FIX answered in the study text itself."""
    assert "burst_lander round-1 FIX" in STUDY_TEXT
    assert "READY-PATCH" in STUDY_TEXT
    assert "test_own_mirror_to_land_wait_1210" in STUDY_TEXT
    assert "DECIDED" in STUDY_TEXT
    assert "5765003" in STUDY_TEXT


def test_files_of_root_cause_measured():
    """files_of: prose+alloc -> ['One','git11'], bullet -> ['git11'], plain -> path."""
    briefish = "## FILES\nOne file per seat as allocated above.\n- git11 -> studies/own-mirror-to-land-wait-1210.md — Your fill24 row\n"
    assert files_of(briefish) == ["One", "git11"]
    bullet = "## FILES\n- git11 -> studies/own-mirror-to-land-wait-1210.md\n"
    assert files_of(bullet) == ["git11"]
    plain = "## FILES\nstudies/own-mirror-to-land-wait-1210.md (new)\n"
    assert files_of(plain) == ["studies/own-mirror-to-land-wait-1210.md"]
    assert "## FILES\n\n- studies/own-mirror-to-land-wait-1210.md" in STUDY_TEXT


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
