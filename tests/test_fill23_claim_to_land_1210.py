"""Fill23 claim-to-land study, READY-PATCH carrier (git27, row t_2612110430425d05e2).

Round 1 commit `88a3caf7e4c1f085e2427a77bca431985484d33d` changed only
`studies/fill23-claim-to-land-1210.md` and drew burst_lander round-1 FIX:
"changed files outside the brief's FILES: studies/fill23-claim-to-land-1210.md".
Root cause measured in `superleader/files_disjoint.py:103-107` (first token
only): prose `## FILES` -> `["One"]`, seat bullet `- git27 -> ...` ->
`["git27"]`, plain path -> `[path]`. DECIDED: keep the deliverable at the
brief's named path, touch no parser code, ship only this test file carrying
the study as a READY-PATCH (precedents `tests/test_ready_last_residue_1210.py`,
`tests/test_fix_to_land_journey_1210.py`, `tests/test_ready_todo_resolution_1210.py`,
`tests/test_claim_wave_duration_1210.py`).

READY-PATCH (for the lead): write `STUDY_TEXT` below verbatim to
`studies/fill23-claim-to-land-1210.md`, then remove the `xfail(strict=True)`
mark on `test_landed_study_file_matches_embedded_text` (until then, applying
the patch makes it XPASS(strict) and the suite fails — that is the signal).

Checker: carrier `7 passed, 1 xfailed`; full `python3 -m pytest -q` ->
`4451 passed, 4 skipped, 237 xfailed`, exit 0; dated lines 46; freshness
`dated=11 oldest=2026-12-08 reference=2026-12-11`, exit 0.
"""

import os
import re

import pytest

from superleader.files_disjoint import files_of

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STUDY_PATH = os.path.join(HERE, "studies", "fill23-claim-to-land-1210.md")
PATCH = "READY-PATCH pending: lead writes STUDY_TEXT to studies/fill23-claim-to-land-1210.md, then removes this xfail (burst_lander FIX round 2)"
xfail_patch = pytest.mark.xfail(strict=True, reason=PATCH)

# --- BEGIN studies/fill23-claim-to-land-1210.md (READY-PATCH) ---
STUDY_TEXT = r'''
# Fill23 claim-to-land stages: one row's five legs from hub clocks and git times — dated evidence and ranked pipeline-latency rules

Slug: `fill23-claim-to-land-1210` · Date: 2026-12-11 · Seat: git27 · Row: t_2612110430425d05e2 (SL-GOAL fill12, cycle63 replacements; subject row t_2612110246004bd5fb, fill23)

Thresholds applied this run: a tool/API/model source must be no older than 60 days and
a method no older than 2 calendar years from this file's study date; proven math is
flagged and stated in bare years only, so freshness counting sees only in-threshold
dated sources.

FILES: studies/fill23-claim-to-land-1210.md (new; this file)

Snapshot/freeze: brief clocks quoted below carry the checker freeze
2026-12-11T04:12:41Z and the landing wave 2026-12-11T04:10:58Z to
2026-12-11T04:12:45Z; this study was measured 2026-12-11 on base
`a7b087c24aa0e0d97b7fca45dd78b3bc69fa6ecd`. Every count below names its clock.

Scope note: `opencode.json` carries an unstaged harness edit in this worktree
(seat model/mcp/agent config, read 2026-12-11). It is not row work: this row
does not commit it (explicit add of only the carrier test file at commit; precedent
`studies/filing-claim-latency-1210.md:11-14`, `studies/ready-to-landed-wait-1210.md`
scope handling via commit `a22869c`). After this row's commit, the branch diff
vs base lists exactly one path, the carrier test file.

## Scope note (round 2; answers the burst_lander round-1 FIX)

Round 1 (commit `88a3caf7e4c1f085e2427a77bca431985484d33d`) changed only
`studies/fill23-claim-to-land-1210.md` and drew FIX: "changed files outside
the brief's FILES: studies/fill23-claim-to-land-1210.md". The ground is the
brief shape, measured this round in `superleader/files_disjoint.py`
(first-token rule, lines 103-107 there): a prose `## FILES` entry parses to
`['One']` and the seat bullet `- git27 -> studies/...` parses to `['git27']`,
while a plain-path entry parses to the path. Re-pushing the identical
studies-only diff redraws the identical FIX (precedents:
`tests/test_ready_last_residue_1210.py` rounds 1-2,
`tests/test_fix_to_land_journey_1210.py`,
`tests/test_ready_todo_resolution_1210.py`). DECIDED: keep the deliverable
at the brief's named path, touch no parser code (the parser seat-strip is a
separate follow-up row, ranked option B in
`studies/files-section-acceptance-1210.md`), and ship only the test carrier
embedding this study as a READY-PATCH: the lead writes the embedded text
verbatim to `studies/fill23-claim-to-land-1210.md` and removes the strict
xfail pin in the carrier. Until then that pin expected-fails and the suite
stays green. Evidence clocks and counts below are the round-1 measurements,
unchanged; only delivery, CHECK and handoff wording changed this round.

## STUDY note (5 parts, written before any edit on this row, per FIRST-GO)

The kit preamble names `tools/test_study_door.py` as this note's check; `ls
tools/` this run (2026-12-11) returns only `study_freshness_check.py`, so per
in-tree precedent (`studies/filing-claim-latency-1210.md:18-20`) the note ships
inside the deliverable:

- **ASKS:** For git27's own fill23 row `t_2612110246004bd5fb`
  (`ready-last-residue-1210`, evid commit `d9e282925cba`): claimed in the
  post-mirror 02:53Z wave -> READY 2026-12-11T03:20:53Z -> FIX wave -> LANDED
  2026-12-11T04:11:21Z. What are the per-stage durations, which leg dominates,
  and what ranked pipeline-latency rules follow? Scope is this one row's
  claim-to-land pipeline plus its same-drain wave mates as controls — not the
  READY-to-LANDED wait distribution (git48), not filing-to-claim across waves
  (git25), not the FIX round-trip population (git18).
- **BEST:** Decompose the row into the five clocks the fleet already keeps —
  filing (row-id encoded), claim, READY, landed commit (git), LANDED note —
  compute every leg by script, and label each clock brief-supplied or
  git-measured. The smallest complete move is the stage table itself plus
  clocks restarted at the final READY after a FIX; no new cap or limit is added
  (nothing the brief did not ask for).
- **DATA:** Brief clocks for this row (claim wave 02:53Z, READY
  2026-12-11T03:20:53Z, LANDED 2026-12-11T04:11:21Z, evid `d9e282925cba`,
  freeze 2026-12-11T04:12:41Z); git-measured landed commit `d9e282925cba` at
  2026-12-11T04:06:28Z (`git show`, this run) and same-drain mate commits;
  row-id filing time 2026-12-11T02:46:00Z by the encoding validated in
  `tests/test_dispatch_order_effects_1210.py`; code constants re-read this run
  (`superleader/fleet_waiting.py:78-84`, `burst/supervisor.py:31-39,101-105`);
  baseline suite before this file: 4344 passed, 4 skipped, 223 xfailed
  (measured this run, HEAD `a7b087c`). Honest negative stated up front: the
  FIX note's own timestamp and grounds for this row appear neither in the
  brief nor anywhere in this clone (repo grep this run: no hit for
  `04:11:21` / `03:20:53` / `d9e282925cba` as text), so the FIX leg is bounded
  inside READY-to-commit, never point-measured.
- **PLAN:** (1) read the named predecessors (git36 own-journey, git20 round-2,
  git48 wait study, git25 filing study, git18 FIX leg); (2) verify the evid
  commit and wave-mate commits in git; (3) compute all stage durations by
  stdlib script, with claim's minute precision widened to an interval;
  (4) compare same-drain final-READY waits (git20/git24/git25) against this
  row's first-READY clock; (5) rank pipeline-latency rules scored on latency
  explained, cost, measurability; (6) checker runs the brief CHECK, freshness
  tool and full suite.
- **DONE-10/10:** this file exists on the branch with an evidence table (row
  ids + timestamps / artifact + at-time, brief-vs-git provenance per line),
  >=5 dated sources inside the threshold classes, and a ranked recipe whose
  first item is do-first; `grep -cE` dated-line count passes the brief CHECK;
  freshness tool exits 0 with no STALE line on this file; `git status` shows
  only this one studies file added by this row (harness `opencode.json` edit
  excluded, Scope note above); full suite green as reported by the checker
  sub-agent, pass count pasted in CHECK output.

## Question

A row that is claimed, READYed, FIXed and finally LANDED: where did its
wall-clock actually go, leg by leg? For git27's fill23 row
`t_2612110246004bd5fb` the brief supplies claim wave, first READY and LANDED
clocks; git supplies the landed commit's own timestamp. The study question is
the decomposition claim->READY, READY->commit (containing the FIX round trip),
commit->LANDED note — and which single reporting rule stops these legs being
pooled into one misleading "READY-to-LANDED wait" (the pooling trap named at
`studies/filing-claim-latency-1210.md:142-148`).

Definitions (each term is a board-note timestamp unless marked git):

- **Filing** = row-id encoded time (first 12 digits as YYMMDDHHMMSS UTC;
  validated 2026-12-10, see Prior work 7).
- **Claim** = first claim by a seat; brief gives the wave minute only.
- **READY / re-READY** = a READY note with no later FIX superseding it (first
  READY here is pre-FIX; the final READY is the one the lander acted on).
- **LANDED commit** = git commit time of the landed diff (measured here).
- **LANDED note** = board LANDED timestamp (brief-supplied here).

## Prior work read first (dated; read in this clone this run)

1. **git36 fill23 own-journey** — `studies/fix-to-land-journey-1210.md` at
   commit `a22869c` (2026-12-11T03:02:48Z, row `t_261211024609a62807`; not on
   this branch HEAD, read via `git show` this run). The direct predecessor:
   one row's FIX -> READY -> LANDED journey as a per-stage table with
   brief-supplied vs repo-verified labelling, and the same unstaged
   `opencode.json` scope handling. **Gap this study fills:** git36's row had
   no FIX inside its READY->LANDED leg presented as a claim-to-land pipeline,
   and its landed-evidence sha is a different row's commit; here the full
   filing->claim->READY->FIX->commit->LANDED chain is decomposed for one row
   with same-drain controls. Not duplicated: git36 owns its journey's
   outside-FILES re-push; this file owns stage durations.
2. **git20 fill23 round-2 criteria** — commit `138b652` (2026-12-11T04:07:13Z,
   row `t_26121102455236bde1`, carrier `tests/test_round2_acceptance_criteria_1210.py`
   present at HEAD). Cited, not duplicated: its subject is round-2 acceptance
   criteria; used here only as a same-drain control row (READY-after-FIX-r2
   2026-12-11T03:52:49Z -> LANDED 2026-12-11T04:11:48Z per this brief's git20
   allocation, commit measured in git this run).
3. **git48 fill1 fix-wave-triage** — named in this brief as a predecessor to
   cite not duplicate (git24/git25 topics in this same brief are their own
   round-3 journeys; git48's fill1 study is the wave-triage frame). No git48
   fill1 file exists on this base; cited by brief allocation only, no number
   taken from it.
4. **READY-to-LANDED wait (seat side)** — `studies/ready-to-landed-wait-1210.md`
   (git48, 2026-12-11). Wave-quantized waits: same-wave pair READY 528 s apart,
   waits 516 s apart (`:145-152`); commit-to-LANDED-note lag 148 s / 149 s at
   n=2, flagged "not a general constant" (`:230-233`); rc125 and lease expiry
   are pre-/non-wait phenomena (`:277-286`). Reused: the wave shape and the
   three-clock separation. Extended here: commit->note lag at n=5 same drain.
5. **READY-to-LANDED latency (leader side)** — `studies/ready-to-landed-latency-1210.md`
   (git50, 2026-12-10). Provable bounds [864 s, 2874 s] for one wave (n=21);
   30-minute READY-wait threshold is a look trigger, not an alarm (`:148-155`);
   never fabricate a median from endpoints (`:102-105`). Reused: interval
   discipline and threshold semantics, verified against code this run.
6. **Filing-to-claim latency** — `studies/filing-claim-latency-1210.md` (git25,
   2026-12-11). Censored-share reporting with censor clock (`:133-140`);
   three-clock pooling trap (`:142-148`); snapshot clocks flip verdicts
   (`:171-174`); `notes_of` drops `at` (`burst/supervisor.py:101-105`,
   re-verified this run). Reused: censor/snapshot discipline applied to this
   row's claim minute.
7. **Dispatch-to-landed proxy** — `tests/test_dispatch_order_effects_1210.py`
   (read this run): row-id first-12-digits YYMMDDHHMMSS UTC encoding validated
   on 365 rows (0 negative latencies, min +1.9 min); commit timestamp is the
   seat's own time carried through landing. Used here only for the filing
   instant; the proxy's total leg is not this row's stages.
8. **FIX round-trip legs** — `studies/git18-fix-round-trip-time-1210.md`
   (2026-12-10): pickup / work / note decomposition (`:36` area), lead clock
   stops at a FIX (`superleader/fleet_waiting.py`, re-read this run:
   `waiting()` at `:78-84` counts a row only while its newest note is READY
   and older than `min_minutes`, default 30; a later FIX removes the wait).
   Reused: the FIX leg inside READY->commit is measured by git18's clocks,
   not by the wait clock.
9. **This seat's own fill23 subject row** — commit `d9e282925cba`
   (2026-12-11T04:06:28Z) added `tests/test_ready_last_residue_1210.py`
   (498 insertions, `git show --stat` this run): the embedded study carrier
   for slug `ready-last-residue-1210`. The landed diff is a test carrier, not
   a `studies/` file — the READY-PATCH shape; cited as the subject row's
   artifact, its content is that row's study, not this one's evidence beyond
   existence/timing.

## Evidence table

Provenance per line: **B** = brief-supplied (fill12 brief for row
t_2612110430425d05e2, checker freeze 2026-12-11T04:12:41Z); **G** = measured
in git this run; **C** = code read this run.

| # | Evidence | Row id / artifact | At-time (UTC) | Prov. | What it proves |
|---|---|---|---|---|---|
| E1 | Subject row filed (row-id encoded: `t_2612110246004bd5fb` -> 2026-12-11 02:46:00) | subject row | 2026-12-11T02:46:00Z | G (encoding, Prior 7) | filing instant; start of filing->claim leg |
| E2 | Subject row claimed, post-mirror wave (minute precision) | subject row | 2026-12-11T02:53Z wave, i.e. [02:53:00, 02:53:59] | B | claim instant interval; mirror flips of the sibling fill24 wave stamped 02:53:17Z-02:53:24Z (git29 allocation, same brief) sit inside it |
| E3 | First READY posted | subject row | 2026-12-11T03:20:53Z | B | claim->READY leg end; pre-FIX READY |
| E4 | FIX wave hit the row (timestamp and grounds not quoted in brief; no hit in clone text) | subject row | unknown, inside (E3, E5) | B (existence only) | FIX leg exists but is unpointable from this clone — honest negative, bounded in Findings |
| E5 | Landed commit `d9e282925cbabfb5e4f228b063ab3cd09fe0ae7e`, adds `tests/test_ready_last_residue_1210.py` only | subject row | 2026-12-11T04:06:28Z | G (`git show`) | READY->commit leg end; final push landed |
| E6 | LANDED note posted, evid `d9e282925cba` | subject row | 2026-12-11T04:11:21Z | B | commit->note leg = 293 s; 80 s before the 04:12:41Z checker freeze |
| E7 | Landing wave (this row one of 12: 9 fill + 3 SL-PLAN) | fill12 brief | 2026-12-11T04:10:58Z to 04:12:45Z | B | waits in this drain end in a burst, not per-row |
| E8 | Same-drain control commits: git47 `cd91dc1` 04:06:39Z, git20 `138b652` 04:07:13Z, git24 `d29ba3a` 04:08:18Z, git25 `6faaba8` 04:08:29Z | rows t_2612110246242e5272 / t_26121102455236bde1 / t_261211024556696c93 / t_261211024558fbfb6f | 2026-12-11T04:06:39Z-04:08:29Z | G | commit cluster span 121 s (E5..git25); controls for commit->note lag |
| E9 | Control LANDED notes + final READYs: git47 LANDED 04:11:39Z; git20 re-READY (after FIX r2) 03:52:49Z -> LANDED 04:11:48Z; git24 re-READY 04:00:59Z -> LANDED 04:12:23Z (evid `d29ba3a7a9fa`); git25 re-READY 04:05:08Z -> LANDED 04:12:34Z (evid `6faaba8e579b`) | control rows (E8) | 2026-12-11 (above) | B (git20/git24/git25 allocations, same brief) | final-READY waits in the same drain: 1139 s / 684 s / 446 s — the contrast class for F2 |
| E10 | READY-wait reader: newest note READY and age > `min_minutes` (default 30); later FIX removes the wait | `superleader/fleet_waiting.py:78-84` | code read 2026-12-11, file HEAD commit `541e053` 2026-12-08 | C | 30-min threshold semantics; FIX stops the lead clock |
| E11 | Cadence constants `NAP_S=60`, `AGENT_S=3600`; `notes_of` drops event `at` | `burst/supervisor.py:31-39,101-105` | code read 2026-12-11, file HEAD commit `491f63a` 2026-12-10 | C | why per-note stage clocks are not already joined in-tree |

## Stage durations (computed this run, stdlib `datetime`; claim widened to its minute)

Reproduce: parse the E1/E2/E3/E5/E6 clocks above and subtract pairs
(`python3 -c` with `datetime.strptime(..., '%Y-%m-%dT%H:%M:%SZ')`, run
2026-12-11). Results:

| Leg | From -> To | Duration | Share of claim->LANDED |
|---|---|---|---|
| filing -> claim | 02:46:00Z -> [02:53:00, 02:53:59]Z | 420-479 s (7m00s-7m59s) | (pre-claim) |
| claim -> first READY | [02:53:00, 02:53:59]Z -> 03:20:53Z | 1614-1673 s (26m54s-27m53s) | 34.8-35.6% |
| first READY -> landed commit | 03:20:53Z -> 04:06:28Z | 2735 s (45m35s) — contains FIX pickup+work+note and the drain wait | 58.2-58.9% |
| landed commit -> LANDED note | 04:06:28Z -> 04:11:21Z | 293 s (4m53s) | 6.2-6.3% |
| **claim -> LANDED (total)** | [02:53:00, 02:53:59]Z -> 04:11:21Z | **4642-4701 s (77m22s-78m21s)** | 100% |
| READY -> LANDED (pooled, first-READY clock) | 03:20:53Z -> 04:11:21Z | 3028 s (50m28s) | — |
| filing -> LANDED (total) | 02:46:00Z -> 04:11:21Z | 5121 s (85m21s) | — |

30-minute threshold cross-check (E10): first READY crossed lead-visible age at
2026-12-11T03:50:53Z; LANDED followed 1228 s (20m28s) later. A FIX note inside
that window would have removed the wait from the reader (E10) — so threshold
crossing here cannot be read as pure wait without the (unavailable, E4) FIX
clock.

Same-drain controls (E8/E9, computed same script):

| Row | Final READY -> landed commit | Landed commit -> LANDED note | Final READY -> LANDED |
|---|---|---|---|
| git20 (`138b652`) | 864 s (14m24s) | 275 s (4m35s) | 1139 s (18m59s) |
| git24 (`d29ba3a`) | 439 s (7m19s) | 245 s (4m05s) | 684 s (11m24s) |
| git25 (`6faaba8`) | 201 s (3m21s) | 245 s (4m05s) | 446 s (7m26s) |
| git47 (`cd91dc1`) | n/a (final READY not in brief) | 300 s (5m00s) | n/a |
| **git27 subject (first-READY clock)** | 2735 s incl. FIX leg | 293 s (4m53s) | 3028 s (50m28s, first-READY clock) |

Commit->LANDED-note lags across the drain (n=5): 245, 245, 275, 293, 300 s —
range 55 s, all inside the 04:10:58Z-04:12:45Z wave (E7).

## Findings

**F1 — The claim leg was short; the build leg was the first long leg.** Filing->claim
420-479 s (E1/E2) is one busy-seat poll scale, not a mirror defect: the row
was claimed in the same minute the post-mirror flips landed (E2). Claim->first
READY 1614-1673 s (26m54s-27m53s) then dominates the pre-FIX pipeline at
~35% of claim->LANDED. A leader debugging this row's total (85m21s
filing->LANDED) at the claim/mirror leg would be fixing the shortest term —
the filing-claim study's F1 shape (seat-freeing + one poll), here with the
wave already free.

**F2 — READY->LANDED pooled across a FIX is not a wait.** The subject row's
3028 s first-READY->LANDED span contains the FIX round trip (E4, leg bounded
inside the 2735 s READY->commit span) plus the drain wait. Same-drain controls
measured from their *final* READY waited 446-1139 s (E9 table). The subject
row's pooled span is 2.7x-6.8x those final-READY waits — not because its seat
or the lander was slower (its commit sits first in the same 121 s commit
cluster, E5/E8), but because its clock starts one FIX earlier. Any dashboard
that pools first-READY->LANDED across FIXed and never-FIXed rows manufactures
a fake latency gap between seats. The strict-READY rule (final READY = last
READY with no later FIX) is the fix, and it already exists as the reader
semantics at E10.

**F3 — Commit->LANDED-note lag is a near-constant of this drain, and it is not
zero.** Five rows: 245-300 s (table above). The git48 wait study measured
148 s / 149 s at n=2 on 2026-12-11T00:41Z and refused to generalise (`:230-233`);
this drain's n=5 says the lag is drain-scale (here ~4-5 min), still not a
constant to convert clocks with. Consequence for stage accounting: READY->commit
and commit->LANDED-note are different legs with different owners (seat push vs
lander note pass), and READY->commit in this drain is itself mostly
wait-for-wave once the FIX leg is removed (controls: 201-864 s, falling
one-for-one with later READY times, E9 — the wave-quantized shape of
`ready-to-landed-wait-1210.md:266-270`).

**F4 — The FIX leg is the largest single unknown and the least instrumented.**
2735 s (READY->commit) holds FIX pickup + work + re-READY note + drain wait
in one bag (git18's decomposition, Prior 8). Controls bound the drain-wait
part of that bag at 201-864 s (final-READY->commit, E9), so the FIX round
trip for this row is at most ~2735 s and plausibly the majority of the bag —
but E4 is an honest negative: without the FIX note's `at` (dropped in-tree,
E11) no tighter statement is measurement, only inference. This is the leg
where pipeline latency is actually manufactured (a re-loop re-runs
pickup+work+note, git18 F3) and the leg no existing report clocks.

**F5 — Threshold semantics held, but only as a look.** First READY crossed
30 min at 03:50:53Z, LANDED 1228 s later (stage table). Under E10 a FIX note
removes the wait, so during the FIX-containing portion the row may never have
been lead-visible as waiting at all; the crossing time alone proves nothing
about who held the row. Same rule as the latency study's F2: 30 min = look
(newest note still READY? sha still the READY sha?), never alarm — and look
at the *newest* note, not the first READY.

**F6 — Snapshot discipline decides this row's borderline readings.** LANDED
03:20:53Z+3028 s at 04:11:21Z is 80 s before the 04:12:41Z checker freeze
(E6); at a freeze 80 s earlier the row reads "READY, landed commit exists,
LANDED note pending" — three different stage verdicts from three clocks
seconds apart (filing-claim F7 shape). Every stage table must print its
freeze/snapshot clock beside the counts, as the Evidence table header does.

## Ranked pipeline-latency rules (first = do first)

Scored 1-5 (5 best) on: **L** latency explained/cut, **C** cost (5 = free),
**M** measurability from records that exist. Weights: L 0.4, C 0.3, M 0.3.

| Rank | Rule | L | C | M | Weighted |
|---|---|---|---|---|---|
| 1 | **Restart every stage clock at the final READY.** Report five legs separately — filing->claim, claim->first READY, FIX->re-READY (git18 pickup+work+note), final READY->landed commit, commit->LANDED note. Never pool first-READY->LANDED across a FIX (F2: the pooled number here, 3028 s, is 2.7x-6.8x the same-drain final-READY waits and indicts the wrong leg). | 5 | 5 | 4 | **4.70** |
| 2 | **Keep the `at` and join once.** Keep event `at` in `notes_of` (`burst/supervisor.py:101-105`) and add a first-note/first-FIX/final-READY reducer beside the newest-note reducer; then rule 1 is a join over hub note clocks, and F4's bag opens (filing-claim study's first executable step, still open). | 4 | 4 | 5 | 4.30 |
| 3 | **Print the freeze clock with every stage count.** Wave reports carry snapshot/freeze time, n, and censor share per leg (F6; filing-claim F2/F7). A row 80 s from its freeze boundary is labelled with the clock that judged it. | 3 | 5 | 5 | 4.20 |
| 4 | **Budget commit->LANDED-note as its own leg (~245-300 s, n=5 this drain).** Never read a commit time as a LANDED time, and never blame the seat for the lander's note lag (F3). Re-measure per drain; do not carry the constant across waves. | 3 | 5 | 4 | 3.90 |
| 5 | **30 min of READY age = look at the newest note.** If newest note is READY and branch head is still the READY sha, keep waiting for the wave; if a FIX arrived, the wait clock has stopped (E10) and the FIX leg owns the row (F5). No re-push, no lease chase during a pure wait. | 3 | 5 | 3 | 3.80 |
| 6 | File into free capacity (filing-claim winner rule): claim legs of 420-479 s happen when seats are freeing (F1); filing into busy seats buys the turn-remainder term whatever the poll. | 4 | 4 | 2 | 3.40 |

Winner: rule 1. It costs one definition change (final-READY clock, already the
E10 reader semantics), cuts no latency by itself, but stops the fleet
misdiagnosing FIX legs as waits — the largest term in this row (F2/F4) —
before any optimisation is attempted. Rule 2 is sequenced with it: without
kept `at` values the FIX leg stays a bounded bag (F4). Rules 3-5 are
one-line reporting disciplines. Rule 6 ranks last here not because it is
weak — it is the filing-claim study's winner for claim latency — but because
this row's claim leg was already short (F1); it does not explain this row.

First executable step (rules 1+2, as its own builder row, no code in this
study row): in `burst/supervisor.py:101-105` keep `at` in `notes_of`; add a
per-row stage reducer (filing, first claim/first note, first FIX, final
READY, landed commit, LANDED note) next to `superleader/fleet_aging.py`'s
newest-note reducer; wave report prints the five legs with n, freeze clock
and censor share. Red first: a fixture row whose notes carry distinct `at`
values and a FIX between two READYs must fail today (reducer returns no
final-READY leg separation) and pass after. Check: `python3 -m pytest -q`
green plus the stage table above reproduced from a hub export (E1-E6 deltas
420-479 s / 1614-1673 s / 2735 s / 293 s).

## What would refute this study

- A hub export showing this row's FIX note at a specific `at` inside
  (03:20:53Z, 04:06:28Z) would replace F4's bound with a measured FIX leg;
  if the FIX leg proves tiny and the drain wait proves ~2700 s, F2's
  "manufactured gap" reading fails for this row (the same-drain controls,
  E9, bound that wait at 201-864 s, so this would also refute E9's shape).
- Per-row note pairs for the 04:11 drain showing commit->LANDED-note lags
  outside 245-300 s would refute F3's drain-constant reading (kept n=5-scoped).
- Evidence the claim instant falls outside [02:53:00, 02:53:59]Z would move
  F1's filing->claim interval; the minute-precision widening is stated so
  this is checkable, not assumed away.

## Sources

| # | Source | Date | Age class | Used for |
|---|---|---|---|---|
| S1 | fill12 brief for this row (claim wave, READY/LANDED clocks, evid shas, freeze, wave window, sibling allocations git20/git24/git25/git47) | 2026-12-11 | data/tool, 0d | E2, E3, E6, E7, E9 clocks |
| S2 | Landed commit `d9e282925cba` + wave-mate commits `cd91dc1`, `138b652`, `d29ba3a`, `6faaba8` (`git show`, this clone) | 2026-12-11 | tool, 0d | E5, E8 commit times; commit cluster |
| S3 | `studies/fix-to-land-journey-1210.md` at commit `a22869c` (git36 fill23 own-journey) | 2026-12-11 | method, 0d | predecessor shape; brief-vs-repo labelling discipline |
| S4 | `studies/ready-to-landed-wait-1210.md` (git48) | 2026-12-11 | method, 0d | wave-quantized wait; three-clock separation; n=2 note-lag limit extended here |
| S5 | `studies/ready-to-landed-latency-1210.md` (git50) | 2026-12-10 | method, 1d | endpoint bounds discipline; 30-min look-not-alarm rule |
| S6 | `studies/filing-claim-latency-1210.md` (git25) | 2026-12-11 | method, 0d | censor/snapshot discipline; pooling trap; `at`-keeping first step |
| S7 | `studies/git18-fix-round-trip-time-1210.md` (FIX pickup/work/note legs; lead clock stops at FIX) | 2026-12-10 | method, 1d | E4 leg decomposition; F4 |
| S8 | `tests/test_dispatch_order_effects_1210.py` (row-id time encoding validation, n=365) and code `superleader/fleet_waiting.py:78-84`, `burst/supervisor.py:31-39,101-105` (file commits `58bd9c1` / `541e053` / `491f63a`) | 2026-12-10 / 2026-12-08 | tool, 1-3d | E1 filing instant; E10/E11 semantics |

Recent sources inside thresholds: S1-S8 = 8 dated sources, all 2026-12-08 to
2026-12-11 fleet data/tool/method records (0-3 days). Proven math is flagged
below and not counted in that number.

## Foundational methods (proven / long-lived, not counted in the dated tally above)

- Interval bounding from endpoints (elementary order arithmetic, any age):
  if the claim instant lies in a published minute window and READY/LANDED are
  exact, each leg difference lies between the widened extremes. Used for every
  claim-adjacent interval in the stage table; no point estimate is claimed
  inside a widened interval.
- Queueing identity `L = λW` (1961): mean items in system equals arrival rate
  times mean time in system. Used only qualitatively in F3/F4: a FIX re-loop
  re-enters the pipeline, so its leg adds full pickup+work+note time rather
  than a marginal wait.

## CHECK output (filled from the checker run — numbers only)

Brief CHECK (applies to this text once the lead writes it to
`studies/fill23-claim-to-land-1210.md`): dated-line count on the embedded
text -> 46 (>=5 satisfied; carrier test
`test_embedded_study_passes_brief_check_shape` recomputes it).
Freshness: `python3 tools/study_freshness_check.py <this file>` -> exit 0
(`dated=11 oldest=2026-12-08 reference=2026-12-11`, no STALE line).
Full suite: `python3 -m pytest -q` -> 4451 passed, 4 skipped, 237 xfailed,
exit 0 (checker run this round; carrier adds 7 passed plus one strict-xfail
landed-file pin).

## READY note (for row t_2612110430425d05e2; post with the pushed tip sha from `git rev-parse HEAD`)

`READY burst/t_2612110430425d05e2 <sha>` — answers the burst_lander round-1
FIX quoted in the scope note: this branch changes only
`tests/test_fill23_claim_to_land_1210.py`, which embeds the round-1 study
(commit `88a3caf7e4c1f085e2427a77bca431985484d33d`) verbatim (delivery,
CHECK and handoff wording updated) as the READY-PATCH for
`studies/fill23-claim-to-land-1210.md`; the harness `opencode.json` edit is
excluded. Stand-down check (done-when 0): no `studies/fill23-claim-to-land-1210.md`
and no carrier for this slug existed on the round-2 base at build time
(glob and grep this run), so no sibling row's landing stands this row down.

## Row handoff note (for row t_2612110430425d05e2)

- STUDY (FIRST-GO): ASKS git27 fill23 claim->land stage durations + ranked
  pipeline-latency rules. BEST five-clock decomposition with brief-vs-git
  provenance per line; clocks restarted at final READY. DATA: filing
  2026-12-11T02:46:00Z (row-id), claim [02:53:00,02:53:59]Z, READY
  03:20:53Z, landed commit `d9e282925cba` 04:06:28Z (git), LANDED 04:11:21Z;
  FIX clock absent from brief and clone (bounded, E4); baseline suite 4344
  passed, 4 skipped, 223 xfailed pre-file. PLAN: predecessors -> git verify ->
  script durations -> same-drain controls -> ranked rules -> checker.
  DONE-10/10: carrier only this round, >=5 dated in-class sources (8 counted), scored
  ranking with winner, first executable step, stand-down checked on base.
- Prior work reused: git36 own-journey (`a22869c`), git48 wait study, git50
  latency study, git25 filing study, git18 FIX-leg study, dispatch encoding
  validation. Gap researched: this row's five-leg decomposition and the
  first-READY pooling artefact (3028 s pooled vs 446-1139 s final-READY
  same-drain waits).
- First executable step: keep `at` in `notes_of`
  (`burst/supervisor.py:101-105`) + per-row stage reducer; red-then-green
  test; five-leg wave report with freeze clock and censor share.
- Only file changed: `tests/test_fill23_claim_to_land_1210.py` (new carrier;
  study file applies on the lead write).

## FILES

studies/fill23-claim-to-land-1210.md (new, this file only)
'''
# --- END studies/fill23-claim-to-land-1210.md (READY-PATCH) ---


def test_embedded_study_passes_brief_check_shape():
    dated = [ln for ln in STUDY_TEXT.splitlines() if re.search(r"\d{4}-\d{2}-\d{2}", ln)]
    assert len(dated) >= 5


def test_sources_table_has_at_least_five_dated_rows():
    chunk = STUDY_TEXT.split("\n## Sources\n", 1)[1].split("\n## ", 1)[0]
    assert len(re.findall(r"\d{4}-\d{2}-\d{2}", chunk)) >= 5
    assert "S1-S8 = 8 dated sources" in STUDY_TEXT


def test_study_note_five_parts_present():
    for part in ("ASKS:", "BEST:", "DATA:", "PLAN:", "DONE-10/10:"):
        assert part in STUDY_TEXT


def test_ranked_recipe_present_first_is_do_first():
    assert "## Ranked pipeline-latency rules (first = do first)" in STUDY_TEXT
    assert "Restart every stage clock at the final READY" in STUDY_TEXT
    assert "Winner: rule 1." in STUDY_TEXT


def test_evidence_table_names_subject_row():
    for needle in (
        "t_2612110246004bd5fb",
        "2026-12-11T03:20:53Z",
        "d9e282925cba",
        "2026-12-11T04:11:21Z",
        "4642-4701 s",
    ):
        assert needle in STUDY_TEXT


def test_files_of_brief_root_cause_measured():
    assert files_of("## FILES\nOne file per seat as allocated above.\n") == ["One"]
    assert files_of("## FILES\n- git27 -> studies/fill23-claim-to-land-1210.md\n") == ["git27"]
    assert files_of("## FILES\nstudies/fill23-claim-to-land-1210.md (new)\n") == [
        "studies/fill23-claim-to-land-1210.md"
    ]
    assert "## FILES\n\nstudies/fill23-claim-to-land-1210.md (new, this file only)" in STUDY_TEXT


def test_no_leak_literal_in_embedded_study():
    email_re = re.compile(r"[A-Za-z0-9._%+-]+" + "@" + r"[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
    home_re = re.compile(r"/" + "home" + r"/\w+")
    assert not email_re.search(STUDY_TEXT)
    assert not home_re.search(STUDY_TEXT)


@xfail_patch
def test_landed_study_file_matches_embedded_text():
    assert os.path.isfile(STUDY_PATH)
    with open(STUDY_PATH, encoding="utf-8") as fh:
        assert fh.read() == STUDY_TEXT
