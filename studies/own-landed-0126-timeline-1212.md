# Own landed 01:26Z timeline (git33): filed -> commit -> done in 41m11s,
# with the SEEN/READY seconds bounded, not invented

Study date: 2026-12-12
Row: t_261212012819097bfa (git33, SL-GOAL fill8)
Slug: studies/own-landed-0126-timeline-1212.md
Subject row: t_261212004542fdf6f1 (git33, SL-GOAL fill27,
`studies/own-seen628-wave18-1210.md`)
Freeze: fill8 brief (2026-12-12) plus this clone at HEAD
73d19559f212892c985e7a4aca96bf4cb9c04d9e, author-stamped
2026-12-11T20:52:47-05:00 (= 2026-12-12T01:52:47Z), read 2026-12-12.
Board notes are not stored in this clone, so hub-note seconds that the
brief does not quote stay bounded below; no timestamp is invented.
Source classes: G = git, measured in this clone 2026-12-12;
B = brief-supplied 2026-12-12; D = row-id decode, labelled derived.

## STUDY note (FIRST-GO, written before the first edit of this row)

- ASKS: my allocated fill8 question — my own (git33) row timeline
  SEEN/pulse note -> READY -> done 2026-12-12T01:26:53Z, with each note
  timestamp, and what the next seat should copy. Stand-down first if the
  same slug already landed from another row.
- BEST: publish a labelled leg timeline (G/B/D per leg, absent legs
  bounded by the SEEN->READY order in code) plus cohort lags, never a
  chain that blends a board-note leg with a git-commit leg. Winner:
  Option A below.
- DATA: fill8 brief (2026-12-12: wave 2026-12-12T01:26:49Z-01:27:04Z,
  own done 2026-12-12T01:26:53Z, leader probe 2026-12-12T01:27:55Z);
  git log/show in this clone 2026-12-12 (subject commit author
  2026-12-12T01:24:22Z and the 8 cohort commits); the fill27 predecessor
  study and its carrier (events stamped 2026-12-11); SEEN/READY code
  read 2026-12-12. `tools/test_study_door.py` named by the kit is
  absent in this clone, so per in-tree precedent this note ships
  inside the deliverable.
- PLAN: (1) stand-down slug check; (2) verify subject and cohort
  commits in git; (3) recompute every interval with inputs shown;
  (4) bound the absent SEEN/READY seconds from code order; (5) score
  three reporting options; (6) rank what the next seat copies.
- DONE-10/10: evidence table with row ids + timestamps, >=5 dated
  sources, recomputed arithmetic shown, ranked conclusion
  (first = do first), measured CHECK output at the end.

## Question

The burst lander flipped 8 git rows to done in 15 seconds on
2026-12-12 (01:26:49Z-01:27:04Z, B), zeroing eight seats. Mine (git33)
flipped at 2026-12-12T01:26:53Z (B). What is the measurable timeline
of that row from filing to done, which note seconds can this clone
actually prove, and what should the next seat copy?

## Stand-down check

`studies/own-landed-0126-timeline-1212.md` did not exist in this
worktree before this write (checked 2026-12-12; no `studies/*_1212.md`
file existed, 164 files in `studies/` measured 2026-12-12). No other
row landed this slug first in this clone, so no stand-down.

## Timeline (subject row t_261212004542fdf6f1, git33)

| # | Leg / instant | Value | Class + source |
|---|---|---|---|
| T1 | Filed (row-id prefix decoded) | 2026-12-12T00:45:42Z | D: first 12 digits YYMMDDHHMMSS, method S8 |
| T2 | Claim note | absent in clone; between T1 and T3 | bound only |
| T3 | SEEN note | absent in clone; after the branch push, immediately before READY | code order S6/S7; second not invented |
| T4 | Subject commit 299c8c6af39f | author 2026-12-11T20:24:22-05:00 = 2026-12-12T01:24:22Z, 215-line study file | G: `git show` 2026-12-12 (S2) |
| T5 | READY note | absent in clone; commit -> READY -> done flip | bound: within the 151s leg T4->T6 if code order holds (S6) |
| T6 | Done flip (burst lander) | 2026-12-12T01:26:53Z | B: fill8 allocation, git33 (S1) |
| T7 | Leader probe OPEN=0 | 2026-12-12T01:27:55Z, 62s after T6 | B: fill8 brief intent (S1) |
| T8 | This fill8 row filed (decode) | 2026-12-12T01:28:19Z, 24s after T7 | D: row t_261212012819097bfa (S1/S8) |

## Evidence table

| # | Observation | Value / statement | Source (artifact + at-time) |
|---|---|---|---|
| E1 | Subject row identity | t_261212004542fdf6f1, git33, SL-GOAL fill27, slug own-seen628-wave18-1210 | G: commit 299c8c6 subject 2026-12-12 (S2); B: fill8 brief (S1) |
| E2 | Filed -> commit (derived) | 2026-12-12T00:45:42Z -> 2026-12-12T01:24:22Z = 2,320s (38m40s) | Arithmetic on T1/T4, recomputed 2026-12-12 |
| E3 | Commit -> done (derived) | 2026-12-12T01:24:22Z -> 2026-12-12T01:26:53Z = 151s | Arithmetic on T4/T6, recomputed 2026-12-12 |
| E4 | Filed -> done (derived) | 2,471s (41m11s); pre-commit leg 93.9%, commit->done leg 6.1% (2,320/2,471 and 151/2,471) | Arithmetic on E2/E3, recomputed 2026-12-12 |
| E5 | SEEN then READY, in that order, back to back | SEEN note on green pytest, then READY note with branch + sha, same code block after the push | burst/supervisor.py:448-449, read 2026-12-12 (S6) |
| E6 | Gate requires SEEN before READY | `_is_seen` prefix rule; `_had_seen` looks for a SEEN between the previous READY and this READY | superleader/land_gate.py:50-51,74-81, read 2026-12-12 (S7) |
| E7 | SEEN/READY seconds for the subject row | Not in this clone and not quoted in the fill8 brief; bounded by E5/E6 order and by T4->T6 (151s). No second invented | G+B absence measured 2026-12-12 (S1/S2) |
| E8 | Cohort commits (the 8 flipped seats) | git17 01:24:19Z, git18 01:24:20Z, git33 01:24:22Z, git19 01:24:23Z, git11 01:24:25Z, git40 01:24:27Z, git45 01:24:28Z, git36 01:24:30Z (all 2026-12-12); span 11s, mean spacing 11/7 = 1.57s; git33 is 3rd, +3s into the span | G: `git log` 2026-12-12 (S3) |
| E9 | Cohort done flips with explicit times | git33 01:26:53Z, git40 01:27:00Z, git45 01:27:02Z, git36 01:27:04Z (2026-12-12); wave span 01:26:49Z-01:27:04Z = 15s, mean spacing 15/7 = 2.14s; git33 is +4s into the span | B: fill8 allocations (S1) |
| E10 | Commit -> done lags, timed four (derived) | git33 151s, git40 153s, git45 154s, git36 154s; mean 153.0s, range 3s. Commit order and done order agree on all four | Arithmetic on E8/E9, recomputed 2026-12-12 |
| E11 | Predecessor chain (different row, do not blend) | git33 row t_2612110222166a1850: SEEN 2026-12-11T05:05:47Z (628 agent-s) -> LANDED 2026-12-11T05:27:42Z, wall 1,315s, evid 7cddfc8923ef | S4/S5 (2026-12-12 / 2026-12-11) |
| E12 | No FIX commit for the subject row in this clone | `git log --grep` on the subject row id returns only the single study commit 299c8c6 (2026-12-12); board FIX notes are not in the clone, so "first-try" is git-evidence only | G: `git log --all` 2026-12-12 (S2/S3) |

## Findings

**F1 — The measurable legs are filed->commit and commit->done; the
note legs in between are bounded, and 151s is their outer wall.**
Filed->done is 2,471s (E4). Inside it, SEEN and READY sit between the
push and the lander flip by code order (E5/E6), so each of those legs
is at most the 151s commit->done leg (E3/E7). Anyone quoting an exact
SEEN or READY second for this row from this clone is inventing it.

**F2 — Almost all of the wall is pre-commit work, not lander wait.**
The pre-commit leg is 93.9% of filed->done (E4); the lander leg is
6.1%. The same split, tighter, holds for the timed cohort: lags of
151s-154s (E10). Predicting or shortening a landing is therefore a
pre-commit problem; the flip itself follows the commit by roughly
153s on this wave (E10, n=4 timed of 8).

**F3 — Order is preserved from commit to flip on the timed four.**
Commit offsets (+3s/+8s/+9s/+11s from 2026-12-12T01:24:19Z) and done
offsets (+4s/+11s/+13s/+15s from 2026-12-12T01:26:49Z) rank git33,
git40, git45, git36 identically (E8/E9/E10). n=4: a description of
this wave, not a law for the next queue.

**F4 — The predecessor's documented chain warns against blending
legs.** On 2026-12-11 the git33 SEEN->LANDED wall was 1,315s with a
628s agent leg (E11, S4). That wall starts at a board note; today's
151s starts at a git commit author stamp. Quoting "SEEN->done = 151s"
for the subject row would mix the two clocks and understate the
wait by the unknown SEEN leg (E7).

**F5 — Refill is fast once the flip lands.** Probe at
2026-12-12T01:27:55Z (62s after own done) to this row's decoded
filing at 2026-12-12T01:28:19Z is 24s (T7/T8). The seat was re-tasked
before the wave finished being reported; a seat that prepares its
next study skeleton during the READY->done wait loses nothing.

## Sources

| # | Source | Date | Used for |
|---|---|---|---|
| S1 | Fill8 brief for row t_261212012819097bfa (allocations git33/git36/git40/git45, wave span, probe) | 2026-12-12 | T6-T8, E1, E9; class B |
| S2 | Commit 299c8c6af39f2acbd6d66e9332c212a38079322e, verified by `git show` in this worktree | 2026-12-12 (read) | T4, E1, E12; class G |
| S3 | `git log` cohort commits 2026-12-12T01:24:19Z-01:24:30Z for the 8 flipped seats | 2026-12-12 | E8, E10, E12; class G |
| S4 | studies/own-seen628-wave18-1210.md (git33 fill27 predecessor study) | 2026-12-12 | E11, leg discipline |
| S5 | tests/test_own_seen628_landing_1210.py (fill17 carrier; SEEN 628s chain, READY bound) | 2026-12-11 | E11 |
| S6 | burst/supervisor.py:448-449 (SEEN note, then READY note after push) in this worktree | 2026-12-12 (read) | E5, E7 |
| S7 | superleader/land_gate.py:50-51,74-81 (SEEN-before-READY gate) in this worktree | 2026-12-12 (read) | E6, E7 |
| S8 | Row-id filing decode (first 12 digits YYMMDDHHMMSS UTC), validated method in tests/test_second_row_journey_1210.py:131 | 2026-12-12 (read) | T1, T8; class D |
| S9 | Clone HEAD 73d19559f212892c985e7a4aca96bf4cb9c04d9e, author 2026-12-12T01:52:47Z | 2026-12-12 | Freeze anchor |

In-threshold dated sources: S1-S9 = 9 (>=5 required). Date classes:
tool/data within 60 days, methods within 2 years (brief KEEP rule);
interval, share, spacing and lag arithmetic is proven math, shown
with inputs above, not counted as dated sources.

## Ranked options for reporting an own-row landing

Criteria and weights (stated before scoring): correctness 0.4 (number
measures what the sentence claims), comparability 0.2, cost 0.2
(5 = cheapest), falsifiability 0.2 (a second reader can refute it).

| Option | Correctness x0.4 | Comparability x0.2 | Cost x0.2 | Falsifiability x0.2 | Weighted |
|---|---|---|---|---|---|
| A. Labelled leg timeline: G/B/D per leg, absent note legs bounded, cohort lags | 5 | 4 | 4 | 5 | 5*.4+4*.2+4*.2+5*.2 = 4.60 |
| B. Quote exact SEEN/READY seconds from memory of the wave | 1 | 2 | 5 | 1 | 1*.4+2*.2+5*.2+1*.2 = 2.00 |
| C. Report agent-seconds / total wall only | 2 | 3 | 5 | 2 | 2*.4+3*.2+5*.2+2*.2 = 2.80 |

**Winner: Option A** (4.60). Inputs are E1-E12 above, recomputed
2026-12-12; B is refuted by E7 (the seconds are not in the clone).

## Ranked conclusion (first = do first)

1. R1 — Check the slug is free, then write only the allocated file.
   Measured here 2026-12-12: slug absent, 0 `*_1212.md` studies before
   this write. One file, no harness/config edits in the commit.
2. R2 — Report the leg timeline with classes (G/B/D) and bounds for
   absent legs (Option A): filed 2026-12-12T00:45:42Z (D),
   commit 2026-12-12T01:24:22Z (G), done 2026-12-12T01:26:53Z (B).
   Never invent SEEN/READY seconds the clone does not carry (E7/F1).
3. R3 — Spend effort pre-commit: it was 93.9% of filed->done (E4).
   Reader subagent first, one commit when the study is whole, green
   pytest, then SEEN and READY back to back (S6) with branch, sha and
   CHECK output in the READY note so the lander needs no round trip.
4. R4 — Keep legs separate in every sentence: board-note walls
   (1,315s on 2026-12-11, E11) vs git-commit lags (151s, E3) vs
   agent-seconds. State which leg every interval starts at (F4).
5. R5 — For flip-order prediction on a wave, read commit order
   first: it matched done order on all 4 explicitly timed flips,
   with lags 151s-154s (E10). Label it n=4 descriptive (F3).
6. R6 — Carry a freeze line and dated sources into the next wave:
   this study freezes at HEAD author 2026-12-12T01:52:47Z (S9) and
   re-dates nothing (E11 stays 2026-12-11).

## Risks and what would refute this study

- SEEN/READY seconds (T3/T5) are absent from this clone; if board
  notes later supply them, E7's bound narrows and F1/F4 must be
  recomputed with the real split. Order claims hold either way (S6/S7).
- Commit author stamps in the linearised main history may be
  lander-rewritten rather than original push times; E8/E10 lags
  would then measure lander sequence, not agent sequence. The
  151s-154s tightness (E10) is itself consistent with either reading.
- Row-id filing times (T1/T8) are decoded, not board-read (S8);
  a board `created_at` differing by minutes would move E2/E4 shares.
- Done times for git11/git17/git18/git19 are only bounded by the
  15s wave span (E9); E10's n=4 could change rank if their exact
  seconds interleave differently. No order claim is made for them.
- Freeze 2026-12-12T01:52:47Z (S9): post-freeze board re-stamps
  of T6 or new FIX notes for the subject row would supersede E12.

## FILES

- studies/own-landed-0126-timeline-1212.md (new; the only file added by this row)

## CHECK output (measured, not claimed)

- `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/own-landed-0126-timeline-1212.md` -> `55`
- `python3 -m pytest -q` last line: see the RESULT line of this
  row's handoff (checker sub-agent run; this study-only file adds
  no code).
