# git14 wave31 landing 2026-12-12: chain position 5 of 25, order preserved, offset break at the long gap

Slug: `git14-wave31-landing-1212` · Date: 2026-12-12 · Seat: git14 ·
This row: t_261212041834c381c7 · Audited row: t_26121203234852174b
(`git14-wave28-lastflip-1212` [fill2], LANDED 2026-12-12T04:12:21Z per brief,
position 5 of the brief's 25-row wave)

FILES: studies/git14-wave31-landing-1212.md (new, this study only)

## STUDY note (5 parts, before any edit, per FIRST-GO)

- **ASKS:** One study (15-60 min) from hub row/note evidence for seat git14,
  zeroed by the 2026-12-12 landing wave (burst_lander LANDED notes
  2026-12-12T04:12:13Z-2026-12-12T04:13:10Z, leader probe
  2026-12-12T04:18:25Z OPEN=0): the audited row's own note chain
  (claim/SEEN/mirror -> READY at/by/sha -> LANDED note sha/at),
  READY->LANDED latency, first-try or FIX-rounds, brief-404/mirror lag
  if any, then >=5 dated sources + a ranked fleet lesson (first = do
  first). Stand-down if this file landed first from another row. Cite
  row ids + note timestamps; state freeze times; never invent numbers.
- **BEST:** Extend, do not rebuild. The landed artefact itself
  (`studies/git14-wave28-lastflip-1212.md`, commit `c791499fb637`,
  2026-12-12) is the audited row's deliverable; the closest predecessor
  method is the same seat's wave28 study (2026-12-12, bounded latency,
  offset-break reading) re-tested on wave30 by
  `studies/git2-wave30-landing-1212.md` (2026-12-12). This study adds
  only what neither carries: this wave's own 25-commit chain measured
  end to end, and 16 brief-timed commit->LANDED pairings from this
  row's allocation (the audited row plus 15 chain-mates), enough to
  test order preservation and the offset band, not just two points.
  No new tool; no hub second is upgraded to measured.
- **DATA:** Measured 2026-12-12 in this worktree at HEAD
  `f4ea304727ec2e00dcf7b1b5fe41d7496c611a27` (committer
  2026-12-12T04:53:05Z). Landed commit
  `c791499fb6378887fa935d733088ba42c6801b25` (author = committer
  2026-12-11T23:09:25-05:00 = 2026-12-12T04:09:25Z) is an ancestor of
  HEAD, names seat git14 + the audited row id, changes exactly 1 file
  (+313, the allocated study), and its blob equals the worktree file.
  The 25 commits from `a6574fd0790296ab6ce0027754260338c5213d8e`
  (2026-12-12T03:53:11Z, parent of first) form one parent-contiguous
  chain (measured this run), audited commit at position 5.
  Brief-stated (tier B, hub): wave LANDED notes
  2026-12-12T04:12:13Z-2026-12-12T04:13:10Z, audited row LANDED
  2026-12-12T04:12:21Z, leader probe 2026-12-12T04:18:25Z OPEN=0,
  36 READY rows awaiting verdicts and 7 HELP-blocked rows at the
  freeze. No board DB in clone, so claim, SEEN, mirror, READY-note
  and FIX-author seconds for the audited row are absent (NIC) and
  brief-404/mirror lag cannot be measured from the clone.
- **PLAN:** (1) stand-down check (file absent before this round:
  `ls` exit 2, verified before the first edit); (2) replay the landed
  commit (parent, stat, blob equality, sole-commit-for-file) and walk
  the 25-commit parent chain from `a6574fd07902`; (3) pair the 16
  allocation LANDED seconds (tier B) with their chain commits
  (tier M), compute offsets and order; (4) tabulate the audited row's
  own chain with a tier per step, keeping its artefact's subject
  chain separate; (5) bound READY->LANDED both ways the clocks allow;
  (6) ranked conclusion, first = do first; (7) checker sub-agent
  re-runs brief CHECK, freshness and the full suite.
- **DONE-10/10:** file exists non-empty; brief CHECK
  (`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git14-wave31-landing-1212.md`
  >= 5) passes with the measured count carried on the row's READY
  note; evidence table carries the audited row id + timestamps +
  LANDED sha with tiers; >=5 dated sources inside thresholds; ranked
  conclusion (first = do first); freshness check exit 0; `git status`
  shows only this studies file added by this row (the pre-existing
  harness `opencode.json` edit predates this row, is left untouched
  by the commit, and is restored before commit as predecessors
  recorded); full suite green via `python3 -m pytest -q`, last line
  on the READY note.

Stand-down: `studies/git14-wave31-landing-1212.md` did not exist before
this round (verified before the first edit, `ls` exit 2), so Done-when 0
is not triggered.

## Question

The audited row t_26121203234852174b landed seat git14's study
`git14-wave28-lastflip-1212` in the brief's 25-row wave (LANDED notes
2026-12-12T04:12:13Z-2026-12-12T04:13:10Z, this row at
2026-12-12T04:12:21Z, leader probe 2026-12-12T04:18:25Z OPEN=0; all
brief tier B, 2026-12-12). What is this row's *own* note chain and
READY->LANDED latency, was it first-try or a FIX round, and does the
wave30 predecessor's bounded-latency reading survive a wave where 16
LANDED seconds can be paired instead of 2?

Freeze times, stated once: audited row filed 2026-12-12T03:23:48Z
(row-id decode, tier D); landed-commit chain
2026-12-12T04:09:16Z-2026-12-12T04:10:09Z (tier M, this run);
LANDED-note wave 2026-12-12T04:12:13Z-2026-12-12T04:13:10Z (tier B,
brief); leader probe 2026-12-12T04:18:25Z (tier B); this row (fill16)
filed 2026-12-12T04:18:34Z (row-id decode, 9 s after the probe); this
replay at HEAD `f4ea3047` on 2026-12-12, after the probe. Other-rows
context at the brief freeze (tier B, decays immediately): 36 READY
rows awaited verdicts and 7 HELP-blocked rows stayed blocked; cited
as state at the freeze only, never as current state.

## Evidence boundary (read before the tables)

- **Brief-relayed only (tier B):** the LANDED-note wave window, the
  audited row's LANDED second (2026-12-12T04:12:21Z) and the other 15
  allocated seats' LANDED seconds, the 04:18:25Z probe, and the 36/7
  other-rows counts. The board is not in this clone, so no
  claim/SEEN/mirror/READY note time for the audited row can be read
  or recomputed here, and brief-404/mirror lag is NIC, named not
  guessed.
- **Git-measured (tier M, this run):** the 25-commit parent-contiguous
  chain and its clocks, the landed sha's parent/diff/blob, the
  sole-commit-for-file fact, and every commit->LANDED offset below as
  a derived M+B pairing.
- **Row-id decode (tier D):** filed seconds only, used as issue-time
  bounds.
- **Trap named once, inverted from the predecessor:** the audited
  row's own artefact audits a *different* row
  (t_2612120224195ad64b, `git14-round2-recovery-1212`). That subject's
  FIX 2026-12-12T01:39:21Z, re-READY 2026-12-12T02:00:02Z and LANDED
  2026-12-12T03:14:30Z
  (`studies/git14-wave28-lastflip-1212.md:107-113`, 2026-12-12) belong
  to the subject, never to the audited row — and the wave28 chain
  seconds inside that artefact (2026-12-12T03:09:23Z-03:14:30Z) are
  the previous wave's, not this wave's.

## Evidence table — audited row's own chain, graded per leg

Tiers: M = measured in git in this worktree 2026-12-12; B =
brief/hub-stated 2026-12-12, not re-measurable in clone; D = row-id
decode (derived); NIC = not in clone.

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Audited row filed (`t_261212032348...`) | 2026-12-12T03:23:48Z | D (row-id decode) | Issue-time bound for every later leg | Claim instant — filing decode is not a claim note |
| E2 | Claim note | absent | NIC | Nothing (named, not interpolated) | Claim second, claim author |
| E3 | SEEN / BURST / mirror notes; brief-404/mirror lag | absent (no board in clone) | NIC | Nothing (named, not interpolated) | Any check-evidence second or mirror-lag interval |
| E4 | STUDY note (FIRST-GO) | embedded in landed artefact, written before its first edit | M-text (`git14-wave28-lastflip-1212.md:10-65`) | The builder's own ASKS/BEST/DATA/PLAN/DONE record for this row | Its write second (only the landed commit's clock, E6) |
| E5 | READY note at/by, branch-tip sha | absent; branch ref gone from clone refs | NIC (M-negative, this run: no `burst/t_26121203234852174b` ref) | The READY leg exists only as the precondition of landing | READY second, author, or the sha it named |
| E6 | Landed commit `c791499fb637`, parent `6c6a4dfe3d83`, 1 file `studies/git14-wave28-lastflip-1212.md` +313/-0, subject names git14 + t_26121203234852174b; blob equals worktree file; sole commit for that file in all refs; ancestor of HEAD | committer = author 2026-12-12T04:09:25Z (from 2026-12-11T23:09:25-05:00) | M (`git show`/hash this run) | The READY'd work landed as exactly its allocated file at chain position 5 of 25 | That the hub LANDED second (E7) is this commit's second |
| E7 | Hub LANDED flip | 2026-12-12T04:12:21Z; commit->LANDED proxy 176 s (derived M+B) | B | Seat drained at this second; second-earliest allocated flip in the wave (git18 last at 04:13:10Z) | READY->LANDED latency (see bound below) |
| E8 | Leader probe OPEN=0 for git14 | 2026-12-12T04:18:25Z; 364 s after E7 (derived B) | B | Landing drained the seat; not a reversal | State after 2026-12-12T04:18:25Z |
| E9 | This fill16 row filed (`t_261212041834...`) | 2026-12-12T04:18:34Z, 9 s after E8 | D | Refill followed the zero reading within seconds | Any causal claim beyond timing |

Missing by name (NIC, never interpolated): claim note, SEEN note,
mirror notes (and with them any brief-404/mirror-lag interval), READY
note (second, author, branch-tip sha), and any FIX note for the
audited row. Without the READY second, filed->LANDED (E1->E7,
2913 s derived) cannot be split into build, check and land-wait
sub-legs.

### The full wave chain (git-measured, this run)

Walking forward from `a6574fd07902` gives exactly 25 commits, one
parent-contiguous chain, 2026-12-12T04:09:16Z-2026-12-12T04:10:09Z
(span 53 s), author clock = committer clock on all 25, inter-commit
gaps 1-3 s except one 11 s gap between positions 17 and 18
(2026-12-12T04:09:46Z -> 2026-12-12T04:09:57Z). `c791499fb637` is
position 5 of 25 by ancestry. The 26th commit
(`3adb38101f92`, 2026-12-12T04:14:26Z, hygiene sweep) begins 257 s
after the chain's last commit, which is what closes the wave slice
at 25 independently of the brief's count. Position 25 is git18's
commit `ff871c1fc235` (2026-12-12T04:10:09Z), the chain-mate whose
brief LANDED second (2026-12-12T04:13:10Z) is the wave's last.

### The 16 paired offsets (derived M+B, this run)

This row's allocation names 16 of the 25 seats with LANDED seconds
(tier B); pairing each with its chain commit (tier M) gives n=16
points, derived 2026-12-12 by `python3 -c` this run:

| pos | seat | commit (M) | LANDED (B) | offset |
|---|---|---|---|---|
| 5 | git14 | 04:09:25 | 04:12:21 | 176 s |
| 9 | git20 | 04:09:32 | 04:12:30 | 178 s |
| 10 | git34 | 04:09:34 | 04:12:33 | 179 s |
| 12 | git48 | 04:09:37 | 04:12:37 | 180 s |
| 13 | git33 | 04:09:39 | 04:12:39 | 180 s |
| 14 | git37 | 04:09:41 | 04:12:42 | 181 s |
| 16 | git47 | 04:09:44 | 04:12:49 | 185 s |
| 17 | git17 | 04:09:46 | 04:12:51 | 185 s |
| 18 | git16 | 04:09:57 | 04:12:54 | 177 s |
| 19 | git21 | 04:09:59 | 04:12:56 | 177 s |
| 20 | git41 | 04:10:01 | 04:12:58 | 177 s |
| 21 | git19 | 04:10:03 | 04:13:01 | 178 s |
| 22 | git42 | 04:10:04 | 04:13:03 | 179 s |
| 23 | git24 | 04:10:06 | 04:13:05 | 179 s |
| 24 | git36 | 04:10:08 | 04:13:08 | 180 s |
| 25 | git18 | 04:10:09 | 04:13:10 | 181 s |

Band 176-185 s (9 s span). Two facts survive the full pairing:
(1) commit order equals LANDED order for all 16 — no inversion,
measured not assumed; (2) the offset still breaks exactly at the
chain's only long gap: positions 17->18 have an 11 s commit gap but
only a 3 s LANDED gap, so the offset falls 185 s -> 177 s (8 s)
across one step, while end to end (position 5 -> 25) the commit gap
is 44 s against a 49 s LANDED gap (+5 s). A constant clock skew
predicts no fall; a fixed batch delay predicts the gaps mirror.
Neither survives — the two loops are paced independently, repeating
the wave27/wave28/wave30 predecessor finding on a fourth wave.

### Latency (derived 2026-12-12, `python3 -c` this run)

| Measure | Value | Reading |
|---|---|---|
| filed (D, 2026-12-12T03:23:48Z) -> landed commit (M, 04:09:25Z) | 2737 s | issue-to-commit, includes builder work + READY wait |
| filed (D) -> LANDED note (B, 04:12:21Z) | 2913 s (48.6 min) | issue-to-land, includes the landing pass |
| git14 commit (M) -> LANDED note (B) | 176 s | proxy only (see bound below); minimum of the 16 paired offsets |
| LANDED note (B, 04:12:21Z) -> probe (B, 04:18:25Z) | 364 s | flip-to-zero-reading interval |

The true READY->LANDED latency is **bounded two ways, measured
neither**, exactly as the predecessor waves found
(`studies/git2-wave30-landing-1212.md:146-154`, 2026-12-12): if the
landed author clock is the original branch commit clock (preserved),
READY precedes landing and READY->LANDED <= 176 s; if the sequential
1-3 s author=committer clocks are the lander's own chain stamps,
READY precedes the cherry-pick that created `c791499fb637`, so
READY->LANDED >= 176 s. Git alone cannot split the readings. Any
study quoting "READY->LANDED = 176 s" for this row would be
inventing the READY time.

### First-try status

For the **audited row itself**: the brief allocation names no FIX for
t_26121203234852174b, the artefact carries its own green CHECK section
and no own-FIX residue (`git14-wave28-lastflip-1212.md:306-313`,
2026-12-12 — its only FIX narrative is the subject row's, trap
above), and the landed diff is a single new file with no rebase
residue. So: **first-try landing at artefact + brief level**, with
the per-note chain (any SEEN/mirror/FIX notes before READY)
unresolved in clone. Kit rule K05 (a new READY required after a FIX,
`burst/KIT_PREAMBLE.txt:23`, 2026-12-12) has no evidenced FIX to
answer for this row. Brief-404/mirror lag is NIC either way: with no
mirror note in the clone there is no interval to measure, and the
filed->commit leg (2737 s) is builder turn time dominated, not
evidence of mirror delay.

## Findings

1. **Position 5 of 25, and the earliest paired offset.** The audited
   commit is position 5 of 25 by parentage (M, this run), its brief
   LANDED second 2026-12-12T04:12:21Z is the earliest of the 16
   allocated seats, and its 176 s proxy is the band minimum
   (176-185 s). Early chain position predicts its LANDED order
   exactly here (Finding 2) but proves nothing about latency.
2. **Order is preserved for all 16 pairings.** Commit order =
   LANDED order with zero inversions (M+B, n=16, this run). That is
   a measured property of this wave, stronger than the n=2 tail
   readings of the predecessor waves — and still not a latency:
   order can hold while both spacings differ (Finding 3).
3. **The offset break now localises to one step.** Offsets drift
   176 s -> 185 s across positions 5-17, then fall 8 s in a single
   step at the chain's only long gap (positions 17->18: commit gap
   11 s, LANDED gap 3 s), then re-cluster at 177-181 s. Constant
   skew and fixed batch delay both fail again, now on n=16 with the
   break pinned to one gap rather than a tail of two points.
4. **READY->LANDED is a bound with an undecidable sign, a fourth
   time.** 176 s is an upper bound under preserved clocks and a
   lower bound under lander-stamped clocks (latency section). The
   stamp both predecessor waves ranked first is still absent:
   `enqueued_at` has no hit in `superleader/` or `tools/` (grep exit
   1 this run, 2026-12-12), so the durable per-row clock record
   remains unbuilt.
5. **Author = committer on all 25 chain commits at 1-3 s gaps (one
   11 s).** Twenty-five seats do not commit in that cadence; these
   clocks are one sequential process's stamps (preserved-original,
   lander-set, or driver-built indistinguishable from the clone).
   Quoting them as agent READY times repeats the artefact error.
6. **Zero-at-probe closes the loop in 364 s, refill in 9 s.**
   LANDED 2026-12-12T04:12:21Z -> probe OPEN=0
   2026-12-12T04:18:25Z -> this fill16 row filed
   2026-12-12T04:18:34Z (E7/E8/E9). A landing predictably drains its
   seat; the refill trigger fired on the zero reading.
7. **Honest negatives:** (a) no claim/SEEN/mirror/READY note time
   for the audited row is claimed — absent from clone, so
   brief-404/mirror lag is unmeasurable here, not zero; (b)
   branch-tip (pre-land) sha identity is unverified — patch
   equivalence (sole commit, single-file diff, blob equality) is
   what is proved; (c) the other 9 seats in the 25-chain have no
   LANDED second in this allocation, so the 16-point band is not a
   25-point band; (d) the subject-row chain inside the artefact
   (trap above) must never be quoted as this row's try-count.

## Ranked conclusion (first = do first)

1. **Stamp one clock line per landed row at landing** — READY note
   time, branch sha, landed sha + clocks, LANDED note time, chain
   position — in the landing pass snapshot loop
   (`superleader/landing_process.py:983-987`, read this run) with a
   test asserting the fields are emitted per row (red first, then
   green). Four measured waves (wave27, wave28, wave30, this one)
   now show the same undecidable bound; only a per-row stamp with
   both clocks on one line splits batch delay from skew from
   lander-stamped clocks (Findings 3-5).
2. **Quote READY->LANDED as a bound with its condition named**
   (<= 176 s preserved-clock reading, >= 176 s lander-stamped
   reading), never as the proxy. Issue-to-land 2913 s is turn time,
   not lander wait.
3. **Use order preservation as a cheap wave receipt, once stamped:**
   commit order = LANDED order held for n=16 here (Finding 2) with
   zero inversions; a future inversion is a real anomaly to explain,
   not noise to average away.
4. **Pair audited-row chains by row id, and keep subject chains in
   their own column.** When a landed artefact audits another row's
   FIX recovery, the subject's FIX/READY seconds must never enter
   the audited row's latency or try-count (Finding 7d); grade each
   leg M/B/D/NIC as in E1-E9.
5. **Verify landed shas by diff, not by brief:** sole commit for the
   file, parent diff = the one allocated file, blob equality — as
   done here for `c791499fb637...`. PASS-ID is stated as PASS-ID;
   byte-equality against the dead branch patch is NIC (E5).

First executable step (this cycle, no behaviour change): add the
Finding-1 log line in the landing snapshot loop with its red-first
test; it makes the next wave's order and latency decidable from
records alone and settles Finding 5.

## Sources

| # | Source | Date | Class / used for |
|---|---|---|---|
| S1 | fill16 brief for this row (allocation: git14 row t_26121203234852174b done 2026-12-12T04:12:21Z; wave 2026-12-12T04:12:13Z-2026-12-12T04:13:10Z; probe 2026-12-12T04:18:25Z OPEN=0; 36 READY / 7 HELP-blocked context) | 2026-12-12 | method (2y) — E7, E8, freeze context |
| S2 | This run's git replay at HEAD `f4ea304727ec` (25-commit parent chain 2026-12-12T04:09:16Z-2026-12-12T04:10:09Z, `c791499fb637` parent/stat/blob/ancestry, sole commit for the landed file, 16 paired offsets) | 2026-12-12 | tool (60d) — E1-negative, E6, chain, latencies |
| S3 | Audited row's landed artefact `studies/git14-wave28-lastflip-1212.md` (own STUDY note lines 10-65; subject-chain seconds lines 107-113; CHECK lines 306-313) | 2026-12-12 | tool (60d) — E4, trap boundary, first-try |
| S4 | `studies/git2-wave30-landing-1212.md` (wave30 method: bounded latency lines 146-154, offset-band reading, stamp recipe) | 2026-12-12 | tool (60d) — Findings 3-4 method |
| S5 | `superleader/land_gate.py` (`decide()` lines 110-159; FIX-after-READY hold 134-137; READY sha-prefix leg 139-143) and `superleader/landing_process.py` snapshot loop lines 983-987; `enqueued_at` grep empty this run | 2026-12-09 | tool (60d) — gate rule form, Finding 1/4 |
| S6 | `burst/KIT_PREAMBLE.txt` FIRST-GO line 12 and K05 line 23 (FIX after READY voids landability until a new READY) | 2026-12-10 | method (2y) — STUDY-note form, first-try reading |
| S7 | `tools/study_freshness_check.py` lines 1-8 (60d tool / 2y method thresholds; reference date from the Date line) | 2026-12-10 | tool (60d) — source classes above |

7 dated sources; tool sources S2-S5, S7 are within 60 days of
2026-12-12, method sources S1, S6 within 2 years. Hub note seconds
(claim/SEEN/mirror/READY/FIX-author for the audited row) are absent
(NIC) wherever graded above; nothing hub-side was re-measured in this
clone, and no number above rests on an invented timestamp.

## CHECK

`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git14-wave31-landing-1212.md`
must be >= 5; `python3 tools/study_freshness_check.py
studies/git14-wave31-landing-1212.md` exit 0; `git status` shows only
this file added by this row. Measured counts are carried on the row
READY note with the suite last line (pasting the freshness summary
here would add dated lines and inflate the brief grep count).
