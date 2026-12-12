# git49 wave-32 landing: row t_261212034117ccb77c committed 2026-12-12T04:24:33Z, LANDED 2026-12-12T04:27:07Z (154 s lag), 9th of 25 on the git clock, 9th of 22 enumerated hub seconds

Slug: `git49-wave32-landing-1212` · Seat: git49 · Row: t_261212034117ccb77c (fill24b subject row, landed in the wave; this file is the fill22 follow-up study)
Date: 2026-12-12
Freeze: git clocks measured 2026-12-12 at HEAD `f4ea304727ec2e00dcf7b1b5fe41d7496c611a27`
(committer 2026-12-11T23:53:05-05:00 = 2026-12-12T04:53:05Z); hub clocks are the
fill22 brief's values (leader probe 2026-12-12T04:30:34Z, OPEN=0 per seat).
Every number names its clock and provenance tier: **B** brief-supplied (hub
relayed), **G** measured in git this run, **C** code read this run, **D**
derived by stdlib `datetime` from quoted clocks, **NIC** not in this clone.
Thresholds: a tool/API/model source within 60 days and a method within 2 years
of 2026-12-12; proven math any age, named and not counted in the dated tally.
`tools/test_study_door.py` does not exist in this checkout (`tools/` holds only
`study_freshness_check.py`, read 2026-12-12), so the FIRST-GO STUDY note lives
on this, the row's only file, as the landed study rows do
(`studies/git49-wave29-landing-1212.md:13-16`, read 2026-12-12).

## STUDY note (FIRST-GO, written before the first edit on this row)

- **ASKS**: Audit git49's own landed row t_261212034117ccb77c (LANDED
  2026-12-12T04:27:07Z, brief clock): full note chain filed -> claim -> READY
  -> commit -> LANDED with timestamps, READY -> LANDED latency, first-try or
  FIX-rounds, brief-404/mirror lag if any, then >=5 dated sources and a ranked
  fleet lesson. One new study file only; cite row ids and note timestamps;
  state freeze times; invent nothing; verify squash equivalence myself, do
  not assume it.
- **BEST**: The landed commit is in this clone's history (E2), so the git legs
  are measured, not relayed; the hub legs (claim, READY, LANDED note) are not
  in the clone (`notes_of` drops note `at` epochs, E8), so they are reported
  as Tier B values or explicit brackets. This wave differs from the
  predecessor wave (2026-12-12T03:28Z) in lag sign: the drift runs UP
  149 s -> 161 s exactly because the hub span (54 s) exceeds the git span
  (42 s) this time — the identity lag-end minus lag-start = hub span minus
  git span holds to the second (E9, F3).
- **DATA**: Brief clocks (B): LANDED 2026-12-12T04:27:07Z for this row, wave
  flips 2026-12-12T04:26:47Z-04:27:41Z (25 rows, 22 enumerated seconds),
  zero-seat census 2026-12-12T04:30:34Z, 11 READY rows still awaiting verdicts
  at freeze. Git clocks (G): commit `ff3039e403dc` (committer
  2026-12-12T04:24:33Z, parent `cf96fd002011`), full 25-commit segment replay
  `3adb38101f92..8cf267b4dfc5` at HEAD `f4ea304727ec`. Code (C):
  `burst/supervisor.py:102-106`, `superleader/land_gate.py:110-159`, read
  2026-12-12. No board export with this row's SEEN/BURST/READY note timestamps
  is in this checkout: those legs are brackets, never point values.
- **PLAN**: (1) stand-down check: slug absent from `studies/` (brief CHECK red
  first: grep exit 2, measured 2026-12-12), so write it; (2) verify the landed
  commit by `git show`, parent/child chain, blob identity and ancestry, and
  replay the whole 25-commit segment against the 22 brief seconds; (3) compute
  every leg with stdlib `datetime`; (4) rank fleet lessons, first = do first;
  (5) run the brief CHECK, the freshness tool, and the suite.
- **DONE-10/10**: evidence table (row id + at-time + provenance per leg);
  READY -> LANDED stated as a bracket with the provable commit -> LANDED leg
  measured; first-try verdict evidenced; >=5 dated sources inventoried;
  ranked conclusion with winner and first executable step; CHECK output
  measured, not claimed; `git status` shows only this one studies file.

## Question

git49's row `t_261212034117ccb77c` (`git49-wave29-landing-1212`, itself the
fill24b study of the 2026-12-12T03:28:45Z wave) landed in the next
burst_lander wave of 2026-12-12T04:26:47Z-04:27:41Z: 25 rows flipped LANDED
(brief clock), zeroing the twenty-two seats named in the fill22 allocation.
What does git49's own chain measure — legs, latency, first-try or retry — and
what does its position inside that wave add to the lead's landing rules?

## Evidence table

| # | Evidence | Row / artifact | At-time (UTC) | Prov. | What it proves |
|---|---|---|---|---|---|
| E1 | Subject row filed, from row-id digits `261212034117` parsed YYMMDDHHMMSS (encoding validated in `tests/test_dispatch_order_effects_1210.py:158`, read 2026-12-12) | t_261212034117ccb77c | 2026-12-12T03:41:17Z | G (encoding) | filing instant; left bracket for claim and READY |
| E2 | Landed commit `ff3039e403dc375eb9c15a5f2132ec2e538a0ce1`, subject "SL-GOAL study git49-wave29-landing-1212 [fill24b] (burst agent git49, row t_261212034117ccb77c)", adds `studies/git49-wave29-landing-1212.md` only (288 insertions, 1 file); author time equals committer time | subject row | 2026-12-12T04:24:33Z (`2026-12-11T23:24:33-05:00` in git) | G (`git show`, `git diff-tree` this run) | commit instant; the landed output is the predecessor wave29 study itself |
| E3 | Squash equivalence, verified not assumed: commit resolves in this clone, is an ancestor of HEAD `f4ea304727ec` (`git merge-base --is-ancestor` exits 0), its parent is `cf96fd002011` (git43) and its child is `4890b430ebe5` (git50); blob `2716e8881727` of the landed file at this commit equals the blob at HEAD exactly, and `git log --all --grep=t_261212034117ccb77c` shows only this one commit | subject row | measured 2026-12-12 | G | the landed content on main is byte-identical to the landed commit's content; no later edit in this clone |
| E4 | LANDED note for the subject row ("done 04:27:07Z" per fill22 allocation, git49 line) | subject row | 2026-12-12T04:27:07Z | B (fill22 allocation, git49 line) | commit -> LANDED leg = 154 s (D); 9th of the 22 enumerated flips and 9th of 25 git-side (E9) |
| E5 | Parent commit `cf96fd0020117da6113cff2e8f4d44556fe2abea` (git43, row t_261212034114dec1d1), brief LANDED 2026-12-12T04:27:03Z | git43 row | commit 2026-12-12T04:24:31Z; LANDED 2026-12-12T04:27:03Z | G commit; B LANDED | git49 sits 2 s behind git43 on the git clock, 4 s on the hub clock — the 4 s hub gap is this wave's joint-second-largest early gap (E9) |
| E6 | First-try evidence: exactly one commit in `git log --all --grep=t_261212034117ccb77c` (E2/E3); the fill22 brief names no FIX round for git49 in this wave (its only FIX mention is git15 evidence-only: "WORKFLOW-PATCH proof landed; FIX closed (fleet main 3adb381)", B — and `3adb38101f92` independently measures as this segment's base commit, E9) | subject row | measured 2026-12-12; brief 2026-12-12 | G + B | no FIX round evidenced for this row: first-try landing (the absence claim is Tier B + git grep) |
| E7 | The 3 non-enumerated segment commits are git8's SL-PLAN `f3920975ff9d` (row t_261212035314ef4d4a, commit 2026-12-12T04:24:37Z), git2's `git2-wave30-landing-1212` `cf2d564018d6` (row t_2612120351486f3969, 04:24:40Z) and git9's SL-PLAN `ab61862c2769` (row t_261212035314a0cd39, 04:24:41Z); the brief enumerates no hub second for any of them | git8/git2/git9 rows | commits 2026-12-12T04:24:37Z-04:24:41Z; hub seconds NIC | G commits; B absence | full-wave position counts differ by clock basis (E9); these 3 hub seconds are never invented here |
| E8 | Claim/SEEN/READY note instants for this row are absent from this checkout: board events carry `at` epochs but `notes_of` keeps only `by`+`note` and drops `at` | `burst/supervisor.py:102-106` | code read 2026-12-12 | C | READY -> LANDED cannot be a point value here; bracket only (see Stage table) |
| E9 | Wave replay: `git rev-list --count 3adb38101f92..8cf267b4dfc5` = 25 commits (G); segment base `3adb38101f92` is exactly the brief's "fleet main 3adb381" (E6); git span 2026-12-12T04:24:18Z-04:25:00Z = 42 s; brief hub window 04:26:47Z-04:27:41Z = 54 s (the 22 enumerated seconds span the same 54 s, first = git32, last = git23); per-row commit -> LANDED lags rise monotonically 149 s -> 161 s in enumerated order (+12 s = 54 - 42, the span difference, D); git order and brief order agree on all 22 enumerated rows; the 3 interleaved non-enumerated commits (E7) all sit after position 10 git-side, so git49 is 9th on both bases | 25 rows, table below | 2026-12-12 | G shas/times; B LANDED clocks; D lags | the wave is one ordered batch on both clocks whose lag tail is set by the hub-minus-git span difference, opposite in sign to the predecessor wave |
| E10 | Census: this seat at zero open goals after the wave (OPEN=0 for all 22 allocated seats); this fill22 row itself was filed 2026-12-12T04:31:19Z (row-id digits `261212043119`, E1 encoding) | git49 seat; this row t_26121204311917fb7d | 2026-12-12T04:30:34Z; 2026-12-12T04:31:19Z | B (fill22 brief, leader probe); G (encoding) | LANDED -> census leg = 207 s (D); LANDED -> refill filing = 252 s (D); this study is the refill |

## Stage durations (computed 2026-12-12, stdlib `datetime` from E1/E2/E4/E10)

| Leg | From -> To | Duration | Provenance |
|---|---|---|---|
| filed -> claim | 2026-12-12T03:41:17Z -> unknown, inside [filed, commit] | provable bracket 0-2596 s | D (E1/E2/E8) |
| claim -> commit (work leg) | unknown -> 2026-12-12T04:24:33Z | provable bracket 0-2596 s, sharing the same 2596 s with the leg above | D (E1/E2/E8) |
| filed -> commit | 2026-12-12T03:41:17Z -> 2026-12-12T04:24:33Z | **2596 s = 43m16s** | D (E1/E2) |
| READY -> LANDED | READY unknown, inside (commit, LANDED] (a READY note carries the branch/sha, so it follows the commit it names) | provable bracket 0-154 s | D (E2/E4/E8) |
| commit -> LANDED | 2026-12-12T04:24:33Z -> 2026-12-12T04:27:07Z | **154 s = 2m34s** | D (E2/E4) |
| **filed -> LANDED (total)** | 2026-12-12T03:41:17Z -> 2026-12-12T04:27:07Z | **2750 s = 45m50s** | D (E1/E4) |
| LANDED -> zero-seat census | 2026-12-12T04:27:07Z -> 2026-12-12T04:30:34Z | 207 s = 3m27s | D (E4/E10) |
| LANDED -> refill filed | 2026-12-12T04:27:07Z -> 2026-12-12T04:31:19Z | 252 s = 4m12s | D (E4/E10) |

94.4% of this row's filed -> LANDED life is pre-commit (2596/2750 s, D); the
provable post-commit leg is 154 s, and READY -> LANDED is at most that. Any
split of the 2596 s between queue-wait and work is unknowable from this
checkout (E8) and none is picked here.

## Cohort table: the 22 enumerated rows of the 25-commit wave (git replay + brief LANDED clocks, 2026-12-12)

| Pos (enum.) | Seat | Commit (git, UTC) | LANDED (brief, UTC) | Lag (s) |
|---|---|---|---|---|
| 1 | git32 | 04:24:18Z | 04:26:47Z | 149 |
| 2 | git28 | 04:24:20Z | 04:26:49Z | 149 |
| 3 | git45 | 04:24:23Z | 04:26:52Z | 149 |
| 4 | git38 | 04:24:25Z | 04:26:54Z | 149 |
| 5 | git31 | 04:24:27Z | 04:26:57Z | 150 |
| 6 | git39 | 04:24:28Z | 04:26:59Z | 151 |
| 7 | git13 | 04:24:30Z | 04:27:01Z | 151 |
| 8 | git43 | 04:24:31Z | 04:27:03Z | 152 |
| **9** | **git49 (subject)** | **04:24:33Z** | **04:27:07Z** | **154** |
| 10 | git50 | 04:24:35Z | 04:27:09Z | 154 |
| 11 | git44 | 04:24:38Z | 04:27:14Z | 156 |
| 12 | git26 | 04:24:43Z | 04:27:20Z | 157 |
| 13 | git11 | 04:24:45Z | 04:27:22Z | 157 |
| 14 | git40 | 04:24:46Z | 04:27:25Z | 159 |
| 15 | git30 | 04:24:48Z | 04:27:27Z | 159 |
| 16 | git27 | 04:24:50Z | 04:27:29Z | 159 |
| 17 | git46 | 04:24:52Z | 04:27:31Z | 159 |
| 18 | git25 | 04:24:53Z | 04:27:33Z | 160 |
| 19 | git35 | 04:24:55Z | 04:27:35Z | 160 |
| 20 | git29 | 04:24:56Z | 04:27:37Z | 161 |
| 21 | git12 | 04:24:58Z | 04:27:39Z | 161 |
| 22 | git23 | 04:25:00Z | 04:27:41Z | 161 |

Interleaved non-enumerated commits (E7, git-side positions 11, 13, 14):
git8 SL-PLAN `f3920975ff9d` 04:24:37Z, git2 `cf2d564018d6` 04:24:40Z,
git9 SL-PLAN `ab61862c2769` 04:24:41Z; hub seconds NIC, lags NIC.

Wave arithmetic (D, 2026-12-12): git span 42 s (25 commits = 35.71/min
git-side; the 22 enumerated commits also span 42 s); hub window 54 s (25
flips per brief = 27.78/min hub-side; the 22 enumerated seconds span the same
54 s). Git gaps are 1-3 s (median 2 s) everywhere except 5 s at enumerated
pos 12 (git44 -> git26); hub gaps are 2 s (median 2 s) except 3 s at pos 3
and 5, 4 s at pos 9 (the subject row), 5 s at pos 11 and 6 s at pos 12.
Lags rise monotonically 149 s -> 161 s across enumerated positions — never
once decreasing (E9). Order is identical on both clocks for all 22
enumerated rows (22/22 positions agree, E9), and because the 3 interleaved
commits sit at git-side positions 11/13/14, the subject row is 9th on every
basis: 9/22 enumerated, 9/25 full git-side.

## Findings

**F1 - First-try, early-middle wave.** One commit naming this row (E2/E6), no
FIX round evidenced, position 9/22 enumerated and 9/25 git-side (E9, cohort
table) — the same position number on both bases and both counts, because all
3 interleaved commits land after position 10 (E7). git49's 154 s lag sits
mid-rise in the wave's monotone 149 s -> 161 s ramp, lifted +2 s by the 4 s
hub gap at its own position boundary (E5/E9).

**F2 - READY -> LANDED is bounded at 154 s and is a batch offset, not service.**
The provable legs are commit -> LANDED = 154 s here and 149-161 s across the
enumerated wave (E9): a stamp lag set by batch position, not per-row service
time. READY -> LANDED inherits the bracket 0-154 s (Stage table). Quoting the
2 s median git gap as "landing latency" would understate the hub-visible wait
by ~152 s.

**F3 - The lag drifts UP here, down in the predecessor wave; the span difference predicts the sign.**
Wave-29 lags fell 233 s -> 200 s (-33 s) over a 100 s git span vs 70 s hub
window (`studies/git49-wave29-landing-1212.md` E9, read 2026-12-12). Wave-32
lags rise 149 s -> 161 s (+12 s) over a 42 s git span vs 54 s hub window:
161 - 149 = 12 = 54 - 42 exactly (D, E9). The drift is arithmetic, not a
trend to extrapolate: whichever clock spans wider eats the difference into
the lag ramp. Cause labelling: spans and ramp are measured (E9); any
mechanism (hub stamps issued on a ~2 s cadence with 4-6 s stalls at
positions 9/11/12 over a faster 42 s git apply) is a ranked hypothesis
fitting the numbers, not asserted fact. A single median lag (156.5 s, D)
would hide the ramp entirely.

**F4 - Both clocks agree on order; the count basis moves only after position 10.**
Order matches 22/22 enumerated (E9), but the full segment is 25 commits (E9):
the 3 extra commits (git8 plan, git2 wave30, git9 plan, E7) insert at
git-side positions 11, 13, 14. So rows at enumerated positions 1-10 — git49
included — hold the same number on both bases, while enumerated pos 11
(git44) is already git-side pos 12. Writing "git23 was 22nd of 25" or "9th of
25 hub seconds" from either basis alone would misstate the other clock.

**F5 - Pre-commit time dominates, and its spread is a filing-cohort artifact.**
Filed -> commit is 2596 s of 2750 s (94.4%, Stage table), yet across the wave
filed -> commit ranges from 1981 s (git29, filed 2026-12-12T03:51:55Z) to
4114 s (git12, filed 2026-12-12T03:16:24Z) — a 2133 s spread (D) — while
every commit stamp lands inside one 42 s window. The spread decomposes by
filing cluster (D from E1 encoding): 4 rows filed 2026-12-12T03:16:22Z-
03:16:39Z measure 4064-4114 s; git31 filed 03:23:50Z measures 3637 s; 16 rows
filed 03:40:42Z-03:41:19Z measure 2596-2654 s (a 58 s spread); git29 filed
03:51:55Z measures 1981 s. Filing instants spread over 2133 s compress into
1-5 s commit gaps, so the committer clock here reads as the lander's apply
queue draining (hypothesis, F3/F4), and filed -> commit must not be read as
builder work time for wave rows: within the subject row's own 03:41 cluster
it varies by only 58 s, so most of its variance is when the cohort was
filed, not how long builders worked. git49's 2596 s ties git38 and git50 at
the cluster minimum (D).

**F6 - The seat emptied and refilled within about four minutes.** LANDED
04:27:07Z (B) to zero-open census 04:30:34Z (B) is 207 s (E10); this fill22
row was filed 2026-12-12T04:31:19Z (G encoding), 252 s after the LANDED note
(E10). At freeze the brief also reports 11 READY rows still awaiting verdicts
and lists git15's row as evidence-only with fleet main `3adb381` (B) — the
same sha measures as this segment's base (E9), tying the evidence-only line
to this wave's first commit without touching it. Neither item is actioned by
this study. No brief-404 or mirror-lag episode is evidenced for this row in
this checkout (absence claim Tier B + git grep, E6/E8).

## Sources

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | Fill22 row brief t_26121204311917fb7d: git49 allocation (done 04:27:07Z), 25-flip wave 04:26:47Z-04:27:41Z, census 04:30:34Z, 11 READY rows awaiting verdicts, git15 evidence-only at fleet main 3adb381 | 2026-12-12 | data (board relay), 0d | E4, E6, E9 hub clocks, E10 |
| S2 | Commit `ff3039e403dc375eb9c15a5f2132ec2e538a0ce1` (subject row), 1 file 288 insertions, parent `cf96fd002011` | 2026-12-12T04:24:33Z | tool/git, 0d | E2, E3, stage legs |
| S3 | Wave replay: `git rev-list 3adb38101f92..8cf267b4dfc5` = 25 commits at HEAD `f4ea304727ec`, order/gaps/lags recomputed this run; base `3adb38101f92` (committer 2026-12-12T04:14:26Z) | 2026-12-12 | tool/git, 0d | E5, E7, E9, cohort table, F3/F4 |
| S4 | `studies/git49-wave29-landing-1212.md` (the landed subject file): predecessor wave lags 200-233 s falling in three tiers, both-clocks method, `notes_of` bracket, commit `dbba457a8ec4` at 2026-12-12T03:25:01Z | 2026-12-12 | tool/study, 0d | E2 subject identity, F3/F5 framing |
| S5 | `superleader/land_gate.py:110-159` (`decide()`: newest READY decides; SEEN-in-window, no later FIX, sha prefix-match; read 2026-12-12) | 2026-12-12 | tool/code, 0d | E8-adjacent gate legs, R1 |
| S6 | `burst/supervisor.py:102-106` (`notes_of` drops `at`); read 2026-12-12 | 2026-12-12 | tool/code, 0d | E8, R1 |
| S7 | `tests/test_dispatch_order_effects_1210.py:158` (row-id YYMMDDHHMMSS encoding); read 2026-12-12 | 2026-12-12 | tool/test, 0d | E1 filing instant, E10 refill filing |
| S8 | `studies/git8-wave30-landing-1212.md` (predecessor-wave squash-equivalence and enumerated-position discipline) | 2026-12-12 | method/study, 0d | evidence format, E3/E7 framing |
| S9 | `tools/study_freshness_check.py` (60-day tool / 2-year method freshness rule); read 2026-12-12 | 2026-12-12 | tool, 0d | dated tally below |

Dated tally: S1-S9 = 9 dated sources, all within the 60-day tool/data class.
Proven math (not counted): duration arithmetic, span/gap/lag ratios and the
span-difference identity (any age).
Nearest predecessors and the gap each leaves: S4 prices the
2026-12-12T03:28:45Z 25-wave to its freeze but its lag model is a fall in
three tiers (233 s -> 200 s) over a git span wider than the hub span — this
wave rises monotonically (149 s -> 161 s) over a hub span wider than the git
span, so the falling-tier model does not transfer and the sign rule (F3) is
this file's addition; S8 verifies one subject row's squash equivalence at
the wave30 freeze but does not replay a full segment from a named base
sha. Neither reconstructs this row's landing inside the 2026-12-12T04:26Z
flush with segment base `3adb38101f92` measured — that is this file's
contribution (Stage + Cohort tables, 2026-12-12).

## Ranked fleet lessons (first = do first)

1. **R1 - Publish READY and claim clocks beside done_at.** Export `claimed_at`
   and note `at` epochs (`burst/supervisor.py:102-106` drops them, E8) so
   READY -> LANDED becomes a measurement instead of the 0-154 s bracket above.
   Winner: highest information per cost; the board already writes the epochs.
2. **R2 - Quote (n, git span, hub span, lag start -> end) together, always.**
   This wave: n=25 (22 enumerated), 42 s git span, 54 s hub window, lags
   149 s -> 161 s rising (E9). The ramp's sign and size are forced by the
   span difference (+12 s = 54 - 42, F3); a lone "27.78/min" or a lone median
   lag (156.5 s, D) hides which clock ran wider. Four numbers, no exceptions.
3. **R3 - State enumerated vs full-wave position separately.** git49 is 9th
   of 22 enumerated hub seconds and 9th of 25 git commits (E7/E9) — same
   number here only because all 3 interleaved commits sit after position 10;
   git44 is already 11th enumerated but 12th git-side (F4). Writing "9th of
   25 hub seconds" would invent the git8/git2/git9 hub stamps (NIC, E7); the
   discipline costs one clause.
4. **R4 - Read burst-wave committer gaps as lander apply pace, not builder
   pace.** 25 seats cannot commit 1-3 s apart (F5); filed instants spread
   2133 s compress into a 42 s commit window, and filed -> commit for wave
   rows is filing cohort + pickup + work + queue smeared into lander
   stamps — within one filing cluster it varies by only 58 s, so replays
   must say so, and must not rank builders by it.
5. **R5 - Refill on the LANDED clock.** Seat free at 04:27:07Z, zero at the
   04:30:34Z census (207 s, E10/F6), refill row filed 252 s after LANDED.
   Assign the refill when the LANDED note posts; census-time refills price
   minutes of idle fleet per seat.

First executable step: **R1** as one plumbing row — done lists carry
`claimed_at` + note `at` epochs; `notes_of` keeps `at`
(`burst/supervisor.py:102-106`, read 2026-12-12).

## What would refute this study

Any replay of this clone showing (a) `ff3039e403dc` not an ancestor of HEAD
`f4ea304727ec` or its parent not `cf96fd002011`, (b) the 25-commit segment
`3adb38101f92..8cf267b4dfc5` with a different count, order, or the git23
commit `8cf267b4dfc5` elsewhere, (c) a measured READY timestamp for
t_261212034117ccb77c outside (04:24:33Z, 04:27:07Z], or (d) a git49 FIX note
for this row — each kills the leg it touches; (b) also kills F3/F4.

## Risks and open questions

- Hub clocks (E4, E10, cohort LANDED column) are Tier B: no in-tree artifact
  carries them. If the hub clock differed, lags move together; every git leg
  (2596 s filed -> commit, 42 s span, 2 s median gaps) is unaffected.
- The span-difference mechanism (F3) and apply-queue reading (F5) are ranked
  hypotheses fitting measured spacings, not evidenced causes; the clone holds
  no lander run log for this wave.
- The 3 interleaved rows' hub LANDED seconds are NIC (E7); if they later
  surface outside their git-side brackets (04:24:37Z-04:24:41Z commits
  between git50's and git26's enumerated hub seconds), the order-agreement
  and position claims (E9) need re-grading. The brief window end 04:27:41Z
  is B and is quoted, not derived.
- READY -> LANDED stays a 0-154 s bracket until R1 lands; nothing in this
  checkout settles it retrospectively.

## Row handoff note

One file only: studies/git49-wave32-landing-1212.md (this file). No code
changed. Subject row t_261212034117ccb77c landed as commit
ff3039e403dc375eb9c15a5f2132ec2e538a0ce1 at 2026-12-12T04:24:33Z (G), LANDED
note 2026-12-12T04:27:07Z (B), 9th of 25 git-side / 9th of 22 enumerated,
first-try. Follow-up that decides the READY leg is R1 (export `claimed_at` +
note `at`).

## FILES

- studies/git49-wave32-landing-1212.md (new; the only file added by this row)

## CHECK output (measured, not claimed)

- `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git49-wave32-landing-1212.md`
  returned **63** dated lines (threshold: at least 5), measured 2026-12-12.
- `python3 tools/study_freshness_check.py studies/git49-wave32-landing-1212.md`
  returned exit 0: `dated=18 oldest=2026-12-12 reference=2026-12-12`
  (measured 2026-12-12).
- `python3 -m pytest -q`: see the row's RESULT line for the measured pass
  count (whole suite, run fresh 2026-12-12; this study-only file adds no code).
- `git status --porcelain` shows this study file as the only addition by this
  row (a pre-existing harness edit to opencode.json was present at row start
  and restored, not committed, measured 2026-12-12).
