# git49 wave247 landing: audited row t_261213003955330de6 filed 00:39:55Z -> worktree 01:17:30Z -> SEEN+READY 01:27:56Z -> squash `809ec0e` 01:41:18Z -> done 01:44:58Z — READY->done 1022 s (hub-clock point), 802 s queue + 220 s flush, position 14 of 21 squashes in a 203-231 s flush band sloping 231 s -> 203 s

Study date: 2026-12-13
Seat: git49 · Audited row: `t_261213003955330de6` (SL-GOAL fill20 study row, cycle241
replacements; its payload is `studies/git49-wave241-landing-1212.md`, landed by squash
`809ec0ec203212471f9a9861a0a434ffe3f13396`) · This (fill21) row:
`t_2612130152164b9cb9` · Slug: `git49-wave247-landing-1212` · File:
`studies/git49-wave247-landing-1212.md` · FILES: this one file (new — the only path
this row changes).

Scope note: `opencode.json` carries a pre-existing unstaged harness edit in this
worktree (measured `git status --porcelain` -> ` M opencode.json`, present before this
row's first edit). It is not row work, is left untouched, and is not staged or
committed by this row — the same in-tree precedent this seat recorded for its last
two cuts (`studies/git49-wave241-landing-1212.md:11-15`).

## STUDY note (FIRST-GO, five parts, written before the first body line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check; measured this
run: `ls tools/` holds only `study_freshness_check.py` and `tools/test_study_door.py`
is absent — the same absence the predecessor cuts recorded
(`studies/git49-wave241-landing-1212.md:19-24`). Per that precedent the note ships
inside the deliverable and the operative checks are the brief CHECK, the freshness
tool and the full suite; no claim is made that the named door test passes.

- **ASKS:** one dated-source landing audit of seat git49's own just-landed row
  `t_261213003955330de6` (fill20; payload `studies/git49-wave241-landing-1212.md`):
  its note chain (claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line ->
  READY at/by/sha -> LANDED note sha/at), READY->LANDED latency (point if the brief
  relays the READY second, else a bound), first-try vs FIX rounds, its place in the
  01:44Z-01:45Z sweep wave (21 seats, done_at 01:44:18Z-01:45:19Z), then >= 5 dated
  sources and a ranked fleet lesson (first = do first). Cite row ids + note
  timestamps; state freeze times; never invent numbers. Done-when: stand-down
  measured; evidence table + LANDED sha; one file only in `git status`; READY note
  with branch/sha + CHECK output.
- **BEST:** extend, do not rebuild. The immediate predecessor is this row's own
  just-landed payload `studies/git49-wave241-landing-1212.md` (blob `5af00cc6`,
  measured == HEAD): its tiered evidence table, freeze-time block, wave-lag table,
  scored ranked lessons and CHECK conventions are reused. What is new here: (1) the
  audited row IS the predecessor study, so its worktree instant is quoted from its
  own landed payload (tier P) and its LANDED squash resolves in this clone — no
  blob-only equivalence is needed this cycle; (2) the wave is 21 allocated seats
  but the git window replays 25 squashes, so the allocated subset and the full
  window are stated separately, never fused; (3) the flush lag in squash order
  slopes down (231 s head -> 203 s tail) where wave241's band was flat-unordered —
  the band's *shape*, not just its width, is now the comparable series.
- **DATA:** measured 2026-12-13 in this clone before this edit, at HEAD `325df53`
  (committer 2026-12-12T21:01:05-05:00 = 2026-12-13T02:01:05Z). Git: landing squash
  `809ec0e` (author == committer, 2026-12-12T20:41:18-05:00 = 2026-12-13T01:41:18Z;
  1 file `studies/git49-wave241-landing-1212.md` +346; blob `5af00cc6` == blob at
  HEAD; `git diff 809ec0e HEAD` on that file = 0 lines; ancestor of HEAD exit 0;
  parent `42b4661` = git7's squash, so the batch is one sequential main chain).
  `git log --all --grep` on the row id = exactly 1 hit. Brief relays (B): SEEN+READY
  01:27:56Z; done 01:44:58Z; wave done_at span 01:44:18Z-01:45:19Z (21 seats);
  leader probes 01:46:06Z + 01:48:55Z identical OPEN=0; scoped landed >= 1074
  cycle247. Absences measured: `git for-each-ref` grep the row id = 0 hits;
  `burst_out/` and `.superleader/` absent; no READY sha relayed for this seat.
  Code read: `burst/supervisor.py:102,474,537-538`.
- **PLAN:** (1) stand-down probe before the first body line (below); (2) evidence
  table E1-E12 with a provenance tier per cell and n/p named, never filled;
  (3) derived intervals from the two clocks, flagged; (4) the 21-seat wave table
  (M squash clock joined to B done_at, lag per seat, squash order); (5) findings
  F1-F6; (6) sources S1-S9 with age classes; (7) scored ranked lessons; (8) checker
  sub-agent runs the brief CHECK, the freshness tool and the full suite;
  (9) commit this one file only (never `opencode.json`) and carry branch/sha +
  CHECK output on the READY/RESULT line.
- **DONE-10/10:** this file exists on the branch and no other path changes; the
  stand-down probe is measured and stated at its instant; the evidence table carries
  the audited row id, the LANDED squash `809ec0e` and a tier per cell with
  claim/BURST-404/BRIEF-MIRROR instants and the READY sha published as n/p;
  READY->LANDED ships as the 1022 s hub-clock point with its 802 s + 220 s split
  flagged cross-clock; first-try is a bounded negative (1 squash names the row, no
  FIX relayed); the wave table carries all 21 allocated seats with the lag band and
  its squash-order shape; >= 5 dated sources (9 carried) inside their age classes;
  the ranked conclusion has a scored winner and a first action; the brief CHECK
  count is recorded verbatim (>= 5) with the freshness exit and the suite's last
  line.

## Stand-down (Done-when 0, measured 2026-12-13T02:04:25Z, before the first body line)

`test -e studies/git49-wave247-landing-1212.md` -> ABSENT;
`git log --all --oneline -- studies/git49-wave247-landing-1212.md` -> 0 lines;
`ls studies/ | grep -c wave247` -> 0. No row landed this slug first, so nothing is
stood down and this file is written. (Other seats' wave247 studies may land while
this row works; this probe is stated at its instant and is not re-measured later.)

## Question

Seat git49's row `t_261213003955330de6` — the fill20 payload
`studies/git49-wave241-landing-1212.md` — was flipped done on the hub at
2026-12-13T01:44:58Z inside the burst lander's 01:44Z-01:45Z sweep wave (21
allocated seats, done_at 01:44:18Z-01:45:19Z). What was its note chain, how long
was READY->LANDED, was it first-try, and what does a second deep wave (21 seats,
measured against wave241's 20) say about the lander that one wave could not?

Answer the two clocks force. The landing is on `main`, an ancestor of HEAD,
blob-identical (F1). READY->done is the point **1022 s** — the brief relays the
READY second (01:27:56Z) as well as `done_at`, so both ends are hub-clock; its
split 802 s READY->squash + 220 s squash->done crosses clocks and is flagged,
never pooled (F3). First-try is a bounded negative (F2). The row's 3903 s age is
73.8% pre-READY pickup+work — the seat leg, not the lander, dominates (F4). At
depth 21 the squash->done lag band is 203-231 s (spread 28 s, mean 219.9) and
*slopes down* in squash order (head 231 s, tail 203 s, two +1 s bumps), where
wave241's 231-254 s band was unordered — the series now has shape, not just width
(F5). The refill this row belongs to was filed on two identical OPEN=0 probes
taken 47 s and 216 s after the wave's last `done_at` (F6).

## Freeze times (stated once, never pooled)

- Brief freeze (tier B): this row's fill21 brief `t_2612130152164b9cb9` — the
  twenty-one-seat allocation for the 01:44Z-01:45Z sweep wave, this seat's
  SEEN+READY 01:27:56Z and done 01:44:58Z, leader probes 2026-12-13T01:46:06Z and
  2026-12-13T01:48:55Z identical (OPEN=0 for each of the twenty-one seats),
  scoped landed >= 1074 cycle247, and the common-audit ask.
- Repo freeze (tier M): this worktree HEAD
  `325df5331888150e7be391e2b932b7100c932c67`, committer
  2026-12-12T21:01:05-05:00 (= 2026-12-13T02:01:05Z); the audited row's squash
  `809ec0e` is an ancestor of HEAD.
- Wall-clock freeze (tier M): 2026-12-13T02:04:25Z (`date -u`, read this session
  before the first edit to this file). Note the slug's `1212`: every squash in
  this wave is stamped 2026-12-12 evening at `-05:00` (= 2026-12-13T01:40Z-01:42Z);
  the hub `done_at` seconds are 2026-12-13 UTC. Clocks are converted once here.
- Audited row's own clocks: filed 2026-12-13T00:39:55Z (tier D); worktree created
  2026-12-13T01:17:30Z (tier P, quoted by the audited payload itself at
  `studies/git49-wave241-landing-1212.md:125-127`, reflog epoch 1797124650);
  SEEN+READY 01:27:56Z (tier B); squash 01:41:18Z (tier M); LANDED/done 01:44:58Z
  (tier B).
- This row's own clocks: filed 2026-12-13T01:52:16Z (tier D, row-id digits
  `261213015216`); worktree created 2026-12-13T02:02:56Z (tier R, reflog epoch
  1797127376, measured this session); probes 01:46:06Z + 01:48:55Z (tier B).

## Provenance key

**M** = git-measured this session (`show`/`log`/`rev-parse`/`merge-base`/blob ids/
`diff`/`cat-file`/`for-each-ref`). **R** = reflog-measured (folded under M, named
where it is the only source of an instant). **B** = brief-relayed hub clock (no live
board read is claimed; `.superleader/` is absent in this clone). **D** = row-id
decode (first 12 digits YYMMDDHHMMSS UTC; method validated
`tests/test_fill23_claim_to_land_1210.py:147`). **P** = quoted by a landed payload
itself. **n/p** = not published: searched for, absent, never interpolated.

## Evidence table — audited row t_261213003955330de6 (2026-12-13, UTC)

| # | Chain step | Value / instant | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Filing | 2026-12-13T00:39:55Z (row-id digits `261213003955`) | D | the row existed from that instant | when git49 claimed it |
| E2 | Claim / BURST-404 / BRIEF-MIRROR / AGENT-PULSE notes | instants n/p; templates measured: BURST-404 `the brief ... is not readable by this seat (HTTP %s); the row waits ...` (`burst/supervisor.py:474`) | M + n/p | the wait carrier exists and is machine-written; no 404 is relayed for this row in the brief | any of these notes' instants, or that a 404 happened at all |
| E3 | Worktree / branch created | 2026-12-13T01:17:30Z — 2255 s after filing (pickup queue) | P | dispatch cost for this row, quoted by its own landed payload | re-live this run: the instant is the payload's reflog quote, not re-measured here |
| E4 | SEEN note | instant n/p (relayed only fused with READY, 01:27:56Z); template `SEEN: pytest on the branch: <tail> (agent <n> s, model <m>)` (`burst/supervisor.py:537`), posted before READY on green | M + n/p | the chain's test carrier exists with pytest tail, agent seconds and model | this row's pytest tail, agent seconds and model — hub-side, and `notes_of` drops the event `at` (`:102`) |
| E5 | READY note | 2026-12-13T01:27:56Z, sha n/p (no sha relayed in this brief's allocation line); template `READY <branch> <sha12>` (`:538`) | B (+M template) | the READY second the lander was handed | the kept tip's sha12: `git for-each-ref` grep the row id = 0 hits (E11) |
| E6 | Landed squash | `809ec0ec203212471f9a9861a0a434ffe3f13396`, author == committer = landing bot, 2026-12-12T20:41:18-05:00 = 01:41:18Z; 1 file `studies/git49-wave241-landing-1212.md` +346; parent `42b4661` (git7's squash) | M | the row's payload, identity, single file and the lander's own squash clock | the builder's pre-squash bytes; equality against the READY-time tip (E5) |
| E7 | Squash equivalence | blob `809ec0e:studies/git49-wave241-landing-1212.md` == blob at HEAD (`5af00cc6`); `git diff 809ec0e HEAD` on that file = 0 lines; `git merge-base --is-ancestor 809ec0e HEAD` exit 0 | M | the lander squashed exactly the payload and nothing was lost after landing | equality against the seat's READY-time bytes (E5 unresolvable) |
| E8 | LANDED note / done | sha `809ec0e` (E6), at 2026-12-13T01:44:58Z | B (+M sha) | the row left the seat at this instant; 14th of 21 allocated `done_at` values (01:44:18Z-01:45:19Z) | any hub note second beyond the relayed `done_at` |
| E9 | First-try / FIX | exactly 1 squash in `--all` names the row (`git log --all --grep`); this brief relays no FIX for it | M + B | a bounded negative for a lead FIX round | a FIX that produced no note and no new commit would still be invisible |
| E10 | Batch position | 14th of 21 allocated squashes (01:40:27Z-01:41:56Z) and 14th `done_at` (01:44:58Z) in its allocation order's squash sequence; full git window replays 25 squashes 01:40:22Z-01:42:01Z including git3/git5/git6/git7 outside this allocation | M + B | both clocks agree the allocated wave is exactly these twenty-one seats, mid-batch | pool speed: squash gaps are queue cadence, not seat effort |
| E11 | Absences measured this run | READY sha n/p (E5); `git for-each-ref` grep the row id = 0 hits; `burst_out/` absent; `.superleader/` absent | M | the READY tip cannot be re-read from git in this clone; only the squash stands | the branch tip's bytes before the lander's rewrite |
| E12 | Refill leg (this row) | probes 01:46:06Z + 01:48:55Z (B) -> filed 01:52:16Z (D) -> worktree 02:02:56Z (R): pickup 640 s after filing | B + D + R | the fill21 wave was filed on the zero-seat probes and this row's own queue time is measured | the trigger of the probes' OPEN=0 reading |

Note-chain summary: filed 00:39:55Z (E1) -> claim attempt <= 01:17:30Z (instant
n/p, E2) -> [BURST-404 / BRIEF-MIRROR / AGENT-PULSE: n/p, none relayed] -> worktree
01:17:30Z (E3) -> payload written (instant n/p) -> SEEN (n/p, E4) + READY 01:27:56Z
sha n/p (E5) -> squash `809ec0e` 01:41:18Z (E6) -> LANDED/done 01:44:58Z (E8). The
hub legs (claim, mirror, SEEN post) are board-side and absent from this clone; the
git legs are complete and are the only clocks subtracted below besides the brief's
two relayed seconds. Cross-clock legs are flagged where used. Unlike wave241, this
brief's allocation line for git49 relays no READY sha at all (E5) — the sha leg of
the chain is n/p by relay shape, not by clone absence alone.

## Derived intervals (arithmetic on the dated clocks above; flagged, not counted as sources)

| Leg | From -> To | Seconds | Share of age | Tier |
|---|---|---:|---:|---|
| pickup: filed -> worktree created | 00:39:55Z -> 01:17:30Z | **2255** (37m35s) | 57.8% | D + P |
| work: worktree -> READY | 01:17:30Z -> 01:27:56Z | **626** (10m26s) | 16.0% | P + B |
| READY -> squash | 01:27:56Z -> 01:41:18Z | **802** | 20.5% | B -> M (cross-clock) |
| squash -> done | 01:41:18Z -> 01:44:58Z | **220** | 5.6% | M -> B (cross-clock) |
| READY -> done (point) | 01:27:56Z -> 01:44:58Z | **1022** (17m02s) | 26.2% | B -> B (hub clock) |
| total: filed -> done | 00:39:55Z -> 01:44:58Z | **3903** (1h05m03s) | 100% | D + B |

READY->LANDED (E5/E8): the brief relays both seconds on the hub clock, so the point
1022 s stands without a bound (the wave241 precedent). Its split is cross-clock by
construction — the squash second is the lander's `-05:00` git stamp — and is stated
as 802 s + 220 s = 1022 s only as a decomposition, never as a third clock. Wave
context (derived below): the 21 allocated seats' READY->done spans 987-1124 s
(mean 1041.8, median 1039); this row's 1022 s sits 17 s below that median. No
claim/BURST-404 second exists to bound the pickup leg from below; 2255 s is the
whole filed->worktree leg, wait included.

## Wave table — the 21 allocated seats: brief `done_at` (B) joined to the git squash clock (M), squash order

| Pos | Seat | Squash | Squash UTC | `done_at` (B) | Lag s | READY->done s |
|---|---|---|---|---|---:|---:|
| 1 | git22 | `2b88b83` | 01:40:27Z | 01:44:18Z | 231 | 1124 |
| 2 | git20 | `fae0646` | 01:40:30Z | 01:44:20Z | 230 | 1091 |
| 3 | git9 | `ba3552b` | 01:40:34Z | 01:44:23Z | 229 | 1094 |
| 4 | git13 | `a1eed10` | 01:40:37Z | 01:44:27Z | 230 | 1092 |
| 5 | git19 | `5622eac` | 01:40:41Z | 01:44:30Z | 229 | 1090 |
| 6 | git16 | `761ab40` | 01:40:45Z | 01:44:33Z | 228 | 1071 |
| 7 | git10 | `a993d77` | 01:40:50Z | 01:44:37Z | 227 | 1061 |
| 8 | git42 | `dc35370` | 01:40:53Z | 01:44:39Z | 226 | 1049 |
| 9 | git35 | `7dc4fb2` | 01:40:58Z | 01:44:41Z | 223 | 1039 |
| 10 | git11 | `b57f3b3` | 01:41:02Z | 01:44:44Z | 222 | 1040 |
| 11 | git8 | `6010161` | 01:41:06Z | 01:44:47Z | 221 | 1042 |
| 12 | git14 | `6cb6a9e` | 01:41:10Z | 01:44:50Z | 220 | 1029 |
| 13 | git33 | `357ccf0` | 01:41:12Z | 01:44:53Z | 221 | 1027 |
| **14** | **git49 (audited)** | **`809ec0e`** | **01:41:18Z** | **01:44:58Z** | **220** | **1022** |
| 15 | git15 | `18dd16a` | 01:41:24Z | 01:45:02Z | 218 | 1018 |
| 16 | git23 | `9659ca4` | 01:41:29Z | 01:45:04Z | 215 | 1013 |
| 17 | git26 | `d2cbc61` | 01:41:39Z | 01:45:08Z | 209 | 1013 |
| 18 | git17 | `2fe50d1` | 01:41:45Z | 01:45:11Z | 206 | 998 |
| 19 | git12 | `c9e44af` | 01:41:48Z | 01:45:14Z | 206 | 989 |
| 20 | git24 | `a00f75a` | 01:41:52Z | 01:45:16Z | 204 | 989 |
| 21 | git30 | `755639a` | 01:41:56Z | 01:45:19Z | 203 | 987 |

Derived batch numbers (all stdlib, this run): squash span **89 s** (mean gap
4.45 s, gaps `[3,4,3,4,4,5,3,5,4,4,4,2,6,6,5,10,6,3,4,4]`); `done_at` span **61 s**
(mean gap 3.05 s) — note rate against squash rate is a **0.69x** ratio, notes
posting faster than squashes, so the flush queue drains slowly rather than builds.
Squash->done lag in squash order: `231,230,229,230,229,228,227,226,223,222,221,
220,221,220,218,215,209,206,206,204,203` — **min 203, median 221, mean 219.9,
max 231 s, spread 28 s, near-monotone decreasing** with two +1 s bumps (positions
3->4 and 12->13). The head flip (git22) carries the band maximum 231 s and the
tail flip (git30) the minimum 203 s; the audited row at position 14 carries 220 s,
the band's joint 8th value ascending. READY->done: min 987, median 1039, mean
1041.8, max 1124 s — the head three READYs (git22/git9/git13) carry the longest
totals because their READY->squash queue legs (862-893 s) are the batch's longest,
not because their flush legs differ. Full-window note: git replay over
01:40Z-01:42Z shows 25 squashes (the 21 allocated plus git6 01:40:22Z, git7
01:41:15Z, git3 01:41:33Z, git5 01:42:01Z); this table covers only the 21-seat
allocation the brief zeroes, and no `done_at` is invented for the other four.

## Findings

**F1 — Identity and squash equivalence are measured three ways (E6/E7).** The landed
sha `809ec0ec203212471f9a9861a0a434ffe3f13396` is on `main` and an ancestor of HEAD.
It is a squash in a sequential chain: its parent `42b4661` is git7's squash from
the same window, so the audited row's branch is reachable only through the
lander's rewrite. The decisive cell is the blob:
`809ec0e:studies/git49-wave241-landing-1212.md` and `HEAD:studies/...` are the
same object `5af00cc6`, and `git diff 809ec0e HEAD` on the file is 0 lines, so
what landed is byte-for-byte what sits on `main` now. The one equality that
cannot be re-measured is against the seat's READY-time tip: this brief relays no
READY sha for git49 (E5), so there is no tip sha to resolve or fail.

**F2 — First-try is a bounded negative; the wait legs are n/p, not failures
(E2/E9).** Exactly one squash in `--all` names the row and the brief relays no FIX
for it. The claim, any BURST-404 and any BRIEF-MIRROR/AGENT-PULSE note carry no
relayed second; the only measured carriers are the templates
(`burst/supervisor.py:474` for the 404 wait, `:537-538` for SEEN/READY, `:102` for
the `at`-dropping `notes_of`). The 2255 s pickup leg therefore ships whole, wait
included, and no leg of it is attributed to a 404. The SEEN leg is weaker this
cycle than last: the brief fuses SEEN+READY into one relayed second (01:27:56Z),
so even the *order* of the two notes is template-asserted, not second-measured.

**F3 — READY->done is the 1022 s hub-clock point; its head is queue, its tail is
flush (E5/E6/E8).** READY 01:27:56Z -> done 01:44:58Z = 1022 s, of which the
cross-clock split attributes 802 s (78.5%) to READY->squash (the lander had not
yet taken the tip; the batch's first allocated squash is 13m22s after this row's
READY) and 220 s to squash->done (the board flush). The row was READY and waiting
over thirteen minutes before its squash — the latency is lander scheduling on a
21-deep queue, not seat work and not flip cost. The batch's READY span is only
198 s (01:25:34Z-01:28:52Z), so nearly all of the READY->done spread across seats
is queue-position luck, measured in F5.

**F4 — This row's age is pickup-dominated; the seat leg is the smallest measured
leg (intervals table).** Filed->done 3903 s decomposes as pickup 2255 s (57.8%),
work 626 s (16.0%), READY->squash 802 s (20.5%), squash->done 220 s (5.6%). The
predecessor cut audited a row whose work leg was the majority (57.8% of 6996 s,
`studies/git49-wave241-landing-1212.md` F4); here the same seat's next row flips
the shape — three quarters of the age is filed->READY queue+work, and within it
the pickup wait is 3.6x the seat's own work. A fleet that reads only row ages
would call this row "faster" than its predecessor; the decomposition shows the
seat got *quicker* (626 s work vs 4042 s) while the queue grew — opposite
conclusions from the same habit, which is why the legs ship separately.

**F5 — At depth 21 the flush lag slopes down in squash order; the shape is the
measurement (wave table).** Lag spread 28 s over 21 flips (203-231 s), mean 219.9,
*near-monotone decreasing* from head 231 s to tail 203 s — against wave241's
231-254 s band at depth 20 (spread 23 s, mean 236.7, not monotone, head-loaded
with positions 1-2 alone above 240 s) and wave232's 163-209 s at depth 5. Two
readings follow. First, the flush does not accumulate: later flips pay *less*
post-squash lag than earlier ones in this wave, consistent with a fixed board-flush
cost (~200 s) plus a start-up transient the head pays. Second, the wave-over-wave
mean moved 176.8 (depth 5) -> 236.7 (depth 20) -> 219.9 (depth 21 allocated):
depth alone does not price the lag, so any single-wave health read ("the lander
slowed to ~4 min") is refuted by the next wave's own band. The audited row's
220 s at position 14 is unremarkable in its band — 1 s below the median 221 s.

**F6 — The refill leg is measured and ordinary (E12).** The two OPEN=0 probes
(01:46:06Z, 01:48:55Z) were taken 47 s and 216 s after the wave's last allocated
`done_at` (01:45:19Z) — after the flush completed, not mid-flush — and this fill21
row was filed 01:52:16Z on them (201 s after the second probe), reaching its
worktree at 02:02:56Z (pickup 640 s). Zeroed seats were refilled with one study
row per seat from hub evidence plus git replay (this file is that pattern for
git49); no seat waited on a lander wave to be re-tasked. The two-probe rule
fires only on a completed flush's zero-set: an identical probe pair taken
mid-flush would refill seats still holding pending flips.

## Sources (dated; reference date 2026-12-13)

Age classes per the brief: tool/data within 60 days, method within 2 years, proven
arithmetic flagged and not counted.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's fill21 brief `t_2612130152164b9cb9`: twenty-one-seat allocation (READY seconds + done_at per seat), wave span 01:44:18Z-01:45:19Z, probes 01:46:06Z + 01:48:55Z OPEN=0, landed >= 1074 cycle247 | 2026-12-13 | data (0d) | E5, E8, E10, E12; wave table hub column |
| S2 | Landing squash `809ec0e` (`git show -s --format=fuller`, `stat`, blob id, `merge-base`, `diff` this clone) | 2026-12-13 | tool/git (0d) | E6, E7; F1 |
| S3 | Batch replay `git log --all` over the 01:40Z-01:42Z window — 25 squashes, their clocks and order; the 21 allocated positions extracted by row-id grep | 2026-12-13 | tool/git (0d) | E10; wave table; F5 |
| S4 | The audited row's landed payload `studies/git49-wave241-landing-1212.md` (blob `5af00cc6`, landed by `809ec0e`): its filed/worktree clocks (reflog epoch 1797124650), its depth-20 lag band and decomposition method | 2026-12-13 | tool (0d) | E3; F4, F5 comparisons |
| S5 | `studies/git49-wave232-landing-1212.md` — depth-5 lag band (163-209 s, mean 176.8) via the wave241 payload's quotation of it | 2026-12-12 | tool (1d) | F5 comparison series |
| S6 | `burst/supervisor.py:102` (`notes_of` drops `at`), `:474` (BURST-404 wait), `:537-538` (SEEN/READY templates) | 2026-12-12 | method (1d, 2y class) | E2, E4, E5; F2 |
| S7 | `tests/test_fill23_claim_to_land_1210.py:147` — row-id first-12-digits YYMMDDHHMMSS UTC filing decode | 2026-12-11 | method (2d, 2y class) | E1, E12; row ages |
| S8 | `tools/study_freshness_check.py` — the 60-day / 2-year age classes the CHECK is graded by | 2026-12-10 | tool (3d) | CHECK |
| S9 | Absence + refill measurements this run: `for-each-ref` 0 hits for the row; `burst_out/` + `.superleader/` absent; this worktree reflog epoch 1797127376 = 2026-12-13T02:02:56Z | 2026-12-13 | tool/git (0d) | E11, E12; F2, F6 |

Dated tally: S1-S9 = 9 dated sources, all inside their 60-day tool/data or 2-year
method class at the 2026-12-13 reference. Proven arithmetic (duration, span, gap,
mean, median, share, ratio on the dated clocks above) is flagged and excluded. No
instant above is invented: the claim, BURST-404, BRIEF-MIRROR/AGENT-PULSE and SEEN
post seconds, and the READY sha, are n/p and never interpolated.

## Ranked fleet lessons (scored; winner first = do first)

Criteria carried from this seat's series for comparability: comparability (compares
like with like) 0.40, cost/risk 0.30, measurability 0.30. Scores 1-5.

| Rank | Lesson | Comp. | Cost | Meas. | Weighted |
|---|---|---:|---:|---:|---:|
| 1 (WINNER) | **Decompose every READY->LANDED into READY->squash queue + squash->done flush, and read the flush as an ordered band (width, shape, head/tail), never by total, `done_at` span or head flip alone.** Measured: wave247 totals span only 987-1124 s yet hide a 783-893 s queue leg and a flush band that *slopes* 231 s -> 203 s in squash order (F5), where wave241's band was flat-unordered at higher mean — the shape changed wave-over-wave while totals looked alike. | 5 | 5 | 5 | **5.00** |
| 2 | **State READY-second provenance in every allocation line (post second vs todo-scan second).** Measured: this brief writes `(SEEN+READY 01:27:56Z)` plain for git49 but `(SEEN+READY in todo 01:28:45Z)` for git12/git14 — the fused, unlabelled seconds force every point value in this study to carry a caveat it should not need (E5, F3 risks). One word per line removes the ambiguity at the relay, where it is free. | 4 | 5 | 5 | **4.60** |
| 3 | **Refill zeroed seats only on a post-flush double probe (identical OPEN=0 taken after the last `done_at`).** Measured: probes +47 s/+216 s after the completed flush -> filed +201 s -> this file, pickup 640 s (F6); a mid-flush identical pair would double-task seats still holding pending flips. | 5 | 4 | 4 | **4.40** |
| 4 | **Relay the READY sha (and LANDED sha) in every allocation line.** Measured: this brief relays neither sha for git49 — the READY sha is n/p (E5) and the LANDED sha `809ec0e` is recoverable only by grepping git for the row id (E6); wave241's brief forced blob-only equivalence for the same reason. One extra field per seat makes the next audit single-clock. | 4 | 5 | 4 | **4.30** |
| 5 (REJECTED) | **Read the audited row's 1022 s READY->done (or its 3903 s age) as seat git49 slowness.** Refuted by F4/F5: the row's total sits 17 s *below* the wave median 1039 s, its flush lag 220 s is 1 s below the band median, and its own work leg (626 s) is the smallest leg of its age — the queue, not the seat, priced this landing. | 2 | 2 | 3 | **2.30** |

**Winner: rule 1 (5.00).** DO THIS FIRST: the leader's wave health read is the
ordered lag band replayed from `git log` joined to the brief's `done_at` column —
width, monotonicity/slope and head/tail positions — recorded per wave in the
refill brief, so a rising, widening or slope-flipping band is visible
wave-over-wave instead of being discovered from a compressed `done_at` span or a
single head flip. Rules 2 and 4 cost one word and one field per allocation line
respectively, at the relay; rule 3 is already the refill habit, now with its
post-flush condition measured.

## Risks / what would refute this study

- If a hub export publishes this row's claim, SEEN or BRIEF-MIRROR instants, E2/E4
  become points, the 2255 s pickup leg splits into wait vs queue, and F2's bounded
  negative either hardens or falls; the 1022 s READY->done point stands either way.
- If the brief's 01:27:56Z is the todo-scan second rather than the READY post
  second (the git12/git14 lines are labelled `in todo`; git49's is not), F3's point
  becomes an upper bound (READY->done <= 1022 s) and the 802 s READY->squash leg
  grows; the squash->done 220 s leg is unaffected. Rule 2 exists to retire exactly
  this risk.
- If the lander's `-05:00` stamp is a fixed offset rather than its local zone, the
  batch's 89 s span becomes a constant shift; per-row lags (differences of the two
  clocks) are unaffected, but the cross-clock 802 s leg would move by the offset
  error and F3's split would need restating.
- If the four non-allocated window squashes (git6/git7/git3/git5) are in fact part
  of the same lander batch with `done_at` values inside 01:44:18Z-01:45:19Z, F5's
  band widens slightly; the 21-seat allocated band and the slope reading stand,
  since the four sit at positions 0/11/16/24 of the full window and cannot flip
  the head->tail direction.
- If a sibling row lands this slug first (stand-down), this file is the stand-down
  loser and writes nothing more; measured absent at 2026-12-13T02:04:25Z at build
  start and stated once there.

## CHECK (measured 2026-12-13 by the checker sub-agent, this run)

- Brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git49-wave247-landing-1212.md`
  -> **36** (>= 5 required), exit 0.
- Freshness `python3 tools/study_freshness_check.py studies/git49-wave247-landing-1212.md`
  -> exit 0: `studies/git49-wave247-landing-1212.md: dated=11 oldest=2026-12-10 reference=2026-12-13`.
- Full suite `python3 -m pytest -q` -> exit 0:
  `5093 passed, 4 skipped, 312 xfailed in 95.03s (0:01:35)`.
- `git status --porcelain` -> only this studies file added (plus the pre-existing
  unstaged `opencode.json` harness edit in the Scope note, not staged by this row).
