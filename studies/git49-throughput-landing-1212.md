# git49 throughput landing: row t_26121200460082ac25 landed 2nd of 23 in a 54 s git span (25.56/min) under a 55 s hub span, at a uniform 177-182 s commit -> LANDED lag

Slug: `git49-throughput-landing-1212` · Seat: git49 · Row: t_26121200460082ac25 (fill27, landed; this file is the fill21 follow-up study)
Study date: 2026-12-12
Freeze: git clocks measured 2026-12-12 at HEAD `73d19559f212892c985e7a4aca96bf4cb9c04d9e`
(committer 2026-12-12T01:52:47Z); hub clocks are the fill21 brief's values (census
2026-12-12T01:49:57Z). Every number names its clock and provenance tier: **B**
brief-supplied (hub relayed), **G** measured in git this run, **C** code read this
run, **D** derived by stdlib `datetime` from quoted clocks. Thresholds: a
tool/API/model source within 60 days and a method within 2 years of 2026-12-12;
proven math any age, named and not counted in the dated tally.
`tools/test_study_door.py` does not exist in this checkout (`tools/` holds only
`study_freshness_check.py`, read 2026-12-12), so the FIRST-GO STUDY note lives on
this, the row's only file, as the landed study rows do
(`studies/own-r27-landing-1210.md:17-20`, read 2026-12-12).

## STUDY note (FIRST-GO, written before the first edit on this row)

- **ASKS**: Audit git49's own landed row t_26121200460082ac25 (LANDED
  `98f054574295` at 2026-12-12T01:42:26Z, brief clock): full note chain
  filed -> claim -> READY -> commit -> LANDED with timestamps, READY -> LANDED
  latency, first-try or not, then >=5 dated sources and a ranked fleet lesson.
  One new study file only; cite row ids and note timestamps; state freeze times;
  invent nothing; verify squash equivalence myself, do not assume it.
- **BEST**: The landed sha is in this clone's history verbatim (E2), so the git
  legs are measured, not relayed; the hub legs (READY, claim, LANDED note) are
  not in the clone (`notes_of` drops note `at` epochs, E7), so they are reported
  as Tier B values or explicit brackets. The fleet lesson is throughput-specific:
  this 23-wave is the first deep wave that breaks the predecessor's 10.00/min
  n>=20 ceiling, at a near-uniform 177-182 s commit -> LANDED lag (E9).
- **DATA**: Brief clocks (B): LANDED 2026-12-12T01:42:26Z, cohort flips
  01:42:24Z-01:43:19Z, zero-seat census 2026-12-12T01:49:57Z. Git clocks (G):
  commit `98f0545742955f5055bf8f24b5240b75050d60f4` (committer
  2026-12-12T01:39:25Z, parent `6e1880cfd509`), 23-commit wave replay to HEAD
  `73d1955`. Code (C): `burst/supervisor.py:101-105`, read 2026-12-12. No board
  export with this row's SEEN/BURST/READY note timestamps is in this checkout:
  those legs are brackets, never point values.
- **PLAN**: (1) stand-down check: slug absent from `studies/` (164 entries,
  read 2026-12-12), so write it; (2) verify the LANDED sha by `git show`,
  parent, diff-tree and ancestry, and match all 23 brief shas against git;
  (3) compute every leg and the wave span/gaps/lags with stdlib `datetime`;
  (4) set git49 against the 23-wave it landed inside; (5) rank fleet lessons,
  first = do first; (6) run the brief CHECK, the freshness tool, and the suite.
- **DONE-10/10**: evidence table (row id + at-time + provenance per leg);
  READY -> LANDED stated as a bracket with the provable commit -> LANDED leg
  measured; first-try verdict evidenced; >=5 dated sources inventoried;
  ranked conclusion with winner and first executable step; CHECK output
  measured, not claimed; `git status` shows only this one studies file.

## Question

git49's fill27 study row `t_26121200460082ac25` (`throughput-1818-update-1210`)
landed in the burst_lander flush of 2026-12-12T01:42:24Z-01:43:19Z: 23 rows
flipped LANDED, 3 went FIX -> todo (git5/git14/git41). What does git49's own
chain measure — legs, latency, first-try or retry — and what does its position
inside that wave add to the lead's throughput rules?

## Evidence table

| # | Evidence | Row / artifact | At-time (UTC) | Prov. | What it proves |
|---|---|---|---|---|---|
| E1 | Subject row filed, from row-id digits `261212004600` parsed YYMMDDHHMMSS (encoding validated on 365 rows in `tests/test_dispatch_order_effects_1210.py`, read 2026-12-12) | t_26121200460082ac25 | 2026-12-12T00:46:00Z | G (encoding) | filing instant; left bracket for claim and READY |
| E2 | Landed commit `98f0545742955f5055bf8f24b5240b75050d60f4`, subject "SL-GOAL study throughput-1818-update-1210 [fill27] (burst agent git49, row t_26121200460082ac25)", adds `studies/throughput-1818-update-1210.md` only (313 insertions, 1 file); author time equals committer time | subject row | 2026-12-12T01:39:25Z (`2026-12-11T20:39:25-05:00` in git) | G (`git show`, `git diff-tree` this run) | commit instant; the landed output is the predecessor throughput study itself |
| E3 | Squash equivalence, verified not assumed: `98f054574295` is an ancestor of HEAD (`git merge-base --is-ancestor` exits 0), its parent is `6e1880cfd509` (git9, E5), and the brief's short sha matches the full sha exactly — the lander preserved the burst sha verbatim, no squash remap | subject row | measured 2026-12-12 | G | LANDED sha in the brief is the git sha; blob equality is trivially identity |
| E4 | LANDED note for the subject row ("LANDED 98f054574295 on fleet main by burst_lander", engine note text per brief) | subject row | 2026-12-12T01:42:26Z | B (fill21 allocation, git49 line) | commit -> LANDED leg = 181 s (D); 2nd flip of 23 |
| E5 | Parent commit `6e1880cfd509c6debd5c34ab36d7458404aedcf2` (git9 SL-PLAN r27, row t_261211215248a03303), LANDED 01:42:24Z = first flip of the wave | git9 row | commit 2026-12-12T01:39:23Z; LANDED 01:42:24Z | G commit; B LANDED | git49 sits 2 s behind the wave head on the git clock, 2 s behind on the hub clock |
| E6 | First-try evidence: exactly one commit in `git log --all --grep=t_26121200460082ac25` (E2); git49 is absent from the brief's FIX -> todo list (git5 t_261212004828d58736, git14 t_2612120048395b90af, git41 t_26121200484947d669) | subject row | measured 2026-12-12; brief 2026-12-12 | G + B | no FIX round evidenced: first-try landing (absence claim is Tier B + git grep) |
| E7 | Claim/SEEN/READY note instants for this row are absent from this checkout: board events carry `at` epochs but `notes_of` keeps only `by`+`note` and drops `at` | `burst/supervisor.py:101-105` | code read 2026-12-12 | C | READY -> LANDED cannot be a point value here; bracket only (see Stage table) |
| E8 | Census: this seat at zero open goals after the flush (OPEN=0 for all 21 seats) | git49 seat | 2026-12-12T01:49:57Z | B (fill21 brief, leader probe) | LANDED -> census leg = 451 s (D); this fill21 row is the refill |
| E9 | 23-wave replay: every brief LANDED short sha matches its git commit sha (23/23, measured 2026-12-12); git span 01:39:23Z-01:40:17Z, hub span 01:42:24Z-01:43:19Z; per-row commit -> LANDED lags 177-182 s | 23 rows, table below | 2026-12-12 | G shas/times; B LANDED clocks; D lags | the wave is one ordered batch on both clocks, offset by a near-uniform lag |
| E10 | The landed file is the throughput study whose own Finding 1 capped deep waves at 10.00/min and whose refutation watch named "a future n>=20 wave above 10.00/min" | `studies/throughput-1818-update-1210.md:246-251,293-296` | read 2026-12-12; study dated 2026-12-12 | C/G there | this landing is the wave that refutation watch was waiting for (F3) |

## Stage durations (computed 2026-12-12, stdlib `datetime` from E1/E2/E4/E8)

| Leg | From -> To | Duration | Provenance |
|---|---|---|---|
| filed -> claim | 2026-12-12T00:46:00Z -> unknown, inside [filed, commit] | provable bracket 0-3205 s | D (E1/E2/E7) |
| claim -> commit (work leg) | unknown -> 2026-12-12T01:39:25Z | provable bracket 0-3205 s, sharing the same 3205 s with the leg above | D (E1/E2/E7) |
| filed -> commit | 2026-12-12T00:46:00Z -> 2026-12-12T01:39:25Z | **3205 s = 53m25s** | D (E1/E2) |
| READY -> LANDED | READY unknown, inside (commit, LANDED] (a READY note carries the branch/sha, so it follows the commit it names) | provable bracket 0-181 s | D (E2/E4/E7) |
| commit -> LANDED | 2026-12-12T01:39:25Z -> 2026-12-12T01:42:26Z | **181 s = 3m01s** | D (E2/E4) |
| **filed -> LANDED (total)** | 2026-12-12T00:46:00Z -> 2026-12-12T01:42:26Z | **3386 s = 56m26s** | D (E1/E4) |
| LANDED -> zero-seat census | 2026-12-12T01:42:26Z -> 2026-12-12T01:49:57Z | 451 s = 7m31s | D (E4/E8) |

94.7% of this row's filed -> LANDED life is pre-commit (3205/3386 s, D); the
provable post-commit leg is 181 s, and READY -> LANDED is at most that. Any
split of the 3205 s between queue-wait and work is unknowable from this
checkout (E7) and none is picked here.

## Cohort table: the 23-flip wave (git replay + brief LANDED clocks, 2026-12-12)

| Pos | Seat | Commit (git, UTC) | LANDED (brief, UTC) | Lag (s) |
|---|---|---|---|---|
| 1 | git9 | 01:39:23Z | 01:42:24Z | 181 |
| **2** | **git49 (subject)** | **01:39:25Z** | **01:42:26Z** | **181** |
| 3 | git38 | 01:39:27Z | 01:42:29Z | 182 |
| 4 | git22 | 01:39:30Z | 01:42:31Z | 181 |
| 5 | git2 (1st) | 01:39:33Z | 01:42:34Z | 181 |
| 6 | git28 | 01:39:36Z | 01:42:36Z | 180 |
| 7 | git27 | 01:39:39Z | 01:42:39Z | 180 |
| 8 | git25 | 01:39:41Z | 01:42:41Z | 180 |
| 9 | git26 | 01:39:45Z | 01:42:44Z | 179 |
| 10 | git12 | 01:39:48Z | 01:42:47Z | 179 |
| 11 | git1 (1st) | 01:39:50Z | 01:42:49Z | 179 |
| 12 | git23 | 01:39:52Z | 01:42:51Z | 179 |
| 13 | git7 | 01:39:54Z | 01:42:54Z | 180 |
| 14 | git50 | 01:39:56Z | 01:42:57Z | 181 |
| 15 | git24 | 01:39:58Z | 01:42:59Z | 181 |
| 16 | git30 | 01:40:00Z | 01:43:02Z | 182 |
| 17 | git29 | 01:40:07Z | 01:43:04Z | 177 |
| 18 | git10 | 01:40:09Z | 01:43:07Z | 178 |
| 19 | git4 | 01:40:11Z | 01:43:09Z | 178 |
| 20 | git3 | 01:40:12Z | 01:43:11Z | 179 |
| 21 | git8 | 01:40:14Z | 01:43:14Z | 180 |
| 22 | git1 (2nd) | 01:40:16Z | 01:43:17Z | 181 |
| 23 | git2 (2nd) | 01:40:17Z | 01:43:19Z | 182 |

Wave arithmetic (D, 2026-12-12): git span 54 s (23 lands = 25.56/min git-side),
hub span 55 s (23 flips = 25.09/min hub-side) — a ~1.0x squeeze, against the
~6x squeeze of the 2026-12-11 05:18 wave (74 s hub over 441 s git,
`throughput-1818-update-1210.md:109-112`). Git gaps are 1-3 s except one 7 s
gap (pos 16->17); median gap 2 s. Lags span 177-182 s (range 5 s). Order is
identical on both clocks (23/23 positions agree, E9).

## Findings

**F1 - First-try, second seat out.** One commit, no FIX round evidenced (E6),
position 2/23 on both clocks (E5, cohort table). git49's landing measures the
batch's head-of-queue behaviour: the first two flips of the flush, 2 s apart
on each clock.

**F2 - READY -> LANDED is bounded at 181 s and is a batch offset, not service.**
The provable legs are commit -> LANDED = 181 s here and 177-182 s across all
23 rows (E9): a near-constant stamp lag, not per-row service time. READY ->
LANDED inherits the bracket 0-181 s (Stage table). Quoting the 2 s median git
gap as "landing latency" would understate the hub-visible wait by ~180 s.

**F3 - This wave refutes the predecessor's deep-wave ceiling.** The landed
study capped n>=20 waves at 10.00/min and named its own refutation
(E10). This n=23 wave ran 54 s git-side (25.56/min, D) with a 2 s median gap.
The 10.00/min figure is dead as a ceiling; it survives only as a 2026-12-10
datum. What replaced it is not yet a ceiling either (n=1 wave, 2026-12-12) —
see R3.

**F4 - Both clocks agree on shape this time.** Hub span 55 s vs git span 54 s
cohort table: order, spacing and rate match within 1 s on the spans. That is
unlike the 05:18 wave's 6x compression, and it means the hub flips here are a
stamped copy of an already-sequenced git batch (~180 s later), not a queue
being squeezed. Cause labelling: the uniform lag is measured (E9); the
"stamped batch" mechanism is the ranked hypothesis that fits it, not asserted
fact.

**F5 - Pre-commit time still dominates, but this wave's commit stamps are the
lander's.** Filed -> commit is 3205 s of 3386 s (94.7%, Stage table), yet the
commit stamps sit 1-3 s apart across 23 different seats — builders do not
commit in 2 s lockstep, so the git committer clock here reads as the lander's
apply pace (hypothesis, F4), and filed -> commit must not be read as builder
work time for wave rows. The predecessor's replay method (committer gaps =
service pace) needs that caveat for burst-lander waves.

**F6 - The seat emptied fast and refilled by census.** LANDED 01:42:26Z (B) to
zero-open census 01:49:57Z (B) is 451 s (E8); this fill21 study is the refill
row. The 21-seat zeroing is the fleet-scale version of the same leg.

## Sources

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | Fill21 row brief t_261212015040e99078: git49 allocation (LANDED 98f054574295 01:42:26Z), 23-flip wave, FIX list, census 01:49:57Z | 2026-12-12 | data (board relay), 0d | E4, E6, E8, cohort LANDED clocks |
| S2 | Commit `98f0545742955f5055bf8f24b5240b75050d60f4` (subject row), 1 file 313 insertions, parent `6e1880cfd509` | 2026-12-12T01:39:25Z | tool/git, 0d | E2, E3, stage legs |
| S3 | Commit `6e1880cfd509c6debd5c34ab36d7458404aedcf2` (git9, wave head) | 2026-12-12T01:39:23Z | tool/git, 0d | E5, position 1 |
| S4 | Wave replay: `git log` to HEAD `73d19559f212892c985e7a4aca96bf4cb9c04d9e`, 23 brief shas matched 23/23 | 2026-12-12 | tool/git, 0d | E9, cohort table, F3/F4 |
| S5 | `studies/throughput-1818-update-1210.md` (the landed subject file): 10.00/min n>=20 ceiling, refutation watch, 05:18 wave 6x squeeze | 2026-12-12 | tool/study, 0d | E10, F3, F4 |
| S6 | `studies/own-r27-landing-1210.md` (git8 fill19): provenance tiers, claim bracket, `notes_of` evidence, STUDY-note-in-file pattern | 2026-12-12 | method/study, 0d | evidence format, E7 framing |
| S7 | `burst/supervisor.py:101-105` (`notes_of` drops `at`); `superleader/fleet_aging.py` `claimed_at` key | read 2026-12-12 | tool/code, 0d | E7, R1 |
| S8 | Commit `bc7d40f459c5d494f7f35537d399da88179517b1` (git49 fill23 predecessor row t_261211024626ce0497) | 2026-12-11 | tool/git, 1d | seat lineage, prior git49 landing |

Dated tally: S1-S8 = 8 dated sources, all within the 60-day tool/data class.
Proven math (not counted): duration arithmetic, span/gap/lag ratios (any age).
Nearest predecessors and the gap each leaves: S5 prices throughput to its
freeze 2026-12-12T00:52:59Z but predates this wave; S6 brackets one planner
row's claim leg but not a burst wave's both-clocks shape. Neither reconstructs
a fill27 row's landing inside the 2026-12-12T01:42Z flush — that is this
file's contribution (Stage + Cohort tables, 2026-12-12).

## Ranked fleet lessons (first = do first)

1. **R1 - Publish READY and claim clocks beside done_at.** Export `claimed_at`
   and note `at` epochs (`burst/supervisor.py:101-105` drops them, E7) so
   READY -> LANDED becomes a measurement instead of the 0-181 s bracket above.
   Winner: highest information per cost; the board already writes the epochs.
2. **R2 - Quote (n, span, clock, lag) together, always.** This wave: n=23,
   54 s git span, 55 s hub span, lag 177-182 s (E9). A lone "25/min" hides
   which clock ran; a lone "181 s latency" hides that the queue was already
   sequenced. Four numbers, no exceptions.
3. **R3 - Retire the 10.00/min deep-wave ceiling; measure the new one.**
   Refuted by n=23 in 54 s (F3, E10). Next deep wave sets the datum; until
   then budget deep drains from observed span-per-row (~2.3 s/land git-side
   here, 54/23, D) plus the ~180 s stamp lag, and re-measure per wave.
4. **R4 - Read burst-wave committer gaps as lander apply pace, not builder
   pace.** 23 seats cannot commit 2 s apart (F5); filed -> commit for wave
   rows is pickup+work+queue smeared into lander stamps, and replays must
   say so.
5. **R5 - Refill on the LANDED clock.** Seat free at 01:42:26Z, zero at the
   01:49:57Z census (451 s, E8/F6). Assign the refill when the LANDED note
   posts; census-time refills price minutes of idle fleet per seat.

First executable step: **R1** as one plumbing row — done lists carry
`claimed_at` + note `at` epochs; `notes_of` keeps `at`
(`burst/supervisor.py:101-105`, read 2026-12-12).

## What would refute this study

Any replay of this clone showing (a) `98f054574295` not an ancestor of HEAD
or its parent not `6e1880cfd509`, (b) a brief LANDED sha absent from or
reordered against the git wave, (c) a measured READY timestamp for
t_26121200460082ac25 outside (01:39:25Z, 01:42:26Z], or (d) a git49 FIX note
for this row — each kills the leg it touches; (b) also kills F3/F4.

## Risks and open questions

- Hub clocks (E4, E8, cohort LANDED column) are Tier B: no in-tree artifact
  carries them. If the hub clock differed, lags move together; every git leg
  (3205 s filed -> commit, 54 s span, 2 s gaps) is unaffected.
- The stamp-lag mechanism (F4) and apply-pace reading (F5) are ranked
  hypotheses fitting measured spacings, not evidenced causes; the clone holds
  no lander run log for this wave.
- READY -> LANDED stays a 0-181 s bracket until R1 lands; nothing in this
  checkout settles it retrospectively.

## Row handoff note

One file only: studies/git49-throughput-landing-1212.md (this file). No code
changed. Subject row t_26121200460082ac25 landed as commit
98f0545742955f5055bf8f24b5240b75050d60f4 at 2026-12-12T01:39:25Z (G), LANDED
note 2026-12-12T01:42:26Z (B), 2nd of 23 flips, first-try. Follow-up that
decides the READY leg is R1 (export `claimed_at` + note `at`).

## FILES

- studies/git49-throughput-landing-1212.md (new; the only file added by this row)

## CHECK output (measured, not claimed)

- `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git49-throughput-landing-1212.md`
  returned **55** dated lines (threshold: at least 5), measured 2026-12-12.
- `python3 tools/study_freshness_check.py studies/git49-throughput-landing-1212.md`
  returned exit 0: `dated=11 oldest=2026-12-11 reference=2026-12-12`
  (measured 2026-12-12).
- `python3 -m pytest -q`: see the row's RESULT line for the measured pass
  count (whole suite, run fresh 2026-12-12; this study-only file adds no code).
- `git status --porcelain` shows this study file as the only addition by this
  row (a pre-existing harness edit to opencode.json was present at row start
  and restored, not committed, measured 2026-12-12).
