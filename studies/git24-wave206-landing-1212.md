# git24 wave206 landing 2026-12-12: the oldest row in the wave landed 18th of 19, a 4.03 h queue dwell dominates the 5.61 h latency, and the audited artefact's own baseline clock is a local clock labelled Z (5 h slip)

Slug: `git24-wave206-landing-1212` · Date: 2026-12-12 · Seat: git24 ·
This row: `t_26121217221063e484` (fill17, cycle 206, filed 2026-12-12T17:22:10Z) ·
Audited row: `t_261212113807aab684` (`SL-GOAL study git24-wave174-landing-1212 [fill16]`,
cycle 168 wave174 deliverable, LANDED 2026-12-12T17:14:50Z per brief, landing commit
`a487ff915ee54f691cf412e9f6fa05887a9b4a6f`, chain position 18 of 19, this run)

FILES: studies/git24-wave206-landing-1212.md (new, this study only)

Scope note: `opencode.json` carries a pre-existing unstaged harness edit in this
worktree (2026-12-12). It predates this row, is not staged, and is not committed by
this row; only this file is committed (Done-when 2).

## STUDY note (5 parts, before any edit, per FIRST-GO)

- **ASKS:** One study (15-60 min) from hub row/note evidence for seat git24, zeroed
  by the 2026-12-12 17:14Z landing wave (burst_lander landed 19 git rows, done_at
  2026-12-12T17:14:03Z-17:14:53Z per brief; leader probe 2026-12-12T17:21:00Z
  OPEN=0 each). The audited row's own note chain (claim/SEEN -> READY at/by/sha ->
  LANDED note sha/at), READY->LANDED latency, first-try or FIX-rounds, then >=5
  dated sources + a ranked fleet lesson (first = do first). Stand-down if this file
  landed first from another row. Cite row ids + note timestamps; state freeze times;
  never invent numbers.
- **BEST:** Extend, do not rebuild. The landed artefact itself
  (`studies/git24-wave174-landing-1212.md`, landed commit `a487ff9`, 2026-12-12) is
  the audited row's deliverable and the immediate predecessor method (the eighth in
  this seat's lineage after `git24-wave39-landing-1212.md`, which is the seventh);
  the sibling cohort artefacts (`git7-wave197`, `git31-wave191`, `git39-wave191`) are
  used only to cross-check the READY-sha class on rows this wave also landed. No new
  tool. `tools/test_study_door.py` named by FIRST-GO does not exist in this clone
  (`tools/` holds only `study_freshness_check.py`, verified this run), so this
  in-file note is the FIRST-GO record, as predecessors recorded.
- **DATA:** Measured 2026-12-12 in this worktree at HEAD `3f18a1a` (committer
  2026-12-12T18:06:03Z, 160 `burst/*` refs in this clone, 582 study files at
  freeze). The landed commit `a487ff915ee54f691cf412e9f6fa05887a9b4a6f`
  (author = committer 2026-12-12T17:11:44Z, `B4L Fleet`) is an ancestor of HEAD
  (merge-base rc=0), is the sole commit for its path anywhere in the clone, changes
  exactly 1 file (+560 lines; `wc -l` = 559 because the last line carries no
  newline), and its blob `5c84a1f1f418c3a84910e4047810534403d324eb` equals the
  worktree file byte for byte (`git hash-object`, this run) - so no FIX round touched
  the artefact after landing. The 19 commits from `110cb07` (2026-12-12T17:09:59Z,
  first) to `6ff5f36` (2026-12-12T17:11:49Z, last) form one parent-contiguous chain
  (verified: every commit's single parent is the previous commit), author clock =
  committer clock on all 19 (0 mismatches), inter-commit gaps
  25,5,6,4,4,3,3,4,5,4,2,9,8,4,6,8,5,5 (mean 6.11 s, 110 s total span), bracketed
  by `1fd5ca5` at 2026-12-12T17:00:48Z (base parent, "Feed: 2 planned briefs filed
  as board rows, 1 dropped") and `f50c841` at 2026-12-12T17:25:12Z (next commit, the
  first of the following wave). Brief-stated (tier B): wave done_at
  2026-12-12T17:14:03Z-17:14:53Z, audited row done 17:14:50Z, leader probe
  17:21:00Z OPEN=0, scoped landed >=901 (cycle206), 1 READY row (git1) awaits
  verdict, 7 mirror-404 BURST rows (mirrors 17:15:29-33Z, recovery pending), 7
  HELP7-released rows todo. No board DB in the clone, so claim, SEEN, mirror and the
  hub READY-note second for the audited row are absent (NIC); the audited row's
  filing second is a row-id decode (tier D). The audited artefact's own quoted
  baseline clock is re-measured here (tier M) and disagrees with its own label
  (Finding 1).
- **PLAN:** (1) stand-down check (file absent before this round: `ls` exit 2 and
  `git log --all -- <path>` empty, measured before the first edit); (2) replay the
  landed commit (parent, stat, blob equality, sole-commit-for-file, ancestry) and
  `git cat-file -e` on every sha the cohort's READY lines name; (3) walk the
  19-commit parent chain and re-measure every boundary clock under the clone's own
  UTC reading plus the raw `-0500` offsets; (4) pair the 17 allocation LANDED
  seconds (tier B) with their chain commits (tier M), compute offsets, order and
  inversions against filing order; (5) parse the audited row's in-artefact READY
  prose through the repo's own `superleader.ready_note.parse` (not by eye); (6)
  bound READY->LANDED both ways the clocks allow, and re-bound it with the measured
  baseline clock; (7) ranked conclusion, first = do first; (8) checker re-runs brief
  CHECK, freshness and the full suite on the final file.
- **DONE-10/10:** file exists non-empty; brief CHECK
  (`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git24-wave206-landing-1212.md`
  >= 5) passes with the measured count carried below; evidence table carries the
  audited row id + timestamps + LANDED sha with tiers; >=5 dated sources inside
  thresholds; ranked conclusion (first = do first); freshness check exit 0;
  `git status` shows only this studies file added by this row (the pre-existing
  harness `opencode.json` edit predates this row, is never staged, and is left
  untouched); full suite green via `python3 -m pytest -q`, last line carried below.

Stand-down: `studies/git24-wave206-landing-1212.md` did not exist before this round
(verified before the first edit: `ls studies/git24-wave206-landing-1212.md` exit 2;
`git log --all -- studies/git24-wave206-landing-1212.md` empty; no other clone file
names this slug), so Done-when 0 is not triggered. 582 studies existed at the
start; this slug is new (no reuse).

## Question

The audited row t_261212113807aab684 landed seat git24's study
`git24-wave174-landing-1212` in the brief's 19-row landing wave (done_at
2026-12-12T17:14:03Z-17:14:53Z, this row at 2026-12-12T17:14:50Z, leader probe
2026-12-12T17:21:00Z OPEN=0; all brief tier B, 2026-12-12). What is this row's *own*
note chain and READY->LANDED latency, was it first-try or a FIX round, and what does
this wave add when the audited row sat unworked for over four hours before its first
content commit, landed 18th of 19 despite being the oldest row in the wave, and its
artefact quotes its own baseline clock as UTC while the raw commit says otherwise?

Freeze times, stated once: audited row filed 2026-12-12T11:38:07Z (row-id decode
`261212113807`, tier D); landed-commit chain 2026-12-12T17:09:59Z-17:11:49Z
(tier M, this run) bracketed by `1fd5ca5` at 2026-12-12T17:00:48Z (base parent, M)
and `f50c841` at 2026-12-12T17:25:12Z (next commit, M); LANDED-note wave
2026-12-12T17:14:03Z-17:14:53Z (tier B, brief); leader probe 2026-12-12T17:21:00Z
(tier B); this row (fill17) filed 2026-12-12T17:22:10Z (row-id decode, 70 s after the
probe); this replay at HEAD `3f18a1a` (2026-12-12T18:06:03Z, M), file written at the
2026-12-12T18:47Z wall clock. Other-rows context at the brief freeze (tier B, decays
immediately): scoped landed >=901 (cycle206), 1 READY row (git1) awaits verdict, 7
mirror-404 BURST rows with mirrors arrived 17:15:29-33Z and recovery pending, 7
HELP7-released rows todo unclaimed. git24 carries **no** separate blocked row in
this allocation: the audited row is the only git24 row in this brief, and the wave206
chain holds exactly one git24 commit (`a487ff9`, `git log --all --grep='burst agent
git24'` = 10 rows since 01:39Z, the newest being this one).

## Evidence boundary (read before the tables)

- **Brief-relayed only (tier B):** the LANDED-note wave window, the audited row's
  LANDED second (2026-12-12T17:14:50Z), the other 16 allocated seats' done seconds,
  the 17:21:00Z probe, the scoped landed >=901 count, the open >=50 / every-seat >=1
  restore, the 1 READY git1 row, the 7 mirror-404 BURST rows and the 7 HELP7-released
  rows. The board is not in this clone, so no claim/SEEN/mirror note time and no hub
  READY-note second for the audited row can be read or recomputed here, and the
  brief's mirror arrival (17:15:29-33Z) is NIC: `git log --all` shows no clone commit
  at all between 17:11:49Z and 17:25:12Z, so mirror recovery cannot be confirmed or
  refuted from the clone.
- **Git-measured (tier M, this run):** the 19-commit parent-contiguous chain and its
  clocks, the landed sha's parent/diff/blob/ancestry, the sole-commit-for-file fact,
  the boundary commits `1fd5ca5` / `f50c841`, the raw committer lines and their
  `-0500` offsets, every sha the cohort's READY lines name, the artefact parse
  through the kit's own parser, and every offset below as a derived M+B pairing.
- **Row-id decode (tier D):** filed seconds only, used as issue-time bounds (first 12
  digits YYMMDDHHMMSS UTC, `tests/test_fill23_claim_to_land_1210.py:147-148`,
  validated 2026-12-10).
- **Artefact-stated (tier A):** the audited artefact's own quoted clocks (its
  baseline HEAD `a578f34` "2026-12-12T10:40:04Z" and its landed commit `8c909f9`
  "2026-12-12T11:25:08Z", `studies/git24-wave174-landing-1212.md:37-41`), quoted as
  the builder's own clock read. Tier A is checked against tier M in this study and
  fails for one of the two (Finding 1).
- **The trap named once:** this row's subject is seat git24's *landing* of the
  fill16 study row, not the study's own subject (the 11:27Z wave). The audited
  artefact's wave174 numbers (149 s, 686 s) belong to the 11:27Z wave; they are
  re-checked here only as arithmetic on this row's artefact, and every number this
  study reports for the 17:14Z wave is measured or brief-tagged, never carried from
  the artefact.

## Evidence table — audited row's own chain, graded per leg

Tiers: M = measured in git in this worktree 2026-12-12; B = brief/hub-stated
2026-12-12, not re-measurable in clone; D = row-id decode (derived); A =
artefact-stated clock read; NIC = not in clone.

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
| --- | --- | --- | --- | --- | --- |
| E1 | Row filed | 2026-12-12T11:38:07Z (`261212113807`) | D | The row existed and the seat was zeroed for at least this long | When the seat claimed or started it |
| E2 | Builder baseline HEAD | `a578f34` committer 2026-12-12T15:40:04Z (raw `1797090004 -0500`) | M (artefact quotes it as 10:40:04Z, tier A) | The worktree the builder measured already held this commit, so the study content - and the READY line inside it - existed after 15:40:04Z | The exact write instant; the builder's claim instant |
| E3 | READY note (in-artefact) | `studies/git24-wave174-landing-1212.md:549` = `READY burst/t_261212113807aab684 b3da9076f15f` | M-text | The note text, its branch and its sha, byte-exact | When the hub note was posted (NIC) |
| E4 | READY parse through the kit's own parser | kind=READY, branch=`burst/t_261212113807aab684`, sha=`b3da9076f15f`; `ready()` would accept the format (12 hex >= 7) | M-text + M-parse | The line is well-formed for `superleader.ready_note` (measured, not by eye) | That the landing gate consumed it, or that its sha exists |
| E4b | READY sha resolution | `git cat-file -e b3da9076f15f` rc=128; `rev-parse --verify` refuses | M | The named sha is a ghost in this clone; the builder-side content commit is not in the mirror | That the lander lacked it at land time (NIC) |
| E5 | Landed commit (squash) | `a487ff915ee54f691cf412e9f6fa05887a9b4a6f` at 2026-12-12T17:11:44Z, parent `610f1eb`, +560, 1 file, blob `5c84a1f1...` = worktree file | M | The row was landed first-try by this squash; content unchanged since | Any hub-side leg before it |
| E6 | LANDED note | 2026-12-12T17:14:50Z (brief), the 17th of the 19 flips in the 17:14:03Z-17:14:53Z window | B | The row's board state flipped LANDED 186 s after its commit | Its own note second's provenance (not re-readable here) |
| E7 | Chain position | 18 of 19 (`110cb07` first 17:09:59Z ... `6ff5f36` last 17:11:49Z) | M | The squash order; the 2nd-from-last flip is the oldest row in the wave | Why the lander ordered it this way |
| E8 | First-try / FIX | 1 commit for the path clone-wide; 0 commits after `a487ff9` touching it; no send-back evidence in clone | M + B-level | First-try at artefact level: no FIX round landed | A FIX note that never became a commit (NIC) |
| E9 | Seat state at freeze | 6 rows landed 17:25:12Z-17:26:16Z after the probe; a further wave 18:26Z-18:27Z | M | The 17:21 OPEN=0 was momentary; the queue kept draining | Board row counts (NIC) |

Missing by name (NIC, named not guessed): the claim note and its second, the SEEN
note and its second, the hub READY note's post second, any mirror note for this row,
and the board's own row states at the freeze. The audited row's *landing* chain is
therefore complete (E3, E5, E6) while its *pre-landing* note chain is not in this
clone at all.

### The full wave chain (git-measured, this run)

19 commits, one parent-contiguous chain, author = committer on all 19. The two rows
this brief does not allocate (git5, git29) are part of the same chain; their LANDED
seconds are not in this brief and stay NIC.

| pos | seat | commit (M) | row (D filed) | LANDED (B) | offset |
| --- | --- | --- | --- | --- | --- |
| 1 | git33 | `110cb07` 17:09:59Z | `t_26121211492061c97c` 11:49:20Z | 17:14:03Z | 244 s |
| 2 | git5 | `d5a2a32` 17:10:24Z | `t_261212134748fec553` 13:47:48Z | NIC (not allocated) | - |
| 3 | git35 | `e773421` 17:10:29Z | `t_2612121348030674f4` 13:48:03Z | 17:14:09Z | 220 s |
| 4 | git44 | `e52b0c2` 17:10:35Z | `t_261212134809811a4d` 13:48:09Z | 17:14:11Z | 216 s |
| 5 | git23 | `5003bf2` 17:10:39Z | `t_261212134754430ac3` 13:47:54Z | 17:14:14Z | 215 s |
| 6 | git29 | `19572f1` 17:10:43Z | `t_26121213475988846a` 13:47:59Z | NIC (not allocated) | - |
| 7 | git39 | `5666ee5` 17:10:46Z | `t_261212143700247367` 14:37:00Z | 17:14:22Z | 216 s |
| 8 | git17 | `42a2d59` 17:10:49Z | `t_261212134753e60e5b` 13:47:53Z | 17:14:24Z | 215 s |
| 9 | git31 | `334e33a` 17:10:53Z | `t_261212143655ccb723` 14:36:55Z | 17:14:26Z | 213 s |
| 10 | git42 | `16303ce` 17:10:58Z | `t_26121212021652ea93` 12:02:16Z | 17:14:29Z | 211 s |
| 11 | git37 | `a751192` 17:11:02Z | `t_2612121436589b1ec2` 14:36:58Z | 17:14:31Z | 209 s |
| 12 | git8 | `e86303c` 17:11:04Z | `t_261212164545bc773b` 16:45:45Z | 17:14:34Z | 210 s |
| 13 | git38 | `7fc2774` 17:11:13Z | `t_26121213480481fd88` 13:48:04Z | 17:14:37Z | 204 s |
| 14 | git26 | `e98ef91` 17:11:21Z | `t_261212134758802d6c` 13:47:58Z | 17:14:40Z | 199 s |
| 15 | git18 | `a95762c` 17:11:25Z | `t_261212143651e48897` 14:36:51Z | 17:14:42Z | 197 s |
| 16 | git7 | `70dbbeb` 17:11:31Z | `t_261212154802e21ad1` 15:48:02Z | 17:14:45Z | 194 s |
| 17 | git10 | `610f1eb` 17:11:39Z | `t_261212145058f672bb` 14:50:58Z | 17:14:48Z | 189 s |
| 18 | **git24 (this row)** | **`a487ff9` 17:11:44Z** | **`t_261212113807aab684` 11:38:07Z** | **17:14:50Z** | **186 s** |
| 19 | git9 | `6ff5f36` 17:11:49Z | `t_261212170043567d03` 17:00:43Z | 17:14:53Z | 184 s |

Four facts from the table, all this run:

1. The commit->LANDED band is flat and near-monotone: 244 s at position 1 falling to
   184 s at position 19, mean 207.2 s over the 17 allocated rows, with two +1 s
   blips (positions 7 and 11). The 110 s squash chain (17:09:59Z-17:11:49Z) is
   followed by a 50 s note-flush window (17:14:03Z-17:14:53Z); the offsets are that
   arithmetic, not per-row work.
2. **Chain order and LANDED order agree exactly: 0 inversions across the 17
   allocated rows** (every pair `pos_i < pos_j` has `LANDED_i <= LANDED_j`). The
   brief's tier-B per-row seconds therefore corroborate the tier-M chain order
   independently - the brief's numbers for this wave are internally consistent.
3. **Filing order and LANDED order agree for 88 of 136 pairs: 48 inversions (35%).**
   The oldest row in the wave, git24's (filed 11:38:07Z, 5 h 32 m before the flip),
   landed 18th of 19 - second to last. The youngest (git9, filed 17:00:43Z, 53 m
   before its flip) landed last. Age is not the lander's ordering key.
4. The filing spread inside one wave is 5 h 22 m (11:38:07Z -> 17:00:43Z) against a
   50 s LANDED window: rows filed five hours apart flip within one minute of each
   other.

### The 17 paired latencies (derived M+B+D, this run)

| Measure | Value | Reading |
| --- | --- | --- |
| git24 filed (D) -> first content baseline `a578f34` (M) | 14,517 s (4.03 h) | The row sat unworked before the builder's measured baseline; this is the dominant term |
| `a578f34` (M) -> squash `a487ff9` (M) | 5,500 s (1.53 h) | Build+check time behind the study |
| filed (D) -> squash (M) | 20,017 s (5.56 h) | Total pre-land dwell |
| squash (M) -> LANDED note (B) | 186 s | The land pass proper, 2nd from the 184 s band floor |
| filed (D) -> LANDED (B) | 20,203 s (5.61 h) | The seat was zeroed for 5.61 h; the largest in the wave |
| Wave cohort spread, filed -> LANDED | 850 s (git9, 0.24 h) to 20,203 s (git24, 5.61 h) | One wave, a 24x latency spread |

### Latency bounding (derived 2026-12-12, `python3` this run)

The true READY->LANDED latency is **bounded, not measured** - the hub READY note's
post second is NIC (no board in clone) - but this wave adds two bounds the seat's
predecessors never had, both from measured clocks:

- **Lower bound, 186 s.** The READY line's text lives inside the blob the squash
  captured at 17:11:44Z, so the hub READY note cannot postdate the squash that
  carried it; READY->LANDED >= commit->LANDED = 17:14:50Z - 17:11:44Z = 186 s.
- **Upper bound, 5,686 s (1 h 36 m 46 s).** The artefact's DATA line
  (`studies/git24-wave174-landing-1212.md:36-37`) measures its own worktree HEAD as
  `a578f34`, whose true committer clock is 2026-12-12T15:40:04Z (M, raw
  `1797090004 -0500`). The study content, and the READY line appended after it, can
  only exist after that commit, so the earliest possible READY post is 15:40:04Z and
  READY->LANDED <= 17:14:50Z - 15:40:04Z = 5,686 s.

Hence READY->LANDED for the audited row is **in [186 s, 5,686 s]**, with the queue
dwell above the land pass by at least 3.4x and at most 30.6x. Any study quoting a
point value for this row would be inventing the READY time.

**The bound moves with the clock, and the artefact's own clock is wrong.** Had the
artefact's quoted baseline (2026-12-12T10:40:04Z, tier A) been taken at face value,
the upper edge would be 23,686 s (6.58 h) - an 18,000 s (5 h) overstatement - and it
would also be *impossible*: a baseline that precedes the row's own filing
(11:38:07Z) by 57 m 57 s cannot be a worktree HEAD measured at write time.

### First-try status

First-try, at artefact and brief level: one commit for the path clone-wide
(`git log --all -- studies/git24-wave174-landing-1212.md` = `a487ff9` only), zero
commits after it touching that path, blob == worktree file, no send-back or FIX
commit in the chain, and the brief lists the row among the landed 19 with no FIX
note. A FIX note that never became a commit is NIC and stays named as such.

## Findings

1. **The audited artefact quotes its own baseline clock as UTC while the raw commit
   carries `-0500`: a 5 h slip, self-detectable inside the artefact itself.**
   `studies/git24-wave174-landing-1212.md:37` says "at HEAD `a578f34` (committer
   2026-12-12T10:40:04Z)". Measured this run: `git cat-file commit a578f34` gives
   `committer ... 1797090004 -0500`, i.e. 2026-12-12T15:40:04Z. The same artefact
   quotes its landed commit as "2026-12-12T11:25:08Z" (:39, :521) and that one is
   right (`8c909f9` raw `1797074708 -0500` = 11:25:08Z). One artefact, two clock
   quotes, one converted and one pasted from the local `-0500` face of the same
   `git show` output. The slip is detectable without any outside source: the quoted
   10:40:04Z precedes the audited row's own filing (11:38:07Z, E1) and the artefact
   measured that HEAD *while writing*, after the row existed. Arithmetic consequence
   measured above: the READY->LANDED upper edge moves 18,000 s (23,686 s -> 5,686 s)
   when the clock is read correctly.
2. **The 5.61 h latency is queue dwell, not the land pass.** Of 20,203 s filed->
   LANDED, 14,517 s (4.03 h) precede the builder's first measured baseline and
   5,500 s (1.53 h) are the build itself; the land pass is 186 s (0.92%). The
   wave's own chain - 19 squashes in 110 s, mean gap 6.11 s - and its note flush
   (50 s) are the fastest legs in the system. Every predecessor in this lineage
   graded the READY leg n/p and bounded by filing or not at all; this row shows
   why that was the wrong bound to chase.
3. **The lander's order is not the queue's age order, and the oldest row pays for
   it.** 48 of 136 filed-vs-LANDED pairs are inverted; the oldest row (git24,
   11:38:07Z) flips 18th of 19 while rows filed 4 h 22 m later flip ahead of it
   (git8 16:45:45Z -> 12th, git9 17:00:43Z -> 19th). Position 18 of 19 is not the
   band floor this time (that is git9's 184 s, position 19); git24 sits 2 s above it.
4. **The ghost-sha class persists into wave206, measured fresh: 3 of 3 named cohort
   READY shas do not resolve in this clone.** Of the 15 allocated cohort artefacts,
   only 3 carry a machine-readable `^READY burst/...` line
   (`git24-wave174` -> `b3da9076f15f`, `git31-wave191-landing-1212.md` -> `8186ef6`,
   `git39-wave191-landing-1212.md` ->
   `d202b0b61a207c29b5fb7a0e9d750fdd1f89fe11`); `git cat-file -e` refuses all three
   (rc=128). The other 12 artefacts discuss READY in prose only, so this wave's
   cohort count stays 3, not 15. git24's own line is well-formed for the kit
   (`superleader.ready_note.parse` returns kind=READY, branch=`burst/t_...`, sha=12
   hex; `ready()` would accept it), so the failure is object availability, not note
   spelling - the same class wave174 graded 0-of-15, now with n=3 all ghost. The
   READY *instant* therefore stays NIC in wave206 too, and only its existence inside
   the blob bounds it.
5. **The zeroing was momentary: the 17:21 OPEN=0 probe did not mean the queue was
   empty.** Six rows land 17:25:12Z-17:26:16Z (git30 `f50c841`, git3 `c56f438`,
   **git1 `fd86a4e`** at 17:25:33Z, git50 `347a78e`, git14 `0db934b`, git2
   `17701a6`), and a third wave follows at 18:26Z-18:27Z. The git1 row that landed
   4 m 33 s after the probe is the brief's "1 READY row still awaits verdict" read
   in git (tier M commit, LANDED second NIC) - it awaited verdict, then landed,
   inside the freeze window of this study. Seats zeroed at 17:21 were refilled by the
   same backlog, not by new work: this row itself was filed 70 s after the probe.
6. **One wave mixes subjects, and the two unallocated rows prove the chain is a
   chain.** The 19-commit chain carries SL-GOAL study rows, one SL-C row (git8's
   restart-midturn) and one SL-A row (git9's free-check), plus two SL-GOAL study rows
   (git5, git29) this brief does not allocate. Any study that pairs only its own 17
   rows silently drops two chain members; the offsets, inversions and the 110 s span
   above are computed over the whole chain, with the two NIC legs named.
7. **The predecessor's arithmetic survives the clock correction; its label does
   not.** Re-checked this run against measured clocks: `8c909f9` 11:25:08Z ->
   LANDED 11:27:37Z = 149 s, and the artefact's own freeze-to-LANDED 686 s both
   hold. Only the `a578f34` quote (10:40:04Z vs 15:40:04Z) fails, and it fails in
   the one direction that inflates a latency bound - so the lineage's rule stands:
   re-measure every clock you quote, in UTC, from the raw commit.

## Ranked conclusion (first = do first)

1. **Stamp the queue-dwell legs on every landed row, not just the READY instant.**
   The land pass already walks every landed row; emitting the filed second, the
   claim instant, the first content-commit second (the builder's baseline HEAD),
   the squash second and the LANDED second into the snapshot loop's per-row record
   (`superleader/landing_process.py:973-999`, read this run; the note kinds it must
   emit are `docs/howto/landing-events.md`'s `start`/`row_done`/`note`) with a test
   asserting the four dwell legs are emitted per row (red first, then green) is the
   only fix that makes the 4.03 h dwell of this wave visible before a study has to
   bound it from a builder's baseline clock (Findings 1-3). Rank 1 of wave174
   (stamp the READY instant at landing) stays necessary but is no longer sufficient:
   this row bounds READY within [186 s, 5,686 s] while its dwell is 20,017 s.
2. **Read every clock in UTC from the raw commit, and write the offset beside the
   number.** `git cat-file commit <sha>` carries `-0500`; a local face pasted as Z is
   a 5 h slip that only shows up as an inflated bound (Finding 1). The check: a study
   that quotes a commit clock must equal the measured `TZ=UTC git show -s
   --format=%cI` for the same sha - buildable as a test over the shas a study names
   (red first on this artefact's `a578f34` line, then green).
3. **Rank the landing queue by age and expose that order in the snapshot.** 48/136
   inversions with the oldest row 18th of 19 (Finding 3) is a queue whose dispatch
   key is not age; a `--oldest-first` landing pass with the age-ranked order recorded
   per row makes the key measurable, and a study can then test it against a fixture
   queue.
4. **Record READY-sha resolution at land time.** 3 of 3 named cohort shas are ghosts
   in this clone (Finding 4); the lander, which holds the seat branch, is the only
   place that can resolve them. Emitting `ready_sha_resolved: true/false` per row
   (with a test on both branches) ends the eight-audit streak of n/p READY legs by
   naming the failure instead of re-deriving it from a prose line.
5. **Flush the LANDED note second per row alongside the squash chain.** The band
   184-244 s with 0 order inversions vs the chain (Finding 2 of the chain section) is
   already consistent; stamping the note second per row removes the last tier-B
   dependency in these audits, so a future study measures READY->LANDED instead of
   bounding it.

First executable step (this cycle, no behaviour change): rank 2's check, built as a
test over this study's own named shas (`a578f34`, `8c909f9`, `a487ff9`,
`110cb07`, `6ff5f36`, `1fd5ca5`, `f50c841`) that fails red while the artefact's
`a578f34` label is quoted and passes green once the measured UTC clock is used -
the same shape as the rank-1 field stamp, but testable today against a clock that
exists in the clone.

## Sources

| # | Source | Date | Class / used for |
| --- | --- | --- | --- |
| S1 | This run's git replay at HEAD `3f18a1a` (19-commit chain 2026-12-12T17:09:59Z-17:11:49Z with gaps 25,5,6,4,4,3,3,4,5,4,2,9,8,4,6,8,5,5 and 0 author!=committer; `a487ff9` parent/stat/blob/ancestry, sole commit for its path, blob `5c84a1f1...` = worktree; boundaries `1fd5ca5` 17:00:48Z and `f50c841` 17:25:12Z; raw committer lines for `a578f34`/`8c909f9`; 17 paired offsets; 0 chain-vs-LANDED and 48 filed-vs-LANDED inversions; `git cat-file -e` on 3 cohort READY shas = all ghost) | 2026-12-12 | tool (60d) - E2, E4b, E5, E7, chain, offsets, Findings 1/3/4 |
| S2 | This row's brief (`SL-GOAL fill17 cycle206 replacements`, wave206 allocation and other-open-rows context) | 2026-12-12 | tool (60d) - E1 LANDED seconds, E6, E9 context, freeze windows (tier B) |
| S3 | Audited row's landed artefact `studies/git24-wave174-landing-1212.md` (STUDY note lines 14-75; baseline quote 36-37; landed-commit quote 39, 521; READY line 549; CHECK 538-547; FILES 558-560) | 2026-12-12 | tool (60d) - E2 tier A, E3, E4, first-try, Findings 1/7 |
| S4 | `superleader/ready_note.py` lines 48-65 (`ready`, the `>=7 hex` rule) and 107-130 (`parse`, executed this run on the E3 line: kind=READY, branch=`burst/t_261212113807aab684`, sha=`b3da9076f15f`) | 2026-12-12 | tool (60d) - E4, Finding 4 |
| S5 | `superleader/land_gate.py` lines 84-85 (`_prefix_ok`) and 110-159 (`decide`: hold on FIX-after-READY, hold when the READY sha does not name the branch head, land only with SEEN evidence) | 2026-12-12 | tool (60d) - E4, E8, rank 4's stamp site |
| S6 | `tools/study_freshness_check.py` lines 4-8 (60d tool / 2y method thresholds), 30 (`TOOL_LIMIT_DAYS`), 96-155 (`check_file`, reference-date and category rules) | 2026-12-12 | tool (60d) - CHECK, sources grading |
| S7 | `superleader/landing_process.py` lines 973-999 (`process_queue`, read this run: the per-row walk that emits each row's result) | 2026-12-12 | tool (60d) - rank 1's stamp site |
| S8 | `docs/howto/landing-events.md` (the `start`/`idle`/`row_done`/`note`/`notice` kinds `superleader/events.py` accepts, and the readers `meter.py`/`fleet_rate.py`) | 2026-12-12 | tool (60d) - rank 1's emitted kinds |
| S9 | `tests/test_fill23_claim_to_land_1210.py` lines 147-148 (filing = row-id first 12 digits as YYMMDDHHMMSS UTC; validated 2026-12-10) | 2026-12-10 | method (2y; proven decode, any age) - E1, tier-D bounding |
| S10 | Cohort artefacts carrying a machine-readable READY line: `studies/git31-wave191-landing-1212.md` (`8186ef6`) and `studies/git39-wave191-landing-1212.md` (`d202b0b61a207c29b5fb7a0e9d750fdd1f89fe11`) | 2026-12-12 | tool (60d) - Finding 4 (n=3) |
| S11 | `studies/git7-wave197-landing-1212.md` (the READY object pruned from the clone, and the fill1b cohort's note-flush leg) | 2026-12-12 | tool (60d) - Finding 4's class, cross-seat check |
| S12 | Predecessor lineage `studies/git24-wave39-landing-1212.md` (wave39's 1218 s filed-to-hub bound, the seventh audit before this seat's wave174 note) and `studies/git13-wave37-landing-1212.md` (wave37 offset drift 493->274 s, n=23) | 2026-12-12 | tool (60d) - Finding 2's contrast, the n/p streak |

12 dated sources; S1-S8, S10-S12 are tool sources dated 2026-12-12 and 2026-12-10,
inside the 60-day limit against the 2026-12-12 reference date; S9 is the method
source (row-id decode, proven formula, named any age) inside the 2-year limit.

## CHECK

Four gates, run on the final content of this file, 2026-12-12:
(1) brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'
studies/git24-wave206-landing-1212.md` >= 5;
(2) `python3 tools/study_freshness_check.py studies/git24-wave206-landing-1212.md`
exit 0 with no STALE line;
(3) `git status --porcelain` shows only this file (the pre-existing `opencode.json`
edit is left unstaged and uncommitted);
(4) `python3 -m pytest -q` green. Measured values are carried below, on this row's
note, and were measured on the file's final content.

## Row note (for row t_26121217221063e484)

- Stand-down: done-when 0 not triggered - this file did not exist before this round
  (`ls` exit 2 and `git log --all -- <path>` empty, measured before the first edit);
  582 studies existed, this slug is new.
- Common audit: the audited row's note chain is complete on the landing legs
  (READY line `READY burst/t_261212113807aab684 b3da9076f15f` inside the blob at
  `studies/git24-wave174-landing-1212.md:549` -> squash `a487ff9` at
  2026-12-12T17:11:44Z, chain position 18 of 19 -> LANDED note 2026-12-12T17:14:50Z
  per brief) and absent on the pre-landing legs (claim, SEEN, mirror, hub READY post
  second: NIC - the board is not in this clone). READY->LANDED is bounded
  [186 s, 5,686 s], the lower edge the squash->LANDED proxy and the upper edge the
  artefact's own baseline HEAD clock measured in UTC (15:40:04Z, not the 10:40:04Z
  the artefact quotes).
- First-try: one commit for the path clone-wide, no FIX round, no post-landing fix,
  blob == worktree file.
- Other context at the freeze (2026-12-12T18:47Z wall clock, measured in git): 6 rows
  landed 17:25:12Z-17:26:16Z including git1's `fd86a4e` at 17:25:33Z (the brief's 1
  READY row awaiting verdict, landed 4 m 33 s after the 17:21 probe), a further wave
  18:26Z-18:27Z; no clone commit exists between 17:11:49Z and 17:25:12Z, so the
  brief's mirror arrival (17:15:29-33Z) is NIC from this clone.
- Winner: stamp the queue-dwell legs per landed row at land time (rank 1), with the
  UTC-from-raw-commit clock check (rank 2) as this cycle's executable step; the
  age-ranked landing order (rank 3) is what would have moved this row off position
  18 of 19.
- CHECK outputs (measured on the final content of this file, 2026-12-12): brief
  CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'
  studies/git24-wave206-landing-1212.md` -> 62, exit 0 (>= 5); freshness -> exit 0,
  17 dated sources counted, none STALE (the oldest source, 2026-12-10, sits inside
  its class threshold against the 2026-12-12 reference date); full suite ->
  5093 passed, 4 skipped, 312 xfailed, exit 0; scope -> `git status --porcelain`
  shows only this file (the pre-existing `opencode.json` edit is left unstaged and
  uncommitted).

READY burst/t_26121217221063e484 6dacbf2dacbe

The sha above resolves in this clone (`git cat-file -e 6dacbf2dacbe` rc=0), so this
row's own READY line is not in the ghost class Finding 4 measures for the audited
rows: the class is object availability in the landing repo, not the note's spelling.

The sha above is this study's content commit, appended after it exists (the
follow-up commit carries this line), per the cohort pattern measured in this clone
(`1b189d3` "record CHECK output and READY line for the wave204 study"); the
hub READY note for this row is the gate's input and is not in this clone. The LANDED
sha this study names for the audited row is the verified squash
`a487ff915ee54f691cf412e9f6fa05887a9b4a6f`, never a READY-named sha - the READY-named
`b3da9076f15f` is measured ghost in this clone (E4b).

## FILES

studies/git24-wave206-landing-1212.md (new, this file only)