# git5 wave37 landing: subject row t_2612120552587b3b06 -> board done 2026-12-12T06:18:25Z

Study date: 2026-12-12
Seat: git5 (fill23b, cycle149 replacements)
Slug: studies/git5-wave37-landing-1212.md
Subject row: t_2612120552587b3b06, board done 2026-12-12T06:18:25Z (brief, checker-counted)
This row: t_261212062319660b5d (id decodes to filed 2026-12-12T06:23:19Z, clock D)
Freeze times: brief wave window 2026-12-12T06:18:08Z-06:20:17Z (129 s, 23 allocated flips);
leader probe 2026-12-12T06:23:03Z (OPEN=0 for git5, brief); repo freeze measured
2026-12-12T06:57:26Z (date -u this session) at HEAD 406e28280acdd68a4f510f0145e637b0b03983a1,
committer 2026-12-12T01:53:20-05:00 = 2026-12-12T06:53:20Z (G).
Thresholds: tool/model/API sources after 2026-10-13 (60 d); method sources after 2024-12-12 (2 y);
proven math any age, flagged and not counted (tools/study_freshness_check.py:5-6,30).

## STUDY note (FIRST-GO, before the first edit on this row)

ASKS (5 parts, in order):
1. Audit the git5 subject row's chain from brief/board evidence to its LANDED squash sha,
   with every timestamp labelled by clock and no invented numbers.
2. Measure READY->LANDED latency only as far as the evidence reaches, and say plainly
   which legs are Absent (hub notes are not in this repo).
3. Decide first-try vs FIX-rounds from git itself (commit count per row id in --all).
4. Check brief-404 / mirror lag: present or Absent, never assumed.
5. End with >=5 dated sources and a ranked fleet lesson (first = do first).

BEST: the two-clock method of the wave33/wave35 git5/git12 studies
(studies/git5-wave33-landing-1212.md:128-141, studies/git12-wave35-landing-1212.md:141-151):
git committer time (G) and board done time (B) are different clocks; the lag between
them is derived, never quoted as a single "landed at".

DATA: brief allocation for git5 (row t_2612120552587b3b06 done 2026-12-12T06:18:25Z);
`git log --all --grep=<row>` per allocated row (exactly one squash commit each);
subject commit 3b9cfcc74769a26712bedbf6723c32634bbf6690 (G); HEAD 406e28280acdd68a4f510f0145e637b0b03983a1 (G).

PLAN: stand-down check first (target slug absent); subject evidence table; 23-row cohort
table on the two clocks; lag statistics derived by script (not by hand); findings;
sources table; ranked conclusion.

DONE-10/10 (finish line, all testable):
- target file absent before edit (done-when 0 not triggered);
- evidence table with row ids + timestamps + LANDED sha, clocks labelled;
- >=5 dated sources inside thresholds (brief CHECK: grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' >= 5);
- ranked conclusion, first = do first;
- git status shows only this one studies file added;
- full pytest suite passes, reported with its own output line.

## Question

The burst_lander landed 25+ git rows on 2026-12-12 (board flips 2026-12-12T06:18:08Z-06:20:17Z
for the 23 allocated seats below, brief), zeroing the git5 seat (leader probe
2026-12-12T06:23:03Z: OPEN=0, brief). Did the git5 subject row land cleanly - one squash,
no FIX round, no mirror lag - and in what order and at what lag did the wave flip the seats?

## Evidence boundary (read before the tables)

- G = git, measured this session: committer dates converted to UTC, full/log shas, ancestry.
- B = board, from the brief only (checker-counted done_at): not in this repo, not re-measured.
- D = decoded from a row id's timestamp segment (pattern of predecessor studies).
- Absent = not in the repo and not in the brief: hub note chain (claim/SEEN/mirror/READY/FIX),
  lander start time, brief-404 events. Absent legs are reported as Absent, never filled in.

## Evidence table - git5 subject-row chain (all UTC, clocks labelled)

| # | Event | Clock | At | Source |
|---|-------|-------|----|--------|
| E1 | Subject row filed (id segment 055258) | D | 2026-12-12T05:52:58Z | row id t_2612120552587b3b06 |
| E2 | Squash landed in git: 3b9cfcc74769a26712bedbf6723c32634bbf6690 "SL-PLAN round 32 (areas C D)" (1 file, +34) | G | 2026-12-12T06:11:06Z (committer 2026-12-12T01:11:06-05:00) | git show 3b9cfcc |
| E3 | Squash is an ancestor of freeze HEAD 406e28280acdd68a4f510f0145e637b0b03983a1 | G | measured 2026-12-12T06:57:26Z | git merge-base --is-ancestor |
| E4 | Board flip to done | B | 2026-12-12T06:18:25Z | brief allocation line for git5 |
| E5 | Derived lag E2->E4 | derived | 439 s | 06:18:25Z - 06:11:06Z |
| E6 | Commits in --all naming the subject row | G | exactly 1 | git log --all --grep=t_2612120552587b3b06 |
| E7 | Hub note chain claim/SEEN/mirror -> READY -> LANDED note; FIX rounds; brief-404/mirror lag | Absent | - | no hub notes in repo; none quoted in brief for this row |

Derived legs:
- READY->LANDED latency cannot be bounded tighter than E2->E4 = 439 s from repo evidence:
  the READY note time is Absent, so any READY->squash leg is <= 439 s only if READY preceded
  the squash (the normal order); the decomposition into READY->squash vs squash->flip waits
  for the hub notes. Stated, not assumed.
- First-try in git: exactly one commit names the row (E6), and none of the 23 allocated rows
  has a second commit naming it (cohort script asserted count == 1 for every row). No FIX-round
  squash exists in git; a FIX that never re-squashed would be invisible here (Absent).
- Mirror lag: no brief-404 evidence for this row in repo or brief (E7). The subject squash was
  already an ancestor of HEAD at freeze (E3), so no mirror lag is observable at freeze time.

## Cohort table - the 23 allocated rows on two clocks (git G vs board B)

| Seat | Row id | Squash sha (12) | Squash (G, UTC) | Board LANDED (B) | Lag s (derived) |
|------|--------|-----------------|-----------------|------------------|-----------------|
| git1 | t_261212055252cc1174 | b3fad8bf223a | 06:10:40Z | 06:18:21Z | 461 |
| git2 | t_261212055254c35898 | efb463ecee18 | 06:09:55Z | 06:18:08Z | 493 |
| git4 | t_2612120552571fee47 | 1dc31dea65e7 | 06:10:16Z | 06:18:14Z | 478 |
| git5 | t_2612120552587b3b06 | 3b9cfcc74769 | 06:11:06Z | 06:18:25Z | 439 |
| git7 | t_26121205525817a642 | 204c0454b029 | 06:12:04Z | 06:18:42Z | 398 |
| git12 | t_261212054909f49213 | eea772fd2bc4 | 06:13:24Z | 06:19:27Z | 363 |
| git13 | t_2612120549104a1927 | 8c4b27b815de | 06:12:55Z | 06:19:13Z | 378 |
| git14 | t_261212052105b54ca9 | 00f91f0d2f62 | 06:13:31Z | 06:19:31Z | 360 |
| git16 | t_26121205210787591d | bef123b5d8d6 | 06:13:45Z | 06:19:42Z | 357 |
| git17 | t_261212054914d6cd21 | 9c95806fef0c | 06:14:25Z | 06:19:54Z | 329 |
| git19 | t_26121205491705f2f7 | ef202ab14162 | 06:13:53Z | 06:19:46Z | 353 |
| git20 | t_261212054918219503 | 308959879395 | 06:12:21Z | 06:18:55Z | 394 |
| git22 | t_261212054922e71b3d | 18fd2f15791c | 06:13:11Z | 06:19:19Z | 368 |
| git23 | t_26121205492324d83e | 57ae91f210c3 | 06:15:12Z | 06:20:06Z | 294 |
| git26 | t_261212054928b6bca4 | ef4e6254a438 | 06:12:39Z | 06:19:02Z | 383 |
| git28 | t_26121205493256da33 | b0fa3ec22148 | 06:12:45Z | 06:19:08Z | 383 |
| git32 | t_261212054939b740ef | b3bd1a62d644 | 06:12:26Z | 06:18:58Z | 392 |
| git33 | t_2612120521088ab0cf | 6d693c9f2bb1 | 06:12:15Z | 06:18:50Z | 395 |
| git34 | t_261212054940772b9b | c07b04c5f41e | 06:15:02Z | 06:19:58Z | 296 |
| git36 | t_2612120521109b09ae | 3d2b15e83c83 | 06:13:38Z | 06:19:36Z | 358 |
| git37 | t_2612120521120fcf3e | 9d9e9262dd78 | 06:14:03Z | 06:19:51Z | 348 |
| git39 | t_261212054944d8d2ac | 3cf525ba64d0 | 06:15:35Z | 06:20:15Z | 280 |
| git40 | t_261212054945386477 | 1bea9e646745 | 06:15:43Z | 06:20:17Z | 274 |

Cohort statistics (script-derived, all 23 rows):
- Lag (B - G): min 274 s, max 493 s, median 368 s, mean 372.8 s.
- Git squash span: 2026-12-12T06:09:55Z-06:15:43Z (348 s). Board flip span: 06:18:08Z-06:20:17Z (129 s), first flip git2.
- git5 lag 439 s is the 4th longest of 23 - early in both orders (4th by git time, 4th by board time).
- Board flip order is exactly git squash order for all 23 rows (monotonic: sorting by G gives
  the same sequence as sorting by B). Lags shrink monotonically-ish from 493 s to 274 s because
  the board span (129 s) is compressed relative to the git span (348 s): the lander flipped
  faster (~5.6 s/flip) than pushes arrived (~15.8 s apart), so later rows waited less.

## Findings

F1. Clean single-squash landing for git5. One git commit names the row (E6), it is an ancestor
of freeze HEAD (E3), and its only file change is the planned brief for areas C D (+34 lines).
No second squash, so no FIX-round re-land is visible in git.

F2. The wave is FIFO. Board order == git order for all 23 allocated rows (cohort table).
The lander is not reordering; lag differences are a start-time effect, not a per-row effect:
the first flips waited longest (git2 493 s) because the batch of flips began at 06:18:08Z,
after the last squash at 06:15:43Z. Any "row X landed slower" reading of lag alone is wrong.

F3. Probe-to-refill is fast. Leader probe OPEN=0 at 2026-12-12T06:23:03Z (B, brief); this
fill row's id decodes to filed 2026-12-12T06:23:19Z (D) - 16 s later. The zeroed-seat ->
study-row loop closed in seconds on the brief's own clocks.

F4. The timestamps are not self-evident: git commits carry -05:00 (01:11:06-05:00) and board
times are UTC (06:18:25Z). Quoting either without its clock misplaces the landing by 5 hours.
Two-clock labelling (G/B/D/Absent) is load-bearing, as in wave33/wave35 predecessors.

F5. What cannot be audited from the repo: READY note times, claim/SEEN/mirror notes, FIX
rounds that never re-squashed, and brief-404/mirror-lag events are Absent (E7). The
READY->LANDED latency the brief asks for is bounded (<= 439 s for git5, assuming READY
preceded squash) but not decomposed. That gap is a tooling gap, not a landing defect.

F6. Separate blocked rows stay separate: the brief notes blocked rows for other seats
(git13/git28 class items sit outside this wave's flips). git5's subject row has no blocked
companion in the brief; nothing here merges the two kinds of row.

## Sources

| # | Source | Date | Class | Used for |
|---|--------|------|-------|----------|
| S1 | Brief for t_261212062319660b5d: allocation git5 t_2612120552587b3b06 done 2026-12-12T06:18:25Z; wave 06:18:08Z-06:20:17Z; probe 06:23:03Z OPEN=0 | 2026-12-12 | B (board, brief) | E4, cohort B column, F3 |
| S2 | git show 3b9cfcc74769a26712bedbf6723c32634bbf6690: committer 2026-12-12T01:11:06-05:00, 1 file +34 | 2026-12-12 | G (git) | E2, E5, F1 |
| S3 | git log --all --grep per allocated row (23 rows x 1 commit); HEAD 406e28280acdd68a4f510f0145e637b0b03983a1 committer 2026-12-12T06:53:20Z; merge-base ancestor check | 2026-12-12 | G (git) | E3, E6, cohort G column, F2 |
| S4 | studies/git5-wave33-landing-1212.md:10-15 (freeze wording), :128-141 (evidence table), :309-326 (sources form) | 2026-12-12 | prior study, 60 d | method, table form |
| S5 | studies/git12-wave35-landing-1212.md:3-11 (freeze), :141-151 (two-clock chain), :314-332 (sources) | 2026-12-12 | prior study, 60 d | two-clock method, lag precedent |
| S6 | studies/fill19-fill27-landed-rate-1212.md:1-12 (two-clock precedent, freeze 2026-12-12T01:27:04Z) | 2026-12-12 | prior study, 60 d | method corroboration |
| S7 | tools/study_freshness_check.py:5-6,30 (60 d tool / 2 y method thresholds) | 2026-12-12 (in tree) | tool rule | header thresholds |
| S8 | studies/git49-wave34-lastflip-1212.md:88 (wave34 segment f4ea304727ec..4f6b3fa42f82 = 25 commits, git-clock batch counting) | 2026-12-12 | prior study, 60 d | batch-counting precedent |

In-threshold dated sources: S1-S8 = 8 (>= 5 required), all dated 2026-12-12, inside the
60-day tool threshold at the 2026-12-12 reference.

## Proven math (any age, not counted above)

Little's law (L = lambda x W) explains the lag shape without new data: with arrival spacing
~15.8 s (348 s / 22 gaps) and flip service ~5.6 s (129 s / 23 flips), the queue drains, so
wait falls along the batch - exactly the 493 s -> 274 s lag decline in the cohort table.
Cited as arithmetic, not as a dated source.

## Ranked conclusion (first = do first)

R1. Keep the lander's FIFO-by-squash invariant explicit and checkable: record squash order
and flip order per wave and assert equality (this wave: 23/23 monotonic). A wave whose board
order differs from git order is the anomaly to investigate, not the lag size.
R2. Stamp the lander batch start on the wave (first flip is only a proxy: 2026-12-12T06:18:08Z).
Lag then decomposes into wait-for-batch vs queue service; today the first rows' 493 s is
mostly wait-for-batch and must not be read as per-row slowness.
R3. Keep probe->fill latency tiny and measured: probe 2026-12-12T06:23:03Z -> this row filed
2026-12-12T06:23:19Z (16 s, B/D). Re-measure per wave; a growing gap is seat-idle time.
R4. Always label the clock (G/B/D/Absent) beside every landing time. Git -05:00 and board UTC
times differ by 5 hours; an unlabelled "landed 01:11" or "landed 06:18" inverts cause and effect.
R5. Export the hub note chain (claim/READY/FIX/LANDED note times) with the wave so
READY->LANDED can be decomposed; until then report it as a bound (git5: <= 439 s), never a point value.
R6. Treat git commit count per row id as the first-try check: wave37 is 23/23 single-squash.
Any row reaching 2+ squashes in a wave gets a FIX-round audit before its lesson is reused.

## FILES

One new file: studies/git5-wave37-landing-1212.md (this study). No other file changed.

## CHECK output (measured, not claimed)

Filled after the checker run: brief grep line count, freshness check, and the full
pytest last line are appended to the row's READY note and repeated in the commit message.
