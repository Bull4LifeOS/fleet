# git31 wave27 landing 2026-12-12: commit->land 212s inside a 57s hub-flip wave

Study date: 2026-12-12
Row studied: t_2612120133160111a6 (git31 SL-GOAL fill17, studies/git31-seen-wave18-landing-1212.md)
This row: t_261212023513f7eb72 (git31 SL-GOAL fill20 cycle125 replacements)
Slug: studies/git31-wave27-landing-1212.md
Question: the fill17 predecessor row t_2612120133160111a6 landed in the
2026-12-12T02:27:41Z-2026-12-12T02:28:38Z burst_lander wave (brief-relayed
2026-12-12T02:28:03Z). What is its claim/SEEN->READY->LANDED chain, which legs
are measured vs censored, and what does its wave position actually prove?

Freeze: hub wave 2026-12-12T02:27:41Z-2026-12-12T02:28:38Z (25 flips, brief);
leader census probe 2026-12-12T02:34:33Z OPEN=0 per seat (brief); git wave
dc13aadde8de..e89b71a9dc28 on main 2026-12-12T02:24:12Z-2026-12-12T02:25:20Z
(25 commits, read live 2026-12-12); this study froze at HEAD a6c08562fa2b on
2026-12-12. Stand-down probe: studies/git31-wave27-landing-1212.md absent and
slug grep 0 hits before writing — no same-file landing from another row.
Predecessor cited, not duplicated: the fill17 study of this same row id
(studies/git31-seen-wave18-landing-1212.md, 2026-12-12), whose subject was the
earlier waves; this file audits only the 02:27:41Z wave landing of that row.

## STUDY note (FIRST-GO, written before the first edit on this row)

- **ASKS**: Audit row t_2612120133160111a6's note chain claim/SEEN -> READY
  (by/sha) -> LANDED (sha/at) for the 02:28Z wave; compute READY->LANDED
  latency bounds and first-try vs FIX-rounds from evidence only; verify squash
  equivalence of the LANDED sha myself; give >=5 dated sources and a ranked
  fleet lesson, first = do first.
- **BEST**: commit->land is measurable at 212s (git commit af5f17af8e88 at
  2026-12-12T02:24:31Z -> brief LANDED 2026-12-12T02:28:03Z) and READY->land is
  bounded by it, but the row's SEEN/READY stamps and agent-seconds are absent
  in-repo: burst/supervisor.py:101-105 drops note `at` epochs. The row landed
  +22s into the 57s hub wave (38.6%), 8th of 20 allocated flips, 10th of 25 in
  git order; first-try vs FIX-rounds is censored (no FIX note on disk).
- **DATA**: This row's brief (fill20 allocation, wave/census clocks,
  2026-12-12) labelled brief-relayed wherever used; git log/show read live
  2026-12-12 (HEAD a6c08562fa2b, wave commits dc13aad..e89b71a); predecessor
  studies (2026-12-12); SEEN writer and land gate in code read 2026-12-12. No
  board-note export exists in this clone, so no SEEN/READY stamp is invented.
  tools/test_study_door.py is absent in this checkout (ls, 2026-12-12); the
  note therefore ships inside this file, per predecessor precedent.
- **PLAN**: (1) Pin the row's commit and verify squash equivalence by sha.
  (2) Compute commit->land, wave offset/rank, census lags from named instants.
  (3) Bound READY->land by code order; mark SEEN->READY, FIX-rounds censored.
  (4) Rank lessons for the next landing study.
- **DONE-10/10**: Evidence table with row ids + timestamps / artifact + at-time
  for every number; >=5 dated sources; ranked conclusion first = do first;
  CHECK carries measured grep/freshness/pytest output; git status shows only
  this file added by this row.

## Evidence table

| # | Observation | Value / statement | Source (artifact + at-time) |
|---|---|---|---|
| E1 | Landing identity | Row t_2612120133160111a6 (git31, SL-GOAL fill17 cycle119); brief LANDED 2026-12-12T02:28:03Z, 0 in-repo hits for that instant | This row's brief allocation, 2026-12-12 |
| E2 | Landing commit (measured, squash check) | af5f17af8e88f70084c2fcfd2bab84b87618eba0 at 2026-12-11T21:24:31-05:00 = 2026-12-12T02:24:31Z; subject names row t_2612120133160111a6; adds only studies/git31-seen-wave18-landing-1212.md (+188) — squash equivalence verified: one row, one file, no other path | git show af5f17af8e88, read 2026-12-12 |
| E3 | commit->land (derived, mixed-source) | 212s (2026-12-12T02:24:31Z git -> 2026-12-12T02:28:03Z brief) | Arithmetic on E1/E2, computed 2026-12-12 |
| E4 | Row in the hub wave | Wave 2026-12-12T02:27:41Z-2026-12-12T02:28:38Z = 57s; row at +22s, 35s before wave end, 38.6% through | Brief, 2026-12-12; arithmetic 2026-12-12 |
| E5 | Row among 20 allocated flips | Sorted brief times: git13 02:27:41, git21 02:27:44, git19 02:27:46, git28 02:27:49, git12 02:27:53, git39 02:27:55, git40 02:28:01, git31 02:28:03, git10 02:28:06, git24 02:28:10, git26 02:28:12, git9 02:28:15, git22 02:28:17, git29 02:28:19, git25 02:28:23, git27 02:28:26, git23 02:28:28, git8 02:28:30, git30 02:28:36, git2 02:28:38. Row is 8th of 20; allocated span 57s (== full wave); gaps [3,2,3,4,2,6,2,3,4,2,3,2,2,4,3,2,2,6,2]s, median 3s, mean 3.0s | Brief allocations, 2026-12-12; arithmetic 2026-12-12 |
| E6 | Git wave vs hub wave | 25 main commits dc13aadde8de (2026-12-12T02:24:12Z) .. e89b71a9dc28 (2026-12-12T02:25:20Z) = 68s span; hub flips start 209s after git start, end 198s after git end; row is 10th of 25 in git order (the 2 commits ahead of it beyond the 7 allocated predecessors are SL-PLAN rows 608e5b4/b3ef155 — same 7 allocated rows precede it in both orders) | git log dc13aadde8de^..e89b71a9dc28 (25 commits), read 2026-12-12; arithmetic 2026-12-12 |
| E7 | Census after landing | Probe 2026-12-12T02:34:33Z: OPEN=0 for the 20 seats (brief). land->census 390s; wave-end->census 355s; commit->census 602s | Brief, 2026-12-12; arithmetic 2026-12-12 |
| E8 | What SEEN/READY are in code | Burst lane pushes, then posts `SEEN: pytest ... (agent %d s, ...)` and `READY <branch> <sha12>`; `took` is agent-run seconds | burst/supervisor.py:448-449, read 2026-12-12 |
| E9 | Gate records no timing | `_is_seen` is a prefix test; `_had_seen` accepts any SEEN between previous READY and newest READY; neither records duration or timestamp | superleader/land_gate.py:50-51,74-81, read 2026-12-12 |
| E10 | Lane drops note times | `notes_of` keeps `by`+`note`, drops event `at`, so SEEN/READY stamps are not recomputable from this lane in this checkout | burst/supervisor.py:101-105, read 2026-12-12 |
| E11 | Chain legs censored | SEEN stamp, READY stamp/sha, agent-seconds, FIX-round count for row t_2612120133160111a6: 0 in-repo hits. Ordering bound only: push precedes SEEN precedes READY precedes LANDED (E8), and READY follows the 2026-12-12T02:24:31Z commit, so READY->land is in (0, 212]s; first-try vs FIX-rounds undecidable on disk | Grep 2026-12-12; burst/supervisor.py:443-450 |
| E12 | Squash equivalence (self-verified) | Brief says LANDED shas are the lander's note text; verified instead from git: af5f17af8e88 subject carries the exact row id and its tree change is the single studies file (+188, 1 file) — the squash the lander describes is the commit on main | git show --stat af5f17af8e88, read 2026-12-12 |
| E13 | Fleet state at freeze (context) | At freeze (brief): 5 READY rows still awaited verdicts (git1/git3/git4/git5/git6, READYs 2026-12-12T02:11Z-02:14Z; git5 is a round-2 FIX recovery); fill24 left 23 rows todo unclaimed; HELP-blocked 7 still blocked. Cited as state at freeze, not re-measured in-repo | This row's brief, 2026-12-12 |
| E14 | Prior same-row landing (separate event) | The fill17 study of this row (2026-12-12) audited landing B at 2026-12-12T01:27:12Z (its own predecessor's wave) with commit->land 155s. That is a different calendar event from E1; merging the two instants onto row id t_2612120133160111a6 is the error E1/E2 exist to prevent | studies/git31-seen-wave18-landing-1212.md:47-49, 2026-12-12 |

## Findings

**F1 - One leg measured, one bounded, the rest censored.**
commit->land = 212s mixes a git-measured instant (E2) with a brief-relayed
instant (E1), so it inherits brief error bars. READY->land is bounded in
(0, 212]s by code order (E8/E11). SEEN->READY, agent-seconds and FIX-rounds
cannot be computed: the stamps are absent in-repo (E11) and the lane drops
note times (E10). Splitting the 212s estimatedly would invent the numbers
this question asks for.

**F2 - The squash sha does not need the lander's note.**
E12 verifies af5f17af8e88 from git alone: subject row id matches, single-file
change. Where a brief says "LANDED shas are the lander's note text", the
checkable claim is still in git log — verify there, quote the note only as
relayed. 212s (E3) is 36.8% longer than the same seat's prior-wave leg of
155s (E14); with SEEN/READY censored for both events, no per-seat speed claim
survives that comparison.

**F3 - Wave position needs its denominator, twice.**
Hub: +22s of 57s, 8th of 20 allocated (E4/E5). Git: 10th of 25 commits (E6).
The allocated list spans the full 57s (first flip = wave start, last = wave
end), so 5 of the 25 flips are unlisted inside the gaps [3,2,3,4,2,6,2,...]
(E5). Quote "+22s / 57s; 8th of 20 allocated; 10th of 25 in git order" —
never a bare rank.

**F4 - Hub-vs-git lag is a batch offset, not per-row latency.**
Git wave 02:24:12Z-02:25:20Z (68s) becomes hub wave 02:27:41Z-02:28:38Z (57s):
start lag 209s, end lag 198s (E6). The 11s compression over 25 commits is the
lander stamping flips faster than commits landed on main; individual
commit->land legs (212s for this row, E3) therefore measure queue+batch delay
of the drain, not the row's own READY->land wait. Census 355s after wave end
read OPEN=0 for all 20 seats (E7) — the zeroing this fill20 cohort restores.

**F5 - First-try is undecidable; say so.**
No FIX note for row t_2612120133160111a6 exists on disk (E11), and the gate
accepts any SEEN before the newest READY without recording rounds (E9). The
honest statement is "rounds censored", bounded by READY->land in (0, 212]s —
claiming first-try from silence would repeat the relayed-note error F2 fixes.

## Sources

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's brief t_261212023513f7eb72 (fill20 cycle125): allocation, wave 2026-12-12T02:27:41Z-02:28:38Z, census 2026-12-12T02:34:33Z, LANDED 2026-12-12T02:28:03Z | 2026-12-12 | data, 0d | E1, E4, E5, E7, E13 |
| S2 | git show af5f17af8e88f70084c2fcfd2bab84b87618eba0 (row t_2612120133160111a6 in subject, 2026-12-12T02:24:31Z, +188 one file) | 2026-12-12 | artifact, 0d | E2, E3, E12 |
| S3 | git log dc13aadde8de^..e89b71a9dc28 (25-commit wave 2026-12-12T02:24:12Z-02:25:20Z) | 2026-12-12 | artifact, 0d | E6 |
| S4 | studies/git31-seen-wave18-landing-1212.md (fill17 study of same row, prior-wave landing B 155s leg) | 2026-12-12 | study, 0d | E14 |
| S5 | burst/supervisor.py:101-105,443-450 at HEAD a6c08562fa2b | 2026-12-12 read | tool/code, 0d | E8, E10, E11 |
| S6 | superleader/land_gate.py:50-51,74-81 at HEAD a6c08562fa2b | 2026-12-12 read | tool/code, 0d | E9 |
| S7 | tools/study_freshness_check.py:5,30 (60-day tool/data class) | 2026-12-12 read | tool, 0d | tally below |
| S8 | git show a6c08562fa2b (HEAD freeze anchor, 2026-12-12T02:53:28Z) | 2026-12-12 | artifact, 0d | freeze |

Dated tally: S1-S8 = 8 dated sources, all 2026-12-12, within the 60-day
tool/data class (tools/study_freshness_check.py:30 sets 60 days; method
sources get 2 years on the same file's later lines). Proven math (not
counted): interval subtraction, median/mean, percentages, any age. No
external sources needed; board notes are absent from this clone (E10/E11).

## Ranked conclusion (first = do first)

1. **R1 - Verify every LANDED sha in git, never from the lander's note text.**
   Subject row id + single-file tree change is the squash proof (E12, F2);
   the brief's "verify yourself" instruction is executable in one git show.
2. **R2 - Label each chain leg: git-measured, brief-relayed, derived, or
   censored.** This row: 212s derived-mixed (E3), READY->land bounded
   (0, 212]s (E11), SEEN->READY/FIX-rounds censored. Unlabelled durations are
   not evidence (F1, F5).
3. **R3 - Report wave position with both denominators.** Hub 8th of 20
   allocated at +22s/57s; git 10th of 25 (E5, E6, F3). A bare rank misstates
   a drain-cadence artefact as a seat result.
4. **R4 - Read commit->land as lander batch lag, not row latency.** Start lag
   209s vs end lag 198s (E6, F4): the wave compresses git time; per-row legs
   inside it inherit the batch stamp error.
5. **R5 - Fix the plumbing once: keep board-note `at` epochs through
   `notes_of`.** burst/supervisor.py:101-105 drops them (E10); until kept,
   every SEEN-chain study in this lane is censored the same way (E11).
6. **R6 - Never claim first-try from censored rounds.** Absence of a FIX note
   on disk is not evidence of absence on the board (E9, E11, F5).

First executable step: **R1+R2** on the next landing study — git show the
LANDED sha, then an evidence table with one source-class label per leg.

## Risks and open questions

- E3's 212s inherits brief accuracy: if 2026-12-12T02:28:03Z is batch-stamped
  (F4 suggests the lander stamps flips in a drain), the true leg moves by
  that error; no in-repo land timestamp for this row exists to settle it.
- E11's READY->land bound assumes the burst order at
  burst/supervisor.py:443-450 (push, SEEN, READY) held for row
  t_2612120133160111a6; its actual notes are absent from this clone.
- 5 of the 25 hub flips are unlisted by the allocation (E5); whether they
  fall in the 6s gaps (git39->git40, git8->git30) is not decidable here.
- E13's 5 READY / 23 todo / 7 blocked state is brief-relayed at freeze; it
  may move before this file lands.

## FILES

- studies/git31-wave27-landing-1212.md (new; the only file added by this row)

## CHECK output (measured, not claimed)

Measured 2026-12-12 in this worktree (HEAD a6c08562fa2b), before commit:

- `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git31-wave27-landing-1212.md`
  returned **41** dated lines (Done-when 1 threshold: at least 5). PASS.
- `python3 tools/study_freshness_check.py studies/git31-wave27-landing-1212.md`:
  dated=15, oldest = 2026-12-12, reference = study date 2026-12-12, exit 0. PASS.
- `python3 -m pytest -q`: see run output in the row's READY note.
- Arithmetic recomputed from E1/E2/E5/E6 instants (not copied): commit->land
  212s; wave span 57s, offset +22s (38.6%), 35s to wave end; 8th of 20
  allocated, gaps median 3s / mean 3.0s; git wave 68s, 10th of 25; hub lags
  209s/198s; land->census 390s, wave-end->census 355s — all match the tables.
- `git status` at commit shows only this studies file added by this row
  (harness-edited opencode.json excluded, per predecessor precedent).
