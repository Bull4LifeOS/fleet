# git14 wave174 landing 2026-12-12: position 16 of 17, offset holds 149-155 s flat across 16 pairings, READY leg still NIC

Slug: `git14-wave174-landing-1212` · Date: 2026-12-12 · Seat: git14 ·
This row: t_2612121137557bb7b2 · Audited row: t_261212103352b857a3
(`git14-pool-health-census-method-1212` [fill38], LANDED 2026-12-12T11:27:57Z per
brief, position 16 of the 17-commit chain by git ancestry, this run)

FILES: studies/git14-wave174-landing-1212.md (new, this study only)

Scope note: `opencode.json` carries a pre-existing unstaged harness edit in
this worktree (2026-12-12). It predates this row, is restored before
commit, and is not committed by this row; only this file is staged.

## STUDY note (5 parts, before any edit, per FIRST-GO)

- **ASKS:** One study (15-60 min) from hub row/note evidence for seat git14,
  zeroed by the 2026-12-12 11:27Z landing wave (burst_lander landed 17 git
  rows, done_at 2026-12-12T11:27:20Z-2026-12-12T11:28:00Z per brief;
  leader probe 2026-12-12T11:36:29Z OPEN=0): the audited row's own note
  chain (claim/SEEN/mirror -> READY at/by/sha -> LANDED note sha/at),
  READY->LANDED latency, first-try or FIX-rounds, then >=5 dated sources +
  a ranked fleet lesson (first = do first). Stand-down if this file landed
  first from another row. Cite row ids + note timestamps; state freeze times;
  never invent numbers.
- **BEST:** Extend, do not rebuild. The landed artefact itself
  (`studies/git14-pool-health-census-method-1212.md`, commit `8179360f252a`,
  2026-12-12) is the audited row's deliverable; the closest predecessor
  method is the same seat's wave37 study (2026-12-12, n=23 paired offsets,
  offset drifts 493->274 s) re-tested on this wave's own 17-commit chain
  and 16 brief-timed commit->LANDED pairings, enough to test order
  preservation and whether the offset still drifts or now holds flat. No
  new tool; no hub second is upgraded to measured. `tools/test_study_door.py`
  named by FIRST-GO does not exist in this clone (`tools/` holds only
  `study_freshness_check.py`, verified this run), so this in-file note is
  the FIRST-GO record, as predecessors recorded.
- **DATA:** Measured 2026-12-12 in this worktree at HEAD
  `43a2505e042ed2ff764b566b4f6a79e978283219` (committer
  2026-12-12T12:40:05Z). Landed commit `8179360f252a...`
  (author = committer 2026-12-12T11:25:26Z) is an ancestor of HEAD, names
  seat git14 + the audited row id, changes exactly 1 file (+503, the
  allocated study), and its blob equals the worktree file. The 17 commits
  from `73d5c28ac1de` (2026-12-12T11:24:45Z, first) to `39161636312c`
  (2026-12-12T11:25:28Z, last) form one parent-contiguous chain
  (measured this run), audited commit at position 16. Brief-stated (tier
  B): wave done_at 2026-12-12T11:27:20Z-2026-12-12T11:28:00Z, audited
  row done 2026-12-12T11:27:57Z, leader probe 2026-12-12T11:36:29Z
  OPEN=0, scoped landed >=768 (cycle174), open restored >=50 and
  every-seat >=1. No board DB in clone, so claim, SEEN, mirror, READY-note
  and FIX-author seconds for the audited row are absent (NIC) and
  brief-404/mirror lag cannot be measured from the clone.
- **PLAN:** (1) stand-down check (file absent before this round: `ls`
  exit 2 and `git log --all -- <path>` empty, grep measured before the
  first edit); (2) replay the landed commit (parent, stat, blob equality,
  sole-commit-for-file) and walk the 17-commit parent chain from
  `73d5c28ac1de`; (3) pair the 16 allocation done seconds (tier B) with
  their chain commits (tier M), compute offsets, order and inversions;
  (4) tabulate the audited row's own chain with a tier per step, keeping
  its artefact's subject chain separate; (5) bound READY->LANDED both ways
  the clocks allow; (6) ranked conclusion, first = do first; (7) checker
  sub-agent re-runs brief CHECK, freshness and the full suite.
- **DONE-10/10:** file exists non-empty; brief CHECK
  (`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git14-wave174-landing-1212.md`
  >= 5) passes with the measured count carried on the row's READY note;
  evidence table carries the audited row id + timestamps + LANDED sha with
  tiers; >=5 dated sources inside thresholds; ranked conclusion (first = do
  first); freshness check exit 0; `git status` shows only this studies file
  added by this row (the pre-existing harness `opencode.json` edit
  predates this row, is left untouched by the commit, and is restored
  before commit as predecessors recorded); full suite green via
  `python3 -m pytest -q`, last line on the READY note.

Stand-down: `studies/git14-wave174-landing-1212.md` did not exist before
this round (verified before the first edit, `ls` exit 2,
`git log --all -- <path>` empty), so Done-when 0 is not triggered.

## Question

The audited row t_261212103352b857a3 landed seat git14's study
`git14-pool-health-census-method-1212` in the brief's 17-row landing wave
(done_at 2026-12-12T11:27:20Z-2026-12-12T11:28:00Z, this row at
2026-12-12T11:27:57Z, leader probe 2026-12-12T11:36:29Z OPEN=0; all
brief tier B, 2026-12-12). What is this row's *own* note chain and
READY->LANDED latency, was it first-try or a FIX round, and does the
predecessors' pooled-break reading survive a wave whose commit loop and
flip loop run at nearly the same pace?

Freeze times, stated once: audited row filed 2026-12-12T10:33:52Z
(row-id decode, tier D); landed-commit chain
2026-12-12T11:24:45Z-2026-12-12T11:25:28Z (tier M, this run);
LANDED-note wave 2026-12-12T11:27:20Z-2026-12-12T11:28:00Z (tier B,
brief); leader probe 2026-12-12T11:36:29Z (tier B); this row (fill16)
filed 2026-12-12T11:37:55Z (row-id decode, 86 s after the probe); this
replay at HEAD `43a2505e042e` on 2026-12-12, after the probe. Other-rows
context at the brief freeze (tier B, decays immediately): scoped landed
>=768 (cycle174), open restored >=50 and every-seat >=1, 7 HELP-blocked
rows still blocked (git13/21/28 among them), git4 READY-flipped; cited as
state at the freeze only, never as current state. git14 carries no
separate blocked row in this allocation (brief lists blocked seats as
git13/21/28 only).

## Evidence boundary (read before the tables)

- **Brief-relayed only (tier B):** the LANDED-note wave window, the
  audited row's LANDED second (2026-12-12T11:27:57Z) and the other 15
  allocated seats' done seconds, the 11:36:29Z probe, the scoped landed
  >=768 count, the open >=50 / every-seat >=1 restore, and the 7
  HELP-blocked rows. The board is not in this clone, so no
  claim/SEEN/mirror/READY note time for the audited row can be read or
  recomputed here, and brief-404/mirror lag is NIC, named not guessed.
- **Git-measured (tier M, this run):** the 17-commit parent-contiguous
  chain and its clocks, the landed sha's parent/diff/blob, the
  sole-commit-for-file fact, and every commit->LANDED offset below as a
  derived M+B pairing.
- **Row-id decode (tier D):** filed seconds only, used as issue-time
  bounds (first 12 digits YYMMDDHHMMSS UTC,
  `tests/test_fill23_claim_to_land_1210.py:147`, 2026-12-12).
- **Trap named once:** the audited row's own artefact
  (`studies/git14-pool-health-census-method-1212.md`) is a study row whose
  subject is the census freeze-method, not this landing. Its clocks
  (filed 2026-12-12T10:33:52Z, landed commit 2026-12-12T11:25:26Z,
  LANDED note 2026-12-12T11:27:57Z) are this row's chain and must be
  read as such; no FIX second from the artefact's own subject enters this
  row's try-count, and the artefact's internal evidence must not be
  quoted as this row's try-count.

## Evidence table — audited row's own chain, graded per leg

Tiers: M = measured in git in this worktree 2026-12-12; B =
brief/hub-stated 2026-12-12, not re-measurable in clone; D = row-id
decode (derived); NIC = not in clone.

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Audited row filed (`t_261212103352...`) | 2026-12-12T10:33:52Z | D (row-id decode; also `studies/git14-pool-health-census-method-1212.md:4`) | Issue-time bound for every later leg | Claim instant — filing decode is not a claim note |
| E2 | Claim note | absent | NIC | Nothing (named, not interpolated) | Claim second, claim author |
| E3 | SEEN / BURST / mirror notes; brief-404/mirror lag | absent (no board in clone) | NIC | Nothing (named, not interpolated) | Any check-evidence second or mirror-lag interval |
| E4 | STUDY note (FIRST-GO) | embedded in landed artefact, written before its first edit | M-text (`git14-pool-health-census-method-1212.md:14-24`) | The builder's own ASKS/BEST/DATA/PLAN/DONE record for this row | Its write second (only the landed commit's clock, E6) |
| E5 | READY note at/by, branch-tip sha | absent; branch ref gone from clone refs | NIC (M-negative, this run: no `burst/t_261212103352b857a3` ref) | The READY leg exists only as the precondition of landing | READY second, author, or the sha it named |
| E6 | Landed commit `8179360f252a`, parent `0f38ad9729f2`, 1 file `studies/git14-pool-health-census-method-1212.md` +503/-0, subject names git14 + t_261212103352b857a3; blob equals worktree file; sole commit for that file in all refs; ancestor of HEAD | committer = author 2026-12-12T11:25:26Z (from 2026-12-12T06:25:26-05:00) | M (`git show`/hash this run) | The READY'd work landed as exactly its allocated file at chain position 16 of 17 | That the hub LANDED second (E7) is this commit's second |
| E7 | Hub LANDED flip | 2026-12-12T11:27:57Z; commit->LANDED proxy 151 s (derived M+B) | B | Seat drained at this second; 15th of 16 allocated flips in the wave (git25 first at 11:27:20Z) | READY->LANDED latency (see bound below) |
| E8 | Leader probe OPEN=0 for git14 | 2026-12-12T11:36:29Z; 512 s after E7 (derived B) | B | Landing drained the seat; not a reversal | State after 2026-12-12T11:36:29Z |
| E9 | This fill16 row filed (`t_261212113755...`) | 2026-12-12T11:37:55Z, 86 s after E8 | D | Refill followed the zero reading within seconds | Any causal claim beyond timing |

Missing by name (NIC, never interpolated): claim note, SEEN note, mirror
notes (and with them any brief-404/mirror-lag interval), READY note
(second, author, branch-tip sha), and any FIX note for the audited row.
Without the READY second, filed->LANDED (E1->E7, 3245 s derived) cannot be
split into build, check and land-wait sub-legs.

### The full wave chain (git-measured, this run)

Walking forward from `73d5c28ac1de` gives exactly 17 commits, one
parent-contiguous chain, 2026-12-12T11:24:45Z-2026-12-12T11:25:28Z
(span 43 s), author clock = committer clock on all 17, inter-commit
gaps 2-5 s (5, 5, 2, 3, 2, 3, 3, 3, 2, 2, 2, 2, 3, 2, 2, 2).
`8179360f252a` is position 16 of 17 by ancestry. The chain is closed
independently of the brief's count at both ends: the preceding commit
(`9590ec7096e6`, 2026-12-12T11:24:40Z) ends 5 s before position 1
and the next commit (`94b3a106dde5`, 2026-12-12T11:30:23Z) begins
295 s after position 17 — the first gap is inside the chain's own rhythm
but the last gap is far outside it, so position 17 is the chain's last
commit in this block. Position 10 is git11's SL-PLAN commit
`689241799452` (2026-12-12T11:25:13Z), the 17th landed seat that
still holds a queued row (not zero) and carries no LANDED second in this
allocation (named, not interpolated). Positions 9 (git12, `83dde6b0c698`)
and 10 (git11) are SL-PLAN commits interleaved in the same lander block,
not pool-health studies; row id is the only stable join key.

Subject cohorts inside the one lander block are mixed: 15 pool-health
studies (fill38, cycle 168 replacements) plus 2 SL-PLAN rows (git11,
git12). The brief's "wave174" label names the refill cohort, not the
subject wave; row id is the only stable join key.

### The 16 paired offsets (derived M+B, this run)

This row's allocation names 16 of the 17 seats with LANDED seconds
(tier B); pairing each with its chain commit (tier M) gives n=16 points,
derived 2026-12-12 by `python3 -c` this run:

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

Band 149-155 s, span 6 s. Three facts survive the full pairing:
(1) commit order equals LANDED order for all 16 — zero inversions,
measured not assumed; (2) the offset is flat across the whole wave
(149-155 s, one 6 s band): the commit loop spans 43 s over 16 gaps
(mean 2.7 s) while the flip loop spans 40 s over 15 allocated gaps
(mean 2.7 s), so the two loops are paced identically and the offset
cannot drift — contrast wave37, where the commit loop (mean gap 14.5 s)
ran ~2.5x slower than the flip loop (mean gap 5.9 s) and the offset
drifted 493->274 s; (3) there is no pooled step to quote as a wave
constant either way: here the whole band is 6 s wide, so a single median
(150 s) is honest only because the band is tight, not because the
offset is constant by construction. Constant clock skew predicts no
fall and holds here; a fixed batch delay predicts the gaps mirror and
also holds here; the two readings are indistinguishable from this wave
alone, which is exactly why the per-row stamp (Finding 1) is needed.

### Latency (derived 2026-12-12, `python3 -c` this run)

| Measure | Value | Reading |
|---|---|---|
| filed (D, 2026-12-12T10:33:52Z) -> landed commit (M, 11:25:26Z) | 3094 s | issue-to-commit, includes builder work + READY wait |
| filed (D) -> LANDED note (B, 11:27:57Z) | 3245 s (54.1 min) | issue-to-land, includes the landing pass |
| git14 commit (M) -> LANDED note (B) | 151 s | proxy only (see bound below); mid-band in the 149-155 s band |
| LANDED note (B, 11:27:57Z) -> probe (B, 11:36:29Z) | 512 s | flip-to-zero-reading interval |

The true READY->LANDED latency is **bounded two ways, measured
neither**, exactly as the predecessor waves found
(`studies/git14-wave37-landing-1212.md:250-259`, 2026-12-12): if the
landed author clock is the original branch commit clock (preserved),
READY precedes landing and READY->LANDED <= 151 s; if the sequential
2-5 s author=committer clocks are the lander's own chain stamps,
READY precedes the cherry-pick that created `8179360f252a`, so
READY->LANDED >= 151 s. Git alone cannot split the readings. Any
study quoting "READY->LANDED = 151 s" for this row would be inventing
the READY time.

### First-try status

For the **audited row itself**: the brief allocation names no FIX for
t_261212103352b857a3, the artefact carries its own STUDY note and
CHECK section and no own-FIX residue
(`git14-pool-health-census-method-1212.md:14-24,465-473`, 2026-12-12 —
its only FIX narrative is the subject's, trap above), and the landed
diff is a single new file with no rebase residue. So: **first-try
landing at artefact + brief level**, with the per-note chain (any
SEEN/mirror/FIX notes before READY) unresolved in clone. Kit rule K05
(a new READY required after a FIX, `burst/KIT_PREAMBLE.txt:28`,
2026-12-12) has no evidenced FIX to answer for this row.
Brief-404/mirror lag is NIC either way: with no mirror note in the
clone there is no interval to measure, and the filed->commit leg
(3094 s) is builder turn time dominated, not evidence of mirror delay.
(This row's own brief was readable at claim; that proves nothing about
the audited row's mirror leg.)

## Findings

1. **Position 16 of 17 commits, 15th of 16 allocated flips.** The
   audited commit is position 16 of 17 by parentage (M, this run), its
   brief LANDED second 2026-12-12T11:27:57Z is the 15th of the 16
   allocated seats (git11 at position 10 is unallocated, hence the
   one-off between the two ranks), and its 151 s proxy sits mid-band.
   Chain position predicts its LANDED order exactly here (Finding 2)
   but proves nothing about latency.
2. **Order is preserved for all 16 pairings, a fourth wave running.**
   Commit order = LANDED order with zero inversions (M+B, n=16, this
   run), repeating wave34's and wave37's measured property — and still
   not a latency: order holds while both spacings differ (Finding 3).
3. **The offset holds flat, 149-155 s, no drift and no pool.** Flat
   across all 16 points (band 149-155 s, span 6 s) because the commit
   loop (mean gap 2.7 s) and the flip loop (mean gap 2.7 s) are paced
   identically. This is the opposite of wave37's continuous drift
   (493->274 s, span 219 s) and wave35's taper (245->188 s): here
   neither loop outruns the other, so the offset cannot shrink. Constant
   skew and fixed batch delay both survive this wave (they are
   indistinguishable when the gaps match), so this wave alone cannot
   decide between them — only a per-row stamp with both clocks can.
4. **READY->LANDED is a bound with an undecidable sign, an eighth
   time.** 151 s is an upper bound under preserved clocks and a lower
   bound under lander-stamped clocks (latency section). The stamp every
   predecessor ranked first is still absent: `enqueued_at` has no hit in
   `superleader/` or `tools/` (grep exit 1 this run, 2026-12-12), so
   the durable per-row clock record remains unbuilt.
5. **Author = committer on all 17 chain commits, gaps 2-5 s.** Seventeen
   seats do not commit in that cadence; these clocks are one sequential
   process's stamps (preserved-original, lander-set, or driver-built
   indistinguishable from the clone). Quoting them as agent READY times
   repeats the artefact error.
6. **Zero-at-probe closes the loop in 512 s, refill in 86 s.**
   LANDED 2026-12-12T11:27:57Z -> probe OPEN=0 2026-12-12T11:36:29Z
   -> this fill16 row filed 2026-12-12T11:37:55Z (E7/E8/E9). A landing
   predictably drains its seat; the refill trigger fired on the zero
   reading, faster than the wave37 cycle (212 s + 22 s).
7. **Honest negatives:** (a) no claim/SEEN/mirror/READY note time for
   the audited row is claimed — absent from clone, so brief-404/mirror lag
   is unmeasurable here, not zero; (b) branch-tip (pre-land) sha
   identity is unverified — patch equivalence (sole commit, single-file
   diff, blob equality) is what is proved; (c) the 1 unallocated chain
   seat (position 10, git11) has no LANDED second in this allocation, so
   the 16-point band is not a 17-point band; (d) the audited row's
   artefact is a study of the census freeze-method, not of this landing,
   and its internal evidence must not be quoted as this row's try-count
   (trap above); (e) subject cohorts mix pool-health studies and SL-PLAN
   rows inside one block, so any "wave174 latency" quoted by subject
   slug would silently pool cohorts.

## Ranked conclusion (first = do first)

1. **Stamp one clock line per landed row at landing** — READY note time,
   branch sha, landed sha + clocks, LANDED note time, chain position —
   in the landing pass snapshot loop
   (`superleader/landing_process.py:983-987`, read this run) with a test
   asserting the fields are emitted per row (red first, then green).
   Eight measured waves (wave27, wave28, wave30, wave31, wave34,
   wave35, wave37, this one) now show the same undecidable bound, and
   wave174 adds the complementary failure mode: when the two loops happen
   to be paced identically the offset looks constant and both skew and
   batch-delay explanations survive — only a per-row stamp with both
   clocks on one line splits batch delay from skew from lander-stamped
   clocks (Findings 3-5).
2. **Report wave lag as range + shape, not one median.** Here 149-155 s
   flat (n=16) while wave37 was 493->274 s tapering (n=23); a single
   median across either wave describes no actual end row. Segment the
   block by pacing regime (commit gap vs flip gap) before quoting speed,
   and name the shape (flat / taper / drift) alongside the band.
3. **Join waves by row id, never by wave label.** One lander block here
   mixes 15 pool-health studies and 2 SL-PLAN rows under a "wave174"
   refill label (2026-12-12); the commit-subject row id is the only
   stable key. Print both labels beside any wave claim, or the census
   silently mixes cohorts (Finding 7e;
   `studies/git34-wave35-firstflip-1212.md` rule 2, 2026-12-12).
4. **Quote READY->LANDED as a bound with its condition named**
   (<= 151 s preserved-clock reading, >= 151 s lander-stamped reading),
   never as the proxy. Issue-to-land 3245 s is turn time, not lander
   wait.
5. **Verify landed shas by diff, not by brief:** sole commit for the
   file, parent diff = the one allocated file, blob equality — as done
   here for `8179360f252a...`. PASS-ID is stated as PASS-ID;
   byte-equality against the dead branch patch is NIC (E5).

First executable step (this cycle, no behaviour change): add the
Finding-1 log line in the landing snapshot loop with its red-first test;
it makes the next wave's order, shape and latency decidable from
records alone and settles Finding 5.

## Sources

| # | Source | Date | Class / used for |
|---|---|---|---|
| S1 | fill16 brief for this row (allocation: git14 row t_261212103352b857a3 done 2026-12-12T11:27:57Z; wave 2026-12-12T11:27:20Z-11:28:00Z; probe 2026-12-12T11:36:29Z OPEN=0; scoped landed >=768, open >=50, every-seat >=1) | 2026-12-12 | method (2y) — E7, E8, freeze context |
| S2 | This run's git replay at HEAD `43a2505e042e` (17-commit parent chain 2026-12-12T11:24:45Z-11:25:28Z, `8179360f252a` parent/stat/blob/ancestry, sole commit for the landed file, 16 paired offsets) | 2026-12-12 | tool (60d) — E1-negative, E6, chain, latencies |
| S3 | Audited row's landed artefact `studies/git14-pool-health-census-method-1212.md` (own STUDY note lines 14-24; CHECK lines 465-473) | 2026-12-12 | tool (60d) — E4, first-try |
| S4 | `studies/git14-wave37-landing-1212.md` (wave37 drift 493->274 s lines 220-239; bounded-latency lines 250-259; row-id join rule in ranked conclusion) | 2026-12-12 | tool (60d) — Findings 2-3 method, latency bound form |
| S5 | `studies/git34-wave35-firstflip-1212.md` (wave35 drift 245->188 s lines 304-306; row-id join rule in ranked conclusion) and `studies/git6-wave35-landing-1212.md` (absent test_study_door.py precedent) | 2026-12-12 | tool (60d) — Findings 2-3 method, STUDY-note form |
| S6 | `superleader/landing_process.py` (snapshot loop lines 983-987) and `superleader/land_gate.py` (`decide()` lines 110-159; FIX-after-READY hold; READY sha-prefix leg); `enqueued_at` grep empty this run | 2026-12-09 | tool (60d) — gate rule form, Finding 1/4 |
| S7 | `burst/KIT_PREAMBLE.txt` FIRST-GO line 16 and K05 line 28 (FIX after READY voids landability until a new READY) | 2026-12-12 | method (2y) — STUDY-note form, first-try reading |
| S8 | `tools/study_freshness_check.py` lines 1-8 (60d tool / 2y method thresholds; reference date from the Date line) | 2026-12-10 | tool (60d) — source classes above |
| S9 | `tests/test_fill23_claim_to_land_1210.py:147` (row-id decode: first 12 digits YYMMDDHHMMSS UTC, validated 2026-12-10) | 2026-12-10 | method (2y) — E1, E9 filed seconds |

9 dated sources; tool sources S2-S6, S8 are within 60 days of 2026-12-12,
method sources S1, S7, S9 within 2 years. Hub note seconds
(claim/SEEN/mirror/READY/FIX-author for the audited row) are absent
(NIC) wherever graded above; nothing hub-side was re-measured in this
clone, and no number above rests on an invented timestamp.

## CHECK

`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git14-wave174-landing-1212.md`
must be >= 5; `python3 tools/study_freshness_check.py
studies/git14-wave174-landing-1212.md` exit 0; `git status` shows only
this file added by this row. Measured counts are carried on the row
READY note (pasting the freshness summary here would add dated lines and
inflate the brief grep count).

## Row note (for row t_2612121137557bb7b2)

- Stand-down (done-when 0): checked 2026-12-12 on base 43a2505 —
  `studies/git14-wave174-landing-1212.md` absent; grep for
  `wave174-landing-1212` over the clone returns no hits; no sibling
  landing stands this row down.
- Common audit: this row's audited row t_261212103352b857a3 landed
  commit 8179360f252a at 2026-12-12T11:25:26Z, LANDED note
  2026-12-12T11:27:57Z, commit->LANDED proxy 151 s, first-try at
  artefact + brief level (no FIX evidenced); READY->LANDED latency
  bounded <= 151 s (preserved clocks) / >= 151 s (lander-stamped
  clocks), undecidable in clone. Wave offsets 149-155 s flat (n=16),
  zero inversions.
- Winner: stamp one clock line per landed row at landing (option 1,
  ranked conclusion) — per-row READY/LANDED clocks + chain position in
  the landing snapshot loop, red-first test.
- CHECK outputs (checker run, 2026-12-12): brief CHECK count and
  freshness exit 0 and suite last line carried on the READY note below.

READY burst/t_2612121137557bb7b2 34cc1872344c0870f4fc05b252ed846423bdbbc1

CHECK outputs (checker run, 2026-12-12): brief CHECK
`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git14-wave174-landing-1212.md`
-> 69, exit 0; freshness -> exit 0, dated=15, oldest=2026-12-09,
reference=2026-12-12; suite -> 5093 passed, 4 skipped, 312 xfailed
on the READY note.

## FILES

studies/git14-wave174-landing-1212.md (new, this file only)
