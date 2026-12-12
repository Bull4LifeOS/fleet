# git14 wave34 landing 2026-12-12: chain position 6 of 25, order preserved, offset breaks pooled at the long gaps

Slug: `git14-wave34-landing-1212` · Date: 2026-12-12 · Seat: git14 ·
This row: t_261212052105b54ca9 · Audited row: t_261212041834c381c7
(`git14-wave31-landing-1212` [fill16], LANDED 2026-12-12T05:14:09Z per brief,
position 6 of the brief's 25-row wave)

FILES: studies/git14-wave34-landing-1212.md (new, this study only)

## STUDY note (5 parts, before any edit, per FIRST-GO)

- **ASKS:** One study (15-60 min) from hub row/note evidence for seat git14,
  zeroed by the 2026-12-12 landing wave (burst_lander landed 25 git rows,
  done_at 2026-12-12T05:13:55Z-2026-12-12T05:14:52Z per brief; leader probe
  2026-12-12T05:20:55Z OPEN=0): the audited row's own note chain
  (claim/SEEN/mirror -> READY at/by/sha -> LANDED note sha/at),
  READY->LANDED latency, first-try or FIX-rounds, brief-404/mirror lag
  if any, then >=5 dated sources + a ranked fleet lesson (first = do
  first). Stand-down if this file landed first from another row. Cite
  row ids + note timestamps; state freeze times; never invent numbers.
- **BEST:** Extend, do not rebuild. The landed artefact itself
  (`studies/git14-wave31-landing-1212.md`, commit `c51e579aaf9f`,
  2026-12-12) is the audited row's deliverable; the closest predecessor
  method is the same seat's wave31 study (2026-12-12, n=16 paired
  offsets, offset break localised to one step) re-tested on wave33 by
  `studies/git5-wave33-landing-1212.md` (2026-12-12). This study adds
  only what neither carries: this wave's own 25-commit chain measured
  end to end, and 16 brief-timed commit->LANDED pairings from this
  row's allocation (the audited row plus 15 chain-mates), enough to
  test order preservation and where the offset breaks now sit.
  No new tool; no hub second is upgraded to measured.
- **DATA:** Measured 2026-12-12 in this worktree at HEAD
  `7b37e40f2c6dad7ae796213c70ba3b337bb9fb43` (committer
  2026-12-12T05:52:54Z). Landed commit
  `c51e579aaf9fb7f79f911e2ae4bf9a19c715a00a` (author = committer
  2026-12-12T05:10:41Z) is an ancestor of HEAD, names seat git14 + the
  audited row id, changes exactly 1 file (+338, the allocated study),
  and its blob equals the worktree file. The 25 commits from
  `f4ea304727ec2e00dcf7b1b5fe41d7496c611a27` (2026-12-12T04:53:05Z,
  parent of first) form one parent-contiguous chain (measured this
  run), audited commit at position 6.
  Brief-stated (tier B, hub): wave done_at
  2026-12-12T05:13:55Z-2026-12-12T05:14:52Z, audited row done
  2026-12-12T05:14:09Z, leader probe 2026-12-12T05:20:55Z OPEN=0,
  35 READY rows awaiting verdicts and 7 HELP-blocked rows at the
  freeze. No board DB in clone, so claim, SEEN, mirror, READY-note
  and FIX-author seconds for the audited row are absent (NIC) and
  brief-404/mirror lag cannot be measured from the clone.
- **PLAN:** (1) stand-down check (file absent before this round:
  `ls` exit 2, verified before the first edit); (2) replay the landed
  commit (parent, stat, blob equality, sole-commit-for-file) and walk
  the 25-commit parent chain from `f4ea304727ec`; (3) pair the 16
  allocation done seconds (tier B) with their chain commits
  (tier M), compute offsets and order; (4) tabulate the audited row's
  own chain with a tier per step, keeping its artefact's subject
  chain separate; (5) bound READY->LANDED both ways the clocks allow;
  (6) ranked conclusion, first = do first; (7) checker sub-agent
  re-runs brief CHECK, freshness and the full suite.
- **DONE-10/10:** file exists non-empty; brief CHECK
  (`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git14-wave34-landing-1212.md`
  >= 5) passes with the measured count carried on the row's READY
  note; evidence table carries the audited row id + timestamps +
  LANDED sha with tiers; >=5 dated sources inside thresholds; ranked
  conclusion (first = do first); freshness check exit 0; `git status`
  shows only this studies file added by this row (the pre-existing
  harness `opencode.json` edit predates this row, is left untouched
  by the commit, and is restored before commit as predecessors
  recorded); full suite green via `python3 -m pytest -q`, last line
  on the READY note.

Stand-down: `studies/git14-wave34-landing-1212.md` did not exist before
this round (verified before the first edit, `ls` exit 2), so Done-when 0
is not triggered.

## Question

The audited row t_261212041834c381c7 landed seat git14's study
`git14-wave31-landing-1212` in the brief's 25-row wave (done_at
2026-12-12T05:13:55Z-2026-12-12T05:14:52Z, this row at
2026-12-12T05:14:09Z, leader probe 2026-12-12T05:20:55Z OPEN=0; all
brief tier B, 2026-12-12). What is this row's *own* note chain and
READY->LANDED latency, was it first-try or a FIX round, and does the
wave31 predecessor's bounded-latency reading survive a wave where the
offset breaks no longer sit on a single step?

Freeze times, stated once: audited row filed 2026-12-12T04:18:34Z
(row-id decode, tier D); landed-commit chain
2026-12-12T05:09:36Z-2026-12-12T05:12:04Z (tier M, this run);
LANDED-note wave 2026-12-12T05:13:55Z-2026-12-12T05:14:52Z (tier B,
brief); leader probe 2026-12-12T05:20:55Z (tier B); this row (fill16b)
filed 2026-12-12T05:21:05Z (row-id decode, 10 s after the probe); this
replay at HEAD `7b37e40f` on 2026-12-12, after the probe. Other-rows
context at the brief freeze (tier B, decays immediately): 35 READY
rows awaited verdicts and 7 HELP-blocked rows stayed blocked; cited
as state at the freeze only, never as current state.

## Evidence boundary (read before the tables)

- **Brief-relayed only (tier B):** the LANDED-note wave window, the
  audited row's LANDED second (2026-12-12T05:14:09Z) and the other 15
  allocated seats' done seconds, the 05:20:55Z probe, and the 35/7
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
- **Trap named once, inverted again:** the audited row's own artefact
  audits a *different* row (t_26121203234852174b,
  `git14-wave28-lastflip-1212`). That subject's FIX
  2026-12-12T01:39:21Z, re-READY 2026-12-12T02:00:02Z and LANDED
  2026-12-12T03:14:30Z (`studies/git14-wave31-landing-1212.md:112-120`,
  2026-12-12) belong to the subject, never to the audited row — and
  the wave31 chain seconds inside that artefact
  (2026-12-12T04:09:16Z-04:13:10Z) are the previous-previous wave's,
  not this wave's.

## Evidence table — audited row's own chain, graded per leg

Tiers: M = measured in git in this worktree 2026-12-12; B =
brief/hub-stated 2026-12-12, not re-measurable in clone; D = row-id
decode (derived); NIC = not in clone.

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Audited row filed (`t_261212041834...`) | 2026-12-12T04:18:34Z | D (row-id decode; `studies/git14-wave31-landing-1212.md:138`) | Issue-time bound for every later leg | Claim instant — filing decode is not a claim note |
| E2 | Claim note | absent | NIC | Nothing (named, not interpolated) | Claim second, claim author |
| E3 | SEEN / BURST / mirror notes; brief-404/mirror lag | absent (no board in clone) | NIC | Nothing (named, not interpolated) | Any check-evidence second or mirror-lag interval |
| E4 | STUDY note (FIRST-GO) | embedded in landed artefact, written before its first edit | M-text (`git14-wave31-landing-1212.md:10-69`) | The builder's own ASKS/BEST/DATA/PLAN/DONE record for this row | Its write second (only the landed commit's clock, E6) |
| E5 | READY note at/by, branch-tip sha | absent; branch ref gone from clone refs | NIC (M-negative, this run: no `burst/t_261212041834c381c7` ref) | The READY leg exists only as the precondition of landing | READY second, author, or the sha it named |
| E6 | Landed commit `c51e579aaf9f`, parent `263e872a08df`, 1 file `studies/git14-wave31-landing-1212.md` +338/-0, subject names git14 + t_261212041834c381c7; blob equals worktree file; sole commit for that file in all refs; ancestor of HEAD | committer = author 2026-12-12T05:10:41Z (from 2026-12-12T00:10:41-05:00) | M (`git show`/hash this run) | The READY'd work landed as exactly its allocated file at chain position 6 of 25 | That the hub LANDED second (E7) is this commit's second |
| E7 | Hub LANDED flip | 2026-12-12T05:14:09Z; commit->LANDED proxy 208 s (derived M+B) | B | Seat drained at this second; third-earliest allocated flip in the wave (git43 first at 05:13:55Z) | READY->LANDED latency (see bound below) |
| E8 | Leader probe OPEN=0 for git14 | 2026-12-12T05:20:55Z; 406 s after E7 (derived B) | B | Landing drained the seat; not a reversal | State after 2026-12-12T05:20:55Z |
| E9 | This fill16b row filed (`t_261212052105...`) | 2026-12-12T05:21:05Z, 10 s after E8 | D | Refill followed the zero reading within seconds | Any causal claim beyond timing |

Missing by name (NIC, never interpolated): claim note, SEEN note,
mirror notes (and with them any brief-404/mirror-lag interval), READY
note (second, author, branch-tip sha), and any FIX note for the
audited row. Without the READY second, filed->LANDED (E1->E7,
3335 s derived) cannot be split into build, check and land-wait
sub-legs.

### The full wave chain (git-measured, this run)

Walking forward from `f4ea304727ec` gives exactly 25 commits, one
parent-contiguous chain, 2026-12-12T05:09:36Z-2026-12-12T05:12:04Z
(span 148 s), author clock = committer clock on all 25, inter-commit
gaps 2-5 s except 47 s between positions 1 and 2
(2026-12-12T05:09:36Z -> 2026-12-12T05:10:23Z), 9 s and 8 s between
positions 14-15-16, and 13 s between positions 18 and 19.
`c51e579aaf9f` is position 6 of 25 by ancestry. The 26th commit
(`2ca394da9218`, 2026-12-12T05:28:00Z, kit preamble) begins 956 s
after the chain's last commit, which is what closes the wave slice
at 25 independently of the brief's count. Position 25 is git49's
commit `4f6b3fa42f82` (2026-12-12T05:12:04Z), the chain-mate whose
brief LANDED second (2026-12-12T05:14:52Z) is the wave's last.

### The 16 paired offsets (derived M+B, this run)

This row's allocation names 16 of the 25 seats with LANDED seconds
(tier B); pairing each with its chain commit (tier M) gives n=16
points, derived 2026-12-12 by `python3 -c` this run:

| pos | seat | commit (M) | LANDED (B) | offset |
|---|---|---|---|---|
| 1 | git43 | 05:09:36 | 05:13:55 | 259 s |
| 5 | git44 | 05:10:36 | 05:14:06 | 210 s |
| 6 | git14 | 05:10:41 | 05:14:09 | 208 s |
| 7 | git48 | 05:10:43 | 05:14:11 | 208 s |
| 8 | git42 | 05:10:45 | 05:14:13 | 208 s |
| 10 | git16 | 05:10:50 | 05:14:18 | 208 s |
| 11 | git46 | 05:10:53 | 05:14:20 | 207 s |
| 13 | git47 | 05:10:58 | 05:14:25 | 207 s |
| 14 | git50 | 05:11:01 | 05:14:28 | 207 s |
| 16 | git37 | 05:11:18 | 05:14:32 | 194 s |
| 17 | git36 | 05:11:21 | 05:14:34 | 193 s |
| 18 | git38 | 05:11:23 | 05:14:37 | 194 s |
| 20 | git45 | 05:11:43 | 05:14:41 | 178 s |
| 22 | git33 | 05:11:51 | 05:14:46 | 175 s |
| 23 | git41 | 05:11:54 | 05:14:48 | 174 s |
| 25 | git49 | 05:12:04 | 05:14:52 | 168 s |

Band 168-259 s (91 s span); excluding the position-1 first flip,
168-210 s (42 s span). Three facts survive the full pairing:
(1) commit order equals LANDED order for all 16 — no inversion,
measured not assumed; (2) the offset falls in three pooled steps,
not one: 259 s -> 210 s across the first allocated gap (commit gap
60 s over positions 1->5, LANDED gap 11 s), 207 s -> 194 s across
positions 14->16 (commit gap 17 s, LANDED gap 4 s), and
194 s -> 178 s across positions 18->20 (commit gap 20 s, LANDED gap
4 s) — each pooled fall sits exactly on the chain's long gaps
(47 s; 9 s + 8 s; 13 s + 7 s) while allocated LANDED gaps stay
2-5 s; (3) inside each pool the offset is near-constant
(207-210 s at positions 5-14; 193-194 s at 16-18; 168-178 s at
20-25, drifting). A constant clock skew predicts no fall; a fixed
batch delay predicts the gaps mirror. Neither survives — the two
loops are paced independently, repeating the
wave27/wave28/wave30/wave31 predecessor finding on a fifth wave,
with the break now pooled over adjacent long gaps instead of
pinned to one step.

### Latency (derived 2026-12-12, `python3 -c` this run)

| Measure | Value | Reading |
|---|---|---|
| filed (D, 2026-12-12T04:18:34Z) -> landed commit (M, 05:10:41Z) | 3127 s | issue-to-commit, includes builder work + READY wait |
| filed (D) -> LANDED note (B, 05:14:09Z) | 3335 s (55.6 min) | issue-to-land, includes the landing pass |
| git14 commit (M) -> LANDED note (B) | 208 s | proxy only (see bound below); inside the 207-210 s early pool |
| LANDED note (B, 05:14:09Z) -> probe (B, 05:20:55Z) | 406 s | flip-to-zero-reading interval |

The true READY->LANDED latency is **bounded two ways, measured
neither**, exactly as the predecessor waves found
(`studies/git14-wave31-landing-1212.md:206-215`, 2026-12-12): if the
landed author clock is the original branch commit clock (preserved),
READY precedes landing and READY->LANDED <= 208 s; if the sequential
2-5 s author=committer clocks are the lander's own chain stamps,
READY precedes the cherry-pick that created `c51e579aaf9f`, so
READY->LANDED >= 208 s. Git alone cannot split the readings. Any
study quoting "READY->LANDED = 208 s" for this row would be
inventing the READY time.

### First-try status

For the **audited row itself**: the brief allocation names no FIX for
t_261212041834c381c7, the artefact carries its own STUDY note and
CHECK section and no own-FIX residue
(`git14-wave31-landing-1212.md:10-69,331-338`, 2026-12-12 — its only
FIX narrative is the subject row's, trap above), and the landed diff
is a single new file with no rebase residue. So: **first-try landing
at artefact + brief level**, with the per-note chain (any
SEEN/mirror/FIX notes before READY) unresolved in clone. Kit rule
K05 (a new READY required after a FIX, `burst/KIT_PREAMBLE.txt:28`,
2026-12-12) has no evidenced FIX to answer for this row.
Brief-404/mirror lag is NIC either way: with no mirror note in the
clone there is no interval to measure, and the filed->commit leg
(3127 s) is builder turn time dominated, not evidence of mirror
delay.

## Findings

1. **Position 6 of 25, inside the tight early pool.** The audited
   commit is position 6 of 25 by parentage (M, this run), its brief
   LANDED second 2026-12-12T05:14:09Z is the third-earliest of the
   16 allocated seats, and its 208 s proxy sits in the 207-210 s
   pool spanning positions 5-14. Early chain position predicts its
   LANDED order exactly here (Finding 2) but proves nothing about
   latency.
2. **Order is preserved for all 16 pairings, a second wave running
   at n=16.** Commit order = LANDED order with zero inversions
   (M+B, n=16, this run), repeating wave31's measured property —
   and still not a latency: order can hold while both spacings
   differ (Finding 3).
3. **The offset break is pooled, in three falls.** 259 s at the
   first flip, then 210 s -> 207 s (positions 5-14), a 13 s fall
   across the 9 s + 8 s gap pair (positions 14->16), a 16 s fall
   across the 13 s + 7 s gap pair (positions 18->20), then a slow
   drift 178 s -> 168 s. Allocated LANDED gaps stay 2-5 s
   throughout (11 s only across the first allocated gap, positions
   1->5). Constant skew and fixed batch delay both fail again, now
   with the break pooled over adjacent long gaps rather than
   pinned to a single step as in wave31.
4. **READY->LANDED is a bound with an undecidable sign, a fifth
   time.** 208 s is an upper bound under preserved clocks and a
   lower bound under lander-stamped clocks (latency section). The
   stamp both predecessor waves ranked first is still absent:
   `enqueued_at` has no hit in `superleader/` or `tools/` (grep exit
   1 this run, 2026-12-12), so the durable per-row clock record
   remains unbuilt.
5. **Author = committer on all 25 chain commits, mostly 2-5 s
   gaps.** Twenty-five seats do not commit in that cadence; these
   clocks are one sequential process's stamps (preserved-original,
   lander-set, or driver-built indistinguishable from the clone).
   Quoting them as agent READY times repeats the artefact error.
6. **Zero-at-probe closes the loop in 406 s, refill in 10 s.**
   LANDED 2026-12-12T05:14:09Z -> probe OPEN=0
   2026-12-12T05:20:55Z -> this fill16b row filed
   2026-12-12T05:21:05Z (E7/E8/E9). A landing predictably drains its
   seat; the refill trigger fired on the zero reading.
7. **Honest negatives:** (a) no claim/SEEN/mirror/READY note time
   for the audited row is claimed — absent from clone, so
   brief-404/mirror lag is unmeasurable here, not zero; (b)
   branch-tip (pre-land) sha identity is unverified — patch
   equivalence (sole commit, single-file diff, blob equality) is
   what is proved; (c) the other 9 seats in the 25-chain
   (positions 2, 3, 4, 9, 12, 15, 19, 21, 24) have no LANDED second
   in this allocation, so the 16-point band is not a 25-point band;
   (d) the subject-row chain inside the artefact (trap above) must
   never be quoted as this row's try-count.

## Ranked conclusion (first = do first)

1. **Stamp one clock line per landed row at landing** — READY note
   time, branch sha, landed sha + clocks, LANDED note time, chain
   position — in the landing pass snapshot loop
   (`superleader/landing_process.py:983-987`, read this run) with a
   test asserting the fields are emitted per row (red first, then
   green). Five measured waves (wave27, wave28, wave30, wave31,
   this one) now show the same undecidable bound; only a per-row
   stamp with both clocks on one line splits batch delay from skew
   from lander-stamped clocks (Findings 3-5).
2. **Quote READY->LANDED as a bound with its condition named**
   (<= 208 s preserved-clock reading, >= 208 s lander-stamped
   reading), never as the proxy. Issue-to-land 3335 s is turn time,
   not lander wait.
3. **Use order preservation as a cheap wave receipt, once stamped:**
   commit order = LANDED order held for n=16 here and in wave31
   (Finding 2) with zero inversions; a future inversion is a real
   anomaly to explain, not noise to average away.
4. **Pair audited-row chains by row id, and keep subject chains in
   their own column.** When a landed artefact audits another row's
   FIX recovery, the subject's FIX/READY seconds must never enter
   the audited row's latency or try-count (Finding 7d); grade each
   leg M/B/D/NIC as in E1-E9.
5. **Verify landed shas by diff, not by brief:** sole commit for the
   file, parent diff = the one allocated file, blob equality — as
   done here for `c51e579aaf9f...`. PASS-ID is stated as PASS-ID;
   byte-equality against the dead branch patch is NIC (E5).

First executable step (this cycle, no behaviour change): add the
Finding-1 log line in the landing snapshot loop with its red-first
test; it makes the next wave's order and latency decidable from
records alone and settles Finding 5.

## Sources

| # | Source | Date | Class / used for |
|---|---|---|---|
| S1 | fill16b brief for this row (allocation: git14 row t_261212041834c381c7 done 2026-12-12T05:14:09Z; wave 2026-12-12T05:13:55Z-2026-12-12T05:14:52Z; probe 2026-12-12T05:20:55Z OPEN=0; 35 READY / 7 HELP-blocked context) | 2026-12-12 | method (2y) — E7, E8, freeze context |
| S2 | This run's git replay at HEAD `7b37e40f2c6d` (25-commit parent chain 2026-12-12T05:09:36Z-2026-12-12T05:12:04Z, `c51e579aaf9f` parent/stat/blob/ancestry, sole commit for the landed file, 16 paired offsets) | 2026-12-12 | tool (60d) — E1-negative, E6, chain, latencies |
| S3 | Audited row's landed artefact `studies/git14-wave31-landing-1212.md` (own STUDY note lines 10-69; trap boundary lines 112-120; bounded-latency lines 206-215; CHECK lines 331-338) | 2026-12-12 | tool (60d) — E4, trap boundary, first-try |
| S4 | `studies/git5-wave33-landing-1212.md` (wave33 method: freeze statement lines 10-17, dated sources before ranked conclusion) | 2026-12-12 | tool (60d) — Findings 2-3 method |
| S5 | `superleader/land_gate.py` (`decide()` lines 110-159; FIX-after-READY hold; READY sha-prefix leg) and `superleader/landing_process.py` snapshot loop lines 983-987; `enqueued_at` grep empty this run | 2026-12-09 | tool (60d) — gate rule form, Finding 1/4 |
| S6 | `burst/KIT_PREAMBLE.txt` FIRST-GO line 16 and K05 line 28 (FIX after READY voids landability until a new READY) | 2026-12-12 | method (2y) — STUDY-note form, first-try reading |
| S7 | `tools/study_freshness_check.py` lines 1-8 (60d tool / 2y method thresholds; reference date from the Date line) | 2026-12-10 | tool (60d) — source classes above |

7 dated sources; tool sources S2-S5, S7 are within 60 days of
2026-12-12, method sources S1, S6 within 2 years. Hub note seconds
(claim/SEEN/mirror/READY/FIX-author for the audited row) are absent
(NIC) wherever graded above; nothing hub-side was re-measured in this
clone, and no number above rests on an invented timestamp.

## CHECK

`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git14-wave34-landing-1212.md`
must be >= 5; `python3 tools/study_freshness_check.py
studies/git14-wave34-landing-1212.md` exit 0; `git status` shows only
this file added by this row. Measured counts are carried on the row
READY note with the suite last line (pasting the freshness summary
here would add dated lines and inflate the brief grep count).
