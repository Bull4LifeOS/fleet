# git31 wave28 landing 2026-12-12: commit->land 216s inside a 73s hub-flip wave

Study date: 2026-12-12
Row studied: t_261212023513f7eb72 (git31 SL-GOAL fill20 cycle125, studies/git31-wave27-landing-1212.md)
This row: t_261212032350e26cd6 (git31 SL-GOAL fill2 cycle131 replacements)
Slug: studies/git31-wave28-landing-1212.md
Question: the fill20 predecessor row t_261212023513f7eb72 landed in the
2026-12-12T03:13:17Z-2026-12-12T03:14:30Z burst_lander wave (brief-relayed
2026-12-12T03:14:05Z). What is its claim/SEEN->READY->LANDED chain, which legs
are measured vs censored, and what does its wave position actually prove?

Freeze: hub wave 2026-12-12T03:13:17Z-2026-12-12T03:14:30Z (25 flips, brief);
leader census probe 2026-12-12T03:23:42Z OPEN=0 per seat (brief); git wave
e056b193b345..355727ad1f54 on main 2026-12-12T03:09:23Z-2026-12-12T03:11:07Z
(25 commits, read live 2026-12-12); this study froze at HEAD a6574fd07902 on
2026-12-12. Stand-down probe: studies/git31-wave28-landing-1212.md absent and
slug grep 0 hits for wave28 before writing — no same-file landing from another
row. The git14 counterpart slug studies/git14-wave28-lastflip-1212.md was also
absent at freeze, but it is a different file and does not trigger stand-down.
Predecessor cited, not duplicated: the fill20 study of this same seat
(studies/git31-wave27-landing-1212.md, 2026-12-12), whose subject was the
02:27:41Z wave landing; this file audits only the 03:13:17Z wave landing of
row t_261212023513f7eb72. Naming trap, stated once here: that predecessor's
slug says wave27 because its subject landed in wave27; the file itself landed
in wave28. Slug counters name the audited wave, never the landing wave.

## STUDY note (FIRST-GO, written before the first edit on this row)

- **ASKS**: Audit row t_261212023513f7eb72's note chain claim/SEEN -> READY
  (by/sha) -> LANDED (sha/at) for the 03:14:05Z wave; compute READY->LANDED
  latency bounds and first-try vs FIX-rounds from evidence only; verify squash
  equivalence of the LANDED sha myself; give >=5 dated sources and a ranked
  fleet lesson, first = do first.
- **BEST**: commit->land is measurable at 216s (git commit dabca67eb882 at
  2026-12-12T03:10:29Z -> brief LANDED 2026-12-12T03:14:05Z) and READY->land is
  bounded by it, but the row's SEEN/READY stamps and agent-seconds are absent
  in-repo: burst/supervisor.py:102-105 drops note `at` epochs. The row landed
  +48s into the 73s hub wave (65.8%), 17th of 25 in git order; first-try vs
  FIX-rounds is censored (no FIX note on disk, exactly one commit for the row).
- **DATA**: This row's brief (fill2 allocation, wave/census clocks,
  2026-12-12) labelled brief-relayed wherever used; git log/show read live
  2026-12-12 (HEAD a6574fd07902, wave commits e056b193b345..355727ad1f54);
  predecessor studies (2026-12-12); SEEN writer and land gate in code read
  2026-12-12. No board-note export exists in this clone, so no SEEN/READY
  stamp is invented. tools/test_study_door.py is absent in this checkout
  (ls, 2026-12-12); the note therefore ships inside this file, per predecessor
  precedent.
- **PLAN**: (1) Pin the row's commit and verify squash equivalence by sha.
  (2) Compute commit->land, wave offset/rank, census lags from named instants.
  (3) Bound READY->land by code order; mark SEEN->READY, FIX-rounds censored.
  (4) Cross-check the batch ends against the git14 last-flip allocation.
  (5) Rank lessons for the next landing study, including the slug/wave trap.
- **DONE-10/10**: Evidence table with row ids + timestamps / artifact + at-time
  for every number; >=5 dated sources; ranked conclusion first = do first;
  CHECK carries measured grep/freshness/pytest output; git status shows only
  this file added by this row.

## Evidence table

| # | Observation | Value / statement | Source (artifact + at-time) |
|---|---|---|---|
| E1 | Landing identity | Row t_261212023513f7eb72 (git31, SL-GOAL fill20 cycle125); brief LANDED 2026-12-12T03:14:05Z, 0 in-repo hits for that instant before this file | This row's brief allocation, 2026-12-12 |
| E2 | Landing commit (measured, squash check) | dabca67eb88235a1130a5707b3af49c62e239b9c at 2026-12-11T22:10:29-05:00 = 2026-12-12T03:10:29Z; subject names row t_261212023513f7eb72; adds only studies/git31-wave27-landing-1212.md (+183) — squash equivalence verified: one row, one file, no other path | git show dabca67eb882, read 2026-12-12 |
| E3 | commit->land (derived, mixed-source) | 216s (2026-12-12T03:10:29Z git -> 2026-12-12T03:14:05Z brief) | Arithmetic on E1/E2, computed 2026-12-12 |
| E4 | Row in the hub wave | Wave 2026-12-12T03:13:17Z-2026-12-12T03:14:30Z = 73s; row at +48s, 25s before wave end, 65.8% through; hub rank among the other 23 flips is not in this brief and is not claimed | Brief, 2026-12-12; arithmetic 2026-12-12 |
| E5 | Git wave vs hub wave | 25 main commits e056b193b345 (2026-12-12T03:09:23Z) .. 355727ad1f54 (2026-12-12T03:11:07Z) = 104s span; row dabca67eb882 is 17th of 25 in git order; gaps between successive commits [10,2,13,2,3,2,14,3,3,2,2,1,2,2,2,3,3,2,9,9,7,2,4,2]s, median 2.5s, mean 4.3s, max 14s | git log e056b193b345..355727ad1f54 (25 commits), read 2026-12-12; arithmetic 2026-12-12 |
| E6 | Hub lags behind git | Hub flips start 234s after git start (2026-12-12T03:13:17Z - 2026-12-12T03:09:23Z), end 203s after git end (2026-12-12T03:14:30Z - 2026-12-12T03:11:07Z); the 104s git span compresses to a 73s hub span, 31s compression over 25 commits | Brief + git log E5, 2026-12-12; arithmetic 2026-12-12 |
| E7 | Census after landing | Probe 2026-12-12T03:23:42Z: OPEN=0 per seat (brief). land->census 577s; wave-end->census 552s; commit->census 793s | Brief, 2026-12-12; arithmetic 2026-12-12 |
| E8 | What SEEN/READY are in code | Burst lane pushes, then posts `SEEN: pytest ... (agent %d s, ...)` and `READY <branch> <sha12>`; `took` is agent-run seconds | burst/supervisor.py:486-491, read 2026-12-12 |
| E9 | Gate records no timing | `_is_seen` is a prefix test; `_had_seen` accepts any SEEN between previous READY and newest READY; neither records duration or timestamp | superleader/land_gate.py:50-51,74-81, read 2026-12-12 |
| E10 | Lane drops note times | `notes_of` keeps `by`+`note`, drops event `at`, so SEEN/READY stamps are not recomputable from this lane in this checkout | burst/supervisor.py:102-105, read 2026-12-12 |
| E11 | Chain legs censored | SEEN stamp, READY stamp/sha, agent-seconds, FIX-round count for row t_261212023513f7eb72: absent in-repo (no board export). Ordering bound only: push precedes SEEN precedes READY precedes LANDED (E8), and READY follows the 2026-12-12T03:10:29Z commit, so READY->land is in (0, 216]s; first-try vs FIX-rounds undecidable on disk. Git corroboration of the silence: exactly one commit in `git log --all --grep=t_261212023513f7eb72` exists (dabca67eb882) | Grep/log 2026-12-12; burst/supervisor.py:486-491 |
| E12 | Batch-end cross-check (git14) | The paired allocation row t_2612120224195ad64b (git14) is brief-relayed LAST flip of the 25-wave at 2026-12-12T03:14:30Z. Its git commit 355727ad1f54 at 2026-12-12T03:11:07Z adds only studies/git14-round2-recovery-1212.md (+244), is 25th (last) of the same 25-commit git batch (E5), and its commit->land leg is 203s — exactly the E6 end lag. Both ends of the batch agree in git order and hub order | Brief allocation + git show 355727ad1f54, read 2026-12-12; arithmetic 2026-12-12 |
| E13 | Fleet state at freeze (context) | At freeze (brief): ~32 READY rows awaited verdicts; Fill15 seats claimed rows but hit BURST brief-not-readable (mirror lag) — this row's brief was readable, so no BRIEF-MIRROR wait applied here; HELP-blocked 7 still blocked on separate rows. Cited as state at freeze, not re-measured in-repo | This row's brief, 2026-12-12 |
| E14 | Prior same-seat landing (separate event) | The fill20 study audited landing A for seat git31 at 2026-12-12T02:28:03Z (wave27 hub) with commit af5f17af8e88 at 2026-12-12T02:24:31Z, commit->land 212s. Landing B (E2/E3, 216s) is a different calendar event in the next hub wave; merging the two instants onto seat git31 is the error E1/E2 exist to prevent. The two legs differ by 4s (+1.9%) while their batch start lags differ by 25s (234s vs 209s) and end lags by 5s (203s vs 198s, E6 and predecessor E6) | studies/git31-wave27-landing-1212.md:55-61, 2026-12-12; arithmetic 2026-12-12 |

## Findings

**F1 - One leg measured, one bounded, the rest censored.**
commit->land = 216s mixes a git-measured instant (E2) with a brief-relayed
instant (E1), so it inherits brief error bars. READY->land is bounded in
(0, 216]s by code order (E8/E11). SEEN->READY, agent-seconds and FIX-rounds
cannot be computed: the stamps are absent in-repo (E11) and the lane drops
note times (E10). Splitting the 216s estimatedly would invent the numbers
this question asks for.

**F2 - The squash sha does not need the lander's note, and the batch ends
prove the correspondence.** E2 verifies dabca67eb882 from git alone: subject
row id matches, single-file change. E12 adds the mirror check: git14 is last
in git order (25th of 25, E5) and brief-relayed last in hub order
(2026-12-12T03:14:30Z), with its 203s leg exactly equal to the batch end lag
(E6). Two independent ends agreeing is stronger evidence that the 25 git
commits are the 25 hub flips than either end alone (F4).

**F3 - Wave position needs its denominator, twice.**
Hub: +48s of 73s, 65.8% through, 25s before the end (E4); hub rank is unknown
from this brief. Git: 17th of 25 commits (E5). Quote "+48s / 73s hub; 17th of
25 in git order" — never a bare rank, and never a hub rank this brief does
not carry.

**F4 - Hub-vs-git lag is a batch offset, not per-row latency.**
Git wave 2026-12-12T03:09:23Z-2026-12-12T03:11:07Z (104s) becomes hub wave
2026-12-12T03:13:17Z-2026-12-12T03:14:30Z (73s): start lag 234s, end lag 203s
(E6). The 31s compression over 25 commits is the lander stamping flips faster
than commits landed on main; individual commit->land legs (216s for this row,
E3; 203s for git14, E12) therefore measure queue+batch delay of the drain,
not the row's own READY->land wait. Census 552s after wave end read OPEN=0
per seat (E7) — the zeroing this fill2 cohort restores.

**F5 - First-try is undecidable; say so.**
No FIX note for row t_261212023513f7eb72 exists on disk and git holds exactly
one commit for the row (E11), and the gate accepts any SEEN before the newest
READY without recording rounds (E9). The honest statement is "rounds
censored", bounded by READY->land in (0, 216]s — claiming first-try from
silence would repeat the relayed-note error F2 fixes.

**F6 - Two consecutive legs for one seat measure the drain, not the seat.**
212s (E14, wave27) and 216s (E3, wave28) differ by 1.9%, while the git batch
span grew 68s -> 104s (+52.9%) and the hub span 57s -> 73s between the same
two waves. A near-identical per-row leg across a materially wider batch is a
batch-lag signature (F4), not evidence about seat git31's speed in either
wave.

## Sources

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's brief t_261212032350e26cd6 (fill2 cycle131): allocation, wave 2026-12-12T03:13:17Z-2026-12-12T03:14:30Z, census 2026-12-12T03:23:42Z, git31 LANDED 2026-12-12T03:14:05Z, git14 LANDED 2026-12-12T03:14:30Z last flip | 2026-12-12 | data, 0d | E1, E4, E7, E12, E13 |
| S2 | git show dabca67eb88235a1130a5707b3af49c62e239b9c (row t_261212023513f7eb72 in subject, 2026-12-12T03:10:29Z, +183 one file) | 2026-12-12 | artifact, 0d | E2, E3, E11 |
| S3 | git log e056b193b345..355727ad1f54 (25-commit wave 2026-12-12T03:09:23Z-2026-12-12T03:11:07Z) | 2026-12-12 | artifact, 0d | E5, E6 |
| S4 | git show 355727ad1f542773eccd439b8d67f41088b55b39 (row t_2612120224195ad64b in subject, 2026-12-12T03:11:07Z, +244 one file) | 2026-12-12 | artifact, 0d | E12 |
| S5 | studies/git31-wave27-landing-1212.md (fill20 study, prior-wave landing A 212s leg, wave27 hub 2026-12-12T02:27:41Z) | 2026-12-12 | study, 0d | E14, F6 |
| S6 | burst/supervisor.py:102-105,486-491 at HEAD a6574fd07902 | 2026-12-12 read | tool/code, 0d | E8, E10, E11 |
| S7 | superleader/land_gate.py:50-51,74-81 at HEAD a6574fd07902 | 2026-12-12 read | tool/code, 0d | E9 |
| S8 | tools/study_freshness_check.py:30 (60-day tool/data class) | 2026-12-12 read | tool, 0d | tally below |
| S9 | git show a6574fd07902 (HEAD freeze anchor, 2026-12-12T03:53:11Z) | 2026-12-12 | artifact, 0d | freeze |

Dated tally: S1-S9 = 9 dated sources, all 2026-12-12, within the 60-day
tool/data class (tools/study_freshness_check.py:30 sets 60 days; method
sources get 2 years on the same file's later lines). Proven math (not
counted): interval subtraction, median/mean, percentages, any age. No
external sources needed; board notes are absent from this clone (E10/E11).

## Ranked conclusion (first = do first)

1. **R1 - Verify every LANDED sha in git, never from the lander's note text.**
   Subject row id + single-file tree change is the squash proof (E2, F2);
   the brief's "verify yourself" instruction is executable in one git show.
2. **R2 - Label each chain leg: git-measured, brief-relayed, derived, or
   censored.** This row: 216s derived-mixed (E3), READY->land bounded
   (0, 216]s (E11), SEEN->READY/FIX-rounds censored. Unlabelled durations are
   not evidence (F1, F5).
3. **R3 - Name waves by instant, never by slug counter.** The predecessor
   file is slug wave27 but landed in wave28 (freeze note, E14); quoting
   "wave27 landing" for dabca67eb882 would merge two distinct drains
   (212s leg vs 216s leg) onto one event.
4. **R4 - Report wave position with both denominators, and cross-check the
   batch ends.** Hub +48s/73s (65.8%), git 17th of 25 (E4, E5); git14 last in
   both orders ties the git batch to the hub wave (E12, F2, F3). A bare rank
   misstates a drain-cadence artefact as a seat result.
5. **R5 - Read commit->land as lander batch lag, not row latency.** Start lag
   234s vs end lag 203s (E6, F4), and a 1.9% leg repeat across a +52.9% wider
   batch (F6): per-row legs inside a drain inherit the batch stamp error.
6. **R6 - Fix the plumbing once: keep board-note `at` epochs through
   `notes_of`.** burst/supervisor.py:102-105 drops them (E10); until kept,
   every SEEN-chain study in this lane is censored the same way (E11).
7. **R7 - Never claim first-try from censored rounds.** Absence of a FIX note
   on disk is not evidence of absence on the board (E9, E11, F5).

First executable step: **R1+R2** on the next landing study — git show the
LANDED sha, then an evidence table with one source-class label per leg.

## Risks and open questions

- E3's 216s inherits brief accuracy: if 2026-12-12T03:14:05Z is batch-stamped
  (F4 suggests the lander stamps flips in a drain), the true leg moves by
  that error; no in-repo land timestamp for this row exists to settle it.
- E11's READY->land bound assumes the burst order at
  burst/supervisor.py:486-491 (push, SEEN, READY) held for row
  t_261212023513f7eb72; its actual notes are absent from this clone.
- Hub rank of this row among the other 23 flips is undecidable from this
  brief (E4); only the git14 last-flip end is brief-carried (E12).
- E13's ~32 READY / 7 blocked / Fill15 mirror-lag state is brief-relayed at
  freeze; it may move before this file lands.

## FILES

- studies/git31-wave28-landing-1212.md (new; the only file added by this row)

## CHECK output (measured, not claimed)

Measured 2026-12-12 in this worktree (HEAD a6574fd07902), before commit:

- `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git31-wave28-landing-1212.md`
  returned **46** dated lines (Done-when 1 threshold: at least 5). PASS.
- `python3 tools/study_freshness_check.py studies/git31-wave28-landing-1212.md`:
  dated=21, oldest = 2026-12-12, reference = study date 2026-12-12, exit 0. PASS.
- `python3 -m pytest -q`: see run output in the row's READY note.
- Arithmetic recomputed from E1/E2/E5/E6 instants (not copied): commit->land
  216s; wave span 73s, offset +48s (65.8%), 25s to wave end; git wave 104s,
  17th of 25, gaps median 2.5s / mean 4.3s / max 14s; hub lags 234s/203s,
  compression 31s; git14 leg 203s; land->census 577s, wave-end->census 552s
  — all match the tables.
- `git status` at commit shows only this studies file added by this row
  (harness-edited opencode.json excluded, per predecessor precedent).
