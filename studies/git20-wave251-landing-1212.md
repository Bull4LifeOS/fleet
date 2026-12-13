# git20 wave251 landing 1212: audited row t_26121301520178c0f5 done 02:29:35Z — SEEN+READY 02:14:33Z, squash `f547624` 02:26:40Z; READY->done 902 s (727 s + 175 s), filed->READY 1352 s is 60.0% of filed->done 2254 s split as filed->wall-freeze 806 s / wall-freeze->READY 546 s with the writing inside the 546 s leg; cohort wave251 position 14/22 by done, READY->done 902 s near the 928 s median of 19 relayed seats inside a -843 s span compression

Study date: 2026-12-13

Slug: `git20-wave251-landing-1212` · Seat: git20 · Allocation row: `t_2612130236270402dd` (this fill22 row, SL-GOAL fill22 cycle251 replacements; filed 2026-12-13T02:36:27Z by row-id decode) · Subject row: `t_26121301520178c0f5` (SL-GOAL fill21 row; the row that wrote `studies/git20-wave247-landing-1212.md`; hub `done_at` 2026-12-13T02:29:35Z per this row's brief) · Landed sha: `f547624303d3068e892f191466c5bb02a2f17338` (git-measured; ancestor of HEAD at this freeze)

FILES: studies/git20-wave251-landing-1212.md (new; this file only)

## Stand-down check (Done-when 0, measured 2026-12-13 this run)

`test -e studies/git20-wave251-landing-1212.md` -> absent before this write;
`git log --all --oneline -- studies/git20-wave251-landing-1212.md` -> 0 lines.
No row landed this slug first, so this file is written. (The subject row's own
payload `studies/git20-wave247-landing-1212.md` is a different slug and is the
artefact under audit, not a stand-down.)

## STUDY note (FIRST-GO, five parts, written before the first body line of this row)

The kit preamble names `tools/test_study_door.py` as this note's check; measured
this run (2026-12-13): `ls tools/test_study_door.py` -> No such file or directory.
Per the in-tree precedent (`studies/git20-wave247-landing-1212.md:19-24`) the
note ships inside the deliverable and the operative checks are the brief CHECK,
the freshness tool and the full suite; no claim is made that the named door
test passes.

- **ASKS:** One new file `studies/git20-wave251-landing-1212.md` answering one
  question: seat git20's just-landed row `t_26121301520178c0f5` — the fill21 row
  that wrote `studies/git20-wave247-landing-1212.md` (itself an audit of the
  fill4d row `t_261212235745d21a53`) — flipped done at 2026-12-13T02:29:35Z in
  the 02:29:07Z-02:29:52Z sweep that zeroed 22 seats. Audit its note chain
  (claim/BURST-404 -> BRIEF-MIRROR/AGENT-PULSE -> SEEN pytest line -> READY
  at/by/sha -> LANDED note sha/at), READY->LANDED latency, first-try or
  FIX-rounds, then >=5 dated sources + ranked fleet lesson (first = do first).
  Cite row ids + note timestamps; state freeze times; never invent numbers.
  Done-when: stand-down measured; evidence table with row ids + timestamps +
  LANDED sha, >=5 dated sources ranked with the winner first, only this file
  added (`git status`), brief CHECK `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}'` >= 5,
  full suite green, READY note with branch/sha + CHECK output.

- **BEST:** Extend this seat's own chain, do not rebuild the method:
  `studies/git20-wave238-landing-1212.md` -> `studies/git20-wave247-landing-1212.md`
  (the subject payload) -> this file, with the newest sibling form
  `studies/git29-wave249-landing-1212.md` (2026-12-13). The subject payload
  already carries the wave247 correction — its wall freeze is a session freeze
  (`studies/git20-wave247-landing-1212.md:55`, `:126`), not finished content —
  so this cut inherits that label and adds what wave251 newly proves: the
  READY->done leg now decomposes git-measurably at the squash stamp
  (727 s + 175 s) even though this brief relays only the two hub seconds, and
  the 22-seat cohort lets git20's 902 s be placed against a real median
  (928 s, 19 seats with a relayed READY second) under a -843 s span
  compression. Sibling squash stamps stay NIC; only git20's is git-provable.

- **DATA:** Measured 2026-12-13 in this worktree at HEAD
  `fead2d08ae953c9eca7e45bdb747a15ed877e4b0` (wall freeze 2026-12-13T03:04:20Z).
  Git (M): landing squash `f547624303d3068e892f191466c5bb02a2f17338`
  (author == committer, 2026-12-12T21:26:40-05:00 = 2026-12-13T02:26:40Z;
  parent `593f9616223ace72567fcf47c93f6b4044b73b15`; tree
  `09ff641603062584b5e8b3fc2ba00f9c8c2b52b7`; 1 file
  `studies/git20-wave247-landing-1212.md` +387 -0); blob
  `0375bb505fad0f2350b43c12a306ea3ea4f4dc29` equals HEAD's blob for that path;
  squash is an ancestor of HEAD; exactly one commit in `--all` names the
  subject row id; builder sha `cef81221bbeae1a6cc0125e1e9b36b6d27f9d599`
  (payload READY line, `:381`) is not a resolvable object in this clone
  (`git cat-file -t` -> fatal). Brief relays (B): SEEN+READY 02:14:33Z, done_at
  02:29:35Z, sweep flips 02:29:07Z-02:29:52Z, leader probes 02:30:39Z +
  02:33:20Z OPEN=0 each (identical zero-set), scoped landed >=1125 (cycle251),
  and the 22-seat allocation table (READY/done seconds per seat; git5/git18/
  git28 relay done only). Payload self-stated (F/P): wall freeze
  2026-12-13T02:05:27Z and frozen HEAD `325df5331888150e7be391e2b932b7100c932c67`
  at `studies/git20-wave247-landing-1212.md:55`, `:126`; builder first-commit
  sha, branch and CHECK/suite claims at `:381` and `:348-376`. BRIEF-MIRROR /
  AGENT-PULSE / claim seconds: no per-row seconds quoted anywhere in evidence,
  so those legs are ordering-only (NIC).

- **PLAN:** (1) stand-down check (above); (2) replay the subject commit
  (resolve, ancestor, blob equality, single-commit negative for FIX, READY-sha
  resolvability); (3) decode both row ids and compute every leg with stdlib
  `datetime`, keeping the session-freeze leg labelled as session-freeze;
  (4) price git20 inside the 22-seat cohort at brief tier (READY->done median,
  done position, span compression); (5) mark hub-note seconds NIC where the
  clone cannot prove them; (6) score ranked lessons; (7) run brief CHECK,
  freshness tool, full suite; (8) commit only this file.

- **DONE-10/10:** this file exists non-empty; brief CHECK count >= 5; freshness
  exit 0; evidence table carries row ids + timestamps + LANDED sha with a tier
  per cell; ranked conclusion first = do first; cohort position and span
  compression priced; only this file added; full suite green.

## Question

Seat git20's subject row `t_26121301520178c0f5` — the fill21 row that wrote
`studies/git20-wave247-landing-1212.md` — posted SEEN+READY at 02:14:33Z and
flipped done at 02:29:35Z, 14th of the 22 flips in the 02:29:07Z-02:29:52Z
sweep (leader probes 02:30:39Z and 02:33:20Z, OPEN=0 each, identical
zero-set). Which chain legs are repo-provable, how long was READY->LANDED,
was it first-try or FIX rounds, where did the pre-READY share actually sit,
and what should the fleet do first?

Answer: The landed content is stable on main (squash `f547624`, ancestor of
HEAD, blob-equal, exactly one commit names the row). READY->done is a point
902 s at brief tier, decomposing git-measurably into READY->squash 727 s
(80.6%, lander queue wait) + squash->flip 175 s (19.4%, flip tail). Of
filed->done 2254 s, filed->READY is 1352 s (60.0%), and the payload's wall
freeze splits it into filed->wall-freeze 806 s (35.8%) and
wall-freeze->READY 546 s (24.2%) — a session freeze read when the payload
froze its HEAD (`studies/git20-wave247-landing-1212.md:55`, `:126`), so the
546 s leg contains the writing itself and must not be read as a
finish-to-READY tail. Across the 19-seat sub-cohort with a relayed READY
second, READY->done runs 288-1131 s (median 928 s); git20's 902 s sits just
below that median purely because its READY sat mid-queue while flips
compressed a 888 s READY span into a 45 s done span (-843 s), and its done
position is 14/22. First-try is a bounded negative for FIX (one squash, no
FIX relayed) — never an unqualified clean run while hub notes are NIC.

## Freeze times (stated once, never pooled)

- Subject row filed: 2026-12-13T01:52:01Z (D, row-id decode `t_26121301520178c0f5`)
- Claim / BURST-404 / BRIEF-MIRROR / AGENT-PULSE: ordering only, no seconds quoted (B grammar / NIC seconds)
- Subject payload wall freeze: 2026-12-13T02:05:27Z (F, payload self-stated at `studies/git20-wave247-landing-1212.md:55`, `:126`)
- Subject payload frozen HEAD: `325df5331888150e7be391e2b932b7100c932c67` (F, payload self-stated at `:126`)
- SEEN+READY: 2026-12-13T02:14:33Z (B; payload self-records builder sha `cef81221bbeae1a6cc0125e1e9b36b6d27f9d599` and branch `burst/t_26121301520178c0f5` at `:381`, tier P)
- Landed squash commit `f547624`: 2026-12-13T02:26:40Z (M; committer 2026-12-12T21:26:40-05:00)
- Subject hub LANDED note / `done_at`: 2026-12-13T02:29:35Z (B)
- Sweep flips (22 seats): 2026-12-13T02:29:07Z-02:29:52Z (B)
- Leader zero-open probes: 2026-12-13T02:30:39Z and 2026-12-13T02:33:20Z, OPEN=0 each, identical zero-set (B)
- This study row filed: 2026-12-13T02:36:27Z (D, row-id decode `t_2612130236270402dd`)
- This worktree HEAD: `fead2d08ae953c9eca7e45bdb747a15ed877e4b0`; wall freeze 2026-12-13T03:04:20Z (`date -u` this run)

## Evidence table — subject row note chain, graded per leg

Tiers: **M** = measured in git/code this run; **B** = brief-relayed hub clock;
**D** = row-id decode; **F** = self-stated freeze in the landed payload;
**P** = quoted by a landed file in this clone; **NIC** = not in this clone,
named and never filled. Hub note seconds are not recoverable from the clone:
`notes_of` drops `at` (`burst/supervisor.py:102-106`).

| # | Chain step | Timestamp / value | Tier | What it proves | What it cannot prove |
|---|---|---|---|---|---|
| E0 | This file | `studies/git20-wave251-landing-1212.md` absent; `git log --all -- <slug>` -> 0 lines | M | no stand-down (Done-when 0) | — |
| E1 | Subject row filed (row-id encoded) | 2026-12-13T01:52:01Z | D | the row existed from that instant | when git20 claimed it |
| E2 | Claim / BURST-404 / BRIEF-MIRROR / AGENT-PULSE | no per-row seconds in brief or clone; grammar in `burst/supervisor.py` (404 BURST note `:474-476`, returned `nobrief`) | B (grammar) / NIC (seconds) | the chain shape exists in code | any of those seconds for this row; whether a BURST note was ever posted hub-side |
| E3 | Payload identity | `studies/git20-wave247-landing-1212.md`, subject kind SL-GOAL study `git20-wave247-landing-1212` [fill21], seat git20 (squash subject, E5) | M | what landed for seat git20 | the builder's pre-squash bytes beyond the HEAD blob (E5) |
| E4 | SEEN + READY at / sha | 02:14:33Z; payload READY line names builder sha `cef81221bbeae1a6cc0125e1e9b36b6d27f9d599`, branch `burst/t_26121301520178c0f5`, brief CHECK 41 and suite 5093 passed (`:381`) | B (at) + P (sha, branch, checks) | a checked READY existed; SEEN-then-READY is machine-written in that order on green (`burst/supervisor.py:537-538`) | the builder tip's bytes: `git cat-file -t cef81221…` is fatal here; branch gone. The payload's own note that "a second commit restates that sha" (`:381`) means the landed 387-line file's first commit is the blob pointer, not the restate commit |
| E5 | Landed squash | `f547624303d3068e892f191466c5bb02a2f17338`, parent `593f9616223a…`, tree `09ff64160306…`, committer 2026-12-12T21:26:40-05:00 = 2026-12-13T02:26:40Z, author == committer, 1 file +387 -0; `git log --all --grep=t_26121301520178c0f5` -> exactly 1 commit; path log -> 1 create; squash blob `0375bb505fad…` == HEAD blob; ancestor of HEAD | M | the row's payload, single file, and exactly one landing squash names this row id; content on main today is byte-identical to the squash | equality against the builder's pre-squash blob (that object is absent, E4) |
| E6 | LANDED note / done_at | sha `f547624`, at 2026-12-13T02:29:35Z | B (+ M for the sha) | the seat was zeroed at this instant; squash->flip = 175 s (M+B derived) | any hub note second beyond the relayed `done_at`; separate SEEN vs READY seconds (relay fused, so READY->done 902 s is a point iff the relay names READY, else an upper bound) |
| E7 | Payload self-stated freezes | wall freeze 2026-12-13T02:05:27Z, frozen HEAD `325df533…` (`studies/git20-wave247-landing-1212.md:55`, `:126`); re-stated at `:348` | F | a session-freeze instant inside the pre-READY leg: filed->wall 806 s, wall->READY 546 s | that content was finished by the wall freeze — the payload's family convention (wave247 `:104-107`) puts the writing inside wall->READY, so the 546 s leg must be read as write-inclusive |
| E8 | First-try / FIX | exactly 1 squash names the row (E5); path log = 1 create; this brief relays no FIX and no BURST for the git20 allocation | M + B | a bounded negative for a FIX round after READY (the gate holds on FIX-after-READY, `superleader/land_gate.py` `decide()`) | a hub FIX/BURST note with no git trace and no relay; zero pre-READY attempts hub-side |
| E9 | READY-sha resolvability | `git cat-file -t cef81221bbeae1a6cc0125e1e9b36b6d27f9d599` -> fatal in this clone | M | READY->LANDED blob equivalence cannot be re-proven here; the leg stays B-tier with the squash blob (E5) as the post-landing proof | whether the sha exists on a pruned branch hub-side |
| E10 | Payload row-id spelling | `t_26121301520178c0f5` at payload lines 5, 125, 381 (grep, this run); squash subject agrees | M | no payload-internal row mismatch on this row | which spelling the builder's brief carried |
| E11 | Wave frame | flips 02:29:07Z-02:29:52Z (22 seats); probes 02:30:39Z / 02:33:20Z OPEN=0 identical zero-set; scoped landed >=1125 (cycle251) | B | git20's flip at 02:29:35Z is position 14/22 at +28 s in the 45 s flip window | sibling squash stamps (not relayed here; only git20's is git-provable, E5) |
| E12 | Refill leg (this fill22 row) | done 02:29:35Z -> probe 1 02:30:39Z (+64 s) -> probe 2 02:33:20Z (+225 s) -> this row filed 02:36:27Z (D) = +412 s after done, +187 s after probe 2 | B + D | the fill22 wave was filed 187 s after the second OPEN=0 probe | the trigger instant inside the probe->file interval |

## Derived intervals (stdlib `datetime` from E1-E12; flagged, not counted as sources)

| Leg | From -> To | Seconds |
|---|---|---:|
| filed -> wall freeze (session) | 2026-12-13T01:52:01Z -> 2026-12-13T02:05:27Z | **806** (35.8% of filed->done) |
| wall freeze -> SEEN+READY | 02:05:27Z -> 02:14:33Z | **546** (24.2%) |
| filed -> SEEN+READY | 01:52:01Z -> 02:14:33Z | **1352** (60.0%) |
| SEEN+READY -> landed squash | 02:14:33Z -> 02:26:40Z | **727** (80.6% of READY->done) |
| landed squash -> hub LANDED | 02:26:40Z -> 02:29:35Z | **175** (19.4%) |
| READY->LANDED (point, fused-relay bound per E6) | 02:14:33Z -> 02:29:35Z | **902** (40.0%) |
| filed -> LANDED (total) | 2026-12-13T01:52:01Z -> 2026-12-13T02:29:35Z | **2254** |
| LANDED -> probe 1 / probe 2 | 02:29:35Z -> 02:30:39Z / 02:33:20Z | **64 / 225** |
| probe 2 -> this row filed | 02:33:20Z -> 02:36:27Z | **187** |

Leg identity closes exactly: 806 + 546 = 1352; 727 + 175 = 902; 1352 + 902 =
2254. The wall-freeze leg follows the wave247 correction: the payload's freeze
is a session freeze (`studies/git20-wave247-landing-1212.md:55`, `:126`), so
filed->wall (806 s) is queue + claim + reads + planning up to the freeze, and
wall->READY (546 s) is the leg that contains the writing, the suite run, the
commits and the READY posting. Quoting 546 s as a "finish->READY tail" would
invert the truth: the writing is inside it.

## Wave position — wave251 allocated seats (22 seats, brief tier; git20 squash tier M)

All READY/done seconds are tier B from this row's allocation; only git20's
squash stamp (02:26:40Z, E5) is tier M. READY->done seconds are stdlib-derived
from the two B clocks. Three seats (git5, git18, git28) relay a done second
only, leaving a 19-seat sub-cohort with a priced READY->done. These 22 are the
allocated zeroed seats, not a claimed complete wave census.

- READY span (19 seats): 02:10:16Z (git42) -> 02:25:04Z (git50) = **888 s**
- Done span (22 seats): 02:29:07Z (git42) -> 02:29:52Z (git50) = **45 s**
- Span difference: 45 - 888 = **-843 s**
- READY->done (19 seats): min 288 s (git50), max 1131 s (git42), **median 928 s**
- git20: READY->done **902 s** (8th shortest, 12th longest of 19; 26 s below
  the median); done position **14/22** (+28 s into the 45 s flip window)

With flips compressed into 45 s, READY->done is almost pure queue arithmetic:
lag = done - READY inside a near-fixed window, so the earliest READY (git42,
02:10:16Z) must carry the longest lag (1131 s) and the latest READY (git50,
02:25:04Z) the shortest (288 s) by construction. git20's 902 s is that
arithmetic at its READY position, not a seat-speed reading — the same
compression the wave247 payload priced at -137 s (`:240-246`), here nine
times wider because the READY fan-in is wider.

## Findings

1. **PASS-EQUIV holds for the landed squash: `f547624` blob == HEAD blob for
   `studies/git20-wave247-landing-1212.md`** (`0375bb505fad…` both sides),
   ancestor of HEAD, exactly one commit names the subject row. The subject
   wrote an audit of an audit (wave247 over the fill4d wave238 row); this cut
   audits that audit, and the landed content is byte-for-byte what main
   carries today (E5).

2. **The pre-READY 60.0% is queue+reads, and the only 546 s leg contains the
   writing itself.** filed->READY = 1352 s of filed->done 2254 s (60.0%).
   The payload wall freeze (02:05:27Z) is a session freeze at its frozen HEAD
   (`studies/git20-wave247-landing-1212.md:55`, `:126`), so filed->wall 806 s
   (35.8%) is everything up to the session freeze and wall->READY 546 s
   (24.2%) holds the write + suite + commits + READY posting. The wave247
   payload's own session-freeze wording is the correction carried forward
   (E7, Derived intervals); unlike wave247's subject (403 s write-inclusive
   leg), this seat's writing leg is the longer one.

3. **READY->LANDED 902 s is a queue point, not a lander speed.** READY->
   squash 727 s (80.6%) is the wait for the sweep; squash->flip 175 s is the
   flip tail. Quoting the 175 s tail as "the wait" would understate this
   row's wait 5.2x (902/175). The identity closes exactly: 727 + 175 = 902
   (E6, Derived intervals). The squash stamp is git-provable here but was
   relayed nowhere in the brief — only a git replay recovers the split.

4. **Wave251 lags fall because flips compress (-843 s span difference).**
   READY span 888 s -> flip span 45 s. With 22 flips inside 45 s, earlier
   READY must wait longer by construction: READY->done falls from 1131 s
   (git42, first READY) to 288 s (git50, last READY) across the cohort
   (median 928 s), and git20's 902 s (mid-queue READY 02:14:33Z, 14th flip)
   is that arithmetic. Late-READY short lags (git50 288 s, git29 396 s) are
   queue proximity, not speed (E11, Wave position).

5. **Both builder pointers are dead after landing.** The only builder sha in
   evidence is the payload's self-recorded first-commit sha `cef81221…`
   (`studies/git20-wave247-landing-1212.md:381`), which is not resolvable in
   this clone (E9) and which the payload itself says a second commit restated.
   Post-landing audits verify by squash + HEAD blob (E5); a relayed READY sha
   would at least make the READY->squash leg blob-checkable while the branch
   lived.

6. **First-try is a bounded negative, not a clean run.** Exactly one commit
   names `t_26121301520178c0f5` and the brief chain names no FIX note, so
   there is no FIX round after READY (consistent with
   `superleader/land_gate.py` holding on a post-READY FIX). Hub-side notes
   are NIC (E2), so the honest grade is "FIX/BURST: none in evidence (git +
   relay)", never bare "first-try" (E8).

7. **Zero->refill is fast and measurable.** done 02:29:35Z -> OPEN=0 probes
   at +64 s and +225 s -> this fill22 row filed at +412 s (187 s after probe
   2). The probe->filing leg is the queue metric the refill waves exist to
   move, and at 187 s it is well under the 902 s lander queue it replaces
   (E12).

## Ranked fleet lessons (scored; winner first = do first)

Criteria: **G** = moves goal, passing and gain (C6), not more evidence;
**M** = measurable for the next similar wave; **D** = decidable from records
today; **C** = cost (5 = smallest); **N** = not an unchanged repeat. Ties
break on **G**.

| Rank | Lesson | G | M | D | C | N | Total /25 |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 | **Do this first — relay the landed squash sha + stamp beside every done_at, and always split READY->LANDED at it.** Here the brief relays only 02:14:33Z and 02:29:35Z; the 727 s queue + 175 s flip split exists only after a git replay of `f547624`. One clause per allocated seat (squash sha, squash time) makes the dominant leg — the lander queue, 80.6% here — visible without archaeology, and stops the 175 s tail being quoted as the wait (F3). | 5 | 5 | 5 | 4 | 5 | **24** |
| 2 | **Label the wall freeze what it is: a session freeze, not finished content.** Split filed->READY as filed->wall-freeze vs wall-freeze->READY and name them so: here 806 s / 546 s, where the 546 s leg *contains* the writing. The wave247 payload already names its freeze honestly (`:55`, `:126`); carrying the adjective per study row prevents the inverted "finish->READY tail" reading (F2). | 5 | 5 | 5 | 5 | 3 | **23** |
| 3 | **Quote the span difference before any lag comparison.** Wave251: READY span 888 s, flip span 45 s, difference -843 s — so READY->done falling 1131 s -> 288 s and git20's 902 s sitting near the 928 s median are queue arithmetic (mid-queue READY), not seat speed. No cohort lag gets ranked without its span difference attached (F4). | 4 | 5 | 5 | 5 | 3 | **22** |
| 4 | **Grade landings in the bounded form and price probe->refill separately.** "FIX/BURST: none in evidence (git + relay)" with carriers named, never bare "first-try" while hub notes are NIC (F6); and track probe2->filing (187 s here) as the zero-open queue metric, independent of lander speed (F7). | 4 | 5 | 5 | 4 | 4 | **22** |
| 5 | **Expect builder shas to be unresolvable post-landing; verify by squash blob == HEAD blob.** The payload's `cef81221…` is fatal here (E9), so the READY->squash leg can never be blob-reproven from this clone; the squash blob (E5) is the live pointer. Relay the READY sha labelled content-commit vs branch-tip while the branch lives (F5). | 4 | 5 | 5 | 4 | 3 | **21** |

**Winner: lesson 1 first — split READY->LANDED at the squash stamp, relayed
with the sha.** It is the only lesson that changes what the next brief must
carry: the wave247 payload already priced this split for its own subject
(861 s + 230 s), but a reader of this row's brief alone sees only the 902 s
total and cannot tell lander queue (727 s, the optimisable leg) from flip
tail (175 s) without replaying git. One relayed clause per seat closes that
gap at trivial cost, decidable today from `f547624`'s committer stamp
(2026-12-13T02:26:40Z, E5).

## Sources (dated; reference date 2026-12-13)

Age classes per the brief: tool/data within 60 days, method within 2 years,
proven math any age named.

| # | Source | Date | Class | Used for |
|---|---|---|---|---|
| S1 | This row's fill22 brief (cycle251 replacements): git20 subject `t_26121301520178c0f5` done 02:29:35Z, SEEN+READY 02:14:33Z; 22-seat allocation with READY/done seconds (git5/git18/git28 done-only); flips 02:29:07Z-02:29:52Z; probes 02:30:39Z + 02:33:20Z OPEN=0; scoped landed >=1125 | 2026-12-13 | data (0d) | E4, E6, E11, E12, Wave position |
| S2 | Landing squash `f547624303d3068e892f191466c5bb02a2f17338` (`git show -s --format=fuller`, `--stat`, blob id, `merge-base --is-ancestor`, single-commit `--all --grep`, path log this clone) | 2026-12-13 | tool/git (0d) | E3, E5, E8, E9, F1, F3 |
| S3 | Subject artefact `studies/git20-wave247-landing-1212.md` (the file the subject row wrote; Study date line `:3`, wall-freeze wording `:55` / `:126`, READY/builder-sha line `:381`) | 2026-12-13 | tool (0d) | E4, E7, E10, F2, F5 |
| S4 | Seat chain before it — `studies/git20-wave238-landing-1212.md` via S3: session-freeze convention this file extends | 2026-12-12 | method (1d) | E7 tiering, F2 |
| S5 | Newest sibling form — `studies/git29-wave249-landing-1212.md` (2026-12-13): freeze/provenance/scoring template in this tree | 2026-12-13 | tool (0d) | structure, scoring |
| S6 | `burst/supervisor.py:102-106` (`notes_of` drops `at`), `:474-476` (404 BURST note), `:537-538` (SEEN then READY writers) — re-read this session | 2026-12-13 | tool (0d) | E2, E4, E6 |
| S7 | `superleader/land_gate.py` `decide()` — newest READY decides; no FIX after READY; READY sha prefix-matches branch head | 2026-12-13 | tool (0d) | E8, F6 |
| S8 | `tests/test_fill23_claim_to_land_1210.py:147` — row-id first-12-digits YYMMDDHHMMSS UTC filing decode; `tools/study_freshness_check.py` — 60-day / 2-year age classes (via S3 `:309`) | 2026-12-11 | method (2d) | E1, E12; source classing, CHECK |
| S9 | stdlib `datetime` — leg decomposition, cohort median/span arithmetic | 2026-12-13 | proven math (any age, excluded from tally) | Derived intervals, Wave position |

Dated tally: S1-S8 = 8 dated sources inside the 60-day tool threshold at
2026-12-13 (oldest 2026-12-11); S9 is proven math, named and excluded per
the brief. No number above rests on an invented timestamp; every hub second
not relayed by S1 is marked NIC.

## Risks and what would refute this study

- If hub notes for `t_26121301520178c0f5` surface with a FIX after READY, F6's
  bounded negative falls and the row regrades as a FIX-round landing; the git
  half (one squash) would still hold, which is why the grade is stated in
  two carriers.
- If the fused SEEN+READY relay (E6) in fact names SEEN rather than READY at
  02:14:33Z, then READY->done 902 s is an upper bound and READY->squash 727 s
  inherits that bound; the cohort median comparison is unaffected in kind
  (every seat carries the same relay form).
- If a sibling wave251 squash stamp later contradicts its brief-tier done
  second by more than the flip tail (175 s here), the cohort table's
  READY->done column must be recomputed at tier M; git20's own legs are
  already git-anchored at the squash end.
- The wall-freeze leg (F2) rests on the payload's self-stated freeze at
  `studies/git20-wave247-landing-1212.md:55` / `:126`; if the builder's
  session in fact wrote the file before taking that freeze, the 546 s leg
  would contain only checks/commits — the study states the bound (writing
  inside wall->READY as worded, per the family convention at wave247
  `:104-107`) rather than resolving it, and lesson 2 asks only for honest
  naming.

## FILES

studies/git20-wave251-landing-1212.md (new — this file only)

## CHECK

- Brief CHECK: `grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git20-wave251-landing-1212.md` -> floor >= 5
- Freshness: `python3 tools/study_freshness_check.py studies/git20-wave251-landing-1212.md`
- Suite: `python3 -m pytest -q`
- Replay proofs: `git log --all --grep=t_26121301520178c0f5 --oneline` (1 line); `git rev-parse f547624:studies/git20-wave247-landing-1212.md` == `git rev-parse HEAD:studies/git20-wave247-landing-1212.md`; `git merge-base --is-ancestor f547624 HEAD` (exit 0); `git cat-file -t cef81221bbeae1a6cc0125e1e9b36b6d27f9d599` (fails in this clone, E9); `git status --porcelain` shows only this file (plus the pre-existing harness `opencode.json` edit, never staged)

## CHECK output (measured, not claimed; freeze `date -u` 2026-12-13T03:04:20Z at HEAD `fead2d08ae953c9eca7e45bdb747a15ed877e4b0`)

```
$ grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}' studies/git20-wave251-landing-1212.md
39
# >= 5 dated sources verified (count on final file state)

$ python3 tools/study_freshness_check.py studies/git20-wave251-landing-1212.md
studies/git20-wave251-landing-1212.md: dated=16 oldest=2026-12-11 reference=2026-12-13
# exit 0; dated count above is the pre-fill state (this inserted line adds one dated line, final-state re-run in READY)

$ git log --all --grep=t_26121301520178c0f5 --oneline
f547624 SL-GOAL study git20-wave247-landing-1212 [fill21] (burst agent git20, row t_26121301520178c0f5)
# exactly one commit names the subject row -> no FIX round after READY (E8)

$ git rev-parse f547624:studies/git20-wave247-landing-1212.md ; git rev-parse HEAD:studies/git20-wave247-landing-1212.md
0375bb505fad0f2350b43c12a306ea3ea4f4dc29
0375bb505fad0f2350b43c12a306ea3ea4f4dc29
# PASS-EQUIV: landed blob == HEAD blob (F1); merge-base --is-ancestor exit 0
# git cat-file -t cef81221bbeae1a6cc0125e1e9b36b6d27f9d599 -> fatal: could not get object info (exit 128, E9)

$ git status --porcelain
 M opencode.json
?? studies/git20-wave251-landing-1212.md
# only this studies file added by this row; opencode.json is the pre-existing harness edit, never staged

$ python3 -m pytest -q
5093 passed, 4 skipped, 312 xfailed in 151.28s (0:02:31)
# exit 0, checker sub-agent run; this study adds one markdown file and changes no code
```

## READY

READY: branch `burst/t_2612130236270402dd`; sha `54f28922a71c3344b429cc788bfe74124bc1583f` — the commit
that first added this file alone. A second commit restates that sha with the
measured CHECK outputs above filled in. CHECK output: brief CHECK
39 >= 5 required; freshness exit 0 `dated=18` no STALE (final-state re-run; the block above is the pre-fill run); full suite
5093 passed, 4 skipped, 312 xfailed (exit 0, checker sub-agent). Subject row `t_26121301520178c0f5` landed sha
`f547624303d3068e892f191466c5bb02a2f17338` (E5, blob-equal to HEAD).

## FILES

studies/git20-wave251-landing-1212.md (new — this file only). The `opencode.json`
modification is a pre-existing harness seat edit present before this row's first
edit, left uncommitted (never staged by this row).
