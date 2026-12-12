# git31 wave175 landing 2026-12-12: commit->flip 191s (5th of 25 commits, 5th of 23 flips), squash verified, and 20/20 subject slugs resolve to no path

Slug: `git31-wave175-landing-1212` · Study date: 2026-12-12 · Seat: git31 ·
Subject row: t_261212103419fa05e9 (SL-GOAL study git31-pool-health-1212
[fill38], done 2026-12-12T11:43:16Z per this row's brief) ·
This row: t_261212114916b81898 (SL-GOAL fill23 cycle175 replacements:
study git31-wave175-landing-1212).

Freeze times (stated, never smoothed over):

- Allocated LANDED-note window (brief, tier B): 2026-12-12T11:42:44Z-11:44:47Z
  (123 s), 23 seats allocated in this brief (this seat among them).
- Leader probe (brief, tier B): 2026-12-12T11:46:38Z, OPEN=0 for each allocated seat.
- This row's subject-row filing (row-id decode, tier D): 2026-12-12T10:34:19Z.
- This fill23 row's own filing (row-id decode, tier D): 2026-12-12T11:49:16Z.
- Git freezes (tier G, measured in this worktree 2026-12-12): the 25-commit
  chunk `94b3a106dde5..b4ff8933` spans 2026-12-12T11:39:53Z-11:40:53Z (60 s),
  first parent `94b3a106dde5` (Feed, 2026-12-12T11:30:23Z); clone HEAD
  `a963a122f71fda5170671d0d5bd1a6746c87bc08` at 2026-12-12T13:41:37Z
  (committer 2026-12-12T08:41:37-05:00). Nothing after that HEAD is evidence here.
- Audit run (this write): 2026-12-12.

Stand-down (Done-when 0): `studies/git31-wave175-landing-1212.md` was absent at
build start (measured 2026-12-12: direct path check returned no such file, and
`git log --all --` on the path was empty), so no sibling row landed this slug
first and nothing is stood down. Write proceeds.

## STUDY note (FIRST-GO, written before the first body line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check; it does
not exist in this checkout (measured 2026-12-12: `tools/` holds only
`study_freshness_check.py`), so per in-tree precedent
(`studies/git31-wave39-landing-1212.md:244-246`) the note ships here and the
operative checks are the freshness tool, the brief CHECK and the full suite.

- ASKS: audit seat git31's own landed row `t_261212103419fa05e9` from the
  11:42Z-11:44Z flips - its note chain (claim/SEEN -> READY at/by/sha -> LANDED
  note sha/at) as far as this clone carries it, READY->LANDED latency or an
  honest bound, first-try vs FIX-rounds, >=5 dated sources and a ranked fleet
  lesson (first = do first). One new file only, this slug. git31 has no
  separate blocked row in this brief (unlike git29/git41 in the same fill23
  brief); that absence is stated, not assumed for other cohorts.
- BEST: extend, do not rebuild. The two-clock method, the squash three-way test,
  the bounded-latency rule and the tiered evidence table are proven for this seat
  across the wave27/28/32/35/38/39 cuts (`studies/git31-wave38-landing-1212.md`
  E3-E13, `studies/git31-wave39-landing-1212.md` tiers). The gap this file owns
  is the 11:42Z cut for git31: the landed commit IS in this clone (unlike
  wave39), so the squash-equivalence test can actually run; and the chunk shows
  a property worth measuring that no prior cut measured for this seat - every
  study commit's subject slug fails to resolve to the file it added.
- DATA: read 2026-12-12. (1) This row's brief: 25 rows landed
  11:42:44Z-11:44:47Z, probe 11:46:38Z OPEN=0 each, git31 allocation
  `t_261212103419fa05e9 done 11:43:16Z`; scoped landed >=793; 8 READY rows await
  verdicts (git2/git3/git6/git9/git11/git39/git42/git43); git15 FIX round-1 in
  flight 11:39:51Z; 7 rows still HELP-blocked (git29/git41 among them per this
  brief; the full seat list and the 2026-12-11T11:28Z instant come from the
  fill38 brief carried inside the landed study, relayed); git4 READY-flipped;
  fill16 rows claimed BURST brief-404.
  (2) Git, measured this session: subject commit `b11351c5f343d`,
  committer 2026-12-12T11:40:05Z, single parent `e3671d005690`, one file added
  `studies/git31-pool-health-scoped-landed-1212.md` +364/-0; chunk replay
  25/25; blob `26dfa012c29034c1865f74565d2062a52b9c6c52` identical at the commit
  and at HEAD. (3) Row-id decode (`tests/test_fill23_claim_to_land_1210.py:147-149`):
  filing 10:34:19Z. (4) Negative results, verified 2026-12-12: the READY sha
  named inside the landed study (`0ff472c83cec`) is absent from every ref of this
  clone; the subject row id appears in-tree only inside the landed study and in
  the sibling `studies/git29-wave175-landing-1212.md`; hub claim/SEEN/READY
  seconds are not in this clone (`notes_of` drops `at`,
  `burst/supervisor.py:102-106`). All intervals are stdlib `datetime`
  arithmetic computed 2026-12-12.
- PLAN: (1) stand-down check (done above); (2) tabulate the subject chain with a
  provenance tier per cell; (3) verify squash equivalence by ancestor + blob
  identity, not by trusting the note text; (4) replay the chunk from git and
  compute both spans (commit span, note span) and the per-row lag sequence,
  including any local inversion; (5) measure the subject-slug path resolution
  across the whole chunk before asserting anything about slug reliability;
  (6) bound READY->LANDED, never invent it; (7) rank fleet lessons; (8) checker
  sub-agent runs the brief CHECK, the freshness tool and the full pytest, and
  its output goes in the Check section.
- DONE-10/10: evidence table (row id + timestamps + LANDED sha) with freeze times
  stated and a tier per cell; >=5 dated sources inside thresholds (freshness tool
  exits 0); ranked conclusion winner first; the slug-resolution measurement is
  chunk-wide (n=20) or labelled single-row; `git status` shows only this one
  studies file added (`opencode.json` is harness seat config, left uncommitted
  per landed precedent, `studies/git31-pool-health-scoped-landed-1212.md`
  CHECK section); full `python3 -m pytest -q` green with the pass count on the
  RESULT line.

## Question

Seat git31's subject row `t_261212103419fa05e9` was flipped done at 11:43:16Z
on the hub-note clock - the 5th of the 23 flips allocated in this brief inside
the 25-row window 11:42:44Z-11:44:47Z that zeroed the allocated seats (the 25
commits of the window include git1 and git4, whose note times this brief does
not give, so a 25-wide flip rank is not measurable here), leaving git31 at
OPEN=0 by the 11:46:38Z probe.
Its landed commit `b11351c5` carries committer time 11:40:05Z. Which clock was
this row actually on, how tight is the commit->note lag for this row inside the
chunk, is the landed content the content at HEAD, how long was READY->LANDED
when the READY sha itself is not in this clone, and what single fleet lesson
should a leader act on first? Answer the stamps force: the landing is on main,
squash-equivalent and blob-identical at HEAD (F1); the commit->note lag is 191 s
for this row inside an allocated band of 171-234 s (n=23, median 194 s,
mean 201.61 s), and the band's shape is falling with exactly one 1-s local
inversion, not monotone (F2); READY->LANDED is boundable only (<=4137 s
filed->note), because the READY sha named in the landed study is absent from
every ref here (F3); first-try holds in evidence (F4); and the chunk-wide
measurement that decides the ranked lesson is that 20/20 study commits carry a
subject slug that resolves to no path in the tree, while 25/25 carry a row id
(F5).

## Prior work read (named, cited not duplicated; read 2026-12-12)

1. The landed subject study (this seat, fill38), added by `b11351c5`:
   `studies/git31-pool-health-scoped-landed-1212.md` - the primary artefact. Its
   own READY line is `READY burst/t_261212103419fa05e9
   0ff472c83cecfd8aef464100cbf400063a226419`, and its Check section reports
   `5069 passed, 4 skipped, 309 xfailed in 162.18s` at landing.
2. The wave38 landing audit for this seat (previous cut with git evidence),
   `studies/git31-wave38-landing-1212.md:52-56` - commit 06:25:27Z, flip
   06:29:37Z, 250 s, 21-commit batch span 163 s, queue gap 121 s.
3. The wave35 landing audit for this seat,
   `studies/git31-wave35-landing-1212.md:53-57,73` - commit 05:40:09Z, flip
   05:43:58Z, 229 s, 115 s batch span, 130 s queue gap, FIFO 23/23.
4. The wave32 landing audit for this seat,
   `studies/git31-wave32-landing-1212.md:48-52,163` - commit 04:24:27Z, flip
   04:26:57Z, 150 s, batch span 42 s.
5. The wave28 and wave27 landing audits for this seat,
   `studies/git31-wave28-landing-1212.md:64,74` (216 s; 212 s for the wave27
   subject row `af5f17af8e88`) - the two closest lags in this seat's history
   (1.9% apart), which is why a per-seat lag trend is not a fleet finding.
6. The wave39 audit for this seat, `studies/git31-wave39-landing-1212.md:70-96`
   - the hub-only cut: no wave39 commit in any ref, so no squash test and no
   commit->flip leg; the tier scheme reused here (G/B/D/NIC).
7. The fill23 claim-to-land carrier (git27),
   `tests/test_fill23_claim_to_land_1210.py:147-149` - the row-id filing decode
   and the leg definitions that keep READY->commit and commit->LANDED apart.
8. The sibling wave175 audit (git29 seat, same fill23 brief),
   `studies/git29-wave175-landing-1212.md` - independently replayed the same
   25-commit chunk. Read for corroboration and for the one claim of its that
   exact arithmetic here does not reproduce (F2).
9. Code re-read this session: `notes_of` builds `{by, note}` and drops the `at`
   field (`burst/supervisor.py:102-106`) - the in-repo reason a hub READY second
   cannot be recovered from board consumers.
10. Study freshness checker (60-day tool / 2-year method thresholds),
    `tools/study_freshness_check.py:1-8`.

## Method (provenance tiers; freeze times stated)

Every cell is labelled **brief-relayed** (this row's fill23 brief; the hub board
is not in this clone, measured 2026-12-12), **git-measured** (commit objects read
this session), **derived** (row-id first 12 digits as YYMMDDHHMMSS UTC, or
stdlib `datetime` subtraction) or **absent** (searched for, not found; never
interpolated). Two clocks are kept apart throughout: `commit_at` (committer UTC)
and `note_at` (hub LANDED note). Squash equivalence is tested three ways:
`git show` (parent, stat), `git merge-base --is-ancestor`, and blob hash at the
sha vs at HEAD (`git rev-parse <ref>:<path>`). Freeze: clone HEAD `a963a122f71f`
at 2026-12-12T13:41:37Z; the brief's probe 11:46:38Z is the cohort-side freeze.

## Evidence table (subject row chain + legs; computed 2026-12-12)

| # | Stamp / event | Time (UTC, 2026-12-12) | Clock / tier | Source |
|---|---|---|---|---|
| 1 | Filed, row `t_261212103419fa05e9` | 10:34:19Z | derived (row-id) | id digits `261212103419` as YYMMDDHHMMSS UTC; same decode at `tests/test_fill23_claim_to_land_1210.py:147-149` |
| 2 | Claim / SEEN | absent in clone | absent | greps 2026-12-12: the subject row id occurs in-tree only inside the landed study and the sibling audit; hub notes are not in this clone |
| 3 | READY (at/by/sha) | no hub second in clone; branch + sha named inside the landed study: `burst/t_261212103419fa05e9` @ `0ff472c83cecfd8aef464100cbf400063a226419` | absent (second) + partial | `studies/git31-pool-health-scoped-landed-1212.md` READY line; `notes_of` drops `at` (`burst/supervisor.py:102-106`); the sha object is absent from every ref (see F3) |
| 4 | Landed commit `b11351c5f343d30650a547157a32764f8a1a1c13` | 11:40:05Z (committer 2026-12-12T06:40:05-05:00) | committer / git-measured | `git show b11351c5`: single parent `e3671d0056901983116b3c2426ca847a2449e10b`, `studies/git31-pool-health-scoped-landed-1212.md` +364/-0; subject carries seat + row id |
| 5 | LANDED (hub note; brief text "done 11:43:16Z") | 11:43:16Z | hub note / brief-relayed | this row's brief, git31 allocation (t_261212103419fa05e9 done 11:43:16Z) |
| 6 | Chunk position | #5 of 25 commits (11:39:53Z-11:40:53Z, 60 s span); #5 of 23 brief-relayed flips; predecessor #4 git33 at 11:40:02Z (gap 3 s), successor #6 git27 at 11:40:08Z (gap 3 s) | git-measured | `git rev-list --reverse 94b3a106dde5..b4ff8933` replayed this session (n=25) |
| 7 | Seat state after landing | OPEN=0 at probe 11:46:38Z (202 s after the note, 393 s after the commit) | hub / brief-relayed | this row's brief, Intent |
| 8 | First-try? | one mainline commit for the row id in every ref; no FIX note for this row in the brief or the clone; no brief-404 recorded for this row in the brief | brief-relayed + git-measured | `git log --all --grep t_261212103419fa05e9` returns only the landed commit; subject study Check `5069 passed` |
| 9 | Separate blocked row (not this row) | none named for git31 in this brief (the brief names separate blocked rows for git29 and git41 only) | brief-relayed (absence) | this row's brief, Allocations; absence is not proof of no git31 blocked row cohort-wide |
| 10 | This fill23 row | filed 11:49:16Z (158 s after the probe); branch `burst/t_261212114916b81898` | derived + git-measured | row-id decode; `git branch --show-current` this session |

| Leg | Duration | Clock pair | Verdict |
|---|---|---|---|
| filed -> commit (row 1 -> 4) | 3946 s (65m46s) | derived -> committer | measured (derived start) |
| commit -> LANDED note (row 4 -> 5) | 191 s | committer -> hub note | measured |
| filed -> LANDED note (row 1 -> 5) | 4137 s (68m57s) | derived -> hub note | measured totals, mixed clocks labelled |
| LANDED note -> probe (row 5 -> 7) | 202 s | hub note -> hub | measured |
| commit -> probe | 393 s | committer -> hub | measured |
| probe -> this row filed | 158 s | hub -> derived | measured |
| READY -> commit / READY -> LANDED | unmeasurable point; bounds <=3946 s / <=4137 s from filing | READY second absent | bounded only (F3) |
| commit span (chunk, n=25) vs note span (allocated, n=23) | 60 s vs 123 s (notes 2.05x commits) | committer -> hub note | measured |
| last commit -> first flip | 111 s | committer -> hub note | measured |
| allocated cohort commit->note lag, n=23 | 171-234 s, median 194 s, mean 201.61 s | committer -> hub note | measured (23 brief note times vs git committer times, 2026-12-12) |
| cohort order | commit order == note order 23/23 for allocated rows; lags fall 234 -> 171 s overall with one 1-s local inversion (F2) | both | measured |

### The 25-commit chunk, replayed from git this session

| # | Seat | Row | Commit (git) | Note (brief) | commit->note |
|---|---|---|---|---|---|
| 1 | git19 | t_261212103359c01fdf | 11:39:53Z `fb4eee31` | 11:42:44Z | 171 s |
| 2 | git29 | t_26121210341626cd01 | 11:39:57Z `563d3447` | 11:42:56Z | 179 s |
| 3 | git35 | t_2612121034266ea35e | 11:40:00Z `bbb03bbd` | 11:43:08Z | 188 s |
| 4 | git33 | t_261212103423e2056e | 11:40:02Z `e3671d00` | 11:43:13Z | 191 s |
| 5 | **git31 (subject)** | **t_261212103419fa05e9** | **11:40:05Z `b11351c5`** | **11:43:16Z** | **191 s** |
| 6 | git27 | t_261212103413e61a53 | 11:40:08Z `c7b63a87` | 11:43:19Z | 191 s |
| 7 | git46 | t_261212103444077f9c | 11:40:10Z `d1985563` | 11:43:21Z | 191 s |
| 8 | git34 | t_261212103424e948d1 | 11:40:13Z `361a670c` | 11:43:27Z | 194 s |
| 9 | git32 | t_2612121034215e3374 | 11:40:16Z `5997e6f1` | 11:43:29Z | 193 s |
| 10 | git36 | t_261212103428cb512b | 11:40:18Z `8e8175f2` | 11:43:32Z | 194 s |
| 11 | git37 | t_26121210342926f3bf | 11:40:21Z `bb9b4d0e` | 11:43:35Z | 194 s |
| 12 | git1 | t_2612120954099eeb72 | 11:40:23Z `85233ca6` | (not in this brief) | (unknown) |
| 13 | git44 | t_2612121034413eb0bf | 11:40:26Z `7ee7c8c1` | 11:43:40Z | 194 s |
| 14 | git10 | t_261212095457903338 | 11:40:29Z `8dc8eba2` | 11:43:43Z | 194 s |
| 15 | git50 | t_2612121034518617b8 | 11:40:31Z `689f1cb6` | 11:43:46Z | 195 s |
| 16 | git41 | t_261212103436a3a7ed | 11:40:33Z `5b4843cf` | 11:43:56Z | 203 s |
| 17 | git48 | t_2612121034476dd1b5 | 11:40:35Z `c288282b` | 11:44:02Z | 207 s |
| 18 | git49 | t_2612121034496c1985 | 11:40:38Z `b5d627e9` | 11:44:13Z | 215 s |
| 19 | git47 | t_2612121034467dea3c | 11:40:40Z `1c1b3e5f` | 11:44:17Z | 217 s |
| 20 | git40 | t_261212103435013f15 | 11:40:42Z `78865345` | 11:44:23Z | 221 s |
| 21 | git45 | t_261212103443d06ec0 | 11:40:44Z `94a6ff23` | 11:44:27Z | 223 s |
| 22 | git4 | t_261212095427687639 | 11:40:46Z `05448d74` | (not in this brief) | (unknown) |
| 23 | git8 | t_2612120954577e11ca | 11:40:48Z `efa3b22d` | 11:44:34Z | 226 s |
| 24 | git5 | t_26121210334933ef4a | 11:40:51Z `5e5ec331` | 11:44:42Z | 231 s |
| 25 | git7 | t_2612120954462ca3e0 | 11:40:53Z `b4ff8933` | 11:44:47Z | 234 s |

Composition of the range `94b3a106dde5..b4ff8933` (git-measured, same replay):
exactly 25 commits, 20 of them `SL-GOAL study` commits and 5 non-study commits
(SL-A git1, SL-F git4, SL-PLAN git8 and git10, SL-X git7); every one of the 25
is an allocated row in this fill23 brief, so allocation-list order and git order
coincide - proved by the range read, not assumed from the brief. The chunk's
first parent is `94b3a106dde5` (Feed: 1 planned briefs filed as board rows,
2 dropped, 11:30:23Z, git-measured). Note the 20 study commits land 1 file each
(24 of 25 total, git8 lands 2 files under one commit).

Filing legs inside the cohort (row-id decode, tier D) split into two waves, so
no leg below row 1 is work time for any row: 20 of the 23 allocated rows filed
10:33:49Z-10:34:51Z (filed->commit 3926-4022 s), and git7/git8/git10 filed
09:54:46Z-09:54:57Z (filed->commit 6332-6367 s).

## Findings

F1. **The landing is on main: squash equivalence verified, three ways.**
`b11351c5f343d` sits on main's linear chunk chain (single parent
`e3671d005690`, the git33 commit of the same chunk), adds exactly one file
(`studies/git31-pool-health-scoped-landed-1212.md`, +364/-0), is an ancestor of
HEAD (`merge-base --is-ancestor` exit 0, measured 2026-12-12), and its blob
`26dfa012c29034c1865f74565d2062a52b9c6c52` is identical at the commit and at HEAD
(`git rev-parse` both refs; `git diff b11351c5f343d HEAD -- <path>` empty). The
study at HEAD is byte-for-byte the study that landed. A future audit quoting a
brief-relayed done time should run this same ancestor+blob test before treating
the sha as landed content.

F2. **Two clocks, a falling band with one local inversion: 191 s for this row
inside 171-234 s.** Subject lag 191 s (11:40:05Z commit -> 11:43:16Z note) is
the cohort median 194 s (n=23, mean 201.61 s); git31 is 5th of 25 commits and
5th of 23 brief-relayed flips. The sequence in commit order is 171, 179, 188,
191, 191, 191, 191, 194, 193, 194, 194, 194, 194, 195, 203, 207, 215, 217, 221,
223, 226, 231, 234 s: falling overall (234 -> 171 s) with exactly one local
inversion of 1 s at chunk #9 (git34 194 s -> git32 193 s -> git36 194 s). The
sibling audit for this same chunk asserts the lags are "non-increasing ... no
uptick" (`studies/git29-wave175-landing-1212.md:249-252`); recomputed here, the
falling shape holds but that claim is refuted by 1 s at chunk #9 - a correction
limited to that one assertion, nothing else in it moved. Per-seat history for
git31's own subject rows (all commit->flip): 212 s (wave27), 216 s (wave28),
150 s (wave32), 229 s (wave35), 250 s (wave38), 191 s (wave175) - non-monotone,
so the seat's own lag is not a trend either. The chunk's shape is the two-span
property: 60 s of commits, 123 s of notes (2.05x), last commit -> first flip
111 s.

F3. **READY->LANDED has no point value here - and one more artefact than the
wave39 cut had.** The landed study's READY line names both a branch and a sha
(`burst/t_261212103419fa05e9` @ `0ff472c83cecfd8aef464100cbf400063a226419`),
but that object is absent from every ref of this clone (`git cat-file -t`
returns "could not get object info", `git branch -a --contains` empty, measured
2026-12-12), and the hub seconds are dropped by `notes_of`
(`burst/supervisor.py:102-106`). What is measurable: filed->commit 3946 s and
filed->note 4137 s, which bound READY->LANDED above. Reporting a point READY
latency for this row would invent a hub second; the honest statement is the
bound plus the 191 s commit->note split (F2). This is the seventh consecutive
cut for this seat with the same censoring (wave27 F3, wave28 F1, wave32 F1,
wave35 F1, wave38 F1, wave39 Finding 2), so it is a standing instrumentation
gap, not a one-off.

F4. **First-try in evidence, with the caveat labelled.** One mainline commit for
the row id in every ref, no FIX note for this row in the brief or the clone
(`git log --all --grep` on the row id returns only the landed commit), and the
subject study's own Check reporting a green full suite at landing (`5069
passed`, `studies/git31-pool-health-scoped-landed-1212.md` Check section). The
brief's FIX/READY context names git15 (FIX round-1, 11:39:51Z) and the 8 READY
rows awaiting verdicts - other rows, not this one. The caveat: a FIX round trip
that never reached git or this brief would be invisible here for the same reason
F3's READY second is. "First-try" for this row means first-try-in-evidence.

F5. **20 of 20 study commits in this chunk carry a subject slug that resolves to
no path; 25 of 25 carry a row id.** Measured this session across the whole
range: for every `SL-GOAL study <seat>-pool-health-1212 [fill38]` commit, the
path derived from the subject's slug (`studies/git31-pool-health-1212.md`, and
19 siblings) is absent at HEAD and was never the file added - the real files
carry specific names (`studies/git31-pool-health-scoped-landed-1212.md`,
`studies/git29-pool-health-blocked-row-triage-1212.md`, ... 20 distinct). A
lookup keyed on the commit subject's slug fails 20/20 on this chunk, while the
row id inside the same subject line resolves the row in 25/25 commits. After a
squash, the slug is decoration; the row id is the join key. This is the
measurement that decides rank 1 below.

F6. **The seat zeroed 202 s after its note, and this row filed 158 s after the
probe.** Note 11:43:16Z, probe 11:46:38Z OPEN=0 for git31, and this fill23 row
filed 11:49:16Z: the replacement cadence sits inside the probe's own shadow, so
a probe that wanted a non-zero seat would have to re-read after filing, not at
probe time. There is no git31 blocked row in this brief (F4 row 9 of the
evidence table), so nothing about this seat's zero is a blocked-stock artefact -
unlike git29 and git41 in the same brief, whose flips and blocked siblings are
separate rows.

F7. **Cohort context at the freeze, kept out of the subject's evidence.**
Brief-relayed (this fill23 brief): scoped landed >=793; 8 READY rows await
verdicts (git2/git3/git6/git9/git11/git39/git42/git43); git15 FIX round-1 in
flight (11:39:51Z); 7 rows still HELP-blocked, git29 and git41 among them;
git4 READY-flipped; 16 fill16 rows claimed BURST brief-404 (mirror lag) - a
different cohort from this row, whose brief was readable at claim, so no
BRIEF-MIRROR leg is measured for the subject. The full 7-seat blocked list
(git13/21/28/29/41/5/6) and the 2026-12-11T11:28Z block instant are NOT in this
brief: they are inherited from the landed subject study's own brief
(`studies/git31-pool-health-scoped-landed-1212.md` E5, relayed), and are labelled
as such rather than re-stamped here.

## Ranked fleet lessons (winner first = do first)

Weights: latency truth 0.35, measurability 0.30, cost 0.25, reuse of an
existing artefact 0.10. Scores 1-5, justified by F1-F7.

| Rank | Lesson | Truth | Meas. | Cost | Reuse | Weighted | Verdict |
|---|---|---|---|---|---|---|---|
| 1 (WINNER) | **Key a landed-row audit by row id + blob, never by the slug in the commit subject.** In this chunk 20/20 study commits carry a subject slug that resolves to no path in the tree, while the row id in the same subject resolves 25/25 (F5). The check is `git show --stat` + `git rev-parse <sha>:<path>` + row-id grep, no new code, and it is what makes the squash test (F1) possible at all. | 5 | 5 | 5 | 5 | **5.00** | Do first; three git commands per audited row |
| 2 | **Stamp both spans per chunk (commit span, note span) and never quote one pooled lag.** Here 60 s of commits vs 123 s of notes (2.05x), last commit -> first flip 111 s (F2); the seat's own lags moved 212/216/150/229/250/191 s while its spans moved, so a falling lag is not a faster lander. | 5 | 5 | 4 | 4 | **4.65** | Two counts per chunk, no new code |
| 3 | **Compute the lag sequence before claiming a shape; a 1-s inversion refutes "no uptick" while the falling shape survives.** Measured at chunk #9 (194 -> 193 -> 194, F2); eyeballing a falling sequence is how a wrong monotonicity claim gets published beside correct numbers. | 4 | 5 | 5 | 3 | **4.35** | One list comprehension per audit |
| 4 | **Treat a READY sha named inside a landed study as remote evidence, not local.** `0ff472c83cec` is absent from every ref here (F3); the check is "expected on the pushed branch", never "verified locally", and READY->LANDED stays a bound (<=4137 s). | 4 | 4 | 5 | 4 | **4.25** | Zero code; one `cat-file` per sha |
| 5 (REJECTED) | **Report a point READY->LANDED latency by reading the READY stamp out of the landed study's text.** Refuted by F3: no hub second in this clone, and the sha named is not an object here. Any point value is invented. | 1 | 1 | 5 | 1 | **1.90** | Do not publish; bounds only |

## First executable builder step (lesson rank 1, as its own row)

- File: the landing-audit surface. In-repo the smallest change is in the brief
  template / audit checklist that asks for the LANDED sha beside each done time
  (this fill23 brief gives done times only), plus the three-command check itself:
  `git show --stat <sha>`, `git rev-parse <sha>:<path>`,
  `git log --all --grep <row id>`.
- Red first, then green: a test with a fake chunk carrying one study commit
  whose subject slug is `git99-pool-health-1212` while the file added is
  `studies/git99-pool-health-real-slug-1212.md` (both labelled git-measured in
  the docstring, mirroring this chunk's measured 20/20) asserting (a) the
  slug-derived path resolves to nothing, (b) the row id in the subject resolves
  the commit, (c) blob identity between the commit and HEAD is the only tie to
  landed content. Today an audit that trusts the subject slug reports the file
  missing: red.
- Check: `python3 -m pytest <that test> -q`, then `python3 -m pytest -q` full.

## Sources

Reference date: 2026-12-12 (the Study date line). Age classes per the brief:
tool/data sources within 60 days, method sources within 2 years; proven date
arithmetic flagged in prose and excluded from the count.

- tool: this row's brief - 25 flips 11:42:44Z-11:44:47Z, probe 11:46:38Z OPEN=0 each, git31 allocation `t_261212103419fa05e9 done 11:43:16Z`, scoped landed >=793, 8 READY rows, git15 FIX 11:39:51Z, HELP-blocked 7, fill16 mirror-lag pool - 2026-12-12 - row t_261212114916b81898 brief (relayed)
- tool: subject landed commit `b11351c5f343d` (parent, stat, ancestry, blob, chunk replay, slug resolution) - 2026-12-12 - git object reads this session (this repo)
- tool: landed subject study (READY line with sha, Check `5069 passed`) - 2026-12-12 - `studies/git31-pool-health-scoped-landed-1212.md` (this repo)
- tool: wave38 audit for this seat (250 s, 163 s span, 121 s queue gap) - 2026-12-12 - `studies/git31-wave38-landing-1212.md:52-56` (this repo)
- tool: wave35 audit for this seat (229 s, 115 s span, FIFO 23/23) - 2026-12-12 - `studies/git31-wave35-landing-1212.md:53-57,73` (this repo)
- tool: wave32 audit for this seat (150 s, 42 s span) - 2026-12-12 - `studies/git31-wave32-landing-1212.md:48-52,163` (this repo)
- tool: wave28/wave27 audits for this seat (216 s / 212 s) - 2026-12-12 - `studies/git31-wave28-landing-1212.md:64,74` (this repo)
- tool: wave39 audit for this seat (hub-only cut, tier scheme) - 2026-12-12 - `studies/git31-wave39-landing-1212.md:70-96` (this repo)
- tool: sibling wave175 audit, same chunk (the one claim corrected at F2) - 2026-12-12 - `studies/git29-wave175-landing-1212.md:188-213,249-252` (this repo)
- tool: study freshness checker (60-day tool / 2-year method thresholds) - 2026-12-12 - `tools/study_freshness_check.py:1-8` (this repo)
- method: row-id filing encoding - first 12 digits YYMMDDHHMMSS UTC - 2026-12-10 - `tests/test_fill23_claim_to_land_1210.py:147-149` (this repo)

Date subtraction (e.g. 11:43:16Z - 11:40:05Z = 191 s) is proven arithmetic, any
age, flagged here and excluded from the count above.

## Check

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'
  studies/git31-wave175-landing-1212.md` -> `49` (exit 0; Done-when 1 >= 5).
- Freshness: `python3 tools/study_freshness_check.py
  studies/git31-wave175-landing-1212.md` -> `studies/git31-wave175-landing-1212.md: dated=12 oldest=2026-12-10 reference=2026-12-12` (exit 0; no STALE line).
- Stand-down (Done-when 0): path absent at build start (measured 2026-12-12,
  STUDY note above).
- Squash spot-check (measured 2026-12-12): `b11351c5f343d` is an ancestor of
  HEAD (`merge-base --is-ancestor` exit 0); blob
  `26dfa012c29034c1865f74565d2062a52b9c6c52` identical at `b11351c5f343d` and at
  HEAD (`a963a122f71f`); `git diff` on the path empty.
- Slug resolution spot-check (measured 2026-12-12): 20/20 study-subject slugs
  resolve to no path at HEAD; 25/25 subjects carry a row id; the 20 landed study
  files are all present at HEAD (0 missing), so the cohort is intact while the
  slug key is unusable.
- Arithmetic spot-check (stdlib `datetime`, recomputed 2026-12-12):
  filed->commit 3946 s; commit->note 191 s; filed->note 4137 s; note->probe
  202 s; commit->probe 393 s; probe->this-row 158 s; chunk commit span 60 s,
  allocated note span 123 s, last commit -> first flip 111 s; allocated lags
  171-234 s (n=23, median 194 s, mean 201.61 s); seat lags 212/216/150/229/250
  /191 s.
- Full suite: `python3 -m pytest -q` -> `5093 passed, 4 skipped, 312 xfailed in 75.63s` (exit 0, measured 2026-12-12; run seconds vary per run, the pass/skip/xfail counts do not).
- `git status` -> only this studies file added (`opencode.json` is harness seat
  config, left uncommitted per landed precedent).

## READY

READY burst/t_261212114916b81898 7facb6d7c0f54def54cca20a7853a85f4e7367ad
(branch `burst/t_261212114916b81898`; this branch changes only
`studies/git31-wave175-landing-1212.md`. The sha above is the commit that adds
this file; this READY line lands in the follow-up commit, the wave35 precedent.
The `opencode.json` edit is harness seat configuration, restored and never
staged. CHECK output carried on the row note: brief CHECK 49, freshness exit 0,
suite 5093 passed, 4 skipped, 312 xfailed.)

## Row handoff note (for row t_261212114916b81898)

- STUDY (FIRST-GO): ASKS git31 landed-row 11:42Z audit (chain, READY->LANDED,
  squash, ranked lesson) -> BEST reuse the seat's two-clock method, now with the
  squash test actually runnable because the commit is in clone; DATA
  brief-relayed done 11:43:16Z vs git-measured commit 11:40:05Z, cohort band
  171-234 s (n=23, median 194 s), READY sha absent (bounds only); PLAN checker
  runs brief CHECK + freshness + full pytest.
- First executable builder step: key landing audits by row id + blob and add
  the LANDED sha to the audit brief template (lesson rank 1).
- Only file changed: `studies/git31-wave175-landing-1212.md` (new).

## FILES

studies/git31-wave175-landing-1212.md (new)