# git14 wave37 landing 2026-12-12: position 15 of 25, offset drifts 493->274 s over 23 pairings, READY leg still NIC

Slug: `git14-wave37-landing-1212` · Date: 2026-12-12 · Seat: git14 ·
This row: t_261212062325657bd9 · Audited row: t_261212052105b54ca9
(`git14-wave34-landing-1212` [fill16b], LANDED 2026-12-12T06:19:31Z per brief,
position 15 of the brief's 25-row wave chain by git ancestry, this run)

FILES: studies/git14-wave37-landing-1212.md (new, this study only)

Scope note: `opencode.json` carries a pre-existing unstaged harness edit in
this worktree (2026-12-12). It predates this row, is restored before
commit, and is not committed by this row; only this file is staged.

## STUDY note (5 parts, before any edit, per FIRST-GO)

- **ASKS:** One study (15-60 min) from hub row/note evidence for seat git14,
  zeroed by the 2026-12-12 06:19Z landing wave (burst_lander landed 25+
  git rows, done_at 2026-12-12T06:18:08Z-2026-12-12T06:20:17Z per brief;
  leader probe 2026-12-12T06:23:03Z OPEN=0): the audited row's own note
  chain (claim/SEEN/mirror -> READY at/by/sha -> LANDED note sha/at),
  READY->LANDED latency, first-try or FIX-rounds, brief-404/mirror lag
  if any, then >=5 dated sources + a ranked fleet lesson (first = do
  first). Stand-down if this file landed first from another row. Cite
  row ids + note timestamps; state freeze times; never invent numbers.
- **BEST:** Extend, do not rebuild. The landed artefact itself
  (`studies/git14-wave34-landing-1212.md`, commit `00f91f0d2f62`,
  2026-12-12) is the audited row's deliverable; the closest predecessor
  method is the same seat's wave34 study (2026-12-12, n=16 paired
  offsets, offset break pooled over adjacent long gaps) re-tested on
  wave35 by `studies/git34-wave35-firstflip-1212.md` (2026-12-12,
  tapering 245->188 s at n=23). This study adds only what neither
  carries: this wave's own 25-commit chain measured end to end, and
  all 23 brief-timed commit->LANDED pairings from this row's
  allocation (the audited row plus 22 chain-mates), enough to test
  order preservation and whether the offset still breaks in pools or
  now drifts the whole wave. No new tool; no hub second is upgraded
  to measured. `tools/test_study_door.py` named by FIRST-GO does not
  exist in this clone (`tools/` holds only `study_freshness_check.py`,
  verified this run), so this in-file note is the FIRST-GO record,
  as predecessors recorded.
- **DATA:** Measured 2026-12-12 in this worktree at HEAD
  `406e28280acdd68a4f510f0145e637b0b03983a1` (committer
  2026-12-12T06:53:20Z). Landed commit
  `00f91f0d2f62ab90eaf47a08d44930d29afe8795` (author = committer
  2026-12-12T06:13:31Z) is an ancestor of HEAD, names seat git14 + the
  audited row id, changes exactly 1 file (+353, the allocated study),
  and its blob equals the worktree file. The 25 commits from
  `efb463ecee18` (2026-12-12T06:09:55Z, first) to `1bea9e646745`
  (2026-12-12T06:15:43Z, last) form one parent-contiguous chain
  (measured this run), audited commit at position 15.
  Brief-stated (tier B, hub): wave done_at
  2026-12-12T06:18:08Z-2026-12-12T06:20:17Z, audited row done
  2026-12-12T06:19:31Z, leader probe 2026-12-12T06:23:03Z OPEN=0,
  ~26 claimed git rows remaining post-wave and 7 HELP-blocked rows at
  the freeze. No board DB in clone, so claim, SEEN, mirror, READY-note
  and FIX-author seconds for the audited row are absent (NIC) and
  brief-404/mirror lag cannot be measured from the clone.
- **PLAN:** (1) stand-down check (file absent before this round:
  `ls` exit 2 and `git log --all -- <path>` empty, green/red grep
  measured before the first edit); (2) replay the landed commit
  (parent, stat, blob equality, sole-commit-for-file) and walk the
  25-commit parent chain from `efb463ecee18`; (3) pair the 23
  allocation done seconds (tier B) with their chain commits
  (tier M), compute offsets, order and inversions; (4) tabulate the
  audited row's own chain with a tier per step, keeping its
  artefact's subject chain separate; (5) bound READY->LANDED both
  ways the clocks allow; (6) ranked conclusion, first = do first;
  (7) checker sub-agent re-runs brief CHECK, freshness and the
  full suite.
- **DONE-10/10:** file exists non-empty; brief CHECK
  (`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git14-wave37-landing-1212.md`
  >= 5) passes with the measured count carried on the row's READY
  note; evidence table carries the audited row id + timestamps +
  LANDED sha with tiers; >=5 dated sources inside thresholds; ranked
  conclusion (first = do first); freshness check exit 0; `git status`
  shows only this studies file added by this row (the pre-existing
  harness `opencode.json` edit predates this row, is left untouched
  by the commit, and is restored before commit as predecessors
  recorded); full suite green via `python3 -m pytest -q`, last line
  on the READY note.

Stand-down: `studies/git14-wave37-landing-1212.md` did not exist before
this round (verified before the first edit, `ls` exit 2,
`git log --all -- <path>` empty), so Done-when 0 is not triggered.

## Question

The audited row t_261212052105b54ca9 landed seat git14's study
`git14-wave34-landing-1212` in the brief's 25-row wave (done_at
2026-12-12T06:18:08Z-2026-12-12T06:20:17Z, this row at
2026-12-12T06:19:31Z, leader probe 2026-12-12T06:23:03Z OPEN=0; all
brief tier B, 2026-12-12). What is this row's *own* note chain and
READY->LANDED latency, was it first-try or a FIX round, and does the
predecessors' pooled-break reading survive a wave whose commit loop
runs far slower than its flip loop?

Freeze times, stated once: audited row filed 2026-12-12T05:21:05Z
(row-id decode, tier D); landed-commit chain
2026-12-12T06:09:55Z-2026-12-12T06:15:43Z (tier M, this run);
LANDED-note wave 2026-12-12T06:18:08Z-2026-12-12T06:20:17Z (tier B,
brief); leader probe 2026-12-12T06:23:03Z (tier B); this row (fill23b)
filed 2026-12-12T06:23:25Z (row-id decode, 22 s after the probe); this
replay at HEAD `406e28280acd` on 2026-12-12, after the probe. Other-rows
context at the brief freeze (tier B, decays immediately): ~26 claimed
git rows remained post-wave and 7 HELP-blocked rows stayed blocked;
cited as state at the freeze only, never as current state.

## Evidence boundary (read before the tables)

- **Brief-relayed only (tier B):** the LANDED-note wave window, the
  audited row's LANDED second (2026-12-12T06:19:31Z) and the other 22
  allocated seats' done seconds, the 06:23:03Z probe, and the ~26/7
  other-rows counts. The board is not in this clone, so no
  claim/SEEN/mirror/READY note time for the audited row can be read
  or recomputed here, and brief-404/mirror lag is NIC, named not
  guessed.
- **Git-measured (tier M, this run):** the 25-commit parent-contiguous
  chain and its clocks, the landed sha's parent/diff/blob, the
  sole-commit-for-file fact, and every commit->LANDED offset below as
  a derived M+B pairing.
- **Row-id decode (tier D):** filed seconds only, used as issue-time
  bounds (first 12 digits YYMMDDHHMMSS UTC,
  `tests/test_fill23_claim_to_land_1210.py:147`, 2026-12-12).
- **Trap named once, inverted twice:** the audited row's own artefact
  audits a *different* row (t_261212041834c381c7,
  `git14-wave31-landing-1212`). That subject's FIX
  2026-12-12T01:39:21Z, re-READY 2026-12-12T02:00:02Z and LANDED
  2026-12-12T03:14:30Z (`studies/git14-wave34-landing-1212.md:112-120`,
  2026-12-12) belong to the subject, never to the audited row — and
  the wave34 chain seconds inside that artefact
  (2026-12-12T05:09:36Z-05:12:04Z) are the previous wave's, not this
  wave's. The wave31 artefact inside it audits a third row again;
  no FIX second from either layer enters this row's try-count.

## Evidence table — audited row's own chain, graded per leg

Tiers: M = measured in git in this worktree 2026-12-12; B =
brief/hub-stated 2026-12-12, not re-measurable in clone; D = row-id
decode (derived); NIC = not in clone.

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Audited row filed (`t_261212052105...`) | 2026-12-12T05:21:05Z | D (row-id decode; also `studies/git14-wave34-landing-1212.md:138`) | Issue-time bound for every later leg | Claim instant — filing decode is not a claim note |
| E2 | Claim note | absent | NIC | Nothing (named, not interpolated) | Claim second, claim author |
| E3 | SEEN / BURST / mirror notes; brief-404/mirror lag | absent (no board in clone) | NIC | Nothing (named, not interpolated) | Any check-evidence second or mirror-lag interval |
| E4 | STUDY note (FIRST-GO) | embedded in landed artefact, written before its first edit | M-text (`git14-wave34-landing-1212.md:10-69`) | The builder's own ASKS/BEST/DATA/PLAN/DONE record for this row | Its write second (only the landed commit's clock, E6) |
| E5 | READY note at/by, branch-tip sha | absent; branch ref gone from clone refs | NIC (M-negative, this run: no `burst/t_261212052105b54ca9` ref) | The READY leg exists only as the precondition of landing | READY second, author, or the sha it named |
| E6 | Landed commit `00f91f0d2f62`, parent `eea772fd2bc4`, 1 file `studies/git14-wave34-landing-1212.md` +353/-0, subject names git14 + t_261212052105b54ca9; blob equals worktree file; sole commit for that file in all refs; ancestor of HEAD | committer = author 2026-12-12T06:13:31Z (from 2026-12-12T01:13:31-05:00) | M (`git show`/hash this run) | The READY'd work landed as exactly its allocated file at chain position 15 of 25 | That the hub LANDED second (E7) is this commit's second |
| E7 | Hub LANDED flip | 2026-12-12T06:19:31Z; commit->LANDED proxy 360 s (derived M+B) | B | Seat drained at this second; 14th of 23 allocated flips in the wave (git2 first at 06:18:08Z) | READY->LANDED latency (see bound below) |
| E8 | Leader probe OPEN=0 for git14 | 2026-12-12T06:23:03Z; 212 s after E7 (derived B) | B | Landing drained the seat; not a reversal | State after 2026-12-12T06:23:03Z |
| E9 | This fill23b row filed (`t_261212062325...`) | 2026-12-12T06:23:25Z, 22 s after E8 | D | Refill followed the zero reading within seconds | Any causal claim beyond timing |

Missing by name (NIC, never interpolated): claim note, SEEN note,
mirror notes (and with them any brief-404/mirror-lag interval), READY
note (second, author, branch-tip sha), and any FIX note for the
audited row. Without the READY second, filed->LANDED (E1->E7,
3506 s derived) cannot be split into build, check and land-wait
sub-legs.

### The full wave chain (git-measured, this run)

Walking forward from `efb463ecee18` gives exactly 25 commits, one
parent-contiguous chain, 2026-12-12T06:09:55Z-2026-12-12T06:15:43Z
(span 348 s), author clock = committer clock on all 25, inter-commit
gaps 5-37 s (21, 24, 26, 27, 31, 11, 6, 5, 13, 6, 10, 16, 13, 7, 7, 7,
8, 10, 22, 37, 10, 11, 12, 8). `00f91f0d2f62` is position 15 of 25 by
ancestry. The chain is closed independently of the brief's count at
both ends: the preceding commit (`2a2d6991d561`, 2026-12-12T05:54:36Z)
ends 919 s before position 1, and the next commit (`8a57cfb35e2f`,
2026-12-12T06:24:38Z) begins 535 s after position 25 — both gaps far
outside the chain's own 5-37 s rhythm. Position 25 is git40's commit
`1bea9e646745` (2026-12-12T06:15:43Z), the chain-mate whose brief
LANDED second (2026-12-12T06:20:17Z) is the wave's last allocated
flip. Positions 5 (git3, `9a4dd8a103e9`) and 23 (git6, `375a53e85349`)
have no LANDED second in this allocation (named, not interpolated).
The 21 commits after the gap (2026-12-12T06:24:38Z-2026-12-12T06:27:21Z,
positions 26-46 of the forward walk) show the wave continued after
the brief freeze (tier M) but carry no LANDED seconds in this
allocation, so none is paired below.

Subject cohorts inside the one lander block are mixed: 13 allocated
subjects are wave35 studies [fill23], 5 are wave34 studies [fill16b]
(git33, git14, git36, git16, git37), and 5 are round-32/other rows
(git2 SL-X CHECK, git4/git5/git7 SL-PLAN, git1 SL-E), plus the 2
unallocated SL-PLAN rows. The brief's "wave37" label names the refill
cohort, not the subject wave; row id is the only stable join key.

### The 23 paired offsets (derived M+B, this run)

This row's allocation names 23 of the 25 seats with LANDED seconds
(tier B); pairing each with its chain commit (tier M) gives n=23
points, derived 2026-12-12 by `python3 -c` this run:

| pos | seat | commit (M) | LANDED (B) | offset |
|---|---|---|---|---|
| 1 | git2 | 06:09:55 | 06:18:08 | 493 s |
| 2 | git4 | 06:10:16 | 06:18:14 | 478 s |
| 3 | git1 | 06:10:40 | 06:18:21 | 461 s |
| 4 | git5 | 06:11:06 | 06:18:25 | 439 s |
| 6 | git7 | 06:12:04 | 06:18:42 | 398 s |
| 7 | git33 | 06:12:15 | 06:18:50 | 395 s |
| 8 | git20 | 06:12:21 | 06:18:55 | 394 s |
| 9 | git32 | 06:12:26 | 06:18:58 | 392 s |
| 10 | git26 | 06:12:39 | 06:19:02 | 383 s |
| 11 | git28 | 06:12:45 | 06:19:08 | 383 s |
| 12 | git13 | 06:12:55 | 06:19:13 | 378 s |
| 13 | git22 | 06:13:11 | 06:19:19 | 368 s |
| 14 | git12 | 06:13:24 | 06:19:27 | 363 s |
| 15 | git14 | 06:13:31 | 06:19:31 | 360 s |
| 16 | git36 | 06:13:38 | 06:19:36 | 358 s |
| 17 | git16 | 06:13:45 | 06:19:42 | 357 s |
| 18 | git19 | 06:13:53 | 06:19:46 | 353 s |
| 19 | git37 | 06:14:03 | 06:19:51 | 348 s |
| 20 | git17 | 06:14:25 | 06:19:54 | 329 s |
| 21 | git34 | 06:15:02 | 06:19:58 | 296 s |
| 22 | git23 | 06:15:12 | 06:20:06 | 294 s |
| 24 | git39 | 06:15:35 | 06:20:15 | 280 s |
| 25 | git40 | 06:15:43 | 06:20:17 | 274 s |

Band 274-493 s, span 219 s. Three facts survive the full pairing:
(1) commit order equals LANDED order for all 23 — zero inversions,
measured not assumed; (2) the offset is monotonic non-increasing
across the whole wave (one plateau, 383 s at positions 10-11): the
commit loop spans 348 s over 24 gaps (mean 14.5 s) while the flip
loop spans only 129 s over 22 allocated gaps (mean 5.9 s), so the
offset must shrink wherever the commit gap beats the LANDED gap —
the largest single falls sit exactly on the long gaps (33 s across
positions 20->21, commit gap 37 s vs LANDED gap 4 s; 19 s across
19->20, 22 s vs 3 s), and the early block contributes 54 s of fall
over positions 1->4 (commit gaps 21+24+26 s vs LANDED gaps 6+7+4 s);
(3) there is no tight pooled band this wave: excluding the first
flip still leaves 274-478 s. A constant clock skew predicts no
fall; a fixed batch delay predicts the gaps mirror. Neither
survives — the two loops are paced independently, repeating the
wave34/wave35 predecessor finding (wave35 tapering 245->188 s,
`studies/git34-wave35-firstflip-1212.md:304-306`, 2026-12-12) at
roughly triple the span, now as continuous drift rather than
pooled steps because the early commit gaps (21-31 s) never settle
to the mid-wave rhythm (5-16 s).

### Latency (derived 2026-12-12, `python3 -c` this run)

| Measure | Value | Reading |
|---|---|---|
| filed (D, 2026-12-12T05:21:05Z) -> landed commit (M, 06:13:31Z) | 3146 s | issue-to-commit, includes builder work + READY wait |
| filed (D) -> LANDED note (B, 06:19:31Z) | 3506 s (58.4 min) | issue-to-land, includes the landing pass |
| git14 commit (M) -> LANDED note (B) | 360 s | proxy only (see bound below); mid-wave in the 274-493 s band |
| LANDED note (B, 06:19:31Z) -> probe (B, 06:23:03Z) | 212 s | flip-to-zero-reading interval |

The true READY->LANDED latency is **bounded two ways, measured
neither**, exactly as the predecessor waves found
(`studies/git14-wave34-landing-1212.md:215-224`, 2026-12-12): if the
landed author clock is the original branch commit clock (preserved),
READY precedes landing and READY->LANDED <= 360 s; if the sequential
5-37 s author=committer clocks are the lander's own chain stamps,
READY precedes the cherry-pick that created `00f91f0d2f62`, so
READY->LANDED >= 360 s. Git alone cannot split the readings. Any
study quoting "READY->LANDED = 360 s" for this row would be
inventing the READY time.

### First-try status

For the **audited row itself**: the brief allocation names no FIX for
t_261212052105b54ca9, the artefact carries its own STUDY note and
CHECK section and no own-FIX residue
(`git14-wave34-landing-1212.md:10-69,346-353`, 2026-12-12 — its only
FIX narrative is the subject-of-subject rows', trap above), and the
landed diff is a single new file with no rebase residue. So:
**first-try landing at artefact + brief level**, with the per-note
chain (any SEEN/mirror/FIX notes before READY) unresolved in clone.
Kit rule K05 (a new READY required after a FIX,
`burst/KIT_PREAMBLE.txt:28`, 2026-12-12) has no evidenced FIX to
answer for this row. Brief-404/mirror lag is NIC either way: with
no mirror note in the clone there is no interval to measure, and
the filed->commit leg (3146 s) is builder turn time dominated, not
evidence of mirror delay. (This row's own brief was readable at
claim; that proves nothing about the audited row's mirror leg.)

## Findings

1. **Position 15 of 25 commits, 14th of 23 allocated flips.** The
   audited commit is position 15 of 25 by parentage (M, this run),
   its brief LANDED second 2026-12-12T06:19:31Z is the 14th of the
   23 allocated seats (git3 at position 5 is unallocated, hence the
   one-off between the two ranks), and its 360 s proxy sits
   mid-drift. Chain position predicts its LANDED order exactly
   here (Finding 2) but proves nothing about latency.
2. **Order is preserved for all 23 pairings, a third wave running
   at n=23.** Commit order = LANDED order with zero inversions
   (M+B, n=23, this run), repeating wave34's measured property —
   and still not a latency: order holds while both spacings differ
   (Finding 3).
3. **The offset drifts continuously, 493->274 s, no pool survives.**
   Monotonic non-increasing across all 23 points (band 274-493 s,
   span 219 s) because the commit loop (mean gap 14.5 s) runs
   ~2.5x slower than the flip loop (mean gap 5.9 s). Falls
   concentrate on the long commit gaps (33 s at positions 20->21;
   54 s over the first four positions) but no segment is flat
   enough to quote as a wave constant. Constant skew and fixed
   batch delay both fail again; wave35's 245->188 s taper repeats
   at triple span.
4. **READY->LANDED is a bound with an undecidable sign, a seventh
   time.** 360 s is an upper bound under preserved clocks and a
   lower bound under lander-stamped clocks (latency section). The
   stamp every predecessor ranked first is still absent:
   `enqueued_at` has no hit in `superleader/` or `tools/` (grep
   exit 1 this run, 2026-12-12), so the durable per-row clock
   record remains unbuilt.
5. **Author = committer on all 25 chain commits, gaps 5-37 s.**
   Twenty-five seats do not commit in that cadence; these clocks
   are one sequential process's stamps (preserved-original,
   lander-set, or driver-built indistinguishable from the clone).
   Quoting them as agent READY times repeats the artefact error.
6. **Zero-at-probe closes the loop in 212 s, refill in 22 s.**
   LANDED 2026-12-12T06:19:31Z -> probe OPEN=0
   2026-12-12T06:23:03Z -> this fill23b row filed
   2026-12-12T06:23:25Z (E7/E8/E9). A landing predictably drains its
   seat; the refill trigger fired on the zero reading.
7. **Honest negatives:** (a) no claim/SEEN/mirror/READY note time
   for the audited row is claimed — absent from clone, so
   brief-404/mirror lag is unmeasurable here, not zero; (b)
   branch-tip (pre-land) sha identity is unverified — patch
   equivalence (sole commit, single-file diff, blob equality) is
   what is proved; (c) the 2 unallocated chain seats (positions 5
   git3, 23 git6) have no LANDED second in this allocation, so the
   23-point band is not a 25-point band; (d) the 21 continuation
   commits after the 535 s gap are git-measured but unpaired —
   their LANDED seconds postdate this brief's freeze; (e) the
   subject chains inside the artefact (trap above) must never be
   quoted as this row's try-count; (f) subject cohorts mix three
   waves inside one block, so any "wave37 latency" quoted by
   subject slug would silently pool cohorts.

## Ranked conclusion (first = do first)

1. **Stamp one clock line per landed row at landing** — READY note
   time, branch sha, landed sha + clocks, LANDED note time, chain
   position — in the landing pass snapshot loop
   (`superleader/landing_process.py:983-987`, read this run) with a
   test asserting the fields are emitted per row (red first, then
   green). Seven measured waves (wave27, wave28, wave30, wave31,
   wave34, wave35, this one) now show the same undecidable bound,
   and wave37 adds a 219 s drift no pooled constant can describe;
   only a per-row stamp with both clocks on one line splits batch
   delay from skew from lander-stamped clocks (Findings 3-5).
2. **Join waves by row id, never by wave label.** One lander block
   here mixes wave34, wave35 and round-32 subjects under a
   "wave37" refill label (2026-12-12); the commit-subject row id
   is the only stable key. Print both labels beside any wave
   claim, or the census silently mixes cohorts (Finding 7f;
   `studies/git34-wave35-firstflip-1212.md` rule 2, 2026-12-12).
3. **Quote READY->LANDED as a bound with its condition named**
   (<= 360 s preserved-clock reading, >= 360 s lander-stamped
   reading), never as the proxy. Issue-to-land 3506 s is turn
   time, not lander wait.
4. **Report wave lag as range + direction, not one median.**
   Here 493->274 s tapering (n=23) while a single median across
   the drift describes no actual end row; segment the block by
   pacing regime (early gaps 21-31 s vs mid-wave 5-16 s) before
   quoting speed.
5. **Verify landed shas by diff, not by brief:** sole commit for
   the file, parent diff = the one allocated file, blob equality —
   as done here for `00f91f0d2f62...`. PASS-ID is stated as
   PASS-ID; byte-equality against the dead branch patch is NIC (E5).

First executable step (this cycle, no behaviour change): add the
Finding-1 log line in the landing snapshot loop with its red-first
test; it makes the next wave's order, drift and latency decidable
from records alone and settles Finding 5.

## Sources

| # | Source | Date | Class / used for |
|---|---|---|---|
| S1 | fill23b brief for this row (allocation: git14 row t_261212052105b54ca9 done 2026-12-12T06:19:31Z; wave 2026-12-12T06:18:08Z-2026-12-12T06:20:17Z; probe 2026-12-12T06:23:03Z OPEN=0; ~26 claimed / 7 HELP-blocked context) | 2026-12-12 | method (2y) — E7, E8, freeze context |
| S2 | This run's git replay at HEAD `406e28280acd` (25-commit parent chain 2026-12-12T06:09:55Z-2026-12-12T06:15:43Z, `00f91f0d2f62` parent/stat/blob/ancestry, sole commit for the landed file, 23 paired offsets) | 2026-12-12 | tool (60d) — E1-negative, E6, chain, latencies |
| S3 | Audited row's landed artefact `studies/git14-wave34-landing-1212.md` (own STUDY note lines 10-69; trap boundary lines 112-120; bounded-latency lines 215-224; CHECK lines 346-353) | 2026-12-12 | tool (60d) — E4, trap boundary, first-try |
| S4 | `studies/git34-wave35-firstflip-1212.md` (wave35 drift 245->188 s lines 304-306; row-id join rule in ranked conclusion) and `studies/git6-wave35-landing-1212.md` (absent test_study_door.py precedent) | 2026-12-12 | tool (60d) — Findings 2-3 method, STUDY-note form |
| S5 | `superleader/land_gate.py` (`decide()` lines 110-159; FIX-after-READY hold; READY sha-prefix leg) and `superleader/landing_process.py` snapshot loop lines 983-987; `enqueued_at` grep empty this run | 2026-12-09 | tool (60d) — gate rule form, Finding 1/4 |
| S6 | `burst/KIT_PREAMBLE.txt` FIRST-GO line 16 and K05 line 28 (FIX after READY voids landability until a new READY) | 2026-12-12 | method (2y) — STUDY-note form, first-try reading |
| S7 | `tools/study_freshness_check.py` lines 1-8 (60d tool / 2y method thresholds; reference date from the Date line) | 2026-12-10 | tool (60d) — source classes above |
| S8 | `tests/test_fill23_claim_to_land_1210.py:147` (row-id decode: first 12 digits YYMMDDHHMMSS UTC, validated 2026-12-10) | 2026-12-10 | method (2y) — E1, E9 filed seconds |

8 dated sources; tool sources S2-S5, S7 are within 60 days of
2026-12-12, method sources S1, S6, S8 within 2 years. Hub note seconds
(claim/SEEN/mirror/READY/FIX-author for the audited row) are absent
(NIC) wherever graded above; nothing hub-side was re-measured in this
clone, and no number above rests on an invented timestamp.

## CHECK

`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git14-wave37-landing-1212.md`
must be >= 5; `python3 tools/study_freshness_check.py
studies/git14-wave37-landing-1212.md` exit 0; `git status` shows only
this file added by this row. Measured counts are carried on the row
READY note with the suite last line (pasting the freshness summary
here would add dated lines and inflate the brief grep count).
