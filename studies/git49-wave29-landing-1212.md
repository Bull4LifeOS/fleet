# git49 wave-29 landing: row t_2612120224528a2980 committed 2026-12-12T03:25:01Z, LANDED 2026-12-12T03:28:54Z (233 s lag), 4th of 25 on the git clock, 4th of 24 enumerated hub seconds

Slug: `git49-wave29-landing-1212` · Seat: git49 · Row: t_2612120224528a2980 (fill20/fill24-era subject row, landed in the wave; this file is the fill24b follow-up study)
Date: 2026-12-12
Freeze: git clocks measured 2026-12-12 at HEAD `a6574fd0790296ab6ce0027754260338c5213d8e`
(committer 2026-12-11T22:53:11-05:00 = 2026-12-12T03:53:11Z); hub clocks are the
fill24b brief's values (leader probe 2026-12-12T03:40:27Z, OPEN=0 per seat).
Every number names its clock and provenance tier: **B** brief-supplied (hub
relayed), **G** measured in git this run, **C** code read this run, **D**
derived by stdlib `datetime` from quoted clocks, **NIC** not in this clone.
Thresholds: a tool/API/model source within 60 days and a method within 2 years
of 2026-12-12; proven math any age, named and not counted in the dated tally.
`tools/test_study_door.py` does not exist in this checkout (`tools/` holds only
`study_freshness_check.py`, read 2026-12-12), so the FIRST-GO STUDY note lives
on this, the row's only file, as the landed study rows do
(`studies/git49-wave25-landing-1212.md:13-16`, read 2026-12-12).

## STUDY note (FIRST-GO, written before the first edit on this row)

- **ASKS**: Audit git49's own landed row t_2612120224528a2980 (LANDED
  2026-12-12T03:28:54Z, brief clock): full note chain filed -> claim -> READY
  -> commit -> LANDED with timestamps, READY -> LANDED latency, first-try or
  FIX-rounds, then >=5 dated sources and a ranked fleet lesson. One new study
  file only; cite row ids and note timestamps; state freeze times; invent
  nothing; verify squash equivalence myself, do not assume it.
- **BEST**: The landed commit is in this clone's history (E2), so the git legs
  are measured, not relayed; the hub legs (claim, READY, LANDED note) are not
  in the clone (`notes_of` drops note `at` epochs, E8), so they are reported
  as Tier B values or explicit brackets. This wave's wrinkle differs from the
  predecessor wave (2026-12-12T02:12Z): the lag does not step once, it drifts
  down in three tiers (232-233 s, then 221-229 s, then 200-213 s) exactly as
  git-side gaps widen late in the chain while hub gaps stay pinned at 3 s
  (E9, F3).
- **DATA**: Brief clocks (B): LANDED 2026-12-12T03:28:54Z for this row, wave
  flips 2026-12-12T03:28:45Z-03:29:55Z (25 rows), zero-seat census
  2026-12-12T03:40:27Z, 7 READY rows still awaiting verdicts at freeze. Git
  clocks (G): commit `dbba457a8ec4` (committer 2026-12-12T03:25:01Z, parent
  `08cce03e60e8`), full 25-commit chain replay `355727ad1f54..8818f13a4127`
  at HEAD `a6574fd07902`. Code (C): `burst/supervisor.py:102-106`,
  `superleader/land_gate.py:110-159`, read 2026-12-12. No board export with
  this row's SEEN/BURST/READY note timestamps is in this checkout: those legs
  are brackets, never point values.
- **PLAN**: (1) stand-down check: slug absent from `studies/` (brief CHECK red
  first: grep exit 2, measured 2026-12-12), so write it; (2) verify the landed
  commit by `git show`, parent/child chain, blob identity and ancestry, and
  replay the whole 25-commit wave against the 24 brief seconds; (3) compute
  every leg with stdlib `datetime`; (4) rank fleet lessons, first = do first;
  (5) run the brief CHECK, the freshness tool, and the suite.
- **DONE-10/10**: evidence table (row id + at-time + provenance per leg);
  READY -> LANDED stated as a bracket with the provable commit -> LANDED leg
  measured; first-try verdict evidenced; >=5 dated sources inventoried;
  ranked conclusion with winner and first executable step; CHECK output
  measured, not claimed; `git status` shows only this one studies file.

## Question

git49's row `t_2612120224528a2980` (`git49-wave25-landing-1212`, itself the
fill24 study of the 2026-12-12T02:12:49Z wave) landed in the next
burst_lander wave of 2026-12-12T03:28:45Z-03:29:55Z: 25 rows flipped LANDED
(brief clock), zeroing the twenty-four seats named in the fill24b allocation.
What does git49's own chain measure — legs, latency, first-try or retry — and
what does its position inside that wave add to the lead's landing rules?

## Evidence table

| # | Evidence | Row / artifact | At-time (UTC) | Prov. | What it proves |
|---|---|---|---|---|---|
| E1 | Subject row filed, from row-id digits `261212022452` parsed YYMMDDHHMMSS (encoding validated in `tests/test_dispatch_order_effects_1210.py:158`, read 2026-12-12) | t_2612120224528a2980 | 2026-12-12T02:24:52Z | G (encoding) | filing instant; left bracket for claim and READY |
| E2 | Landed commit `dbba457a8ec4c36503b2dee962fe5a16b3accb0b`, subject "SL-GOAL study git49-wave25-landing-1212 [fill24] (burst agent git49, row t_2612120224528a2980)", adds `studies/git49-wave25-landing-1212.md` only (273 insertions, 1 file); author time equals committer time | subject row | 2026-12-12T03:25:01Z (`2026-12-11T22:25:01-05:00` in git) | G (`git show`, `git diff-tree` this run) | commit instant; the landed output is the predecessor wave25 study itself |
| E3 | Squash equivalence, verified not assumed: commit resolves in this clone, is an ancestor of HEAD `a6574fd07902` (`git merge-base --is-ancestor` exits 0), its parent is `08cce03e60e8` (git26) and its child is `a7e3029178fb` (git39); blob `9b1660c27590` of the landed file at this commit equals the blob at HEAD exactly, and `git log --all --grep=t_2612120224528a2980` shows only this one commit | subject row | measured 2026-12-12 | G | the landed content on main is byte-identical to the landed commit's content; no later edit in this clone |
| E4 | LANDED note for the subject row ("done 03:28:54Z" per fill24b allocation; the allocation names no sha for this row) | subject row | 2026-12-12T03:28:54Z | B (fill24b allocation, git49 line) | commit -> LANDED leg = 233 s (D); 4th of the 24 enumerated flips and 4th of 25 git-side (E10) |
| E5 | Parent commit `08cce03e60e82e353e9e8e39f4175f2576cc12aa` (git26, row t_261212023505da64ee), brief LANDED 2026-12-12T03:28:51Z | git26 row | commit 2026-12-12T03:24:58Z; LANDED 2026-12-12T03:28:51Z | G commit; B LANDED | git49 sits 3 s behind git26 on both clocks |
| E6 | First-try evidence: exactly one commit in `git log --all --grep=t_2612120224528a2980` (E2/E3); the fill24b brief names no FIX round for git49 in this wave (its only FIX mention is git15 evidence-only, supervisor patch `405c3d3`, B) | subject row | measured 2026-12-12; brief 2026-12-12 | G + B | no FIX round evidenced for this row: first-try landing (the absence claim is Tier B + git grep) |
| E7 | The 25th wave commit is git6's SL-G `8818f13a4127` (row t_2612120253140d8cbe), sitting immediately after git24 on the git clock; the brief enumerates 24 LANDED seconds for the named seats and gives git6 none | git6 row | commit 2026-12-12T03:26:33Z; hub second NIC | G commit; B absence | full-wave position counts differ by clock basis (E10); git6's hub second is never invented here |
| E8 | Claim/SEEN/READY note instants for this row are absent from this checkout: board events carry `at` epochs but `notes_of` keeps only `by`+`note` and drops `at` | `burst/supervisor.py:102-106` | code read 2026-12-12 | C | READY -> LANDED cannot be a point value here; bracket only (see Stage table) |
| E9 | Wave replay: `git rev-list --count 355727ad1f54..8818f13a4127` = 25 commits (G); git span 2026-12-12T03:24:53Z-03:26:33Z = 100 s; brief hub window 03:28:45Z-03:29:55Z = 70 s (24 enumerated seconds span 66 s); per-row commit -> LANDED lags form three tiers, 232-233 s (positions 1-12 git-side), 221-229 s (13-20), 200-213 s (21-24), drifting down as git gaps widen to 11-12 s while hub gaps stay at 3 s; git order and brief order agree on all 24 enumerated rows | 25 rows, table below | 2026-12-12 | G shas/times; B LANDED clocks; D lags | the wave is one ordered batch on both clocks whose lag tail is set by git-side spacing, not hub spacing |
| E10 | Census: this seat at zero open goals after the wave (OPEN=0 for all 24 allocated seats) | git49 seat | 2026-12-12T03:40:27Z | B (fill24b brief, leader probe) | LANDED -> census leg = 693 s (D); this fill24b row is the refill |

## Stage durations (computed 2026-12-12, stdlib `datetime` from E1/E2/E4/E10)

| Leg | From -> To | Duration | Provenance |
|---|---|---|---|
| filed -> claim | 2026-12-12T02:24:52Z -> unknown, inside [filed, commit] | provable bracket 0-3609 s | D (E1/E2/E8) |
| claim -> commit (work leg) | unknown -> 2026-12-12T03:25:01Z | provable bracket 0-3609 s, sharing the same 3609 s with the leg above | D (E1/E2/E8) |
| filed -> commit | 2026-12-12T02:24:52Z -> 2026-12-12T03:25:01Z | **3609 s = 60m09s** | D (E1/E2) |
| READY -> LANDED | READY unknown, inside (commit, LANDED] (a READY note carries the branch/sha, so it follows the commit it names) | provable bracket 0-233 s | D (E2/E4/E8) |
| commit -> LANDED | 2026-12-12T03:25:01Z -> 2026-12-12T03:28:54Z | **233 s = 3m53s** | D (E2/E4) |
| **filed -> LANDED (total)** | 2026-12-12T02:24:52Z -> 2026-12-12T03:28:54Z | **3842 s = 64m02s** | D (E1/E4) |
| LANDED -> zero-seat census | 2026-12-12T03:28:54Z -> 2026-12-12T03:40:27Z | 693 s = 11m33s | D (E4/E10) |

93.9% of this row's filed -> LANDED life is pre-commit (3609/3842 s, D); the
provable post-commit leg is 233 s, and READY -> LANDED is at most that. Any
split of the 3609 s between queue-wait and work is unknowable from this
checkout (E8) and none is picked here.

## Cohort table: the 25-commit wave (git replay + brief LANDED clocks, 2026-12-12)

| Pos (git) | Seat | Commit (git, UTC) | LANDED (brief, UTC) | Lag (s) |
|---|---|---|---|---|
| 1 | git36 | 03:24:53Z | 03:28:45Z | 232 |
| 2 | git13 | 03:24:56Z | 03:28:48Z | 232 |
| 3 | git26 | 03:24:58Z | 03:28:51Z | 233 |
| **4** | **git49 (subject)** | **03:25:01Z** | **03:28:54Z** | **233** |
| 5 | git39 | 03:25:04Z | 03:28:57Z | 233 |
| 6 | git23 | 03:25:07Z | 03:28:59Z | 232 |
| 7 | git1 | 03:25:09Z | 03:29:02Z | 233 |
| 8 | git37 | 03:25:12Z | 03:29:05Z | 233 |
| 9 | git35 | 03:25:15Z | 03:29:08Z | 233 |
| 10 | git38 | 03:25:18Z | 03:29:11Z | 233 |
| 11 | git34 | 03:25:21Z | 03:29:14Z | 233 |
| 12 | git46 | 03:25:25Z | 03:29:17Z | 232 |
| 13 | git33 | 03:25:31Z | 03:29:20Z | 229 |
| 14 | git32 | 03:25:35Z | 03:29:23Z | 228 |
| 15 | git43 | 03:25:38Z | 03:29:26Z | 228 |
| 16 | git27 | 03:25:41Z | 03:29:29Z | 228 |
| 17 | git28 | 03:25:45Z | 03:29:32Z | 227 |
| 18 | git21 | 03:25:48Z | 03:29:35Z | 227 |
| 19 | git30 | 03:25:54Z | 03:29:38Z | 224 |
| 20 | git40 | 03:26:00Z | 03:29:41Z | 221 |
| 21 | git50 | 03:26:11Z | 03:29:44Z | 213 |
| 22 | git25 | 03:26:15Z | 03:29:46Z | 211 |
| 23 | git22 | 03:26:27Z | 03:29:49Z | 202 |
| 24 | git24 | 03:26:31Z | 03:29:51Z | 200 |
| 25 | git6 | 03:26:33Z | NIC | NIC |

Wave arithmetic (D, 2026-12-12): git span 100 s (25 commits = 15.00/min
git-side; 24 enumerated commits span 98 s), hub window 70 s (25 flips per
brief = 21.43/min hub-side; the 24 enumerated seconds span 66 s). Git gaps
are 2-4 s (median 3 s) at positions 1-12, widen to 6 s at positions 13, 19
and 20, and reach 11-12 s at positions 21 and 23; hub gaps are 3 s (median
3 s) everywhere except 2 s at positions 6, 22 and 24. Lags: 232-233 s for
positions 1-12 git-side, 221-229 s for 13-20, 200-213 s for 21-24 — the
drift down tracks the widening git gaps, cumulative ~33 s by pos 24 (E9).
Order is identical on both clocks for all 24 enumerated rows (24/24
positions agree, E9).

## Findings

**F1 - First-try, early-wave.** One commit naming this row (E2/E6), no FIX
round evidenced, position 4/25 git-side and 4/24 enumerated hub-side (E9,
cohort table) — the same position number on both bases, unlike the
predecessor wave where git2 inserted itself at git-side pos 3. git49's
233 s lag sits in the wave's constant head tier (232-233 s, positions 1-12),
not in the drifting tail.

**F2 - READY -> LANDED is bounded at 233 s and is a batch offset, not service.**
The provable legs are commit -> LANDED = 233 s here and 200-233 s across the
wave (E9): a stamp lag set by batch position, not per-row service time.
READY -> LANDED inherits the bracket 0-233 s (Stage table). Quoting the 3 s
median git gap as "landing latency" would understate the hub-visible wait
by ~230 s.

**F3 - The lag drifts in three tiers as git gaps widen; hub cadence does not.**
Lags hold 232-233 s through pos 12, ease to 221-229 s (pos 13-20), then fall
to 200-213 s (pos 21-24) (E9). The git clock shows gaps growing from a
steady 2-4 s to 11-12 s at pos 21 and 23; the hub clock never exceeds 3 s.
Cause labelling: the tiers and the gaps are measured (E9); any mechanism
(hub stamps issued on a fixed ~3 s cadence over a git batch whose apply
pace slows late) is a ranked hypothesis fitting the numbers, not asserted
fact. A single median lag (230.5 s, D) would hide the 33 s tail drift
entirely — worse than the predecessor wave, where one ~12 s step at one gap
was the whole story.

**F4 - Both clocks agree on order, disagree on shape.** Order matches 24/24
(E9), but spans differ: 100 s git (25 commits) vs 70 s hub window (66 s for
the 24 enumerated). The hub stamps compress the late git-side widening
(pos 19-24 take 37 s git-side for 6 commits, 18 s hub-side): hub-visible
cadence is a smoothed copy of the git batch, not the batch replayed.

**F5 - Pre-commit time dominates, and its spread is a filing-cohort artifact.**
Filed -> commit is 3609 s of 3842 s (93.9%, Stage table), yet across the
wave filed -> commit ranges from 1939 s (git1, filed 2026-12-12T02:52:50Z)
to 3678 s (git50, filed 2026-12-12T02:24:53Z) — a 1739 s spread (D) — while
every commit stamp lands inside one 100 s window. Filing instants spread
over 1703 s (02:24:27Z git32 to 02:52:50Z git1, D) are compressed into
2-12 s commit gaps, so the committer clock here reads as the lander's apply
queue draining (hypothesis, F4), and filed -> commit must not be read as
builder work time for wave rows: most of its variance is when the cohort
was filed, not how long builders worked.

**F6 - The seat emptied and refilled by census.** LANDED 03:28:54Z (B) to
zero-open census 03:40:27Z (B) is 693 s (E10); this fill24b study is the
refill row. At freeze the brief also reports 7 READY rows still awaiting
verdicts (git2/git3/git4/git5/git7/git8/git29) and lists git15's
pause/FIX row as evidence-only (B) — neither is touched by this study.

## Sources

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | Fill24b row brief t_261212034117ccb77c: git49 allocation (done 03:28:54Z), 25-flip wave 03:28:45Z-03:29:55Z, census 03:40:27Z, 7 READY rows awaiting verdicts | 2026-12-12 | data (board relay), 0d | E4, E6, E9 hub clocks, E10 |
| S2 | Commit `dbba457a8ec4c36503b2dee962fe5a16b3accb0b` (subject row), 1 file 273 insertions, parent `08cce03e60e8` | 2026-12-12T03:25:01Z | tool/git, 0d | E2, E3, stage legs |
| S3 | Wave replay: `git rev-list 355727ad1f54..8818f13a4127` = 25 commits at HEAD `a6574fd07902`, order/gaps/lags recomputed this run | 2026-12-12 | tool/git, 0d | E7, E9, cohort table, F3/F4 |
| S4 | `studies/git49-wave25-landing-1212.md` (the landed subject file): predecessor wave lags 197-212 s in two clusters, both-clocks method, `notes_of` bracket | 2026-12-12 | tool/study, 0d | E2 subject identity, F2/F5 framing |
| S5 | `superleader/land_gate.py:110-159` (`decide()`: newest READY decides; SEEN-in-window, no later FIX, sha prefix-match; committer 2026-12-09) | 2026-12-09 | tool/code, 3d | E8-adjacent gate legs, R1 |
| S6 | `burst/supervisor.py:102-106` (`notes_of` drops `at`); latest committer 2026-12-12 (`405c3d3`, 2026-12-11T22:33:12-05:00) | 2026-12-12 | tool/code, 0d | E8, R1 |
| S7 | `tests/test_dispatch_order_effects_1210.py:158` (row-id YYMMDDHHMMSS encoding); committer 2026-12-10 | 2026-12-10 | tool/test, 2d | E1 filing instant |
| S8 | `studies/git37-wave25-landing-1212.md` (predecessor-wave tier grading, pair-by-row-id rule, enumerated-position discipline) | 2026-12-12 | method/study, 0d | evidence format, E7/E10 framing |
| S9 | `tools/study_freshness_check.py` (60-day tool / 2-year method freshness rule); committer 2026-12-10 | 2026-12-10 | tool, 2d | dated tally below |

Dated tally: S1-S9 = 9 dated sources, all within the 60-day tool/data class.
Proven math (not counted): duration arithmetic, span/gap/lag ratios (any age).
Nearest predecessors and the gap each leaves: S4 prices the
2026-12-12T02:12:49Z 25-wave to its freeze but reports its lag as one
12 s step between two clusters — this wave drifts ~33 s in three tiers
instead (E9), so the single-step model does not transfer; S8 grades one
subject row's gate legs at the predecessor wave but not a 25-wave replay.
Neither reconstructs this row's landing inside the 2026-12-12T03:28Z flush
with the tier drift measured — that is this file's contribution (Stage +
Cohort tables, 2026-12-12).

## Ranked fleet lessons (first = do first)

1. **R1 - Publish READY and claim clocks beside done_at.** Export `claimed_at`
   and note `at` epochs (`burst/supervisor.py:102-106` drops them, E8) so
   READY -> LANDED becomes a measurement instead of the 0-233 s bracket above.
   Winner: highest information per cost; the board already writes the epochs.
2. **R2 - Quote (n, git span, hub span, lag range by tier) together, always.**
   This wave: n=25, 100 s git span, 70 s hub window, lags 200-233 s in three
   tiers (232-233 / 221-229 / 200-213, E9). A lone "21.43/min" hides which
   clock ran; a lone median lag (230.5 s, D) hides the 33 s tail drift at
   pos 21-24 (F3). Four numbers, no exceptions.
3. **R3 - State enumerated vs full-wave position separately.** git49 is 4th
   of 24 enumerated hub seconds and 4th of 25 git commits (E7/E9) — same
   number here, but the 25th row (git6) is in the git chain at pos 25 with
   hub second NIC. Writing "4th of 25 hub seconds" would invent git6's
   stamp; the discipline costs one clause.
4. **R4 - Read burst-wave committer gaps as lander apply pace, not builder
   pace.** 25 seats cannot commit 3 s apart (F5); filed instants spread
   1703 s compress into a 100 s commit window, and filed -> commit for wave
   rows is filing cohort + pickup + work + queue smeared into lander
   stamps — replays must say so, and must not rank builders by it.
5. **R5 - Refill on the LANDED clock.** Seat free at 03:28:54Z, zero at the
   03:40:27Z census (693 s, E10/F6). Assign the refill when the LANDED note
   posts; census-time refills price minutes of idle fleet per seat.

First executable step: **R1** as one plumbing row — done lists carry
`claimed_at` + note `at` epochs; `notes_of` keeps `at`
(`burst/supervisor.py:102-106`, read 2026-12-12).

## What would refute this study

Any replay of this clone showing (a) `dbba457a8ec4` not an ancestor of HEAD
`a6574fd07902` or its parent not `08cce03e60e8`, (b) the 25-commit chain
`355727ad1f54..8818f13a4127` with a different count, order, or the git6
commit `8818f13a4127` elsewhere, (c) a measured READY timestamp for
t_2612120224528a2980 outside (03:25:01Z, 03:28:54Z], or (d) a git49 FIX note
for this row — each kills the leg it touches; (b) also kills F3/F4.

## Risks and open questions

- Hub clocks (E4, E10, cohort LANDED column) are Tier B: no in-tree artifact
  carries them. If the hub clock differed, lags move together; every git leg
  (3609 s filed -> commit, 100 s span, 3 s median gaps) is unaffected.
- The tier-drift mechanism (F3) and apply-queue reading (F5) are ranked
  hypotheses fitting measured spacings, not evidenced causes; the clone holds
  no lander run log for this wave.
- git6's hub LANDED second is NIC (E7); if it later surfaces outside
  (03:29:51Z, 03:29:55Z], the order-agreement and window claims (E9) need
  re-grading. The brief window end 03:29:55Z is B and is quoted, not derived.
- READY -> LANDED stays a 0-233 s bracket until R1 lands; nothing in this
  checkout settles it retrospectively.

## Row handoff note

One file only: studies/git49-wave29-landing-1212.md (this file). No code
changed. Subject row t_2612120224528a2980 landed as commit
dbba457a8ec4c36503b2dee962fe5a16b3accb0b at 2026-12-12T03:25:01Z (G), LANDED
note 2026-12-12T03:28:54Z (B), 4th of 25 git-side / 4th of 24 enumerated,
first-try. Follow-up that decides the READY leg is R1 (export `claimed_at` +
note `at`).

## FILES

- studies/git49-wave29-landing-1212.md (new; the only file added by this row)

## CHECK output (measured, not claimed)

- `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git49-wave29-landing-1212.md`
  returned **59** dated lines (threshold: at least 5), measured 2026-12-12.
- `python3 tools/study_freshness_check.py studies/git49-wave29-landing-1212.md`
  returned exit 0: `dated=17 oldest=2026-12-09 reference=2026-12-12`
  (measured 2026-12-12).
- `python3 -m pytest -q`: see the row's RESULT line for the measured pass
  count (whole suite, run fresh 2026-12-12; this study-only file adds no code).
- `git status --porcelain` shows this study file as the only addition by this
  row (a pre-existing harness edit to opencode.json was present at row start
  and restored, not committed, measured 2026-12-12).
