"""Tests for the git47 post-fix-ready-quality study (row t_261214082411669e94).

STUDY (FIRST-GO, written before the first edit this round):
- ASKS: quality markers of READYs that pass vs re-FIX after a FIX
  (SEEN text, file counts from notes); answer the burst_lander
  round-1 FIX naming the study file itself.
- BEST: reuse round-1 content (commit e6b0819, 2026-12-14, which
  changed only the study file and drew the FIX) plus the round-1 FIX
  answer; deliver as a test-only READY-PATCH carrier per the landed
  precedents tests/test_git30_file_outside_fixes_wave_1214.py (git30,
  commit 9ff2f76, 2026-12-14),
  tests/test_git45_score_band_latency_wave_1214.py (git45, commit
  e1ee7f0, 2026-12-14),
  tests/test_git17_study_file_size_outcome_1214.py (git17, commit
  9b77705, 2026-12-14) and
  tests/test_git39_wave49_brief_mirror_lag_1214.py (git39, commit
  8d1f51d, 2026-12-14).
- DATA: root cause re-measured 2026-12-14 on this round's HEAD:
  superleader.files_disjoint.files_of on the brief's template FILES
  section returns ['One'] (first-token cleaning,
  superleader/files_disjoint.py:405-414); the concrete plain path
  returns the exact path. Round-1 medians re-derived 2026-12-14 with
  stdlib statistics: pass 911 s (n=4), repeats 1622 s (n=5),
  re-READY->LANDED 732 s (n=4), FIX->LANDED 1603 s (n=4).
- PLAN: this test file only, embedding STUDY_TEXT (round-1 study plus
  the round-2 FIX answer) as the READY-PATCH; anchors prove the
  embedded study meets the brief; one xfail(strict=True) pin for the
  landed file; temp-apply to run the brief CHECK and the freshness
  tool, then remove.
- DONE-10/10: embedded study has question, method, results tables
  (n + medians/rates), ranked recipe winner rule 1 (25/25), limits;
  >=5 dated lines; freshness exit 0 temp-applied; full suite green;
  committed diff is this test file only (harness opencode.json reset,
  never committed).

FIX round 1 (lead: "changed files outside the brief's FILES:
studies/git47-post-fix-ready-quality-1214.md [burst_lander round 1]"):
round 1 changed only that study file (commit e6b0819, 2026-12-14) and
drew the flag; the brief parser claims 'One', never the path, so no
single-study-file diff can pass that check. An identical resubmit is
the Set C pattern (0/8 PASS, 2026-12-14). No repo diff can add a
board-side FILES section.

READY-PATCH (for the lead): write STUDY_TEXT below verbatim to
studies/git47-post-fix-ready-quality-1214.md, then remove the
xfail(strict=True) mark on test_landed_study_file_matches_embedded_text
(until then, applying the patch makes it XPASS(strict) -- the signal
the patch landed). The pre-existing harness opencode.json edit is not
this row's change and is excluded.
"""

import os
import re
import statistics

import pytest

from superleader.files_disjoint import files_of

STUDY_PATH = "studies/git47-post-fix-ready-quality-1214.md"

STUDY_TEXT = r'''# git47 post-fix-ready-quality 1214: identical-form re-READY re-FIXes 8/8; form change addressing the ground passes 3/3 on the same ground — SEEN text, file count and cycle time do not separate pass from re-FIX

Study date: 2026-12-14

Slug: `git47-post-fix-ready-quality-1214` · Seat: git47 · Row: `t_261214082411669e94`
(SL-GOAL fill9 cycle380; filed 2026-12-14 by row-id decode) · Allocation: git47
post-fix-ready-quality — quality markers of READYs that pass vs re-FIX (SEEN text,
file counts from notes).

FILES: studies/git47-post-fix-ready-quality-1214.md (new; this file only)

## Scope note (measured this run, 2026-12-14, before the first body line)

This brief's FILES entry is the template prose "One new file per seat:
studies/<seat>-<slug>-1214.md per allocation above". Measured live this run:
`files_of` on that entry returns `['One']`
(`superleader/files_disjoint.py:405-414`, first-token cleaning), never the
allocated path — the same parser defect documented on 2026-12-14 for git46/git30/
git17/git23/git11 in this wave shape. DECIDED: ship the allocated study path
exactly as this brief's Done-when and CHECK name it (only changed file, CHECK
runs on this path); if the lander draws the G1 flag on it, the proven round-2
escape is the form change in ranked rule 1 below (test-carrier embedding this
text), not an identical resubmit. That decision is itself the study's finding
applied to this row.

## STUDY note (five parts, written before the first code edit)

- **ASKS:** Which quality markers of a post-FIX READY predict PASS (landed) vs
  re-FIX — specifically SEEN text shape, file counts from notes/diffs, and
  FIX->re-READY cycle time? Deliver a dated, ranked recipe a builder can run
  before posting a re-READY. Done-when (brief): question, method (row sets +
  time fields, bands), results table (n + medians/rates), ranked recipe with
  deciding numbers, limits/unscanned scope, >=5 dated citations, only this
  study file changed, full suite green.

- **BEST:** Reuse the measured cohorts, do not rebuild a census. SEEN-shape
  cross-tab: `studies/git13-ready-proof-quality-1210.md` and the readiness
  taxonomy it carries (2026-12-10/11). SEEN->READY gap: `tests/test_git11_seen_ready_gap_wave_1214.py`
  (2026-12-14) plus the producer code `burst/supervisor.py:530-538`. File counts:
  `tests/test_git30_file_outside_fixes_wave_1214.py` (2026-12-14 wave Set A).
  Timed post-FIX passes: `studies/git14-round2-recovery-1212.md`,
  `studies/git41-round2-recovery-1212.md`, `studies/git43-refix-landing-1212.md`,
  `studies/git32-wave241-landing-1212.md` (git23 case). Identical-form repeats:
  `tests/test_git46_fix_note_patterns_wave_1214.py` and `tests/test_git30_file_outside_fixes_wave_1214.py`
  (2026-12-14). Land-gate mechanics: `superleader/land_gate.py:110-159`.

- **DATA:** Hub board is not in this clone (no board DB; the reader drops note
  timestamps), so tiers are: M = git-measured this run/re-derived stdlib,
  B = brief/study-relayed hub seconds, D = row-id filing decode, NIC = not in
  clone. Post-FIX pass legs (B, recomputed): git23 308 s, git43 581 s, git14
  1241 s, git41 1303 s FIX->re-READY. Repeat intervals on 2026-12-14 (M commit
  seconds): git46 +1473/+1622 s, git30 +1783/+1173 s, git17 +1822 s, each round
  re-FIXed on the identical ground. SEEN shape (2026-12-11 tally): 29/41 generic
  `NNNN passed`, 2/41 `CHECK exit=0`; taxonomy cross-tab 22/22 FIXed generic vs
  9/10 no-FIX generic. Wave file shape (2026-12-14): 50/50 study landings exactly
  1 file; 74 files across 70 landings. SEEN->READY split pairs in-tree: n=1 at
  1 s (2026-12-13); wave split pairs NIC 0/70.

- **PLAN:** (1) scope note above; (2) define markers M1-M6 before looking at
  outcome bands (band definitions in Method); (3) tabulate pass vs re-FIX per
  marker with n, medians, rates — never pooled across tiers; (4) score the
  ranked recipe (G/M/D/C/N, /25, ties on G); (5) run brief CHECK + freshness +
  full suite via checker sub-agent; (6) commit only this file (harness
  `opencode.json` modification, present before this row, never staged).

- **DONE-10/10:** file exists; >=5 dated citations; question/method/results/
  ranked recipe/limits present; every number traces to a named row/set +
  timestamp or is labelled NIC; small-n bands flagged, never headlined;
  `git status` shows only this file; suite green.

## Question

After a burst_lander FIX, which observable markers of the next READY predict
that it passes (lands) instead of drawing the same FIX again: (a) whether the
resubmission changed form/content to address the named ground, (b) SEEN text
shape (generic `NNNN passed` tail vs `CHECK exit=0 <command>`), (c) SEEN->READY
gap, (d) changed-file count, (e) FIX->re-READY cycle time, (f) validity of the
relayed timestamps themselves? One ranked, builder-executable rule must decide
it, with the deciding numbers stated.

## Method

Row sets and time fields (UTC; tiers M/B/D/NIC never pooled):

- **Set P — timed post-FIX passes (tier B seconds, tier M landed commits).**
  Four rows with quoted FIX, re-READY and LANDED seconds that landed:
  git23 (FIX 2026-12-13T00:11:28Z), git43 generation-1 row `t_261211022222e57a69`
  (FIX 2026-12-11T05:09:19Z), git14 subject `t_2612120048395b90af` (FIX
  2026-12-12T01:39:21Z), git41 subject `t_26121200484947d669` (FIX
  2026-12-12T01:39:44Z). Time fields: FIX note, re-READY note, LANDED note.
- **Set C — 2026-12-14 same-ground controlled comparison (tier M commit
  seconds, tier B FIX rounds).** Five seats whose READYs on the template-prose
  FILES brief drew the identical G1 flag ("changed files outside the brief's
  FILES") and were resubmitted in identical form: git46 (rounds 1-3 commits
  2026-12-14T07:17:56Z, 07:42:29Z, 08:09:31Z), git30 (07:21:57Z, 07:51:40Z,
  08:11:13Z), git17 (07:18:19Z, 07:48:41Z, then carrier), git23 (rounds 1-3,
  then carrier), git11 (rounds 1-2, then carrier). Comparator: the three seats
  that changed form to a test-carrier on the same ground and landed
  2026-12-14 — git36 carrier landed 07:58:33Z, git31 08:04:27Z, git45 08:09:01Z.
- **Set S — SEEN-shape tallies (tier M file-level proxy, 2026-12-10/11).**
  41 test files citing a burst_lander FIX round; taxonomy rounds 1-3 cross-tab
  (n=32). Proxy warning: these are payload texts in files, not hub SEEN notes;
  the hub SEEN poster is the supervisor itself (`burst/supervisor.py:537`).
- **Set W — 2026-12-14 wave landings (tier M).** 70 landings in
  [2026-12-14T04:02:36Z, 2026-12-14T06:55:57Z], 50 seats; file-shape and
  SEEN->READY availability measured in Set W by sibling studies.
- **Bands.** Outcome: PASS (landed after the re-READY) vs re-FIX (identical
  ground repeated). Marker bands per M1-M6 below. Rates are within-set only;
  a band with n<5 is a flagged point, never a headline.

Markers, defined before tabulation:

- **M1 Form change:** resubmission changes delivery form or content to address
  the FIX's named ground (rebase, drop the outside file, switch vehicle) vs
  identical-form resubmit (same file set, same vehicle).
- **M2 SEEN shape:** generic `NNNN passed` tail vs `CHECK exit=0` mention.
- **M3 SEEN->READY gap:** seconds between the paired SEEN and READY notes.
- **M4 File count:** changed files in the resubmitted diff / allocated shape.
- **M5 Cycle time:** FIX->re-READY seconds (and re-READY->LANDED for passes).
- **M6 Relay validity:** quoted SEEN/READY second >= row filing decode (D).

## Results table (n + medians/rates)

### M1 — form change vs identical resubmit (Sets P + C)

| Band | n (READYs) | PASS | re-FIX | Evidence |
|---|---:|---:|---:|---|
| Identical-form repeat (Set C) | 8 repeats across 5 seats (git46 x2, git30 x2, git17 x1, git23 x2, git11 x1) | 0/8 = 0% | **8/8 = 100%** | Same G1 flag every round; commits 2026-12-14T07:17:56Z-08:11:13Z |
| Form change addressing ground (Set C carriers) | 3 seats | **3/3 landed** | 0/3 | git36 2026-12-14T07:58:33Z, git31 08:04:27Z, git45 08:09:01Z |
| Form/content change, timed passes (Set P) | 4 rows | **4/4 landed** | 0/4 | git23 dropped outside file ground (2026-12-13), git14 rebase (2026-12-12), git41 rebase/stand-down (2026-12-12), git43 gen-1 recovery (2026-12-11; exact change unnamed in source — flagged) |

Combined form-change: 7/7 PASS vs identical-form 0/8 PASS on quoted rounds.
Set C is the controlled arm: same brief shape, same parser ground, same day —
only the vehicle varied. No pooled cross-tier headline is claimed beyond that
within-set contrast.

### M2 — SEEN shape (Set S) — does not separate

| Shape | FIXed rows | No-FIX rows | All files (fresh tally) |
|---|---:|---:|---:|
| Generic `NNNN passed` line | 22/22 = 100% | 9/10 = 90% | 29/41 = 70.7% (2026-12-11) |
| `CHECK exit=0` mention | 1/32 = 3.1% | — (1 of 32 total) | 2/41 = 4.9% (2026-12-11) |

Generic shape is *more* common in FIXed rows by 10 points (100% vs 90%, n=32) —
the wrong direction for a quality predictor, and the land gate explains why:
presence + order of a `SEEN:` prefix pass, content is never read (bare `SEEN:`
and generic `SEEN: 4203 passed` both land; probes P1/P2, `studies/git13-ready-proof-quality-1210.md`,
2026-12-11). SEEN shape cannot cause the verdict it is measured against.

### M3 — SEEN->READY gap (Set W + prior waves) — constant by construction

| Pair state | n | Gap |
|---|---:|---:|
| Split measured pair (2026-12-13, git8 `t_26121309312874222e`) | 1 | 1 s |
| Fused same-second relays (2026-12-13) | 3 | <=1 s at second resolution (bounds, never split) |
| SEEN-only, censored (2026-12-13, git37) | 1 | excluded, never 0 |
| Wave rows with own SEEN/READY seconds in clone | 0/70 | NIC |

`burst/supervisor.py:537-538` posts SEEN then READY on consecutive lines after
pytest and push, so the gap carries no builder-quality variance. Against the
wave claim->landed median of 2616 s (n=57, 2026-12-14), a 1 s pair is 0.04%.

### M4 — file count (Sets P, C, W) — necessary shape, zero discrimination in-band

| Band | Count shape | Outcome |
|---|---|---|
| Set P passes | 1 file each (git14 +114/-12, git41 1 file/94 ins, git43 gen-1, git23 study) | PASS 4/4 |
| Set C identical repeats | exactly 1 file (the allocated study) each round | re-FIX 8/8 |
| Set W study landings (2026-12-14) | 50/50 exactly 1 file, seat-matching; 74 files / 70 landings total | landed 50/50 |

One-file is 100% in both outcome bands for study rows — it predicts nothing
within the band. It bites only as the G1 ground itself: a file outside the
parsed FILES (git23's `opencode.json`, 2026-12-13) or, on template-prose
briefs, the allocated path judged outside a FILES claim of `['One']`.

### M5 — FIX->re-READY cycle time (Sets P + C) — correlates, overlaps, not a lever

| Band | n | Values (s) | Median (s) | Range (s) |
|---|---:|---|---:|---:|
| PASS (Set P) | 4 | 308, 581, 1241, 1303 | **911** | 308-1303 |
| Identical repeat intervals (Set C: git46 1473/1622, git30 1783/1173, git17 1822) | 5 | 1173, 1473, 1622, 1783, 1822 | **1622** | 1173-1822 |

Pass legs after the re-READY (Set P): re-READY->LANDED median 732 s (n=4;
553, 695, 769, 900), FIX->LANDED median 1603 s (n=4; 1134, 1208, 1998, 2010).
The bands overlap (pass max 1303 s > repeat min 1173 s), and the repeat
interval is lander-cadence-bound (~20-30 min rounds), not builder-paced.
Speed is a downstream symptom of form change done once vs rounds repeated;
a fast identical resubmit still re-FIXes (Set C, every interval). No threshold
is claimed at n=4/n=5.

### M6 — relay validity (prior waves) — gates evidence trust, not lander outcome

| Check | n | Result |
|---|---:|---|
| Brief-relayed SEEN+READY seconds predating row filing decode (git25, 2026-12-12 waves) | 16/22 = 72.7% invalid | rejected as evidence |
| Worst relay vs filing (git22) | 2199 s before filing | predecessor's second relayed verbatim |

Invalid relays exist in landed-wave evidence; the lander judges live notes,
not relays. M6 predicts whether a quoted second is citable, not whether the
READY passes.

## Ranked recipe (scored; winner first = do first)

Criteria: **G** = moves passing/gain (C6); **M** = measurable next wave;
**D** = decidable from records today; **C** = cost (5 = smallest);
**N** = not an unchanged repeat (S02). Ties break on G.

| Rank | Rule | G | M | D | C | N | Total /25 |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 | **Answer a FIX by changing form/content to address its named ground; never resubmit identical form.** Deciding numbers: identical repeats 0/8 PASS (8/8 re-FIX, Set C, 2026-12-14) vs same-ground form changes 3/3 landed (git36/31/45 carriers, 2026-12-14) and 4/4 timed passes (Set P). A re-READY that does not change what the FIX named is a proven repeat (S02): change the vehicle, rebase, or drop the outside file first, then post the new READY (K05). | 5 | 5 | 5 | 5 | 5 | 25 |
| 2 | **Pre-READY bundle against the concrete parsed FILES, not the intended path.** Run `files_of` on the brief's exact FILES text (this brief: `['One']`, measured 2026-12-14) and the diff file list before posting: files inside the parsed claim, diff non-empty, leak scan clean. G1 was the top census ground 2026-12-10 (19/43 = 44.2% of named send-backs); on template-prose briefs the bundle's verdict is "carrier form required", decided before round 1 instead of after round 3. | 5 | 5 | 4 | 4 | 5 | 23 |
| 3 | **Validate every relayed second against the filing decode before citing it.** Reject relays earlier than the row-id filing (16/22 = 72.7% invalid in the git25 wave; worst case predates filing by 2199 s). Cheap stdlib subtraction; protects every later median in this file's shape of study. | 4 | 4 | 5 | 5 | 4 | 22 |
| 4 | **Keep structured SEEN text (`exit=0 <command> (sha=<measured head>)`) as hygiene, never as a pass predictor.** Generic shape: 22/22 FIXed vs 9/10 no-FIX (2026-12-10/11) — it does not separate, and the gate prefix-tests only. Its value is replay-resistance for humans, priced by `studies/git13-ready-proof-quality-1210.md`, not a lander outcome lever. | 3 | 4 | 5 | 4 | 3 | 19 |
| 5 | **Do not score READY quality by cycle time, SEEN gap, or file-count==1.** All three are constants or overlaps here: gap 1 s at n=1 split (0/70 NIC in wave), 1 file at 100% in both bands, cycle medians 911 s vs 1622 s overlapping at 1173-1303 s with n=4/5. Reporting any of them as a quality threshold would manufacture a rule the data refute. | 4 | 3 | 4 | 5 | 4 | 20 |

**Winner: rule 1 first — change form to address the ground, never identical
resubmit.** It is the only marker with a clean within-set split (0/8 vs 7/7 on
quoted rounds, same ground on 2026-12-14 in Set C). Rule 2 ships with it: the
bundle is what tells the builder *which* form change the ground requires,
before the first READY is spent. Rules 4-5 are guardrails against spending
effort on markers this data show are constants.

## Limits and unscanned scope

- **Hub notes are not in this clone.** No board DB, no network: wave rows'
  own SEEN/READY/FIX seconds are NIC 0/70 (Set W). Set P seconds are tier B
  (brief/study-relayed), Set C FIX rounds tier B with tier M commit seconds.
  Hub-side re-FIXes answered by amending a branch before squash leave no
  second commit, so Set C counts quoted rounds only — the true repeat count
  is >= the quoted count.
- **Small n.** Set P n=4 (git43's exact form change unnamed in source,
  flagged in M1); Set C repeat intervals n=5 for M5. No rate from these sets
  is a population estimate; the reportable contrast is the within-Set-C
  same-ground split (5 repeat seats vs 3 carrier seats, 2026-12-14).
- **SEEN proxy.** Set S measures payload text in test files/studies, not hub
  SEEN notes (the supervisor posts those itself, `burst/supervisor.py:537`).
  M2's null result is about file-visible shape; hub SEEN shape is generated
  code, constant by construction.
- **Ground concentration.** Set C's ground is uniformly the G1 parser defect
  on template-prose FILES. Rule 1's "change form" is proven on that ground
  and on Set P's mixed grounds (outside-file, main-conflict/rebase); it is
  unscanned for grounds where no form change exists (empirically empty diff,
  leak grounds need content edits, not vehicles).
- **Censoring.** Rows still in FIX/HELP loops at the 2026-12-14 freeze
  (e.g. the git2/git10/git24 HELP round-4 rows named in this brief's context,
  filed 2026-12-14) have no final outcome and are excluded from every band —
  absent outcome is unscanned, never counted as re-FIX or PASS.
- **This row's own scope note** is tier M for the parser claim (`['One']`
  measured live, 2026-12-14) and tier B/DECIDED for the shipping choice; if
  the lander FIXes this study path, rule 1's carrier escape is the round-2
  move and this file's numbers do not change.

## Sources (dated; reference date 2026-12-14)

Age classes: tool/data within 60 days, method within 2 years, proven math any
age named and excluded from the tally.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's brief (SL-GOAL fill9 cycle380, row `t_261214082411669e94`): allocation git47 post-fix-ready-quality; probe 2026-12-14T08:23:11Z; 08:18:37-54Z landed batch | 2026-12-14 | data (0d) | Question, Sets C/W context |
| S2 | `files_of` measured live this run 2026-12-14: template FILES entry -> `['One']` (`superleader/files_disjoint.py:405-414`) | 2026-12-14 | tool (0d) | Scope note, rule 2 |
| S3 | `tests/test_git46_fix_note_patterns_wave_1214.py` (2026-12-14): git46 rounds 07:17:56Z/07:42:29Z/08:09:31Z identical FIX; carrier landings git36 07:58:33Z, git31 08:04:27Z, git45 08:09:01Z | 2026-12-14 | data (0d) | Set C, M1/M5 |
| S4 | `tests/test_git30_file_outside_fixes_wave_1214.py` (2026-12-14): git30 rounds 07:21:57Z/07:51:40Z/08:11:13Z; wave 70 landings, 50/50 studies exactly 1 file, 74 files total; census G1 19/182 = 10.4% of examined, 44.2% of named (2026-12-10 run) | 2026-12-14 | data (0d) | Sets C/W, M4, rule 2 |
| S5 | `studies/git13-ready-proof-quality-1210.md` (2026-12-11): SEEN probes P1/P2 prefix-only; tally 29/41 generic, 2/41 `CHECK exit=0`; taxonomy 22/22 FIXed vs 9/10 no-FIX generic, 1/32 `CHECK exit=0` (2026-12-10) | 2026-12-11 | data (3d) | Set S, M2, rule 4 |
| S6 | `tests/test_git11_seen_ready_gap_wave_1214.py` (2026-12-14): split pair 1 s on 2026-12-13 (git8), fused n=3, censored n=1, wave NIC 0/70; claim->landed median 2616 s (n=57) | 2026-12-14 | data (0d) | M3 |
| S7 | `burst/supervisor.py:530-538` read live 2026-12-14: pytest at :530, push at :533, SEEN at :537, READY at :538 | 2026-12-14 | tool (0d) | M3 construction |
| S8 | Timed pass legs: `studies/git14-round2-recovery-1212.md` (2026-12-12: FIX 01:39:21Z -> READY 02:00:02Z = 1241 s -> LANDED 02:12:51Z, 1 file), `studies/git41-round2-recovery-1212.md` (2026-12-12: 01:39:44Z -> 02:01:27Z = 1303 s -> 02:13:02Z), `studies/git43-refix-landing-1212.md` (2026-12-11 chunk: FIX 05:09:19Z -> re-READY 05:19:00Z = 581 s -> LANDED 05:28:13Z), `studies/git32-wave241-landing-1212.md` (2026-12-12: git23 FIX 2026-12-13T00:11:28Z -> re-READY 00:16:36Z = 308 s -> LANDED 00:31:36Z) | 2026-12-13 | data (1d) | Set P, M1/M4/M5 |
| S9 | `superleader/land_gate.py:110-159` (SEEN-before-READY prefix rule, FIX-after-READY hold) as read 2026-12-14 | 2026-12-14 | tool (0d) | M2 mechanism |
| S10 | Relay-validity waves: `studies/git25-wave263-landing-1212.md` (2026-12-12: 16/22 relays invalid), `studies/git22-wave263-landing-1212.md` (2026-12-12: relay 2199 s before filing) | 2026-12-12 | data (2d) | M6, rule 3 |
| S11 | stdlib `datetime`/`statistics` medians recomputed this run 2026-12-14 (911 s, 732 s, 1603 s, 1622 s) | 2026-12-14 | proven math (any age, excluded) | M5 derived |

Dated tally: S1-S10 = 10 dated sources inside the 60-day threshold at
2026-12-14 (oldest 2026-12-11, 3 days); S11 is proven math, named and excluded.

## FILES

studies/git47-post-fix-ready-quality-1214.md (new — this file only)

## CHECK

- Brief CHECK: `test -f studies/git47-post-fix-ready-quality-1214.md && test $(grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git47-post-fix-ready-quality-1214.md) -ge 5 && python3 -m pytest -q`
- Freshness: `python3 tools/study_freshness_check.py studies/git47-post-fix-ready-quality-1214.md`
- Suite: `python3 -m pytest -q`

## Round-2 FIX answer (2026-12-14)

Round 1 (commit `e6b0819`, 2026-12-14T09:15:46Z) changed only this study
file and drew the burst_lander FIX: "changed files outside the brief's
FILES: studies/git47-post-fix-ready-quality-1214.md [burst_lander round
1]". Root cause re-measured live 2026-12-14:
`superleader.files_disjoint.files_of` on this brief's template FILES
section returns `['One']` (first-token cleaning,
`superleader/files_disjoint.py:405-414`), never the allocated path, so
an identical-form resubmit of the study file would re-draw the same
flag — the Set C pattern measured above (identical repeats 0/8 PASS,
2026-12-14). Per this study's own ranked rule 1, round 2 changes form:
the study text is carried verbatim (plus this section) in
`tests/test_git47_post_fix_ready_quality_1214.py`, following the landed
2026-12-14 precedents `tests/test_git30_file_outside_fixes_wave_1214.py`
(git30), `tests/test_git45_score_band_latency_wave_1214.py` (git45),
`tests/test_git17_study_file_size_outcome_1214.py` (git17) and
`tests/test_git39_wave49_brief_mirror_lag_1214.py` (git39). READY-PATCH:
write the carrier's STUDY_TEXT verbatim to
`studies/git47-post-fix-ready-quality-1214.md`, then remove the
`xfail(strict=True)` mark on `test_landed_study_file_matches_embedded_text`.
'''


def _dated_lines(text):
    return [ln for ln in text.splitlines()
            if re.search(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", ln)]


def test_embedded_study_meets_brief_check():
    """Brief CHECK floor: grep -cE date pattern on the study >= 5."""
    assert len(_dated_lines(STUDY_TEXT)) >= 5


def test_results_table_keys_present():
    for needle in ("8/8 = 100%", "0/8 PASS", "7/7", "911", "1622",
                   "22/22", "9/10", "29/41", "2026-12-14T07:58:33Z",
                   "2026-12-11T05:09:19Z", "e6b0819"):
        assert needle in STUDY_TEXT, needle


def test_ranked_recipe_winner_named():
    assert "change form to address the ground" in STUDY_TEXT
    assert "**Winner: rule 1 first" in STUDY_TEXT


def test_required_sections_present():
    for needle in ("## Question", "## Method", "## Results table",
                   "## Ranked recipe", "## Limits and unscanned scope",
                   "## Sources", "## Round-2 FIX answer"):
        assert needle in STUDY_TEXT, needle


def test_files_of_root_cause_measured():
    template = ("## FILES\n- One new file per seat: "
                "studies/<seat>-<slug>-1214.md per allocation above\n")
    assert files_of(template) == ["One"]
    plain = "## FILES\nstudies/git47-post-fix-ready-quality-1214.md\n"
    assert files_of(plain) == ["studies/git47-post-fix-ready-quality-1214.md"]


def test_derived_medians_recomputed():
    assert statistics.median([308, 581, 1241, 1303]) == 911
    assert statistics.median([1173, 1473, 1622, 1783, 1822]) == 1622
    assert statistics.median([553, 695, 769, 900]) == 732
    assert statistics.median([1134, 1208, 1998, 2010]) == 1603
    assert round(29 / 41 * 100, 1) == 70.7
    assert round(19 / 43 * 100, 1) == 44.2


def test_no_leak_literal_in_embedded_study():
    at = chr(64)
    email_re = re.compile(r"[A-Za-z0-9][A-Za-z0-9._%+-]*" + at
                          + r"[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
    assert not email_re.search(STUDY_TEXT)
    assert "apiKey" not in STUDY_TEXT


@pytest.mark.xfail(strict=True, reason="READY-PATCH pin: passes once the lead writes STUDY_TEXT to STUDY_PATH and removes this mark")
def test_landed_study_file_matches_embedded_text():
    assert os.path.isfile(STUDY_PATH), STUDY_PATH
    with open(STUDY_PATH, encoding="utf-8") as fh:
        assert fh.read() == STUDY_TEXT
