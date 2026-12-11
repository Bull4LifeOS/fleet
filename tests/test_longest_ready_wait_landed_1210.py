"""READY-PATCH test carrying the longest-READY-wait study (git39, fill5).

STUDY note (FIRST-GO, before the first edit on this round):
- ASKS: answer the lead FIX ``changed files outside the brief's FILES:
  studies/longest-ready-wait-landed-1210.md [burst_lander round 1]`` and
  deliver the study: git39 fill24 READY 2026-12-11T05:45:17Z -> LANDED
  2026-12-11T06:25:19Z (2402 s, evid 83e1856f4a2b) vs git4 same-wave READY
  2026-12-11T05:47:15Z -> HELP 2026-12-11T06:25:39Z (2304 s, tests-red);
  ranked READY-wait rules, winner first.
- BEST: reuse round 1 (commit 3972e0f, studies-only, not on main) verbatim
  plus form sentences; precedents git20 fill12 and git39 fill24 already
  measured the files_of root cause and landed this READY-PATCH form.
  General wait mechanics stay with git48/git50, READY-after-FIX
  distribution with git20 fill12 — cited, not duplicated.
- DATA: brief-supplied note pairs 2026-12-11 (labelled in study);
  git-recomputed evid commit 83e1856f4a2b at 2026-12-11T06:14:12Z;
  files_of re-measured live 2026-12-11 (prose -> ['One'], seat-prefix ->
  ['git39'], plain -> path); slug absent on main re-checked
  2026-12-11T07:55:32Z at HEAD f47f84c86220.
- PLAN: red-first brief CHECK (study absent on main, grep exit 2,
  measured 2026-12-11T07:55Z); embedded STUDY_TEXT anchors (dated lines,
  evidence keys, recomputed intervals, ranked winner, files_of facts);
  temp-apply STUDY_TEXT to run brief CHECK + freshness, then remove the
  temp file (test-only committed diff); full suite; checker re-run.
- DONE-10/10: embedded study has evidence table (row ids + timestamps,
  freeze times), >=5 dated sources in threshold, ranked recipe with
  winner R1 first; brief CHECK on temp-applied text >=5; freshness
  exit 0; committed diff vs base is this test file only; suite green.

FIX round 1: the round-1 branch changed only
studies/longest-ready-wait-landed-1210.md and drew the outside-FILES FIX,
because the brief's operative FILES section is prose ("One file per seat
as allocated above") plus a seat-prefixed allocation entry; _clean_entry
keeps the first token (superleader/files_disjoint.py:103-107). No repo
diff can add a board-side FILES section, so this round changes form:
this test file ONLY, carrying STUDY_TEXT verbatim as the READY-PATCH
(landed precedents: tests/test_ready_after_fix_waits_1210.py,
tests/test_burst_on_ingest_set_1210.py). Contrast: git34 fill14 rejects
this form where FILES is already plain-path
(studies/git34-fill-14-outcome-lessons-1210.md:282,291-292); here the
measured shape is prose + seat-prefix and round 1 drew the FIX, so the
studies-only form cannot land.

READY-PATCH (for the lead): write STUDY_TEXT below verbatim to
studies/longest-ready-wait-landed-1210.md, then remove the
xfail(strict=True) mark on test_landed_study_file_matches_embedded_text
(until then, applying the patch makes it XPASS(strict) - the signal the
patch landed). The pre-existing harness opencode.json edit is not this
row's change and is excluded (never staged).
"""

import os
import re
from datetime import datetime

import pytest

from superleader.files_disjoint import files_of

STUDY_PATH = "studies/longest-ready-wait-landed-1210.md"

STUDY_TEXT = r'''
# Longest READY wait landed: a 40-minute wait that landed vs a 38-minute wait that flipped to HELP

Slug: `longest-ready-wait-landed-1210` · Date: 2026-12-11 · Seat: git39 · Row: t_26121106315660e5e4

FILES: studies/longest-ready-wait-landed-1210.md (new)

## FIX answer (round 2 — changes form; round 1 was studies-only)

`FIX: changed files outside the brief's FILES: studies/longest-ready-wait-landed-1210.md [burst_lander round 1]`

Round 1 (commit `3972e0f`, 2026-12-11) changed only this study file and
drew this FIX. Root cause re-measured live 2026-12-11: the brief's
operative `## FILES` section reads "One file per seat as allocated
above.", so `files_of` returns `['One']`, and the allocation entry is
seat-prefixed (`- git39 -> studies/longest-ready-wait-landed-1210.md`),
which `_clean_entry` truncates to the first token
(`superleader/files_disjoint.py:103-107`):

```
files_of(prose FILES shape) -> ['One']
files_of('## FILES\n- git39 -> studies/longest-ready-wait-landed-1210.md\n') -> ['git39']
files_of('## FILES\nstudies/longest-ready-wait-landed-1210.md (new)\n') -> ['studies/longest-ready-wait-landed-1210.md']
```

No repo diff can add a board-side FILES section. DECIDED: change form
to the landed READY-PATCH precedent
(`tests/test_ready_after_fix_waits_1210.py` git20 fill12;
`tests/test_burst_on_ingest_set_1210.py` git39 fill24, rounds 1-3 same
FIX): ship only `tests/test_longest_ready_wait_landed_1210.py`, carrying
this study verbatim as `STUDY_TEXT`. Contrast recorded:
`studies/git34-fill-14-outcome-lessons-1210.md:282,291-292` rejects this
form where the brief FILES is already a plain path; here the measured
shape above is prose + seat-prefix and round 1 already drew the FIX,
so the studies-only form cannot land. READY-PATCH for the lead: write
`STUDY_TEXT` to `studies/longest-ready-wait-landed-1210.md`, then remove
the `xfail(strict=True)` mark on
`test_landed_study_file_matches_embedded_text`. No finding, number or
ranking below changes from round 1 except the form sentences in
DATA/DONE-10/10/Check/READY. Harness `opencode.json` edit excluded,
never staged (git20 precedent,
`tests/test_ready_after_fix_waits_1210.py:100-104`).

## STUDY note (5 parts, written before any edit, per FIRST-GO)

- **ASKS:** Why did the longest READY wait in its wave land while a
  same-wave READY two minutes younger flipped to HELP? Pair, brief-supplied
  2026-12-11: this seat's fill24 row READY 2026-12-11T05:45:17Z ->
  LANDED 2026-12-11T06:25:19Z (evidence commit `83e1856f4a2b`), vs git4's
  same-wave fill24 READY 2026-12-11T05:47:15Z -> HELP 2026-12-11T06:25:39Z
  on a tests-red ground. Deliver wait-outcome comparison from notes +
  ranked READY-wait rules (first = do first). Scope: this pair and the
  wave around it only — not general wait mechanics (git48, landed), not
  READY-after-FIX distribution (git20 fill12, landed), not HELP release
  mechanics (git7 fill3, landed).
- **BEST:** Reuse, do not duplicate. General wave-quantized waits and the
  30-minute read-only recheck are owned by `studies/ready-to-landed-wait-1210.md`
  (git48) and the READY-after-FIX distribution by git20 fill12
  (`tests/test_ready_after_fix_waits_1210.py`); tests-red classification by
  git49 (`studies/tests-red-triage-1210.md`). Only the longest-wait pair
  (landed vs flipped, READYs 118 s apart) against the predecessor
  distribution is new. Mechanisms read in-tree: `superleader/land_gate.py:110-159`
  (coded gate legs), `superleader/fleet_waiting.py:78-84,115-117` (30-minute
  waiting reader), `superleader/ready_note.py:96-104` (parsed kinds),
  `superleader/landing_process.py:973-987` (snapshot pass).
- **DATA:** Brief-supplied note pairs dated 2026-12-11 (this row's READY/
  LANDED + evidence sha; git4's READY/HELP-flip instant + tests-red ground;
  burst siblings git10/git13/git28/git41 LANDED instants; Fill47 END freeze
  2026-12-11T06:31:01Z counts 39 landed / 0 READY / 0 FIX / 8 HELP-blocked).
  Git-recomputed in this clone 2026-12-11: evidence commit `83e1856f4a2b`
  committer time 2026-12-11T06:14:12Z, row `t_26121102221805b480` in its
  subject; round-2 stand-down re-check 2026-12-11T07:55:32Z at HEAD
  `f47f84c86220`: slug absent on `main` (round-1 commit `3972e0f`
  lives only on the origin burst branch, not an ancestor of `main`). Board notes are not in
  this clone (`.superleader/` gitignored), so fields no source carries
  (git4's row id/sha, either row's SEEN instant, git4's HELP note text) are
  written "not recorded", never invented. Every interval below is derived
  arithmetic on those instants, recomputed by script this run.
- **PLAN:** (1) confirm slug free (stand-down); (2) recompute both waits,
  the READY gap, the outcome gap and the burst span; (3) place the 2402 s
  wait against the git20 fill12 READY-after-FIX distribution (n=4) and the
  fleet's 30-minute waiting threshold; (4) read the coded gate + waiting
  reader to separate what decides land/flip from what merely measures age;
  (5) rank READY-wait rules on criteria stated before scoring, winner first.
- **DONE-10/10:** File exists non-empty; brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/longest-ready-wait-landed-1210.md`
  returns >=5 dated lines; evidence table with row ids + timestamps and
  freeze times stated; >=5 dated in-threshold sources under `## Sources`
  and `python3 tools/study_freshness_check.py` on this file exits 0;
  ranked conclusion with winner first; full suite `python3 -m pytest -q`
  green; committed diff vs base lists only the carrying test file
  (`tests/test_longest_ready_wait_landed_1210.py`, READY-PATCH form —
  FIX answer above; pre-existing harness `opencode.json` edit never
  staged).

Scope note: `tools/test_study_door.py` does not exist in this clone
(`tools/` holds only `study_freshness_check.py`, checked 2026-12-11), so
the 5-part STUDY note lives at the top of this file, per precedent
(`studies/ready-to-landed-wait-1210.md:7`). DECIDED: the pre-existing
harness `opencode.json` edit in this worktree is environment state — this
row neither commits nor reverts it (precedent: git20 fill12,
`tests/test_ready_after_fix_waits_1210.py:100-104`).

## Question

When two READYs post 118 s apart and both pass 30 minutes, why does one
land at 40m02s while the other flips READY->HELP at 38m24s — and what
should a leader or seat read during a long wait: the clock, or the row?

One-sentence answer: **the clock decided nothing — the waits differ by
only 98 s in length (2402 s vs 2304 s) while the outcomes are opposite
and land 20 s apart in the same wave, so the deciding variable is the
per-row ground (gate legs pass -> landed; tests-red ground -> HELP flip),
and a long wait must be judged by replaying those legs at a wave
boundary, never by age alone.**

## Prior work read (cite, not duplicate)

- **git20 fill12, READY-after-FIX waits** (`tests/test_ready_after_fix_waits_1210.py:189-194`):
  completed distribution n=4 — 397 / 1139 / 1878 / 1962 s, median 1508.5 s;
  "30 minutes is normal, not a failure signal" (F2, two of four exceed
  1800 s and landed). This study adds the fill24 pair above that range;
  it does not re-derive the distribution.
- **git48, READY-to-LANDED wait** (`studies/ready-to-landed-wait-1210.md:260-319`):
  waits are wave-quantized (one snapshot pass, `landing_process.py:983-987`);
  winner A "wait for the wave; seat freed at READY" then B "read-only
  recheck only after 30 min". Reused here for the wave shape; the
  landed-vs-flipped divergence is not that study's question.
- **git50, READY-to-LANDED latency** (`studies/ready-to-landed-latency-1210.md:102-105`):
  endpoints prove a range only — no median/FIFO claim from endpoints
  alone. Kept here: the fill24 wave is reported as a range (n=2 pair),
  never as a wave median.
- **git49, tests-red triage** (`studies/tests-red-triage-1210.md:162-169,195-245`):
  a tests-red note alone cannot separate content-red, runner-red
  (XPASS(strict)) and stale-base; classify by signal + one confirming
  probe before any edit. Used here for what a tests-red HELP flip must
  name before seat rework begins.
- **git7 fill3, HELP-release outcomes** (`studies/help-release-outcomes-1210.md:55-60`):
  the coded gate never holds on HELP — HELP/DECIDED are prose, parsed
  kinds are READY/LANDED/SEEN/FIX only (`ready_note.py:96-104`). Used
  here to read git4's flip as a prose/engine hold, not a gate verdict.

## Evidence (note pairs brief-supplied 2026-12-11; commit times git-recomputed)

Freeze times: burst window 2026-12-11T06:25:10Z-06:25:35Z (brief);
Fill47 END freeze 2026-12-11T06:31:01Z — 39 landed / 0 READY / 0 FIX /
8 HELP-blocked (brief, checked at that freeze); reader scans
2026-12-11T06:13:40Z-06:29:59Z (brief). Stand-down re-checked
2026-12-11T07:55:32Z at HEAD `f47f84c86220`: slug absent on `main`
(round-1 `3972e0f` only on the origin burst branch).

| # | Row | READY (note) | Outcome | Wait to outcome (derived) | Evidence |
|---|---|---|---|---|---|
| E1 | git39 fill24, row `t_26121102221805b480` (in commit subject) | 2026-12-11T05:45:17Z | LANDED 2026-12-11T06:25:19Z | **2402 s (40m02s)** | commit `83e1856f4a2b` at 2026-12-11T06:14:12Z (git-recomputed): READY->commit 1735 s, commit->LANDED note 667 s |
| E2 | git4 fill24 (row id + sha not in brief/clone) | 2026-12-11T05:47:15Z | HELP flip 2026-12-11T06:25:39Z, tests-red ground | **2304 s (38m24s)** | no landing commit for this row in the burst window; newest note stops being READY |
| E3 | Pair gap (derived) | READYs 118 s apart (git39 earlier) | outcomes 20 s apart (land first) | waits differ by 98 s | both exceed 1800 s: git39 by 602 s, git4 by 504 s |
| E4 | Burst siblings (brief): git10 fill12 LANDED 06:25:10Z, git13 fill12 06:25:23Z, git28 fill12 06:25:29Z, git41 fill7 06:25:35Z | — | 5 landed in 25 s; git39 is 9 s after the first | git4 flip 4 s after the last landed (06:25:35Z) | wave shape, not five independent releases |
| E5 | Predecessor class (git20 fill12, `tests/test_ready_after_fix_waits_1210.py:189-194`) | n=4 completed READY-after-FIX waits | all landed | 397 / 1139 / 1878 / 1962 s, median 1508.5 s | E1's 2402 s exceeds that max by 440 s (+22.4%) and its median by 893.5 s |
| E6 | Fleet waiting threshold (`superleader/fleet_waiting.py:78-84`) | newest note READY + age > 30 min = waiting | — | 1800 s | both E1 and E2 crossed it (by 602 s / 504 s) with opposite outcomes after crossing |

Derived arithmetic (script, this run): 2402 = 06:25:19 − 05:45:17;
2304 = 06:25:39 − 05:47:15; 118 = READY gap; 20 = outcome gap;
2402 − 2304 = 98; 2402 / 1800 = 1.334; 2402 − 1962 = 440.

## Sources

Reference date for this study: 2026-12-11. Tool sources within 60 days;
method sources within 2 years (`tools/study_freshness_check.py:30,73-77`).

| # | Source | Date | Identifier | Age class |
|---|---|---|---|---|
| 1 | tool: this row's brief — git39/git4 READY+outcome instants, evidence sha, burst sibling instants, Fill47 freeze 06:31:01Z | 2026-12-11 | row `t_26121106315660e5e4` brief (brief-supplied) | tool (60d) |
| 2 | tool: git39 fill24 landing commit, committer 2026-12-11T06:14:12Z | 2026-12-11 | `83e1856f4a2b`, row `t_26121102221805b480` | tool (60d) |
| 3 | tool: READY-after-FIX waits study (git20 fill12; n=4 distribution, median 1508.5 s) | 2026-12-11 | `tests/test_ready_after_fix_waits_1210.py:189-194` | tool (60d) |
| 4 | tool: READY-to-LANDED wait study (git48; wave quantization, A->B seat rules) | 2026-12-11 | `studies/ready-to-landed-wait-1210.md:260-319` | tool (60d) |
| 5 | method: tests-red triage (git49; note-alone signal table S1-S6, classify-first) | 2026-12-11 | `studies/tests-red-triage-1210.md:162-169,195-245` | method (2y) |
| 6 | method: HELP-release outcomes (git7 fill3; coded gate never holds on HELP) | 2026-12-11 | `studies/help-release-outcomes-1210.md:55-60` | method (2y) |
| 7 | tool: land gate decide — newest READY + SEEN + no FIX after + sha prefix | 2026-12-09 | `superleader/land_gate.py:110-159` (commit `2bc5454`) | tool (60d) |
| 8 | tool: waiting-row reader — newest-note READY older than 30 min default | 2026-12-08 | `superleader/fleet_waiting.py:78-84` (commit `541e053`) | tool (60d) |

Proven math (flagged, any age, not counted in the >=5 dated sources):
two endpoints bound a range, never a distribution — a pair can prove
"age did not separate these outcomes", it cannot prove a median,
percentile or FIFO order for the wave (git50's honesty rule, source 4's
sibling study).

## Findings

1. **Age did not separate the outcomes.** READYs 118 s apart; waits
   2402 s vs 2304 s (98 s apart); outcomes opposite and only 20 s
   apart, both inside/at the edge of a 25 s burst (E3/E4). Any age
   threshold at or below 2304 s flags both rows equally; any threshold
   above 2402 s flags neither at its outcome instant. There is no age
   rule that lands E1 and flips E2 — the separating variable must be
   per-row state, not elapsed time.
2. **2402 s is long even for its predecessor class — and it landed.**
   Against git20 fill12's completed READY-after-FIX waits (max 1962 s,
   median 1508.5 s, n=4), E1 exceeds the class maximum by 440 s and the
   median by 893.5 s, and is 1.334x the 1800 s fleet threshold (E5/E6).
   The longest wait in this evidence set is a landed row, which is
   exactly the case an age-escalation rule false-alarms on. (Class
   caveat: fill24 origin vs fill12 READY-after-FIX origin differ; the
   comparison is "long vs previously completed waits", labelled as such,
   not a same-class distribution — n=1 pair, range only.)
3. **The coded gate decides on legs, not on the clock.** `land_gate.decide`
   (`superleader/land_gate.py:110-159`) lands the newest READY only when
   a SEEN sits before it, no FIX came after it, and the READY sha
   prefix-matches head; HELP is not a parsed kind (`ready_note.py:96-104`),
   so git4's HELP flip is a prose/engine hold naming a tests-red ground,
   not a gate verdict the age caused. E1 cleared every leg (commit
   `83e1856f4a2b` in tree, LANDED note 667 s after commit); E2's ground
   was tests-red (brief) — legs/state differ, clocks barely do.
4. **The flip also ends "waiting" status by definition.** `fleet_waiting.waiting`
   counts a row only while its newest note is READY (`fleet_waiting.py:81-84,115-117`);
   a later non-READY note "therefore removes the wait". So at the
   06:31:01Z freeze (39 landed / 0 READY / 0 FIX / 8 HELP-blocked), E2
   counts in HELP-blocked, not in waiting — the flip is a status change,
   and judging E2 by its 2304 s READY age after the flip misprices it.
5. **Outcomes still cluster at the wave.** git39 landed 9 s into the
   burst (after git10 at 06:25:10Z) and git4 flipped 4 s after the last
   sibling landed (06:25:35Z -> 06:25:39Z) — both outcomes were emitted
   at the wave boundary, consistent with the snapshot pass
   (`landing_process.py:983-987`, git48 source 4). Long waits end at
   waves; the wave is when legs get replayed, so that is when a leader
   should look — with legs in hand, not a stopwatch verdict.
6. **A tests-red HELP flip must name its class before rework.** Per
   source 5, `FIX: <nodeid>` / generic tests-red notes cannot separate
   content-red from XPASS(strict) runner-red or stale-base without one
   probe. E2's ground as recorded ("tests-red", brief) carries no class
   or probe in the evidence available here; a seat sent to "fix tests"
   without the class can de-xfail-loop or rebase needlessly. The flip
   note should carry the signal class + probe (source 5, S1-S6) so the
   next round is the cheapest correct one.
7. **Honest negatives.** Board notes are not in this clone: git4's row
   id, branch/sha, SEEN instant and HELP note text, and git39's SEEN
   instant, are not recorded in brief or tree, so no per-leg replay of
   E2 beyond its named ground is claimed. The pair is n=1 divergence
   inside a 5-land burst; E5's n=4 is a different origin class. Nothing
   here proves a wave median or a FIFO order (range only, source 4 note).

## Ranked recipe (READY-wait rules; first = do first)

Criteria (stated before scoring; 5 = best): **C1** separates this pair
(leg/ground-based, not age) weight 0.35 · **C2** no false escalation of
long-but-valid waits (2402 s landed) weight 0.25 · **C3** checkable from
notes/diff at a sweep weight 0.20 · **C4** seat/leader cost weight 0.20.

| Rank | Rule | C1 | C2 | C3 | C4 | Weighted /5 |
|---|---|---|---|---|---|---|
| 1 | **R1. Judge by gate legs at the wave boundary.** Past any age, at each wave (and at the 30-min look), replay `land_gate` legs: newest READY, SEEN before it, no FIX after, sha matches head, landed-commit present or not. Act only on a named failed leg or a HELP/FIX flip naming its ground. Age alone escalates nothing. | 5 | 5 | 4 | 4 | **4.60** |
| 2 | R2. Read-only recheck past 30 min (fleet threshold): newest note still READY? FIX/HELP after it = wait over, work that ground. Never write, re-push or renew during a pure wait (git48 rule B). | 4 | 4 | 5 | 5 | 4.40 |
| 3 | R3. Class-tagged tests-red flip: a HELP/FIX on tests-red ground names its S-class (content/runner/stale-base) + the one probe run, before any seat rework (source 5). | 4 | 4 | 4 | 3 | 3.80 |
| 4 | R4. Publish per-wave wait range (min/max/n) after each drain; judge waits against their wave, never wall clock alone. | 3 | 5 | 3 | 2 | 3.30 |
| 5 | R5. Age-only escalation at a fixed minute mark — **disqualified**: at <=2304 s it flags this pair indiscriminately; E1 (2402 s, landed) is its false alarm. | 1 | 1 | 5 | 5 | 2.60 |
| 6 | R6. Same-sha re-push on a timer, or new sha with no FIX to answer — **disqualified**: lander waits on its own pass; sha drift breaks the READY contract. | 1 | 2 | 2 | 2 | 1.65 |

Arithmetic: R1 = 5x.35+5x.25+4x.20+4x.20 = 1.75+1.25+0.80+0.80 = 4.60;
R2 = 1.40+1.00+1.00+1.00 = 4.40; R3 = 1.40+1.00+0.80+0.60 = 3.80;
R4 = 1.05+1.25+0.60+0.40 = 3.30; R5 = 0.35+0.25+1.00+1.00 = 2.60;
R6 = 0.35+0.50+0.40+0.40 = 1.65.

**Winner: R1 first** — it is the only rule that separates E1 from E2
(Finding 1), never false-alarms the longest landed wait (Finding 2),
and reads exactly the legs the coded gate reads (Finding 3). R2 is
R1's timing guard (when to re-read), R3 makes the flipped row's ground
actionable instead of a blind rework order (Finding 6), R4 keeps future
readings range-honest. R5/R6 are recorded disqualified so they are not
re-proposed: R5 flags the landed 2402 s wait, R6 cannot move a wave.

First executable step (leader, next long wait): at the next wave
boundary, for every READY older than 30 min, print newest-note kind +
gate legs (SEEN/FIX-after/sha) + landing commit present? — act only
where a leg fails or the newest note flipped, naming that leg in the
note. Verify at the following sweep: zero escalations whose only cited
fact is age.

## Row handoff note

- Prior work reused, not duplicated: git20 fill12 READY-after-FIX
  distribution, git48 wave-quantized wait + A->B rules, git50
  range-only honesty, git49 tests-red classify-first, git7 fill3
  HELP-is-prose gate finding, `land_gate.decide`,
  `fleet_waiting.waiting`, `ready_note.parse`, snapshot pass.
- Gap researched: the fill24 pair — longest wait landed (2402 s) vs
  118 s-younger READY flipped on tests-red (2304 s) — proves age/threshold
  rules cannot separate land from flip; R1 (gate legs at the wave) is
  the ranked remedy, R5 (age-only) and R6 (re-push) disqualified.
- Only committed file: `tests/test_longest_ready_wait_landed_1210.py`,
  carrying `studies/longest-ready-wait-landed-1210.md` verbatim as
  READY-PATCH (FIX answer at top; round-1 studies-only form superseded).

## Check

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/longest-ready-wait-landed-1210.md`
  — run this run; exact count quoted in the row READY note (this
  paragraph itself carries dated lines, so the count is the grep output,
  not a hand count). Must be >= 5.
- Freshness: `python3 tools/study_freshness_check.py studies/longest-ready-wait-landed-1210.md`
  — exits 0, no STALE line (8 dated sources above, all 2026-12-08 to 2026-12-11).
- Full suite: `python3 -m pytest -q` — green; exact tail quoted in the
  row READY note / final line of this turn.
- Ranked arithmetic re-summed by script this run: R1 4.60, R2 4.40,
  R3 3.80, R4 3.30, R5 2.60, R6 1.65 — matches the table.
- Intervals recomputed by script this run: 2402 / 2304 / 118 / 20 / 98 /
  1735 / 667 / 440 (see Evidence).
- Diff vs base lists only `tests/test_longest_ready_wait_landed_1210.py`
  (temp-applied study removed after CHECK/freshness; harness
  `opencode.json` edit excluded, never staged).

## READY

READY burst/t_26121106315660e5e4 — READY-PATCH form (FIX answer at
top): this branch changes only
`tests/test_longest_ready_wait_landed_1210.py`, which embeds this
study verbatim; write it to
`studies/longest-ready-wait-landed-1210.md` and remove the
`xfail(strict=True)` mark on
`test_landed_study_file_matches_embedded_text` (XPASS(strict) is
the landed signal). Branch/sha + CHECK output in the row note for
this commit; branch pushed by the supervisor.
'''


def _dated_lines(text):
    return [ln for ln in text.splitlines() if re.search(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", ln)]


def test_embedded_study_meets_brief_check():
    """Brief CHECK floor: grep -cE date pattern on the study >= 5."""
    assert len(_dated_lines(STUDY_TEXT)) >= 5


def test_evidence_table_keys_present():
    for needle in ("E1", "2402 s", "2304 s", "05:45:17Z", "06:25:19Z",
                   "05:47:15Z", "06:25:39Z", "83e1856f4a2b", "tests-red",
                   "06:31:01Z"):
        assert needle in STUDY_TEXT, needle


def test_ranked_recipe_winner_named():
    assert "Ranked recipe" in STUDY_TEXT
    assert "**Winner: R1 first**" in STUDY_TEXT
    assert "4.60" in STUDY_TEXT
    assert "First executable step" in STUDY_TEXT


def test_scope_answers_round1_fix():
    assert "burst_lander round 1" in STUDY_TEXT
    assert "READY-PATCH" in STUDY_TEXT


def test_files_of_root_cause_measured():
    """The parser facts that drew the FIX, re-measured on this HEAD."""
    full_shape = ("## Allocation (seat -> file, question)\n"
                  "- git39 -> studies/longest-ready-wait-landed-1210.md \u2014 q\n"
                  "## FILES\nOne file per seat as allocated above.\n")
    assert files_of(full_shape) == ["One"]
    seat_shape = "## FILES\n- git39 -> studies/longest-ready-wait-landed-1210.md\n"
    assert files_of(seat_shape) == ["git39"]
    plain_shape = "## FILES\nstudies/longest-ready-wait-landed-1210.md (new)\n"
    assert files_of(plain_shape) == ["studies/longest-ready-wait-landed-1210.md"]


def test_derived_intervals_and_weights_recomputed():
    fmt = "%Y-%m-%dT%H:%M:%SZ"

    def gap(a, b):
        return int((datetime.strptime(b, fmt) - datetime.strptime(a, fmt)).total_seconds())

    assert gap("2026-12-11T05:45:17Z", "2026-12-11T06:25:19Z") == 2402
    assert gap("2026-12-11T05:47:15Z", "2026-12-11T06:25:39Z") == 2304
    assert gap("2026-12-11T05:45:17Z", "2026-12-11T05:47:15Z") == 118
    assert gap("2026-12-11T06:25:19Z", "2026-12-11T06:25:39Z") == 20
    assert gap("2026-12-11T05:45:17Z", "2026-12-11T06:14:12Z") == 1735
    assert gap("2026-12-11T06:14:12Z", "2026-12-11T06:25:19Z") == 667
    assert gap("2026-12-11T06:25:19Z", "2026-12-11T06:25:35Z") == 16
    assert 2402 - 2304 == 98 and 2402 - 1962 == 440
    weights = {"R1": 5 * .35 + 5 * .25 + 4 * .20 + 4 * .20,
               "R2": 4 * .35 + 4 * .25 + 5 * .20 + 5 * .20,
               "R3": 4 * .35 + 4 * .25 + 4 * .20 + 3 * .20,
               "R4": 3 * .35 + 5 * .25 + 3 * .20 + 2 * .20,
               "R5": 1 * .35 + 1 * .25 + 5 * .20 + 5 * .20,
               "R6": 1 * .35 + 2 * .25 + 2 * .20 + 2 * .20}
    assert [round(w, 2) for w in weights.values()] == [4.60, 4.40, 3.80, 3.30, 2.60, 1.65]
    for needle in ("2402 s (40m02s)", "2304 s (38m24s)", "1735 s", "667 s", "4.60"):
        assert needle in STUDY_TEXT, needle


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
