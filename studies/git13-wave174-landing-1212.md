# git13 wave174 landing 2026-12-12: position 13 of 17, the READY sha is not the landed object (cat-file rc=128), offset 150 s mid-band, and a cross-row clock graft inside the artefact's own E9

Slug: `git13-wave174-landing-1212` · Date: 2026-12-12 · Seat: git13 ·
This row: t_261212113753b89cd0 · Audited row: t_261212103351917d3d
(`git13-pool-health-blocked-row-triage-1212` [fill38], LANDED 2026-12-12T11:27:49Z
per brief, position 13 of the 17-commit lander chain by git ancestry, this run)

FILES: studies/git13-wave174-landing-1212.md (new, this study only)

Scope note: `opencode.json` carries a pre-existing unstaged harness edit in
this worktree (2026-12-12). It predates this row, is restored before commit,
and is not committed by this row; only this file is staged.

## STUDY note (5 parts, before any edit, per FIRST-GO)

- **ASKS:** One study (15-60 min) from hub row/note evidence for seat git13,
  zeroed by the 2026-12-12 11:27Z landing wave (burst_lander landed 17 git
  rows, done_at 2026-12-12T11:27:20Z-11:28:00Z per brief; leader probe
  2026-12-12T11:36:29Z OPEN=0): the audited row's own note chain
  (claim/SEEN/mirror -> READY at/by/sha -> LANDED note sha/at), READY->LANDED
  latency, first-try or FIX-rounds, then >=5 dated sources + a ranked fleet
  lesson (first = do first). Stand-down if this file landed first from another
  row. Note the separate blocked row (E9/P1 below). Cite row ids + note
  timestamps; state freeze times; never invent numbers.
- **BEST:** Extend, do not rebuild. The landed artefact itself
  (`studies/git13-pool-health-blocked-row-triage-1212.md`, landed commit
  `fc6100997d66`, 2026-12-12) is the audited row's deliverable; the closest
  predecessor method is the same seat's wave37 study (2026-12-12, n=23 paired
  offsets, offset drifts 493->274 s) re-tested on this wave's own 17-commit
  chain and 16 brief-timed commit->LANDED pairings, plus the sibling wave174
  studies (git14, git17, git23, git25) for cross-checking every number that
  only they quote. No new tool; no hub second is upgraded to measured.
  `tools/test_study_door.py` named by FIRST-GO does not exist in this clone
  (`tools/` holds only `study_freshness_check.py`, verified this run), so this
  in-file note is the FIRST-GO record, as predecessors recorded.
- **DATA:** Measured 2026-12-12 in this worktree at HEAD
  `a963a122f71fda5170671d0d5bd1a6746c87bc08` (committer 2026-12-12T08:41:37-05:00
  = 13:41:37Z, the git25 wave174 study). Landed commit
  `fc6100997d66ac96c7b168dfef7f91b145e9e10b` (author = committer
  2026-12-12T11:25:19Z) is an ancestor of HEAD (merge-base rc=0), names seat
  git13 + the audited row id, changes exactly 1 file (+281, the allocated
  study), and its blob equals the worktree file. The 17 commits from
  `73d5c28ac1de` (2026-12-12T11:24:45Z, first) to `39161636312c`
  (2026-12-12T11:25:28Z, last) form one parent-contiguous chain (measured this
  run), audited commit at position 13. Brief-stated (tier B): wave done_at
  2026-12-12T11:27:20Z-11:28:00Z, audited row done 2026-12-12T11:27:49Z,
  leader probe 2026-12-12T11:36:29Z OPEN=0, scoped landed >=768 (cycle174),
  open restored >=50 and every-seat >=1, 7 HELP-blocked rows still blocked
  (git13/21/28 seats named). No board DB in clone, so claim, SEEN, mirror,
  READY-note and FIX-author seconds for the audited row are absent (NIC) and
  brief-404/mirror lag cannot be measured from the clone.
- **PLAN:** (1) stand-down check (file absent before this round: `ls` exit 2
  and `git log --all -- <path>` empty, grep measured before the first edit);
  (2) replay the landed commit (parent, stat, blob equality,
  sole-commit-for-file, ancestry) and `git cat-file` the READY-note sha;
  (3) walk the 17-commit parent chain from `9590ec7096e6` and re-measure the
  boundary clocks (a sibling's prose figure disagreed with the object);
  (4) pair the 16 allocation done seconds (tier B) with their chain commits
  (tier M), compute offsets, order and inversions; (5) tabulate the audited
  row's own chain with a tier per step, keeping its artefact's subject chain
  separate and re-checking the artefact's own cross-row citations (E9);
  (6) bound READY->LANDED both ways the clocks allow; (7) ranked conclusion,
  first = do first; (8) checker re-runs brief CHECK, freshness and the full
  suite on the final file.
- **DONE-10/10:** file exists non-empty; brief CHECK
  (`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git13-wave174-landing-1212.md`
  >= 5) passes with the measured count carried on the row's READY note;
  evidence table carries the audited row id + timestamps + LANDED sha with
  tiers; >=5 dated sources inside thresholds; ranked conclusion (first = do
  first); freshness check exit 0; `git status` shows only this studies file
  added by this row (the pre-existing harness `opencode.json` edit predates
  this row, is left untouched by the commit, and is restored before commit as
  predecessors recorded); full suite green via `python3 -m pytest -q`, last
  line on the READY note.

Stand-down: `studies/git13-wave174-landing-1212.md` did not exist before
this round (verified before the first edit: `ls studies/git13-wave174-landing-1212.md`
exit 2; `git log --all -- studies/git13-wave174-landing-1212.md` empty; grep
for `git13-wave174` over the clone returns no cohort file for this slug), so
Done-when 0 is not triggered. 514 studies existed at the start; this slug is
new (no reuse).

## Question

The audited row t_261212103351917d3d landed seat git13's study
`git13-pool-health-blocked-row-triage-1212` in the brief's 17-row landing
wave (done_at 2026-12-12T11:27:20Z-11:28:00Z, this row at 2026-12-12T11:27:49Z,
leader probe 2026-12-12T11:36:29Z OPEN=0; all brief tier B, 2026-12-12). What
is this row's *own* note chain and READY->LANDED latency, was it first-try or
a FIX round, and what does this wave add to the pooled-break reading when the
READY sha the seat published is not the object the lander landed?

Freeze times, stated once: audited row filed 2026-12-12T10:33:51Z
(row-id decode `261212103351`, tier D); landed-commit chain
2026-12-12T11:24:45Z-11:25:28Z (tier M, this run) bracketed by `9590ec7096e6`
at 2026-12-12T10:24:40Z (base parent, M) and `94b3a106dde5` at
2026-12-12T11:30:23Z (next commit, M); LANDED-note wave 2026-12-12T11:27:20Z-
11:28:00Z (tier B, brief); leader probe 2026-12-12T11:36:29Z (tier B); this
row (fill16) filed 2026-12-12T11:37:53Z (row-id decode, 84 s after the probe);
this replay at HEAD `a963a122f71f` after the probe. Other-rows context at the
brief freeze (tier B, decays immediately): scoped landed >=768 (cycle174),
open restored >=50 and every-seat >=1, 7 HELP-blocked rows still blocked
(git13/21/28 among them), git4 READY-flipped, git11's 17th landed seat still
holds a queued row (not zero); cited as state at the freeze only, never as
current state. git13 carries a separate blocked row in this allocation
(t_26121102215729bced, P1): the brief lists blocked seats as git13/21/28.

## Evidence boundary (read before the tables)

- **Brief-relayed only (tier B):** the LANDED-note wave window, the audited
  row's LANDED second (2026-12-12T11:27:49Z) and the other 15 allocated
  seats' done seconds, the 11:36:29Z probe, the scoped landed >=768 count, the
  open >=50 / every-seat >=1 restore, and the 7 HELP-blocked rows. The board
  is not in this clone, so no claim/SEEN/mirror/READY note time for the
  audited row can be read or recomputed here, and brief-404/mirror lag is NIC,
  named not guessed.
- **Git-measured (tier M, this run):** the 17-commit parent-contiguous chain
  and its clocks, the landed sha's parent/diff/blob/ancestry, the
  sole-commit-for-file fact, the READY-note sha's absence (`git cat-file -t`
  rc=128), and every commit->LANDED offset below as a derived M+B pairing.
- **Row-id decode (tier D):** filed seconds only, used as issue-time bounds
  (first 12 digits YYMMDDHHMMSS UTC,
  `tests/test_fill23_claim_to_land_1210.py:147-148`, 2026-12-12).
- **Trap named once:** the audited row's own artefact
  (`studies/git13-pool-health-blocked-row-triage-1212.md`) is a study row whose
  subject is blocked-row triage, not this landing. Its clocks (filed
  2026-12-12T10:33:51Z, landed commit 2026-12-12T11:25:19Z, LANDED note
  2026-12-12T11:27:49Z) are this row's chain and must be read as such; no FIX
  second from the artefact's own subject (its blocked row t_26121102215729bced)
  enters this row's try-count, and the artefact's internal evidence must not
  be quoted as this row's try-count. Conversely the artefact's own cross-row
  chains (its E9, the fill24b done row) ARE inside the audit scope below.

## Evidence table — audited row's own chain, graded per leg

Tiers: M = measured in git in this worktree 2026-12-12; B =
brief/hub-stated 2026-12-12, not re-measurable in clone; D = row-id decode
(derived); NIC = not in clone.

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Audited row filed (`t_261212103351...`) | 2026-12-12T10:33:51Z | D (row-id decode; also `studies/git13-pool-health-blocked-row-triage-1212.md:97`) | Issue-time bound for every later leg | Claim instant — filing decode is not a claim note |
| E2 | Claim note | absent | NIC | Nothing (named, not interpolated) | Claim second, claim author |
| E3 | SEEN / BURST / mirror notes; brief-404/mirror lag | absent (no board in clone) | NIC | Nothing (named, not interpolated) | Any check-evidence second or mirror-lag interval |
| E4 | STUDY note (FIRST-GO) | embedded in landed artefact, written before its first edit | M-text (`git13-pool-health-...md:17-58`) | The builder's own ASKS/BEST/DATA/PLAN/DONE record for this row | Its write second (only the landed commit's clock, E6) |
| E5 | READY note at/by + branch-tip sha | text present in artefact (`...:278`: `READY burst/t_261212103351917d3d 4bdd0f22684a9e48772c7c8443c4534622915a9e`); note second and author absent; branch ref gone from clone refs; the sha's object is absent (`git cat-file -t 4bdd0f22...` rc=128) | NIC for second/author; M-negative for the object | The READY leg exists only as the precondition of landing, and the sha it named is NOT the landing object (E6) | READY second, author, or that the READY sha survived anywhere in this clone |
| E6 | Landed commit `fc6100997d66ac96c7b168dfef7f91b145e9e10b`, parent `f81ced289d49c27085d74e920ad3a9b72898821e` (git20, E12), 1 file `studies/git13-pool-health-blocked-row-triage-1212.md` +281/-0, subject names git13 + t_261212103351917d3d; blob `9d0a7c0509dd5e50ba86f2d05cb8ed59f7df5cb9` equals the worktree file and the HEAD blob; sole commit for that file in all refs; ancestor of HEAD (merge-base rc=0) | committer = author 2026-12-12T11:25:19Z (B4L Fleet) | M (`git show`/`cat-file` this run) | The READY'd work landed as exactly its allocated file at chain position 13 of 17 | That the hub LANDED second (E7) is this commit's second |
| E7 | Hub LANDED flip | 2026-12-12T11:27:49Z; commit->LANDED proxy 150 s (derived M+B) | B | Seat drained at this second; 12th of the 16 allocated flips in the wave (git25 first at 11:27:20Z) | READY->LANDED latency (see bound below) |
| E8 | Leader probe OPEN=0 for git13 | 2026-12-12T11:36:29Z; 520 s after E7 (derived B) | B | Landing drained the seat; not a reversal | State after 2026-12-12T11:36:29Z |
| E9 | This fill16 row filed (`t_261212113753...`) | 2026-12-12T11:37:53Z, 84 s after E8 | D | Refill followed the zero reading within seconds | Any causal claim beyond timing |

Missing by name (NIC, never interpolated): claim note, SEEN note, mirror
notes (and with them any brief-404/mirror-lag interval), READY note second and
author, the branch-tip sha as a live object, and any FIX note for the audited
row. Without the READY second, filed->LANDED (E1->E7, 3238 s derived) cannot
be split into build, check and land-wait sub-legs.

### The full wave chain (git-measured, this run)

Walking forward from `9590ec7096e6` (git2's SL-C commit, 2026-12-12T10:24:40Z)
gives exactly 17 commits, one parent-contiguous chain, 2026-12-12T11:24:45Z-
11:25:28Z (span 43 s), author clock = committer clock on all 17 (all
`B4L Fleet`; 0 mismatches this run), inter-commit gaps 2-5 s
(5, 5, 2, 3, 2, 3, 3, 3, 2, 2, 2, 2, 3, 2, 2, 2). `fc6100997d66` is position
13 of 17 by ancestry. The chain is closed independently of the brief's count
at both ends: the base parent `9590ec7096e6` ends 3605 s before position 1
(10:24:40Z -> 11:24:45Z) and the next commit `94b3a106dde5`
(2026-12-12T11:30:23Z, a Feed row) begins 295 s after position 17 — the last
gap is far outside the chain's own rhythm, so position 17 is the chain's last
commit in this block. Positions 9 (git12, `83dde6b0c698`) and 10 (git11,
`689241799452`) are SL-PLAN commits interleaved in the same lander block, not
pool-health studies; row id is the only stable join key.

Subject cohorts inside the one lander block are mixed: 15 pool-health studies
(fill38, cycle 168 replacements) plus 2 SL-PLAN rows (git11, git12). The
brief's "wave174" label names the refill cohort, not the subject wave; row id
is the only stable join key.

### The 16 paired offsets (derived M+B, this run)

This row's allocation names 16 of the 17 seats with LANDED seconds (tier B);
pairing each with its chain commit (tier M) gives n=16 points, derived
2026-12-12 this run:

| pos | seat | commit (M) | LANDED (B) | offset |
|---|---|---|---|---|
| 1 | git25 | 11:24:45 | 11:27:20 | 155 s |
| 2 | git26 | 11:24:50 | 11:27:22 | 152 s |
| 3 | git16 | 11:24:55 | 11:27:24 | 149 s |
| 4 | git38 | 11:24:57 | 11:27:27 | 150 s |
| 5 | git22 | 11:25:00 | 11:27:29 | 149 s |
| 6 | git21 | 11:25:02 | 11:27:32 | 150 s |
| 7 | git17 | 11:25:05 | 11:27:34 | 149 s |
| 8 | git24 | 11:25:08 | 11:27:37 | 149 s |
| 9 | git12 | 11:25:11 | 11:27:40 | 149 s |
| 11 | git28 | 11:25:15 | 11:27:44 | 149 s |
| 12 | git20 | 11:25:17 | 11:27:47 | 150 s |
| 13 | git13 | 11:25:19 | 11:27:49 | 150 s |
| 14 | git23 | 11:25:22 | 11:27:52 | 150 s |
| 15 | git18 | 11:25:24 | 11:27:55 | 151 s |
| 16 | git14 | 11:25:26 | 11:27:57 | 151 s |
| 17 | git30 | 11:25:28 | 11:28:00 | 152 s |

Band 149-155 s, span 6 s. Three facts survive the full pairing: (1) commit
order equals LANDED order for all 16 — zero inversions, measured not assumed,
a fifth wave running; (2) the offset is flat across the whole wave (149-155 s,
one 6 s band): the commit loop spans 43 s over 16 gaps (mean 2.7 s) while the
flip loop spans 40 s over 15 allocated gaps (mean 2.7 s), so the two loops are
paced identically and the offset cannot drift — contrast wave37, where the
commit loop (mean gap 14.5 s) ran ~2.5x slower than the flip loop (mean gap
5.9 s) and the offset drifted 493->274 s (`studies/git13-wave37-landing-1212.md:114-118`,
2026-12-12); (3) constant clock skew and fixed batch delay both survive this
wave (they are indistinguishable when the gaps match), which is exactly why
the per-row stamp (Finding 1) is needed.

### Latency (derived 2026-12-12, `python3 -c` this run)

| Measure | Value | Reading |
|---|---|---|
| filed (D, 2026-12-12T10:33:51Z) -> landed commit (M, 11:25:19Z) | 3088 s | issue-to-commit, includes builder work + READY wait |
| filed (D) -> LANDED note (B, 11:27:49Z) | 3238 s (54.0 min) | issue-to-land, includes the landing pass |
| git13 commit (M) -> LANDED note (B) | 150 s | proxy only (see bound below); mid-band in the 149-155 s band |
| LANDED note (B, 11:27:49Z) -> probe (B, 11:36:29Z) | 520 s | flip-to-zero-reading interval |

The true READY->LANDED latency is **bounded two ways, measured neither**,
exactly as the predecessor waves found: if the landed author clock is the
original branch commit clock (preserved), READY precedes landing and
READY->LANDED <= 150 s; if the sequential 2-5 s author=committer clocks are
the lander's own chain stamps, READY precedes the cherry-pick that created
`fc6100997d66`, so READY->LANDED >= 150 s. Git alone cannot split the
readings, and here the branch-side reading is weaker than in any predecessor:
the READY-note sha `4bdd0f22...` has no object in this clone
(`git cat-file -t` rc=128), so even the branch commit's clock cannot be read
to date the READY leg. Any study quoting "READY->LANDED = 150 s" for this row
would be inventing the READY time.

### First-try status

For the **audited row itself**: the brief allocation names no FIX for
t_261212103351917d3d, the artefact carries its own STUDY note and CHECK
section and no own-FIX residue (`git13-pool-health-...md:17-58,269-274` — its
only FIX narrative is its subject's, the blocked row t_26121102215729bced,
trap above), and the landed diff is a single new file with no rebase residue.
So: **first-try landing at artefact + brief level**, with the per-note chain
(any SEEN/mirror/FIX notes before READY) unresolved in clone. Kit rule K05 (a
FIX after READY voids landability until a new READY answers it,
`burst/KIT_PREAMBLE.txt:28`, paraphrased) has no evidenced FIX to answer for
this row. Brief-404/mirror lag is NIC either way: with no mirror note in the
clone there is no interval to measure, and the filed->commit leg (3088 s) is
builder turn time dominated, not evidence of mirror delay. (This row's own
brief was readable at claim; that proves nothing about the audited row's
mirror leg.)

## Findings

1. **The READY sha is not the landed object — the two-commit shape, measured.**
   The READY note (`...:278`) names branch `burst/t_261212103351917d3d` and
   content sha `4bdd0f22684a9e48772c7c8443c4534622915a9e`; the lander's squash
   for the same row is `fc6100997d66` (M), and `git cat-file -t` on the READY
   sha fails (rc=128, this run): the seat's content commit never landed as an
   object in this clone. The READY line itself says so ("the sha above is
   this study's content commit; this READY line lands in the follow-up
   commit", `...:280-281`). Consequence: an audit that quotes the READY sha as
   the landed sha quotes a ghost. What is provable in-clone is squash
   equivalence by object — sole commit for the file, parent diff = the one
   allocated file, blob equality against the worktree and HEAD (all M) — not
   byte-equality against the dead branch patch (NIC). This is the sibling
   git23 row's rank-1 recipe (R1, `studies/git23-wave174-landing-1212.md:190`,
   2026-12-12) re-confirmed with a new measurement.
2. **A sibling study's boundary clock is 3600 s off; the object wins.** The
   git14 wave174 study closes the same chain with "the preceding commit
   (`9590ec7096e6`, 2026-12-12T11:24:40Z) ends 5 s before position 1"
   (`studies/git14-wave174-landing-1212.md:159-160`, 2026-12-12). Re-measured
   this run: `9590ec7096e6` is 2026-12-12T10:24:40Z (git2's SL-C commit), so
   the pre-chain gap is 3605 s, an hour, not "5 s inside the chain's rhythm".
   The head-closure (94b3a10, 11:30:23Z, 295 s after position 17) stands. The
   slip does not change either study's conclusion (the block is still closed
   by its own rhythm at both ends), but the same slip inside an offset table
   would fake a 60-scale band. Boundary clocks must be re-measured from the
   object, never copied from a sibling's prose — M-prose is still prose.
3. **Cross-row clock graft inside the audited artefact's own E9.** The
   artefact's fill24b done-row chain (`...:105,129-139`) attributes to row
   t_2612120340424554d2 the LANDED second 2026-12-12T03:28:48Z, the sha prefix
   `5ce4a3824090` and the leg "filed->LANDED = 232 s". All three belong to a
   different row, the fill20 row t_26121202345391d303: `5ce4a3824090f03bb...`
   is that row's lander commit at 2026-12-12T03:24:56Z with LANDED
   03:28:48Z and commit->LANDED 232 s (`studies/git13-wave29-landing-1212.md:74-76`,
   2026-12-12). The fill24b row's own clocks: filed 2026-12-12T03:40:42Z (D),
   lander commit `dbef623261f5926439036e26136b0c3701c5a1c9` at
   2026-12-12T04:24:30Z (M, verified this run), LANDED 2026-12-12T04:27:01Z
   (B, `studies/git13-wave32-landing-1212.md:24`), commit->LANDED 151 s,
   filed->LANDED 2779 s. The graft came from citing wave29's E4/E7 lines
   without the row-id join. A study row quoting a relative row's chain must
   print the row id beside every borrowed second — the same "join by row id,
   never by label" rule the cohort applies to wave labels.
4. **Position 13 of 17 commits, 12th of 16 allocated flips, offset mid-band.**
   The audited commit is position 13 of 17 by parentage (M), its brief LANDED
   second 2026-12-12T11:27:49Z is the 12th of the 16 allocated seats (git11 at
   position 10 is unallocated, hence the one-off between the two ranks), and
   its 150 s proxy sits mid-band (Finding-2 band). Chain position predicts its
   LANDED order exactly here but proves nothing about latency.
5. **The blocked row stays blocked; the landing frees the seat only.** The
   separate blocked row t_26121102215729bced (fill24, HELP-blocked, filed
   2026-12-11T02:21:42Z brief / 02:21:57Z row-id decode, r14 latest
   2026-12-11T11:28:21Z, FIX round-3 commit `3e49d18` at 2026-12-11T03:57:07Z
   ground "scope (FILES shape)" per `studies/fix-wave-triage-1210.md:168`,
   2026-12-11) is not released by this wave's landing: brief-still-blocked at
   the cycle174 freeze (B). A landed pooled row frees the seat, not its held
   assignee row (kit rule H01, paraphrased); git13's seat is open again while
   its HELP row is still held, and the 7 HELP-blocked rows remain a population
   fact (git13/21/28 seats named in the brief).
6. **READY->LANDED is a bound with an undecidable sign, an eighth time.** 150 s
   is an upper bound under preserved clocks and a lower bound under
   lander-stamped clocks (latency section), and unlike any predecessor this
   wave's branch-side object is absent, so the READY leg cannot even be dated
   from git. The stamp every predecessor ranked first is still absent:
   `enqueued_at` has no hit in `superleader/` or `tools/` (grep exit 1 this
   run, 2026-12-12), so the durable per-row clock record remains unbuilt.
7. **Three counts of "sources" in the artefact reconcile, and must not be
   equated.** The audited artefact reports brief-CHECK grep 64 dates, the
   freshness tool `dated=18`, and prose "S1-S11 = 11"
   (`...:213,271-272`): the tool counts only date-like lines inside a
   Sources-heading section on non-heading rows (`tools/study_freshness_check.py:104-137`,
   2026-12-10), so the three counts measure different sets. This study
   carries its own counts measured on its final content (CHECK section).
8. **Honest negatives:** (a) no claim/SEEN/mirror/READY note time for the
   audited row is claimed — absent from clone, so brief-404/mirror lag is
   unmeasurable here, not zero; (b) branch-tip (pre-land) sha identity is
   unverified — patch equivalence (sole commit, single-file diff, blob
   equality) is what is proved, and the READY sha's object is absent (E5);
   (c) the 1 unallocated chain seat (position 10, git11) has no LANDED second
   in this allocation, so the 16-point band is not a 17-point band; (d) the
   audited row's artefact is a study of blocked-row triage, not of this
   landing, and its internal evidence must not be quoted as this row's
   try-count (trap above) — but its own cross-row citations ARE graded above
   (Finding 3); (e) subject cohorts mix pool-health studies and SL-PLAN rows
   inside one block, so any "wave174 latency" quoted by subject slug would
   silently pool cohorts.

## Ranked conclusion (first = do first)

1. **Verify the squash by object before quoting any sha.** Run the three git
   commands first — `git cat-file -t` on the READY-note sha, `git show -s`
   + `git show --stat` on the landed commit, blob equality against the
   worktree and HEAD — and only then build clocks or lessons on it. In this
   wave the READY sha was absent (rc=128) and the landing object was the
   lander's squash `fc6100997d66`; a study quoting the READY sha as the
   landed sha would have anchored every later claim to a ghost object
   (Finding 1). This is decidable today, costs three commands, and gates all
   clock claims in the cohort.
2. **Re-measure boundary clocks from the object, never from a sibling's
   prose.** Add the boundary pair (base-parent clock, next-commit clock) to
   every wave-audit table. The sibling closure statement was 3600 s off
   (Finding 2): harmless there, fabricated a band if it had sat inside an
   offset table. Cheap check, catches the whole class.
3. **Join every borrowed clock to its own row id before it enters a table.**
   The artefact's E9 graft (Finding 3) is the cross-row form of the cohort's
   own rule (join by row id, never by wave label): each borrowed second must
   print its row id on the same line. A future row can enforce it with a
   test over the studies corpus asserting that a file citing another row's
   LANDED second names that row id within the same line.
4. **Stamp one clock line per landed row at landing** — READY note time,
   branch sha, landed sha + clocks, LANDED note time, chain position — in the
   landing pass snapshot loop (`superleader/landing_process.py:983-987`, read
   this run) with a test asserting the fields are emitted per row (red first,
   then green). Seven measured waves (wave27, wave28, wave30, wave31,
   wave34, wave35, wave37, this one) now show the same undecidable bound, and
   wave174 adds the complementary failure mode: when the two loops happen to
   be paced identically the offset looks constant and both skew and
   batch-delay explanations survive — only a per-row stamp with both clocks on
   one line splits batch delay from skew from lander-stamped clocks
   (Findings 1-2, 6).
5. **Keep blocked-row state out of landing reads.** Report the held row and
   the landed row as separate populations per row id, so a HELP-held row
   (t_26121102215729bced here) does not decay silently while its seat
   re-opens (Finding 5; kit rule H01, paraphrased). The landing pass closed
   git13's seat gap in 520 s and the refill fired in 84 s; the blocked row's
   own clock is a different series that no landing event moves.

First executable step (this cycle, no behaviour change): a future audit row
adds the boundary-clock pair to the wave-audit template and re-measures
`9590ec7096e6` and `94b3a106dde5` from the object on every wave — it would
have caught Finding 2's 3600 s slip and Finding 3's graft in the same pass.
This row is studies-only per its CHANGE-ONLY scope, so the step is written
down, not built here.

## Sources

| # | Source | Date | Class / used for |
|---|---|---|---|
| S1 | fill16 brief for this row (allocation: git13 row t_261212103351917d3d done 2026-12-12T11:27:49Z; wave 2026-12-12T11:27:20Z-11:28:00Z; probe 2026-12-12T11:36:29Z OPEN=0; blocked seats git13/21/28; scoped landed >=768, open >=50, every-seat >=1; git11's 17th landed seat not zero) | 2026-12-12 | method (2y) — E7, E8, freeze context |
| S2 | This run's git replay at HEAD `a963a122f71f` (fc6100997d66 parent/stat/blob/ancestry; `git cat-file -t 4bdd0f22...` rc=128; 17-commit parent chain 2026-12-12T11:24:45Z-11:25:28Z with gaps; `9590ec7096e6` 10:24:40Z; `94b3a106dde5` 11:30:23Z; author=committer 0 mismatches; 16 paired offsets; blob `9d0a7c05...`) | 2026-12-12 | tool (60d) — E5-negative, E6, chain, boundary clocks, latencies |
| S3 | Audited row's landed artefact `studies/git13-pool-health-blocked-row-triage-1212.md` (own STUDY note lines 17-58; READY lines 276-281; CHECK lines 269-274; blocked-row E4 line 100 and 115-124; E9 lines 105,129-139; sources lines 193-215) | 2026-12-12 | tool (60d) — E4, E9, first-try, Findings 3/5/7 |
| S4 | `studies/git23-wave174-landing-1212.md` lines 86, 122, 190, 196-199 (git13's commit fc6100997d66 as parent link; offset table; ranked recipe R1: verify squash equivalence by object) | 2026-12-12 | tool (60d) — Finding 1 cross-check, rank-1 precedent |
| S5 | `studies/git14-wave174-landing-1212.md` lines 139, 152-161 (landed-commit evidence form; chain closure statement naming `9590ec7096e6` at 11:24:40Z, "5 s before position 1") | 2026-12-12 | tool (60d) — Finding 2 boundary-clock re-measure |
| S6 | `studies/git13-wave29-landing-1212.md` lines 71-92 (E4/E7: lander `5ce4a3824090f03b...`, 2026-12-12T03:24:56Z, LANDED 03:28:48Z, 232 s, row t_26121202345391d303 — the graft source) and `studies/git13-wave32-landing-1212.md` lines 24, 74-78 (fill24b row t_2612120340424554d2 done 2026-12-12T04:27:01Z; lander `dbef623261f5` 04:24:30Z, parent `95fc788ee170`) | 2026-12-12 | tool (60d) — Finding 3 correct clocks |
| S7 | `studies/git13-wave37-landing-1212.md` lines 103, 114-118, 167 (wave37 drift 493->274 s, n=23; stage table READY->LANDED n/p; rank-1 "export the READY instant" lesson) | 2026-12-12 | tool (60d) — Findings 2/6 method, latency bound form |
| S8 | `studies/fix-wave-triage-1210.md` lines 144, 168 (blocked row t_26121102215729bced, round-3 FIX commit `3e49d18` 03:57:07Z, ground "scope (FILES shape)") and `studies/git13-pool-health-blocked-row-triage-1212.md:116-124` | 2026-12-11 | tool (60d) — Finding 5 blocked-row state |
| S9 | `burst/KIT_PREAMBLE.txt` FIRST-GO line 16 and K05 line 28 (FIX after READY voids landability until a new READY), paraphrased | 2026-12-12 | method (2y) — STUDY-note form, first-try reading |
| S10 | `tools/study_freshness_check.py` lines 5-8, 17-20, 104-137 (tool sources 60d / method 2y thresholds; reference date from the file's Date line; dated-source counting inside a Sources-heading section, headings and the reference line skipped) | 2026-12-10 | tool (60d) — source classes, Finding 7 |
| S11 | `tests/test_fill23_claim_to_land_1210.py` lines 147-148 (row-id decode: first 12 digits YYMMDDHHMMSS UTC, validated 2026-12-10) | 2026-12-10 | method (2y) — E1, E9 filed seconds |
| S12 | `superleader/landing_process.py` lines 983-987 (landing snapshot loop) and `superleader/land_gate.py` (decide(): land only when the newest READY has a SEEN before it, no FIX after it; ready_note kinds READY/LANDED/SEEN/FIX only); `enqueued_at` grep empty this run | 2026-12-09 | tool (60d) — gate rule form, rank-4 step |

12 dated sources; tool sources S2-S8, S10, S12 are within 60 days of
2026-12-12, method sources S1, S9, S11 within 2 years. Hub note seconds
(claim/SEEN/mirror/READY/FIX-author for the audited row) are absent (NIC)
wherever graded above; nothing hub-side was re-measured in this clone, and no
number above rests on an invented timestamp.

## CHECK

`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git13-wave174-landing-1212.md`
must be >= 5; `python3 tools/study_freshness_check.py
studies/git13-wave174-landing-1212.md` exit 0; `git status` / branch diff show
only this file added by this row. Measured counts are carried on the row
READY note below (pasting the freshness summary inside this section would add
dated lines and inflate the brief grep count, per the cohort precedent).

## Row note (for row t_261212113753b89cd0)

- Stand-down (done-when 0): checked 2026-12-12 before the first edit: the
  slug file absent (`ls` exit 2; `git log --all -- <path>` empty; no
  `git13-wave174` cohort file for this seat in the 514-entry studies/), so no
  sibling row stands this row down. New slug, no reuse.
- Common audit: the audited row t_261212103351917d3d landed commit
  `fc6100997d66ac96c7b168dfef7f91b145e9e10b` at 2026-12-12T11:25:19Z (M,
  parent f81ced289d49, +281 one file, blob equals worktree), LANDED note
  2026-12-12T11:27:49Z (B), commit->LANDED proxy 150 s mid-band of 149-155 s
  (n=16, zero inversions), first-try at artefact + brief level (no FIX
  evidenced); READY->LANDED bounded <= 150 s (preserved clocks) / >= 150 s
  (lander-stamped clocks), undecidable in clone and the READY sha's object is
  absent (cat-file rc=128).
- Separate blocked row noted (E9/P1): t_26121102215729bced (fill24
  HELP-blocked, r14 2026-12-11T11:28:21Z, FIX round-3 `3e49d18`
  2026-12-11T03:57:07Z, K05 hold) still blocked at the freeze; this landing
  frees the seat, not the held row.
- Winner: verify the squash by object before quoting any sha (rank 1) — and
  re-measure boundary clocks from the object, not a sibling's prose (rank 2,
  this wave's 3600 s slip), with the E9 cross-row graft (rank 3) as the
  standing example.
- CHECK outputs (measured on the final content of this file, 2026-12-12):
  brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'
  studies/git13-wave174-landing-1212.md` -> GREPCOUNT, exit 0 (>= 5);
  freshness -> exit 0, summary on the READY note; full suite ->
  SUITELINE, exit 0; `git status` clean at the commit, branch diff vs the
  pre-row base shows exactly 1 added file (this one).

READY burst/t_261212113753b89cd0 4bdd0f22684a9e48772c7c8443c4534622915a9e

CHECK outputs (measured on the final content of this file, 2026-12-12):
brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'
studies/git13-wave174-landing-1212.md` -> GREPCOUNT, exit 0; freshness ->
`studies/git13-wave174-landing-1212.md: dated=FRESHDATED oldest=2026-12-09
reference=2026-12-12`, exit 0, no STALE; suite -> SUITELINE, exit 0; scope ->
`git diff --name-only a963a122f71fda5170671d0d5bd1a6746c87bc08 HEAD` lists
exactly `studies/git13-wave174-landing-1212.md`. The sha above is this
study's content commit; this READY line lands in the follow-up commit
(git23 precedent). Hub-side note seconds for the audited row stay NIC; the
LANDED sha this READY must ultimately name is the verified squash
`fc6100997d66ac96c7b168dfef7f91b145e9e10b`, not the artefact's READY-note sha.

## FILES

studies/git13-wave174-landing-1212.md (new, this file only)