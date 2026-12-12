# git14 wave186 landing 2026-12-12: position 12 of 19 commits, offset tapers 224->190 s because the flip loop outruns the commit loop, READY->LANDED is a 197 s floor

Slug: `git14-wave186-landing-1212` · Date: 2026-12-12 · Seat: git14 ·
This row: t_261212134751faadf2 [fill18] · Audited row: t_2612121137557bb7b2
(`git14-wave174-landing-1212` [fill16], LANDED 2026-12-12T13:44:22Z per
brief, position 12 of the 19-commit chain by git ancestry, this run)

FILES: studies/git14-wave186-landing-1212.md (new, this study only)

Scope note: `opencode.json` carries a pre-existing unstaged harness edit in
this worktree. It predates this row, is never staged by this row (commits
name one explicit path), and is not committed by this row; only this file
is added.

## STUDY note (5 parts, before any edit, per FIRST-GO)

- **ASKS:** One study (15-60 min) from hub row/note evidence for seat git14,
  zeroed by the 2026-12-12 13:43Z landing wave (burst_lander landed 19 git
  rows, done_at 2026-12-12T13:43:50Z-2026-12-12T13:44:47Z per brief; leader
  probe 2026-12-12T13:44:47Z OPEN=0): the audited row's own note chain
  (claim/SEEN/mirror -> READY at/by/sha -> LANDED note sha/at),
  READY->LANDED latency, first-try or FIX-rounds, then >=5 dated sources +
  a ranked fleet lesson (first = do first). Stand-down if this file landed
  first from another row. Cite row ids + note timestamps; state freeze
  times; never invent numbers.
- **BEST:** Extend, do not rebuild. The landed artefact itself
  (`studies/git14-wave174-landing-1212.md`, commit `e6c34ab44bf7`,
  2026-12-12T13:41:05Z) is the audited row's deliverable; the closest
  predecessor method is the same seat's wave174 study (2026-12-12, n=16
  paired offsets, offset holds flat 149-155 s) re-tested on this wave's own
  19-commit chain and 18 brief-timed commit->LANDED pairings, enough to test
  order preservation, offset shape, and whether the READY->LANDED bound
  stays undecidable or gains a decidable floor. No new tool; no hub second
  is upgraded to measured. `tools/test_study_door.py` named by FIRST-GO
  does not exist in this clone (`tools/` holds only
  `study_freshness_check.py`, verified again this run), so this in-file
  note is the FIRST-GO record, as predecessors recorded.
- **DATA:** Measured 2026-12-12 in this worktree at HEAD
  `a578f34023ba421cca43e5c79c38cc1c837dca77` (committer
  2026-12-12T10:40:04-05:00 = 15:40:04Z). The wave186 chain is 19 commits,
  `f13d8bcef99b` (2026-12-12T13:40:06Z, first) to `a963a122f71f`
  (2026-12-12T13:41:37Z, last), parent-contiguous (each commit's parent is
  the previous commit, measured this run), author clock = committer clock
  on all 19, gaps 3-9 s (span 91 s, mean 5.06 s). Audited commit
  `e6c34ab44bf7...` (2026-12-12T13:41:05Z) is an ancestor of HEAD, names
  seat git14 + the audited row id, changes exactly 1 file (+401, the
  allocated study `studies/git14-wave174-landing-1212.md`) and its blob
  `4f8ae7f01360...` equals the worktree file; it is the sole commit for
  that file in all refs. Chain closed independently of the brief: the
  preceding commit (`43a2505e042e`, 2026-12-12T12:40:05Z) precedes position
  1 by 3601 s with zero commits in between (measured), and the next commit
  (`eca83e91e434`, git20-wave174, 2026-12-12T13:54:57Z) follows position 19
  by 800 s — both far outside the chain's 3-9 s rhythm. Brief-stated (tier
  B): wave done_at 2026-12-12T13:43:50Z-2026-12-12T13:44:47Z, audited row
  done 2026-12-12T13:44:22Z, leader probe 2026-12-12T13:44:47Z OPEN=0,
  scoped landed >=827 (cycle186), open restored >=50 and every-seat >=1,
  19 rows landed vs 18 allocated seats. No board DB in clone, so claim,
  SEEN, mirror, READY-note and FIX-author seconds for the audited row are
  absent (NIC) and brief-404/mirror lag cannot be measured from the clone.
- **PLAN:** (1) stand-down check (file absent before this round: `ls` exit
   2 and `git log --all -- <path>` empty, grep for `wave186` over the
   clone returns no hits, all verified before the first edit); (2) replay
   the landed commit (parent, stat, blob equality, sole-commit-for-file,
   ancestry) and walk the 19-commit parent chain from `f13d8bcef99b`;
   (3) pair the 18 allocation done seconds (tier B) with their chain
   commits (tier M), compute offsets, order and shape against the two loop
   paces; (4) tabulate the audited row's own chain with a tier per step,
   keeping its artefact's subject chain separate; (5) bound READY->LANDED
   both ways the clocks allow; (6) ranked conclusion, first = do first;
   (7) checker sub-agent re-runs brief CHECK, freshness and the full
   suite.
- **DONE-10/10:** file exists non-empty; brief CHECK
  (`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git14-wave186-landing-1212.md`
  >= 5) passes with the measured count carried on the row's READY note;
  evidence table carries the audited row id + timestamps + LANDED sha with
  tiers; >=5 dated sources inside thresholds; ranked conclusion (first = do
  first); freshness check exit 0; `git status` shows only this studies
  file added by this row (the pre-existing harness `opencode.json` edit
  predates this row, is never staged — commits name one explicit path —
  and is not committed by this row); full suite green via
  `python3 -m pytest -q`, last line on the READY note.

Stand-down: `studies/git14-wave186-landing-1212.md` did not exist before
this round (verified before the first edit, 2026-12-12: `ls` exit 2,
`git log --all -- studies/git14-wave186-landing-1212.md` empty, repo-wide
grep for `wave186` no hits), so Done-when 0 is not triggered.

## Question

The audited row t_2612121137557bb7b2 landed seat git14's study
`git14-wave174-landing-1212` in the brief's 19-row landing wave (done_at
2026-12-12T13:43:50Z-2026-12-12T13:44:47Z, this row at 2026-12-12T13:44:22Z,
leader probe 2026-12-12T13:44:47Z OPEN=0; all brief tier B, 2026-12-12).
What is this row's *own* note chain and READY->LANDED latency, was it
first-try or a FIX round, and does the wave174 flat-offset reading survive
a wave whose two loops no longer pace identically?

Freeze times, stated once: audited row filed 2026-12-12T11:37:55Z
(row-id decode, tier D); landed-commit chain
2026-12-12T13:40:06Z-2026-12-12T13:41:37Z (tier M, this run); LANDED-note
wave 2026-12-12T13:43:50Z-2026-12-12T13:44:47Z (tier B, brief); leader
probe 2026-12-12T13:44:47Z (tier B); this row (fill18) filed
2026-12-12T13:47:51Z (row-id decode, 184 s after the probe); this replay
at HEAD `a578f34023ba` (2026-12-12T15:40:04Z, tier M) on 2026-12-12,
after the probe. Other-rows context at the brief freeze (tier B, decays
immediately): scoped landed >=827 (cycle186), open >=50 and every-seat
>=1, READY rows may still be landing (git20, git11-plan), 10 fill16 rows
claimed BURST brief-404 (mirror lag), git15 row rc125 doors failed
2026-12-12T13:43:35Z and stays claimed/open, 7 HELP-blocked rows still
blocked (git29/git41 seats carry separate blocked rows, plus a git4
READY-flipped blocked row); cited as state at the freeze only, never as
current state. git14 carries no separate blocked row in this allocation.

## Evidence boundary (read before the tables)

- **Brief-relayed only (tier B):** the LANDED-note wave window, the audited
  row's LANDED second (2026-12-12T13:44:22Z) and the other 17 allocated
  seats' done seconds, the 13:44:47Z probe, the scoped landed >=827 count,
  the open >=50 / every-seat >=1 restore, the brief-404 fill16 claim, the
  git15 rc125 failure, and the 7 HELP-blocked rows. The board is not in
  this clone, so no claim/SEEN/mirror/READY note time for the audited row
  can be read or recomputed here, and brief-404/mirror lag is NIC, named
  not guessed.
- **Git-measured (tier M, this run):** the 19-commit parent-contiguous
  chain and its clocks, the landed sha's parent/diff/blob/ancestry, the
  sole-commit-for-file fact, the uniform `B4L Fleet` author identity
  across the whole reachable repo (checked over a 40-commit sample and
  the whole block), and every commit->LANDED offset below as a derived
  M+B pairing.
- **Row-id decode (tier D):** filed seconds only, used as issue-time
  bounds (first 12 digits YYMMDDHHMMSS UTC,
  `tests/test_fill23_claim_to_land_1210.py:147-148`, 2026-12-11).
- **Trap named once:** the audited row's own artefact
  (`studies/git14-wave174-landing-1212.md`) is a study row whose subject
  is the wave174 landing, not this landing. Its clocks (filed
  2026-12-12T11:37:55Z, landed commit 2026-12-12T13:41:05Z, LANDED note
  2026-12-12T13:44:22Z) are this row's chain and must be read as such; no
  FIX second from the artefact's own subject enters this row's try-count,
  and the artefact's internal evidence must not be quoted as this row's
  try-count.

## Evidence table — audited row's own chain, graded per leg

Tiers: M = measured in git in this worktree 2026-12-12; B =
brief/hub-stated 2026-12-12, not re-measurable in clone; D = row-id
decode (derived); NIC = not in clone.

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Audited row filed (`t_261212113755...`) | 2026-12-12T11:37:55Z | D (row-id decode; also `studies/git14-wave174-landing-1212.md:4-6`) | Issue-time bound for every later leg | Claim instant — filing decode is not a claim note |
| E2 | Claim note | absent | NIC | Nothing (named, not interpolated) | Claim second, claim author |
| E3 | SEEN / BURST / mirror notes; brief-404/mirror lag | absent (no board in clone) | NIC (brief records 10 fill16 rows claimed BURST brief-404 at freeze, tier B) | Nothing (named, not interpolated) | Any check-evidence second or mirror-lag interval; whether this row was one of the 10 |
| E4 | STUDY note (FIRST-GO) | embedded in landed artefact, written before its first edit | M-text (`git14-wave174-landing-1212.md:14-24`) | The builder's own ASKS/BEST/DATA/PLAN/DONE record for this row | Its write second (only the landed commit's clock, E6) |
| E5 | READY note at/by, branch-tip sha | in-artefact line 391: `READY burst/t_2612121137557bb7b2 34cc1872344c0870f4fc05b252ed846423bdbbc1`; sha absent from clone (`git cat-file` fatal, this run) | NIC (M-negative: no `burst/t_2612121137557bb7b2` ref, object unreachable) | The row self-flagged READY with a named branch sha before its content landed | READY second, note author, the live branch head it named |
| E6 | Landed commit `e6c34ab44bf7`, parent `7a5cb772c373`, 1 file `studies/git14-wave174-landing-1212.md` +401/-0, subject names git14 + t_2612121137557bb7b2; blob `4f8ae7f01360` equals worktree file; sole commit for that file in all refs; ancestor of HEAD | committer = author 2026-12-12T13:41:05Z | M (`git show`/`hash-object` this run) | The READY'd work landed as exactly its allocated file at chain position 12 of 19 | That the hub LANDED second (E7) is this commit's second |
| E7 | Hub LANDED flip | 2026-12-12T13:44:22Z; commit->LANDED proxy 197 s (derived M+B) | B | Seat drained at this second; 11th of 18 allocated flips in the wave (git2 first at 13:43:50Z) | READY->LANDED latency (see bound below) |
| E8 | Leader probe OPEN=0 for git14 | 2026-12-12T13:44:47Z; 25 s after E7 (derived B) | B | Landing drained the seat; not a reversal | State after 2026-12-12T13:44:47Z |
| E9 | This fill18 row filed (`t_261212134751...`) | 2026-12-12T13:47:51Z, 184 s after E8 | D | Refill followed the zero reading within seconds | Any causal claim beyond timing |

Missing by name (NIC, never interpolated): claim note, SEEN note, mirror
notes (and with them any brief-404/mirror-lag interval), READY note
(second, author, live branch sha), and any FIX note for the audited row.
Without the READY second, filed->LANDED (E1->E7, 7587 s derived) cannot
be split into build, check and land-wait sub-legs.

### The full wave chain (git-measured, this run)

Walking forward from `f13d8bcef99b` gives exactly 19 commits, one
parent-contiguous chain, 2026-12-12T13:40:06Z-2026-12-12T13:41:37Z
(span 91 s), author clock = committer clock on all 19, inter-commit gaps
3-9 s (mean 5.06 s). `e6c34ab44bf7` is position 12 of 19 by ancestry. The
chain is closed independently of the brief's count at both ends: the
preceding commit (`43a2505e042e`, 2026-12-12T12:40:05Z) precedes position
1 by 3601 s with **zero** commits in the gap (measured this run) and the
next commit (`eca83e91e434`, git20-wave174, 2026-12-12T13:54:57Z) begins
800 s after position 19 — both far outside the chain's own rhythm, so the
19 commits are the whole block. The brief's "landed 19 git rows" count
matches the measured chain exactly, one row stronger than wave174's
brief-count-only closure.

Subject cohorts inside the one lander block are mixed across four refill
cohorts: 6 wave174 fill16 studies (git23, git17, git26, git14, git38,
git25), 9 wave175 fill23 studies (git32, git41, git8, git5, git44, git50,
git29, git35, git47), 1 wave176 fill8 study (git43), 2 wave181 fill2b
studies (git2, git4) — plus the 19th commit, git11-wave176 (fill8, row
t_26121212021398c545) at position 2, which carries no LANDED second in
this allocation. The brief's "wave186" label names the refill cohort, not
the subject wave; row id is the only stable join key, again.

The 11th seat of the block is this row's seat: `e6c34ab44bf7` sits at
position 12 of 19 and is the 11th of the 18 allocated flips (the one-off
between the two ranks is git11 at position 2, unallocated).

### The 18 paired offsets (derived M+B, this run)

This row's allocation names 18 of the 19 seats with LANDED seconds
(tier B); pairing each with its chain commit (tier M) gives n=18 points,
derived 2026-12-12 by `python3` this run:

| alloc rank | seat | commit (M) | LANDED (B) | offset |
|---|---|---|---|---|
| 1 | git2 | 13:40:06 | 13:43:50 | 224 s |
| — | git11 | 13:40:13 | (not allocated) | — |
| 2 | git23 | 13:40:22 | 13:43:56 | 214 s |
| 3 | git32 | 13:40:28 | 13:43:59 | 211 s |
| 4 | git41 | 13:40:33 | 13:44:02 | 209 s |
| 5 | git8 | 13:40:36 | 13:44:05 | 209 s |
| 6 | git17 | 13:40:39 | 13:44:07 | 208 s |
| 7 | git26 | 13:40:43 | 13:44:11 | 208 s |
| 8 | git5 | 13:40:47 | 13:44:13 | 206 s |
| 9 | git44 | 13:40:52 | 13:44:17 | 205 s |
| 10 | git50 | 13:40:59 | 13:44:19 | 200 s |
| 11 | git14 | 13:41:05 | 13:44:22 | 197 s |
| 12 | git38 | 13:41:11 | 13:44:26 | 195 s |
| 13 | git29 | 13:41:16 | 13:44:30 | 194 s |
| 14 | git35 | 13:41:20 | 13:44:33 | 193 s |
| 15 | git47 | 13:41:24 | 13:44:37 | 193 s |
| 16 | git4 | 13:41:28 | 13:44:42 | 194 s |
| 17 | git43 | 13:41:33 | 13:44:44 | 191 s |
| 18 | git25 | 13:41:37 | 13:44:47 | 190 s |

Band 190-224 s, span 34 s. Three facts survive the full pairing:

1. **Order is preserved for all 18 pairings, a fifth wave running.**
   Allocated commit rank equals allocated flip rank for every seat — zero
   rank inversions, measured not assumed — repeating wave34's, wave37's
   and wave174's measured property.
2. **The offset tapers, 224->190 s, and the cause is measured, not
   assumed.** The taper is monotone except one 1-s wobble (git47 193 s ->
   git4 194 s); order holds even there. Pacing: the commit loop spans 91 s
   over 18 gaps (mean 5.06 s) while the flip loop spans 57 s over 17 gaps
   (mean 3.35 s). The flip loop runs ~1.5x faster than the commit loop, so
   the flip loop gains ~1.7 s per commit across the wave — the observed
   34 s taper, direction and scale both consistent with the pace ratio.
   Wave37 tapered the other way's twin: commit loop mean 14.5 s vs flip
   5.9 s gave the 493->274 s drift; this wave has the same structural
   cause (flip loop faster) at a smaller pace gap. Wave174, with both
   loops paced at mean 2.7 s, held flat at 149-155 s. The shape follows
   the **ratio** of loop paces, not the absolute speed — which is why no
   single wave's median generalizes.
3. **Every offset is positive (min 190 s).** The flip loop never outruns
   the commit loop's start: every LANDED second follows its commit, so the
   commit->LANDED proxy is a floor-shaped quantity this wave (see latency).

### Latency (derived 2026-12-12, `python3` this run)

| Measure | Value | Reading |
|---|---|---|
| filed (D, 2026-12-12T11:37:55Z) -> landed commit (M, 13:41:05Z) | 7390 s (123.2 min) | issue-to-commit, includes builder work + READY wait |
| filed (D) -> LANDED note (B, 13:44:22Z) | 7587 s (126.5 min) | issue-to-land, includes the landing pass |
| git14 commit (M) -> LANDED note (B) | 197 s | proxy; floor-shaped this wave (see bound below); mid-late in the 190-224 s band |
| LANDED note (B, 13:44:22Z) -> probe (B, 13:44:47Z) | 25 s | flip-to-zero-reading interval |

The true READY->LANDED latency for the **content** (the in-artefact READY
line, E5) is **a floor, and this wave decides the sign the predecessors
could not**: the READY line ships inside the landed blob, so the content
was READY-flagged at or before the landed commit (2026-12-12T13:41:05Z,
E6), and the flip (E7) is 197 s after that commit, with all 18 offsets in
the block positive (Finding 3). Hence content-READY->LANDED = 197 s +
(post-READY check/commit/push wait) >= 197 s, under **both** clock
hypotheses — preserved-clock (author clock = the row's own commit clock)
and lander-stamped (author clock = the lander's chain stamp) — because the
bound comes from the blob's contents and the sign of the offset, not from
which process set the clock. The predecessor waves had to leave the bound
undecidable (e.g. `studies/git14-wave37-landing-1212.md:250-259`,
2026-12-12, and wave174's same reading) because they pinned it to the
clock hypothesis; this row pins it to the artefact instead.

What remains unmeasured, named not guessed: the hub READY note's second
(NIC). If the hub note was posted at the same instant as the in-file
READY line, note->LANDED >= 197 s as above; if it was posted after the
commit, the bound flips and the predecessor's undecidable case returns for
the note clock. Either way, quoting "READY->LANDED = 197 s" as a measured
value would be inventing the READY time; the honest form is ">= 197 s for
the content flag, note second NIC".

### First-try status

For the **audited row itself**: the brief allocation names no FIX for
t_2612121137557bb7b2, the artefact carries its own STUDY note and CHECK
section and no own-FIX residue
(`git14-wave174-landing-1212.md:14-24,365-397`, 2026-12-12 — its only FIX
narrative is the subject's, trap above), and the landed diff is a single
new file with no rebase residue. So: **first-try landing at artefact +
brief level**, with the per-note chain (any SEEN/mirror/FIX notes before
READY) unresolved in clone. Kit rule K05 (a new READY required after a
FIX, `burst/KIT_PREAMBLE.txt:28`, 2026-12-12) has no evidenced FIX to
answer for this row. Brief-404/mirror lag is NIC either way: with no
mirror note in the clone there is no interval to measure, and the
filed->commit leg (7390 s) is a long builder-turn-plus-wait interval —
the brief records 10 fill16 rows claimed BURST brief-404 at freeze
(tier B), and this row is a fill16 row, so mirror-lag-era delay is
**consistent** with the leg's length but not proved by it; the 10-row
membership is not readable in clone. (This row's own brief was readable
at claim; that proves nothing about the audited row's mirror leg.)

## Findings

1. **Position 12 of 19 commits, 11th of 18 allocated flips.** The audited
   commit is position 12 of 19 by parentage (M, this run), its brief
   LANDED second 2026-12-12T13:44:22Z is the 11th of the 18 allocated
   seats (git11 at position 2 is unallocated, hence the one-off between
   the two ranks), and its 197 s proxy sits mid-late in the 190-224 s
   band. Chain position predicts its LANDED order exactly here (Finding
   2) but proves nothing about latency.
2. **Order is preserved for all 18 pairings, a fifth wave running.**
   Allocated commit rank = allocated flip rank with zero rank inversions
   (M+B, n=18, this run), repeating wave34's, wave37's and wave174's
   measured property — and still not a latency: order holds while the
   offsets taper (Finding 3).
3. **The offset tapers 224->190 s (span 34 s), and the taper's cause is
   the pace ratio.** Flip loop mean gap 3.35 s (57 s span) vs commit loop
   mean gap 5.06 s (91 s span): the faster flip loop closes ~1.7 s per
   commit, matching the observed 34 s taper. Wave37 drifted 493->274 s
   with the same structural cause at a wider pace gap
   (`studies/git14-wave37-landing-1212.md`, 2026-12-12); wave174 held
   flat 149-155 s with both loops at mean 2.7 s
   (`studies/git14-wave174-landing-1212.md:199-213`, 2026-12-12). Shape is
   a function of the two paces, so a flat wave and a taper wave need
   different reporting, never one median.
4. **READY->LANDED gains a decidable floor for the content flag.**
   >= 197 s, from the blob's own READY line plus 18 positive offsets —
   the sign no longer depends on the undecidable clock hypothesis. The
   stamp every predecessor ranked first is still absent: `enqueued_at`
   has zero hits in `superleader/` or `tools/` (grep, this run,
   2026-12-12; it survives only as study prose), so the durable per-row
   clock record — including the hub READY second, the one NIC leg —
   remains unbuilt.
5. **Author = committer on all 19 chain commits, gaps 3-9 s, identity
   uniform `B4L Fleet` across the whole reachable repo.** Nineteen seats
   do not commit in that cadence; these clocks are
   one sequential process's stamps. The identity gives no signal on the
   preserved-vs-stamped question (every commit in the repo carries it,
   measured this run), which is why the bound is pinned to the blob
   instead (Finding 4). Quoting these clocks as agent READY times repeats
   the artefact error.
6. **Zero-at-probe closes the loop in 25 s, refill in 184 s.** LANDED
   2026-12-12T13:44:22Z -> probe OPEN=0 2026-12-12T13:44:47Z -> this
   fill18 row filed 2026-12-12T13:47:51Z (E7/E8/E9). The probe sampled at
   the same second as the wave's last flip; the refill trigger fired on
   the zero reading faster than the wave174 cycle (512 s + 86 s) and the
   wave37 cycle (212 s + 22 s).
7. **The block mixes four refill cohorts plus one unallocated row.** Six
   wave174 fill16, nine wave175 fill23, one wave176 fill8, two wave181
   fill2b studies, and git11-wave176 (fill8) at position 2 with no
   allocated LANDED second. The "wave186" label names the refill cohort;
   row id is the only stable join key (same rule as wave174's Finding 7e).
8. **A READY row landed 800 s after the block, corroborating the brief's
   forecast.** git20-wave174 (fill16, row t_261212113801a266a3) is commit
   `eca83e91e434` at 2026-12-12T13:54:57Z (M, this run) — 800 s after
   chain position 19 and 790 s after the probe. The brief stated "READY
   rows may still be landing (git20, git11-plan)" at freeze (tier B);
   git11's commit is inside the block at position 2, and git20's landing
   is the measured confirmation. Its LANDED second is not in this
   allocation, so it adds no offset point.
9. **Honest negatives:** (a) no claim/SEEN/mirror/READY/FIX note time for
   the audited row is claimed — absent from clone, so brief-404/mirror lag
   is unmeasurable here, not zero, and the 10-row membership is named
   not inferred; (b) branch-tip (pre-land) sha identity is unverified —
   the READY-named sha `34cc1872344c` is unreachable in clone
   (`git cat-file` fatal), so patch equivalence (sole commit, single-file
   diff, blob equality) is what is proved; (c) the 1 unallocated chain
   seat (position 2, git11) has no LANDED second in this allocation, so
   the band is an 18-point band, not 19; (d) the audited row's artefact
   is a study of the wave174 landing, not of this landing, and its
   internal evidence must not be quoted as this row's try-count (trap
   above); (e) `enqueued_at` remains unbuilt code — the Finding-1 debt
   carried by eight measured waves now includes this one.

## Ranked conclusion (first = do first)

1. **Stamp one clock line per landed row at landing** — READY note time,
   branch sha, landed sha + clocks, LANDED note time, chain position —
   in the landing pass snapshot loop (`superleader/landing_process.py`
   `process_queue`, def :973, snapshot loop :983-1015; per-row `RowResult`
   :347-366 carries row/branch/sha but no timestamp, read this run) with a
   test asserting the fields are emitted per row (red first, then green).
   Nine measured waves now carry the same missing per-row clock
   (wave27, wave28, wave30, wave31, wave34, wave35, wave37, wave174,
   this one), and wave186 sharpens why: the
   content-READY floor is decidable only because the READY line rides
   inside the landed blob — a record, not a clock. A per-row stamp turns
   every later wave's order, shape and latency into a lookup instead of a
   re-derived bound, and settles the one NIC leg (the hub READY second).
2. **Report wave lag as band + named shape + pace cause, never one
   median.** Here taper 224->190 s (n=18) because the flip loop runs ~1.5x
   the commit loop's pace; wave174 was flat 149-155 s (n=16) at equal
   pace; wave37 drifted 493->274 s (n=23) at a wider pace gap. Segment by
   pacing regime before quoting speed, print both loop gaps beside any
   band, and name the shape — a median over any of these waves describes
   no actual row.
3. **Join waves by row id, never by wave label.** One lander block here
   mixes four refill cohorts and an unallocated 19th row under a "wave186"
   refill label (2026-12-12); the commit-subject row id is the only
   stable key. Print both labels beside any wave claim or the census
   silently mixes cohorts (Finding 7; same rule as wave174's ranked
   conclusion 3).
4. **Quote READY->LANDED as a floor with its hidden gap named**
   (>= 197 s for the content flag, plus the unmeasured post-READY
   check/commit/push wait; hub-note second NIC), never as the bare proxy.
   Issue-to-land 7587 s is turn time — this row's 7390 s issue-to-commit
   leg is consistent with a mirror-lag-era start per the brief's 10-row
   fill16 brief-404 claim but proves nothing about it — not lander wait.
5. **Verify landed shas by diff, not by brief:** sole commit for the
   file, parent diff = the one allocated file, blob equality — as done
   here for `e6c34ab44bf7...`. PASS-ID is stated as PASS-ID;
   byte-equality against the dead branch patch is NIC (E5).

First executable step (this cycle, no behaviour change): add the
Finding-1 log line in the landing snapshot loop with its red-first test;
it makes the next wave's order, shape and latency decidable from records
alone and closes Finding 4's NIC leg.

## Sources

| # | Source | Date | Class / used for |
|---|---|---|---|
| S1 | fill18 brief for this row (allocation: git14 row t_2612121137557bb7b2 done 2026-12-12T13:44:22Z; wave 13:43:50-13:44:47; probe 13:44:47 OPEN=0; 19 rows landed; scoped landed >=827 cycle186; open >=50; every-seat >=1; git20/git11-plan READY; 10 fill16 rows BURST brief-404; git15 rc125; 7 HELP-blocked) | 2026-12-12 | method (2y) — E7, E8, freeze context |
| S2 | This run's git replay at HEAD `a578f34023ba` (19-commit parent chain 13:40:06-13:41:37, `e6c34ab44bf7` parent/stat/blob/ancestry, sole commit for the landed file, 18 paired offsets, neighbours 43a2505e 12:40:05Z and eca83e91 13:54:57Z, uniform fleet author identity, READY sha unreachable) | 2026-12-12 | tool (60d) — E5-negative, E6, chain, latencies |
| S3 | Audited row's landed artefact `studies/git14-wave174-landing-1212.md` (own STUDY note lines 14-24; CHECK/READY lines 365-397) | 2026-12-12 | tool (60d) — E1, E4, E5, first-try |
| S4 | `studies/git14-wave37-landing-1212.md` (wave37 drift 493->274 s; bounded-latency lines 250-259) | 2026-12-12 | tool (60d) — Findings 3-4 method, latency bound form |
| S5 | `studies/git14-wave174-landing-1212.md` (flat band 149-155 s lines 199-213; undecidable-bound and test_study_door.py-absent precedents) and `studies/git14-wave34-landing-1212.md` (order-preservation property, lines 189, 253) | 2026-12-12 | tool (60d) — Findings 2-3 method, latency form |
| S6 | `superleader/landing_process.py` (`process_queue` :973, snapshot loop :983-1015, `RowResult` :347-366) and `superleader/land_gate.py` (`decide()` :110-159; FIX-after-READY hold; READY sha-prefix leg); `enqueued_at` zero hits in `superleader/` this run | 2026-12-10 | tool (60d) — gate rule form, Finding 1/4 |
| S7 | `burst/KIT_PREAMBLE.txt` FIRST-GO line 16 and K05 line 28 (FIX after READY voids landability until a new READY) | 2026-12-12 | method (2y) — STUDY-note form, first-try reading |
| S8 | `tools/study_freshness_check.py` (60d tool / 2y method thresholds, lines 30, 65-70, 76-77; reference date from the Date line) | 2026-12-10 | tool (60d) — source classes above |
| S9 | `tests/test_fill23_claim_to_land_1210.py:147-148` (row-id decode: first 12 digits YYMMDDHHMMSS UTC, validated 2026-12-10) | 2026-12-11 | method (2y) — E1, E9 filed seconds |

9 dated sources; tool sources S2-S6, S8 within 60 days of 2026-12-12,
method sources S1, S7, S9 within 2 years. Hub note seconds
(claim/SEEN/mirror/READY/FIX-author for the audited row) are absent
(NIC) wherever graded above; nothing hub-side was re-measured in this
clone, and no number above rests on an invented timestamp.

## CHECK

`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git14-wave186-landing-1212.md`
must be >= 5; `python3 tools/study_freshness_check.py
studies/git14-wave186-landing-1212.md` exit 0; `git status` shows only
this file added by this row. Measured counts are carried on the row
READY note (pasting the freshness summary here would add dated lines and
inflate the brief grep count).

## Row note (for row t_261212134751faadf2)

- Stand-down (done-when 0): checked 2026-12-12 before the first edit —
  `studies/git14-wave186-landing-1212.md` absent (`ls` exit 2);
  `git log --all -- studies/git14-wave186-landing-1212.md` empty;
  repo-wide grep for `wave186` no hits; no sibling landing stands this
  row down.
- Common audit: this row's audited row t_2612121137557bb7b2 landed
  commit e6c34ab44bf7 at 2026-12-12T13:41:05Z, LANDED note
  2026-12-12T13:44:22Z, commit->LANDED proxy 197 s, first-try at
  artefact + brief level (no FIX evidenced); READY->LANDED floored at
  197 s for the content flag (hub READY second NIC, READY-named sha
  34cc1872344c unreachable in clone). Wave offsets taper 224->190 s
  (n=18, one 1-s wobble), zero rank inversions; flip loop ~1.5x commit
  loop pace. This row's own chain: filed 2026-12-12T13:47:51Z (D);
  claim/SEEN notes NIC (no board in clone); READY note below; LANDED
  NIC (after this turn).
- Winner: stamp one clock line per landed row at landing (option 1,
  ranked conclusion) — per-row READY/LANDED clocks + chain position in
  the landing snapshot loop, red-first test.
- CHECK outputs (checker run, 2026-12-12): brief CHECK
  `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git14-wave186-landing-1212.md`
  -> 73, exit 0; freshness -> exit 0, dated=12, oldest=2026-12-10,
  reference=2026-12-12; suite -> 5093 passed, 4 skipped, 312 xfailed.

## FILES

studies/git14-wave186-landing-1212.md (new, this file only)

READY burst/t_261212134751faadf2 b70d72ef9d8ade4ad50d9b7155875527b4adf555