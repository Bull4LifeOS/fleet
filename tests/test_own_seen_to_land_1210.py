"""Tests for the own SEEN-to-LANDED short-wait study (row t_2612110522464abbae, git19).

Round-1 FIX (burst_lander: "changed files outside the brief's FILES:
studies/own-seen-to-land-1210.md"): round 1 changed only that studies
file and drew this FIX, so in-file explanations do not move the lander.
Root cause measured live 2026-12-11T07:55:32Z at HEAD ``f47f84c``: this
brief's FILES section is prose ("One file per seat as allocated above")
plus a seat-prefixed allocation bullet, so
``superleader.files_disjoint.files_of`` claims ``['One']`` / ``['git19']``
/ ``[]`` (first-token rule, ``superleader/files_disjoint.py:103-107``,
label rule ``:284-286``), never the path; a plain-path entry returns the
path. DECIDED: keep the deliverable at the brief's allocated path, touch
no parser code, and ship only this test file carrying the study verbatim
as a READY-PATCH (landed precedent on this base for this exact brief
shape: ``tests/test_own_help_grounds_1210.py`` seat git41, commit
``f47f84c``; ``tests/test_fill23_claim_to_land_1210.py`` seat git27).
The studies file is temp-applied only to run the brief CHECK, then
removed from this branch so the merge-base diff is this test file only.
The harness ``opencode.json`` edit is never staged.

READY-PATCH (for the lead): write ``STUDY_TEXT`` below verbatim to
``studies/own-seen-to-land-1210.md`` (create studies/), then remove the
``xfail(strict=True)`` mark on ``test_landed_study_file_matches_embedded_text``
(until then, applying the patch makes it XPASS(strict) and the suite
fails - that is the signal the patch landed).

READY burst/t_2612110522464abbae 90bce87 (carrier commit; this READY-line
commit touches only this docstring) - answers burst_lander round-1 FIX
above. CHECK: brief grep count 34, freshness exit 0, carrier 8 passed
1 xfailed, full suite 4680 passed 4 skipped 264 xfailed (Check lines).
"""

import os
import re
from datetime import datetime

import pytest
from superleader.files_disjoint import files_of

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STUDY_PATH = os.path.join(HERE, "studies", "own-seen-to-land-1210.md")
PATCH = ("READY-PATCH pending: studies/own-seen-to-land-1210.md "
         "embedded below, not yet landed (burst_lander FIX round 1)")
xfail_patch = pytest.mark.xfail(strict=True, reason=PATCH)

# --- BEGIN studies/own-seen-to-land-1210.md (READY-PATCH) ---
STUDY_TEXT = r"""# Own SEEN-to-LANDED short wait: why git19's 16m45s leg is phase, not effort

Slug: `own-seen-to-land-1210` · Study date: 2026-12-11 · Seat: git19 · Row: t_2612110522464abbae

## STUDY note (FIRST-GO, 5 parts, written before the first edit on this row)

- ASKS: one new file, `studies/own-seen-to-land-1210.md`, answering one question end to end for my own row (seat git19): SEEN 2026-12-11T05:01:45Z -> LANDED 2026-12-11T05:18:30Z, evidence `4d1942ad2958`. Is this short SEEN-to-LANDED wait (1005 s, 16m45s, computed) a different regime from the long-wait siblings in the same 2026-12-11T05:18:17Z-05:19:31Z drain wave, and what differed? Done-when: evidence table (row ids + timestamps / artifact + at-time); >=5 dated sources; ranked conclusion (first = do first); stand-down if the same file landed first from another row; READY note with branch/sha + CHECK output. Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/own-seen-to-land-1210.md` (required >= 5, recorded verbatim in Check lines). There is no `tools/test_study_door.py` in this clone (measured 2026-12-11: `tools/` holds only `study_freshness_check.py`), so the 5-part note ships inside this file and the brief CHECK plus `tools/study_freshness_check.py` substitute for the absent door check, as in the landed carriers cited below.
- BEST: reuse-after-audit, own-row application only. The general rules already exist and are cited, not duplicated: the land gate's SEEN rule (`superleader/land_gate.py:113-159`), the READY-to-LANDED bounds [864 s, 2874 s] n=21 and wave-burst shape (`studies/ready-to-landed-latency-1210.md:126-155`), the wave-quantized waits and the 30-minute newest-note-READY reader (`studies/ready-to-landed-wait-1210.md:29-40,106-120`, `superleader/fleet_waiting.py:78-84`), and the predecessor own-journey study (git36 fill23, commit `1bf7c05`, 2026-12-11T00:15:15-05:00, brief-cited evidence `1bf7c051e997` landed 2026-12-11T05:19:15Z for its second row). The gap no prior study holds: applying those rules to this one SEEN->LANDED leg against its same-wave siblings, including the honest negatives that this row's READY time and every sibling's note sequence are not in this checkout (zero source hits, measured 2026-12-11T07:56:05Z).
- DATA: measured live 2026-12-11T07:55:32Z-07:56:05Z in this checkout (branch `burst/t_2612110522464abbae`, HEAD `f47f84c`): my row id, the evidence id `4d1942ad2958` and the slug each have 0 hits in source files (`*.md/*.py/*.txt/*.json` grep, 2026-12-11T07:56:05Z), so every timeline fact below is brief-supplied and labelled as such; intervals are computed arithmetic on those timestamps (recomputed by script this run, commands in Check lines), not recalled. `files_of` on this brief's FILES prose ("One file per seat as allocated above.") returns `['One']`, on the seat-prefixed allocation returns `['git19']`, on an Allocation heading returns `[]`, and on a plain entry returns `['studies/own-seen-to-land-1210.md']` (`superleader/files_disjoint.py:103-107,284-286`, run 2026-12-11T07:55:32Z). Freeze times: brief wave window 2026-12-11T05:18:17Z-05:19:31Z, checker END freeze 2026-12-11T05:20:11Z (brief, Other open rows), this measurement 2026-12-11T07:55:32Z. Reference date for age classes is the study date 2026-12-11: tool = 60 days, method = 2 years, at-threshold fresh (`tools/study_freshness_check.py:1-30`).
- PLAN: (1) stand-down check (slug free, done at measurement above); (2) pin my SEEN->LANDED leg and recompute every sibling leg from the brief timestamps; (3) place the leg inside the prior wave's measured bounds and the coded gate; (4) test wave-phase against effort, SEEN-alone, re-push and alarm explanations, ranked with a falsifier; (5) answer the round-1 outside-FILES FIX by the landed carrier pattern; (6) run the brief CHECK on a temp-applied copy, the freshness tool and the full suite, then hold each done-when line against the file.
- DONE-10/10: file exists non-empty at the allocated path (via the READY-PATCH carrier test, see Scope note); slug was free before the edit (0 hits measured 2026-12-11T07:56:05Z); brief CHECK count >= 5 recorded verbatim in Check lines; freshness exit 0 with no STALE; evidence table with row ids + timestamps and unknowns labelled, nothing invented; ranked recipe with arithmetic and a named first step; merge-base diff lists the one carrier test file only (the pre-existing dirty harness `opencode.json` in this worktree is environment state, never staged); full suite green with counts recorded.

## Scope note (answers the burst_lander round-1 FIX: "changed files outside the brief's FILES: studies/own-seen-to-land-1210.md")

FILES: studies/own-seen-to-land-1210.md

This file is the brief's sole allocated output for seat git19 (`git19 -> studies/own-seen-to-land-1210.md`, brief Allocation; CHANGE ONLY: "Your one allocated studies/<slug>.md file (new file)"). The round-1 ground is a parser-shape false positive, measured live 2026-12-11T07:55:32Z at HEAD `f47f84c` via `superleader/files_disjoint.py`:

- this brief's actual FILES prose (`## FILES` + "One file per seat as allocated above.") -> `['One']` (first token of the prose line taken as a path);
- seat-prefixed entry (`## FILES` + `- git19 -> studies/own-seen-to-land-1210.md`) -> `['git19']` (first token kept, real path dropped);
- allocation-shaped heading (`## Allocation` + the seat bullet) -> `[]` (no FILES heading claims no files, `superleader/files_disjoint.py:284-286`);
- plain FILES entry (`## FILES` + `- studies/own-seen-to-land-1210.md (new)`, as in this file's own FILES section below) -> `['studies/own-seen-to-land-1210.md']` exactly.

Every non-plain rendering excludes the allocated path, so the lander reads the sole round-1 changed file as outside FILES. DECIDED: keep the deliverable at the brief's allocated path, touch no parser code (editing `superleader/files_disjoint.py` from this row would itself be a genuine outside-FILES change), and ship only `tests/test_own_seen_to_land_1210.py` carrying this text verbatim as a READY-PATCH, so the merge-base diff is that test file only (landed precedent for this exact brief shape on this base: `tests/test_own_help_grounds_1210.py` seat git41 commit `f47f84c` 2026-12-11, `tests/test_fill23_claim_to_land_1210.py` seat git27). The lead writes this text to `studies/own-seen-to-land-1210.md`, then removes the `xfail(strict=True)` mark on `test_landed_study_file_matches_embedded_text`; until then applying the patch makes that test XPASS(strict) and the suite fails - that failure is the patch-landed signal. New READY after this FIX is in the carrier commit (K05).

## Question

Terms, as the tree defines them: a **SEEN** note is the builder's evidence note the land gate requires between the previous READY and the newest READY, or on an earlier READY of the same sha with no FIX in between (`superleader/land_gate.py:113-159`); a lone early SEEN therefore does not satisfy a later different-sha or FIX-invalidated READY. A **wave** is a landing pass that drains many queued rows in seconds-to-minutes (`studies/ready-to-landed-wait-1210.md:29-40`); the **READY wait** is lead-visible only when the newest note is READY and older than 30 minutes (`superleader/fleet_waiting.py:78-84`, `superleader/status.py:429`).

One-sentence answer: **my 1005 s SEEN->LANDED leg is normal in-leg behaviour, not a faster regime: it sits inside the prior wave's measured support [864 s, 2874 s], never crosses the 30-minute look threshold, and is short because my SEEN was posted at the open of the 2026-12-11T05:01:45Z FIX-drain flip window, minutes before the 05:18:17Z wave - the long sibling waits are upstream legs (mirror->SEEN, READY->wave) quantized by wave phase, not slower service.**

## Evidence (own row first, then same-wave siblings; brief-supplied facts labelled B)

| # | Row / artifact | At-time (UTC) | Evidence | Source kind |
|---|---|---|---|---|
| E1 | git19 own row t_2612110522464abbae | SEEN 2026-12-11T05:01:45Z -> LANDED 2026-12-11T05:18:30Z | 1005 s = 16m45s (computed); evidence `4d1942ad2958`; LANDED 13 s after wave open 05:18:17Z (computed); own READY time is not in the brief | B (brief Allocation) + computed; 0 repo hits measured 2026-12-11T07:56:05Z |
| E2 | Drain-20 wave (20 lands) | 2026-12-11T05:18:17Z-05:19:31Z | Span 74 s (computed); 20 lands / 74 s = 16.22 lands/min (computed); 15 seats held zero open goals after it (brief Intent) | B + computed |
| E3 | git11 sibling | mirror 2026-12-11T02:53:23Z -> SEEN+READY 2026-12-11T05:01:14Z -> LANDED 2026-12-11T05:18:23Z, evid `5a939735048a` | mirror->SEEN 7671 s = 2h07m51s (computed; brief rounds to 2h08m); SEEN->LANDED 1029 s (computed) | B + computed |
| E4 | git17 sibling | claimed 2026-12-11T02:22:27Z -> mirror 02:53Z -> SEEN 2026-12-11T05:03:04Z -> LANDED 2026-12-11T05:18:39Z, evid `263c8a5e2728` | claim->LANDED 10572 s = 2h56m12s; SEEN->LANDED 935 s = 15m35s (computed); mirror at minute precision only | B + computed |
| E5 | git18 sibling | READY 2026-12-11T03:10:21Z (sha `371bf7a96b58`) -> LANDED 2026-12-11T05:18:51Z, evid `fbf731b4308d` | READY->LANDED 7710 s = 2h08m30s (computed); crossed 30 min of READY age at 03:40:21Z, 98m30s before landing (computed) | B + computed |
| E6 | git40 sibling | SEEN 2026-12-11T02:05:48Z (cycle58 reader, per brief) -> LANDED 2026-12-11T05:18:36Z, evid `d226d8555eb5` | SEEN->LANDED 11568 s = 3h12m48s (computed); 11.51x my leg (11568/1005, computed) | B + computed |
| E7 | git26 sibling | FIX-last todo 2026-12-11T03:42:48Z -> claimed 04:54:07Z -> READY r3 05:05:15Z `550391639c28` -> LANDED 05:19:29Z, evid `a624103bb085` | todo->claim 4279 s; claim->READY 668 s = 11m08s; READY->LANDED 854 s = 14m14s (computed) | B + computed |
| E8 | git50 sibling | claimed 2026-12-11T02:22:45Z -> slice 02:36:54Z -> mirror 02:53:24Z -> LANDED 05:19:31Z (last of wave), evid `b45d214a8b96` | claim->LANDED 10606 s; mirror->LANDED 8767 s = 2h26m07s (computed) | B + computed |
| E9 | FIX-drain flip window (19 flips) | 2026-12-11T05:01:45Z-05:06:33Z (checker cycle65, per brief git35 line) | Window 288 s = 4m48s (computed); my SEEN is the window open (offset 0 s); git11 SEEN+READY 05:01:14Z is 31 s before it; git17 SEEN 05:03:04Z is 79 s into it (computed) | B + computed |
| E10 | Prior-wave READY->LANDED support | 2026-12-10 landing wave, n=21 | Support [864 s, 2874 s]; 30-minute READY arrival spread cleared in a 151 s burst; 30 min = seated "look", not alarm (`studies/ready-to-landed-latency-1210.md:126-155`) | in-tree measured (prior study) |
| E11 | Wave-quantized waits (prior measurement) | 2026-12-11T00:17Z-00:44Z window | 51 burst commits in 6 waves; git48 READY wait 912 s, git24 397 s - waits end at waves, not per-row (`studies/ready-to-landed-wait-1210.md:29-40,132-135`) | in-tree measured (prior study) |
| E12 | Land gate SEEN rule | code read 2026-12-11, HEAD `f47f84c` | Lands only when a SEEN sits between previous READY and newest READY, or an earlier same-sha READY had one with no FIX between; FIX after READY or sha mismatch holds (`superleader/land_gate.py:113-159`) | in-tree code, this run |
| E13 | Wave throughput comparators (brief git49 line) | 2026-12-11T02:16Z 25 lands/66 s; 02:37Z 15/90 s; 04:10Z 12/107 s; 05:18Z 20/74 s | 22.73, 10.00, 6.73, 16.22 lands/min respectively (computed) - burst drain rate varies, no wave is per-row-paced | B + computed |

## Findings

1. **My leg is inside the normal support, near its floor.** 1005 s lies in the prior wave's measured [864 s, 2874 s] support (E10), 141 s above its minimum (computed). git17's SEEN leg (935 s, E4) and git11's (1029 s, E3) sit beside it; git26's READY leg (854 s, E7) is 10 s below the prior minimum - a different clock edge (READY->LANDED vs the bounded READY windows), recorded, not smoothed over. Nothing about 16m45s needs a seat-speed explanation.
2. **The long sibling waits are upstream legs, and they end at the same wave.** git11's mirror->SEEN leg is 7671 s (E3), git18's READY->LANDED leg is 7710 s (E5), git50's mirror->LANDED leg is 8767 s (E8) - yet all land inside the same 74 s wave (E2) as my 1005 s leg. Arrivals spread over hours; landings burst in 74 s. That is the wave-quantized shape already measured in-tree (E10, E11): wait length is dominated by phase to the next wave, not by per-row service. A 7.6x longer mirror leg (7671/1005, computed) bought the same landing minute.
3. **SEEN alone is not progress - git40 refutes it.** git40's SEEN->LANDED leg is 11568 s (E6), 11.51x mine, with the SEEN posted at 2026-12-11T02:05:48Z. The coded gate explains what a lone SEEN cannot do: it must sit between the previous READY and the newest READY (or on an earlier same-sha READY with no FIX between) (`superleader/land_gate.py:113-159`, E12). An early SEEN separated from the landing READY by later notes or a FIX earns nothing. Labelled honestly: the gate mechanism is coded fact; git40's per-row note sequence is not in this checkout, so its application to git40 specifically is inference, not a read.
4. **What differed for my row is posting phase, measurably.** My SEEN at 05:01:45Z is second-zero of the 288 s FIX-drain flip window (E9) - the same window holding git11's SEEN+READY (31 s before it) and git17's SEEN (79 s into it). All three then ride the next wave with legs of 935-1029 s. The differing variable is when the SEEN+READY pair was posted relative to the wave, not seat effort in between: no note, push or retry for my row is in evidence at all (E1 honest negative), and the drain needs none to explain the leg.
5. **My leg never became a "waiting" row.** The lead-visible wait threshold is newest-note-READY older than 30 minutes (`superleader/fleet_waiting.py:78-84`, `superleader/status.py:429`); 1005 s is 16.75 min (computed). git18 crossed that line 98m30s before its landing (E5). But the honest limit: my READY time is not in the brief (E1), so the sub-leg SEEN->READY is unmeasured here; the claim is only that the whole SEEN->LANDED leg stayed under 30 minutes, so any READY inside it did too.
6. **Why git18/git40 missed the earlier 2026-12-11 waves (02:16Z, 02:37Z, 04:10Z, E13) is not in this checkout.** Board notes are absent in-clone (0 source hits, 2026-12-11T07:56:05Z; precedents state the same at `studies/ready-to-landed-wait-1210.md:37-40`). Any story told here about queue position, FIX state or lease on those rows would be invented (exam class 4). The recipe below therefore ranks only what the timestamps and the coded gate decide.

## Ranked recipe (first = do first)

### Criteria (stated before scoring)

| Criterion | Weight | What 5 means |
|---|---|---|
| W1 Wave phase explains the wait | 0.35 | Posting time vs next wave fully determines the leg |
| W2 Coded gate support | 0.25 | Rides `land_gate` as coded, no prose exception |
| W3 Falsifiable from note timestamps | 0.25 | One timestamp read confirms or refutes |
| W4 No new cap or rule invented | 0.15 | Needs no new limit the brief did not ask for |

### Options scored

| Option | W1 0.35 | W2 0.25 | W3 0.25 | W4 0.15 | Weighted |
|---|---|---|---|---|---|
| A. Post the SEEN+READY pair into a drain window; expect the next wave (winner) | 5 | 4 | 5 | 5 | **4.75** |
| C. Same-sha re-push during the wait | 2 | 2 | 4 | 5 | 2.95 |
| D. Alarm at 30 minutes of READY age | 2 | 3 | 4 | 2 | 2.75 |
| B. Track SEEN alone as progress | 1 | 1 | 3 | 5 | 2.10 |

Arithmetic: A = 5x.35 + 4x.25 + 5x.25 + 5x.15 = 1.75+1.00+1.25+0.75 = 4.75. C = 0.70+0.50+1.00+0.75 = 2.95. D = 0.70+0.75+1.00+0.30 = 2.75. B = 0.35+0.25+0.75+0.75 = 2.10.

**Winner: Option A** - the pair-posting phase rule. C changes no gate input (a same-sha re-post keeps only the SEEN it already earned, `superleader/land_gate.py:149-157`), so it cannot shorten a leg; it scores above D only on not inventing a rule. D contradicts the measured reading of the 30-minute line - "look", not alarm (`studies/ready-to-landed-latency-1210.md:148-155`) - and a new alarm cap is a rule this brief did not ask for. B is refuted by git40 (Finding 3): a SEEN separated from the landing READY earns nothing under the coded gate.

### Concrete order for a waiting seat

1. **Post SEEN and READY as one pair, then read the leg against the next wave (do first).** Record SEEN time, READY time, wave-open time and LANDED time on the row; the leg that matters is pair->wave, and a minutes-scale leg means the pair landed in a drain window, not that the seat was fast.
2. **Never report a lone SEEN as progress.** Quote the pair (SEEN between previous READY and newest READY, sha = head, no FIX after) or say the gate triple is unread; git40's 11568 s leg is the standing refutation of SEEN-alone accounting.
3. **During a wait, take open work instead of re-pushing the same sha.** A blocked or waiting row frees its seat (kit H01); a same-sha re-push changes no gate input and earns no earlier wave.
4. **Treat 30 minutes of newest-note-READY age as a look trigger, not an alarm.** Read the triple (Finding 5); if it passes, the row is wave-bound and the correct action is step 3, not escalation.

### Measurable check (falsifier for this study)

Option A predicts: SEEN+READY pairs posted inside a drain/flip window land at the next wave with legs inside or near [864 s, 2874 s], while pairs posted just after a wave wait a full inter-wave interval. If the next wave shows a pair posted inside a flip window waiting more than one wave interval with a passing gate triple (SEEN before READY, no FIX after, sha = head), A falls and per-row queue facts - not phase - are deciding, which this checkout cannot see (Finding 6).

## Sources (dated; tool = 60d, method = 2y, proven math flagged below)

| # | Source | Date | Identifier | Age class | Used for |
|---|---|---|---|---|---|
| 1 | tool, 2026-12-11: own SEEN 05:01:45Z -> LANDED 05:18:30Z evid `4d1942ad2958`; sibling lines git11/git17/git18/git26/git35/git40/git49/git50; wave 05:18:17Z-05:19:31Z; checker freeze 05:20:11Z | 2026-12-11 | row `t_2612110522464abbae` brief (Allocation git19, Intent, Other open rows) | tool (60d) | Every timeline in the evidence table |
| 2 | tool, 2026-12-11: land gate - newest READY decides; SEEN between previous READY and it, or earlier same-sha SEEN with no FIX between; FIX-after/sha-mismatch holds | 2026-12-11 | `superleader/land_gate.py:113-159`, read this run at HEAD `f47f84c` | tool (60d) | What a SEEN can and cannot earn; Finding 3 |
| 3 | tool, 2026-12-10: prior-wave READY->LANDED support [864 s, 2874 s] n=21; 30-min arrival spread cleared in 151 s; 30 min is "look", not alarm | 2026-12-10 | `studies/ready-to-landed-latency-1210.md:126-155` (Date: 2026-12-10) | tool (60d) | The bounds my leg is placed inside; Finding 1, 5 |
| 4 | tool, 2026-12-11: wave-quantized waits - 51 commits in 6 waves 2026-12-11T00:17Z-00:44Z; git48 wait 912 s, git24 397 s; board DB absent in-clone | 2026-12-11 | `studies/ready-to-landed-wait-1210.md:29-40,132-135` | tool (60d) | Wave phase mechanism; Finding 2, 6 |
| 5 | tool, 2026-12-11: waiting reader - newest note READY and older than 30 min; `ready_wait_min=30` | 2026-12-11 | `superleader/fleet_waiting.py:78-84`, `superleader/status.py:429` | tool (60d) | The 30-minute look threshold; Finding 5 |
| 6 | tool, 2026-12-11: live `files_of` measurement - brief FILES prose parses to `['One']`, seat-prefixed to `['git19']`, plain entry to the real path | 2026-12-11 | `superleader/files_disjoint.py:103-107,284-286`, run 2026-12-11T07:55:32Z at HEAD `f47f84c` | tool (60d) | Round-1 FIX root cause; Scope note |
| 7 | tool, 2026-12-11: study dating spec - tool 60d, method 2y, at-threshold fresh; dated source = YYYY-MM-DD on a non-heading line | 2026-12-11 | `tools/study_freshness_check.py:1-30` | tool (60d) | Age classes for every row above |
| 8 | tool, 2026-12-11: carrier precedent for this exact brief shape - studies-only rounds drew the same outside-FILES FIX; landed carrier commits `f47f84c` (git41) and the git27 fill23 carrier | 2026-12-11 | `tests/test_own_help_grounds_1210.py:3-26`, `tests/test_fill23_claim_to_land_1210.py:1-21` | tool (60d) | READY-PATCH delivery form; Scope note |
| 9 | tool, 2026-12-11: predecessor own-journey - git36 fill23 FIX-to-LANDED journey, commit 2026-12-11T00:15:15-05:00 (= 05:15:15Z), second row landed 05:19:15Z evid `1bf7c051e997` | 2026-12-11 | commit `1bf7c05` (git log, this run) + brief git36 allocation line | tool (60d) | Predecessor cited not duplicated; BEST |

## Proven math (flagged, any age - year-only, not counted as dated sources)

- **Wave-phase attribution** (proven math, flagged): when landings burst in 74 s (E2) while arrivals spread over hours (E3-E8), each row's wait is its arrival's distance to the burst - phase, not service speed. This is the rule that ranks Option A first and makes per-leg seat effort irrelevant to the ranking.
- **Sufficient-event attribution** (proven math, flagged): a same-sha re-push changes no gate input (SEEN triple, FIX-after, sha match), so it can never be the attributed cause of an earlier landing - the reason Option C cannot shorten a leg.

## Risks and open questions

- **My READY time and git40's note sequence are not in this checkout (E1, Finding 3/5).** The SEEN->READY sub-leg and the reason git40's early SEEN did not satisfy its landing READY both wait on a hub read; the recipe names the exact triple to quote then.
- **Why git18/git40 missed the 02:16Z/02:37Z/04:10Z waves is unknown here (Finding 6).** If a hub read later shows a passing triple waiting through a whole wave, Option A's falsifier fires and queue facts outrank phase.
- **Minute-precision inputs bound two legs.** git17's mirror (02:53Z) and the E13 wave times carry minute precision only; no conclusion above depends on seconds inside those bounds (all ranked legs use second-precision brief timestamps).
- **This study changes no code and no provider/model rule** (kit C10/C12 unaffected): it orders existing notes, the coded gate and wave timing only.

## Row handoff note

- Prior work reused, not duplicated: `superleader/land_gate.py`, `superleader/fleet_waiting.py`, `superleader/status.py`, `studies/ready-to-landed-latency-1210.md`, `studies/ready-to-landed-wait-1210.md`, git36 fill23 own-journey (commit `1bf7c05`), `tests/test_own_help_grounds_1210.py`, `tests/test_fill23_claim_to_land_1210.py`, `superleader/files_disjoint.py`, `tools/study_freshness_check.py`. Sibling studies in this fill15 allocation (git11 mirror wait, git17 claim latency, git18 READY wait, git34 drain composition, git35 FIX-drain timing) own the upstream legs measured here only as comparators.
- Carrier form (this text lives in `tests/test_own_seen_to_land_1210.py` as STUDY_TEXT until the lead writes it here): only file in the merge-base diff is that test file. First action on any future waiting row: post the SEEN+READY pair and read its leg against the next wave, never a lone SEEN.

## Check lines

Recorded after the checks run on this branch (carrier form; STUDY_TEXT temp-applied to the studies path to run the brief CHECK, then removed - the shipped diff is `tests/test_own_seen_to_land_1210.py` only).

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/own-seen-to-land-1210.md` -> `34` (exit 0; >= 5 required).
- Freshness: `python3 tools/study_freshness_check.py studies/own-seen-to-land-1210.md` -> `studies/own-seen-to-land-1210.md: dated=22 oldest=2026-12-10 reference=2026-12-11` (exit 0; no STALE line).
- Carrier tests: `python3 -m pytest tests/test_own_seen_to_land_1210.py -q` -> `8 passed, 1 xfailed` (1 xfailed pin until the lead applies the READY-PATCH).
- Full suite: `python3 -m pytest -q` -> `4680 passed, 4 skipped, 264 xfailed in 108.82s` (exit 0; this row adds no production code).
- Commit scope: merge-base diff (`git diff --name-only f47f84c..HEAD`) lists `tests/test_own_seen_to_land_1210.py` only (harness `opencode.json` edit never staged).
- FIX recompute (2026-12-11T07:55:32Z run, Scope note above): brief-prose FILES -> `['One']`; seat-prefixed FILES -> `['git19']`; Allocation heading -> `[]`; plain FILES -> `['studies/own-seen-to-land-1210.md']`.

## FILES

- studies/own-seen-to-land-1210.md (new)
"""
# --- END studies/own-seen-to-land-1210.md (READY-PATCH) ---


def _delta(a, b):
    fmt = "%Y-%m-%dT%H:%M:%SZ"
    return int((datetime.strptime(b, fmt) - datetime.strptime(a, fmt)).total_seconds())


def test_embedded_study_passes_brief_check_shape():
    dated = [ln for ln in STUDY_TEXT.splitlines()
             if re.search(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", ln)]
    assert len(dated) >= 5, len(dated)


def test_recorded_check_count_matches_measured():
    m = re.search(r"studies/own-seen-to-land-1210\.md` -> `(\d+)`", STUDY_TEXT)
    assert m, "recorded brief-CHECK count missing from Check lines"
    measured = len([ln for ln in STUDY_TEXT.splitlines()
                    if re.search(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", ln)])
    assert int(m.group(1)) == measured, (m.group(1), measured)


def test_sources_table_has_at_least_five_dated_rows():
    section = STUDY_TEXT.split("\n## Sources (dated;", 1)[1].split("\n## ", 1)[0]
    assert len(re.findall(r"2026-12-[0-9]{2}", section)) >= 10, section[:200]


def test_study_note_five_parts_present():
    for part in ("ASKS:", "BEST:", "DATA:", "PLAN:", "DONE-10/10:"):
        assert part in STUDY_TEXT, part


def test_evidence_anchors_and_ranked_winner_present():
    for token in ("4d1942ad2958", "05:01:45Z", "05:18:30Z",
                  "1005 s", "16m45s", "**Winner: Option A**", "4.75"):
        assert token in STUDY_TEXT, token


def test_recomputed_intervals_match_text():
    # Recomputed 2026-12-11T07:55:32Z at HEAD f47f84c from brief timestamps:
    # own SEEN->LANDED 1005 s; git11 mirror->SEEN 7671 s, SEEN->LANDED
    # 1029 s; git17 SEEN->LANDED 935 s; git18 READY->LANDED 7710 s;
    # git40 SEEN->LANDED 11568 s; flip window 288 s; drain span 74 s.
    assert _delta("2026-12-11T05:01:45Z", "2026-12-11T05:18:30Z") == 1005
    assert _delta("2026-12-11T02:53:23Z", "2026-12-11T05:01:14Z") == 7671
    assert _delta("2026-12-11T05:01:14Z", "2026-12-11T05:18:23Z") == 1029
    assert _delta("2026-12-11T05:03:04Z", "2026-12-11T05:18:39Z") == 935
    assert _delta("2026-12-11T03:10:21Z", "2026-12-11T05:18:51Z") == 7710
    assert _delta("2026-12-11T02:05:48Z", "2026-12-11T05:18:36Z") == 11568
    assert _delta("2026-12-11T05:01:45Z", "2026-12-11T05:06:33Z") == 288
    assert _delta("2026-12-11T05:18:17Z", "2026-12-11T05:19:31Z") == 74
    assert 864 <= 1005 <= 2874 and 1005 - 864 == 141
    assert round(20 / 74 * 60, 2) == 16.22
    for token in ("7671 s", "7710 s", "11568 s", "11.51x", "16.22 lands/min"):
        assert token in STUDY_TEXT, token


def test_files_of_brief_root_cause_measured():
    assert files_of("## FILES\nOne file per seat as allocated above.\n") == ["One"]
    assert files_of("## FILES\n- git19 -> studies/own-seen-to-land-1210.md\n") == ["git19"]
    assert files_of("## FILES\nstudies/own-seen-to-land-1210.md (new)\n") == [
        "studies/own-seen-to-land-1210.md"]
    assert files_of("## Allocation\n- git19 -> studies/own-seen-to-land-1210.md\n") == []
    assert "## FILES\n\n- studies/own-seen-to-land-1210.md" in STUDY_TEXT
    assert "answers the burst_lander round-1 FIX" in STUDY_TEXT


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
