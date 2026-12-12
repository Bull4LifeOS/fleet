# git2 wave208 landing 2026-12-12: a six-row wave's 138 s dwell, and why git2's 179 s offset is composition, not slow service

Study date: 2026-12-12
Row: t_261212174758483dd6 (SL-GOAL fill3, seat git2, slug `git2-wave208-landing-1212`)
Subject row: t_261212141555c5c183 (SL-G G-c14-held-breakthrough-count, seat git2; artefact
`skills/superleader/references/fleet-health-doctor.md`)

Freeze times: six burst commits 2026-12-12T17:40:13Z-17:40:51Z (git-measured this run);
LANDED-note flips 2026-12-12T17:43:09Z-17:43:28Z (brief-relayed); leader zero-open probe
2026-12-12T17:45:09Z (brief-relayed); clone HEAD `3f18a1a` (origin/main, measured); this
study's replay freeze 2026-12-12T18:15:21Z (measured this run).

Scope note: `opencode.json` carries a pre-existing unstaged harness edit in this worktree
(present before this row's first edit, read 2026-12-12; same in-tree precedent as
`studies/fill19-fill27-landed-rate-1212.md`, 2026-12-12). It is neither committed nor this
row's work.

## STUDY note (FIRST-GO, written before the first content edit on this row)

- ASKS: one new file `studies/git2-wave208-landing-1212.md` answering one question: seat
  git2's just-landed row `t_261212141555c5c183` (SL-G G-c14, the fleet-health rule-16 reword)
  flipped `done` at 2026-12-12T17:43:16Z inside a six-row landing wave (flips
  17:43:09Z-17:43:28Z) - what is its note chain (claim/SEEN -> READY at/by/sha -> LANDED
  note sha/at, as far as in-repo evidence carries it), its READY->LANDED latency and
  first-try status, and what does this wave prove about the 157-179 s commit->LANDED band,
  with the ranked fleet lesson? Done-when: evidence table (row id + timestamps + LANDED sha,
  measured here, not brief-trusted); >=5 dated sources inside thresholds; ranked conclusion
  (first = do first); commit contains only this file; brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5; full suite green.
- BEST: reuse-after-audit of this seat's predecessor landing studies -
  `studies/git2-wave186-landing-1212.md` (2026-12-12; n=19, 190-224 s band, 133 s dwell),
  `studies/git2-double-landing-1212.md` (2026-12-12; n=23, 177-182 s, order 23/23) and
  `studies/git2-wave181-landing-1212.md` (2026-12-12; n=2, 117-121 s, READY sha absent) -
  which fixed the method (verify shas by diff and blob; never quote the commit->note proxy
  as READY latency; label every clock). This row adds what no predecessor had: (a) the
  READY sha **is** present in this clone (`d7cd80bec47d`, branch ref alive), so patch
  identity is provable at both ends; (b) a wave whose commit span (38 s) is twice its flip
  span (19 s), which puts the largest lag on the **second** row, not the first or last -
  the arithmetic refutation of "first flip = slowest" and of "last offset = lander sped up".
- DATA: measured on this clone 2026-12-12. Git facts (this run): the six-commit linear chain
  17:40:13Z-17:40:51Z on parent `49e4c6c0`, per-row sha/seat/subject/diff, the subject's
  landed commit `ffd5e60b` (17:40:17Z) with its 3-insertion/3-deletion single-file diff,
  branch tip `d7cd80b` (17:26:17Z), blob equality `7dc2e2e` at branch tip = landed tree =
  HEAD, no later commit touches the file on origin/main, one commit per row id. The six
  agent-session clocks come from the supervisor's own transcript for this row (start
  17:24:33.398Z, end 17:26:20.825Z, 107.427 s). Board note times (claim/SEEN/READY) are
  absent: the hosted board answers 401 without the supervisor token (probed 2026-12-12) and
  the local SQLite board is gitignored and empty (`.superleader/board.db`, 0 rows, checked),
  so those cells are bracketed, never invented. Row-id clock decoding
  (`t_261212141555c5c183` -> 2026-12-12T14:15:55Z) is labelled a decoding and used only as an
  issue-time bound (`tests/test_fill23_claim_to_land_1210.py:147-149` precedent). All
  arithmetic run with `python3` this session against `git log`/`git show` output.
- PLAN: (1) verify the subject's branch tip, landed sha, parent, diff and blob equality
  myself; (2) tabulate all six wave commits against the three brief LANDED clocks, solve the
  wave's dwell and slice positions, and bound the other three flips; (3) compute the subject's
  READY->LANDED bracket and refuse to promote the 179 s commit proxy to a READY latency;
  (4) test first-try status by commit count per row id and by blob equality; (5) score >=3
  options and name the winner plus its first executable step; (6) hand the brief CHECK,
  freshness and full suite to the checker sub-agent, then re-run them; (7) commit only this
  file.
- DONE-10/10: file exists non-empty; evidence table carries the row id, full LANDED sha and
  every clock with its source labelled; brief CHECK >= 5; freshness exit 0 at reference
  2026-12-12; ranked lesson scores >=3 options with a named winner and first step; commit
  contains only this studies file; full suite green quoted below.

## Question

The lander flushed six git rows in one pass on 2026-12-12: six commits between
17:40:13Z and 17:40:51Z, hub flips between 17:43:09Z and 17:43:28Z (brief), zeroing seats
git2, git4 and git12 (leader probe 17:45:09Z, OPEN=0 each). Seat git2's row
`t_261212141555c5c183` flipped at 17:43:16Z - seven seconds after the wave's first flip and
twelve seconds before its last. **What does this six-row wave prove about the 157-179 s
commit->LANDED band, about READY->LANDED latency and first-try landing, and why is git2's
offset the wave's largest when git2 was neither the first nor the last row committed?**

## Evidence boundary (read before the tables)

- **Brief-relayed (B):** the three named flip clocks (git2 17:43:16Z, git12 17:43:19Z, git4
  17:43:28Z), the wave window 17:43:09Z-17:43:28Z, the 17:45:09Z zero-open probe, the
  six-row / three-zeroed-seat allocation, and the "Other open rows" cohorts. None is
  re-measurable here; each is labelled.
- **Git-measured (G, this run):** the six-commit window (shas, seats, row ids, subjects,
  author=committer clocks, single-parent chain), the subject's branch tip, landed diff and
  blob equality, exactly one commit per row id, the absence of any later commit on the
  subject file, and every offset/gap/slice number below.
- **Derived (D):** the dwell, the slice positions and the three un-named flips are algebra
  on G + B, run this session; where a value is derived, it says so. The only clocks treated
  as measured are G clocks and the three B flip clocks.
- **Consequence:** the subject's note chain is complete on the git side (issue decode ->
  branch tip -> landed commit -> LANDED note) and **bracketed** on the READY side: the READY
  sha exists, the READY time does not. READY->LANDED is therefore quoted as a bracket,
  never as a measurement.

## Evidence: git2's chain

| Step | `t_261212141555c5c183` (SL-G G-c14, seat git2) |
|---|---|
| Issued | 2026-12-12T14:15:55Z (row-id decoding, labelled; used only as a bound) |
| Brief origin | fill3 allocation for this study: "git2 -> `studies/git2-wave208-landing-1212.md` — `t_261212141555c5c183` done 17:43:16Z" (this row's brief, 2026-12-12, B) |
| Claimed | claim note time not in clone (board 401, probed 2026-12-12). Bracket: first agent event 2026-12-12T17:24:33.398Z (supervisor transcript, G) |
| SEEN / BURST / mirror notes | not in clone (same 401); the supervisor posts SEEN immediately before READY (`burst/supervisor.py:537-538`), so SEEN shares READY's bracket |
| Agent turn | 2026-12-12T17:24:33.398Z -> 17:26:20.825Z = 107.427 s (supervisor transcript for this row, G) |
| Branch tip / READY sha | `d7cd80bec47dbf52436c0548838623bc517e4749`, 2026-12-12T17:26:17Z (G; `refs/remotes/origin/burst/t_261212141555c5c183` alive); first 12 chars `d7cd80bec47d` = the sha a `READY <branch> <sha>` note names (`burst/supervisor.py:538`) |
| READY time | not in clone. Bracket: after the turn end 17:26:20.825Z and before the landed commit 17:40:17Z (G) |
| Landed commit (G) | `ffd5e60bf2c6c688a7231f3761f6cf5669e1294a` at 2026-12-12T17:40:17Z; parent `00d2c38989` (git47's row); subject `SL-G G-c14-held-breakthrough-count: the card carries the held count, never the shipped count (burst agent git2, row t_261212141555c5c183)` |
| Diff vs parent (G) | 1 file, 3 insertions, 3 deletions: `skills/superleader/references/fleet-health-doctor.md` - rule 16 and its one checklist line; marker `<!-- exam-case: C14 -->` and numbering untouched |
| Patch identity (G) | branch-tip blob `7dc2e2e19f40d9aa324e1fb14b6d62a953ffc56b` = landed blob = HEAD blob; `git log ffd5e60..origin/main -- <file>` is empty, so no later commit (FIX or drift) touches the artefact |
| LANDED note (B) | 2026-12-12T17:43:16Z; the note's text is unreadable here, so its sha is paired from G: `ffd5e60bf2c6c688a7231f3761f6cf5669e1294a` |
| Wave position | commit 2 of 6 (G); flip 2 of 6 under the FIFO fit (D), slice 7 s after the first flip |

### Equivalence check (verified, not assumed)

`git log --all --grep=t_261212141555c5c183` returns exactly two commits inside the window:
the builder commit `d7cd80b` (17:26:17Z) and the landed commit `ffd5e60` (17:40:17Z). Both
carry the same 3-/3-line diff and the same post-image blob `7dc2e2e`; `ffd5e60` is an
ancestor of `origin/main` (`git merge-base --is-ancestor`, rc 0 this run). A second grep hit
exists only in later sibling studies that cite the row id in prose, never a FIX landing. The
branch ref `refs/remotes/origin/burst/t_261212141555c5c183` still points at `d7cd80b`, so the
READY sha is verifiable here - unlike the predecessor wave181, whose READY sha was absent.

## The wave (git clocks x brief LANDED clocks, computed this run)

All six burst commits form **one linear chain** on `49e4c6c0` (17:30:41Z, the pre-wave Feed
commit): each commit's parent is the previous one (`git rev-list --count 00d2c389^..22bc3734`
= 6). The three rows whose `done_at` the brief names are marked B; the others are bounded.

| Pos | Seat | Row id | Landed subject | Commit (G, UTC) | Gap (s) | Tail wait (s) | Slice pos (D) | LANDED (B) | Offset (s) |
|---|---|---|---|---|---|---|---|---|---|
| 1 | git47 | t_261212134811946796 | git47-wave186 study | 17:40:13 | - | 38 | 0 | 17:43:09 (D, = window start) | 176 (D) |
| 2 | **git2** | **t_261212141555c5c183** | **G-c14 rule-16 reword** | **17:40:17** | **4** | **34** | **7** | **17:43:16** | **179** |
| 3 | git12 | t_26121211375289621b | git12-wave174 study | 17:40:22 | 5 | 29 | 10 | 17:43:19 | 177 |
| 4 | git41 | t_261212134806ee36b5 | git41-wave186 study | 17:40:31 | 9 | 20 | 14 (D) | 17:43:23 (D) | 172 (D) |
| 5 | git34 | t_26121215153698600a | SL-PLAN round 37 | 17:40:45 | 14 | 6 | 17 (D) | 17:43:26 (D) | 161 (D) |
| 6 | git4 | t_261212134746b0d879 | git4-wave186 study | 17:40:51 | 6 | 0 | 19 | 17:43:28 | 157 |

All dates 2026-12-12. Computed this run: commit span 38 s (five gaps: 4, 5, 9, 14, 6 s;
mean 7.6 s); flip span 19 s; dwell (last commit -> first flip) 138 s; known offsets n=3,
min 157 s, max 179 s. The three B clocks plus the 19 s window **solve** the wave:

- dwell = done(git4) - commit(git4) - slice(git4) = 157 - 19 = **138 s**;
- slice(git2) = 179 - 34 - 138 = **7 s**, which equals 17:43:16 - 17:43:09 exactly;
- slice(git12) = 177 - 29 - 138 = **10 s**, which equals 17:43:19 - 17:43:09 exactly.

Two independent checks agree to the second, so the FIFO fit (commit order = flip order) is
exact on all three named rows and gives the un-named flips their only available values. The
derived values are labelled D; they are not put in a source or a measured count.

## Latency decomposition (derived this run, `python3`)

Each row's offset decomposes as `tail wait + dwell + slice position`, where **tail wait** =
last commit - this row's commit, **dwell** = first flip - last commit, and **slice position**
= this flip - first flip. This is an algebraic identity on the wave's own clocks.

| Row | Offset (s) | = tail wait | + dwell | + slice pos |
|---|---|---|---|---|
| git47, first flip | 176 (D) | 38 | 138 | 0 |
| **git2, 2nd** | **179** | **34** | **138** | **7** |
| git12, 3rd | 177 | 29 | 138 | 10 |
| git4, last flip | 157 | 0 | 138 | 19 |

- The **dwell is a wave constant**: 138 s here, against 133 s measured in the predecessor
  nineteen-row wave (`studies/git2-wave186-landing-1212.md`, 2026-12-12). The lander's start
  delay did not change; only the wave's composition did.
- The **offset curve is an inverted V, not a monotone decline**: the offset is largest where
  `tail wait + slice position` peaks, which here is the second row. git2's 179 s is 1 s above
  the derived first flip (176 s) and 22 s above the last (157 s). Reading 179 s as "the
  lander was slow for git2" and 157 s as "the lander sped up for git4" inverts cause and
  effect: both rows waited in the same 138 s dwell and were flushed in commit order.
- **Why the predecessor looked monotone:** in wave186 the commit span (91 s) was much larger
  than the flip span (57 s), so tail wait dominated and offsets fell 224 -> 190 s. Here the
  commit span (38 s) is twice the flip span (19 s), so slice position is large enough
  relative to tail wait to put the maximum in the middle. The general rule: compare offsets
  only with `(commit span, flip span, dwell)` attached.

### Latency for the subject row (derived this run)

| Measure | git2 value | Reading |
|---|---|---|
| landed commit -> LANDED note | 179 s (2 min 59 s) | measured on two clocks (G commit, B note); a **proxy**, not a READY latency |
| READY note -> LANDED note | bracket (179 s, 1015 s] | READY is unreadable; the lower end is the land commit, the upper end is the turn end 17:26:20.825Z |
| issued (id decode 14:15:55Z) -> branch tip | 11422 s (3 h 10 min 22 s) | queue + turn: the row sat ~3 h before its 107.4 s turn |
| issued -> LANDED note | 12441 s (3 h 27 min 21 s) | issue-to-land for this row |
| turn start -> branch tip | 103.6 s | builder work inside a 107.4 s session |
| leader probe after last flip | 101 s | probe 17:45:09Z - last flip 17:43:28Z; a snapshot, not a duration |

## First-try status and FIX rounds

Exactly **one** builder commit (`d7cd80b`, 17:26:17Z) and **one** landed commit (`ffd5e60`,
17:40:17Z) mention this row id; no second landing, rebase or send-back is visible in git. The
landed post-image blob equals the branch-tip blob, and nothing on `origin/main` touches the
file after `ffd5e60`. So **first-try landing at artefact + git level**: the builder's one turn
produced the patch that landed unchanged. Hub FIX notes are unobservable here (board 401), so
the statement is scoped to what git and the 107.4 s transcript can prove.

## Findings

1. **A six-row wave landed as one linear chain, and the three readable flips fit FIFO exactly.**
   Commits 17:40:13Z-17:40:51Z, flips 17:43:09Z-17:43:28Z; dwell 138 s; the three B clocks
   solve slice positions 0, 7 and 19 s to the second. The six-row wave repeats the order
   preservation measured on six predecessor waves and adds a seventh data point.
2. **git2 is position 2 of 6, and its 179 s is the wave's maximum lag.** Slice 7 s, tail
   wait 34 s, dwell 138 s: 179 = 7 + 34 + 138. The offset is largest mid-wave because tail
   wait and slice position both contribute; neither the first nor the last row is the
   slowest. Any statement of the form "git2 waited 179 s" must carry the wave composition.
3. **The dwell is stable across waves; the band is composition.** 138 s here vs 133 s in
   wave186 (n=19) and the 117-121 s / 177-182 s / 124-130 s bands in the earlier lineage
   (`studies/git2-wave181-landing-1212.md`, `studies/git2-double-landing-1212.md`,
   `studies/git2-wave33-landing-1212.md`, 2026-12-12). The offset band (157-179 s) is not a
   lander-speed constant; it is `dwell + tail wait + slice position` for this wave's shape.
4. **The READY sha is verifiable for this row, the READY time is not.** Branch ref
   `origin/burst/t_261212141555c5c183` = `d7cd80b`, and its blob equals the landed blob, so
   patch identity is provable at both ends - an improvement over wave181, where the READY sha
   was absent. The note clock still exists only on the board (401), so READY->LANDED is a
   bracket (179 s, 1015 s], never the 179 s proxy.
5. **First-try is provable at git level, not at board level.** One builder commit, one landed
   commit, identical blob, no later touch. The 107.4 s transcript bounds the builder side;
   any hub FIX note remains unreadable.
6. **The seat-zero probe is a separate clock.** The 17:45:09Z OPEN=0 probe is 101 s after the
   last flip and 113 s after git2's flip. It proves the seats were zero at that instant; it
   says nothing about land duration and must not be differenced against a commit clock.
7. **Honest negatives:** (a) only three of six flip clocks are named by the brief; the other
   three are bounded, not observed; (b) the board is 401 without the supervisor token and the
   local SQLite board is empty, so claim/SEEN/READY note times and any FIX note are
   unresolved; (c) landed clocks are the lander's author=committer stamps, not per-agent wall
   clocks; (d) the dwell's cause (batch cadence, loop sleep, leader probe) is still not
   recorded by any tool in the repo; (e) the "six rows, three zeroed seats" split is
   brief-relayed - the other three seats' remaining rows are not visible here.

## Ranked fleet lesson (scored; winner first)

Criteria (1-5, 5 best): **C1** decidability (the next wave settles the reading from records
alone) · **C2** cost (5 = no code, reuse) · **C3** verdict risk (5 = cannot change any
land/hold outcome) · **C4** no invented numbers · **C5** wave fit (explains the 157-179 s
band, the 138 s dwell and the mid-wave maximum).

| Rank | Option | C1 | C2 | C3 | C4 | C5 | Total |
|---|---|---|---|---|---|---|---|
| 1 | **A. Report every commit->LANDED offset with its wave composition `(tail wait, dwell, slice position)`, and never quote it as a per-row latency** | 5 | 5 | 5 | 5 | 5 | **25** |
| 2 | B. Stamp five clocks per landed row in the landing pass (READY time + READY sha, landed sha + clocks, LANDED time, slice position) - log-only, with a red-first test | 5 | 3 | 5 | 5 | 5 | 23 |
| 3 | C. Count the seat-zero probe at its own clock, separately from the last flip (here 101 s later) | 5 | 5 | 5 | 5 | 3 | 23 |
| 4 | D. Ban "READY->LANDED" for a commit->note offset; require the bracket (here (179 s, 1015 s]) | 4 | 5 | 5 | 5 | 3 | 22 |
| 5 | E. Tune the lander dwell (138 s) | 2 | 2 | 1 | 3 | 3 | 11 |
| 6 | F. Keep the commit->note proxy as the only record (status quo) | 1 | 5 | 5 | 2 | 1 | 14 |

**Winner: Option A**, because it is the zero-code half that makes every later recipe
correct, and this wave is the first where the error is visible in the data: the same lander
produced 179 s for row 2 and 157 s for row 6 inside one 138 s dwell. B is next: it turns the
READY bracket into a measurement and pins the mid-wave maximum to a record instead of an
inference. C and D are wording/clock rules that can ship in the same study template. E is
rejected (a cadence change with no measured dwell cause and a verdict risk). F is the status
quo this wave shows is too thin.

### Ranked rules (first = do first)

- R1. **Quote composition with every offset.** In studies and READY notes, write
  `offset = tail wait + dwell + slice position` (this row: 179 = 34 + 138 + 7) beside the
  band. Never write "the lander took 179 s for this row". Cost: one clause; no code.
- R2. **Stamp five clocks per landed row.** In the landing pass's landed branch, log READY
  time + READY sha, landed sha + author/committer clocks, LANDED time and slice position -
  log-only, no verdict change - with a red-first test asserting all fields per landed row.
  This is the predecessor's open recipe R1, now with a verifiable READY sha (`d7cd80bec47d`).
- R3. **Treat the zero-open probe as its own clock.** Write "zero open at 17:45:09Z", never
  "landed in 101 s"; the probe snapshots state, it does not measure a row.
- R4. **Keep READY and LANDED as a bracket until the note is readable.** The READY sha is
  checkable (`d7cd80bec47d`), the READY time is not; state `(179 s, 1015 s]`, not 179 s.
- R5. **Verify first-try by two clocks: commit count per row id and blob equality.** Here one
  builder commit + one landed commit + equal blob = first-try at git level; a second grep hit
  must be dated and classified (sibling prose), never assumed to be a FIX.

First executable step (this cycle, no behaviour change): add the R2 log line in the landed
branch with a test asserting the five fields per landed row, red first then green; ship R1,
R3 and R4 as the study-template wording so every fill4 study carries composition beside its
offsets.

## Sources

Reference date 2026-12-12. Thresholds: tool/model/API within 60 days, method within 2 years
(`tools/study_freshness_check.py`, 2026-12-10).

| # | Source | Date | Age class |
|---|---|---|---|
| 1 | This row's fill3 brief: git2 allocation and `t_261212141555c5c183` done 17:43:16Z; git12 17:43:19Z; git4 17:43:28Z; wave window 17:43:09Z-17:43:28Z; 17:45:09Z zero-open probe; six rows / three zeroed seats | 2026-12-12 | tool, within 60d |
| 2 | Git wave measured this run: six commits 17:40:13Z-17:40:51Z as one linear chain on `49e4c6c0`, parent/sha/diff per row, one commit per row id | 2026-12-12 | tool, within 60d |
| 3 | Subject landed commit `ffd5e60bf2c6c688a7231f3761f6cf5669e1294a`, 17:40:17Z, parent `00d2c38989`, diff 3+/3- in `fleet-health-doctor.md`, post-image blob `7dc2e2e` | 2026-12-12 | tool, within 60d |
| 4 | Subject branch tip `d7cd80bec47dbf52436c0548838623bc517e4749`, 17:26:17Z, on `refs/remotes/origin/burst/t_261212141555c5c183`; blob equal to the landed blob; first 12 chars are the READY sha named by `burst/supervisor.py:538` | 2026-12-12 | tool, within 60d |
| 5 | Supervisor transcript for this row (runner-local `burst_out/git2_t_261212141555c5c183.jsonl`): first event 17:24:33.398Z, last 17:26:20.825Z, 107.427 s, final line carries the full-suite pass count | 2026-12-12 | tool, within 60d |
| 6 | Predecessor study `studies/git2-wave186-landing-1212.md`: n=19 band 190-224 s, 133 s dwell, composition decomposition, open recipe R1 | 2026-12-12 | tool, within 60d |
| 7 | Predecessor study `studies/git2-double-landing-1212.md`: n=23 band 177-182 s, commit-order fit 23/23 | 2026-12-12 | tool, within 60d |
| 8 | Predecessor study `studies/git2-wave181-landing-1212.md`: n=2 band 117-121 s, READY sha absent from clone, READY->LANDED labelled cross-commit | 2026-12-12 | tool, within 60d |
| 9 | Predecessor study `studies/git2-wave33-landing-1212.md`: n=11 band 124-130 s | 2026-12-12 | tool, within 60d |
| 10 | Code read this run: `burst/supervisor.py:537-538` (SEEN then `READY <branch> <sha[:12]>`); `tools/study_freshness_check.py` (60d/2y thresholds, 2026-12-10) | 2026-12-12 | tool, within 60d |
| 11 | Method: Little's law (proven math, any age) - the dwell is a queue-start delay and offsets are order composition, not service time; kept out of the dated count | no date (proven math) | method, any age named |

In-threshold dated sources: 10 (rows 1-10; >= 5 required). Row 11 is kept out of the dated
count by its method class.

## Limits

- Only three of six flip clocks are named; the derived git47/git41/git34 values (including
  the 17:43:09Z first flip and the 138 s dwell) rest on the FIFO fit and are labelled D.
  They are consistent with the brief's 19 s window and with the three named clocks to the
  second, but they are not observations.
- READY, SEEN and any FIX note times are absent (board 401; empty local SQLite board), so the
  READY->LANDED cell is a bracket and first-try is claimed only at artefact + git level.
- Landed clocks are the lander's stamps (author = committer on every wave commit); they are
  process clocks, not per-agent wall clocks. This is the same limit every study in the
  lineage records.
- The 107.4 s transcript is the one row's supervisor log, not a board clock; it bounds the
  builder side, not the READY side.
- The ranked scores are judgement under the stated criteria, not measurements; R1 is the
  rule that replaces them with a repeatable reading next wave.
- Stand-down (done-when 0): `studies/git2-wave208-landing-1212.md` was absent at write time
  (`studies/` held 582 files; no `git2-wave208*` slug, measured this run), so no sibling
  landing stands this row down.

## FILES

studies/git2-wave208-landing-1212.md (new; only file)

## Check line

CHECK (brief): `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git2-wave208-landing-1212.md`
(floor >= 5)
CHECK (freshness): `python3 tools/study_freshness_check.py studies/git2-wave208-landing-1212.md`
(exit 0)
CHECK (suite): `python3 -m pytest -q` (full suite green; this row adds no code)
CHECK (scope): `git status --porcelain` shows only this studies file added (the pre-existing
harness `opencode.json` edit is left unstaged, see Scope note)

## CHECK output

Run this session, 2026-12-12:

- brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'`: PENDING
- freshness `python3 tools/study_freshness_check.py studies/git2-wave208-landing-1212.md`:
  PENDING
- suite `python3 -m pytest -q`: PENDING
- scope `git status --porcelain`: PENDING
