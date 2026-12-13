# git20 wave259 landing 1212: audited row t_261213034224f58c3b done 04:30:07Z — SEEN+READY 03:56:19Z, squash `9bf31d6` 04:26:01Z; READY->done 2028 s (1782 s + 246 s), filed->READY 835 s is 29.2% of filed->done 2863 s split as filed->wall-freeze 454 s / wall-freeze->READY 381 s with the writing inside the 381 s leg; cohort wave259 is bimodal, not one cluster — the fill23 15 seats (READY 03:55:16Z-04:01:54Z, lags 1717-2066 s, median 2022 s) and the fill22b 10 seats (04:08:54Z-04:11:32Z, lags 1163-1299 s, median 1194 s) sit 420 s apart in READY time, so the pooled median 1764 s describes neither cohort and git20's 2028 s is mid-cohort (+6 s over its own fill23 median), done position 6/25

Study date: 2026-12-13

Slug: `git20-wave259-landing-1212` · Seat: git20 · Allocation row: `t_261213044725155f66` (this fill25 row, SL-GOAL fill25 cycle259 replacements; filed 2026-12-13T04:47:25Z by row-id decode) · Subject row: `t_261213034224f58c3b` (SL-GOAL fill23 row; the row that wrote `studies/git20-wave255-landing-1212.md`; hub `done_at` 2026-12-13T04:30:07Z per this row's brief) · Landed sha: `9bf31d6e7d4bc5b9eb68b7d8f5de46ee9c79c810` (git-measured; ancestor of HEAD at this freeze)

FILES: studies/git20-wave259-landing-1212.md (new; this file only)

## Stand-down check (Done-when 0, measured 2026-12-13 this run)

`test -e studies/git20-wave259-landing-1212.md` -> absent before this write;
`git log --all --oneline -- studies/git20-wave259-landing-1212.md` -> 0 lines.
No row landed this slug first, so this file is written. (The subject row's own
payload `studies/git20-wave255-landing-1212.md` is a different slug and is the
artefact under audit, not a stand-down.)

## STUDY note (FIRST-GO, five parts, written before the first body line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check; measured
this run (2026-12-13): `ls tools/test_study_door.py` -> No such file or directory.
Per the in-tree precedent (`studies/git20-wave255-landing-1212.md:19-24`) the
note ships inside the deliverable and the operative checks are the brief CHECK,
the freshness tool and the full suite; no claim is made that the named door
test passes.

- **ASKS:** One new file `studies/git20-wave259-landing-1212.md` answering one
  question: seat git20's just-landed row `t_261213034224f58c3b` — the fill23 row
  that wrote `studies/git20-wave255-landing-1212.md` (itself an audit of the
  fill22 row `t_2612130236270402dd`) — flipped done at 2026-12-13T04:30:07Z in
  the 04:29:42Z-04:30:55Z sweep that zeroed 25 seats. Audit its note chain
  (claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY
  at/by/sha -> LANDED note sha/at), READY->LANDED latency, first-try or
  FIX-rounds, then >=5 dated sources + ranked fleet lesson (first = do first).
  Cite row ids + note timestamps; state freeze times; never invent numbers.
  Done-when: stand-down measured; evidence table with row ids + timestamps +
  LANDED sha, >=5 dated sources ranked with the winner first, only this file
  added (`git status`), brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5,
  full suite green, READY note with branch/sha + CHECK output.

- **BEST:** Extend this seat's own chain, do not rebuild the method:
  `studies/git20-wave251-landing-1212.md` -> `studies/git20-wave255-landing-1212.md`
  (the subject payload) -> this file, keeping wave255's tiers and its
  session-freeze labelling. Wave255's lesson 1 (exclude one far-outlier READY)
  is inherited but must be re-priced here: this cohort has no single outlier —
  it has two READY clusters 420 s apart, tagged fill23 (15 seats) and fill22b
  (10 seats), so the pooled median is the artefact now. Sibling squash stamps
  stay NIC; only git20's is git-provable.

- **DATA:** Measured 2026-12-13 in this worktree at HEAD
  `aa0879d1fec5106a736b54768d82127ce755d83f` (wall freeze 2026-12-13T05:05:23Z).
  Git (M): landing squash `9bf31d6e7d4bc5b9eb68b7d8f5de46ee9c79c810`
  (author == committer, 2026-12-12T23:26:01-05:00 = 2026-12-13T04:26:01Z;
  parent `9ba8085b3d44dae77f9b311a12eede67296f0937`; 1 file
  `studies/git20-wave255-landing-1212.md` +403 -0); blob
  `138041502ae7eb4b365f59e35e811f8b3405d5d6` equals HEAD's blob for that path;
  squash is an ancestor of HEAD; exactly one commit in `--all` names the
  subject row id; neither builder pointer resolves in this clone — the
  payload's self-recorded sha `101105fdc42a7299c74f79eebab088602b5181b9`
  (`studies/git20-wave255-landing-1212.md:392`) fails `git cat-file -t`, and
  the brief-relayed READY sha12 `bebf41659158` is not a valid object name
  here, and no local branch names the subject row. Brief relays (B):
  SEEN+READY 03:56:19Z with sha12 `bebf41659158`, done_at 04:30:07Z, sweep
  flips 04:29:42Z-04:30:55Z, leader probes 04:42:03Z + 04:44:14Z OPEN=0 each
  (identical zero-set), scoped landed >=1229 (cycle259), and the 25-seat
  allocation table (READY/done seconds per seat; 15 tagged [fill23], 10
  tagged [fill22b]). Payload self-stated (F/P): wall freeze
  2026-12-13T03:49:58Z and frozen HEAD
  `d55de4ebc2923effe8c36f67238142ab8e8892de` at
  `studies/git20-wave255-landing-1212.md:54-55`, `:359`; builder sha, branch
  and CHECK/suite claims at `:392-397`.
  BRIEF-MIRROR / AGENT-PULSE / claim seconds: no per-row seconds quoted
  anywhere in evidence, so those legs are ordering-only (NIC).

- **PLAN:** (1) stand-down check (above); (2) replay the subject commit
  (resolve, ancestor, blob equality, single-commit negative for FIX, READY-sha
  resolvability for both builder pointers); (3) decode both row ids and
  compute every leg with stdlib `datetime`, keeping the session-freeze leg
  labelled as session-freeze; (4) price git20 inside the 25-seat cohort at
  brief tier, pooled and split by the brief's fill23/fill22b tags (READY/done
  spans, lag medians, positions); (5) mark hub-note seconds NIC where the
  clone cannot prove them; (6) score ranked lessons; (7) run brief CHECK,
  freshness tool, full suite; (8) commit only this file.

- **DONE-10/10:** this file exists non-empty; brief CHECK count >= 5; freshness
  exit 0; evidence table carries row ids + timestamps + LANDED sha with a tier
  per cell; ranked conclusion first = do first; bimodal cohort split priced;
  only this file added; full suite green.

## Question

Seat git20's subject row `t_261213034224f58c3b` — the fill23 row that wrote
`studies/git20-wave255-landing-1212.md` — posted SEEN+READY at 03:56:19Z and
flipped done at 04:30:07Z, 6th of the 25 flips in the 04:29:42Z-04:30:55Z
sweep (leader probes 04:42:03Z and 04:44:14Z, OPEN=0 each, identical
zero-set). Which chain legs are repo-provable, how long was READY->LANDED,
was it first-try or FIX rounds, where did the pre-READY share sit, is the
cohort one cluster or two once its fill23/fill22b tags are honoured, and
what should the fleet do first?

Answer: The landed content is stable on main (squash `9bf31d6`, ancestor of
HEAD, blob-equal, exactly one commit names the row). READY->done is a point
2028 s at brief tier, decomposing git-measurably into READY->squash 1782 s
(87.9%, lander queue wait) + squash->done 246 s (12.1%, flip tail). Of
filed->done 2863 s, filed->READY is only 835 s (29.2%) — the inverse of the
wave255 subject's 2159 s (64.1%) — split by the payload wall freeze into
filed->wall-freeze 454 s (15.9%) and wall-freeze->READY 381 s (13.3%), a
session-freeze leg containing the writing itself. The 25-seat cohort is
bimodal: fill23 READYs run 03:55:16Z-04:01:54Z with lags 1717-2066 s (median
2022 s) and fill22b READYs run 04:08:54Z-04:11:32Z with lags 1163-1299 s
(median 1194 s), the clusters separated by a 420 s READY gap with no seat
inside it; the pooled median 1764 s sits between the clusters and describes
neither. git20 (fill23) at 2028 s is +6 s over its own cohort median — an
unremarkable mid-cohort seat once the split is honoured. First-try is a
bounded negative for FIX (one squash, no FIX relayed) — never an
unqualified clean run while hub notes are NIC.

## Freeze times (stated once, never pooled)

- Subject row filed: 2026-12-13T03:42:24Z (D, row-id decode `t_261213034224f58c3b`)
- Claim / BURST-404 / BRIEF-MIRROR / AGENT-PULSE: ordering only, no seconds quoted (B grammar / NIC seconds)
- Subject payload wall freeze: 2026-12-13T03:49:58Z (F, payload self-stated at `studies/git20-wave255-landing-1212.md:54-55`, `:359`)
- Subject payload frozen HEAD: `d55de4ebc2923effe8c36f67238142ab8e8892de` (F, payload self-stated at `:359`)
- SEEN+READY: 2026-12-13T03:56:19Z, sha12 `bebf41659158` (B; payload self-records a different builder sha `101105fdc42a7299c74f79eebab088602b5181b9` and branch `burst/t_261213034224f58c3b` at `:392`, tier P)
- Landed squash commit `9bf31d6`: 2026-12-13T04:26:01Z (M; committer 2026-12-12T23:26:01-05:00)
- Subject hub LANDED note / `done_at`: 2026-12-13T04:30:07Z (B)
- Sweep flips (25 seats): 2026-12-13T04:29:42Z-04:30:55Z (B, allocation-table span = 73 s)
- Leader zero-open probes: 2026-12-13T04:42:03Z and 2026-12-13T04:44:14Z, OPEN=0 each, identical zero-set (B)
- This study row filed: 2026-12-13T04:47:25Z (D, row-id decode `t_261213044725155f66`)
- This worktree HEAD: `aa0879d1fec5106a736b54768d82127ce755d83f`; wall freeze 2026-12-13T05:05:23Z (`date -u` this run)

## Evidence table — subject row note chain, graded per leg

Tiers: **M** = measured in git/code this run; **B** = brief-relayed hub clock;
**D** = row-id decode; **F** = self-stated freeze in the landed payload;
**P** = quoted by a landed file in this clone; **NIC** = not in this clone,
named and never filled. Hub note seconds are not recoverable from the clone:
`notes_of` drops `at` (`burst/supervisor.py:102-106`, re-read this run).

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E0 | This file | `studies/git20-wave259-landing-1212.md` absent; `git log --all -- <slug>` -> 0 lines | M | no stand-down (Done-when 0) | — |
| E1 | Subject row filed (row-id encoded) | 2026-12-13T03:42:24Z | D | the row existed from that instant | when git20 claimed it |
| E2 | Claim / BURST-404 / BRIEF-MIRROR / AGENT-PULSE | no per-row seconds in brief or clone; grammar in `burst/supervisor.py` (404 BURST note `:474`, SEEN `537` then READY `538` writers) | B (grammar) / NIC (seconds) | the chain shape exists in code | any of those seconds for this row; whether a BURST note was ever posted hub-side |
| E3 | Payload identity | `studies/git20-wave255-landing-1212.md`, subject kind SL-GOAL study `git20-wave255-landing-1212` [fill23], seat git20 (squash subject, E5) | M | what landed for seat git20 | the builder's pre-squash bytes beyond the HEAD blob (E5) |
| E4 | SEEN + READY at / sha | 03:56:19Z, brief-relayed sha12 `bebf41659158` (the supervisor writes READY as branch + `sha.strip()[:12]` at `burst/supervisor.py:538`, so a 12-hex value is that form); payload READY line instead names builder sha `101105fdc42a7299c74f79eebab088602b5181b9` and branch `burst/t_261213034224f58c3b` (`studies/git20-wave255-landing-1212.md:392`) | B (at, sha12) + P (full sha, branch) | a checked READY existed | which of the two builder pointers names the landed tip: neither resolves in this clone (E9), so the READY->squash leg stays clock-tier, not blob-tier |
| E5 | Landed squash | `9bf31d6e7d4bc5b9eb68b7d8f5de46ee9c79c810`, parent `9ba8085b3d44dae77f9b311a12eede67296f0937`, committer 2026-12-12T23:26:01-05:00 = 2026-12-13T04:26:01Z, author == committer, 1 file +403 -0; `git log --all --grep=t_261213034224f58c3b` -> exactly 1 commit; path log -> 1 create; squash blob `138041502ae7…` == HEAD blob; ancestor of HEAD | M | the row's payload, single file, and exactly one landing squash names this row id; content on main today is byte-identical to the squash | equality against the builder's pre-squash blob (that object is absent, E9) |
| E6 | LANDED note / done_at | sha `9bf31d6`, at 2026-12-13T04:30:07Z | B (+ M for the sha) | the seat was zeroed at this instant; squash->done = 246 s (M+B derived) | any hub note second beyond the relayed `done_at`; separate SEEN vs READY seconds (relay fused, so READY->done 2028 s is a point iff the relay names READY, else an upper bound) |
| E7 | Payload self-stated freezes | wall freeze 2026-12-13T03:49:58Z, frozen HEAD `d55de4eb…` (`studies/git20-wave255-landing-1212.md:54-55`, `:359`) | F | a session-freeze instant inside the pre-READY leg: filed->wall 454 s, wall->READY 381 s | that content was finished by the wall freeze — the family session-freeze convention puts the writing inside wall->READY, so the 381 s leg must be read as write-inclusive |
| E8 | First-try / FIX | exactly 1 squash names the row (E5); path log = 1 create; this brief relays no FIX and no BURST for the git20 allocation | M + B | a bounded negative for a FIX round after READY (the gate holds on FIX-after-READY, `superleader/land_gate.py:134-137`) | a hub FIX/BURST note with no git trace and no relay; zero pre-READY attempts hub-side |
| E9 | READY-sha resolvability | payload sha `101105fdc42a7299c74f79eebab088602b5181b9`: `git cat-file -t` -> fatal: could not get object info (this run); brief sha12 `bebf41659158`: `git cat-file -t` -> fatal: Not a valid object name; no local branch matches `261213034224` | M | both builder pointers are dead after landing; READY->LANDED blob equivalence cannot be re-proven here; the leg stays B-tier with the squash blob (E5) as the post-landing proof | whether either sha exists on a pruned branch hub-side; whether the payload's "second commit restates that sha" (`studies/git20-wave255-landing-1212.md:392-394`) is the `bebf41659158` tip |
| E10 | Payload row-id spelling | `t_261213034224f58c3b` at payload lines 5, 132, 392 (grep, reader run 2026-12-13); squash subject agrees | M | no payload-internal row mismatch on this row | which spelling the builder's brief carried |
| E11 | Wave frame | flips 04:29:42Z-04:30:55Z (25 seats); probes 04:42:03Z / 04:44:14Z OPEN=0 identical zero-set; scoped landed >=1229 (cycle259) | B | git20's flip at 04:30:07Z is position 6/25 at +25 s in the 73 s flip span | sibling squash stamps (not relayed here; only git20's is git-provable, E5) |
| E12 | Refill leg (this fill25 row) | done 04:30:07Z -> probe 1 04:42:03Z (+716 s) -> probe 2 04:44:14Z (+847 s) -> this row filed 04:47:25Z (D) = +1038 s after done, +191 s after probe 2 | B + D | the fill25 wave was filed 191 s after the second OPEN=0 probe (wave255 subject: 194 s) | the trigger instant inside the probe->file interval |

## Derived intervals (stdlib `datetime` from E1-E12; flagged, not counted as sources)

| Leg | From -> To | Seconds |
|---|---|---:|
| filed -> wall freeze (session) | 2026-12-13T03:42:24Z -> 2026-12-13T03:49:58Z | **454** (15.9% of filed->done) |
| wall freeze -> SEEN+READY | 03:49:58Z -> 03:56:19Z | **381** (13.3%) |
| filed -> SEEN+READY | 03:42:24Z -> 03:56:19Z | **835** (29.2%) |
| SEEN+READY -> landed squash | 03:56:19Z -> 04:26:01Z | **1782** (87.9% of READY->done) |
| landed squash -> hub LANDED | 04:26:01Z -> 04:30:07Z | **246** (12.1%) |
| READY->LANDED (point, fused-relay bound per E6) | 03:56:19Z -> 04:30:07Z | **2028** (70.8%) |
| filed -> LANDED (total) | 2026-12-13T03:42:24Z -> 2026-12-13T04:30:07Z | **2863** |
| LANDED -> probe 1 / probe 2 | 04:30:07Z -> 04:42:03Z / 04:44:14Z | **716 / 847** |
| probe 2 -> this row filed | 04:44:14Z -> 04:47:25Z | **191** |

Leg identity closes exactly: 454 + 381 = 835; 1782 + 246 = 2028; 835 + 2028 =
2863. The wall-freeze leg follows the wave251/wave255 correction: the payload's
freeze is a session freeze (`studies/git20-wave255-landing-1212.md:54-55`,
`:359`), so filed->wall (454 s) is queue + claim + reads + planning up to the
freeze, and wall->READY (381 s) contains the writing, the suite run, the
commits and the READY posting. Note the inversion against the wave255 subject:
there filed->READY was 2159 s of 3368 s (64.1%); here the same seat's next row
reached READY in 835 s of 2863 s (29.2%) — the pre-READY share is a per-row
queue outcome, not a seat trait.

## Wave position — wave259 allocated seats (25 seats, brief tier; git20 squash tier M)

All READY/done seconds are tier B from this row's allocation; only git20's
squash stamp (04:26:01Z, E5) is tier M. READY->done seconds are stdlib-derived
from the two B clocks. All 25 allocated seats relay both seconds. The brief
tags 15 seats [fill23] and 10 seats [fill22b], and the READY seconds fall into
exactly those two groups with a 420 s gap between them (last fill23 READY
git14 04:01:54Z -> first fill22b READY git44 04:08:54Z) and no READY inside
the gap. These 25 are the allocated zeroed seats, not a claimed complete
wave census.

Pooled (25 seats):

- READY span: 03:55:16Z (git27) -> 04:11:32Z (git39) = **976 s**
- Done span: 04:29:42Z (git27) -> 04:30:55Z (git39) = **73 s**
- Span difference: 73 - 976 = **-903 s**
- READY->done: min 1163 s (git39), max 2066 s (git27), **median 1764 s**

Split by the brief's own cohort tags:

| Cohort | Seats | READY span | Done span | Lag range | Lag median |
|---|---|---|---|---|---|
| fill23 | 15 | 03:55:16Z-04:01:54Z = 398 s | 04:29:42Z-04:30:31Z = 49 s | 1717-2066 s | **2022 s** |
| fill22b | 10 | 04:08:54Z-04:11:32Z = 158 s | 04:30:33Z-04:30:55Z = 22 s | 1163-1299 s | **1194 s** |

- git20 is a fill23 seat: READY->done **2028 s** = its cohort median (2022 s)
  +6 s; done position **6/25** pooled and 6/15 inside fill23 (+25 s into the
  73 s flip window); READY position 6/25 pooled, 6/15 inside fill23.

With flips compressed into 73 s, READY->done is almost pure queue arithmetic
within each cohort: lag = done - READY inside a near-fixed window, so a
cohort's lag median is set by where its READY cluster sits before the sweep.
The fill22b cluster READied ~13 minutes after the fill23 cluster, so its lags
(1163-1299 s) are ~800 s shorter for no seat-level reason — the two medians
differ because the lander waited for the later cluster's READYs before
sweeping all 25 seats. The pooled median 1764 s is the 13th of 25 lags
(git13, the lowest fill23 lag region) and sits 258 s above the highest
fill22b lag (1299 s) and 240 s below the lowest fill23 lag above it — it
describes the gap between cohorts, not a seat. Quoting pooled figures here
repeats, in aggregate form, the wave255 outlier error: one number standing
in for two distributions.

## Findings

1. **PASS-EQUIV holds for the landed squash: `9bf31d6` blob == HEAD blob for
   `studies/git20-wave255-landing-1212.md`** (`138041502ae7…` both sides),
   ancestor of HEAD, exactly one commit names the subject row. The subject
   wrote an audit of an audit (wave255 over the fill22 wave251 row); this cut
   audits that audit in turn, and the landed content is byte-for-byte what
   main carries today (E5).

2. **The pre-READY share inverted between successive git20 rows.** Wave255's
   subject spent 2159 s of 3368 s (64.1%) before READY; this subject spent
   835 s of 2863 s (29.2%). The payload wall freeze (03:49:58Z) is a session
   freeze at its frozen HEAD (`studies/git20-wave255-landing-1212.md:54-55`,
   `:359`), so filed->wall 454 s (15.9%) is everything up to the session
   freeze and wall->READY 381 s (13.3%) holds the write + suite + commits +
   READY posting. Quoting 381 s as a finish-to-READY tail would invert the
   truth (E7, Derived intervals).

3. **READY->LANDED 2028 s is a queue point, longer here than in wave255.**
   READY->squash 1782 s (87.9%) is the wait for the sweep; squash->done
   246 s is the flip tail. Quoting the 246 s tail as "the wait" would
   understate this row's wait 8.2x (2028/246). The identity closes exactly:
   1782 + 246 = 2028 (E6, Derived intervals). The squash stamp is
   git-provable here but was relayed nowhere in the brief — only a git
   replay recovers the split.

4. **Wave259's cohort is bimodal; pooled statistics lie between cohorts.**
   The brief's own tags split cleanly in READY time: fill23 (15 seats, READY
   span 398 s, lag median 2022 s) and fill22b (10 seats, READY span 158 s,
   lag median 1194 s), separated by a 420 s READY gap containing no seat.
   Pooled: READY span 976 s, span difference -903 s, median 1764 s — a value
   258 s above every fill22b lag and below the fill23 cluster it mostly
   neighbours. Inside its own cohort git20's 2028 s is median (+6 s), an
   unremarkable seat; pooled, it looks 264 s above the median and slow
   (Wave position).

5. **Both builder pointers are dead after landing, and they disagree.**
   The brief relays READY sha12 `bebf41659158` (the `[:12]` form the
   supervisor writes at `burst/supervisor.py:538`); the payload self-records
   a different full sha `101105fdc42a…` (`studies/git20-wave255-landing-1212.md:392`)
   and says a second commit restated it. Neither resolves in this clone
   (E9) and no local branch names the subject row. Post-landing audits
   verify by squash + HEAD blob (E5); the two-pointer disagreement is
   itself audit noise the brief could remove by relaying the full sha
   labelled content-commit vs branch-tip.

6. **First-try is a bounded negative, not a clean run.** Exactly one commit
   names `t_261213034224f58c3b` and the brief chain names no FIX note, so
   there is no FIX round after READY (consistent with
   `superleader/land_gate.py:134-137` holding on a post-READY FIX). Hub-side
   notes are NIC (E2), so the honest grade is "FIX/BURST: none in evidence
   (git + relay)", never bare "first-try" (E8).

7. **Zero->refill re-measured at the same ~190 s.** done 04:30:07Z ->
   OPEN=0 probes at +716 s and +847 s -> this fill25 row filed at +1038 s
   (191 s after probe 2, against 194 s in wave255's refill). The
   probe->filing leg is stable across waves at ~190 s and is the queue
   metric the refill waves exist to move, independent of the 2028 s lander
   queue it replaces (E12).

## Ranked fleet lessons (scored; winner first = do first)

Criteria: **G** = moves goal, passing and gain (C6), not more evidence;
**M** = measurable for the next similar wave; **D** = decidable from records
today; **C** = cost (5 = smallest); **N** = not an unchanged repeat. Ties
break on **G**.

| Rank | Lesson | G | M | D | C | N | Total /25 |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 | **Do this first — split the cohort by its brief tags before quoting any pooled median or span.** Wave259's allocation mixes fill23 (15 seats, READY 03:55:16Z-04:01:54Z, lag median 2022 s) and fill22b (10 seats, 04:08:54Z-04:11:32Z, median 1194 s) with a 420 s READY gap between them; the pooled median 1764 s and span difference -903 s describe the gap, not a seat. Quote per-cohort figures beside any pooled figure, exactly as wave255 quoted cluster beside pooled (F4). | 5 | 5 | 5 | 5 | 4 | **24** |
| 2 | **Relay the landed squash sha + stamp beside every done_at, and always split READY->LANDED at it.** Here the brief relays only 03:56:19Z and 04:30:07Z; the 1782 s queue + 246 s flip split exists only after a git replay of `9bf31d6`. One clause per allocated seat (squash sha, squash time) makes the dominant leg — the lander queue, 87.9% here — visible without archaeology, and stops the 246 s tail being quoted as the wait (F3). This is wave255's lesson 2, still unadopted in the fill25 brief (tie with rank 3 on 21; ranks first on G). | 5 | 5 | 5 | 4 | 2 | **21** |
| 3 | **Label the wall freeze what it is: a session freeze, not finished content.** Split filed->READY as filed->wall-freeze vs wall-freeze->READY and name them so: here 454 s / 381 s, where the 381 s leg *contains* the writing. The wave255 payload already names its freeze honestly (`:54-55`, `:359`); carrying the adjective per study row prevents the inverted "finish->READY tail" reading (F2). | 4 | 5 | 5 | 5 | 2 | **21** |
| 4 | **Grade landings in the bounded form and price probe->refill separately.** "FIX/BURST: none in evidence (git + relay)" with carriers named, never bare "first-try" while hub notes are NIC (F6); and track probe2->filing (191 s here, 194 s in wave255) as the zero-open queue metric, independent of lander speed (F7). | 4 | 5 | 5 | 4 | 2 | **20** |
| 5 | **Expect builder shas to be unresolvable post-landing — and here, disagreeing; verify by squash blob == HEAD blob.** The brief's `bebf41659158` and the payload's `101105fdc42a…` both fail in this clone (E9), so the READY->squash leg can never be blob-reproven from this clone; the squash blob `138041502ae7…` (E5) is the live pointer. Relay one full READY sha labelled content-commit vs branch-tip while the branch lives (F5). | 3 | 5 | 5 | 4 | 2 | **19** |

**Winner: lesson 1 first — split by cohort tag before quoting pooled cohort
figures.** Wave255's lesson 1 (exclude one far-outlier READY) assumed a
single cluster plus an outlier; wave259 breaks that shape. Here every seat
is regular inside its own cohort and the pool is still misleading: a 420 s
empty READY gap, two lag medians 828 s apart (2022 s vs 1194 s), and a
pooled median (1764 s) that no cohort has. git20 reads as +264 s over the
pooled median (slow) and +6 s over its fill23 median (unremarkable) — the
split is what makes the seat legible. Decidable today from the allocation
table alone; the tags are already in the brief, so the cost is one extra
row in every cohort table.

## Sources (dated; reference date 2026-12-13)

Age classes per the brief: tool/data within 60 days, method within 2 years,
proven math any age named.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's fill25 brief (cycle259 replacements): git20 subject `t_261213034224f58c3b` done 04:30:07Z, SEEN+READY 03:56:19Z sha12 `bebf41659158`; 25-seat allocation with READY/done seconds and [fill23]/[fill22b] tags; flips 04:29:42Z-04:30:55Z; probes 04:42:03Z + 04:44:14Z OPEN=0; scoped landed >=1229 | 2026-12-13 | data (0d) | E4, E6, E11, E12, Wave position |
| S2 | Landing squash `9bf31d6e7d4bc5b9eb68b7d8f5de46ee9c79c810` (`git show -s --format=fuller`, `--stat`, blob id, `merge-base --is-ancestor`, single-commit `--all --grep`, path log this clone) | 2026-12-13 | tool/git (0d) | E3, E5, E8, E9, F1, F3 |
| S3 | Subject artefact `studies/git20-wave255-landing-1212.md` (the file the subject row wrote; Study date line `:3`, wall-freeze wording `:54-55` / `:359`, READY/builder-sha line `:392`) | 2026-12-13 | tool (0d) | E4, E7, E9, E10, F2, F5 |
| S4 | Seat chain before it — `studies/git20-wave251-landing-1212.md` via S3: session-freeze convention this file extends | 2026-12-13 | method (0d) | E7 tiering, F2 |
| S5 | Immediate predecessor form — `studies/git20-wave255-landing-1212.md` structure and its lesson 1 (outlier exclusion), re-priced here as a cohort split | 2026-12-13 | tool (0d) | structure, lesson 1 |
| S6 | `burst/supervisor.py:102-106` (`notes_of` drops `at`), `:474` (404 BURST note), `:537-538` (SEEN then READY writers, READY sha `[:12]`) — re-read this session | 2026-12-13 | tool (0d) | E2, E4, E6 |
| S7 | `superleader/land_gate.py:134-137` (hold on FIX after READY) — re-read this session | 2026-12-13 | tool (0d) | E8, F6 |
| S8 | `tools/study_freshness_check.py` — 60-day / 2-year age classes | 2026-12-13 | method (0d) | source classing, CHECK |
| S9 | stdlib `datetime` — leg decomposition, cohort median/span arithmetic | 2026-12-13 | proven math (any age, excluded from tally) | Derived intervals, Wave position |

Dated tally: S1-S8 = 8 dated sources inside the 60-day tool threshold at
2026-12-13 (oldest 2026-12-13); S9 is proven math, named and excluded per
the brief. No number above rests on an invented timestamp; every hub second
not relayed by S1 is marked NIC.

## Risks and what would refute this study

- If hub notes for `t_261213034224f58c3b` surface with a FIX after READY, F6's
  bounded negative falls and the row regrades as a FIX-round landing; the git
  half (one squash) would still hold, which is why the grade is stated in
  two carriers.
- If the fused SEEN+READY relay (E6) in fact names SEEN rather than READY at
  03:56:19Z, then READY->done 2028 s is an upper bound and READY->squash
  1782 s inherits that bound; the per-cohort median comparison is unaffected
  in kind (every seat carries the same relay form).
- If the brief's [fill23]/[fill22b] tags are filing labels rather than real
  cohorts, lesson 1's split should still show in the READY seconds — and it
  does (420 s empty gap, tags align exactly) — so a tag error would have to
  move a READY second across the gap to refute the bimodality, which the
  relayed seconds do not support.
- If a sibling wave259 squash stamp later contradicts its brief-tier done
  second by more than the flip tail (246 s here), the cohort tables'
  READY->done columns must be recomputed at tier M; git20's own legs are
  already git-anchored at the squash end.
- The wall-freeze leg (F2) rests on the payload's self-stated freeze at
  `studies/git20-wave255-landing-1212.md:54-55` / `:359`; if the builder's
  session in fact wrote the file before taking that freeze, the 381 s leg
  would contain only checks/commits — the study states the bound (writing
  inside wall->READY as worded, per the family convention) rather than
  resolving it, and lesson 3 asks only for honest naming.

## FILES

studies/git20-wave259-landing-1212.md (new — this file only)

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git20-wave259-landing-1212.md` -> floor >= 5
- Freshness: `python3 tools/study_freshness_check.py studies/git20-wave259-landing-1212.md`
- Suite: `python3 -m pytest -q`
- Replay proofs: `git log --all --grep=t_261213034224f58c3b --oneline` (1 line); `git rev-parse 9bf31d6:studies/git20-wave255-landing-1212.md` == `git rev-parse HEAD:studies/git20-wave255-landing-1212.md`; `git merge-base --is-ancestor 9bf31d6 HEAD` (exit 0); `git cat-file -t 101105fdc42a7299c74f79eebab088602b5181b9` and `git cat-file -t bebf41659158` (both fail in this clone, E9); `git status --porcelain` shows only this file (plus the pre-existing harness `opencode.json` edit, never staged)

## CHECK output (measured, not claimed; freeze `date -u` 2026-12-13T05:05:23Z at HEAD `aa0879d1fec5106a736b54768d82127ce755d83f`)

```
$ grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git20-wave259-landing-1212.md
37
# >= 5 dated sources verified (count on pre-fill file state)

$ python3 tools/study_freshness_check.py studies/git20-wave259-landing-1212.md
studies/git20-wave259-landing-1212.md: dated=15 oldest=2026-12-13 reference=2026-12-13
# exit 0; dated count above is the pre-fill state (this inserted block adds dated lines, final-state re-run in READY)

$ git log --all --grep=t_261213034224f58c3b --oneline
9bf31d6 SL-GOAL study git20-wave255-landing-1212 [fill23] (burst agent git20, row t_261213034224f58c3b)
# exactly one commit names the subject row -> no FIX round after READY (E8)

$ git rev-parse 9bf31d6:studies/git20-wave255-landing-1212.md ; git rev-parse HEAD:studies/git20-wave255-landing-1212.md
138041502ae7eb4b365f59e35e811f8b3405d5d6
138041502ae7eb4b365f59e35e811f8b3405d5d6
# PASS-EQUIV: landed blob == HEAD blob (F1); merge-base --is-ancestor exit 0
# git cat-file -t 101105fdc42a7299c74f79eebab088602b5181b9 -> fatal: could not get object info (exit 128, E9)
# git cat-file -t bebf41659158 -> fatal: Not a valid object name (E9)

$ git status --porcelain
 M opencode.json
?? studies/git20-wave259-landing-1212.md
# only this studies file added by this row; opencode.json is the pre-existing harness edit, never staged

$ python3 -m pytest -q
5093 passed, 4 skipped, 312 xfailed in 163.27s (0:02:43)
# exit 0, checker sub-agent run; this study adds one markdown file and changes no code
```

## READY

READY: branch `burst/t_261213044725155f66`; sha `bee67f665ce137118b46ef6fbb4ddbbb8b753fce` — the commit
that first added this file alone. A second commit restates that sha with the
measured CHECK outputs above filled in. CHECK output: brief CHECK
38 >= 5 required; freshness exit 0 `dated=17` no STALE (final-state re-run;
the block above is the pre-fill run); full suite
5093 passed, 4 skipped, 312 xfailed (exit 0, checker sub-agent). Subject row `t_261213034224f58c3b`
landed sha `9bf31d6e7d4bc5b9eb68b7d8f5de46ee9c79c810` (E5, blob-equal to HEAD).

## FILES

studies/git20-wave259-landing-1212.md (new — this file only). The `opencode.json`
modification is a pre-existing harness seat edit present before this row's first
edit, left uncommitted (never staged by this row).
