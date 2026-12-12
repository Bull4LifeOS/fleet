# git14 wave28 last flip 2026-12-12: chain position 25 of 25, own-row chain vs subject-row trap

Slug: `git14-wave28-lastflip-1212` · Date: 2026-12-12 · Seat: git14 ·
This row: t_26121203234852174b · Audited row: t_2612120224195ad64b
(`git14-round2-recovery-1212` [fill24], LANDED 2026-12-12T03:14:30Z per brief,
last flip of the brief's 25-row wave)

FILES: studies/git14-wave28-lastflip-1212.md (new, this study only)

## STUDY note (5 parts, before any edit, per FIRST-GO)

- **ASKS:** One study (15-60 min) from hub row/note evidence for seat git14,
  zeroed by the 2026-12-12T03:13:17Z-2026-12-12T03:14:30Z landing wave:
  the audited row's own note chain (claim/SEEN -> READY at/by/sha ->
  LANDED note sha/at), READY->LANDED latency, first-try or FIX-rounds,
  then >=5 dated sources + a ranked fleet lesson (first = do first).
  Stand-down if this file landed first from another row. Cite row ids +
  note timestamps; state freeze times; never invent numbers.
- **BEST:** Extend, do not rebuild. The landed artefact itself
  (`studies/git14-round2-recovery-1212.md`, commit `355727ad1f54`, 2026-12-12)
  is the audited row's deliverable and already carries that row's STUDY
  note and CHECK section. The closest predecessor method is
  `studies/git2-wave27-lastflip-1212.md` (2026-12-12, wave27 last flip:
  full-chain table, offset-break finding, bounded-latency reading);
  `studies/git13-wave27-firstflip-1212.md` (2026-12-12) covers the same
  wave27 chain from position 1. This study adds only what neither
  carries: this wave's own 25-commit chain measured end to end, this
  row's two brief-timed LANDED points (git31, git14), and an explicit
  guard against importing the audited row's *subject* chain. No new
  tool; no hub second is upgraded to measured.
- **DATA:** Measured 2026-12-12 in this worktree at HEAD
  `a6574fd0790296ab6ce0027754260338c5213d8e` (committer
  2026-12-11T22:53:11-05:00 = 2026-12-12T03:53:11Z). Landed commit
  `355727ad1f542773eccd439b8d67f41088b55b39` (committer
  2026-12-11T22:11:07-05:00 = 2026-12-12T03:11:07Z) is an ancestor of
  HEAD, names seat git14 + the audited row id, changes exactly 1 file
  (+244, the allocated study), and its blob equals the worktree file.
  The 25 commits ending at that sha form one parent-contiguous chain
  (measured this run). Brief-stated (tier B, hub): wave LANDED notes
  2026-12-12T03:13:17Z-2026-12-12T03:14:30Z, this row LANDED last at
  2026-12-12T03:14:30Z, git31 LANDED 2026-12-12T03:14:05Z, leader probe
  2026-12-12T03:23:42Z OPEN=0. No board DB in clone, so claim, SEEN,
  READY-note and FIX-author seconds for the audited row are absent
  (NIC) and never invented.
- **PLAN:** (1) stand-down check (file absent before this round: grep
  exit 2, verified before the first edit); (2) replay the landed commit
  (parent, stat, blob equality, sole-commit-for-file) and walk the
  25-commit parent chain ending at it; (3) tabulate the audited row's
  own chain with a tier per step, keeping the subject row's FIX/READY
  seconds in their own column; (4) compute the two brief-timed
  commit->LANDED offsets available (git31, git14) and bound
  READY->LANDED both ways the clocks allow; (5) ranked conclusion,
  first = do first; (6) checker sub-agent re-runs brief CHECK,
  freshness and the full suite.
- **DONE-10/10:** file exists non-empty; brief CHECK
  (`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git14-wave28-lastflip-1212.md`
  >= 5) passes with the measured count carried on the row's READY note;
  evidence table carries the audited row id + timestamps + LANDED sha
  with tiers; >=5 dated sources inside thresholds; ranked conclusion
  (first = do first); freshness check exit 0; `git status` shows only
  this studies file added by this row (the pre-existing harness
  `opencode.json` edit predates this row, is left untouched by the
  commit, and is restored before commit as predecessors recorded);
  full suite green via `python3 -m pytest -q`, last line on the READY
  note.

Stand-down: `studies/git14-wave28-lastflip-1212.md` did not exist before
this round (verified before the first edit, grep exit 2), so Done-when 0
is not triggered.

## Question

The audited row t_2612120224195ad64b landed seat git14's study
`git14-round2-recovery-1212` as the last flip of the brief's 25-row
wave (LANDED notes 2026-12-12T03:13:17Z-2026-12-12T03:14:30Z, this row
last at 2026-12-12T03:14:30Z, leader probe 2026-12-12T03:23:42Z
OPEN=0; all brief tier B, 2026-12-12). What is this row's *own* note
chain and READY->LANDED latency, was it first-try or a FIX round, and
what does the tail position prove — without borrowing the FIX/READY
seconds of the subject row that its artefact audits?

Freeze times, stated once: audited row filed 2026-12-12T02:24:19Z
(row-id decode, tier D); landed-commit chain 2026-12-12T03:09:23Z to
2026-12-12T03:11:07Z (tier M, this run); LANDED-note wave
2026-12-12T03:13:17Z to 2026-12-12T03:14:30Z (tier B, brief); leader
probe 2026-12-12T03:23:42Z (tier B); this row (fill2) filed
2026-12-12T03:23:48Z (row-id decode, 6 s after the probe); this replay
at HEAD `a6574fd0` on 2026-12-12, after the probe. Other-rows context
at the brief freeze (tier B, decays immediately): ~32 READY rows
awaited verdicts and 7 HELP-blocked rows stayed blocked; cited as
state at the freeze only, never as current state.

## Evidence boundary (read before the tables)

- **Brief-relayed only (tier B):** the LANDED-note wave window, this
  row's LANDED second (2026-12-12T03:14:30Z, "LAST flip of the
  25-wave"), git31's LANDED second (2026-12-12T03:14:05Z), the
  03:23:42Z probe, and the 32/7 other-rows counts. The board is not in
  this clone, so no claim/SEEN/READY note time for the audited row can
  be read or recomputed here.
- **Git-measured (tier M, this run):** the 25-commit parent-contiguous
  chain and its clocks, the landed sha's parent/diff/blob, and the
  sole-commit-for-file fact.
- **Row-id decode (tier D):** filed seconds only, used as issue-time
  bounds (house decode, cf. `studies/git14-round2-recovery-1212.md:94`,
  2026-12-12).
- **Trap named once:** the audited row's artefact audits a *different*
  row (t_2612120048395b90af, `own-wave18-update-1210`). That subject's
  FIX 2026-12-12T01:39:21Z, re-READY 2026-12-12T02:00:02Z sha
  `fe332e260daa`, LANDED 2026-12-12T02:12:51Z
  (`studies/git14-round2-recovery-1212.md:86-94`, 2026-12-12) belong to
  the subject, never to the audited row. Any chain that starts the
  audited row at 2026-12-12T01:39:21Z is borrowing another row's FIX.

## Evidence table — audited row's own chain, graded per leg

Tiers: M = measured in git in this worktree 2026-12-12; B =
brief/hub-stated 2026-12-12, not re-measurable in clone; D = row-id
decode (derived); NIC = not in clone.

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Audited row filed (`t_261212022419...`) | 2026-12-12T02:24:19Z | D (`git14-round2-recovery-1212.md:94`) | Issue-time bound for every later leg | Claim instant — filing decode is not a claim note |
| E2 | Claim note | absent | NIC | Nothing (named, not interpolated) | Claim second, claim author |
| E3 | SEEN / BURST / mirror notes | absent | NIC | Nothing (named, not interpolated) | Any check-evidence second |
| E4 | STUDY note (FIRST-GO) | embedded in landed artefact, written before its first edit | M-text (`git14-round2-recovery-1212.md:9-54`) | The builder's own ASKS/BEST/DATA/PLAN/DONE record for this row | Its write second (only the landed commit's clock, E6) |
| E5 | READY note at/by, branch-tip sha | absent; branch ref gone from clone refs | NIC (M-negative, this run: no `burst/t_2612120224195ad64b` ref) | The READY leg exists only as the precondition of landing | READY second, author, or the sha it named |
| E6 | Landed commit `355727ad1f54`, parent `5f376c64c8fa`, 1 file `studies/git14-round2-recovery-1212.md` +244/-0, subject names git14 + t_2612120224195ad64b; blob equals worktree file; sole commit for that file in all refs; ancestor of HEAD | committer = author 2026-12-12T03:11:07Z (from 2026-12-11T22:11:07-05:00) | M (`git show`/hash this run) | The READY'd work landed as exactly its allocated file at chain position 25 of 25 | That the hub LANDED second (E7) is this commit's second |
| E7 | Hub LANDED flip, last of the 25-wave | 2026-12-12T03:14:30Z; commit->LANDED proxy 203 s (derived M+B) | B | Wave tail position; seat drained at this second | READY->LANDED latency (see bound below) |
| E8 | Leader probe OPEN=0 for git14 | 2026-12-12T03:23:42Z; 552 s after E7 (derived B) | B | Landing drained the seat; not a reversal | State after 2026-12-12T03:23:42Z |
| E9 | This fill2 row filed (`t_261212032348...`) | 2026-12-12T03:23:48Z, 6 s after E8 | D | Refill followed the zero reading within seconds | Any causal claim beyond timing |

Missing by name (NIC, never interpolated): claim note, SEEN note,
READY note (second, author, branch-tip sha), and any FIX note for the
audited row. Without the READY second, filed->LANDED
(E1->E7, 3011 s derived) cannot be split into build, check and
land-wait sub-legs.

### The full wave chain (git-measured, this run)

Walking parents back from `355727ad1f54` gives exactly 25 commits,
one parent-contiguous chain, 2026-12-12T03:09:23Z-2026-12-12T03:11:07Z
(span 104 s), author clock = committer clock on all 25, inter-commit
gaps 1-14 s (mostly 2-3 s; the long gaps are 10 s, 13 s, 14 s early in
the chain and 9 s, 9 s, 7 s at positions 20-22). `355727ad1f54` is
position 25 of 25 by ancestry — the last commit of the chain — which
matches the brief's "LAST flip" at tier B independently of any clock
reading: last by parentage is a graph fact, not a timestamp guess.
Position 17 is git31's commit `dabca67eb882` (2026-12-12T03:10:29Z,
subject row t_261212023513f7eb72), the chain-mate whose brief LANDED
second is also given (below). The brief gives LANDED seconds for only
these two allocated rows in this row's allocation, so no 25-row
offset band is computed; inventing the other 23 pairings would pair
clocks whose correspondence is exactly what is under audit.

### Latency (derived 2026-12-12, `python3 -c` this run)

| Measure | Value | Reading |
|---|---|---|
| filed (D, 2026-12-12T02:24:19Z) -> landed commit (M, 03:11:07Z) | 2808 s | issue-to-commit, includes builder work + READY wait |
| filed (D) -> LANDED note (B, 03:14:30Z) | 3011 s (50.2 min) | issue-to-land, includes the landing pass |
| git31 commit (M, 03:10:29Z) -> its LANDED note (B, 03:14:05Z) | 216 s | second brief-timed proxy (position 17) |
| git14 commit (M, 03:11:07Z) -> LANDED note (B, 03:14:30Z) | 203 s | proxy only (see bound below) |

The true READY->LANDED latency is **bounded two ways, measured
neither**, exactly as the predecessor wave found
(`studies/git2-wave27-lastflip-1212.md:160-169`, 2026-12-12): if the
landed author clock is the original branch commit clock (preserved),
READY precedes landing and READY->LANDED <= 203 s; if the sequential
1-14 s author=committer clocks are the lander's own chain stamps,
READY precedes the cherry-pick that created `355727ad1f54`, so
READY->LANDED >= 203 s. Git alone cannot split the readings. Any
study quoting "READY->LANDED = 203 s" for this row would be inventing
the READY time.

Two brief-timed points do settle one thing: between git31
(position 17) and git14 (position 25) the commit gap is 38 s
(03:10:29Z->03:11:07Z) while the LANDED gap is 25 s
(03:14:05Z->03:14:30Z), so the proxy offset falls 216 s -> 203 s
across the tail. A constant clock skew predicts no fall; a fixed
batch delay predicts the gaps mirror. Neither survives at the tail —
the two loops are paced independently — repeating the wave27
predecessor's Finding 2 on a second wave
(`studies/git2-wave27-lastflip-1212.md:194-203`, 2026-12-12) and
refuting the constant-skew correction again (n=2 points here, stated
as such, never as a band).

### First-try status

For the **audited row itself**: the brief allocation names no FIX for
t_2612120224195ad64b, the artefact carries its own green CHECK section
and no own-FIX residue (`git14-round2-recovery-1212.md:237-244`,
2026-12-12 — its only FIX is the subject row's, E-trap above), and
the landed diff is a single new file with no rebase residue. So:
**first-try landing at artefact + brief level**, with the per-note
chain (any SEEN/FIX notes before READY) unresolved in clone. Kit
rule K05 (a new READY required after a FIX,
`burst/KIT_PREAMBLE.txt:23`, 2026-12-12) has no evidenced FIX to
answer for this row. The subject row's round-2 FIX recovery
(FIX->READY 1241 s, `git14-round2-recovery-1212.md:153-157`,
2026-12-12) is a finding about the subject, and must not be quoted
as this row's latency or try-count.

## Findings

1. **Last means last, on the graph and on the brief clock.** The
   audited commit is position 25 of 25 by parentage (M, this run)
   and its brief LANDED second 2026-12-12T03:14:30Z is the wave's
   last (B). Graph position needs no clock interpretation, so the
   tail claim survives either reading of the landed clocks.
2. **The offset break repeats at the tail.** Proxy offsets at the
   two brief-timed tail points fall 216 s (git31, position 17) ->
   203 s (git14, position 25) while the commit gap (38 s) exceeds
   the LANDED gap (25 s). Constant-skew and fixed-batch-delay both
   fail at the tail, as they did on wave27
   (`git2-wave27-lastflip-1212.md:194-203`, 2026-12-12). Commit->
   LANDED is not a latency and must not be tuned on (H08: no metric
   + baseline, no tuning).
3. **READY->LANDED is a bound with an undecidable sign, again.**
   203 s is an upper bound under preserved clocks and a lower bound
   under lander-stamped clocks (latency section). The stamp both
   predecessor waves ranked first is still absent:
   `enqueued_at` has no hit in `superleader/` or `tools/` (grep this
   run, 2026-12-12), so the durable per-row clock record remains
   unbuilt on a third measured wave.
4. **Author = committer on all 25 chain commits at 1-14 s gaps.**
   Twenty-five seats do not commit in that cadence; these clocks are
   one sequential process's stamps (preserved-original, lander-set,
   or driver-built indistinguishable from the clone — same caveat
   as wave27, `git2-wave27-lastflip-1212.md:209-215`, 2026-12-12).
   Quoting them as agent READY times repeats the artefact error.
5. **Own-row vs subject-row is the live trap on this seat.** The
   artefact's headline chain (FIX 2026-12-12T01:39:21Z -> READY
   2026-12-12T02:00:02Z -> LANDED 2026-12-12T02:12:51Z) is the
   subject row's, graded B/D/M in its own study; the audited row's
   own chain is E1-E9 above, first-try at artefact+brief level.
   A reader who merges the two chains invents a 3042 s filed->FIX
   leg and a FIX round this row never had.
6. **Zero-at-probe closes the loop in 552 s, refill in 6 s.**
   LANDED 2026-12-12T03:14:30Z -> probe OPEN=0 2026-12-12T03:23:42Z
   -> this fill2 row filed 2026-12-12T03:23:48Z (E7/E8/E9). A
   landing predictably drains its seat; the refill trigger fired
   on the zero reading.
7. **Honest negatives:** (a) no claim/SEEN/READY note time for the
   audited row is claimed — absent from clone; (b) branch-tip
   (pre-land) sha identity is unverified — patch equivalence (sole
   commit, single-file diff, blob equality) is what is proved;
   (c) the 216 s/203 s offsets rest on two brief-timed points only,
   so no band, mean or skew is quoted; (d) the wave's other 23
   LANDED seconds are brief-absent in this allocation.

## Ranked conclusion (first = do first)

1. **Stamp one clock line per landed row at landing** — READY note
   time, branch sha, landed sha + clocks, LANDED note time, chain
   position — in the landing pass snapshot loop
   (`superleader/landing_process.py:983-987`, read this run) with a
   test asserting the fields are emitted per row (red first, then
   green). Three measured waves (wave27 first/last, this wave) now
   show the same undecidable bound; only a per-row stamp with both
   clocks on one line splits batch delay from skew from
   lander-stamped clocks (Findings 2-4).
2. **Quote READY->LANDED as a bound with its condition named**
   (<= 203 s preserved-clock reading, >= 203 s lander-stamped
   reading), never as the proxy. Issue-to-land 3011 s is turn time,
   not lander wait.
3. **Pair audited-row chains by row id, and keep subject chains in
   their own column.** When a landed artefact audits another row's
   FIX recovery, the subject's FIX/READY seconds must never enter
   the audited row's latency or try-count (Finding 5); grade each
   leg M/B/D/NIC as in E1-E9.
4. **Verify landed shas by diff, not by brief:** sole commit for the
   file, parent diff = the one allocated file, blob equality —
   as done here for `355727ad1f54...`. PASS-ID is stated as PASS-ID;
   byte-equality against the dead branch patch is NIC (E5).
5. **Treat tail position as batching evidence only, and refill on
   the zero reading:** position 25/25 by parentage + probe
   2026-12-12T03:23:42Z -> refill filed 6 s later (E8/E9). Position
   proves nothing about queue fairness while ~32 READYs awaited
   verdicts at the same freeze (brief, 2026-12-12).

First executable step (this cycle, no behaviour change): add the
Finding-1 log line in the landing snapshot loop with its red-first
test; it makes the next wave's order and latency decidable from
records alone and settles Finding 4.

## Sources

| # | Source | Date | Class / used for |
|---|---|---|---|
| S1 | fill2 brief for this row (allocation: git14 row t_2612120224195ad64b done 2026-12-12T03:14:30Z, LAST flip of the 25-wave; wave 2026-12-12T03:13:17Z-2026-12-12T03:14:30Z; probe 2026-12-12T03:23:42Z OPEN=0; ~32 READY / 7 HELP-blocked context) | 2026-12-12 | method (2y) — E7, E8, freeze context |
| S2 | This run's git replay at HEAD `a6574fd07902` (25-commit parent chain 2026-12-12T03:09:23Z-2026-12-12T03:11:07Z, `355727ad1f54` parent/stat/blob/ancestry, sole commit for the landed file) | 2026-12-12 | tool (60d) — E1-negative, E6, chain, latencies |
| S3 | Audited row's landed artefact `studies/git14-round2-recovery-1212.md` (own STUDY note lines 9-54; subject-chain seconds lines 86-94; CHECK lines 237-244) | 2026-12-12 | tool (60d) — E4, E5 trap boundary, first-try |
| S4 | `studies/git2-wave27-lastflip-1212.md` (wave27 last-flip method: offset break at tail lines 194-203, bounded latency lines 160-169, author=committer caveat lines 209-215) | 2026-12-12 | tool (60d) — Findings 2-4 method |
| S5 | `studies/git13-wave27-firstflip-1212.md` (same predecessor wave from position 1: commit-order = LANDED-order test, n=20 of 25) | 2026-12-12 | tool (60d) — predecessor wave context |
| S6 | `superleader/land_gate.py` (`decide()` lines 110-159; FIX-after-READY hold 134-137; READY sha-prefix leg 139-143) and `superleader/landing_process.py` snapshot loop lines 983-987; `enqueued_at` grep empty this run | 2026-12-09 | tool (60d) — gate rule form, Finding 1/3 |
| S7 | `burst/KIT_PREAMBLE.txt` FIRST-GO line 12 and K05 line 23 (FIX after READY voids landability until a new READY) | 2026-12-10 | method (2y) — STUDY-note form, first-try reading |
| S8 | `tools/study_freshness_check.py` lines 1-8, 30 (60d tool / 2y method thresholds; reference date from the Date line) | 2026-12-10 | tool (60d) — source classes above |

8 dated sources; tool sources S2-S6, S8 are within 60 days of
2026-12-12, method sources S1, S7 within 2 years. Hub note seconds
(claim/SEEN/READY/FIX-author for the audited row) are absent (NIC)
wherever graded above; nothing hub-side was re-measured in this
clone, and no number above rests on an invented timestamp.

## CHECK

`grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git14-wave28-lastflip-1212.md`
must be >= 5; `python3 tools/study_freshness_check.py
studies/git14-wave28-lastflip-1212.md` exit 0; `git status` shows only
this file added by this row. Measured counts are carried on the row
READY note with the suite last line (pasting the freshness summary
here would add dated lines and inflate the brief grep count).
