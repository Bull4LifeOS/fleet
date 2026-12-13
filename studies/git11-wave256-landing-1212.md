# git11 wave256 landing 1212: audited row t_2612130236131adfce — SEEN+READY 2026-12-13T03:22:49Z (brief tier B) -> squash `4697ed7` 03:46:52Z (git tier M) -> done 03:50:06Z (B): READY->done 1637 s point (1443 s queue + 194 s flip), last READY-known (20th of 20) and 21st of 22 in squash and done orders, READY span 590 s compressing to a 306 s squash span and a 77 s done span, first-try in the bounded squash-form sense at this freeze — and the raw first-try grep is now 2 hits for this row and 2-4 for every companion, because it counts the builder commit as well as the squash

Study date: 2026-12-13
Seat: git11 · Audited row: t_2612130236131adfce (SL-GOAL fill22; its payload is
`studies/git11-wave251-landing-1212.md`) · This (fill22b) row: t_26121303565971f03b
Slug: `git11-wave256-landing-1212` · File: `studies/git11-wave256-landing-1212.md`
Vehicle landed by the audited row: `studies/git11-wave251-landing-1212.md` (squash
`4697ed753ee4232b7acd443dc3ff75112c297a23`, parent
`40c812b33e43036f58fe12b9b0528465eb3b06bb`, tree
`e81130dfe1b074bcb6f8c2eda61d9486912de47d`, 1 file +342 -0, tier M)

FILES: `studies/git11-wave256-landing-1212.md` (new — the only file this row adds or touches)

## Stand-down (Done-when 0, measured 2026-12-13 this run)

`ls studies/git11-wave256-landing-1212.md` -> No such file or directory before this
row's first write (measured this run); no `*wave256*` file exists in `studies/` in
this clone. No row landed this slug first, so nothing is stood down and this file
is written. (Other seats' wave256 audits may exist on their own branches in
`--all`, never under this slug; that is checked, not assumed.)

## Freeze times (each stated where used, never pooled)

- Brief freeze (tier B): this row's fill22b brief — the burst_lander landed git rows
  (`done_at` 2026-12-13T03:48:50Z-03:50:09Z), zeroing the twenty-two allocated seats;
  leader probes 2026-12-13T03:51:09Z and 2026-12-13T03:54:02Z identical zero-set,
  OPEN=0 each; scoped landed >=1192 (cycle256); restores open >=50 and every-seat >=1.
  Its allocation relays the audited row's SEEN+READY at 03:22:49Z with done
  03:50:06Z [fill22], and the other twenty-one seats' pairs used in the wave table
  below (git4 and git37 relay no READY second: git37 relays SEEN 03:13:18Z plus
  "READY per notes" with no second).
- Repo freeze (tier M): this worktree HEAD
  `1d13db1cf8d2bb3e50d01ff4877ab7eac604b889` measured this run; the audited squash
  `4697ed7` is an ancestor of HEAD (`git merge-base --is-ancestor` exit 0, measured
  this run).
- Wall-clock freeze (tier M, `date -u`): 2026-12-13T04:03:54Z, read this session
  before the first content edit to this file. The fleet study date stays 2026-12-13
  (the recent `-1212` studies in this tree use 2026-12-13 under a `-1212` slug).
- Subject clocks: filed 2026-12-13T02:36:13Z (tier D, row-id decode
  `261213023613`); builder commit 2026-12-13T03:21:25Z (M); SEEN+READY
  2026-12-13T03:22:49Z (B); squash committer 2026-12-13T03:46:52Z (M, converted
  from `2026-12-12T22:46:52-05:00`); done 2026-12-13T03:50:06Z (B); probes
  03:51:09Z + 03:54:02Z (B); this row filed 2026-12-13T03:56:59Z (D, decode
  `261213035659`).

## Provenance key

**M** = git-measured this session (`show`/`rev-parse`/`log`/`cat-file`/blob ids,
ancestor check). **B** = brief-relayed hub clock (no live board read is claimed; hub
note instants are not in this clone — `notes_of` drops `at`,
`burst/supervisor.py:102-106`). **D** = row-id decode (first 12 digits after `t_`
as YYMMDDHHMMSS UTC). **P** = quoted by a landed payload in this clone. **NIC** = not
in clone, named and never filled.

## STUDY note (FIRST-GO, written before the first content edit on this row)

`tools/test_study_door.py` is absent in this checkout (measured this run: `ls` ->
No such file or directory; `tools/` holds only `study_freshness_check.py`), so this
5-part note ships inside the row's only file, as in
`studies/git11-wave251-landing-1212.md:51-94`. No claim is made that the named door
test passes; the operative checks are the brief CHECK, the freshness tool and the
full suite.

- ASKS: audit this seat's just-landed row t_2612130236131adfce (brief: SEEN+READY
  03:22:49Z, done 03:50:06Z) [fill22]: its note chain claim/BURST-404 ->
  BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY at/sha -> LANDED note
  sha/at, the READY->LANDED latency, first-try or FIX rounds, its place in the
  wave256 drain of twenty-two seats, then >=5 dated sources and a ranked fleet
  lesson (first = do first). Cite row ids + note timestamps; state freeze times;
  never invent numbers.
- BEST: extend this seat's own audit-of-audit chain (the audited row wrote
  `studies/git11-wave251-landing-1212.md`, which audited the fill21 predecessor)
  and its queue/flip split, updated to this cut's n=22. What is new here: this row
  is the last READY-known seat (20th of 20), so its queue/total are the cohort
  minima by construction; the flip leg is no longer monotone in squash order
  (17 of 21 steps non-increasing, against 21 of 21 in wave251); and the raw
  first-try grep has decayed for every seat in the wave (2-4 raw hits per row,
  exactly 1 squash-form hit each) — the squash-form filter the predecessor asked
  for is now load-bearing, not prophylactic.
- DATA: (a) brief clocks (B): SEEN+READY 03:22:49Z, done 03:50:06Z, sweep window
  03:48:52Z-03:50:09Z (from the 22 allocations' done seconds), probes
  03:51:09Z/03:54:02Z OPEN=0, scoped landed >=1192 cycle256, plus the other
  twenty-one allocations' done seconds and 19 further READY seconds (git4 relays
  none; git37 relays SEEN only); (b) measured in this clone (M): squash `4697ed7`
  (parent `40c812b3`, tree `e81130df`, author == committer = fleet identity in git
  metadata, both 2026-12-12T22:46:52-05:00 = 2026-12-13T03:46:52Z, 1 file +342),
  blob at squash == blob at HEAD (`a53a97e985c6`, see E7), ancestor exit 0, builder
  commit `de319fb` at 03:21:25Z on the surviving ref
  `refs/remotes/origin/burst/t_2612130236131adfce` (E4), 2 raw `--grep` hits for
  the audited row at the 2026-12-13T04:03:54Z wall freeze of which exactly 1 is
  squash-form (E8); (c) the other twenty-one squashes read the same way by row id
  (wave table below, tier M).
- PLAN: (1) stand-down check (done first); (2) evidence table with a tier per cell;
  (3) wave256 table for the 22 allocated seats (READY B where relayed, squash M,
  done B); (4) latency decomposition (filing / queue / flip legs, span differences,
  READY-cohort split); (5) first-try bounded negative in squash form with its grep
  freeze and raw-count decay; (6) sources; (7) ranked lessons; (8) CHECK,
  freshness, suite.
- DONE-10/10: 10/10 — stand-down measured, evidence table E1-E11 tiered, wave256
  table (22 seats, squash seconds git-measured, 2 queue legs NIC), latencies
  point-valued (1443 s / 194 s / 1637 s / 2796 s), 10 dated sources, ranked
  conclusion (first = do first), CHECK/freshness/suite measured below.

## Question

My fill22 row t_2612130236131adfce posted SEEN+READY at 03:22:49Z and landed in
wave256 at 03:50:06Z, one of twenty-two seats zeroed in a 77 s sweep window. What
does its note chain prove, what did READY->LANDED cost, was it first-try or FIX
rounds, and what should the fleet do first?

Answer in its own terms: READY->done is 1637 s as a *point value* (READY->squash
1443 s + squash->flip 194 s) — not a seat-speed reading: this row is the last
READY-known seat (20th of 20), so its queue and total are the cohort minima by
construction. READY seconds spread over 590 s (20 known) collapse through a 306 s
squash span into a 77 s done span (span difference -513 s); the squash order and
the done order are again identical for all 22 seats. 63.1% of filing->done
(4433 s) is pre-READY wait with no measurable split in this clone; and there is no
FIX round and no relayed stall for this row at this freeze in squash form (F4) —
but the raw `--grep` now returns 2 hits for this row (builder + squash), so the
unfiltered count would manufacture a second attempt that never happened.

## Evidence table — audited row t_2612130236131adfce

| # | Chain step | Value / instant | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E1 | Filing | 2026-12-13T02:36:13Z (row-id digits `261213023613`) | D | the row existed from that instant | when git11 claimed it |
| E2 | Claim / BURST-404 -> BRIEF-MIRROR / AGENT-PULSE | ordering only; no seconds for this row in the brief allocation or in this clone (board not in clone) | B ordering + NIC seconds | the chain form the fleet uses before SEEN (`notes_of` keeps `by`+`note`, drops `at`, `burst/supervisor.py:102-106`) | any claim, mirror or pulse second; the claim->work split |
| E3 | SEEN + READY at | 2026-12-13T03:22:49Z | B (at) + M (code form) | SEEN then READY are machine-written in that order on green (`burst/supervisor.py:537-538`, sha = `git rev-parse HEAD` truncated to 12 at `:532,538`) | the pytest tail text or agent/model seconds on the SEEN note |
| E4 | READY sha / builder tip | builder commit `de319fb696a639ea5003ef61c6683570c8bc3b59` at 2026-12-13T03:21:25Z, ref `refs/remotes/origin/burst/t_2612130236131adfce` survives in this clone (both measured); the payload itself quotes no builder sha — its READY stanza defers the sha to the row note (`studies/git11-wave251-landing-1212.md:334-338`) | M | the builder tip is recoverable this cut (84 s before the relayed READY second), unlike the predecessor cut where no ref survived | that the READY note's sha12 is `de319fb696a6` — that string is on the hub note (B), not in this clone; the interval is consistent, not identity |
| E5 | Landed squash | `4697ed753ee4232b7acd443dc3ff75112c297a23`, parent `40c812b33e43036f58fe12b9b0528465eb3b06bb`, tree `e81130dfe1b074bcb6f8c2eda61d9486912de47d`, author == committer = fleet identity in git metadata, both 2026-12-12T22:46:52-05:00 = 2026-12-13T03:46:52Z, 1 file +342 -0 (`studies/git11-wave251-landing-1212.md`) | M | the row's payload, identity and single file; exactly one squash-form landing names this row id | the builder head (lander-rewritten; E4 names it only via the surviving ref) |
| E6 | LANDED note / done_at | sha `4697ed7`, at 2026-12-13T03:50:06Z | B (+M for the sha) | the row left the seat at this instant; squash->flip = 194 s, inside the 03:48:52Z-03:50:09Z sweep window | any hub note second beyond the relayed `done_at` |
| E7 | Squash equivalence | blob `a53a97e985c6c7188eac6aeea9af265e8f3bc499` at `4697ed7` == blob at HEAD for the wave251 file; ancestor exit 0 | M | the lander squashed exactly what the current main carries for this path; nothing was lost after landing | equality against the builder's pre-squash bytes beyond the ref at E4 |
| E8 | First-try / FIX | raw `--grep` for the row = 2 hits at the 2026-12-13T04:03:54Z freeze (builder `de319fb` 03:21:25Z + squash `4697ed7` 03:46:52Z); squash-form filter (subject carries `(burst agent`) = exactly 1; this brief relays no FIX and no stall/BURST attempt for git11. Every one of the 22 wave256 rows shows the same shape: 2-4 raw hits, exactly 1 squash-form each (measured this run) | M + B | a bounded negative for a FIX round after READY at this freeze (the gate holds on FIX-after-READY, `superleader/land_gate.py:110-117` `decide()`) — freeze-stamped and subject-scoped because the raw count has decayed past usefulness (F4) | a hub FIX note with no git trace; any failed attempt before the SEEN note; the count at any later freeze |
| E9 | Latencies (subject) | filing->READY 2796 s; READY->squash 1443 s; squash->done 194 s; READY->done 1637 s (27m17s); filing->done 4433 s (73m53s); pre-READY share 63.1%, READY->done share 36.9% | B + D + M | every leg is a point value (READY and done relayed, squash measured) | the split of filing->READY into claim/work/wait (NIC, E2) |
| E10 | Wave position (n=22) | READY span 590 s (20 known: 03:12:59Z-03:22:49Z; main cluster of 15 within 146 s, 03:12:59Z-03:15:25Z, then git34 at 03:16:49Z and a late tail git44/git22/git7/git11 at 03:19:02Z-03:22:49Z) -> squash span 306 s (03:41:50Z-03:46:56Z, all 22) -> done span 77 s (03:48:52Z-03:50:09Z, all 22); git11 is 20th of 20 READY-known (last), 21st of 22 in squash and in done orders; queue (n=20) 1443-1941 s median 1868 s, flip (n=22) 189-422 s median 193.5 s, total (n=20) 1637-2153 s median 2129.5 s | B + M | the sweep compresses spans (-284 s into squash, -229 s into flip, -513 s overall) and git11's minimal legs are its last-READY position, not a speed | any per-seat speed ranking from these legs (position is set by the READY second) |
| E11 | Refill leg (this fill22b row) | done 03:50:06Z -> probe 03:51:09Z (63 s, OPEN=0) -> probe 03:54:02Z (173 s later, OPEN=0) -> this row filed 2026-12-13T03:56:59Z (D) = 413 s after done, 177 s after probe 2 | B + D | the fill22b wave was filed 177 s after the second OPEN=0 probe | the trigger instant inside the probe->file interval |

## Wave256 table — the 22 allocated seats (READY B where relayed, squash M, done B)

Squash seconds are the committer stamps of the single squash-form commit naming
each subject row id (subject carries `(burst agent`), converted to UTC this run;
READY and done seconds are the brief relays. Queue = squash - READY; flip =
done - squash; total = done - READY. Rows in squash order — which is also the
done order for all 22 seats (verified this run). READY is not relayed for git4
(no READY second in the allocation) or git37 (SEEN 03:13:18Z relayed, READY "per
notes" with no second), so their queue and total are NIC. The audited seat is
the git11 row.

| Pos | Seat | READY (B) | Squash (M) | Done (B) | Queue | Flip | Total | Squash sha12 |
|---:|---|---|---|---|---:|---:|---:|---|
| 1 | git26 | 03:12:59 | 03:41:50 | 03:48:52 | 1731 | 422 | 2153 | `6d0fb38fde81` |
| 2 | git21 | 03:13:07 | 03:42:18 | 03:48:54 | 1751 | 396 | 2147 | `e0b56c20cd89` |
| 3 | git23 | 03:13:11 | 03:42:40 | 03:48:57 | 1769 | 377 | 2146 | `104e79cb4c4b` |
| 4 | git37 | NIC | 03:43:03 | 03:49:00 | NIC | 357 | NIC | `fc7580331742` |
| 5 | git18 | 03:13:21 | 03:44:11 | 03:49:02 | 1850 | 291 | 2141 | `ffa2d2e094b6` |
| 6 | git36 | 03:13:29 | 03:44:35 | 03:49:04 | 1866 | 269 | 2135 | `d5f850c7e54a` |
| 7 | git49 | 03:13:29 | 03:45:20 | 03:49:09 | 1911 | 229 | 2140 | `42f104433bba` |
| 8 | git30 | 03:13:31 | 03:45:39 | 03:49:11 | 1928 | 212 | 2140 | `3a6e73d0ba90` |
| 9 | git31 | 03:13:44 | 03:45:53 | 03:49:13 | 1929 | 200 | 2129 | `86cff6c16fa7` |
| 10 | git39 | 03:13:47 | 03:46:02 | 03:49:18 | 1935 | 196 | 2131 | `ab0829254373` |
| 11 | git41 | 03:13:49 | 03:46:10 | 03:49:23 | 1941 | 193 | 2134 | `47a08d8fb30c` |
| 12 | git24 | 03:14:04 | 03:46:18 | 03:49:30 | 1934 | 192 | 2126 | `7728e491eb8e` |
| 13 | git48 | 03:14:05 | 03:46:23 | 03:49:35 | 1938 | 192 | 2130 | `3c6f9f4b9693` |
| 14 | git43 | 03:14:57 | 03:46:27 | 03:49:38 | 1890 | 191 | 2081 | `aaabd3f4be72` |
| 15 | git25 | 03:15:06 | 03:46:32 | 03:49:41 | 1886 | 189 | 2075 | `72991bde70de` |
| 16 | git28 | 03:15:25 | 03:46:35 | 03:49:46 | 1870 | 191 | 2061 | `21480f4b04c1` |
| 17 | git34 | 03:16:49 | 03:46:37 | 03:49:49 | 1788 | 192 | 1980 | `6cdef9bf92e7` |
| 18 | git44 | 03:19:02 | 03:46:40 | 03:49:51 | 1658 | 191 | 1849 | `f1fac98c2152` |
| 19 | git22 | 03:19:35 | 03:46:42 | 03:49:54 | 1627 | 192 | 1819 | `d0a3d95997ef` |
| 20 | git7 | 03:20:59 | 03:46:47 | 03:49:58 | 1548 | 191 | 1739 | `8a83fa541747` |
| 21 | **git11** | **03:22:49** | **03:46:52** | **03:50:06** | **1443** | **194** | **1637** | **`4697ed753ee4`** |
| 22 | git4 | NIC | 03:46:56 | 03:50:09 | NIC | 193 | NIC | `c4dedcc02c0c` |

Summary (stdlib `datetime` recomputation over the table): READY span 590 s (n=20
known; main cluster 146 s over the first 15 READY seconds), squash span 306 s,
done span 77 s (span differences -284 s, -229 s, -513 s overall); queue
1443-1941 s (range 498 s, median 1868 s), flip 189-422 s (range 233 s, median
193.5 s over n=22), total 1637-2153 s (range 516 s, median 2129.5 s). Git11
(`4697ed7`, 21st in squash and done orders) has queue 1443 s, flip 194 s, total
1637 s — the queue and total minima, mechanically, as the last READY-known seat.
The queue leg carries almost the whole total range; the flip range is an
early-burst artefact (first seats absorb the squash-burst gaps: 422 s down to
189 s by position 15), after which the tail plateaus at 189-194 s. Pooling the
590 s READY span mixes the 146 s main cluster with the late tail (git44
03:19:02Z, git22 03:19:35Z, git7 03:20:59Z, git11 03:22:49Z); the squash and
done spans (306 s / 77 s) are single-burst quantities. The one READY tie
(git36/git49 at 03:13:29Z) resolves in squash order git36 then git49, the same
order as the done notes.

## Findings

- **F1 — Last READY, smallest legs: position, not speed, at the extreme.** READY->
  done 1637 s = queue 1443 s (READY B -> squash M) + flip 194 s (squash M -> done
  B) (E9). Git11 is the last READY-known seat (20th of 20) and 21st of 22 landed;
  only git4 lands after it, and git4's READY second is NIC so no queue comparison
  exists. Against the known-20 medians (queue 1868 s, total 2129.5 s) git11 is
  -425 s / -492.5 s — mechanically, because the last READY second cannot queue
  for a squash burst that starts at 03:41:50Z for more than 1443 s (E10). The
  predecessor cut on this seat (wave251, n=22) was 16th READY-known at 752 s;
  the two must not be pooled — sweep size, READY cohort and position all differ.
- **F2 — Span compression with a wide squash span.** READY over 590 s collapse to
  a 306 s squash span and a 77 s done span (E10, wave table): -284 s into squash,
  -229 s into flip, -513 s overall. Unlike wave251 (86 s squash span), this burst
  is spread over 306 s — the first three squashes are 28 s and 22 s apart, the
  tail 2-5 s apart — so span compression here is mostly the done-note phase
  converging, not the squash burst. Earliest READY (git26, 03:12:59Z) carries
  total 2153 s (the maximum); the last known READY (git11) the minimum (1637 s).
  Any ranking of seats by READY->done in a mass sweep ranks their READY second,
  not their speed.
- **F3 — The flip leg is burst pacing with a tail plateau; monotonicity broke.**
  Flip in squash order reads 422, 396, 377, 357, 291, 269, 229, 212, 200, 196,
  193, 192, 192, 191, 189, 191, 192, 191, 192, 191, 194, 193: non-increasing at
  only 17 of 21 steps (measured this run over the wave table), against 21 of 21
  in wave251. The early decay is the squash-burst gaps being absorbed by the
  first seats' flips; the tail then oscillates in a 189-194 s plateau (10 seats).
  Flip is therefore two regimes — burst-gap absorption, then note-phase pacing —
  and a monotone-flip law stated from one cut does not survive the next. Pool
  neither regime across sweep sizes.
- **F4 — First-try, bounded, squash-form; the raw grep has decayed for all 22
  seats.** At the 2026-12-13T04:03:54Z freeze the raw `--grep` for the audited
  row returns 2 hits (builder `de319fb` + squash `4697ed7`); for the 21 companions
  it returns 2-4 hits each (builder, restated-READY and CHECK-correction commits,
  plus each one's squash). In every case exactly 1 hit is squash-form (subject
  carries `(burst agent`), and no brief relays a FIX note or a stall attempt for
  git11; the gate would have held a FIX-after-READY landing
  (`superleader/land_gate.py:110-117`). The wave251 study asked for this filter
  prophylactically after one seat (git12) showed 2 hits; this cut it is the
  difference between "first-try" and a manufactured 1-3 phantom attempts on every
  seat in the wave. Counts are only evidence with a freeze stamp and the
  squash-form filter applied.
- **F5 — Pre-READY share is a filing-wave artefact, never pool it.** Filing->done
  is 4433 s, of which filing->READY is 2796 s (63.1%) (E9) — against 67.0% on this
  seat's predecessor cut, where filing->READY was 1524 s against 2796 s here:
  same seat, next wave, the share moved because the filing waves and READY
  cohorts moved. The share measures when the wave filed the row, not how fast the
  seat worked; its internal split stays NIC in this clone (E2). Publish it beside
  the headline, split by cohort, and never trend it across cuts.
- **F6 — Builder leg recoverable this cut, payload still not self-contained.**
  Unlike the predecessor (no builder sha quoted, no ref survives), this row's
  builder commit `de319fb` (03:21:25Z) survives on its origin branch ref (E4),
  and the squash blob `a53a97e985c6` equals HEAD's blob for the path (E7). But
  the payload still quotes no builder sha (its READY stanza defers the sha to the
  row note), so recovery depended on the branch ref surviving the landing — a
  clone-local accident, not a property of the artifact. READY sha and squash sha
  remain separate labelled clocks.

## Ranked conclusion (first = do first)

Criteria, stated before scoring (same shape as the wave247/wave251 cuts):
**G** = moves the goal, passing and gain on unseen weeks (kit C6/C14), not more
evidence; **M** = measurability created, or a wrong number prevented, on the next
similar wave; **D** = decidable from records that exist today; **C** = cost
(5 = smallest); **N** = not an unchanged repeat of a prior cut's ask (5 = new
evidence this cut). Ties break on **G**.

| Rank | Rule | G | M | D | C | N | Total /25 |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 | **Apply the squash-form filter and a freeze stamp to every first-try grep; never read the raw `--grep` count.** Proved at wave scale this cut (F4): all 22 rows return 2-4 raw hits (builder + restated-READY + CHECK-correction commits naming the row), exactly 1 of them squash-form. An unfiltered replay next cycle reports 1-3 phantom extra attempts and a FIX round that never happened on every seat. Replay form: `git log --all --grep=<row> --format='%H %cI %s'` filtered to subjects carrying `(burst agent`, with the freeze instant printed beside the count. | 3 | 5 | 5 | 5 | 5 | **23** |
| 2 | **Publish queue, flip, total and the span differences per mass sweep — split by READY cohort — and never rank seats by READY->done.** Proved a fourth consecutive mass cut, at the extreme: the last READY-known seat (git11, 20th of 20) holds both minima (queue 1443 s, total 1637 s) by construction, while the earliest READY (git26) holds the total maximum (2153 s). READY span 590 s pools a 146 s main cluster with a late tail ending at git11; squash 306 s -> done 77 s (-513 s) is the compression to publish, not any seat's total. | 3 | 5 | 5 | 5 | 4 | **22** |
| 3 | **Report the flip leg as two regimes (burst-gap absorption, then tail plateau) and never pool monotonicity across cuts.** New this cut (F3): flip falls 422 s -> 189 s over the first 15 squash positions, then plateaus at 189-194 s for 10 seats, non-increasing at only 17 of 21 steps — against 21 of 21 monotone in wave251. A one-cut monotone claim would have been falsified by this wave; publish the regime split with the burst spacing beside it. | 3 | 5 | 5 | 5 | 4 | **22** |
| 4 | **Relay a READY second for every seat or mark it NIC explicitly in the allocation.** This cut is point-valued for 20 of 22 seats; git4 relays no READY second and git37 relays SEEN only, so 2 queue legs are NIC and every queue median is n=20, not n=22 (E10) — and the missing git4 leg hides the last landed seat's position entirely. A one-word NIC in the allocation beats a silent gap a reader must discover. | 3 | 5 | 4 | 5 | 3 | **20** |
| 5 | **Keep the payload self-contained before the first push: builder sha and CHECK outputs in the first pushed bytes.** The builder tip survived this cut only via the origin branch ref (F6, E4); the wave251 payload still quotes no builder sha. Ranked last only because predecessor cuts already asked it twice and the ref happened to survive. | 4 | 4 | 4 | 4 | 1 | **17** |

**Winner: rule 1 (23/25) — DO THIS FIRST: squash-form filter plus freeze stamp on
every first-try grep.** First executable step: (a) the replay in E8 is the
template — the next landing study for any seat prints its squash-form count with
the wall-freeze instant, so builder and restatement commits naming the row cannot
inflate it; (b) audit commits continue to name only their own row id in the
subject (this row's commit does); (c) rules 2-5 are reporting rules on the next
landing studies, no code and no new rule on the lander.

## Sources (dated; reference date 2026-12-13)

Age classes per the brief: tool/data within 60 days, method within 2 years, proven
math any age named. The freshness tool thresholds are 60-day tool / 2-year method
(`tools/study_freshness_check.py:2-8`).

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's fill22b brief (t_26121303565971f03b): audited row t_2612130236131adfce SEEN+READY 03:22:49Z done 03:50:06Z [fill22]; the other twenty-one allocations' done seconds and 19 further READY seconds (git4 relays no READY second; git37 relays SEEN 03:13:18Z and "READY per notes" with no second); sweep window from the allocations 03:48:52Z-03:50:09Z; probes 03:51:09Z + 03:54:02Z OPEN=0 identical; scoped landed >=1192 (cycle256); READY remainder 7 claimed (git1, git2x3, git3, git5, git8) pending lander; BURST rows on 404-mirror wait for BRIEF-MIRROR | 2026-12-13 | data (0d) | E3, E6, E9-E11; wave table READY/done columns; F1-F2 |
| S2 | Landed squash `4697ed753ee4232b7acd443dc3ff75112c297a23` (`git show -s`/`--stat`/`rev-parse`/`merge-base`, this clone): parent `40c812b3`, tree `e81130df`, author == committer 2026-12-12T22:46:52-05:00 = 2026-12-13T03:46:52Z, 1 file `studies/git11-wave251-landing-1212.md` +342 -0, blob `a53a97e985c6` == blob at HEAD, ancestor exit 0 | 2026-12-13 | tool/git (0d) | E5-E8; F4, F6 |
| S3 | Wave256 squash sequence (tool/git, this clone, 2026-12-13): the twenty-one companion squashes read by `git log --all --grep <row id>` per allocated row, filtered to the squash form (exactly 1 each), committer stamps 03:41:50Z-03:46:56Z converted from -0500; their READY/done relays are S1 | 2026-12-13 | tool/git (0d) | E10; F1-F3; wave table squash column |
| S4 | Subject payload `studies/git11-wave251-landing-1212.md` (Study date line in that file: 2026-12-13): its identity as this row's vehicle at `:4-9`, predecessor latencies at `:124`, READY stanza deferring the sha to the row note at `:334-338` | 2026-12-13 | tool (0d) | E4, E9; F5-F6; audit-of-audit chain |
| S5 | Builder commit `de319fb696a639ea5003ef61c6683570c8bc3b59` at 2026-12-13T03:21:25Z on ref `refs/remotes/origin/burst/t_2612130236131adfce` (tool/git, this clone, 2026-12-13): 1 file `studies/git11-wave251-landing-1212.md` +342 -0, parent `fead2d08` | 2026-12-13 | tool/git (0d) | E4, E8; F4, F6 |
| S6 | Predecessor method: `studies/git11-wave251-landing-1212.md` (Study date 2026-12-13): queue/flip split at n=22, span compression, monotone flip (21 of 21 steps), the first-try grep decay exhibit (one seat at 2 raw hits) and the squash-form replay asked for there | 2026-12-13 | method (0d) | F1-F4; Ranked conclusion criteria; rule 1 |
| S7 | Predecessor method: `studies/git11-wave247-landing-1212.md` (Study date 2026-12-13): queue/flip split at n=21, tiered freeze/evidence form, bounded first-try negative | 2026-12-13 | method (0d) | F1, F5; audit-of-audit chain |
| S8 | Newest-cycle cohort form: `studies/git17-wave255-landing-1212.md` (Study date 2026-12-13): cohort tables, probe->refill legs, replay-proof CHECK form at a fresher freeze | 2026-12-13 | method (0d) | E10-E11; wave table shape |
| S9 | Latency bounds discipline: `studies/ready-to-landed-latency-1210.md` (Date 2026-12-10); mass-sweep method `studies/git34-wave241-landing-1212.md` (Study date 2026-12-13): queue/flip split at n=20, flip as mass-sweep note-phase wait | 2026-12-10 | method (3d) | leg framing; F1, F3 |
| S10 | Push-path and gate code plus grep-decay exhibit (tool, this clone, 2026-12-13): `burst/supervisor.py:102-106` (`notes_of` drops `at`), `:532` (sha from `git rev-parse HEAD`), `:537-538` (SEEN then `READY <branch> <sha12>` writers); `superleader/land_gate.py:110-117` (`decide()`: newest READY decides, no FIX after it); raw `--grep` counts per wave256 row (2-4 each, exactly 1 squash-form each, measured this run); `tools/study_freshness_check.py:2-8` (60-day tool / 2-year method thresholds) | 2026-12-13 | tool (0d) | E2-E3, E8; F4; Ranked rule 1; CHECK |

Dated tally: S1-S10 = 10 dated sources, every tool/data source inside the 60-day
threshold and every method source inside the 2-year threshold at the 2026-12-13
reference. No number above rests on an invented timestamp: hub seconds without a
relay are NIC (E2, E10), and the READY sha12 string absent from this clone is
named, never filled (E4). Stdlib `datetime` arithmetic (proven math, any age, not
counted) produced every delta, span, median and share above.

## Other open rows at the brief freeze (tier B, evidence only — not touched)

From this row's fill22b brief, cited at its 2026-12-13T03:54:02Z probe and never
re-measured: READY remainder pending the lander (7 claimed READY: git1, git2x3,
git3, git5, git8) plus the fill23 mirror-only claimed remainder awaiting seat
runs; a claimed row whose brief reports 404 waits for BRIEF-MIRROR rather than
rebuilding the brief; scoped landed >=1192 (cycle256). None of these is this
row's work and none is re-counted here.

## Risks

- Hub instants (the READY 03:22:49Z, the done_at 03:50:06Z, both probes, the
  twenty-one companions' relays, scoped landed) are brief-relayed, not read from
  a live board this run.
- The READY sha12 string is not in this clone (E4): "first-try" is a bounded
  negative about FIX rounds in squash form at the stated freeze, not a push
  count, and the push count is NIC.
- The raw first-try grep count decays by construction (F4): any later reader
  re-running E8's replay without the freeze stamp and the squash-form filter
  will get a larger number for every row in this wave.
- Filing instants rest on the row-id decode (S1 allocation ids); the pre-READY
  share inherits that proxy, and its internal split is NIC (E2).
- The git36/git49 READY tie at 03:13:29Z makes READY positions 5-6
  order-dependent on the tie-break; git11's position (20th READY-known, no tie
  at 03:22:49Z) is unaffected.

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git11-wave256-landing-1212.md`
  -> floor >= 5 (Done-when 1); measured output below on the final file state.
- Freshness: `python3 tools/study_freshness_check.py studies/git11-wave256-landing-1212.md`
  -> exit 0, no STALE line expected (all sources dated 2026-12-10 or later).
- Replay proofs: `git log --all --grep=t_2612130236131adfce --oneline` (2 lines at
  the 2026-12-13T04:03:54Z freeze: builder `de319fb` + squash `4697ed7`; see F4
  on decay and the squash-form filter);
  `git rev-parse 4697ed7:studies/git11-wave251-landing-1212.md` ==
  `git rev-parse HEAD:studies/git11-wave251-landing-1212.md`;
  `git merge-base --is-ancestor 4697ed7 HEAD` (exit 0);
  `git show-ref` names `refs/remotes/origin/burst/t_2612130236131adfce`.
- Suite: `python3 -m pytest -q` -> whole suite green expected; this row adds one
  markdown file and changes no code.

## CHECK output (measured on the final file state; see READY note on the row)

```
$ grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git11-wave256-landing-1212.md
39
$ python3 tools/study_freshness_check.py studies/git11-wave256-landing-1212.md
studies/git11-wave256-landing-1212.md: dated=23 oldest=2026-12-10 reference=2026-12-13
$ python3 -m pytest -q
5093 passed, 4 skipped, 312 xfailed in 88.67s (0:01:28) (checker sub-agent run: same counts, exit 0)
```

## READY

READY: branch `burst/t_26121303565971f03b`; sha recorded on the row note with the
CHECK outputs above, per Done-when 3 (branch/sha + CHECK output). Subject landed
sha `4697ed753ee4232b7acd443dc3ff75112c297a23` (git-measured, ancestor of HEAD,
blob-equal); builder tip `de319fb696a639ea5003ef61c6683570c8bc3b59` on the
surviving origin ref. The harness-written `opencode.json` modification present in
this worktree is outside this row's FILES and is not staged by this row.

## FILES

- studies/git11-wave256-landing-1212.md (new; the only file this row adds).
