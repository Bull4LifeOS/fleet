# git49 wave-34 landing: row t_26121204311917fb7d committed 2026-12-12T05:12:04Z, LANDED 2026-12-12T05:14:52Z (168 s lag), LAST flip of the wave — 25th of 25 on the git clock, 16th of 16 enumerated hub seconds

Slug: `git49-wave34-lastflip-1212` · Seat: git49 · Row: t_26121204311917fb7d
(fill22 subject row, landed in the 2026-12-12T05:13:55Z wave; this file is
the fill16b follow-up study). This study row: t_261212052128134594.
Date: 2026-12-12
Freeze: git clocks measured 2026-12-12 at HEAD
`7b37e40f2c6dad7ae796213c70ba3b337bb9fb43` (committer
2026-12-12T00:52:54-05:00 = 2026-12-12T05:52:54Z); hub clocks are the
fill16b brief's values (leader probe 2026-12-12T05:20:55Z, OPEN=0 for each
of the sixteen allocated seats). Every number names its clock and
provenance tier: **B** brief-supplied (hub relayed), **G** measured in git
this run, **C** code read this run, **D** derived by stdlib `datetime`
from quoted clocks, **NIC** not in this clone.
Thresholds: a tool/API/model source within 60 days and a method within
2 years of 2026-12-12; proven math any age, named and not counted in the
dated tally.
`tools/test_study_door.py` does not exist in this checkout (`tools/` holds
only `study_freshness_check.py`, read 2026-12-12), so the FIRST-GO STUDY
note lives on this, the row's only file, as the landed study rows do
(`studies/git49-wave32-landing-1212.md:13-16`, read 2026-12-12).

## STUDY note (FIRST-GO, written before the first edit on this row)

- **ASKS**: Audit git49's own landed row t_26121204311917fb7d (LANDED
  2026-12-12T05:14:52Z, brief clock, LAST flip of the wave): full note
  chain claim/SEEN/mirror -> READY at/by/sha -> LANDED note sha/at,
  READY -> LANDED latency, first-try or FIX-rounds, brief-404/mirror lag
  if any, then >=5 dated sources and a ranked fleet lesson. One new study
  file only; cite row ids and note timestamps; state freeze times; invent
  nothing; verify squash equivalence myself, do not assume it.
- **BEST**: The landed commit is in this clone's history (E2), so the git
  legs are measured, not relayed; the hub legs (claim, READY, LANDED note
  instants) are not in the clone (`notes_of` drops note `at` epochs, E8),
  so they are reported as Tier B values or explicit bounds. This wave
  differs from the predecessor wave (2026-12-12T04:26:47Z) in span sign:
  lags FALL 259 s -> 168 s exactly because the git span (148 s) exceeds
  the enumerated hub span (57 s) — lag-end minus lag-start = hub span
  minus git span, -91 s = 57 - 148, to the second (E9, F3). One template
  correction against the predecessor study: READY precedes the squash
  (it names the builder branch sha, E8), so READY -> LANDED is a lower
  bound > 168 s here, not a 0-168 s bracket.
- **DATA**: Brief clocks (B): LANDED 2026-12-12T05:14:52Z for this row,
  wave flips 2026-12-12T05:13:55Z-05:14:52Z (25 rows landed, 16 enumerated
  seconds), zero-seat census 2026-12-12T05:20:55Z, 35 READY rows still
  awaiting verdicts at freeze. Git clocks (G): commit `4f6b3fa42f82`
  (committer 2026-12-12T05:12:04Z, parent `e205d1974857`), full 25-commit
  segment replay `f4ea304727ec..4f6b3fa42f82` at HEAD `7b37e40f2c6d`.
  Code (C): `burst/supervisor.py:102-106`, `:490-491`,
  `superleader/land_gate.py:110-159`, read 2026-12-12. No board export
  with this row's SEEN/BURST/READY note timestamps is in this checkout:
  those legs are bounds, never point values.
- **PLAN**: (1) stand-down check: slug absent from `studies/` (brief
  CHECK red first: grep exit 2, measured 2026-12-12), so write it;
  (2) verify the landed commit by `git show`, parent/child chain, blob
  identity and ancestry, and replay the whole 25-commit segment against
  the 16 brief seconds; (3) compute every leg with stdlib `datetime`;
  (4) rank fleet lessons, first = do first; (5) run the brief CHECK, the
  freshness tool, and the suite via the checker sub-agent.
- **DONE-10/10**: evidence table (row id + at-time + provenance per leg);
  READY -> LANDED stated as a bound with the provable commit -> LANDED leg
  measured; first-try verdict evidenced; >=5 dated sources inventoried;
  ranked conclusion with winner and first executable step; CHECK output
  measured, not claimed; `git status` shows only this one studies file.

## Question

git49's row `t_26121204311917fb7d` (`git49-wave32-landing-1212`, itself the
fill22 study of the 2026-12-12T04:26:47Z wave) landed in the next
burst_lander wave of 2026-12-12T05:13:55Z-05:14:52Z: 25 rows flipped LANDED
(brief clock), zeroing the sixteen seats named in the fill16b allocation.
What does git49's own chain measure — legs, latency, first-try or retry —
what does its last position inside that wave add to the lead's landing
rules, and what must a successor audit not copy from the predecessor file?

## Evidence table

| # | Evidence | Row / artifact | At-time (UTC) | Prov. | What it proves |
|---|---|---|---|---|---|
| E1 | Subject row filed, from row-id digits `261212043119` parsed YYMMDDHHMMSS (encoding validated in `tests/test_dispatch_order_effects_1210.py:158`, read 2026-12-12) | t_26121204311917fb7d | 2026-12-12T04:31:19Z | G (encoding) | filing instant; left bracket for claim and READY |
| E2 | Landed commit `4f6b3fa42f82a311048d1862568ad22b277c4671`, subject "SL-GOAL study git49-wave32-landing-1212 [fill22] (burst agent git49, row t_26121204311917fb7d)", adds `studies/git49-wave32-landing-1212.md` only (312 insertions, 1 file); author time equals committer time | subject row | 2026-12-12T05:12:04Z (`2026-12-12T00:12:04-05:00` in git) | G (`git show`, `git diff-tree` this run) | commit instant; the landed output is the predecessor wave32 study itself |
| E3 | Squash equivalence, verified not assumed: commit resolves in this clone, is an ancestor of HEAD `7b37e40f2c6d` (`git merge-base --is-ancestor` exits 0), its parent is `e205d1974857` (SL-PLAN git7 round 31 areas I) and it has no child inside the segment (it is the segment tip); blob `fcbfbfd563dd` of the landed file at this commit equals the blob at HEAD exactly, and `git log --all --grep=t_26121204311917fb7d` shows only this one commit; the landed file's history is still only this commit | subject row | measured 2026-12-12 | G | the landed content on main is byte-identical to the landed commit's content; no later edit in this clone |
| E4 | LANDED note for the subject row ("done 05:14:52Z", LAST flip, per fill16b allocation, git49 line) | subject row | 2026-12-12T05:14:52Z | B (fill16b allocation, git49 line) | commit -> LANDED leg = 168 s (D); 16th of the 16 enumerated flips and 25th of 25 git-side (E9) |
| E5 | Parent commit `e205d1974857` (SL-PLAN git7 round 31 areas I, row t_26121204531039046f), one of the 9 commits interleaved in the segment but not enumerated in the fill16b allocation | git7-plan row | commit 2026-12-12T05:11:57Z | G commit; NIC hub second | git49 sits 7 s behind its git parent; the parent has no brief LANDED second, so no lag is quoted for it (E7) |
| E6 | First-try evidence: exactly one commit in `git log --all --grep=t_26121204311917fb7d` (E2/E3), and the fill16b brief names no FIX round for git49 in this wave (its only FIX mention is the git15 evidence-only line: "FIX closed (main 3adb381)", B — and `3adb38101f92` independently measures as the base of the predecessor wave32 segment, not of this one, E9) | subject row | measured 2026-12-12; brief 2026-12-12 | G + B | no FIX round evidenced for this row: first-try landing (the absence claim is Tier B + git grep) |
| E7 | The 9 non-enumerated segment commits are git3-wave33 `ee878194aab1` (05:10:23Z, git-side pos 2), git11 SL-PLAN `33b6915e33e5` (05:10:28Z, pos 3), git6-wave33 `09fc1e449cd9` (05:10:32Z, pos 4), git1-wave33 `6cc55768cf68` (05:10:48Z, pos 9), git2-wave33 `7943344d742e` (05:10:55Z, pos 12), git5-wave33 `b3991b916746` (05:11:10Z, pos 15), git8 SL-PLAN `c40b384dff86` (05:11:36Z, pos 19), git10 SL-PLAN `eb4fa29ccaf1` (05:11:48Z, pos 21) and git7 SL-PLAN `e205d1974857` (05:11:57Z, pos 24); the brief enumerates no hub second for any of them | git3/git11/git6/git1/git2/git5/git8/git10/git7 rows | commits 2026-12-12T05:10:23Z-05:11:57Z; hub seconds NIC | G commits; B absence | full-wave position counts differ by clock basis (E9); these 9 hub seconds are never invented here |
| E8 | Claim/SEEN/READY note instants for this row are absent from this checkout: board events carry `at` epochs but `notes_of` keeps only `by`+`note` and drops `at` (`burst/supervisor.py:102-106`); the READY note is posted with the builder branch sha (`burst/supervisor.py:490-491`) and the gate checks that sha against the branch head (`superleader/land_gate.py:139-143`), so READY precedes the lander's squash commit on main | `burst/supervisor.py:102-106`, `:490-491`; `superleader/land_gate.py:139-143` | code read 2026-12-12 | C | READY -> LANDED cannot be a point value here; it is bounded below by the commit -> LANDED leg, > 168 s (Stage table). This corrects the predecessor file's inverted bracket (S4) |
| E9 | Wave replay: `git rev-list --count f4ea304727ec..4f6b3fa42f82` = 25 commits (G); segment base `f4ea304727ec` is exactly the predecessor wave32 segment's tip (S4 freeze HEAD); git span 2026-12-12T05:09:36Z-05:12:04Z = 148 s; brief hub window 05:13:55Z-05:14:52Z = 57 s (the 16 enumerated seconds span the same 57 s, first = git43, last = git49); per-row commit -> LANDED lags fall 259 s -> 168 s in enumerated order (-91 s = 57 - 148, the span difference, D) with one +1 s blip (git36 193 s -> git38 194 s); git order and brief order agree on all 16 enumerated rows; the 9 interleaved non-enumerated commits (E7) are spread through every part of the segment, so git49 is last on both bases | 25 rows, table below | 2026-12-12 | G shas/times; B LANDED clocks; D lags | the wave is one ordered batch on both clocks whose lag tail is set by the hub-minus-git span difference, opposite in sign to the predecessor wave |
| E10 | Census: this seat at zero open goals after the wave (OPEN=0 for all 16 allocated seats); this fill16b row itself was filed 2026-12-12T05:21:28Z (row-id digits `261212052128`, E1 encoding) | git49 seat; this row t_261212052128134594 | 2026-12-12T05:20:55Z; 2026-12-12T05:21:28Z | B (fill16b brief, leader probe); G (encoding) | LANDED -> census leg = 363 s (D); LANDED -> refill filing = 396 s (D); this study is the refill |

## Stage durations (computed 2026-12-12, stdlib `datetime` from E1/E2/E4/E10)

| Leg | From -> To | Duration | Provenance |
|---|---|---|---|
| filed -> claim | 2026-12-12T04:31:19Z -> unknown, inside [filed, READY) | provable bracket 0-2445 s, sharing the same span with the leg below | D (E1/E2/E8) |
| claim -> READY -> squash commit (work+queue leg) | unknown -> 2026-12-12T05:12:04Z | provable bracket 0-2445 s | D (E1/E2/E8) |
| filed -> commit | 2026-12-12T04:31:19Z -> 2026-12-12T05:12:04Z | **2445 s = 40m45s** | D (E1/E2) |
| READY -> LANDED | READY unknown, before the squash commit it names the branch for (E8) | **> 168 s** (lower bound only; exact value NIC) | D (E2/E4/E8) |
| commit -> LANDED | 2026-12-12T05:12:04Z -> 2026-12-12T05:14:52Z | **168 s = 2m48s** | D (E2/E4) |
| **filed -> LANDED (total)** | 2026-12-12T04:31:19Z -> 2026-12-12T05:14:52Z | **2613 s = 43m33s** | D (E1/E4) |
| LANDED -> zero-seat census | 2026-12-12T05:14:52Z -> 2026-12-12T05:20:55Z | 363 s = 6m03s | D (E4/E10) |
| LANDED -> refill filed | 2026-12-12T05:14:52Z -> 2026-12-12T05:21:28Z | 396 s = 6m36s | D (E4/E10) |

93.6% of this row's filed -> LANDED life is pre-commit (2445/2613 s, D);
the provable post-commit leg is 168 s, and READY -> LANDED is at least
that (E8). Any split of the 2445 s between queue-wait and work is
unknowable from this checkout and none is picked here.

## Cohort table: the 16 enumerated rows of the 25-commit wave (git replay + brief LANDED clocks, 2026-12-12)

| Pos (enum.) | Seat | Commit (git, UTC) | LANDED (brief, UTC) | Lag (s) |
|---|---|---|---|---|
| 1 | git43 | 05:09:36Z | 05:13:55Z | 259 |
| 2 | git44 | 05:10:36Z | 05:14:06Z | 210 |
| 3 | git14 | 05:10:41Z | 05:14:09Z | 208 |
| 4 | git48 | 05:10:43Z | 05:14:11Z | 208 |
| 5 | git42 | 05:10:45Z | 05:14:13Z | 208 |
| 6 | git16 | 05:10:50Z | 05:14:18Z | 208 |
| 7 | git46 | 05:10:53Z | 05:14:20Z | 207 |
| 8 | git47 | 05:10:58Z | 05:14:25Z | 207 |
| 9 | git50 | 05:11:01Z | 05:14:28Z | 207 |
| 10 | git37 | 05:11:18Z | 05:14:32Z | 194 |
| 11 | git36 | 05:11:21Z | 05:14:34Z | 193 |
| 12 | git38 | 05:11:23Z | 05:14:37Z | 194 |
| 13 | git45 | 05:11:43Z | 05:14:41Z | 178 |
| 14 | git33 | 05:11:51Z | 05:14:46Z | 175 |
| 15 | git41 | 05:11:54Z | 05:14:48Z | 174 |
| **16** | **git49 (subject)** | **05:12:04Z** | **05:14:52Z** | **168** |

Interleaved non-enumerated commits (E7, git-side positions 2, 3, 4, 9, 12,
15, 19, 21, 24): git3-wave33 `ee878194aab1` 05:10:23Z, git11 SL-PLAN
`33b6915e33e5` 05:10:28Z, git6-wave33 `09fc1e449cd9` 05:10:32Z,
git1-wave33 `6cc55768cf68` 05:10:48Z, git2-wave33 `7943344d742e` 05:10:55Z,
git5-wave33 `b3991b916746` 05:11:10Z, git8 SL-PLAN `c40b384dff86` 05:11:36Z,
git10 SL-PLAN `eb4fa29ccaf1` 05:11:48Z, git7 SL-PLAN `e205d1974857`
05:11:57Z; hub seconds NIC, lags NIC.

Wave arithmetic (D, 2026-12-12): git span 148 s (25 commits = 10.14/min
git-side; the 16 enumerated commits span the same 148 s because git43 and
git49 are the segment endpoints); hub window 57 s (25 flips per brief =
26.32/min hub-side; the 16 enumerated seconds span the same 57 s). Git gaps
(git-side, 25 commits) are 2-9 s except 47 s before position 2 and 13 s at
position 19; hub gaps at enumerated positions are
2-5 s (median 3 s) except 11 s at the first boundary (git43 -> git44) and
5 s at positions 6, 8 and 14. Lags fall 259 s -> 168 s across enumerated
positions with a single +1 s rise at position 12 (git36 -> git38, E9).
Order is identical on both clocks for all 16 enumerated rows (16/16
positions agree, E9), and because git49 is the segment tip on git and the
last enumerated second on the hub, the subject row is last on every basis:
16/16 enumerated, 25/25 full git-side.

## Findings

**F1 - First-try, last on both clocks.** One commit naming this row
(E2/E6), no FIX round evidenced, position 16/16 enumerated and 25/25
git-side (E9, cohort table) — the same last place on both bases, because
the subject commit is the segment tip (E3) and its brief second is the
window end (E4). git49's 168 s lag is the wave minimum despite the last
position, because the git span (148 s) is wider than the hub span (57 s)
(F3).

**F2 - READY -> LANDED is bounded below at 168 s; the predecessor bracket
was inverted and must not be copied.** The READY note names the builder
branch sha and is posted before landing (`burst/supervisor.py:490-491`,
`superleader/land_gate.py:139-143`, E8), so READY precedes the squash
commit, and READY -> LANDED > commit -> LANDED = 168 s. The predecessor
study (S4) stated READY -> LANDED inside (commit, LANDED] on the grounds
that "a READY note carries the branch/sha, so it follows the commit it
names" — the sha it names is the branch head, not the squash commit, so
that bracket points the wrong way. Quoting the 168 s as a READY wait
would understate it by the whole READY -> squash leg, which is NIC.

**F3 - The lag drifts DOWN here, up in the predecessor wave; the span
difference predicts the sign, again to the second.** Wave-32 lags rose
149 s -> 161 s (+12 s) over a 42 s git span vs 54 s hub window
(`studies/git49-wave32-landing-1212.md` E9, read 2026-12-12). This wave's
lags fall 259 s -> 168 s (-91 s) over a 148 s git span vs 57 s hub window:
168 - 259 = -91 = 57 - 148 exactly (D, E9). Two waves, opposite signs, one
identity. The drift is arithmetic, not a trend: whichever clock spans
wider eats the difference into the lag ramp. A single median lag (207 s
enumerated, D) would hide a 91 s ramp entirely. Cause labelling: spans
and ramp are measured (E9); any mechanism (hub stamps issued on a ~3 s
median cadence over a slower 148 s git apply) is a ranked hypothesis
fitting the numbers, not asserted fact.

**F4 - Both clocks agree on order; the count basis moves everywhere in
this wave.** Order matches 16/16 enumerated (E9), but the full segment is
25 commits with 9 interleaved non-enumerated commits in every part of it
(E7) — unlike the predecessor wave, where all 3 extras sat after position
10. So enumerated position and git-side position diverge from position 2
onward (git44 is 2nd enumerated but 5th git-side), converging again only
at the tip (git49 = 16/16 and 25/25). Writing "git49 was 25th of 16" or
"16th of 25 hub seconds" from either basis alone would misstate the
other clock — the denominators must travel with the rank.

**F5 - Pre-commit time dominates, and its spread is a filing-cohort
artifact.** Filed -> commit is 2445 s of 2613 s (93.6%, Stage table), yet
across the enumerated wave filed -> commit ranges from 2305 s (git43,
filed 2026-12-12T04:31:11Z) to 3184 s (git33, filed 2026-12-12T04:18:47Z)
— an 879 s spread (D) — while every commit stamp lands inside one 148 s
window. The spread decomposes by filing cluster (D from E1 encoding):
9 rows filed 2026-12-12T04:18:34Z-04:19:00Z measure 3103-3184 s (an 81 s
spread); 7 rows filed 2026-12-12T04:31:06Z-04:31:20Z measure 2305-2445 s
(a 140 s spread). Filing instants spread over 766 s compress into the
148 s commit window, so the committer clock here reads as the lander's
apply queue draining (hypothesis, F3/F4), and filed -> commit must not be
read as builder work time for wave rows: most of its variance is which
filing cluster a row sits in, not how long its builder worked.

**F6 - The seat emptied and refilled within about seven minutes; the
brief-404/mirror question is empty for this row.** LANDED 05:14:52Z (B)
to zero-open census 05:20:55Z (B) is 363 s (E10); this fill16b row was
filed 2026-12-12T05:21:28Z (G encoding), 396 s after the LANDED note
(E10). At freeze the brief also reports 35 READY rows still awaiting
verdicts, the git15 row as evidence-only (FIX closed at fleet main
`3adb381`, B), and 7 HELP-blocked rows still blocked — none actioned by
this study. No brief-404 or mirror-lag episode is evidenced for this row
in this checkout or in the brief (absence claim Tier B + git grep,
E6/E8); the brief's generic brief-not-readable instruction names no
git49 episode.

## Sources

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | Fill16b row brief t_261212052128134594: git49 allocation (done 05:14:52Z, LAST flip), 25-row wave 05:13:55Z-05:14:52Z, census 05:20:55Z OPEN=0 x16, 35 READY rows awaiting verdicts, git15 evidence-only | 2026-12-12 | data (board relay), 0d | E4, E6, E9 hub clocks, E10 |
| S2 | Commit `4f6b3fa42f82a311048d1862568ad22b277c4671` (subject row), 1 file 312 insertions, parent `e205d1974857` | 2026-12-12T05:12:04Z | tool/git, 0d | E2, E3, stage legs |
| S3 | Wave replay: `git rev-list f4ea304727ec..4f6b3fa42f82` = 25 commits at HEAD `7b37e40f2c6d`, order/gaps/lags recomputed this run; base `f4ea304727ec` (predecessor segment tip) | 2026-12-12 | tool/git, 0d | E5, E7, E9, cohort table, F3/F4 |
| S4 | `studies/git49-wave32-landing-1212.md` (the landed subject file): predecessor wave lags 149-161 s rising, span-difference identity, `notes_of` bracket, commit `ff3039e403dc` at 2026-12-12T04:24:33Z; its READY bracket is corrected at E8/F2 of this file | 2026-12-12 | tool/study, 0d | E2 subject identity, F3 framing; F2 correction target |
| S5 | `superleader/land_gate.py:110-159` (`decide()`: newest READY decides; READY sha checked against branch head at `:139-143`; read 2026-12-12) | 2026-12-12 | tool/code, 0d | E8, F2, R1 |
| S6 | `burst/supervisor.py:102-106` (`notes_of` drops `at`) and `:490-491` (SEEN then READY posted with branch sha); read 2026-12-12 | 2026-12-12 | tool/code, 0d | E8, F2, R1 |
| S7 | `tests/test_dispatch_order_effects_1210.py:158` (row-id YYMMDDHHMMSS encoding); read 2026-12-12 | 2026-12-12 | tool/test, 0d | E1 filing instant, E10 refill filing, F5 clusters |
| S8 | `studies/git23-wave32-lastflip-1212.md` (predecessor last-flip audit: READY-before-squash bound pattern at its stage table, denominators kept separate) | 2026-12-12 | tool/study, 0d | F2 bound direction, F4 denominators |
| S9 | `studies/ready-to-landed-latency-1210.md` (READY-age distribution in a landing wave) | 2026-12-10 | tool/study, 2d | context for the >168 s bound (F2) |
| S10 | `studies/lander-wave-batching-1210.md` (squash+flip wave batching shape) | 2026-12-11 | tool/study, 1d | cohort span context (E9, F3) |
| S11 | `tools/study_freshness_check.py` (60-day tool / 2-year method freshness rule); read 2026-12-12 | 2026-12-12 | tool, 0d | dated tally below |

Dated tally: S1-S11 = 11 dated sources, all within the 60-day tool/data
class of 2026-12-12. Proven math (not counted): duration arithmetic,
span/gap/lag ratios and the span-difference identity (any age).
Nearest predecessors and the gap each leaves: S4 prices the
2026-12-12T04:26:47Z wave to its freeze and derives the rising-lag sign
rule, but its READY bracket points the wrong way (F2) and it does not
replay a segment whose git span exceeds the hub span — the falling-lag
case with identity -91 s = 57 - 148 is this file's addition; S8 frames
last-flip denominators and the READY-before-squash bound for the wave32
cohort but does not replay this segment from base `f4ea304727ec` or price
its two filing clusters (F5). Neither reconstructs this row's landing
inside the 2026-12-12T05:13:55Z flush — that is this file's contribution
(Stage + Cohort tables, 2026-12-12).

## Ranked fleet lessons (first = do first)

1. **R1 - Publish READY and claim clocks beside done_at, and state the
   bound the right way round.** Export `claimed_at` and note `at` epochs
   (`burst/supervisor.py:102-106` drops them, E8) so READY -> LANDED
   becomes a measurement instead of the >168 s lower bound above; until
   then, quote it as a lower bound (READY names the branch sha,
   `superleader/land_gate.py:139-143`) and never copy a bracket that
   puts READY after the squash commit. Winner: highest information per
   cost; the board already writes the epochs.
2. **R2 - Quote (n, git span, hub span, lag start -> end) together,
   always.** This wave: n=25 (16 enumerated), 148 s git span, 57 s hub
   window, lags 259 s -> 168 s falling (E9). The ramp's sign and size are
   forced by the span difference (-91 s = 57 - 148, F3), exactly as the
   predecessor wave's +12 s was forced the other way; a lone "26.32/min"
   or a lone median lag (207 s, D) hides which clock ran wider. Four
   numbers, no exceptions.
3. **R3 - State enumerated vs full-wave position separately.** git49 is
   16th of 16 enumerated hub seconds and 25th of 25 git commits (E7/E9);
   git44 is already 2nd enumerated but 5th git-side because the 9
   interleaved commits sit everywhere in this segment (F4). Writing
   "25th of 16" would invent the 9 non-enumerated hub stamps (NIC, E7);
   the discipline costs one clause.
4. **R4 - Read burst-wave committer gaps as lander apply pace, not
   builder pace.** Filed instants spread 766 s (two clusters, F5)
   compress into a 148 s commit window, and filed -> commit for wave rows
   is filing cluster + pickup + work + queue smeared into lander stamps —
   within one filing cluster it varies by only 81-140 s, so replays must
   say so, and must not rank builders by it.
5. **R5 - Refill on the LANDED clock.** Seat free at 05:14:52Z, zero at
   the 05:20:55Z census (363 s, E10/F6), refill row filed 396 s after
   LANDED. Assign the refill when the LANDED note posts; census-time
   refills price minutes of idle fleet per seat.

First executable step: **R1** as one plumbing row — done lists carry
`claimed_at` + note `at` epochs; `notes_of` keeps `at`
(`burst/supervisor.py:102-106`, read 2026-12-12).

## What would refute this study

Any replay of this clone showing (a) `4f6b3fa42f82` not an ancestor of
HEAD `7b37e40f2c6d` or its parent not `e205d1974857`, (b) the 25-commit
segment `f4ea304727ec..4f6b3fa42f82` with a different count, order, or
the git49 commit elsewhere than the tip, (c) a measured READY timestamp
for t_26121204311917fb7d at or after the squash commit time
2026-12-12T05:12:04Z, or (d) a git49 FIX note for this row — each kills
the leg it touches; (b) also kills F3/F4, and (c) would restore the
predecessor's bracket and kill F2.

## Risks and open questions

- Hub clocks (E4, E10, cohort LANDED column) are Tier B: no in-tree
  artifact carries them. If the hub clock differed, lags move together;
  every git leg (2445 s filed -> commit, 148 s span, 2-47 s gaps) is
  unaffected.
- The span-difference mechanism (F3) and apply-queue reading (F5) are
  ranked hypotheses fitting measured spacings, not evidenced causes; the
  clone holds no lander run log for this wave.
- The 9 interleaved rows' hub LANDED seconds are NIC (E7); if they later
  surface, the order-agreement and position claims (E9) need re-grading
  for the rows around them. The brief window end 05:14:52Z is B and is
  quoted, not derived.
- READY -> LANDED stays a >168 s bound until R1 lands; nothing in this
  checkout settles it retrospectively. The predecessor file's opposite
  bracket (S4) is flagged at F2 so no successor copies it.
- The brief calls this wave "wave34" while the landed subjects are
  wave31/32/33 studies plus SL-PLAN rows (E7/E9); this file keeps the
  brief's name for the wave and the subjects' own names for the rows,
  and asserts nothing beyond those names.

## Row handoff note

One file only: studies/git49-wave34-lastflip-1212.md (this file). No code
changed. Subject row t_26121204311917fb7d landed as commit
4f6b3fa42f82a311048d1862568ad22b277c4671 at 2026-12-12T05:12:04Z (G),
LANDED note 2026-12-12T05:14:52Z (B), 16th of 16 enumerated / 25th of 25
git-side, last flip, first-try. Follow-up that decides the READY leg is
R1 (export `claimed_at` + note `at`).

## FILES

- studies/git49-wave34-lastflip-1212.md (new; the only file added by this row)

## CHECK output (measured, not claimed)

- `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git49-wave34-lastflip-1212.md`
  returned **68** dated lines (threshold: at least 5), measured 2026-12-12.
- `python3 tools/study_freshness_check.py studies/git49-wave34-lastflip-1212.md`
  returned exit 0: `dated=20 oldest=2026-12-10 reference=2026-12-12`
  (measured 2026-12-12).
- `python3 -m pytest -q`: see the row's RESULT line for the measured pass
  count (whole suite, run fresh 2026-12-12; this study-only file adds no code).
- `git status --porcelain` shows this study file as the only addition by
  this row (a pre-existing harness edit to opencode.json was present at
  row start and restored, not committed, measured 2026-12-12).
