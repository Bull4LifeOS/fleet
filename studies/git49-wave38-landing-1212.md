# git49 wave-38 landing: row t_261212052128134594 committed 2026-12-12T06:26:09Z, LANDED 2026-12-12T06:29:57Z (228 s lag), 13th of 21 on both clocks — a clean 21-commit segment with no interleaved commits

Slug: `git49-wave38-landing-1212` · Seat: git49 · Row: t_261212052128134594
(fill16b subject row, landed in the 2026-12-12T06:29:22Z wave; this file is
the fill21c follow-up study). This study row: t_261212064826b4629a.
Date: 2026-12-12
Freeze: git clocks measured 2026-12-12 at HEAD
`406e28280acdd68a4f510f0145e637b0b03983a1` (committer
2026-12-12T01:53:20-05:00 = 2026-12-12T06:53:20Z); hub clocks are the
fill21c brief's values (leader probe 2026-12-12T06:47:42Z, OPEN=0 for each
of the twenty-one allocated seats). Every number names its clock and
provenance tier: **B** brief-supplied (hub relayed), **G** measured in git
this run, **C** code read this run, **D** derived by stdlib `datetime`
from quoted clocks, **NIC** not in this clone.
Thresholds: a tool/API/model source within 60 days and a method within
2 years of 2026-12-12; proven math any age, named and not counted in the
dated tally.
`tools/test_study_door.py` does not exist in this checkout (`tools/` holds
only `study_freshness_check.py`, read 2026-12-12), so the FIRST-GO STUDY
note lives on this, the row's only file, as the landed study rows do
(`studies/git49-wave34-lastflip-1212.md:18-21`, read 2026-12-12).

## STUDY note (FIRST-GO, written before the first edit on this row)

- **ASKS**: Audit git49's own landed row t_261212052128134594 (LANDED
  2026-12-12T06:29:57Z, brief clock, 13th of 21 on both clocks): full note
  chain claim/SEEN/mirror -> READY at/by/sha -> LANDED note sha/at,
  READY -> LANDED latency, first-try or FIX-rounds, brief-404/mirror lag
  if any, then >=5 dated sources and a ranked fleet lesson. One new study
  file only; cite row ids and note timestamps; state freeze times; invent
  nothing; verify the segment myself, do not assume it.
- **BEST**: The landed commit and the whole wave are one contiguous
  21-commit segment in this clone (E2, E3, E9), so the git legs and the
  wave shape are measured, not relayed; the hub legs (claim, READY,
  LANDED note instants) are not in the clone (`notes_of` drops note `at`
  epochs, E8), so they are reported as Tier B values or explicit bounds.
  This wave is the clean case the predecessor waves were not: no
  interleaved non-enumerated commits (E9), so git position and hub
  position coincide 21/21, and the span-difference identity predicts the
  lag ramp a third time (-102 s = 61 - 163, E9, F3).
- **DATA**: Brief clocks (B): LANDED 2026-12-12T06:29:57Z for this row,
  wave flips 2026-12-12T06:29:22Z-06:30:23Z (21 rows landed), zero-seat
  census 2026-12-12T06:47:42Z, git49's separate blocked row still blocked.
  Git clocks (G): commit `45865badda6ee59a` (committer
  2026-12-12T06:26:09Z, parent `924e5ad63056`), full segment replay
  `1bea9e646745..3ac874c776f5` = exactly the 21 enumerated commits at
  HEAD `406e28280acd`. Code (C): `burst/supervisor.py:102-106`,
  `:490-491`, `superleader/land_gate.py:139-143`, read 2026-12-12. No
  board export with this row's claim/SEEN/READY note timestamps is in
  this checkout: those legs are bounds, never point values.
- **PLAN**: (1) stand-down check: slug absent from `studies/` (brief
  CHECK red first: grep exit 2, measured 2026-12-12), so write it;
  (2) verify the landed commit by `git show`, parent/child chain, blob
  identity and ancestry, and replay the whole 21-commit segment against
  the 21 brief seconds; (3) compute every leg with stdlib `datetime`;
  (4) rank fleet lessons, first = do first; (5) run the brief CHECK, the
  freshness tool, and the suite via the checker sub-agent.
- **DONE-10/10**: evidence table (row id + at-time + provenance per leg);
  READY -> LANDED stated as a bound with the provable commit -> LANDED leg
  measured; first-try verdict evidenced; >=5 dated sources inventoried;
  ranked conclusion with winner and first executable step; CHECK output
  measured, not claimed; `git status` shows only this one studies file.

## Question

git49's row `t_261212052128134594` (`git49-wave34-lastflip-1212`, itself the
fill16b study of the 2026-12-12T05:13:55Z wave) landed in the next
burst_lander wave of 2026-12-12T06:29:22Z-06:30:23Z: 21 rows flipped LANDED
(brief clock), zeroing the twenty-one seats named in the fill21c allocation.
What does git49's own chain measure — legs, latency, first-try or retry —
and what does a wave with zero interleaved commits, where this row sits in
the middle (13th of 21) instead of last, add to the lead's landing rules?

## Evidence table

| # | Evidence | Row / artifact | At-time (UTC) | Prov. | What it proves |
|---|---|---|---|---|---|
| E1 | Subject row filed, from row-id digits `261212052128` parsed YYMMDDHHMMSS (encoding validated in `tests/test_dispatch_order_effects_1210.py:158`, read 2026-12-12) | t_261212052128134594 | 2026-12-12T05:21:28Z | G (encoding) | filing instant; left bracket for claim and READY |
| E2 | Landed commit `45865badda6ee59a7a23afa6bcd01ff2fe8b1d4c`, subject "SL-GOAL study git49-wave34-lastflip-1212 [fill16b] (burst agent git49, row t_261212052128134594)", adds `studies/git49-wave34-lastflip-1212.md` only (346 insertions, 1 file); author time equals committer time (string-equal `2026-12-12T01:26:09-05:00`) | subject row | 2026-12-12T06:26:09Z | G (`git show`, `git diff-tree` this run) | commit instant; the landed output is the predecessor wave34 study itself |
| E3 | Squash equivalence, verified not assumed: commit resolves in this clone, is an ancestor of HEAD `406e28280acd` (`git merge-base --is-ancestor` exits 0), its parent is `924e5ad63056` (git48, LANDED 2026-12-12T06:29:52Z, B) and its child in the segment is `29be340429c3` (git43); blob `7b1bf164d63e` of the landed file at this commit equals the blob at HEAD exactly, and `git log --all --grep=t_261212052128134594` shows only this one commit; the landed file's history is still only this commit | subject row | measured 2026-12-12 | G | the landed content on main is byte-identical to the landed commit's content; no later edit in this clone |
| E4 | LANDED note for the subject row ("done 06:29:57Z", per fill21c allocation, git49 line) | subject row | 2026-12-12T06:29:57Z | B (fill21c allocation, git49 line) | commit -> LANDED leg = 228 s (D); 13th of 21 enumerated flips, matching its git position (E9) |
| E5 | Segment neighbours: parent `924e5ad63056` (git48-wave34, commit 2026-12-12T06:26:01Z, LANDED 06:29:52Z, lag 231 s) and child `29be340429c3` (git43-wave34-firstflip, commit 2026-12-12T06:26:13Z, LANDED 06:30:01Z, lag 228 s — the wave's only lag tie with git49) | git48 / git43 rows | commits 2026-12-12 | G commits; B LANDED clocks | git49 sits 8 s behind its git parent and 4 s ahead of its child; the 228 s tie with git43 is real on both clocks, not rounding |
| E6 | First-try evidence: exactly one commit in `git log --all --grep=t_261212052128134594` (E2/E3), and the fill21c brief names no FIX round for git49 in this wave (its only other mentions of a git49 seat event are the generic "HELP-blocked 7 still blocked" line and the mirror-lag pool note, B — neither names this row) | subject row | measured 2026-12-12; brief 2026-12-12 | G + B | no FIX round evidenced for this row: first-try landing (the absence claim is Tier B + git grep) |
| E7 | Claim/SEEN/READY note instants for this row are absent from this checkout: board events carry `at` epochs but `notes_of` keeps only `by`+`note` and drops `at` (`burst/supervisor.py:102-106`); the READY note is posted with the builder branch sha (`burst/supervisor.py:490-491`) and the gate checks that sha against the branch head (`superleader/land_gate.py:139-143`), so READY precedes the lander's squash commit on main | `burst/supervisor.py:102-106`, `:490-491`; `superleader/land_gate.py:139-143` | code read 2026-12-12 | C | READY -> LANDED cannot be a point value here; it is bounded below by the commit -> LANDED leg, > 228 s (Stage table) |
| E8 | Wave replay: `git rev-list --count 1bea9e646745..3ac874c776f5` = 21 commits (G) — exactly the 21 enumerated rows, zero interleaved commits; segment base `1bea9e646745` is `git40-wave35-landing-1212` (commit 2026-12-12T06:15:43Z, not enumerated in fill21c); git span 2026-12-12T06:24:38Z-06:27:21Z = 163 s; brief hub window 06:29:22Z-06:30:23Z = 61 s; per-row commit -> LANDED lags fall 284 s -> 182 s in order (-102 s = 61 - 163, D) with one tie at git49/git43 (228 s, E5); git order and brief order agree on all 21 rows (21/21 positions) | 21 rows, table below | 2026-12-12 | G shas/times; B LANDED clocks; D lags | the wave is one ordered batch on both clocks with no denominator split this time; FIRST = git24 and LAST = git6 on both clocks (B allocation + G replay) |
| E9 | Brief-404/mirror question for this row: this fill21c brief was readable in the session that wrote this file (no BRIEF-MIRROR wait was needed, B), and the subject row's landed file (S4) reports no brief-404 or mirror-lag episode for its own subject row either; the brief's generic mirror-lag pool note names the BURST pool, not the git49 study seats | this row + subject row | 2026-12-12 | B + G absence | no brief-404/mirror lag evidenced for either row in this checkout or the brief; the generic instruction was not triggered here |
| E10 | Census and refill: this seat at zero open goals after the wave (OPEN=0 for all 21 allocated seats, leader probe 2026-12-12T06:47:42Z, B); this fill21c row itself was filed 2026-12-12T06:48:26Z (row-id digits `261212064826`, E1 encoding); the git15 row was evidence-only in the brief ("resumed 06:25:08Z spine seq1162812; seat has not claimed yet", B) and has no commit in the 21-commit segment (E8) | git49 seat; this row t_261212064826b4629a; git15 row | 2026-12-12T06:47:42Z; 06:48:26Z | B (fill21c brief, leader probe + git15 line); G (encoding + segment replay) | LANDED -> census leg = 1065 s (D); LANDED -> refill filing = 1109 s (D); this study is the refill |

## Stage durations (computed 2026-12-12, stdlib `datetime` from E1/E2/E4/E10)

| Leg | From -> To | Duration | Provenance |
|---|---|---|---|
| filed -> claim | 2026-12-12T05:21:28Z -> unknown, inside [filed, READY) | provable bracket 0-3881 s, sharing the same span with the leg below | D (E1/E2/E7) |
| claim -> READY -> squash commit (work+queue leg) | unknown -> 2026-12-12T06:26:09Z | provable bracket 0-3881 s | D (E1/E2/E7) |
| filed -> commit | 2026-12-12T05:21:28Z -> 2026-12-12T06:26:09Z | **3881 s = 64m41s** | D (E1/E2) |
| READY -> LANDED | READY unknown, before the squash commit it names the branch for (E7) | **> 228 s** (lower bound only; exact value NIC) | D (E2/E4/E7) |
| commit -> LANDED | 2026-12-12T06:26:09Z -> 2026-12-12T06:29:57Z | **228 s = 3m48s** | D (E2/E4) |
| **filed -> LANDED (total)** | 2026-12-12T05:21:28Z -> 2026-12-12T06:29:57Z | **4109 s = 68m29s** | D (E1/E4) |
| LANDED -> zero-seat census | 2026-12-12T06:29:57Z -> 2026-12-12T06:47:42Z | 1065 s = 17m45s | D (E4/E10) |
| LANDED -> refill filed | 2026-12-12T06:29:57Z -> 2026-12-12T06:48:26Z | 1109 s = 18m29s | D (E4/E10) |

94.5% of this row's filed -> LANDED life is pre-commit (3881/4109 s, D);
the provable post-commit leg is 228 s, and READY -> LANDED is at least
that (E7). Any split of the 3881 s between queue-wait and work is
unknowable from this checkout and none is picked here.

## Cohort table: the 21 enumerated rows (git replay + brief LANDED clocks, 2026-12-12)

| Pos | Seat | Commit (git, UTC) | LANDED (brief, UTC) | Lag (s) |
|---|---|---|---|---|
| 1 | git24 | 06:24:38Z | 06:29:22Z | 284 |
| 2 | git18 | 06:24:42Z | 06:29:24Z | 282 |
| 3 | git38 | 06:24:50Z | 06:29:27Z | 277 |
| 4 | git21 | 06:24:59Z | 06:29:29Z | 270 |
| 5 | git27 | 06:25:10Z | 06:29:32Z | 262 |
| 6 | git35 | 06:25:15Z | 06:29:35Z | 260 |
| 7 | git31 | 06:25:27Z | 06:29:37Z | 250 |
| 8 | git29 | 06:25:35Z | 06:29:41Z | 246 |
| 9 | git30 | 06:25:44Z | 06:29:43Z | 239 |
| 10 | git47 | 06:25:50Z | 06:29:46Z | 236 |
| 11 | git41 | 06:25:55Z | 06:29:50Z | 235 |
| 12 | git48 | 06:26:01Z | 06:29:52Z | 231 |
| **13** | **git49 (subject)** | **06:26:09Z** | **06:29:57Z** | **228** |
| 14 | git43 | 06:26:13Z | 06:30:01Z | 228 |
| 15 | git45 | 06:26:22Z | 06:30:05Z | 223 |
| 16 | git44 | 06:26:28Z | 06:30:08Z | 220 |
| 17 | git46 | 06:26:34Z | 06:30:12Z | 218 |
| 18 | git50 | 06:26:39Z | 06:30:15Z | 216 |
| 19 | git42 | 06:26:54Z | 06:30:18Z | 204 |
| 20 | git3 | 06:27:09Z | 06:30:20Z | 191 |
| 21 | git6 | 06:27:21Z | 06:30:23Z | 182 |

Wave arithmetic (D, 2026-12-12): git span 163 s (21 commits = 7.73/min
git-side); hub window 61 s (21 flips per brief = 20.66/min hub-side). Git
gaps are 4-15 s (no outlier gap; the predecessor wave had a 47 s gap);
hub gaps are 2-5 s (median 3 s). Lags fall 284 s -> 182 s across positions
with a single tie at positions 13-14 (git49 = git43 = 228 s, E5), never
rising. Order is identical on both clocks for all 21 rows (21/21, E8), and
because the segment holds no other commits, enumerated position equals
git-side position for every row — unlike the predecessor wave, where 9
interleaved commits split the denominators (S4, F4).

The brief's separate blocked rows for the git21, git29 and git41 seats are
not these landed rows: git21 (pos 4), git29 (pos 8) and git41 (pos 11)
each landed a fill row in this wave; their blocked rows are separate
rows, still blocked per the brief (B), and none is actioned by this study.

## Findings

**F1 - First-try, mid-wave on both clocks.** One commit naming this row
(E2/E6), no FIX round evidenced, position 13/21 on the git clock and
13/21 on the hub clock (E8, cohort table). Neither FIRST (git24) nor
LAST (git6) — the first git49 study in this chain whose subject is
genuinely mid-wave, so no edge-of-window artefact (first-flip or
last-flip position effects in S4/S8) can be hiding in its legs. Its
228 s lag sits just below the wave median (235 s, D) and ties git43
exactly (E5): the tie survives on both clocks because their commit gap
(4 s) equals their hub gap (4 s).

**F2 - READY -> LANDED is still only a bound, now > 228 s; the fleet
lesson R1 from the predecessor file (S4) is still open.** READY precedes
the squash commit (E7), so READY -> LANDED > commit -> LANDED = 228 s.
This is the third consecutive git49 wave study that must quote a bound
instead of a measurement (S4 corrected the predecessor bracket; S8 in
S4's sources set the bound pattern earlier), because `notes_of` still
drops note `at` epochs (`burst/supervisor.py:102-106`, read 2026-12-12).
Quoting 228 s as a READY wait would understate it by the whole
READY -> squash leg, which is NIC. Recurrence across three waves is the
measurement here: the missing export, not the lander, is the bottleneck
on READY latency evidence.

**F3 - The lag drifts DOWN again, and the span identity predicts it a
third time.** Predecessor waves: wave32 lags rose 149 s -> 161 s (+12 s)
over a 42 s git span vs 54 s hub window (S4 citing S8's wave); wave34
lags fell 259 s -> 168 s (-91 s) over 148 s git vs 57 s hub (S4). This
wave: lags fall 284 s -> 182 s (-102 s) over 163 s git vs 61 s hub:
182 - 284 = -102 = 61 - 163 exactly (D, E8). Three waves, one identity,
sign set by which clock spans wider. The drift is arithmetic, not a
trend: a single median lag (235 s, D) would hide a 102 s ramp entirely.
Cause labelling: spans and ramp are measured (E8); any mechanism (hub
stamps issued on a ~3 s median cadence over a slower git apply) is a
ranked hypothesis fitting the numbers, not asserted fact.

**F4 - The clean segment removes the denominator problem — this time.**
Exactly 21 commits between base `1bea9e646745` and tip `3ac874c776f5`
(E8), all enumerated, so "13th of 21" means the same thing on both
clocks. The predecessor wave34 segment held 25 commits with 9
interleaved non-enumerated commits spread through it (S4 E7), forcing
separate enumerated/full-wave positions. That the two shapes alternate
between waves (25-with-extras, then 21-clean) means a successor audit
cannot assume either: the segment must be replayed and counted before
any position is quoted, which is one `git rev-list --count` (E8).

**F5 - Pre-commit time dominates, and its spread is again two filing
clusters.** Filed -> commit is 3881 s of 4109 s (94.5%, Stage table).
Across the wave it splits by row-id filing cluster (D from E1 encoding):
the 11 rows filed 2026-12-12T05:21:13Z-05:21:30Z (git38, git41-git50
including git49) measure 3817-3937 s (a 120 s spread); the 10 rows filed
2026-12-12T05:49:05Z-05:49:42Z (git3, git6, git18, git21, git24, git27,
git29, git30, git31, git35) measure 2113-2294 s (a 181 s spread). Filing
instants spread over 1709 s compress into the 163 s commit window, so
the committer clock here reads as the lander's apply queue draining
(hypothesis, F3) and filed -> commit must not be read as builder work
time for wave rows: most of its variance is which filing cluster a row
sits in, not how long its builder worked. git49's 3881 s is unremarkable
inside its own cluster (3817-3937 s, D).

**F6 - The seat emptied and refilled, but slowly this time; no
brief-404/mirror episode is evidenced for either row.** LANDED 06:29:57Z
(B) to zero-open census 06:47:42Z (B) is 1065 s (E10); this fill21c row
was filed 2026-12-12T06:48:26Z (G encoding), 1109 s after the LANDED
note (E10) — versus 363 s / 396 s in the predecessor wave (S4 F6), so
the refill leg roughly tripled this wave while the landing legs held.
At freeze the brief also reports the git15 row as evidence-only
("resumed 06:25:08Z spine seq1162812", B, E10) inside this wave's commit
window but with no commit in the segment (E8), and the git21/git29/
git41 separate blocked rows still blocked (B, cohort note) — none
actioned by this study. No brief-404 or mirror-lag episode is evidenced
for the subject row or this row in this checkout or the brief (absence
claim Tier B + git grep, E6/E9); the brief's generic mirror-lag pool
note names the BURST pool, and this row's brief was readable, so no
BRIEF-MIRROR wait was triggered (E9).

## Sources

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | Fill21c row brief t_261212064826b4629a: git49 allocation (done 06:29:57Z), 21-row wave 06:29:22Z-06:30:23Z, census 06:47:42Z OPEN=0 x21, git15 evidence-only, git21/git29/git41 separate blocked rows | 2026-12-12 | data (board relay), 0d | E4, E6, E8 hub clocks, E10 |
| S2 | Commit `45865badda6ee59a7a23afa6bcd01ff2fe8b1d4c` (subject row), 1 file 346 insertions, parent `924e5ad63056` | 2026-12-12T06:26:09Z | tool/git, 0d | E2, E3, stage legs |
| S3 | Wave replay: `git rev-list 1bea9e646745..3ac874c776f5` = 21 commits at HEAD `406e28280acd`, order/gaps/lags recomputed this run; base `1bea9e646745` (git40-wave35, commit 2026-12-12T06:15:43Z) | 2026-12-12 | tool/git, 0d | E5, E8, cohort table, F3/F4 |
| S4 | `studies/git49-wave34-lastflip-1212.md` (the landed subject file): predecessor wave 25 commits with 9 interleaved, lags 259-168 s falling, commit `4f6b3fa42f82` at 2026-12-12T05:12:04Z, LANDED 2026-12-12T05:14:52Z; its R1 (export note `at` epochs) is still open at E7/F2 of this file | 2026-12-12 | tool/study, 0d | E2 subject identity, F2/F4/F6 framing |
| S5 | `superleader/land_gate.py:139-143` (READY sha checked against branch head), `:110-159` (`decide()`); read 2026-12-12 | 2026-12-12 | tool/code, 0d | E7, F2, R1 |
| S6 | `burst/supervisor.py:102-106` (`notes_of` drops `at`) and `:490-491` (SEEN then READY posted with branch sha); read 2026-12-12 | 2026-12-12 | tool/code, 0d | E7, F2, R1 |
| S7 | `tests/test_dispatch_order_effects_1210.py:158` (row-id YYMMDDHHMMSS encoding); read 2026-12-12 | 2026-12-12 | tool/test, 0d | E1 filing instant, E10 refill filing, F5 clusters |
| S8 | `studies/git49-wave32-landing-1212.md` (two waves back: rising lags 149-161 s, span-difference identity first derived there, commit `ff3039e403dc` at 2026-12-12T04:24:33Z) | 2026-12-12 | tool/study, 0d | F3 identity history (3-wave run) |
| S9 | `studies/ready-to-landed-latency-1210.md` (READY-age distribution in a landing wave) | 2026-12-10 | tool/study, 2d | context for the >228 s bound (F2) |
| S10 | `studies/lander-wave-batching-1210.md` (squash+flip wave batching shape: 21 lands draining) | 2026-12-11 | tool/study, 1d | cohort span context (E8, F3) |
| S11 | `tools/study_freshness_check.py` (60-day tool / 2-year method freshness rule); read 2026-12-12 | 2026-12-12 | tool, 0d | dated tally below |

Dated tally: S1-S11 = 11 dated sources, all within the 60-day tool/data
class of 2026-12-12. Proven math (not counted): duration arithmetic,
span/gap/lag ratios and the span-difference identity (any age).
Nearest predecessors and the gap each leaves: S4 prices the
2026-12-12T05:13:55Z wave (25 commits, 9 interleaved, last flip) and
corrects the READY bracket, but it cannot show a clean no-extras segment
or a mid-wave subject — both are this file's addition (E8, F1/F4); S8
derives the rising-lag sign rule for the 2026-12-12T04:26:47Z wave but
does not replay a falling-lag segment — the third-wave identity check
(-102 s = 61 - 163, F3) extends it. Neither reconstructs this row's
landing inside the 2026-12-12T06:29:22Z flush — that is this file's
contribution (Stage + Cohort tables, 2026-12-12).

## Ranked fleet lessons (first = do first)

1. **R1 - Land the READY-clock export; three waves of bounds is enough.**
   Export `claimed_at` and note `at` epochs (`burst/supervisor.py:102-106`
   drops them, E7) so READY -> LANDED becomes a measurement instead of
   the >228 s lower bound above; S4 already ranked this first and it is
   still open (F2). Winner: highest information per cost; the board
   already writes the epochs, and every landing-audit wave since wave32
   has paid for their absence.
2. **R2 - Quote (n, git span, hub span, lag start -> end) together,
   always.** This wave: n=21 (no extras), 163 s git span, 61 s hub
   window, lags 284 s -> 182 s falling (E8). The ramp's sign and size are
   forced by the span difference (-102 s = 61 - 163, F3), now confirmed
   on three waves with both signs; a lone "20.66/min" or a lone median
   lag (235 s, D) hides which clock ran wider. Four numbers, no exceptions.
3. **R3 - Replay and count the segment before quoting any position.**
   This wave is 21/21 clean (E8/F4); its predecessor was 25-with-9-extra
   (S4). "13th of 21" is only safe because the count was done; assuming
   the previous wave's shape (either way) would misstate positions and
   invent or drop hub stamps. The check is one `git rev-list --count`.
4. **R4 - Refill on the LANDED clock, and watch the refill leg.**
   Seat free at 06:29:57Z, zero at the 06:47:42Z census (1065 s, E10),
   refill row filed 1109 s after LANDED — triple the predecessor wave's
   396 s (S4 F6) while landing legs held (F6). Assign the refill when
   the LANDED note posts; census-time refills price minutes of idle
   fleet per seat, and this wave shows that leg can drift unnoticed.
5. **R5 - Read burst-wave committer gaps as lander apply pace, not
   builder pace.** Filed instants spread 1709 s (two clusters, F5)
   compress into a 163 s commit window, and filed -> commit for wave
   rows is filing cluster + pickup + work + queue smeared into lander
   stamps — within one filing cluster it varies by only 120-181 s, so
   replays must say so, and must not rank builders by it.

First executable step: **R1** as one plumbing row — done lists carry
`claimed_at` + note `at` epochs; `notes_of` keeps `at`
(`burst/supervisor.py:102-106`, read 2026-12-12).

## What would refute this study

Any replay of this clone showing (a) `45865badda6ee59a` not an ancestor of
HEAD `406e28280acd` or its parent not `924e5ad63056`, (b) the segment
`1bea9e646745..3ac874c776f5` with a count other than 21, a different
order, or the git49 commit elsewhere than position 13, (c) a measured
READY timestamp for t_261212052128134594 at or after the squash commit
time 2026-12-12T06:26:09Z, or (d) a git49 FIX note for this row — each
kills the leg it touches; (b) also kills F3/F4, and (c) would kill F2's
bound direction.

## Risks and open questions

- Hub clocks (E4, E10, cohort LANDED column) are Tier B: no in-tree
  artifact carries them. If the hub clock differed, lags move together;
  every git leg (3881 s filed -> commit, 163 s span, 4-15 s gaps) is
  unaffected.
- The span-difference mechanism (F3) and apply-queue reading (F5) are
  ranked hypotheses fitting measured spacings, not evidenced causes; the
  clone holds no lander run log for this wave.
- READY -> LANDED stays a >228 s bound until R1 lands; nothing in this
  checkout settles it retrospectively (F2). S4's identical bound for its
  subject row is flagged there, not re-derived silently here.
- The refill-leg regression (F6/R4: 396 s predecessor vs 1109 s here,
  D from B clocks) rests on Tier B census/filing clocks for both waves;
  if either hub clock is off, the comparison moves. The git-side legs
  of both waves are G and unaffected.
- The brief calls this wave "wave38" while the landed subjects are
  wave34 studies (11 rows, filed 2026-12-12T05:21Z) and wave35 studies
  (10 rows, filed 2026-12-12T05:49Z) (E8/F5); this file keeps the
  brief's name for the wave and the subjects' own names for the rows,
  and asserts nothing beyond those names.

## Row handoff note

One file only: studies/git49-wave38-landing-1212.md (this file). No code
changed. Subject row t_261212052128134594 landed as commit
45865badda6ee59a7a23afa6bcd01ff2fe8b1d4c at 2026-12-12T06:26:09Z (G),
LANDED note 2026-12-12T06:29:57Z (B), 13th of 21 on both clocks,
first-try. Follow-up that decides the READY leg is R1 (export
`claimed_at` + note `at`).

## FILES

- studies/git49-wave38-landing-1212.md (new; the only file added by this row)

## CHECK output (measured, not claimed)

- `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git49-wave38-landing-1212.md`
  returned **69** dated lines (threshold: at least 5), measured 2026-12-12.
- `python3 tools/study_freshness_check.py studies/git49-wave38-landing-1212.md`
  returned exit 0: `dated=24 oldest=2026-12-10 reference=2026-12-12`
  (measured 2026-12-12).
- `python3 -m pytest -q`: see the row's RESULT line for the measured pass
  count (whole suite, run fresh 2026-12-12; this study-only file adds no code).
- `git status --porcelain` shows this study file as the only addition by
  this row (a pre-existing harness edit to opencode.json was present at
  row start and restored, not committed, measured 2026-12-12).
